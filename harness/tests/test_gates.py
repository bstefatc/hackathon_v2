"""CLI contract of harness/gates.py. Run from the repo root:

    python3 -m unittest discover -s harness/tests
"""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from workspace import Workspace  # noqa: E402

TARGETS = "output/targets.txt"
SPEC = "output/spec/requirements.md"
DOMAIN = "output/spec/domain.md"
UX = "output/spec/ux.md"
TOKENS = "output/spec/tokens.json"
DECISIONS = "output/DECISIONS.md"

BUILT = "\n**Requirement:** It works. **Status:** built.\n\n**Acceptance criteria:**\n- It works.\n\n**Edge cases:** none known.\n"


class GateContract(unittest.TestCase):
    gate = None

    def setUp(self):
        self.ws = Workspace()
        self.addCleanup(self.ws.close)

    def run_gate(self, *args):
        return self.ws.run("gates.py", self.gate, *args)

    def assertStatus(self, result, code, line_start):
        self.assertEqual(result.code, code, result)
        self.assertTrue(result.out.startswith("gates: {} {}".format(self.gate, line_start)), result)
        self.assertEqual((result.out.count("\n"), result.err), (1, ""), result)

    def assertGreen(self, *args):
        self.assertStatus(self.run_gate(*args), 0, "GREEN: ")

    def assertRed(self, gap, *args):
        """Red, with exactly this gap: one broken thing is one gap."""
        result = self.run_gate(*args)
        self.assertStatus(result, 1, "RED: ")
        self.assertEqual(result.out, "gates: {} RED: {}\n".format(self.gate, gap))

    def spec(self, **sections):
        """Write the working spec: spec(US_1_2=BUILT) is one `## US-1.2` section."""
        self.ws.write(SPEC, "# Requirements\n" + "".join(
            "\n## {}: a story\n{}".format("US-" + name[3:].replace("_", "."), body) for name, body in sections.items()))


