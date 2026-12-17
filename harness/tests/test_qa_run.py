"""Contract of the local QA run: harness/qa_run.py, and the two config files it steers. Run from the repo root:

    python3 -m unittest discover -s harness/tests

The config tests load this repo's own playwright.config.ts and vite.config.ts, with stand-ins for the packages
they import.
"""
import json
import os
import re
import signal
import subprocess
import sys
import time
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from workspace import HARNESS, Workspace  # noqa: E402

REPO = os.path.dirname(HARNESS)


def running(pid):
    try:
        os.kill(pid, 0)
        return True
    except ProcessLookupError:
        return False


class ConfigFiles(unittest.TestCase):
    def setUp(self):
        self.ws = Workspace()
        self.addCleanup(self.ws.close)
        for package, code in (("@playwright/test", "export const defineConfig = (c) => c, devices = {};"),
                              ("vite", "export const defineConfig = (c) => c;"),
                              ("@vitejs/plugin-react", "export default () => ({});")):
            self.ws.write("node_modules/{}/package.json".format(package), {"type": "module", "exports": "./index.js"})
            self.ws.write("node_modules/{}/index.js".format(package), code)

    def load(self, rel, show="config", **variables):
        """`show`, a JavaScript expression over the file's `config`, with only the given variables of the two set."""
        with open(os.path.join(REPO, rel), encoding="utf-8") as fh:
            code = re.sub(r"(\w+): string(?=[,)])", r"\1", fh.read())  # Node 20 cannot read type annotations
        self.ws.write("config.mjs", code)
        env = {k: v for k, v in os.environ.items() if k not in ("QA_BASE_URL", "E2E_API_URL")}
        script = ("globalThis.__dirname = process.cwd(); const config = (await import('./config.mjs')).default; "
                  "console.log(JSON.stringify({}))".format(show))
        proc = subprocess.run(["node", "--input-type=module", "-e", script], cwd=self.ws.root, env=dict(env, **variables),
                              stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        self.assertEqual(proc.returncode, 0, proc.stderr)
        return json.loads(proc.stdout)

    def test_playwright_targets_the_deployed_demo_unless_qa_base_url_is_set(self):
        self.assertEqual(self.load("playwright.config.ts")["use"]["baseURL"], "https://santa-hall.onrender.com/")
        self.assertEqual(self.load("playwright.config.ts", QA_BASE_URL="http://127.0.0.1:4321")["use"]["baseURL"],
                         "http://127.0.0.1:4321")

    def test_every_spec_runs_once_and_the_ones_that_write_for_good_run_last(self):
        specs = sorted(os.path.join(folder, name) for folder, _, names in os.walk(os.path.join(REPO, "app/tests/specs"))
                       for name in names)
        runs = self.load("playwright.config.ts", "config.projects.map((p) => {}.filter((file) => "
                         "(!p.testMatch || p.testMatch.test(file)) && !p.testIgnore?.test(file)))".format(json.dumps(specs)))
        order = [spec for project in runs for spec in project]
        self.assertEqual(sorted(order), specs)
        writes = [spec.endswith("-writes.spec.ts") for spec in order]
        self.assertIn(True, writes)
        self.assertEqual(writes, sorted(writes), "a spec that reads the seeded data runs after one that changes it")

    def test_the_dev_proxy_targets_port_8000_unless_e2e_api_url_is_set(self):
        default = self.load("app/frontend/vite.config.ts")["server"]
        self.assertEqual(default, {"port": 5173, "proxy": {"/api": "http://127.0.0.1:8000"}})
        wired = self.load("app/frontend/vite.config.ts", E2E_API_URL="http://127.0.0.1:4321")["server"]
        self.assertEqual(wired, {"port": 5173, "proxy": {"/api": "http://127.0.0.1:4321"}})


class LocalQaRun(unittest.TestCase):
    def setUp(self):
        self.ws = Workspace()
        self.addCleanup(self.ws.close)
        self.ws.add_app()
        self.ws.add_local_qa()
        os.mkdir(self.ws.path("tmp"))
        self.env = {"QA_TRACE": self.ws.path("trace"), "TMPDIR": self.ws.path("tmp")}

    def trace(self):
        """What each stand-in was given, by name."""
        return {line["who"]: line for line in map(json.loads, self.ws.read("trace").splitlines())}

    def test_playwright_runs_against_a_fresh_app_on_free_ports(self):
        result = self.ws.run("qa_run.py", env=self.env)
        self.assertEqual(result.code, 0, result)
        seen = self.trace()
        self.assertEqual(seen["seed"]["db"], seen["api"]["db"])
        self.assertEqual(seen["api"]["holds"], "seeded")
        self.assertEqual(seen["web"]["api"], "http://127.0.0.1:{}".format(seen["api"]["port"]))
        self.assertEqual(seen["playwright"]["base"], "http://127.0.0.1:{}".format(seen["web"]["port"]))
        self.assertFalse({seen["api"]["port"], seen["web"]["port"]} & {8000, 5173}, "the ports of the dev servers")
        self.assertEqual(seen["playwright"]["health"], {"status": "ok"})
        self.assertEqual(seen["playwright"]["cwd"], self.ws.root)
        self.assertEqual(seen["playwright"]["html"], "never", "a served HTML report would keep the servers running")

    def test_arguments_go_to_playwright_after_a_default_of_one_worker(self):
        self.ws.run("qa_run.py", "app/tests/specs/api", "--workers=3", env=self.env)
        self.assertEqual(self.trace()["playwright"]["args"],
                         ["test", "--workers=1", "app/tests/specs/api", "--workers=3"])

    def test_the_npm_script_runs_it_and_passes_arguments_through(self):
        with open(os.path.join(REPO, "package.json"), encoding="utf-8") as fh:
            self.ws.write("package.json", {"scripts": json.load(fh)["scripts"]})
        self.ws.playwright_does(exit=4)
        proc = subprocess.run(["npm", "run", "test:qa:local", "--", "--grep", "TC-042"], cwd=self.ws.root,
                              env=self.ws.environ(self.env), stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
        self.assertEqual(proc.returncode, 4, proc.stdout)
        self.assertEqual(self.trace()["playwright"]["args"][-2:], ["--grep", "TC-042"])

    def test_the_developer_database_is_never_used(self):
        self.ws.write("app/backend/station_cards.db", "the developer's data")
        result = self.ws.run("qa_run.py", env=dict(self.env, APP_DB_PATH=self.ws.path("app/backend/station_cards.db")))
        self.assertEqual(result.code, 0, result)
        self.assertEqual(self.ws.read("app/backend/station_cards.db"), "the developer's data")
        self.assertTrue(self.trace()["api"]["db"].startswith(self.ws.path("tmp") + os.sep))

    def assert_torn_down(self):
        """Nothing the run started is alive and its temporary directory is gone."""
        alive = [who for who, line in self.trace().items() if running(line["pid"])]
        self.assertEqual(alive, [])
        self.assertEqual([f for f in os.listdir(self.ws.path("tmp")) if f.startswith("qa-run-")], [])

    def test_playwrights_exit_code_is_the_runs_and_everything_is_torn_down(self):
        for code in (0, 1, 3):
            self.ws.playwright_does(exit=code)
            result = self.ws.run("qa_run.py", env=self.env)
            self.assertEqual(result.code, code, result)
            self.assert_torn_down()

    def interrupt(self, sent, when):
        """Start a run, send it the signal once the named stand-in has started, and return its exit code."""
        if self.ws.exists("trace"):
            self.ws.remove("trace")
        proc = subprocess.Popen([sys.executable, "harness/qa_run.py"], cwd=self.ws.root,
                                env=self.ws.environ(self.env), stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        deadline = time.time() + 60
        while time.time() < deadline and not (self.ws.exists("trace") and when in self.trace()):
            time.sleep(0.1)
        proc.send_signal(sent)
        return proc.wait(timeout=60)

    def test_a_run_interrupted_while_playwright_runs_is_torn_down(self):
        self.ws.playwright_does(sleep=60)
        for sent, code in ((signal.SIGINT, 130), (signal.SIGTERM, 143), (signal.SIGHUP, 129)):
            self.assertEqual(self.interrupt(sent, when="playwright"), code)
            self.assert_torn_down()

    def test_a_run_interrupted_while_the_app_starts_is_torn_down(self):
        for who in ("seed", "api"):
            self.ws.backend_does(**{who: "hang"})
            self.assertEqual(self.interrupt(signal.SIGTERM, when=who), 143)
            self.assertNotIn("playwright", self.trace())
            self.assert_torn_down()

    def test_a_server_that_ignores_sigterm_is_killed(self):
        self.ws.backend_does(api="ignore SIGTERM")
        result = self.ws.run("qa_run.py", env=self.env)
        self.assertEqual(result.code, 0, result)
        self.assert_torn_down()

    def test_an_app_that_does_not_start_is_exit_2_with_its_output(self):
        for who in ("seed", "api"):
            self.ws.backend_does(**{who: "fail"})
            result = self.ws.run("qa_run.py", env=self.env)
            self.assertEqual(result.code, 2, result)
            self.assertIn(who + " stand-in: cannot start", result.err)
            self.assertNotIn("playwright", self.trace())
            self.assert_torn_down()

    def test_a_stranger_answering_on_the_port_is_not_taken_for_the_app(self):
        self.ws.backend_does(api="lose the port")
        result = self.ws.run("qa_run.py", env=self.env)
        os.kill(self.trace()["stranger"]["pid"], signal.SIGKILL)
        self.assertEqual(result.code, 2, result)
        self.assertIn("address already in use", result.err)
        self.assertNotIn("playwright", self.trace())

    def test_a_missing_tool_is_exit_2(self):
        result = self.ws.run("qa_run.py", env=dict(self.env, PATH=self.ws.path("bin")))  # holds uv only
        self.assertEqual(result.code, 2, result)
        self.assertIn("is not on PATH", result.err)
        self.assertFalse(self.ws.exists("trace"), "nothing may start")

    def test_missing_packages_are_exit_2_with_the_command_to_run(self):
        for rel, command in (("node_modules", "`npm ci`"), ("app/frontend/node_modules", "`npm ci` in app/frontend")):
            os.rename(self.ws.path(rel), self.ws.path("moved"))
            result = self.ws.run("qa_run.py", env=self.env)
            os.rename(self.ws.path("moved"), self.ws.path(rel))
            self.assertEqual(result.code, 2, result)
            self.assertIn(command, result.err)
            self.assertFalse(self.ws.exists("trace"), "nothing may start")


if __name__ == "__main__":
    unittest.main()
