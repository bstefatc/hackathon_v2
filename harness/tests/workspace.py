"""A throwaway repository for the harness CLI contract tests.

Each Workspace is a temp directory with a copy of harness/*.py and, on request, a minimal app that
honours the run contract. The scripts run as subprocesses, so the tests see what an agent sees: exit
code, stdout, stderr and written files. Real python, npm, npx and pytest run; what stands in is the world
outside the harness: `uv` (a shim that hands pytest to the real uv), the API and frontend dev servers
(stdlib HTTP) and the `vitest` and `playwright` binaries, which write the JSON those tools' reporters
write.
"""
import glob
import json
import os
import shutil
import stat
import subprocess
import sys
import tempfile
import textwrap

HARNESS = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REAL_UV = shutil.which("uv")

UV_SHIM = '''#!{python}
import os, sys
args = sys.argv[1:]
assert args[0] == "run", args
tool, rest = args[1], args[2:]
if tool == "pytest":
    os.execv({uv!r}, ["uv", "run", "--no-project", "--python", "3.12", "--with", "pytest==8.3.4", "pytest"] + rest)
if tool == "python":
    os.execv({python!r}, [{python!r}] + rest)
if tool == "uvicorn":
    os.execv({python!r}, [{python!r}, "-m", "server.main", rest[rest.index("--port") + 1]])
if tool == "ruff":
    if os.path.exists("ruff-finding"):
        print("F401 unused import")
        sys.exit(1)
    sys.exit(0)
sys.exit("unexpected uv run " + tool)
'''

SERVER = '''
import json, sys
from http.server import BaseHTTPRequestHandler, HTTPServer
ROUTES = json.load(open("routes.json"))

class Handler(BaseHTTPRequestHandler):
    def reply(self):
        status, body = ROUTES.get(self.command + " " + self.path, [404, {"detail": "Not Found"}])
        raw = json.dumps(body).encode()
        self.send_response(status)
        self.send_header("Content-Length", str(len(raw)))
        self.end_headers()
        self.wfile.write(raw)
    do_GET = reply
    def do_POST(self):
        self.rfile.read(int(self.headers.get("Content-Length", 0)))
        self.reply()
    def log_message(self, *args):
        pass

HTTPServer(("127.0.0.1", int(sys.argv[1])), Handler).serve_forever()
'''

VITEST = '''#!{python}
import json, os, sys
out = [a.split("=", 1)[1] for a in sys.argv if a.startswith("--outputFile=")][0]
cases = json.load(open("vitest-cases.json"))
failed = any(status == "failed" for _, status in cases)
json.dump({{"testResults": [{{"name": os.path.abspath("src/App.test.tsx"), "status": "failed" if failed else "passed",
    "assertionResults": [{{"ancestorTitles": [], "title": t, "fullName": t, "status": s,
                           "failureMessages": ["AssertionError"] if s == "failed" else []}} for t, s in cases]}}]}},
    open(out, "w"))
sys.exit(1 if failed else 0)
'''

# The dev suite's Playwright: saves a screenshot and writes the JSON reporter's shape.
PLAYWRIGHT = '''#!{python}
import json, os
open(os.path.join(os.environ["E2E_SCREENS_DIR"], "home--desktop.png"), "w").close()
json.dump({{"suites": [{{"title": "home.spec.ts", "file": "home.spec.ts", "specs": [{{"title": "US-1.2: screen Home",
    "ok": True, "file": "home.spec.ts", "tests": [{{"projectName": "desktop", "status": "expected",
    "results": [{{"status": "passed"}}]}}]}}]}}]}}, open(os.environ["PLAYWRIGHT_JSON_OUTPUT_NAME"], "w"))
'''

# The standalone QA suite's Playwright, installed at the repo root: leaves a trace if anything runs it.
QA_PLAYWRIGHT = '''#!{python}
open({trace!r}, "w").close()
'''