class SpecGate(GateContract):
    gate = "spec"

    def setUp(self):
        super().setUp()
        self.ws.write(TARGETS, "US-1.2\nUS-1.10\n")
        self.spec(US_1_2=BUILT, US_1_10=BUILT)
        self.ws.write(DOMAIN, "# Domain\n\nHall\n")
        self.ws.write(UX, "# UX\n\n## Screen: Halls (`/halls`; santa)\nA list.\n")

    # --- targets ---------------------------------------------------------------------------

    def test_targets_come_from_the_targets_file_or_ids(self):
        self.assertGreen()
        self.spec(US_1_2=BUILT)
        self.assertRed("US-1.10 has no section")
        self.assertGreen("--ids", "US-1.2")
        self.assertRed("US-1.3 has no section; US-1.10 has no section; FR-ORG-01 has no section",
                       "--ids", "FR-ORG-01,US-1.10, US-1.3,US-1.2")

    def test_no_usable_targets_cannot_run(self):
        for args, why in ((("--ids", "US-1.2,R1-01"), "bad IDs in --ids: R1-01"), (("--ids", ""), "no IDs in --ids")):
            self.assertStatus(self.run_gate(*args), 2, "cannot run: " + why)
        for text, why in (("US-1.2\nE3\n", "bad IDs in output/targets.txt: E3"), ("\n", "no IDs in output/targets.txt")):
            self.ws.write(TARGETS, text)
            self.assertStatus(self.run_gate(), 2, "cannot run: " + why)
        self.ws.remove(TARGETS)
        self.assertStatus(self.run_gate(), 2, "cannot run: no --ids and no output/targets.txt")

    def test_change_runs_are_gone(self):
        for gate in ("spec", "plan", "deliver"):
            result = self.ws.run("gates.py", gate, "--change", "1")
            self.assertEqual((result.code, result.out), (2, ""))
            self.assertIn("unrecognized arguments: --change 1", result.err)

    # --- sections --------------------------------------------------------------------------

    def test_no_spec_is_red(self):
        self.ws.remove(SPEC)
        self.assertRed("output/spec/requirements.md not found")

    def test_a_longer_id_is_not_the_target(self):
        self.ws.write(SPEC, "# Requirements\n\n## US-1.2.3\n{0}\n## US-1.10\n{0}".format(BUILT))
        self.assertRed("US-1.2 has no section")

    def test_a_built_section_needs_criteria_and_edge_cases(self):
        self.spec(US_1_2="\nA removed card is skipped.\n", US_1_10=BUILT)
        self.assertRed("US-1.2 has no acceptance criteria; US-1.2 has no edge cases")

    def test_a_section_ends_at_the_next_heading(self):
        self.spec(US_1_2=BUILT, US_1_10="\nIt works.\n\n## Shared notes\nAcceptance and edge cases.\n")
        self.assertRed("US-1.10 has no acceptance criteria; US-1.10 has no edge cases")

    def test_a_comment_in_a_gherkin_block_does_not_end_a_section(self):
        self.spec(US_1_2="\nAcceptance:\n```gherkin\n# Assumption: see DQ-1\nGiven a hall\n```\nEdge case: none.\n", US_1_10=BUILT)
        self.assertGreen()

    def test_removed_needs_no_criteria(self):
        self.spec(US_1_2="\n**Status:** removed\n", US_1_10=BUILT)
        self.assertGreen()

    # --- skipped targets -------------------------------------------------------------------

    def test_skipped_needs_an_active_decision(self):
        self.spec(US_1_2="\n**Requirement:** It works. **Status:** skipped (D-2).\n", US_1_10=BUILT)
        self.assertRed("US-1.2 is skipped without a decision from `## Active` in output/DECISIONS.md (cites D-2)")
        decisions = ("# Decisions\n\n## Active\n{}\nD-12 | global | Q | C | replaces D-2\n\n"
                     "## Superseded\n{}\nD-1 | global | Q | C | R\n")
        row = "D-2 | US-1.2 | Build it? | Skipped | No data"
        self.ws.write(DECISIONS, decisions.format("", row))
        self.assertRed("US-1.2 is skipped without a decision from `## Active` in output/DECISIONS.md (cites D-2)")
        self.ws.write(DECISIONS, decisions.format(row, ""))
        self.assertGreen()
        self.ws.write(DECISIONS, decisions.format("| " + row + " |", ""))
        self.assertGreen()

    def test_skipped_without_a_citation_is_red(self):
        self.spec(US_1_2="\nStatus: skipped\n", US_1_10=BUILT)
        self.ws.write(DECISIONS, "## Active\nD-2 | US-1.2 | Q | C | R\n")
        self.assertRed("US-1.2 is skipped without a decision from `## Active` in output/DECISIONS.md (cites none)")

    def test_skipped_is_seen_however_the_status_is_marked_up(self):
        for status in ("**Status**: skipped", "**Priority:** Must. Status: skipped", "**Status:** _skipped_", "- status: `skipped`",
                       "The API answers Status: 404.\n\n**Status:** skipped"):
            self.spec(US_1_2=BUILT.replace("**Status:** built", "") + "\n" + status + "\n", US_1_10=BUILT)
            self.assertRed("US-1.2 is skipped without a decision from `## Active` in output/DECISIONS.md (cites none)")
        self.spec(US_1_2=BUILT + "\nA card with Status: skipped stays hidden.\n",
                  US_1_10="\nThe card page shows `Status: current`.\n\n**Requirement:** Print it. **Status:** removed\n")
        self.assertGreen()

    # --- domain, UX and tokens -------------------------------------------------------------

    def test_domain_and_ux_must_say_something(self):
        self.ws.write(DOMAIN, "\n")
        self.ws.remove(UX)
        self.assertRed("output/spec/domain.md is missing or empty; output/spec/ux.md is missing or empty")

    def test_ux_without_screens_must_declare_no_ui_changes(self):
        for text in ("The API answers faster.", "No UI changes to the shell. The Report page gains a hall filter.",
                     "No UI changes, except a new Report page.", "**No UI changes** in the shell; a new Report page."):
            self.ws.write(UX, "# UX\n\n{}\n".format(text))
            self.assertRed("output/spec/ux.md has no `## Screen:` section and no `No UI changes` line")
        for line in ("No UI changes", "**No UI changes.** Backend only.", "## No UI changes", "No UI changes — backend only.",
                     "No UI changes for US-1.2.", "No UI changes in this run: it only filters a response to santa."):
            self.ws.write(UX, "# UX\n\n{}\n".format(line))
            self.assertGreen()

    def test_tokens_are_checked_once_extracted(self):
        self.ws.write(TOKENS, {"tokens": {"--ink": "#111", "--ink-soft": "#222"}})
        self.assertRed("output/spec/ux.md has no `## Tokens` section")
        screen = "\n## Screen: Halls\nUses --ink.\n"
        self.ws.write(UX, "# UX\n\n## Tokens\n- `--ink-soft` #222\n" + screen)
        self.assertRed("output/spec/ux.md `## Tokens` leaves out --ink")
        self.ws.write(UX, "# UX\n\n## Tokens\n- `--ink` #111\n- `--ink-soft` #222\n" + screen)
        self.assertGreen()
        self.ws.write(UX, "# UX\n\nNo UI changes.\n")
        self.assertGreen()

    def test_unreadable_tokens_cannot_run(self):
        self.ws.write(TOKENS, "{")
        self.assertStatus(self.run_gate(), 2, "cannot run: output/spec/tokens.json is not what design_tokens.py writes")


