"""Run every dev suite of the app, map passing tests to IDs, and overwrite output/test-report.md.

Stdlib only, Python 3.9-safe (runs under the system python3).

    python3 harness/verify.py                         # full run; exit 0 = green
    python3 harness/verify.py --slice S1 --ids US-1.1,US-1.2

IDs are story or requirement IDs (harness/req_ids.py). Tests without one (untagged, or tagged with
an older scheme) run and gate like any other; the report only counts them.

Suites, in order:
- pins: a Python version is pinned (app/backend/.python-version, or `requires-python = "==..."`),
  pyproject.toml pins every dependency with `==`, package.json pins every dependency to an exact
  version, and uv.lock and package-lock.json exist.
- backend ruff (`uv run ruff check .`; skipped when pyproject.toml does not declare ruff) and
  backend pytest (with harness/req_plugin.py).
- frontend ESLint (`npm run lint`; skipped when package.json has no `lint` script), frontend Vitest
  (JSON reporter), frontend production build.
- design tokens: every token in output/spec/tokens.json is declared with its value in a :root rule
  under app/frontend/src/ (harness/design_tokens.py, which says when this is skipped).
- smoke: seed a fresh SQLite file, start uvicorn on a free local port, call GET /api/health, check
  that app/frontend/dist/index.html exists. When GET /api/roles answers 200, also POST /api/session
  with the first role; when it answers 404, the app has no role picker and both are skipped.
- e2e Playwright: against that same server, `npx playwright test` in app/frontend with
  E2E_API_URL, E2E_WEB_PORT and E2E_SCREENS_DIR set; the screen checks save their screenshots to
  output/screens/, which is emptied first. Skipped when app/frontend/ has no playwright.config.*.
  Then the server stops.
The standalone QA Playwright suite (playwright.config.ts at the repo root) is not run here.
Green = every suite passes or is skipped, and every --ids ID has at least one passing tagged test
(pytest, Vitest or Playwright). Exit codes: 0 green, 1 red, 2 cannot run (bad arguments, no app/).
Prints one status line; the details, including why a suite was skipped, are in the report.
"""
import argparse
import glob
import json
import os
import re
import socket
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from req_ids import ID_RE, id_key  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HARNESS = os.path.join(ROOT, "harness")
BACKEND = os.path.join(ROOT, "app", "backend")
FRONTEND = os.path.join(ROOT, "app", "frontend")
REPORT = os.path.join(ROOT, "output", "test-report.md")
SCREENS = os.path.join(ROOT, "output", "screens")
# The run's inputs, relative to INPUT_ROOT. HARNESS_INPUT overrides the root.
INPUT_ROOT = os.environ.get("HARNESS_INPUT", os.path.join(ROOT, "docs"))
REQUIREMENT_FILES = ("requirements.md",)
INPUT_PATHS = REQUIREMENT_FILES + ("prototype", "stories")  # prototype/ holds app/ and screens/; stories/ holds the epic stories
PROTOTYPE = os.path.join(INPUT_ROOT, "prototype")
TIMEOUT = 900
SMOKE_START_TIMEOUT = 60


def run(cmd, cwd, env=None):
    """Run cmd, return (exit code, combined output). Missing binary -> 127."""
    try:
        proc = subprocess.run(cmd, cwd=cwd, env=env, stdout=subprocess.PIPE,
                              stderr=subprocess.STDOUT, text=True, timeout=TIMEOUT)
        return proc.returncode, proc.stdout
    except FileNotFoundError as exc:
        return 127, str(exc)
    except subprocess.TimeoutExpired as exc:
        return 124, "timed out after {}s\n{}".format(TIMEOUT, exc.output or "")


def tail(text, lines=25):
    return "\n".join((text or "").strip().splitlines()[-lines:])


def spec_ids():
    """IDs of the active working spec: the `## <ID>` headings of output/spec/requirements.md."""
    spec = os.path.join(ROOT, "output", "spec", "requirements.md")
    if not os.path.exists(spec):
        return set()
    return set(re.findall(r"^#+\s*(" + ID_RE.pattern + ")", open(spec, encoding="utf-8").read(), re.M))


def suite(name, status, tests=None, note=""):
    return {"name": name, "status": status, "tests": tests or [], "note": note}


TOML_STRING = r"\"[^\"\n]*\"|'[^'\n]*'"
TOML_ITEM = r"#[^\n]*|\{[^}]*\}|" + TOML_STRING  # a comment, an inline table or a string