# Stand-ins for the local QA run. Each appends what it was given to the file $QA_TRACE, one JSON object a line.
QA_NOTE = '''
import json, os, signal, subprocess, sys, time, urllib.request
def note(who, **facts):
    with open(os.environ["QA_TRACE"], "a") as fh:
        fh.write(json.dumps(dict(facts, who=who, pid=os.getpid())) + "\\n")
def misbehave(who):
    does = json.load(open("stand-ins-do")).get(who) if os.path.exists("stand-ins-do") else None
    if does == "fail":
        sys.exit(who + " stand-in: cannot start")
    if does == "hang":
        time.sleep(60)
    if does == "ignore SIGTERM":
        signal.signal(signal.SIGTERM, signal.SIG_IGN)
    if does == "lose the port" and not os.environ.get("STRANGER"):
        # A process of somebody else listens on the port and answers; this one finds that out a little later.
        subprocess.Popen([sys.executable, "-m", "server.main"] + sys.argv[1:], start_new_session=True,
                         env=dict(os.environ, STRANGER="1"))
        time.sleep(3)
        sys.exit(who + " stand-in: address already in use")
'''

QA_SEED = QA_NOTE + '''
note("seed", db=os.environ["APP_DB_PATH"])
misbehave("seed")
open(os.environ["APP_DB_PATH"], "w").write("seeded")
'''

QA_API = QA_NOTE + '''
note("stranger" if os.environ.get("STRANGER") else "api", db=os.environ["APP_DB_PATH"],
     holds=open(os.environ["APP_DB_PATH"]).read(), port=int(sys.argv[1]))
misbehave("api")
''' + SERVER

# The frontend dev server: proxies /api to E2E_API_URL, as app/frontend/vite.config.ts does.
QA_VITE = QA_NOTE + '''
from http.server import BaseHTTPRequestHandler, HTTPServer
host, port = (sys.argv[sys.argv.index(flag) + 1] for flag in ("--host", "--port"))
note("web", api=os.environ["E2E_API_URL"], port=int(port))

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(urllib.request.urlopen(os.environ["E2E_API_URL"] + self.path).read()
                         if self.path.startswith("/api") else b"<html></html>")
    def log_message(self, *args):
        pass

HTTPServer((host, int(port)), Handler).serve_forever()
'''

# The root Playwright: reads the API through QA_BASE_URL, then sleeps and exits as the file playwright-does says.
QA_LOCAL_PLAYWRIGHT = QA_NOTE + '''
base = os.environ["QA_BASE_URL"]
note("playwright", args=sys.argv[1:], cwd=os.getcwd(), base=base, html=os.environ.get("PLAYWRIGHT_HTML_OPEN"),
     health=json.load(urllib.request.urlopen(base + "/api/health")))
does = json.load(open("playwright-does"))
time.sleep(does["sleep"])
sys.exit(does["exit"])
'''

PYPROJECT = '''
[project]
name = "fixture"
version = "0.1.0"
requires-python = ">=3.11"
dependencies = ["fastapi==0.115.6", "uvicorn[standard]==0.34.0"]

[dependency-groups]
dev = [{dev}]
'''


class Result:
    def __init__(self, proc):
        self.code, self.out, self.err = proc.returncode, proc.stdout, proc.stderr

    def __repr__(self):
        return "exit {}\n{}{}".format(self.code, self.out, self.err)


