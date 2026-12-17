"""A throwaway repository for the harness CLI contract tests.

Each Workspace is a temp directory with a copy of harness/*.py and, on request, a minimal app that
honours the run contract. The scripts run as subprocesses, so the tests see what an agent sees: exit
code, stdout, stderr and written files. Real python, npm, npx and pytest run; what stands in is the world
outside the harness: `uv` (a shim that hands pytest to the real uv), the API server (stdlib HTTP)
and the `vitest` and `playwright` binaries, which write the JSON those tools' reporters write.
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

    def run(self, script, *args, env=None):
        """Run harness/<script> the way an agent does, from the repo root; env adds or replaces variables."""
        extra = env or {}
        env = {k: v for k, v in os.environ.items() if not k.startswith(("HARNESS_", "REQ_PLUGIN", "PYTEST_"))}
        env["PATH"] = self.path("bin") + os.pathsep + env["PATH"]
        env.update(extra)
        return Result(subprocess.run([sys.executable, "harness/" + script] + list(args), cwd=self.root, env=env,
                                     stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, timeout=300))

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