PLAN = "output/plan.md"
SLICE = """
### {name} {title}

**Stories:** {ids}
**Endpoints:** GET /api/halls
**Tests (backend):**
- `test_halls` ({ids})
**Existing tests:** None
"""
SCREENS = "\n## Screen checks\n\n| Screen | Route |\n| --- | --- |\n| Halls | `/halls` |\n"


class PlanGate(GateContract):
    gate = "plan"

    def setUp(self):
        super().setUp()
        self.ws.write(TARGETS, "US-1.2\nUS-1.10\n")
        self.spec(US_1_2=BUILT, US_1_10=BUILT)
        self.ws.write(UX, "# UX\n\n## Screen: Halls (`/halls`; santa)\nA list.\n")
        self.plan()

    def plan(self, *slices, screens=SCREENS):
        slices = slices or (SLICE.format(name="S1", title="Halls", ids="US-1.2, US-1.10"),)
        self.ws.write(PLAN, "# Plan\n\n## Slices\n" + "".join(slices) + screens)

    def existing_tests(self, block):
        self.plan(SLICE.format(name="S1", title="Halls", ids="US-1.2, US-1.10").replace("None", block))

    def test_green_without_a_skeleton_slice(self):
        self.assertGreen()

    def test_no_plan_spec_or_slices(self):
        self.plan("\nNothing to build.\n")
        self.assertRed("no `### S<k>` slices; no slice for US-1.2, US-1.10")
        self.ws.remove(SPEC)
        self.assertRed("output/spec/requirements.md not found")
        self.ws.remove(PLAN)
        self.assertRed("output/plan.md not found")

    def test_targets_come_from_the_targets_file_or_ids(self):
        self.plan(SLICE.format(name="S1", title="Halls", ids="US-1.2"))
        self.assertRed("no slice for US-1.10")
        self.assertGreen("--ids", "US-1.2")
        self.assertStatus(self.run_gate("--ids", "SG-01"), 2, "cannot run: bad IDs in --ids: SG-01")

    def test_older_names_of_the_stories_line_are_accepted(self):
        for label in ("IDs", "REQ IDs"):
            self.plan(SLICE.format(name="S1", title="Halls", ids="US-1.2, US-1.10").replace("Stories", label))
            self.assertGreen()

    def test_every_slice_has_all_three_blocks(self):
        good = SLICE.format(name="S1", title="Halls", ids="US-1.2, US-1.10")
        self.plan(good, "\n### S2 Polish\n\n**Build:** colours.\n")
        self.assertRed("S2 has no **Stories:** line with an ID; S2 has no **Tests:** block; S2 has no **Existing tests:** block")
        self.plan(good, good.replace("S1", "S2").replace("US-1.2, US-1.10\n**End", "TBD\n**End"))
        self.assertRed("S2 has no **Stories:** line with an ID")

    def test_existing_tests_block_is_none_or_a_list_of_authorized_changes(self):
        for good in ("None.", "\nnone\n\n---",
                     "\n- `tests/test_halls.py::test_order` — US-1.2: fixed order",
                     '\n- `src/Halls.test.tsx` "US-1.2: lists halls - all", "SG-02: empty" — delete, replaced\n  by the new list',
                     "\n**Backend:**\n- `tests/test_a.py::test_a` — retag\n\n**Frontend** (`src`):\n- `src/A.test.tsx`::`lists` — drop\n\n---",
                     "\n**Backend:** None\n**Frontend:**\n- `src/A.test.tsx > Halls > lists halls` — retag",
                     "None\n**Backend:**\n- add routers/report.py", "\n- `tests/test_a.py::test_a` — retag\n**Backend:**\n- add a router",
                     "\n- `tests/test_a.py` test_a — retag\n- tests/test_a.py::TestHalls::test_b and tests/test_b.py::test_c — drop",
                     "\n* tests/test_a.py :: test_a - retag\n* tests/test_b.py :: test_b – drop\n"):
            self.existing_tests(good)
            self.assertGreen()
        for bad in ("", "TBD", "Update what breaks.", "None of them except test_order",
                    "None (new files only)", "None - but update whatever breaks",
                    "None, except `tests/test_a.py::test_a` which now returns 200", "None.\n\nChange `tests/test_a.py::test_a`.",
                    "\n- `tests/test_a.py::test_a` — reason\n\nUpdate the rest as needed.",
                    "\n- `tests/test_a.py` any test that fails — update as needed", "\n- `tests/test_a.py` (whole file) — rewritten",
                    "\n- `tests/test_a.py::*` — rewritten",
                    "\n- `tests/test_a.py::test_*` — rewritten", "\n- `tests/test_a.py::any test that fails` — update",
                    "\n**Backend:**\n- whatever breaks", "\n**Backend:**\n- `tests/test_a.py::test_a` — retag\n**Frontend:** as needed",
                    "None\n- **Frontend:** `src/Halls.test.tsx`", '\n- `src/A.test.tsx` "lists halls - all"',
                    "None\n- `tests/test_halls.py::test_order` — reason", "\n- `tests/test_halls.py` — all of it changes",
                    "\n- `tests/test_halls.py::test_order`", "\n- test_order — reason",
                    "\n- `tests/test_a.py::test_a` — reason\n- and others"):
            self.existing_tests(bad)
            self.assertRed("S1 **Existing tests:** is neither `None` alone nor a list of "
                           "`- <test file>::<test name> — <reason>` lines")

    def test_a_target_needs_a_test_in_the_slice_that_builds_it(self):
        one, two = (SLICE.format(name="S" + n, title="Halls", ids=i) for n, i in (("1", "US-1.2"), ("2", "US-1.10")))
        self.plan(one, two)
        self.assertGreen()
        self.plan(one.replace("(US-1.2)", "(US-1.10)"), two.replace("(US-1.10)", "(US-1.2)"))
        self.assertRed("no test in its own slice names US-1.2, US-1.10")

    def test_an_id_outside_the_tests_block_is_not_a_planned_test(self):
        body = SLICE.format(name="S1", title="Halls", ids="US-1.2, US-1.10").replace("- `test_halls` (US-1.2, US-1.10)", "- `test_halls` (US-1.2)")
        self.plan(body.replace("None", "\n- `tests/test_a.py::test_a` — US-1.10 changes it"))
        self.assertRed("no test in its own slice names US-1.10")

    def test_several_tests_blocks_count_together(self):
        body = SLICE.format(name="S1", title="Halls", ids="US-1.2, US-1.10").replace("- `test_halls` (US-1.2, US-1.10)", "- `test_halls` (US-1.2)")
        self.plan(body + '**New tests (frontend)** `Halls.test.tsx`:\n- "US-1.10: empty hall"\n')
        self.assertGreen()

    def test_a_suite_subheading_does_not_end_the_tests_block(self):
        good = SLICE.format(name="S1", title="Halls", ids="US-1.2, US-1.10")
        for heading in ("**Backend**", "**Backend:**", "**Frontend (Vitest)** `Halls.test.tsx`:", "**Backend** — `a.py`, `b.py`"):
            self.plan(good.replace("- `test_halls`", heading + "\n- `test_halls`"))
            self.assertGreen()
        self.plan(good.replace("- `test_halls`", "- **Playwright:** `US-1.2: screen Halls`\n- **Vitest:**"))
        self.assertGreen()
        for build in ("**Build:**\n- the list", "- `test_list`\n\n**Backend:**\n- the endpoint"):
            self.plan(good.replace("- `test_halls`", build))
            self.assertRed("no test in its own slice names US-1.2, US-1.10")

    def test_the_fields_of_a_slice_may_be_bullets(self):
        fields = ("\n### S1 Halls\n\n- **Stories:** US-1.2, US-1.10\n- **Tests:**\n  - **US-1.2** `test_halls`\n{}"
                  "- **Existing tests:**{}\n- **Build:** the list, US-1.10\n")
        self.plan(fields.format("  - **US-1.10** `test_empty`\n", " None"))
        self.assertGreen()
        self.plan(fields.format("  - **US-1.10** `test_empty`\n", "\n  - `tests/test_a.py::test_a` — retag"))
        self.assertGreen()
        self.plan(fields.format("", " None"))
        self.assertRed("no test in its own slice names US-1.10")

    def test_a_skipped_target_needs_no_slice(self):
        self.spec(US_1_2=BUILT, US_1_10="\n**Status:** skipped (D-1).\n")
        self.plan(SLICE.format(name="S1", title="Halls", ids="US-1.2"))
        self.assertGreen()

    def test_every_screen_has_a_row_in_a_screen_table(self):
        self.plan(screens="")
        self.assertRed("no `| Screen |` table row for Halls")
        self.plan(screens=SCREENS.replace("| Halls |", "| Halls administrator |"))
        self.assertRed("no `| Screen |` table row for Halls")
        self.ws.write(UX, "# UX\n\nNo UI changes.\n")
        self.plan(screens="")
        self.assertGreen()


