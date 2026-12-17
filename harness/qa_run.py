"""Run the standalone QA Playwright suite (playwright.config.ts, app/tests/) against a throwaway local app.

Stdlib only, Python 3.9-safe (runs under the system python3).

    npm run test:qa:local                                  # = python3 harness/qa_run.py
    npm run test:qa:local -- app/tests/specs/api --grep TC-042

It seeds a new SQLite file in a temporary directory, starts the API and the frontend dev server on free
ports of 127.0.0.1 and runs `playwright test` from the repo root with QA_BASE_URL set to the frontend, so the
cases that write for good (the isolatedServer fixture) run too. The developer's database and dev servers are
not touched. Arguments go to `playwright test` as they are. It gets --workers=1 first, because the cases share
one database and some count what others add; a --workers among the arguments wins.

When the run ends, fails or gets SIGINT, SIGTERM or SIGHUP, both servers stop and the directory is deleted.
The HTML report stays in playwright-report/ and is not opened: serving it would keep the servers running.

Exit codes: Playwright's own (0 passed, 1 a test failed or none was found); 2 the app could not be
started, so nothing ran; 128 + the signal number when interrupted.
"""
import http.client
import os
import shutil
import signal
import socket
import subprocess
import sys
import tempfile
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BACKEND = os.path.join(ROOT, "app", "backend")
FRONTEND = os.path.join(ROOT, "app", "frontend")
PLAYWRIGHT = os.path.join(ROOT, "node_modules", ".bin", "playwright")
HOST = "127.0.0.1"
START_TIMEOUT = 60
STOP_TIMEOUT = 10

signals = []  # received so far; the waiting loops look here, so no signal can cut a start or a teardown in half


class Stop(Exception):
    """Ends the run early: Stop(exit code, message)."""


def check_interrupted():
    if signals:
        raise Stop(128 + signals[0], "interrupted")


def missing_packages():
    if not shutil.which("uv"):
        return "`uv` is not on PATH (python3 harness/preflight.py checks the toolchain)"
    if not os.path.exists(PLAYWRIGHT):
        return "Playwright is not installed: run `npm ci` in the repo root, then `npx playwright install chromium`"
    if not os.path.isdir(os.path.join(FRONTEND, "node_modules")):
        return "the frontend's packages are not installed: run `npm ci` in app/frontend"
    return None


def free_ports(count):
    """Ports nothing listens on. All are held open before any is released, so they differ."""
    socks = [socket.socket() for _ in range(count)]
    for sock in socks:
        sock.bind((HOST, 0))
    ports = [sock.getsockname()[1] for sock in socks]
    for sock in socks:
        sock.close()
    return ports


def healthy(port):
    conn = http.client.HTTPConnection(HOST, port, timeout=5)
    try:
        conn.request("GET", "/api/health")
        return conn.getresponse().status == 200
    except (OSError, http.client.HTTPException):
        return False
    finally:
        conn.close()


def stop_group(proc):
    """End every process of proc's group: `uv run` and `npm run` start the server as their child."""
    for sig in (signal.SIGTERM, signal.SIGKILL):
        deadline = time.time() + STOP_TIMEOUT
        while time.time() < deadline:
            proc.poll()  # reaps the leader, which otherwise keeps the group alive
            try:
                os.killpg(proc.pid, sig)
            except (ProcessLookupError, PermissionError):  # macOS answers EPERM for a group of zombies
                return
            time.sleep(0.1)


class App:
    """The seeded API and frontend, living in one temporary directory."""

    def __init__(self, tmp):
        self.tmp = tmp
        self.procs = {}

    def spawn(self, name, cmd, cwd, env):
        with open(os.path.join(self.tmp, name + ".log"), "w") as log:
            self.procs[name] = subprocess.Popen(cmd, cwd=cwd, env=env, stdin=subprocess.DEVNULL, stdout=log,
                                                stderr=subprocess.STDOUT, start_new_session=True)
        return self.procs[name]

    def log_tail(self, name):
        with open(os.path.join(self.tmp, name + ".log"), encoding="utf-8", errors="replace") as fh:
            return "\n".join(fh.read().strip().splitlines()[-40:])

    def seed(self, env):
        proc = self.spawn("seed", ["uv", "run", "python", "-m", "server.seed"], BACKEND, env)
        while proc.poll() is None:
            check_interrupted()
            time.sleep(0.1)
        if proc.returncode != 0:
            raise Stop(2, "seeding the database failed (exit {}):\n{}".format(proc.returncode, self.log_tail("seed")))

    def serve(self, name, cmd, cwd, env, port):
        """Start a server and wait until GET /api/health answers through it."""
        proc = self.spawn(name, cmd, cwd, env)
        deadline = time.time() + START_TIMEOUT
        while not healthy(port):
            check_interrupted()
            if proc.poll() is not None or time.time() > deadline:
                raise Stop(2, "the {} did not start (exit {}):\n{}".format(name, proc.returncode, self.log_tail(name)))
            time.sleep(0.2)

    def start(self):
        """Seed and start both servers; returns the frontend's URL."""
        api_port, web_port = free_ports(2)
        env = dict(os.environ, APP_DB_PATH=os.path.join(self.tmp, "qa.db"))
        self.seed(env)
        self.serve("API", ["uv", "run", "uvicorn", "server.main:app", "--host", HOST, "--port", str(api_port),
                           "--workers", "1"], BACKEND, env, api_port)
        self.serve("frontend", ["npm", "run", "dev", "--", "--host", HOST, "--port", str(web_port), "--strictPort"],
                   FRONTEND, dict(os.environ, E2E_API_URL="http://{}:{}".format(HOST, api_port)), web_port)
        return "http://{}:{}".format(HOST, web_port)

    def close(self):
        for proc in reversed(list(self.procs.values())):
            stop_group(proc)
        shutil.rmtree(self.tmp)


def run_playwright(args, url):
    """`playwright test` in the foreground; returns its exit code."""
    env = dict(os.environ, QA_BASE_URL=url, PLAYWRIGHT_HTML_OPEN="never")
    proc = subprocess.Popen([PLAYWRIGHT, "test", "--workers=1"] + args, cwd=ROOT, env=env)
    try:
        while proc.poll() is None:
            check_interrupted()
            time.sleep(0.1)
        return proc.returncode
    finally:
        if proc.poll() is None:
            proc.send_signal(signal.SIGINT)  # Playwright closes its browsers; a second Ctrl+C within 1s is ignored
            try:
                proc.wait(timeout=STOP_TIMEOUT)
            except subprocess.TimeoutExpired:
                proc.kill()
                proc.wait()


def main(args):
    problem = missing_packages()
    if problem:
        print("qa_run: " + problem, file=sys.stderr)
        return 2
    for sig in (signal.SIGINT, signal.SIGTERM, signal.SIGHUP):
        signal.signal(sig, lambda number, frame: signals.append(number))
    app = App(tempfile.mkdtemp(prefix="qa-run-"))
    try:
        print("qa_run: seeding and starting a local app", flush=True)
        url = app.start()
        print("qa_run: {} (temporary database)".format(url), flush=True)
        return run_playwright(args, url)
    except Stop as stop:
        code, message = stop.args
        print("qa_run: " + message, file=sys.stderr)
        return code
    finally:
        app.close()


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
