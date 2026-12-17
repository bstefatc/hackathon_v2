"""CLI contract of harness/budget.py. Run from the repo root:

    python3 -m unittest discover -s harness/tests
"""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from workspace import Workspace  # noqa: E402

LOG = "output/log.md"
REPORT = "output/REPORT.md"
ROLES = ".agents/skills/entry/roles/"
LEGACY = ".claude/agents/"


class BudgetContract(unittest.TestCase):
    def setUp(self):
        self.ws = Workspace()
        self.addCleanup(self.ws.close)
        self.ws.write(REPORT, "# Report\n\nstatus\n")
        self.ws.write("output/logs/env.md", "# Environment\n\nStarted: 2026-12-17T08:00:00Z\n")
        self.log("plan | planner | green | ok")

    def log(self, *lines):
        self.ws.write(LOG, "# Log\n\n`<phase> | <agent> | green/red/blocked/skipped | note`\n\n" + "\n".join(lines) + "\n")

    def budget(self):
        result = self.ws.run("budget.py")
        self.assertEqual((result.code, result.err), (0, ""), result)
        self.assertTrue(result.out.startswith("budget: written to output/REPORT.md | "), result)
        return result, self.ws.read(REPORT).split("## Budget\n", 1)[1]

    def test_tier_comes_from_the_canonical_role_then_the_legacy_agent(self):
        self.ws.write(ROLES + "planner.md", "---\nname: planner\ntier: strong\n---\n")
        self.ws.write(LEGACY + "planner.md", "---\nname: planner\nmodel: old-opus\n---\n")
        self.ws.write(ROLES + "builder.md", '---\nname: builder\nmodel: some-model\n---\ntier: not frontmatter\n')
        self.ws.write(LEGACY + "builder-opus.md", "---\nname: builder-opus\nmodel: claude-opus\n---\n")
        self.log("init | orchestrator | green | ok", "plan | planner | green | ok", "build S1 | builder | red | 1 failed",
                 "build S1 fix 1 | builder | red | 1 failed", "build S1 fix 2 | builder-opus | green | (inline)",
                 "review | gone-role | blocked | why")
        result, section = self.budget()
        self.assertIn("5 dispatches | escalations 1 | ", result.out)
        self.assertTrue(section.endswith("| Agent | Tier | Dispatches |\n| --- | --- | ---: |\n"
                                         "| builder | some-model | 2 |\n| builder-opus | claude-opus | 1 |\n"
                                         "| gone-role | - | 1 |\n| planner | strong | 1 |\n"), section)
        for row in ("| Dispatches | 5 |", "| Red gates (each one cost a retry or a fix) | 2 |", "| Blocked | 1 |",
                    "| Fix dispatches | 2 |"):
            self.assertIn(row + "\n", section)

    def test_escalations_of_both_role_names_are_counted(self):
        _, section = self.budget()
        self.assertIn("| Escalation fired | no |\n", section)
        self.log("build S1 fix 2 | builder-escalation | green | ok", "review fix 2 | builder-opus | red | still open")
        result, section = self.budget()
        self.assertIn("escalations 2", result.out)
        self.assertIn("| Escalation fired | yes, 2 time(s): build S1 fix 2, review fix 2 |\n", section)

    def test_wall_time_says_that_it_includes_pauses(self):
        result, section = self.budget()
        elapsed = r"\d+ h \d\d min, pauses included \(from 2026-12-17 08:00 to [^|)]+ UTC\)"
        self.assertRegex(result.out, elapsed)
        self.assertRegex(section, r"\| Wall time \| " + elapsed + r" \|\n")

    def test_the_section_is_replaced_not_repeated(self):
        self.ws.write(REPORT, "# Report\n\n## Budget\n\nold\n\n## Known issues\n\nnone\n")
        self.budget()
        self.budget()
        report = self.ws.read(REPORT)
        self.assertEqual(report.count("## Budget"), 1)
        self.assertNotIn("old", report)
        self.assertTrue(report.endswith("\n## Known issues\n\nnone\n"), report)

    def test_nothing_to_read_cannot_run(self):
        for rel in (LOG, REPORT):
            ws = Workspace()
            self.addCleanup(ws.close)
            ws.write(rel, "# Only this one\n")
            result = ws.run("budget.py")
            self.assertEqual((result.code, result.out), (2, "budget: cannot run: output/log.md or output/REPORT.md not found\n"))


if __name__ == "__main__":
    unittest.main()
