# Journey test cases

> **Status:** draft by Claude Code (test-cases skill) for Maksym Dragomyrov, 16 December 2026. Not reviewed by the team. Conventions, evidence paths (`BE`, `FE`) and caveats: [README](README.md).

**Scope:** the workflow summaries W-01 to W-04 (`docs/requirements.md` §6). Each journey crosses epics and runs frontend against backend. Existing frontend tests mock the API and existing backend tests use `TestClient`, so nothing proves the two agree on the contract; that is the failure these cases catch. W-05 (January review) and W-06 (near miss) are covered at the API layer in [E9](E9-test-cases.md) and [E8](E8-test-cases.md).

| ID | Source / risk | Pri | Technique | Layer | Preconditions / data | Action | Expected result | Disposition / evidence |
|---|---|---|---|---|---|---|---|---|
| TC-097 | W-01; frontend and backend contract | P0 | Scenario | ui | T and HR of Electronics; Soldering seed | 1. T files with a STOP tick and two ticked cards. 2. Bells go +1 and +2. 3. HR saves a revision, prints, confirms. 4. Request closes | Statuses and bells follow ST-01 at each step; the request closes after the last card. Existing tests mock the API on one side and use TestClient on the other | candidate |
| TC-098 | W-02; frontend and backend contract | P1 | Scenario | ui | A Polish elf free; Soldering has a current card | S selects, reads the warning, confirms; HR prints; confirms with the language tick | Cards go to paper to replace with the language named; print includes Polish; the tick wording is the language one | candidate |
| TC-099 | W-03 | P1 | Scenario | ui | E, then HR | E submits; HR opens a free position | The new code is in the dropdown; HR selects; the roster shows code, years, language and no contact | candidate |
| TC-100 | W-04 | P1 | Scenario | ui | HR of Electronics | Search with no match; record; answer with the tick; print; press "already in the guide" | Counters +1 new then +1 already; question moves open, closed, printed | candidate |

## Questions / deferred risks

- Component cases behind each journey: TC-097 → [E3](E3-test-cases.md) TC-017 to 029 and [E4](E4-test-cases.md) TC-032, 034; TC-098 → [E5](E5-test-cases.md) TC-060 to 062 and [E7](E7-test-cases.md) TC-054; TC-099 → [E6](E6-test-cases.md) TC-041 and [E7](E7-test-cases.md) TC-052, 053; TC-100 → [E9](E9-test-cases.md) TC-068 to 075.
- TC-099 also checks FR-POS-13 (no automatic placement): note the routes called while it runs.
- Layer: a browser run (for example Playwright) against the seeded backend; the repo has none today.
- W-03 depends on the open DQ-05 and DQ-25; W-02 on DQ-17; W-01 on DQ-06 and DQ-07. The journeys assert the prototype's current behaviour and would change with those decisions.