class ReviewGate(GateContract):
    gate = "review"

    def review(self, first, *lines):
        self.ws.write("output/review-1.md", "\n".join((first, "", "# Review 1", "") + lines) + "\n")
        return self.run_gate("output/review-1.md")

    def test_only_low_findings_is_green(self):
        self.assertStatus(self.review("open: H=0 M=0 L=1", "## High", "## Medium", "## Low", "### F-3 Spacing", "- Basis: ux.md"),
                          0, "GREEN: open H=0 M=0 L=1; no High or Medium open")

    def test_open_high_and_medium_findings_are_listed_to_fix(self):
        self.assertStatus(self.review("open: H=1 M=1 L=0", "## High", "### F-1 Leak", "- Basis: US-1.2", "## Medium",
                                      "### F-2 Layout", "- Basis: ux.md", "## Low"), 1, "FIX: open H=1 M=1 L=0; fix F-1,F-2")

    def test_a_malformed_review_is_2(self):
        clean = ("## High", "## Medium", "## Low")
        for result, why in (
                (self.run_gate("output/no-such.md"), "output/no-such.md not found"),
                (self.review("No findings", *clean), "first line is not `open: H=<n> M=<n> L=<n>`"),
                (self.review("open: H=0 M=1 L=0", *clean), "first line says M=1 but 0 Medium findings are listed"),
                (self.review("open: H=1 M=0 L=0", "## High", "### F-1 Leak", "- Problem: it leaks"), "F-1 has no Basis"),
                (self.review("open: H=1 M=1 L=0", "## High", "### F-1 Leak", "- Basis: US-1.2", "## Medium", "### F-1 Leak",
                             "- Basis: US-1.2"), "F-1 listed twice")):
            self.assertStatus(result, 2, "MALFORMED: " + why)


