"""Contract: each role tier is pinned to a model and an effort, the same in /entry and /qa."""
import re
import unittest
from pathlib import Path

SKILLS = Path(__file__).resolve().parents[2] / ".agents" / "skills"
DISPATCH = SKILLS / "entry" / "references" / "dispatch.md"
PINNED = {"fast": ("Haiku 5.5, Luna", "`medium`; Luna `xhigh`"), "standard": ("Sonnet 5.5", "`high`"),
          "strong": ("Opus 5.5", "`medium`")}


def tier_rows():
    """{tier: (roles, model cell, effort cell)} from the tier table of dispatch.md."""
    rows = {}
    for line in DISPATCH.read_text().splitlines():
        cells = [c.strip() for c in line.strip("|").split("|")]
        if line.startswith("| `") and cells[0].strip("`") in PINNED:
            rows[cells[0].strip("`")] = (re.findall(r"`([^`]+)`", cells[1]), cells[2], cells[3] if len(cells) > 3 else "")
    return rows


class DispatchTiers(unittest.TestCase):
    def test_each_tier_pins_a_model_and_an_effort(self):
        rows = tier_rows()
        self.assertEqual(set(PINNED), set(rows))
        for tier, (model, effort) in PINNED.items():
            with self.subTest(tier=tier):
                self.assertIn(model, rows[tier][1])
                self.assertEqual(effort, rows[tier][2])

    def test_entry_roles_sit_in_the_row_of_their_own_tier(self):
        declared = {}
        for path in (SKILLS / "entry" / "roles").glob("*.md"):
            tier = re.search(r"^tier: (\S+)$", path.read_text(), re.M).group(1)
            declared.setdefault(tier, set()).add(path.stem)
        self.assertEqual(declared, {tier: set(row[0]) for tier, row in tier_rows().items()})

    def test_qa_gives_its_standard_tier_the_same_model_and_effort(self):
        text = " ".join((SKILLS / "qa" / "SKILL.md").read_text().split())
        self.assertIn("Sonnet 5.5 or equivalent, at `high` effort", text)


if __name__ == "__main__":
    unittest.main()
