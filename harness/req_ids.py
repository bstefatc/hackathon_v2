"""The IDs the harness gates on: one matcher and one sort key for verify.py, gates.py and req_plugin.py.

- `US-3.10`: user story 10 of epic 3. New dev tests and `--ids` use story IDs.
- `FR-ORG-01`, `NFR-01`: functional and non-functional requirements, for projects without stories.

Any other tag (such as the `R1-01` and `SG-01` of older tests) is not an ID here: its test still
runs and still fails the gate, but it has no row in a coverage table. Stdlib only, Python 3.9-safe.
"""
import re

ID = r"(?:US-\d+\.\d+|FR-[A-Z]{2,5}-\d{2}|NFR-\d{2})"
# A whole ID only: not the US-1.2 of `US-1.2.3`, nor the NFR-01 of `SG-NFR-01` or `R1-NFR-01`.
ID_RE = re.compile(r"\b(?<![A-Z]-)(?<![A-Z]\d-)" + ID + r"(?!\w|\.\d)")


def id_key(i):
    """Sort stories by (epic, story), then FR by (area, number), then NFR by number."""
    kind, _, rest = i.partition("-")
    if kind == "US":
        epic, story = rest.split(".")
        return (0, "", int(epic), int(story))
    if kind == "FR":
        area, num = rest.split("-")
        return (1, area, int(num), 0)
    return (2, "", int(rest), 0)