README = "app/README.md"
TRACE = "output/traceability.md"
REPORT = "output/REPORT.md"
TESTS = "output/test-report.md"
ROW = "| {} | FR-ORG-01 | `api/halls.py` | `test_halls.py` | — | {} | |"


class DeliverGate(GateContract):
    gate = "deliver"

    def setUp(self):
        super().setUp()
        self.ws.write(TARGETS, "US-1.2\nUS-1.10\n")
        self.spec(US_1_2=BUILT, US_1_10=BUILT)
        self.readme("Quick start", "Tests", "Configuration", "Architecture", "API summary", "Troubleshooting")
        self.trace(ROW.format("US-1.2", "done"), ROW.format("US-1.10", "partial"))
        self.ws.write(REPORT, "# Report\n\n| Phase | Status |\n| --- | --- |\n| spec | green |\n\nNothing is pending.\n")
        self.verify_report("green", "| US-1.2 | 1 | 0 | 0 | 0 | a.py |", "| US-1.10 | 0 | 2 | 0 | 0 | b.tsx |")

    def readme(self, *sections):
        self.ws.write(README, "# App\n" + "".join("\n## {}\ntext\n".format(s) for s in sections))

    def trace(self, *rows):
        self.ws.write(TRACE, "# Traceability\n\n| Story | Requirements | Implementation | Dev Tests | QA Tests | Status | Notes |\n"
                      "| --- | --- | --- | --- | --- | --- | --- |\n" + "\n".join(rows) + "\n")

    def verify_report(self, status, *rows):
        self.ws.write(TESTS, "# Test report\n\nstatus: **{}**\n\n## Coverage by ID (passing tagged tests)\n\n"
                      "| ID | pytest | Vitest | Playwright | Failing | Test files |\n| --- | ---: | ---: | ---: | ---: | --- |\n"
                      .format(status) + "\n".join(rows) + "\n")

    def test_targets_come_from_the_targets_file_or_ids(self):
        self.assertGreen()
        self.trace(ROW.format("US-1.2", "done"))
        self.assertRed("no row in output/traceability.md for US-1.10")
        self.assertGreen("--ids", "US-1.2")
        self.ws.remove(TARGETS)
        self.assertStatus(self.run_gate(), 2, "cannot run: no --ids and no output/targets.txt")

    def test_missing_files_are_red(self):
        for rel in (README, TRACE, REPORT, TESTS):
            self.ws.remove(rel)
        self.assertRed("app/README.md not found; output/traceability.md not found; output/REPORT.md not found; "
                       "output/test-report.md not found")

    def test_readme_needs_the_six_generic_sections(self):
        self.readme("Demo roles", "Rapid capitals")
        self.ws.write(README, self.ws.read(README) + "\n```bash\n## tests\n```\n")
        self.assertRed("app/README.md has no section for quick start, tests, configuration, architecture, api, troubleshooting")

    def test_traceability_rows_are_unique_complete_and_valid(self):
        good = ROW.format("US-1.10", "done")
        for row, gap in (
                (ROW.format("US-1.2", "done") + "\n" + ROW.format("US-1.2", "done"), "US-1.2 has 2 rows"),
                ("| US-1.2 | `api.py` | done |", "US-1.2 has 3 cells, not 7"),
                (ROW.format("US-1.2", "shipped"), "US-1.2 has status `shipped`, not done/partial/missing/blocked/skipped"),
                (ROW.format("US-1.2", "done").replace("FR-ORG-01", " "), "US-1.2 has no Requirements"),
                (ROW.format("US-1.2", "done").replace("FR-ORG-01", "—"), "US-1.2 has no Requirements")):
            self.trace(row, good)
            self.assertRed("output/traceability.md: " + gap)

    def test_legacy_and_other_rows_are_ignored(self):
        self.trace("| R1-01 | `models.py` | done |", "| R1-01 | `models.py` | done |", "| US-3.1 | | | | | blocked | |",
                   ROW.format("**US-1.2**", "**Done**").replace("test_halls.py", "a \\| b"), ROW.format("[US-1.10](../docs/stories/E1.md)", "blocked"))
        self.assertGreen()

    def test_pending_rows_are_red(self):
        self.ws.write(REPORT, "| Phase | Status |\n| --- | --- |\n| review | *pending* |\n| deliver | pending |\n")
        self.assertRed("output/REPORT.md rows still pending: review, deliver")
        self.ws.write(REPORT, "| Finding | Status | Note |\n| --- | --- | --- |\n| F-3 | fixed | pending requests count once |\n"
                              "| F-4 | still pending | |\n### Checks\n| Check | Suite |\n| --- | --- |\n| smoke | pending |\n")
        self.assertRed("output/REPORT.md rows still pending: F-4, smoke")

    def test_the_last_verify_run_must_be_green(self):
        self.verify_report("red", "| US-1.2 | 1 | 0 | 0 | 0 | a.py |", "| US-1.10 | 0 | 0 | 1 | 0 | b.ts |")
        self.ws.write(TESTS, self.ws.read(TESTS) + "\n```text\nstatus: **green**\n```\n")
        self.assertRed("output/test-report.md is not green")

    def test_a_green_report_of_an_earlier_run_is_red(self):
        self.verify_report("green", "| US-1.2 | 1 | 0 | 0 | 0 | a.py |", "| US-2.1 | 4 | 0 | 0 | 0 | c.py |")
        self.assertRed("no passing test in output/test-report.md for US-1.10")
        self.verify_report("green", "| US-1.2 | 1 | 0 | 0 | 0 | a.py |", "| US-1.10 | 0 | 0 | 0 | 1 | **none** |")
        self.assertRed("no passing test in output/test-report.md for US-1.10")

    def test_the_report_verify_writes_is_the_report_the_gate_reads(self):
        self.ws.add_app()
        self.ws.backend_tests("""
            @pytest.mark.req("US-1.2")
            def test_new():
                pass
        """)
        self.assertEqual(self.ws.run("verify.py", "--ids", "US-1.2").code, 0)
        self.assertGreen("--ids", "US-1.2")
        self.assertRed("no passing test in output/test-report.md for US-1.10")

    def test_a_skipped_target_needs_a_row_but_no_test(self):
        self.spec(US_1_2=BUILT, US_1_10="\n**Status:** skipped (D-1).\n")
        self.verify_report("green", "| US-1.2 | 1 | 0 | 0 | 0 | a.py |")
        self.trace(ROW.format("US-1.2", "done"), ROW.format("US-1.10", "skipped"))
        self.assertGreen()
        self.trace(ROW.format("US-1.2", "done"))
        self.assertRed("no row in output/traceability.md for US-1.10")


if __name__ == "__main__":
    unittest.main()
