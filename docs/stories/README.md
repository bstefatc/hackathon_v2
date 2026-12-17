# User stories: station cards, positions and station guide

> **Status:** draft by Claude Code (requirements-to-stories skill) for Maksym Dragomyrov, 16 December 2026. **Reviewed by the team.** Built only from [the baseline](../../requirements.md) (`docs/requirements.md`, 16 December 2026), itself a team-reviewed baseline adopted on 17 December 2026 ([`decisions.md` D-04](../decisions.md#d-04)). A proposal file: nothing in it is evidence, and no stakeholder has approved anything in it (AGENTS.md rules 2 and 5). It replaces the 15 December pack (`E1`–`E8`, built from the older baseline `docs/prototype/requirements.md`, removed and in Git at `f804c74`), which is in Git at `HEAD` under `docs/prototype/stories/`.

## 0. How to read this

**Mode.** New backlog, chosen by Maksym Dragomyrov on 16 December 2026. The bmad ticket tree in `_bmad-output/initiative-station-cards/tickets/` (seven epics, fifteen entries, 15 December) was sliced from the older baseline, cites its retired IDs (`FR-REG`, `FR-REQ`, `ROQ-nn`) and is left untouched; see [§4](#4-the-older-ticket-tree).

**Decomposition.** One epic per capability of the baseline (`CAP-01` to `CAP-12`; `CAP-03` and `CAP-05` share `E3`), confirmed by Maksym Dragomyrov on 16 December 2026.

**IDs.** Epics `E1`–`E11`. Stories `US-<epic>.<n>`, numbered in build order inside the epic. Gaps found while analysing the baseline are `G-nn` (below). Every other ID (`FR-…`, `RULE-…`, `ST-…`, `PERM-…`, `VAL-…`, `EC-…`, `NFR-…`, `IN-…`, `OUT-…`, `DQ-…`) is the baseline's.

**Readiness of a story.**
- **READY**: behaviour fully stated by Confirmed requirements; testable as written.
- **READY, caveat**: buildable as stated, but a named open question may change a value, a label or a role name. Building it does not decide that question.
- **NOT READY**: an open question or gap blocks the behaviour itself. The story stays in the pack with the gap named; acceptance criteria that depend on it read `TBC`.

**Roles in story sentences** are the baseline's actors (`ACT-01` to `ACT-12`). The station's responsible role is used as written even though nobody logs in as it (`DQ-02`).

**Acceptance criteria.** Gherkin for screen and workflow stories; numbered rule-based criteria for calculations, data-model and gate stories. Example values are the baseline's own.

**Value.** No epic has a baseline or a target. The baseline names measures (for example `RULE-09`, days from request to paper replaced) but no OKR, no measured starting point and no target exist (baseline §1 objectives carry no numbers; `DQ-21` leaves the unit of the one candidate measure open). Every epic's value table names its measure and marks baseline and target `TBC`, so the quality gate's value check is a gap for every story.

**Story-type questions** (skill step 4) were not put to the team separately: every value the stories need is either in the baseline or is already one of its open questions, and the stories carry those as `TBC — DQ-nn`.

## 1. Epics

| Epic | Capability | File | Stories | READY | READY, caveat | NOT READY |
|---|---|---|---|---|---|---|
| E1 Factory structure and station tiles | CAP-01 | [E1](E1-factory-structure-and-station-tiles.md) | 5 | 3 | 1 | 1 |
| E2 Card lifecycle, print and history | CAP-02 | [E2](E2-card-lifecycle-print-and-history.md) | 8 | 2 | 3 | 3 |
| E3 Board change, STOP card and bells | CAP-03, CAP-05 | [E3](E3-board-change-stop-card-and-bells.md) | 8 | 2 | 3 | 3 |
| E4 New revision, print and replace | CAP-04 | [E4](E4-new-revision-print-and-replace.md) | 5 | 1 | 2 | 2 |
| E5 Station languages and translation | CAP-09 | [E5](E5-station-languages-and-translation.md) | 10 | 1 | 4 | 5 |
| E6 Pre-season questionnaire | CAP-07 | [E6](E6-pre-season-questionnaire.md) | 9 | 2 | 4 | 3 |
| E7 Positions before the season | CAP-08 | [E7](E7-positions-before-the-season.md) | 9 | 1 | 3 | 5 |
| E8 Anonymous near-miss notes | CAP-06 | [E8](E8-anonymous-near-miss-notes.md) | 4 | 0 | 2 | 2 |
| E9 Station guide | CAP-10 | [E9](E9-station-guide.md) | 11 | 0 | 8 | 3 |
| E10 Hall-and-month report | CAP-11 | [E10](E10-hall-and-month-report.md) | 7 | 2 | 3 | 2 |
| E11 Login, roles and go-live gates | CAP-12 | [E11](E11-login-roles-and-go-live-gates.md) | 11 | 1 | 4 | 6 |
| **All** | | | **87** | **15** | **37** | **35** |

Each epic file ends with a quality-gate table (one row per story) and a coverage table mapping every baseline ID it owns to a story. Every ID assigned to an epic is placed. Cross-epic references inside the epic files name the epic and the requirement ID; §3 below gives the epic-level links.

## 2. Gaps found while analysing the baseline

None of these is listed in the baseline's §12. Each is a question for the team, not a requirement.

| ID | Gap | Touches |
|---|---|---|
| G-01 | The seasonal elf fills in the questionnaire before the season (FR-QST-01), but the tool runs in the hall office inside NPE's network (NFR-01, NFR-03), and reachability from outside is IT's call (ACT-10). How an elf not yet on site reaches the form is not stated. | E6, E11 |
| G-02 | Nothing stops one elf answering twice: a postal address may repeat (RULE-13), and a second email creates a second free elf. | E6, E7 |
| G-03 | PERM-14 shows email and postal address to nobody, but sending working details "By post" (FR-POS-12) means someone prints and addresses a letter. | E6, E7 |
| G-04 | Near-miss notes are left by "anyone in the hall office" (PERM-06, ACT-06), but the seasonal-elf login opens only the questionnaire, and FR-AUTH-01 opens nothing without a role. No login role can leave a note as written. | E8, E11 |
| G-05 | No requirement creates or retires halls, stations, boards or cards. IN-01 says they are entered by each hall; FR-SG-01 says creating a station creates its guide. The older baseline had FR-REG-05 and FR-CARD-09 for this. | E1, E2, E9 |
| G-06 | Nothing frees positions or elf records when a season ends; ties to retention (NFR-12, [DQ-28](../../requirements.md#dq-28)). | E7, E11 |
| G-07 | FR-VIS-03 is one list "across the factory", but the hall responsible sees only their own hall (PERM-01). The list's scope per role is not stated. | E3 |
| G-08 | ST-01 says a card names the arrived language, but ENT-05 has no attribute for it. | E2, E5 |

**Gaps found while writing the stories.** Each is defined once, in the "Gaps found in this epic" section of the file named; listed here so they can be found.

| ID | Epic | Gap, in short |
|---|---|---|
| G-71 | E8 | VAL-05 gives two examples of a time or shift and no rule for a note naming a person. |
| G-72 | E8 | Note retention, read/delete state, the stored month's year, and the link to the revision it led to are not stated. |
| G-73 | E9 | Which guide states a search covers is not stated. |
| G-74 | E9 | Contents page content and order; whether a whole-guide print marks sheets printed. |
| G-75 | E9 | No list of veteran roles to pick from. |
| G-76 | E9 | Merged into G-83. |
| G-77 | E10 | FR-RPT-07 gives one limit wording; the others are missing. |
| G-78 | E10 | The as-at date for monthly open-request counts, and empty hall-months, are not defined. |
| G-79 | E11 | Start pages of four of the five roles, and session length, are not stated. |
| G-80 | E11 | NFR-05 and NFR-14 are Unresolved with no DQ row behind them. |
| G-81 | E5 | Nothing marks which card steps are hazard text (FR-LNG-08). |
| G-82 | E5, E6 | No source holds the language-name list (IN-11, VAL-14) or says who keeps it. |
| G-83 | E5, E9 | A guide answer is stored in one language but prints in every station language; no entity holds guide translations, their checker or the machine flag, and the question text's language is not covered by [DQ-19](../../requirements.md#dq-19). |
| G-84 | E6 | The language the questionnaire form itself is shown in is not stated. |
| G-85 | E7 | Where a first-season elf (no station of experience, [DQ-25](../../requirements.md#dq-25)) appears in the RULE-07 order. |
| G-86 | E7 | An elf removed after working details were sent is never told. |
| G-91 | E1 | No "role list" for FR-ORG-03 is defined, nor who keeps it. |
| G-92 | E1 | The six hall names for IN-10 and VAL-14 are not named, nor who keeps the list. |
| G-93 | E2 | How a card is created and which status and revision it starts with (relates to G-05). |
| G-94 | E2 | Every history entry needs a change request; language arrival and review renewal have none. |
| G-95 | E2 | "Print date": the date of this printing or a stored value. |
| G-96 | E3 | A filed request cannot be withdrawn or corrected (no cancel in ST-02). |
| G-97 | E4 | A mistake found after a revision is saved but before replacement has no path. |
| G-98 | E4, E5 | VAL-04 needs a saved new revision to confirm; a language-arrival card keeps its revision, so read literally it can never be confirmed. |

## 3. Dependencies across epics

Build order: E1 → E2 → E3 → E4; E6 → E7 → E5 (station languages come from placed elves, RULE-04); E8 after E2; E9 after E1 and E5; E10 after E3, E4, E8 and E9; E11 gates every epic. Story-level links, each with its reason, are in each epic file under "Dependencies from this epic's stories". For a document destination they are a table, not live links.

| From | Relationship | To | Why |
|---|---|---|---|
| E2 | is blocked by | E1 | Cards belong to a station and a board (FR-ORG-01, FR-ORG-02). |
| E3 | is blocked by | E2 | A change request moves cards through ST-01. |
| E4 | is blocked by | E3 | Only a needs-update card gets a new revision (FR-UPD-01). |
| E7 | is blocked by | E6 | Every free elf comes from a questionnaire answer (FR-QST-04). |
| E5 | is blocked by | E7 | Station languages are English plus the languages of placed elves (FR-LNG-01, RULE-04); arrival is triggered by a selection (RULE-05). |
| E5 | is blocked by | E2 | Language arrival moves current cards to paper to replace (FR-LNG-02). |
| E8 | is blocked by | E2 | A note is left against a card (FR-NM-01). |
| E9 | is blocked by | E1 | One guide per station (FR-SG-01). |
| E9 | relates to | E5 | A printed sheet holds every station language (FR-SG-10). |
| E10 | is blocked by | E3, E4, E8, E9 | Its figures count requests, closures, notes and guide actions. |
| E11 | relates to | E1–E10 | Every page and action is gated by role (FR-AUTH-02, §8). |

## 4. The older ticket tree

`_bmad-output/initiative-station-cards/tickets/` stays as it is. Three things in it conflict with this baseline and would need a decision before it is reconciled with this pack:

- It cites the older baseline's IDs throughout; none of them exists in the 16 December baseline.
- Its first epic lays a demo "Working as" role switch; FR-AUTH-05 says no role switcher exists.
- Its initiative invariant INV-04 says the system shall not feed rostering; this baseline's FR-POS places elves into positions. That is the conflict the baseline records as [DQ-05](../../requirements.md#dq-05).

## 5. What to settle first

The eight P1 questions of the baseline (§12: [DQ-05](../../requirements.md#dq-05), [DQ-25](../../requirements.md#dq-25), [DQ-06](../../requirements.md#dq-06), [DQ-07](../../requirements.md#dq-07), [DQ-02](../../requirements.md#dq-02), [DQ-17](../../requirements.md#dq-17), [DQ-19](../../requirements.md#dq-19), [DQ-21](../../requirements.md#dq-21)) hold back most NOT READY stories. Settling them, and recording each answer in `docs/decisions.md` (AGENTS rule 7), is the baseline's own next step 1–2. G-01 to G-08 can join that list.