def array_items(text, key):
    """Strings of a TOML array `key = [ ... ]` (good enough for pyproject dependency lists)."""
    items = []
    for m in re.finditer(r"^\s*%s\s*=\s*\[((?:%s|[\s,])*)\]" % (re.escape(key), TOML_ITEM), text, re.M):
        items += [i[1:-1] for i in re.findall(TOML_ITEM, m.group(1)) if i[0] in "\"'"]
    return items


def toml_table(text, name):
    m = re.search(r"^\[%s\][ \t]*(?:#[^\n]*)?$(.*?)(?=^\[|\Z)" % re.escape(name), text, re.M | re.S)
    return m.group(1) if m else ""


def backend_dependencies(text):
    """Every requirement string of pyproject.toml: runtime, extras, dependency groups and uv dev dependencies."""
    deps = array_items(toml_table(text, "project"), "dependencies")
    for name in ("project.optional-dependencies", "dependency-groups"):
        table = toml_table(text, name)
        for group in re.findall(r"^\s*([\w.-]+)\s*=\s*\[", table, re.M):
            deps += array_items(table, group)
    return deps + array_items(toml_table(text, "tool.uv"), "dev-dependencies")


def pinned(requirement):
    """True for `name==1.2.3`, with or without extras and an environment marker; False for ranges and `==1.*`."""
    return bool(re.search(r"==\s*[\w.+!-]+$", requirement.split(";")[0].strip()))


def read_pyproject():
    path = os.path.join(BACKEND, "pyproject.toml")
    return open(path, encoding="utf-8").read() if os.path.exists(path) else None


def read_package():
    path = os.path.join(FRONTEND, "package.json")
    return json.load(open(path, encoding="utf-8")) if os.path.exists(path) else None


def run_pins():
    problems = []
    text = read_pyproject()
    if text is None:
        problems.append("app/backend/pyproject.toml missing")
    else:
        pv = os.path.join(BACKEND, ".python-version")
        version = open(pv).read().strip() if os.path.exists(pv) else ""
        if not (re.search(r"^(?:[a-z]+[-@]?|==)?\d+\.\d+[\w.+-]*\s*$", version, re.M)  # 3.12, 3.12.4, cpython-3.12
                or re.search(r"^requires-python\s*=\s*[\"']\s*==\s*\d+\.\d+", toml_table(text, "project"), re.M)):
            problems.append("no pinned Python version: app/backend/.python-version holds none and "
                            "requires-python in pyproject.toml is not an == version")
        loose = [d for d in backend_dependencies(text) if not pinned(d)]
        if loose:
            problems.append("backend dependencies not pinned with ==: " + ", ".join(loose))
        if not os.path.exists(os.path.join(BACKEND, "uv.lock")):
            problems.append("app/backend/uv.lock missing")
    pkg = read_package()
    if pkg is None:
        problems.append("app/frontend/package.json missing")
    else:
        loose = ["{}@{}".format(k, v) for sect in ("dependencies", "devDependencies")
                 for k, v in (pkg.get(sect) or {}).items() if not re.fullmatch(r"\d+\.\d+\.\d+(-[\w.]+)?", v)]
        if loose:
            problems.append("frontend dependencies not pinned to an exact version: " + ", ".join(loose))
        if not os.path.exists(os.path.join(FRONTEND, "package-lock.json")):
            problems.append("app/frontend/package-lock.json missing")
    return suite("pins", "failed" if problems else "passed", note="\n".join(problems))


def run_ruff():
    name = "backend ruff"
    if not os.path.isdir(BACKEND):
        return suite(name, "missing", note="app/backend/ not found")
    if not any(re.match(r"ruff(?![\w.-])", d, re.I) for d in backend_dependencies(read_pyproject() or "")):
        return suite(name, "skipped", note="app/backend/pyproject.toml does not declare ruff")
    code, text = run(["uv", "run", "ruff", "check", "."], BACKEND)
    return suite(name, "passed" if code == 0 else "failed",
                 note="" if code == 0 else "uv run ruff check . exit {}:\n{}".format(code, tail(text, 40)))


def run_eslint():
    name = "frontend ESLint"
    if "lint" not in ((read_package() or {}).get("scripts") or {}):
        return suite(name, "skipped", note="app/frontend/package.json has no `lint` script")
    code, text = run(["npm", "run", "lint"], FRONTEND)
    return suite(name, "passed" if code == 0 else "failed",
                 note="" if code == 0 else "npm run lint exit {}:\n{}".format(code, tail(text, 40)))


