# Test cases: station cards, positions and station guide

> **Status:** draft by Claude Code (test-cases skill) for Maksym Dragomyrov, 16 December 2026. **Not reviewed by the team.** A proposal file: nothing in it is evidence, and no stakeholder has approved anything in it (AGENTS.md rules 2 and 5). Nothing was run: dispositions are design states, not pass or fail.

## How to read this

**Oracle.** [`docs/requirements.md`](../requirements.md) (16 December 2026 baseline) and [`docs/stories/`](../stories/README.md). Where an open question (`DQ-nn`) or a gap (`G-nn`) leaves no oracle, the case is `blocked`.

**Evidence.** `BE` = `app/backend/tests/`, `FE` = `app/frontend/src/`. A sample of existing assertions was read (requests, select, revision, report, questionnaire, notes, guide review); the rest are matched by test name only, so confirm a `covered` row before relying on it. The app and its tests were built from the older `R1-nn` / `SG-nn` baseline, so `covered` means the behaviour is asserted today, not that the new baseline's wording is met.

**Roles.** S = Santa, HA = halls administrator, HR = hall responsible, T = technician, E = seasonal elf. Seed names: Soldering station, cards K-014, K-015 and K-021, boards EL-02 and EL-03, test clock 2026-12-14T09:00Z.

**IDs.** `TC-001` to `TC-100`, stable and never renumbered. Each case sits in the file of the epic that owns its requirement; cases that cross epics are in the two separate files at the end.

**Dispositions.** `candidate` (new test needed), `covered` (existing test), `manual`, `blocked` (missing oracle or prerequisite), `deferred`, `retired`.

## Files

| File | Cases | IDs | covered | candidate | manual | blocked |
|---|---|---|---|---|---|---|
| [E1](E1-test-cases.md) Factory structure and station tiles | 2 | TC-008, 009 | 2 | 0 | 0 | 0 |
| [E2](E2-test-cases.md) Card lifecycle, print and history | 7 | TC-010 to 016 | 4 | 0 | 1 | 2 |
| [E3](E3-test-cases.md) Board change, STOP card and bells | 14 | TC-017 to 030 | 9 | 1 | 0 | 4 |
| [E4](E4-test-cases.md) New revision, print and replace | 5 | TC-031 to 034, 036 | 4 | 0 | 0 | 1 |
| [E5](E5-test-cases.md) Station languages and translation | 8 | TC-035, 060 to 066 | 6 | 0 | 0 | 2 |
| [E6](E6-test-cases.md) Pre-season questionnaire | 11 | TC-041 to 051 | 8 | 1 | 1 | 1 |
| [E7](E7-test-cases.md) Positions before the season | 8 | TC-052 to 059 | 7 | 0 | 0 | 1 |
| [E8](E8-test-cases.md) Anonymous near-miss notes | 5 | TC-007, 037 to 040 | 3 | 0 | 0 | 2 |
| [E9](E9-test-cases.md) Station guide | 17 | TC-067 to 083 | 12 | 1 | 0 | 4 |
| [E10](E10-test-cases.md) Hall-and-month report | 8 | TC-084 to 091 | 3 | 2 | 0 | 3 |
| [E11](E11-test-cases.md) Login, roles and go-live gates | 6 | TC-001 to 006 | 6 | 0 | 0 | 0 |
| [Non-functional](non-functional-test-cases.md) | 5 | TC-092 to 096 | 3 | 1 | 0 | 1 |
| [Journeys](journeys-test-cases.md) | 4 | TC-097 to 100 | 0 | 4 | 0 | 0 |
| **All** | **100** | | **67** | **10** | **2** | **21** |

Counts describe coverage, not execution.

## Across all files

- **Oracle conflicts to decide before building tests:**
  - TC-078 (E9): a second January talk is refused by FR-SG-14, RULE-15 and VAL-13, but the prototype replaces it.
  - TC-024 (E3): PERM-02 excludes Santa, but a test says Santa may file.
  - TC-091 (E10): PERM-12 includes HA and own HR, but the report is Santa-only.
  - TC-016 (E2) and TC-039 (E8): tests assert no review date and notes readable by S, HA and HR, against FR-CARD-09 and PERM-07.
- **Likely gaps, run first:** TC-022, TC-080, TC-082 and TC-089. A printable STOP card text, the January to August guard, the FR-SG-15 guidance and the no-ranking check were not found in the app.
- **Stale markers:** existing tests cite `R1-nn` and `SG-nn` markers, which this baseline retires. Re-map them to `FR-` IDs before using the markers as traceability.