class Workspace:
    def __init__(self):
        self.root = os.path.realpath(tempfile.mkdtemp(prefix="harness-contract-"))
        os.makedirs(self.path("harness"))
        for script in glob.glob(os.path.join(HARNESS, "*.py")):
            shutil.copy(script, self.path("harness"))

    def close(self):
        shutil.rmtree(self.root)

    def path(self, rel):
        return os.path.join(self.root, *rel.split("/"))

    def write(self, rel, text):
        os.makedirs(os.path.dirname(self.path(rel)), exist_ok=True)
        with open(self.path(rel), "w", encoding="utf-8") as fh:
            fh.write(text if isinstance(text, str) else json.dumps(text))

    def write_bin(self, rel, template, **values):
        self.write(rel, template.format(python=sys.executable, **values))
        os.chmod(self.path(rel), os.stat(self.path(rel)).st_mode | stat.S_IXUSR)

    def read(self, rel):
        with open(self.path(rel), encoding="utf-8") as fh:
            return fh.read()

    def exists(self, rel):
        return os.path.exists(self.path(rel))

    def remove(self, rel):
        os.remove(self.path(rel))

    def environ(self, extra=None):
        """This process's environment with bin/ first on PATH and no harness settings; extra adds or replaces."""
        env = {k: v for k, v in os.environ.items() if not k.startswith(("HARNESS_", "REQ_PLUGIN", "PYTEST_"))}
        env["PATH"] = self.path("bin") + os.pathsep + env["PATH"]
        return dict(env, **(extra or {}))

    def run(self, script, *args, env=None):
        """Run harness/<script> the way an agent does, from the repo root; env adds or replaces variables."""
        return Result(subprocess.run([sys.executable, "harness/" + script] + list(args), cwd=self.root,
                                     env=self.environ(env), stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True,
                                     timeout=300))

    # --- the app fixture -------------------------------------------------------------------

    def add_app(self):
        """A brownfield app like the Station Cards one: no ruff, no lint script, no dev Playwright, its own theme."""
        if not REAL_UV:
            raise RuntimeError("uv is not on PATH; it is a harness prerequisite (python3 harness/preflight.py)")
        self.write_bin("bin/uv", UV_SHIM, uv=REAL_UV)
        self.write("app/backend/.python-version", "3.12\n")
        self.write("app/backend/uv.lock", "version = 1\n")
        self.pyproject('"pytest==8.3.4"')
        self.write("app/backend/server/__init__.py", "")
        self.write("app/backend/server/seed.py", 'import os\nopen(os.environ["APP_DB_PATH"], "w").close()\n')
        self.write("app/backend/server/main.py", SERVER)
        self.routes()
        self.backend_tests("""
            @pytest.mark.req("R1-01")
            def test_legacy():
                pass
        """)
        self.package()
        self.write("app/frontend/package-lock.json", {"lockfileVersion": 3})
        self.write("app/frontend/src/index.css", ":root { --background: 0 0% 100%; }\n")
        self.write_bin("app/frontend/node_modules/.bin/vitest", VITEST)
        self.vitest(("SG-02 legacy screen", "passed"))

    def pyproject(self, dev):
        self.write("app/backend/pyproject.toml", PYPROJECT.format(dev=dev))

    def package(self, scripts=None, dev=None):
        build = {"build": "mkdir -p dist && echo ok > dist/index.html"}
        self.write("app/frontend/package.json", {
            "name": "fixture-web", "version": "0.1.0", "scripts": dict(build, **(scripts or {})),
            "dependencies": {"react": "18.3.1"}, "devDependencies": dict({"vitest": "2.1.8"}, **(dev or {}))})

    def routes(self, **changes):
        """The API's answers; routes(roles=[404, None]) replaces one, the rest stay healthy."""
        routes = dict({"health": [200, {"status": "ok"}], "roles": [200, [{"id": "santa"}]],
                       "session": [200, {"token": "t"}]}, **changes)
        self.write("app/backend/routes.json", {"GET /api/health": routes["health"], "GET /api/roles": routes["roles"],
                                               "POST /api/session": routes["session"]})

    def backend_tests(self, body):
        self.write("app/backend/tests/test_app.py", "import pytest\n" + textwrap.dedent(body))

    def vitest(self, *cases):
        self.write("app/frontend/vitest-cases.json", [list(c) for c in cases])

    def add_qa_suite(self):
        """The standalone QA Playwright suite at the repo root; returns the trace file it leaves when run."""
        trace = "qa-suite-ran"
        self.write("playwright.config.ts", 'export default { testDir: "./app/tests" };\n')
        self.write("app/tests/specs/home.spec.ts", "// QA spec\n")
        self.write_bin("node_modules/.bin/playwright", QA_PLAYWRIGHT, trace=self.path(trace))
        return trace

    def add_dev_playwright(self):
        self.write("app/frontend/playwright.config.ts", 'export default { testDir: "e2e" };\n')
        self.write_bin("app/frontend/node_modules/.bin/playwright", PLAYWRIGHT)

    def add_local_qa(self):
        """What harness/qa_run.py starts: the seed, the API, the frontend dev server and the root Playwright."""
        self.write("app/backend/server/seed.py", QA_SEED)
        self.write("app/backend/server/main.py", QA_API)
        self.package(scripts={"dev": "vite"})
        for rel, code in (("app/frontend/node_modules/.bin/vite", QA_VITE),
                          ("node_modules/.bin/playwright", QA_LOCAL_PLAYWRIGHT)):
            self.write_bin(rel, "#!{python}\n{code}", code=code)
        self.playwright_does()

    def playwright_does(self, exit=0, sleep=0):
        self.write("playwright-does", {"exit": exit, "sleep": sleep})

    def backend_does(self, **does):
        """Make the seed or the API stand-in misbehave: "fail", "hang", "ignore SIGTERM" or "lose the port"."""
        self.write("app/backend/stand-ins-do", does)