def run_tokens():
    import design_tokens  # imported here: design_tokens imports this module for PROTOTYPE
    status, lines = design_tokens.check()
    return suite("design tokens", status, note="" if status == "passed" else "\n".join(lines))


def run_pytest(tmp):
    name = "backend pytest"
    if not os.path.isdir(BACKEND):
        return suite(name, "missing", note="app/backend/ not found")
    out = os.path.join(tmp, "pytest.json")
    env = dict(os.environ, REQ_PLUGIN_OUT=out,
               PYTHONPATH=os.pathsep.join(p for p in [HARNESS, os.environ.get("PYTHONPATH")] if p))
    code, text = run(["uv", "run", "pytest", "-q", "-p", "req_plugin"], BACKEND, env)
    tests = json.load(open(out)) if os.path.exists(out) else []
    for t in tests:
        t["file"] = t["id"].split("::")[0]
    if code == 5:
        return suite(name, "failed", tests, "no tests collected")
    if code not in (0, 1) or (code == 1 and not any(t["outcome"] == "failed" for t in tests)):
        return suite(name, "failed", tests, "pytest exit {}:\n{}".format(code, tail(text)))
    return suite(name, "passed" if code == 0 else "failed", tests)


def npm_install():
    if os.path.isdir(os.path.join(FRONTEND, "node_modules")):
        return 0, ""
    lock = os.path.exists(os.path.join(FRONTEND, "package-lock.json"))
    return run(["npm", "ci" if lock else "install"], FRONTEND)


def js_message(messages):
    """First lines of a Vitest failure, without stack frames from node_modules."""
    lines = [l for l in "\n".join(messages or []).splitlines() if "node_modules" not in l]
    return "\n".join(lines[:30])


def run_vitest(tmp):
    name = "frontend Vitest"
    out = os.path.join(tmp, "vitest.json")
    code, text = run(["npx", "vitest", "run", "--reporter=json", "--outputFile=" + out], FRONTEND)
    if not os.path.exists(out):
        return suite(name, "failed", note="vitest exit {}, no JSON report:\n{}".format(code, tail(text)))
    data = json.load(open(out))
    tests = []
    for f in data.get("testResults", []):
        rel = os.path.relpath(f.get("name", ""), FRONTEND)
        cases = f.get("assertionResults", [])
        for c in cases:
            full = c.get("fullName") or " ".join(c.get("ancestorTitles", []) + [c.get("title", "")])
            outcome = {"passed": "passed", "failed": "failed"}.get(c.get("status"), "skipped")
            tests.append({"id": "{} > {}".format(rel, full), "file": rel,
                          "reqs": sorted(set(ID_RE.findall(full))), "outcome": outcome,
                          "message": js_message(c.get("failureMessages"))})
        if f.get("status") == "failed" and not any(c.get("status") == "failed" for c in cases):
            tests.append({"id": rel, "file": rel, "reqs": [], "outcome": "failed",
                          "message": (f.get("message") or "file failed to run")[-1500:]})
    failed = code != 0 or any(t["outcome"] == "failed" for t in tests)
    note = "" if tests or not failed else "vitest exit {}:\n{}".format(code, tail(text))
    return suite(name, "failed" if failed else "passed", tests, note)


def run_build():
    code, text = run(["npm", "run", "build"], FRONTEND)
    return suite("frontend build", "passed" if code == 0 else "failed",
                 note="" if code == 0 else "npm run build exit {}:\n{}".format(code, tail(text)))


def http(method, url, body=None):
    """Return (status, parsed JSON or None). Connection errors -> (0, None)."""
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(url, data=data, method=method,
                                 headers={"Content-Type": "application/json"} if data else {})
    try:
        with urllib.request.urlopen(req, timeout=10) as resp:
            status, raw = resp.status, resp.read()
    except urllib.error.HTTPError as exc:
        status, raw = exc.code, exc.read()
    except (urllib.error.URLError, OSError):
        return 0, None
    try:
        return status, json.loads(raw or b"null")
    except ValueError:
        return status, None


def free_port():
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        return sock.getsockname()[1]


