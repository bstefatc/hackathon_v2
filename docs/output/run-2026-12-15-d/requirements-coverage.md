# Requirements coverage — Bench Guide v3.2 business statement vs station-cards prototype

> **Status.** AI-generated audit, not reviewed by the team. Companion reports: [workflows.md](workflows.md) · [gap-analysis.md](gap-analysis.md) · [problem-to-workflow-coverage.md](problem-to-workflow-coverage.md).

## Audit metadata and scope

- Audit date / run ID: 2026-12-15 / `run-2026-12-15-d`
- Prototype URL: http://127.0.0.1:8080/ (commit `94b2d38`)
- Requirements sources and revisions: [`business-statement.md`](../../business-statement.md), last committed in `b0116e9`; status: proposed by Oleg Kuts, AI-drafted, not reviewed, not a team decision.
- In-scope roles and areas: four prototype roles; all reachable routes (see [workflows.md](workflows.md#application-inventory)).
- Exclusions and limitations: UI-only verification; no backend visible (state in `localStorage`); no authentication; physical print not tested. Year 2 options, "left out of the 10 December pack", money/budget and S4–S7 metrics are excluded as explicitly outside the pilot (see counting method).
- Report status: **Complete within stated scope**.

## Source inventory and counting method

Single source: `business-statement.md`. Locators use its headings: **WHO** = "Who needs help"; **P1–P4** = "The problem" sections 1–4; **HYP** = "Hypothesis: one solution" (bullet named in the locator); **MEAS** = "How we measure success"; **COND** = "Conditions for starting, stopping and expanding"; **MONEY** = "Money and Year 2".

- The statement has no requirement IDs, so `REQ-001`…`REQ-054` were assigned here by splitting each commitment into independently testable items (parents are named in the locator). Each ID is counted once.
- **Excluded with justification (not counted):** Year 2 options for returners (explicitly "not in the pilot"); S4–S7 metrics ("Outside the pilot"); budget/who pays/Year-2 ownership (MONEY — organisational decisions, no app behaviour); descriptive evidence paragraphs (who said what) and the "Left out on purpose" items except where they impose a restriction (REQ-054).
- **Organisational/offline items are retained** as requirements and classified **Not Verifiable** (the browser cannot show them).
- Statuses per the skill's legend: Fully Covered, Partially Covered, Not Covered, Contradictory, Not Verifiable. "Observed" evidence is UI-only. A "restrictive" tag marks purely prohibitive requirements (used only for the weighted metric in the problem report).

## Roles and business rules register

| Role / Rule ID | Description | Source locator | Linked requirement IDs |
| --- | --- | --- | --- |
| Role: setup technician / technician | Writes and verifies station cards by running the station; marks revision seen; replaces cards at safety stations | HYP Technician-written; Revision seen; Withdrawal | REQ-007, 008, 011, 021 |
| Role: shift lead / hall lead | Pulls cards, checks handover against Change strip, hands out Walk + strip, speaks returner welcome | HYP Withdrawal and handover; First-Hour Walk | REQ-013, 015, 020, 031–033 |
| Role: Quality | Classifies stations with technicians | HYP Stop Card | REQ-018 |
| Role: hall-office user | Uses the app (floor has paper only) | HYP intro | REQ-044 |
| Prototype roles | Santa (superadmin), Setup technician ("sees only requests"), Halls administrator, Hall responsible (Electronics only) — **no mapping to statement roles is defined** | prototype role switcher | OQ-001 |
| BR-001 | A card is *current* only once a technician has run the station | HYP Technician-written | REQ-008 |
| BR-002 | Safety station without verified card stays stopped; plain stations stay open | COND Stop/October; HYP Stop Card | REQ-018, 019 |
| BR-003 | Reports hall-level only; hide cells under 5 and single-technician/shift units | MEAS | REQ-035, 036 |
| BR-004 | App stores roles only; IT logs never joined; nothing recorded about an elf | COND Before real elves; HYP First-Hour Walk | REQ-045, 046 |
| BR-005 | No core-system change; read-only Hollow | HYP; COND | REQ-030, 049 |
| BR-006 | Shift lead pulls; at safety stations only a technician puts a new revision up | HYP Withdrawal | REQ-020, 021 |
| BR-007 | Pilot prints in English only | WHO | REQ-034 |
| BR-008 | Personal IT login, never shared | COND Logins | REQ-044 |
| BR-009 | Synthetic data until Helga Vinter's written view; export needs her written approval | COND Data protection | REQ-047, 048 |

## Coverage summary

| Status | Count | Percentage |
| --- | --- | --- |
| Fully Covered | 9 | 16.7% |
| Partially Covered | 10 | 18.5% |
| Not Covered | 18 | 33.3% |
| Contradictory | 8 | 14.8% |
| Not Verifiable | 9 | 16.7% |
| Total | 54 | 100.0% |

Fully covered rate: **16.7%** (9 / 54; percentages rounded to one decimal; they sum to 100.0%). Counts reconcile to the matrix below.

## Requirements traceability matrix

Workflow / evidence IDs: see [workflows.md](workflows.md). "—" = none applicable.

| Requirement ID | Source locator | Requirement / acceptance condition | Role | Workflow IDs | Expected | Observed | Evidence type / IDs | Coverage status | Rationale | Gap / question IDs |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| REQ-001 | HYP Revision code on every card | Card carries the steps for the elf at the bench | Tech/lead | WF-003 | Printed card lists steps | Print shows numbered steps with board, station | Observed EV-010 | Fully Covered | Content present; scope: UI print layout only | — |
| REQ-002 | HYP Revision code on every card | Card prints a **large** code like `ST-07 · Rev C` | Tech/lead | WF-003 | Large station+revision code | "K-014 · EL-01 · Soldering · Revision 2" in small text | Observed EV-010 | Partially Covered | Revision shown, not a large code in the stated form | GAP-002 |
| REQ-003 | HYP Revision code | Card prints last-verified date | Tech/lead | WF-003 | Date | Only "Printed <date time>" | Observed EV-010 | Not Covered | Print time is not verification date | GAP-002 |
| REQ-004 | HYP Revision code | Card prints verifier's **role** ("Confirmed by a setup technician") | Tech/lead | WF-003 | Role on card | Absent | Observed EV-010 | Not Covered | Role appears on guide sheets, not on cards | GAP-002 |
| REQ-005 | HYP Revision code | Card carries the blame-free "stop and call if it looks wrong" line | Tech/lead | WF-003 | Fixed line | Absent; footer tells how to replace the card | Observed EV-010 | Not Covered | Only step text may say "call"; no fixed line | GAP-002 |
| REQ-006 | HYP Revision code | Pre-switch-on checks readable with gloves on | Tech | WF-003 | Legible at bench | Cannot judge physical legibility from a screen | Not tested | Not Verifiable | Needs physical print trial | OQ-004 |
| REQ-007 | HYP Technician-written | Technicians write the station steps | Technician | WF-001, WF-002 | Technician role can author | Setup technician role cannot open cards; Admin/Hall resp./Santa edit | Observed EV-012, EV-017 | Contradictory | Authoring is open to non-technician roles and closed to the technician role | GAP-001, OQ-001 |
| REQ-008 | HYP Technician-written; BR-001 | Card counts as current only once a technician has run the station | Technician | WF-001, WF-002 | Run-check before Current | Save + tick of "STOP card down / new card hangs" makes card Current; no run check, no role | Observed EV-014, EV-015, EV-018 | Contradictory | Direct conflict with the rule: Current without a technician check | GAP-001, OQ-002 |
| REQ-009 | HYP Revision history | Every verified revision stays in the app | Any | WF-001, WF-002 | Revision trail | History lists all revisions and events | Observed EV-007, EV-018 | Fully Covered | Retention of revision and event rows demonstrated (UI-level) | — |
| REQ-010 | HYP Revision history | History records role only (verifier role) | Any | WF-002 | Role per revision | No role, no verifier in history | Observed EV-007 | Not Covered | Statement wants roles in history | GAP-001 |
| REQ-011 | HYP Revision seen → re-verify | Technician at the bench marks "revision seen" (trigger) | Technician | WF-001 | A "revision seen" action | Technician files "Board replaced" request with STOP tick; no "revision seen without replacement" and no lead "pull" trigger | Observed EV-016 | Partially Covered | Board-replacement trigger exists, other triggers absent | GAP-011 |
| REQ-012 | HYP Revision seen | Live card becomes *superseded / needs re-verify* | App | WF-001 | Status change | "Needs update"; bell on station and hall; Cards count up | Observed EV-006, EV-016 | Fully Covered | Status change demonstrated | — |
| REQ-013 | HYP Revision seen | Card and Change strip on lead's handover list until re-verified | Lead | WF-001 | Lead list | Cards list exists for Santa/Admin; Hall responsible redirected; no Change strip | Observed EV-003, EV-012 | Partially Covered | List present for other roles; lead role and strip missing | GAP-007, GAP-011 |
| REQ-014 | HYP Change strip | Change strip lists hall changes since last season, built from verified revisions | Lead | MW-003 | Strip output | No screen or print | Missing (EV-001–EV-011) | Not Covered | Absent after full route sweep | GAP-007 |
| REQ-015 | HYP Withdrawal: handover | Lead checks cards against the strip and swaps stale ones | Lead | MW-003 | Handover check | None | Missing | Not Covered | Depends on REQ-014 | GAP-007 |
| REQ-016 | HYP Revision seen; Stop Card | Safety station shows a Stop Card meanwhile | App/lead | WF-001, MW-002 | Stop Card in place | App records "STOP card hung" tick; physical card held by the mechanic; print of card blocked meanwhile | Observed EV-006, EV-016 | Partially Covered | Records presence, does not produce it | GAP-003 |
| REQ-017 | HYP Stop Card | Stop Card printed with team wording ("This station is not checked right now. Do not start it. Call the shift lead.") | App | MW-002 | Printable Stop Card | No Stop Card print | Missing | Not Covered | Form says mechanic keeps a stack of STOP cards | GAP-003 |
| REQ-018 | HYP Stop Card; COND Stop/October | Stations are classified safety vs plain; unclassified stay blocked | Technician/Quality | MW-002 | Classification, list | No classification field; stations listed with responsible role only | Missing EV-002, EV-016 | Not Covered | Safety-station list is also a launch precondition | GAP-003, OQ-003 |
| REQ-019 | COND Stop; HYP Stop Card | Plain stations stay open when a revision is pending | App | WF-001 | Only safety stations stop | STOP tick is mandatory for every request, including Woodcraft cutting (R-4) and non-safety boards | Observed EV-016, EV-004 | Contradictory | Mandatory STOP for all stations conflicts with the rule | GAP-003 |
| REQ-020 | HYP Withdrawal | Shift lead can pull a card | Lead | MW-002 | Pull action | None on any card page | Missing EV-006, EV-017 | Not Covered | Absent after targeted check | GAP-011 |
| REQ-021 | HYP Withdrawal (team proposal) | At safety stations only a technician puts a new revision up | Technician | WF-001 | Role-restricted | Admin/Hall resp./Santa can update; technician cannot | Observed EV-017 | Contradictory | Opposite of the stated restriction | GAP-001 |
| REQ-022 | HYP Withdrawal | If hook free new revision goes up at once; spares still out logged "unrecovered" | Lead | WF-001 | Replace + spares log | Confirm replacement exists; no spares/unrecovered log | Observed EV-015 | Partially Covered | Replacement confirmation only | GAP-011 |
| REQ-023 | HYP Revision seen | Reprints from hall stock the same day | App | WF-001 | Immediate print | Print enabled immediately after update (UI only; stock not testable) | Observed EV-014, EV-010 | Fully Covered | UI scope; physical stock out of scope | — |
| REQ-024 | HYP Revision seen / Withdrawal | Track until every stale paper card is replaced | App | WF-001 | Progress per request | 3-step progress (Updated n/m, Paper replaced n/m); request closes at completion | Observed EV-004, EV-015 | Fully Covered | Demonstrated end to end | — |
| REQ-025 | HYP Bench card sessions | Planned, covered bench-card sessions (technician + note-taker; Draft → LIVE) | Technician | MW-001 | Session record, Draft state | No Draft state or session | Missing EV-006, EV-013, EV-018 | Not Covered | Absent | GAP-010 |
| REQ-026 | MEAS Bench card-session hours | Hall-total bench-session hours reported | Santa | MW-001 | Hours metric | Absent from report | Missing EV-005 | Not Covered | — | GAP-009, GAP-010 |
| REQ-027 | HYP Tally items feed card steps | Sorted tally items become card steps | Technician | MW-005 | Link tally to steps | Absent | Missing EV-011 | Not Covered | — | GAP-010 |
| REQ-028 | P2 What we promise | Tally sorted into routine vs supervised questions | Technician | WF-004, MW-005 | Sorting | Guide has a "veteran shows this" option for hands-on answers; no tally | Observed (form), not exercised EV-020 | Partially Covered | Related classification only for answers | GAP-010 |
| REQ-029 | HYP Read-only Hollow source | Technician can link a Hollow page by hand; fixed rules flag placeholder/ownerless pages | Technician | MW-006 | Link + flags | Absent | Missing EV-006, EV-011 | Not Covered | — | GAP-013 |
| REQ-030 | HYP Read-only Hollow | App never writes to The Hollow | App | — | No write | No Hollow integration; no outbound calls beyond fonts (EV-025) | Observed EV-025 | Fully Covered | Restrictive; scope: browser-visible traffic only | GAP-015 |
| REQ-031 | HYP First-Hour Walk | First-Hour Walk printable from verified revisions | Lead | MW-004 | Print | Absent | Missing | Not Covered | — | GAP-007 |
| REQ-032 | HYP First-Hour Walk; WHO | Every arrival (incl. ~900 late starters) gets Walk + strip on paper; optional, nothing logged | Lead | MW-004 | Distribution | Absent | Missing | Not Covered | Distribution is partly offline | GAP-007 |
| REQ-033 | HYP Spoken returner welcome | Voluntary spoken question; nothing written; never changes placement | Lead | — | Offline conversation | No field records returners (consistent) | Not tested (offline) | Not Verifiable | Spoken practice; app has nothing to show | OQ-005 |
| REQ-034 | WHO | Pilot prints in English only | App | WF-002, WF-004 | English only | Cards in EN/PL/UK tabs, worker languages drive tabs; guide "machine translation… simulated"; PL stale text under new revision | Observed EV-008, EV-014, EV-019 | Contradictory | Multi-language cards conflict with English-only pilot; non-English print untested | GAP-006 |
| REQ-035 | MEAS Reports | Reports hall-level; never a name, role, shift or duration | Santa | WF-007 | No individuals | Hall × month only; text "No figure per position, shift or elf" | Observed EV-005 | Fully Covered | Restrictive; UI-level | GAP-014 |
| REQ-036 | MEAS Small groups | Hide cells under 5 and units with one technician or shift | Santa | WF-007 | Suppression | Counts 0–3 shown; page says no minimum is set | Observed EV-005, EV-030 | Contradictory | Statement says "we hide cells under 5" | GAP-008, OQ-006 |
| REQ-037 | MEAS Use | Weekly snapshots published | Santa | MW-007 | Weekly snapshots | Live monthly table | Missing EV-005 | Not Covered | — | GAP-009 |
| REQ-038 | MEAS S2 | Verified-edition coverage (verified current, Stop Card, unchecked counted apart), baseline then weeks 1–4 | Santa | WF-007, MW-007 | Coverage metric | Hall tiles show counts needing update; no coverage, no baseline | Observed EV-002, EV-005 | Partially Covered | Partial signal only | GAP-009 |
| REQ-039 | MEAS | Days from revision seen to verified card up, hall median only | Santa | WF-007 | Median | "Days from request to paper replaced, average" | Observed EV-005, EV-030 | Partially Covered | Average and different endpoints | GAP-009 |
| REQ-040 | MEAS S1 | Questions per newcomer from a neutral observer's hall tally | Observer | WF-004, WF-007 | Neutral tally | Responsible records New / Already there per hall-month; not per newcomer, not neutral observer | Observed EV-005, EV-022 | Partially Covered | App page itself states the limit | GAP-009, OQ-007 |
| REQ-041 | MEAS S3 | Anonymous tea-break slips on first weeks | Offline | — | Offline | Not an app function | Not tested | Not Verifiable | Collector undecided | OQ-007 |
| REQ-042 | MEAS Verified history share | Share of stations with verified revision history | Santa | WF-007 | Metric | Absent | Missing EV-005 | Not Covered | — | GAP-009 |
| REQ-043 | MEAS Santa's December check | Conversational check, answers never stored as fields | Offline | — | No fields | No such fields (consistent) | Not tested | Not Verifiable | Conversation outside app | OQ-005 |
| REQ-044 | COND Logins | Personal IT login, never shared | All | WF-008, MW-008 | Sign-in | Role dropdown; any viewer can pick Santa | Observed EV-012 | Not Covered | No authentication | GAP-012 |
| REQ-045 | COND IT logs; HYP First-Hour Walk | App stores roles only; nothing about an individual elf | App | WF-008 | No individual data | Workers page lists ELF-nnnn with years of experience and language | Observed EV-008 | Contradictory | Individual-level records conflict with roles-only and Eira's conditions | GAP-004 |
| REQ-046 | COND IT logs | IT logs never joined to the app | IT | — | Not visible | No backend visible | Not tested | Not Verifiable | Backend/IT | OQ-008 |
| REQ-047 | COND Data protection | Synthetic data until Helga's written view | App | — | Invented data | Footer "All data is invented" | Observed EV-001 | Fully Covered | Restrictive; prototype scope | — |
| REQ-048 | COND Data protection | Any export needs Helga's written approval | Council/DPO | — | Approval | No export function found | Not tested (organisational) | Not Verifiable | Approval is offline | OQ-008 |
| REQ-049 | HYP; COND Core systems | No core system changes | App | — | None | Only static assets and Google Fonts requests; state in localStorage | Observed EV-025 | Fully Covered | Restrictive; browser-visible scope | GAP-015 |
| REQ-050 | COND Council review | Council reviews the written design first | Council | — | Org gate | Not an app function | Not tested | Not Verifiable | Organisational | OQ-008 |
| REQ-051 | COND Card ownership | Station records answer who writes/reads cards and what went wrong, at hall level | Santa | WF-006, WF-007 | Ownership evidence | "Responsible: role" per station; "Stations with a role 9 of 9"; near-miss notes; no writer/reader record | Observed EV-002, EV-005, EV-024 | Partially Covered | Role ownership yes, writer/reader/what went wrong partly | OQ-009 |
| REQ-052 | COND Launch | Launch preconditions in place (safety list, run check, tally sorted, whose-hours answer, IT/hall split in writing) | Team | — | Org | Not an app function | Not tested | Not Verifiable | Organisational | OQ-008 |
| REQ-053 | COND Stop | Pilot-stop conditions (safety card wrong, veterans pulled, elf hurt) | Team | — | Org | No app signal; not testable | Not tested | Not Verifiable | Organisational | OQ-008 |
| REQ-054 | Left out on purpose | Anonymous near-miss notes per station are **out** of the pilot | App | WF-006 | Absent | Near-miss notes exist (card + month) on cards and a Notes page | Observed EV-009, EV-024 | Contradictory | Implemented what the statement leaves out | GAP-005 |

## Unverifiable items and prerequisites

| Requirement | Why not verifiable | Prerequisite |
| --- | --- | --- |
| REQ-006 | Physical legibility with gloves | Real print trial on hall stock |
| REQ-033, 043 | Spoken practice | Observation at the bench / December check |
| REQ-041 | Offline slips; collector undecided | Council review, decision on collector |
| REQ-046, 048 | IT logging and export approvals | IT and Helga Vinter's written position |
| REQ-050, 052, 053 | Organisational gates | Team/Council decisions |

## Ambiguities and parent requirement rollups

- Parents (not counted): **Revision code on every card** → REQ-002–005; **Technician-written, station-verified cards** → REQ-007, 008; **Revision seen → re-verify** → REQ-011–013; **Stop Card** → REQ-016–019; **Withdrawal and handover** → REQ-020–022, 015; **Reports** → REQ-035–040.
- Ambiguity A: "Revision seen" could mean a technician flag without a physical board swap; the prototype only models a board replacement (OQ-001/GAP-011).
- Ambiguity B: the "exact station-run check is agreed with technicians and Quality" — no acceptance condition exists, so REQ-008 is judged on the explicit rule alone.
- Ambiguity C: the statement's roles (technician, lead, Quality) do not map to the prototype's four roles (OQ-001).
- Ambiguity D: the statement scopes the pilot to **Electronics only**; the prototype lists six halls (Electronics 9 stations, others 3 each). Recorded as a scope discrepancy (GAP-017), not counted as a requirement.
