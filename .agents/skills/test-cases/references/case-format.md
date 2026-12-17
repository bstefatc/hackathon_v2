# Case catalog contract

Use Markdown by default, with one row per distinct case (or meaningful parameterized family):

```markdown
# Test cases
Scope: <feature, paths, or story and requirement IDs>
Basis: <sources and decisions; mark code-only expectations>

| ID | Source / risk | Priority | Technique | Layer | Preconditions / data | Action | Expected result | Disposition / evidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| TC-001 | <story, requirement/AC or path:line + risk> | P1 | BVA | api | <data> | <request> | <status, error and unchanged state> | candidate |

## Questions / deferred risks
- <source, missing fact or reason to defer>
```

- IDs are stable `TC-001`, `TC-002`, …; allocate the next free number, never reuse or renumber. If the user supplies another ID format, retain it. Story and requirement IDs are separate and must remain exact; a row you add or revise for a story names that story first.
- Disposition: `candidate` (new test needed), `covered` (existing file + test name/assertion), `manual` (reason), `blocked` (missing oracle or prerequisite), `deferred` (reason), `retired` (superseded/removed requirement; cite change). These are design states, not pass/fail results.
- `Layer` is the proposed or existing layer (`unit`, `integration`, `api`, `ui`, `manual`). Covered cases identify existing evidence, including pytest/Vitest. One case can link multiple tests only where each adds a distinct assertion; one parameterized test may prove several cases if each has traceable evidence.
- Use concrete, synthetic data; reference known fixture names or constraints. Break multi-step journeys into numbered actions inside a cell if necessary. Expected outcomes must be externally observable.
- On updates, keep unrelated cases and their IDs. Revise affected cases with a source/change note; retire obsolete ones instead of silently deleting them. For large scope group by feature without multiplying rows.
- Record coverage counts by disposition and key gaps. Do not claim a case passed from static inspection.

## A catalog kept in files

`docs/test-cases/`, where a project has it, holds one file per epic, `E<n>-test-cases.md`, files for what crosses epics, and a `README.md` with the counts.

- Put a case in the file of the epic that owns its requirement. Keep that file's columns, notation and status line.
- Number across the whole catalog: the next free ID is above the highest in any of its files and in the test titles, `grep -rhoE 'TC-[0-9]+' docs/test-cases app/tests | sort -t- -k2n | tail -1`.
- After every change, recount the dispositions and bring the README in line: the file's row, its ID list, the total and any ID range in the text. Add a column for a disposition the table lacks.
- Create another file only when the request asks for one. Without `docs/test-cases/`, that is `docs/test-cases/<feature>-test-cases.md`.