def smoke_steps(base):
    """Yield (step, result, detail) against a running server, result being ok, FAIL or skip; stop at the first FAIL."""
    status, _ = http("GET", base + "/api/health")
    yield "GET /api/health", "ok" if status == 200 else "FAIL", "status {}".format(status)
    status, roles = http("GET", base + "/api/roles")
    if status == 404:
        yield "GET /api/roles, POST /api/session", "skip", "GET /api/roles answered 404: the app has no role picker"
        return
    ok = status == 200 and isinstance(roles, list) and bool(roles) and isinstance(roles[0], dict) and "id" in roles[0]
    yield "GET /api/roles", "ok" if ok else "FAIL", "status {}, {}".format(
        status, "{} roles".format(len(roles)) if isinstance(roles, list) else "not a JSON list")
    status, session = http("POST", base + "/api/session", {"role_id": roles[0]["id"]})
    token = isinstance(session, dict) and bool(session.get("token"))
    yield "POST /api/session", "ok" if status == 200 and token else "FAIL", "status {}, {}".format(
        status, "token present" if token else "no token")


def playwright_tests(report):
    """Flatten Playwright's JSON report into the suite test list."""
    tests = []

    def walk(node, titles):
        for spec in node.get("specs", []):
            path = titles + [spec.get("title", "")]
            full = " > ".join(t for t in path if t)
            rel = spec.get("file") or node.get("file") or ""
            for t in spec.get("tests", []) or [{}]:
                results = t.get("results") or []
                last = results[-1] if results else {}
                status = t.get("status") or ("expected" if spec.get("ok") else "unexpected")
                outcome = {"expected": "passed", "flaky": "passed", "skipped": "skipped"}.get(status, "failed")
                err = (last.get("error") or {}).get("message") or ""
                project = t.get("projectName") or ""
                tests.append({"id": "{} > {}{}".format(rel, full, " [{}]".format(project) if project else ""),
                              "file": rel, "reqs": sorted(set(ID_RE.findall(full))), "outcome": outcome,
                              "message": re.sub(r"\x1b\[[0-9;]*m", "", err)[-1500:]})
        for child in node.get("suites", []):
            walk(child, titles + ([child.get("title", "")] if child.get("title") != child.get("file") else []))

    for top in report.get("suites", []):
        walk(top, [])
    for err in report.get("errors", []):
        tests.append({"id": "playwright", "file": "", "reqs": [], "outcome": "failed",
                      "message": re.sub(r"\x1b\[[0-9;]*m", "", err.get("message", ""))[-1500:]})
    return tests


def e2e_configured():
    return bool(glob.glob(os.path.join(FRONTEND, "playwright.config.*")))


def run_e2e(tmp, base):
    """Playwright screen checks against the running API; screenshots go to output/screens/."""
    name = "e2e Playwright"
    os.makedirs(SCREENS, exist_ok=True)
    for old in glob.glob(os.path.join(SCREENS, "*.png")):
        os.remove(old)
    out = os.path.join(tmp, "playwright.json")
    env = dict(os.environ, CI="1", E2E_API_URL=base, E2E_WEB_PORT=str(free_port()), E2E_SCREENS_DIR=SCREENS,
               PLAYWRIGHT_JSON_OUTPUT_NAME=out)
    code, text = run(["npx", "playwright", "test", "--reporter=json"], FRONTEND, env)
    if not os.path.exists(out):
        return suite(name, "failed", note="playwright exit {}, no JSON report:\n{}".format(code, tail(text)))
    tests = playwright_tests(json.load(open(out)))
    shots = sorted(os.path.basename(f) for f in glob.glob(os.path.join(SCREENS, "*.png")))
    failed = code != 0 or any(t["outcome"] == "failed" for t in tests)
    notes = []
    if not tests:
        failed = True
        notes.append("no Playwright tests ran")
    if not shots:
        failed = True
        notes.append("no screenshots in output/screens/ (each screen check saves one per viewport)")
    if failed and not notes and not any(t["outcome"] == "failed" for t in tests):
        notes.append("playwright exit {}:\n{}".format(code, tail(text)))
    result = suite(name, "failed" if failed else "passed", tests, "\n".join(notes))
    result["screens"] = shots
    return result


