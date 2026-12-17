"""CLI contract of harness/verify.py and the pytest plugin it loads. Run from the repo root:

    python3 -m unittest discover -s harness/tests
"""
import os
import re
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from workspace import Workspace  # noqa: E402


class VerifyContract(unittest.TestCase):
    def setUp(self):
        self.ws = Workspace()
        self.addCleanup(self.ws.close)
        self.ws.add_app()

    def verify(self, *args):
        result = self.ws.run("verify.py", *args)
        self.report = self.ws.read("output/test-report.md") if self.ws.exists("output/test-report.md") else ""
        return result

    def coverage_rows(self):
        """[(ID, pytest, Vitest, Playwright, failing)] as listed in the report's coverage table."""
        table = self.report.split("## Coverage", 1)[1]
        return [tuple(c.strip() for c in line.strip("|").split("|")[:5])
                for line in table.splitlines() if re.match(r"\| [A-Z]+[0-9]*-", line)]

    def suite_status(self, name):
        return re.search(r"^\| %s \| (\w+) \|" % re.escape(name), self.report, re.M).group(1)

    def assertGreen(self, result):
        self.assertEqual(result.code, 0, "{}\n{}".format(result, self.report))
        self.assertTrue(result.out.startswith("verify: GREEN | "), result)
        self.assertIn("status: **green**", self.report)

    def assertRed(self, result):
        self.assertEqual(result.code, 1, "{}\n{}".format(result, self.report))
        self.assertTrue(result.out.startswith("verify: RED | "), result)
        self.assertIn("status: **red**", self.report)

    # --- IDs and coverage ------------------------------------------------------------------

    def test_ids_sort_by_number_stories_first(self):
        result = self.verify("--ids", "NFR-02,FR-ORG-10,US-10.1,US-1.10,FR-CARD-03,US-1.2,FR-ORG-02,NFR-01")
        self.assertRed(result)
        expected = ["US-1.2", "US-1.10", "US-10.1", "FR-CARD-03", "FR-ORG-02", "FR-ORG-10", "NFR-01", "NFR-02"]
        self.assertEqual([row[0] for row in self.coverage_rows()], expected)
        self.assertIn("required missing: " + ", ".join(expected), result.out)

    def test_ids_outside_the_matcher_are_refused(self):
        for bad in ("R1-01", "SG-01", "US-1", "US-1.2.3", "FR-ORG-1"):
            result = self.verify("--ids", "US-1.1," + bad)
            self.assertEqual((result.code, result.out), (2, "verify: ERROR | bad IDs: {}\n".format(bad)))
        self.assertFalse(self.ws.exists("output/test-report.md"))

    def test_report_lists_active_ids_and_counts_legacy_tests(self):
        self.ws.write("docs/requirements.md", "| ID | Text |\n| --- | --- |\n| FR-ORG-09 | Not in this run |\n")
        self.ws.write("output/spec/requirements.md", "# Requirements\n\n## US-1.3\nUS-1.4 is only mentioned.\n\n## R1-05\n")
        self.ws.backend_tests("""
            @pytest.mark.req("R1-01")
            def test_legacy():
                pass

            @pytest.mark.req("SG-07", "US-1.2")
            def test_both():
                pass

            @pytest.mark.req("FR-ORG-01")
            @pytest.mark.parametrize("role", ["santa", "elf"])
            def test_requirement(role):
                pass

            def test_untagged():
                pass

            @pytest.mark.req("R1-02")
            @pytest.mark.skip
            def test_legacy_skipped():
                pass
        """)
        self.ws.vitest(("US-1.2: shows the hall", "passed"), ("SG-02 legacy screen", "passed"))
        result = self.verify("--ids", "US-1.2")
        self.assertGreen(result)
        self.assertEqual(self.coverage_rows(), [
            ("US-1.2", "1", "1", "0", "0"), ("US-1.3", "0", "0", "0", "0"), ("FR-ORG-01", "2", "0", "0", "0")])
        self.assertIn("\nLegacy/untagged passing tests: 3\n", self.report)  # test_legacy, test_untagged, SG-02
        self.assertIn("| backend pytest | passed | 5 | 0 | 1 |", self.report)
        self.assertNotRegex(self.report, r"R1-|SG-")
        self.assertIn("IDs covered 2/3 | required missing: none", result.out)

    def test_an_id_inside_another_tag_is_not_credited(self):
        self.ws.backend_tests("""
            @pytest.mark.req("US-1.2.3", "SG-NFR-01", "R1-FR-ORG-01")
            def test_other_tags():
                pass

            @pytest.mark.parametrize("case", ["US-3.1-santa", "elf-US-3.2", "7-US-3.3"])
            def test_story_in_a_parameter(case):
                pass
        """)
        self.ws.vitest(("US-1.2.3: x", "passed"), ("SG-NFR-02 y", "passed"), ("[US-2.1] and US-2.2.", "passed"))
        self.assertGreen(self.verify())
        self.assertEqual([row[0] for row in self.coverage_rows()], ["US-2.1", "US-2.2", "US-3.1", "US-3.2", "US-3.3"])
        self.assertIn("\nLegacy/untagged passing tests: 3\n", self.report)

    def test_failing_legacy_backend_test_is_red(self):
        self.ws.backend_tests("""
            @pytest.mark.req("R1-01")
            def test_legacy():
                assert False

            @pytest.mark.req("US-1.2")
            def test_new():
                pass
        """)
        self.assertRed(self.verify("--ids", "US-1.2"))
        self.assertIn("### tests/test_app.py::test_legacy", self.report)

    def test_failing_legacy_frontend_test_is_red(self):
        self.ws.vitest(("SG-02 legacy screen", "failed"), ("US-1.2: shows the hall", "passed"))
        self.assertRed(self.verify("--ids", "US-1.2"))
        self.assertIn("SG-02 legacy screen", self.report)

    def test_required_id_without_a_passing_test_is_red(self):
        self.assertRed(self.verify("--ids", "US-1.2"))
        self.assertIn("Without a passing tagged test: US-1.2", self.report)

    # --- optional tools and the QA boundary ------------------------------------------------

    def test_unconfigured_tools_are_skipped_with_a_note(self):
        trace = self.ws.add_qa_suite()
        self.assertGreen(self.verify())
        for name, why in (("backend ruff", "app/backend/pyproject.toml does not declare ruff"),
                          ("frontend ESLint", "app/frontend/package.json has no `lint` script"),
                          ("e2e Playwright", "app/frontend/ has no playwright.config.*")):
            self.assertEqual(self.suite_status(name), "skipped")
            self.assertIn("- {}: {}".format(name, why), self.report)
        self.assertFalse(self.ws.exists(trace), "verify.py ran the standalone QA suite")

    def test_dev_playwright_runs_when_configured_and_the_qa_suite_does_not(self):
        trace = self.ws.add_qa_suite()
        self.ws.add_dev_playwright()
        self.assertGreen(self.verify("--ids", "US-1.2"))
        self.assertEqual(self.coverage_rows(), [("US-1.2", "0", "0", "1", "0")])
        self.assertIn("- `home--desktop.png`", self.report)
        self.assertFalse(self.ws.exists(trace), "verify.py ran the standalone QA suite")

    def test_declared_ruff_gates(self):
        self.ws.pyproject('"pytest==8.3.4", "ruff==0.8.4"')
        self.assertGreen(self.verify())
        self.assertEqual(self.suite_status("backend ruff"), "passed")
        self.ws.write("app/backend/ruff-finding", "")
        self.assertRed(self.verify())
        self.assertEqual(self.suite_status("backend ruff"), "failed")

    def test_lint_script_gates(self):
        self.ws.package(scripts={"lint": "exit 0"})
        self.assertGreen(self.verify())
        self.assertEqual(self.suite_status("frontend ESLint"), "passed")
        self.ws.package(scripts={"lint": "exit 1"})
        self.assertRed(self.verify())
        self.assertEqual(self.suite_status("frontend ESLint"), "failed")

    # --- pins ------------------------------------------------------------------------------

    def test_any_pinned_python_version_passes(self):
        self.ws.write("app/backend/.python-version", "3.13.1\n")
        self.assertGreen(self.verify())
        self.assertEqual(self.suite_status("pins"), "passed")

    def test_missing_locks_and_loose_versions_are_red(self):
        self.ws.remove("app/backend/.python-version")
        self.ws.remove("app/backend/uv.lock")
        self.ws.remove("app/frontend/package-lock.json")
        self.ws.pyproject('"pytest>=8", "httpx==0.*", "anyio>=4; python_version == \'3.12\'"')
        self.ws.package(dev={"vite": "^6.0.7"})
        self.assertRed(self.verify())
        for problem in ("no pinned Python version", "app/backend/uv.lock missing", "app/frontend/package-lock.json missing",
                        "backend dependencies not pinned with ==: pytest>=8, httpx==0.*, anyio>=4;",
                        "frontend dependencies not pinned to an exact version: vite@^6.0.7"):
            self.assertIn(problem, self.report)

    def test_python_range_is_not_a_pin(self):
        self.ws.write("app/backend/.python-version", ">=3.11\n")
        self.assertRed(self.verify())
        self.assertIn("no pinned Python version", self.report)

    def test_dependencies_under_a_commented_table_header_are_read(self):
        self.ws.pyproject('"pytest>=8", "ruff==0.8.4"')
        path = "app/backend/pyproject.toml"
        self.ws.write(path, self.ws.read(path).replace("[dependency-groups]", "[dependency-groups]  # tools"))
        self.assertRed(self.verify())
        self.assertIn("backend dependencies not pinned with ==: pytest>=8", self.report)
        self.assertEqual(self.suite_status("backend ruff"), "passed")

    # --- smoke -----------------------------------------------------------------------------

    def test_app_without_a_role_picker_is_green(self):
        self.ws.routes(roles=[404, {"detail": "Not Found"}], session=[404, {"detail": "Not Found"}])
        self.assertGreen(self.verify())
        self.assertIn("- smoke: GET /api/roles, POST /api/session: GET /api/roles answered 404", self.report)

    def test_broken_endpoints_are_red(self):
        for broken, step in (({"health": [404, None]}, "FAIL GET /api/health: status 404"),
                             ({"roles": [500, None]}, "FAIL GET /api/roles: status 500"),
                             ({"session": [404, None]}, "FAIL POST /api/session: status 404")):
            self.ws.routes(**broken)
            self.assertRed(self.verify())
            self.assertEqual(self.suite_status("smoke"), "failed")
            self.assertIn(step, self.report)

    # --- design tokens and cannot-run ------------------------------------------------------

    def test_adopted_tokens_gate(self):
        self.ws.write("docs/prototype/app/index.html", "<style>:root { --ink: #111; }</style>")
        self.assertGreen(self.verify())
        self.assertEqual(self.suite_status("design tokens"), "skipped")
        self.ws.write("output/spec/tokens.json", {"tokens": {"--ink": "#111"}})
        self.assertRed(self.verify())
        self.assertEqual(self.suite_status("design tokens"), "failed")

    def test_no_app_cannot_run(self):
        bare = Workspace()
        self.addCleanup(bare.close)
        result = bare.run("verify.py")
        self.assertEqual((result.code, result.out), (2, "verify: ERROR | app/ not found\n"))


if __name__ == "__main__":
    unittest.main()