def run_server_suites(tmp):
    """Seed a fresh database, start one API server, run the smoke steps and then Playwright against it."""
    name = "smoke"
    if e2e_configured():
        e2e = suite("e2e Playwright", "failed", note="not run: the smoke check failed")
    else:
        e2e = suite("e2e Playwright", "skipped", note="app/frontend/ has no playwright.config.*")
    if not os.path.isdir(BACKEND):
        return [suite(name, "missing", note="app/backend/ not found"), e2e]
    env = dict(os.environ, APP_DB_PATH=os.path.join(tmp, "smoke.db"))
    lines = []
    code, text = run(["uv", "run", "python", "-m", "server.seed"], BACKEND, env)
    lines.append("{} uv run python -m server.seed: exit {}".format("ok  " if code == 0 else "FAIL", code))
    if code != 0:
        return [suite(name, "failed", note="\n".join(lines) + "\n" + tail(text)), e2e]
    port = free_port()
    base = "http://127.0.0.1:{}".format(port)
    log_path = os.path.join(tmp, "uvicorn.log")
    dist = os.path.join(FRONTEND, "dist", "index.html")
    with open(log_path, "w") as log:
        try:
            proc = subprocess.Popen(["uv", "run", "uvicorn", "server.main:app", "--host", "127.0.0.1",
                                     "--port", str(port), "--workers", "1"],
                                    cwd=BACKEND, env=env, stdout=log, stderr=subprocess.STDOUT)
        except FileNotFoundError as exc:
            return [suite(name, "failed", note=str(exc)), e2e]
        try:
            deadline = time.time() + SMOKE_START_TIMEOUT
            while time.time() < deadline and proc.poll() is None and http("GET", base + "/api/health")[0] == 0:
                time.sleep(0.5)
            if proc.poll() is not None or http("GET", base + "/api/health")[0] == 0:
                lines.append("FAIL uvicorn server.main:app did not answer within {}s".format(SMOKE_START_TIMEOUT))
            else:
                lines.append("ok   uvicorn server.main:app started on port {}".format(port))
                for step, result, detail in smoke_steps(base):
                    lines.append("{:<4} {}: {}".format(result, step, detail))
                    if result == "FAIL":
                        break
            lines.append("{} app/frontend/dist/index.html {}".format(
                "ok  " if os.path.exists(dist) else "FAIL", "exists" if os.path.exists(dist) else "missing"))
            if e2e_configured() and not any(l.startswith("FAIL") for l in lines):
                e2e = run_e2e(tmp, base)
        except (KeyError, IndexError, TypeError) as exc:
            lines.append("FAIL unexpected response shape: {!r}".format(exc))
        finally:
            proc.terminate()
            try:
                proc.wait(timeout=10)
            except subprocess.TimeoutExpired:
                proc.kill()
                proc.wait()
    failed = any(l.startswith("FAIL") for l in lines)
    if failed:
        lines += ["", "uvicorn log (tail):", tail(open(log_path).read())]
    smoke = suite(name, "failed" if failed else "passed", note="\n".join(lines) if failed else "")
    smoke["skips"] = [l[len("skip"):].strip() for l in lines if l.startswith("skip")]
    return [smoke, e2e]


def frontend_suites(tmp):
    if not os.path.isdir(FRONTEND):
        return [suite(n, "missing", note="app/frontend/ not found")
                for n in ("frontend ESLint", "frontend Vitest", "frontend build")]
    code, text = npm_install()
    if code != 0:
        note = "npm install failed (exit {}):\n{}".format(code, tail(text))
        return [suite(n, "failed", note=note) for n in ("frontend ESLint", "frontend Vitest", "frontend build")]
    return [run_eslint(), run_vitest(tmp), run_build()]


def counts(s):
    out = {"passed": 0, "failed": 0, "skipped": 0}
    for t in s["tests"]:
        out[t["outcome"]] += 1
    return out


def coverage(suites):
    """ID -> {"passed": {suite: n}, "failed": n, "files": set}; only passing tests count."""
    cov = {}
    for s in suites:
        for t in s["tests"]:
            for rid in t["reqs"]:
                c = cov.setdefault(rid, {"passed": {}, "failed": 0, "files": set()})
                if t["outcome"] == "passed":
                    c["passed"][s["name"]] = c["passed"].get(s["name"], 0) + 1
                    c["files"].add(os.path.basename(t["file"]))
                elif t["outcome"] == "failed":
                    c["failed"] += 1
    return cov


def write_report(suites, cov, active, required, missing_required, green, args):
    stamp = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    lines = ["# Test report", "",
             "status: **{}**".format("green" if green else "red"),
             "run: {} | slice: {} | written by `harness/verify.py`".format(stamp, args.slice or "-"), "",
             "| Suite | Status | Passed | Failed | Skipped |", "| --- | --- | ---: | ---: | ---: |"]
    for s in suites:
        c = counts(s) if s["tests"] else {"passed": "-", "failed": "-", "skipped": "-"}
        lines.append("| {} | {} | {} | {} | {} |".format(s["name"], s["status"], c["passed"], c["failed"], c["skipped"]))

    lines += ["", "## Gate", ""]
    if required:
        lines.append("Required IDs ({}): {}".format(args.slice or "this run", ", ".join(required)))
        lines.append("Without a passing tagged test: {}".format(", ".join(missing_required) or "none"))
    else:
        lines.append("No required IDs given: the gate is the suite status only.")

    lines += ["", "## Failures", ""]
    fails = [(s, t) for s in suites for t in s["tests"] if t["outcome"] == "failed"]
    notes = [s for s in suites if s["note"] and s["status"] != "skipped"]
    if not fails and not notes:
        lines.append("None.")
    for s in notes:
        lines += ["### {} ({})".format(s["name"], s["status"]), "", "```text", s["note"], "```", ""]
    for s, t in fails:
        lines += ["### {}".format(t["id"]), "",
                  "suite: {} | IDs: {}".format(s["name"], ", ".join(t["reqs"]) or "legacy/untagged"), "",
                  "```text", tail(t["message"], 30) or "(no message)", "```", ""]

    skips = [(s["name"], s["note"]) for s in suites if s["status"] == "skipped"]
    skips += [(s["name"], step) for s in suites for step in s.get("skips", [])]
    lines += ["", "## Skipped", ""]
    lines += ["- {}: {}".format(name, why) for name, why in skips] or ["None."]

    lines += ["", "## Coverage by ID (passing tagged tests)", "",
              "| ID | pytest | Vitest | Playwright | Failing | Test files |", "| --- | ---: | ---: | ---: | ---: | --- |"]
    for rid in sorted(active, key=id_key):
        c = cov.get(rid, {"passed": {}, "failed": 0, "files": set()})
        lines.append("| {} | {} | {} | {} | {} | {} |".format(
            rid, c["passed"].get("backend pytest", 0), c["passed"].get("frontend Vitest", 0),
            c["passed"].get("e2e Playwright", 0), c["failed"], ", ".join(sorted(c["files"])) or "**none**"))
    untagged = sum(1 for s in suites for t in s["tests"] if not t["reqs"] and t["outcome"] == "passed")
    lines += ["", "Legacy/untagged passing tests: {}".format(untagged)]
    shots = [f for s in suites for f in s.get("screens", [])]
    lines += ["", "## Screens", "",
              "Saved by the Playwright screen checks to `output/screens/` (the reviewer compares them with "
              "`docs/prototype/screens/` and `output/spec/ux.md`):", ""]
    lines += ["- `{}`".format(f) for f in shots] or ["None."]
    os.makedirs(os.path.dirname(REPORT), exist_ok=True)
    with open(REPORT, "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--slice", help="slice name, recorded in the report")
    ap.add_argument("--ids", default="", help="comma-separated story or requirement IDs that must each have a passing test")
    args = ap.parse_args()
    required = {i.strip() for i in args.ids.split(",") if i.strip()}
    bad = sorted(i for i in required if not ID_RE.fullmatch(i))
    if bad:
        print("verify: ERROR | bad IDs: {}".format(", ".join(bad)))
        return 2
    required = sorted(required, key=id_key)
    if not os.path.isdir(os.path.join(ROOT, "app")):
        print("verify: ERROR | app/ not found")
        return 2

    with tempfile.TemporaryDirectory() as tmp:
        suites = [run_pins(), run_ruff(), run_pytest(tmp)] + frontend_suites(tmp)
        suites.append(run_tokens())
        suites += run_server_suites(tmp)
    cov = coverage(suites)
    missing_required = [i for i in required if not cov.get(i, {}).get("passed")]
    green = all(s["status"] in ("passed", "skipped") for s in suites) and not missing_required
    active = set(required) | set(cov) | spec_ids()
    write_report(suites, cov, active, required, missing_required, green, args)

    parts = []
    for s in suites:
        c = counts(s)
        parts.append("{} {}/{}".format(s["name"], c["passed"], c["passed"] + c["failed"])
                     if s["tests"] else "{} {}".format(s["name"], s["status"]))
    parts.append("IDs covered {}/{}".format(sum(1 for i in active if cov.get(i, {}).get("passed")), len(active)))
    if required:
        parts.append("required missing: {}".format(", ".join(missing_required) or "none"))
    print("verify: {} | {} | output/test-report.md".format("GREEN" if green else "RED", " | ".join(parts)))
    return 0 if green else 1


if __name__ == "__main__":
    sys.exit(main())
