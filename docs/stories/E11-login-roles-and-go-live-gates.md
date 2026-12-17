# E11 — Login, roles and go-live gates

> **Status:** draft by Claude Code (requirements-to-stories skill), 16 December 2026. **Reviewed by the team.** Built only from [the baseline](../../requirements.md), a team-reviewed baseline adopted on 17 December 2026 ([`decisions.md` D-04](../decisions.md#d-04)). A proposal file: nothing in it is evidence, and no stakeholder has approved anything in it (AGENTS.md rules 2 and 5). How to read it, gaps G-01 to G-08 and cross-epic dependencies: [README](README.md).

**Epic status:** Draft · **Owner (PO):** TBC · **Capability:** CAP-12 · **Objectives:** OBJ-06 (gates support OBJ-01 to OBJ-07 by deciding when anything may run)

**Epic statement.** In order to keep every page behind a role and to start nothing on the live floor before the written conditions NPE stated are met, as North Pole Enterprises we want a login by role, a role matrix enforced on every page, and a set of dated written go-live gates, so that nothing tracks, ranks or assesses an individual elf (OBJ-06) and no real data is collected or run before the gates are passed.

**Background.** CAP-12 serves OBJ-06. Login roles are the five in R1-38; station roles are stored and shown but nobody logs in as them ([DQ-02](../../requirements.md#dq-02)). How a role is proved is open between a shared hall-office login and individual IT logins hidden from the tool ([DQ-24](../../requirements.md#dq-24); [`PIP-30`](../../knowledge/findings.csv#L256), [`PIP-33`](../../knowledge/findings.csv#L277), [`EIR-39`](../../knowledge/findings.csv#L292)). The gate rows (NFR-06, 07, 10 to 15, FR-QST-09) record conditions stated by Pip, the Works Council's chair and others; they are conditions, not agreements (AGENTS.md rule 5).

**Business value (measurable).**
| Measure | Baseline | Target | How measured |
|---|---|---|---|
| Go-live gates with a dated written record (NFR-06, NFR-07, NFR-10, NFR-11, NFR-12, NFR-14, NFR-15, FR-QST-09) | TBC — no baseline or target exists (no OKR; see README) | TBC — no baseline or target exists (no OKR; see README) | Count of gates for which the dated record exists before pilot |
| Roles that can open a page outside their set (PERM matrix) | TBC — no baseline or target exists (no OKR; see README) | TBC — no baseline or target exists (no OKR; see README) | Test per role per page (US-11.3) |

**Scope.** In: login and logout; role-based page access; enforcement of the §8 permission matrix; no-tracking data rule; technical log specification; deployment boundaries; the written go-live gates (role proof, Works Council review, retention, cost and ownership, pilot readiness). Out: the features the roles use (E1 to E10); the Council's design document content beyond the fields it must show (Council design, README); the decisions themselves, which are recorded in `docs/decisions.md` by the team, not by a story (AGENTS.md rule 7). Baseline §0 exclusions apply.

**Epic-level rules.** PERM-01 to PERM-14 as the matrix; NFR-04; NFR-01 to NFR-03; ENT-11; OBJ-06.

**Source of truth.** The role list and matrix are the baseline's R1-38 and §8. This tool keeps the role for the session only (FR-AUTH-04). The written decisions for the gates belong to NPE (IT, the Works Council, Pip, the sponsor) and to `docs/decisions.md`; this tool holds none of them.

**Dependencies.** Upstream: none (E11 gates all other epics, so it is a precondition for E1 to E10). Downstream: every epic needs a role to open its pages. External: IT (hosting, logins, log specification, outside reachability, ACT-10); the Works Council (NFR-10, FR-QST-09); Elf People (retention, ACT-09); Pip (support and ownership, NFR-07, NFR-15); the sponsor for cost (NFR-06).

**NFRs considered.** All of NFR-01 to NFR-07 and NFR-10 to NFR-15 are in this epic. NFR-08 (click count) belongs to E4 and E7; NFR-09 (print) to E2, E4 and E9. Accessibility, scalability and availability: no value in the baseline.

**Open questions.** [DQ-02](../../requirements.md#dq-02), [DQ-03](../../requirements.md#dq-03), [DQ-24](../../requirements.md#dq-24), [DQ-28](../../requirements.md#dq-28), [DQ-32](../../requirements.md#dq-32), [DQ-33](../../requirements.md#dq-33), [DQ-05](../../requirements.md#dq-05), [DQ-22](../../requirements.md#dq-22); gaps G-01, G-04, G-07, G-79, G-80.

**Child stories.**
| ID | Title | Readiness |
|---|---|---|
| US-11.1 | Log in by picking a role, and log out | READY, caveat ([DQ-24](../../requirements.md#dq-24)) |
| US-11.2 | The role decides what opens | READY, caveat (G-79) |
| US-11.3 | Enforce the permission matrix on every page | NOT READY ([DQ-02](../../requirements.md#dq-02), [DQ-03](../../requirements.md#dq-03), G-04, G-07) |
| US-11.4 | Keep the role only: no name, no login time, no tracking | READY |
| US-11.5 | Write the technical log specification | NOT READY (G-80) |
| US-11.6 | Keep the tool inside the hall office and off core systems | READY, caveat (G-01) |
| US-11.7 | Decide how a role is proved before the pilot | NOT READY ([DQ-24](../../requirements.md#dq-24)) |
| US-11.8 | Works Council review before any real answer | READY, caveat ([DQ-05](../../requirements.md#dq-05), [DQ-22](../../requirements.md#dq-22), [DQ-28](../../requirements.md#dq-28)) |
| US-11.9 | Write down retention, readers and purpose of contact data | NOT READY ([DQ-28](../../requirements.md#dq-28)) |
| US-11.10 | Written cost, hosting, support and ownership before the pilot | NOT READY ([DQ-32](../../requirements.md#dq-32)) |
| US-11.11 | Pilot readiness: scope, browser and printer | NOT READY ([DQ-33](../../requirements.md#dq-33), G-80) |

## US-11.1 — Log in by picking a role, and log out · READY, caveat (DQ-24)
**Background.** Nothing opens before a role is picked on the login page, and a Log out button ends the session. How a role is proved at the pilot is a separate decision (US-11.7). Source: FR-AUTH-01, FR-AUTH-05, ENT-11.
**Story.** As a person using the tool, I want to pick my role on a login page and log out beside it, so that only the pages for my role open and the next person starts clean.
**Design / screens.** TBC — no design reviewed.
**Business rules.** FR-AUTH-01; FR-AUTH-05 switching role only by logging out; ENT-11 one of five roles, no elf name, no login time.
**Acceptance criteria.**
```gherkin
Scenario: happy path
  Given no session
  When the person picks "hall responsible" on the login page
  Then the hall responsible's start page opens

Scenario: any page without a session
  Given no session
  When any page address is requested
  Then the login page opens

Scenario: log out
  Given a session with a role
  When the person presses Log out
  Then the role is forgotten
  And the login page opens

Scenario: no role switcher
  Given a session with a role
  Then no control switches to another role without logging out

Scenario: role proof
  When a role is picked
  Then TBC — DQ-24: shared hall-office login or individual IT logins is not decided

Scenario: failed login or locked session
  Then TBC — the baseline states no lockout or failure rule
```
**Out of scope.** How the role is proved (US-11.7); what the role opens (US-11.2); session lifetime (G-79).
**References.** FR-AUTH-01; FR-AUTH-05; ENT-11; [DQ-24](../../requirements.md#dq-24); G-79. Depends on: none.

## US-11.2 — The role decides what opens · READY, caveat (G-79)
**Background.** There are five login roles: Santa, halls administrator, hall responsible, technician and seasonal elf. A page outside the role's set sends the viewer to the role's start page. The technician's start page is Requests; the other four are not stated (G-79). Source: FR-AUTH-02, FR-AUTH-03, PERM-01.
**Story.** As a hall responsible, I want only the pages for my role to open, so that I see my own hall and nothing else.
**Design / screens.** TBC — no design reviewed.
**Business rules.** FR-AUTH-02 each role reaches only the pages in §8. FR-AUTH-03 redirect to start page. PERM-01 see halls, stations and cards: Santa yes, halls administrator yes, hall responsible own hall, technician and seasonal elf no.
**Acceptance criteria.**
```gherkin
Scenario: technician opens a hall page
  Given the role is technician
  When the technician opens a hall page
  Then the Requests page opens

Scenario: hall responsible, own hall
  Given the role is hall responsible of Electronics
  When they open an Electronics station
  Then it opens

Scenario: hall responsible, another hall
  When they open a station in another hall
  Then their start page opens (FR-AUTH-03)
  And TBC — G-07: the hall-wide waiting list (FR-VIS-03) and PERM-01 "own" disagree; the baseline picks neither

Scenario: seasonal elf
  Given the role is seasonal elf
  When the seasonal elf opens any page except the questionnaire
  Then their start page opens

Scenario: start pages of the other roles
  Then TBC — G-79: start pages for Santa, halls administrator, hall responsible and seasonal elf are not stated
```
**Out of scope.** Item-level rules inside a page (US-11.3).
**References.** FR-AUTH-02; FR-AUTH-03; PERM-01; G-07; G-79. Depends on: US-11.1.

## US-11.3 — Enforce the permission matrix on every page · NOT READY (DQ-02, DQ-03, G-04, G-07)
**Background.** The §8 matrix is the rule for which role can do what. Several rows cannot be built as written: the station's role has no login ([DQ-02](../../requirements.md#dq-02)), who may file a request is open ([DQ-03](../../requirements.md#dq-03)), the seasonal elf cannot reach the near-miss form (G-04), and one list across the factory contradicts "own hall" (G-07). Source: PERM-01 to PERM-14, FR-AUTH-02.
**Story.** As IT, I want every action refused to a role the matrix does not allow, so that no role can do what it must not.
**Design / screens.** N/A — rule enforcement.
**Business rules.** PERM-01 to PERM-14. `Y` allowed, `own` own hall only, `role` the station's responsible role.
**Acceptance criteria.**
1. AC1: PERM-01 as in US-11.2.
2. AC2: PERM-02 only the technician files a change request. TBC — [DQ-03](../../requirements.md#dq-03): who may file is open.
3. AC3: PERM-03 and PERM-05 write a revision and confirm replacement: Santa, halls administrator, hall responsible by the station's `role` entry; technician and seasonal elf no. TBC — [DQ-02](../../requirements.md#dq-02), [DQ-10](../../requirements.md#dq-10).
4. AC4: PERM-04 print a card: Santa yes, halls administrator yes, hall responsible own; technician and seasonal elf no (Inferred).
5. AC5: PERM-06 anyone in the hall office may leave a near-miss note. TBC — G-04: no login opens the form.
6. AC6: PERM-07 only the station's role reads note text. TBC — [DQ-02](../../requirements.md#dq-02).
7. AC7: PERM-08 only the seasonal elf fills in the questionnaire.
8. AC8: PERM-09 select an elf: Santa, halls administrator yes, hall responsible own hall; technician and seasonal elf no.
9. AC9: PERM-10 remove an elf: Santa and halls administrator only; the hall responsible has no remove control.
10. AC10: PERM-11 keep guides: hall responsible own hall only (Santa and halls administrator no, Inferred).
11. AC11: PERM-12 see the hall report: Santa, halls administrator yes, hall responsible own hall (Inferred).
12. AC12: PERM-13 only Santa sees the questionnaire answer count.
13. AC13: PERM-14 no role sees an elf's email or postal address anywhere.
14. AC14: A request outside the role's set is refused on the server as well as hidden in the page: TBC — the baseline names only the redirect (FR-AUTH-03).
**Out of scope.** The features themselves (E1 to E10); how the role is proved (US-11.7).
**References.** PERM-01 to PERM-14; FR-AUTH-02; [DQ-02](../../requirements.md#dq-02); [DQ-03](../../requirements.md#dq-03); [DQ-10](../../requirements.md#dq-10); G-04; G-07. Depends on: US-11.2.

## US-11.4 — Keep the role only: no name, no login time, no tracking · READY
**Background.** The tool keeps only the role in a session, and records nothing about which elf read, printed, confirmed or followed a card. Source: FR-AUTH-04, NFR-04, ENT-11.
**Story.** As the Works Council, I want the data model and the session to hold no name and no per-elf record, so that nothing tracks, ranks or assesses an individual elf.
**Design / screens.** N/A — data rule.
**Business rules.** FR-AUTH-04; NFR-04; OBJ-06; ENT-07 history holds revision, time and request, never a person.
**Acceptance criteria.**
1. AC1: The session store holds the role; no name and no login time is written.
2. AC2: A data model review finds no field for which elf read, printed, confirmed or followed a card.
3. AC3: A data model review finds no count per bench, shift or elf.
4. AC4: No ElfHR data is held (the data model has no ElfHR field, NFR-02).
5. AC5: The review is repeated whenever a field is added: TBC — the baseline does not say who runs it.
**Out of scope.** The technical log (US-11.5); questionnaire fields (E6, [DQ-05](../../requirements.md#dq-05)).
**References.** FR-AUTH-04; NFR-04; ENT-11; ENT-07; OBJ-06. Depends on: none.

## US-11.5 — Write the technical log specification · NOT READY (G-80)
**Background.** Any technical log must hold nothing pointing to an elf, be kept briefly, be used for security only and be written down for the Council. The prototype keeps no log; retention is not set and Pip cannot say what IT logs. The baseline has no DQ for this row (G-80). Source: NFR-05.
**Story.** As IT, I want a written log specification, so that the Works Council can see what is logged, for how long and for what.
**Design / screens.** N/A — document.
**Business rules.** NFR-05.
**Acceptance criteria.**
1. AC1: A written log specification exists and the Council has it.
2. AC2: The log holds nothing pointing to an elf: no name, no login time (FR-AUTH-04), no note time of day (US-8.2).
3. AC3: The log is used for security only.
4. AC4: The retention period is TBC — G-80, not set.
5. AC5: What IT logs outside the tool is TBC — G-80 (Pip cannot say).
**Out of scope.** Application features.
**References.** NFR-05; FR-AUTH-04; G-80; [`PIP-28`](../../knowledge/findings.csv#L251). Depends on: US-11.8 (the specification is part of what the Council sees).

## US-11.6 — Keep the tool inside the hall office and off core systems · READY, caveat (G-01)
**Background.** The tool runs in the North Pole data centre or on a hall office PC inside NPE's network, sends nothing outside, touches no core system and puts no screen or phone at a station. The questionnaire has to be answered before the season while the tool is inside the network (G-01); outside reachability is IT's call (ACT-10). Source: NFR-01, NFR-02, NFR-03.
**Story.** As IT, I want the tool to run only inside NPE's network and touch no core system, so that nothing leaves NPE and nothing in FORGE, ElfHR, LISTA, StockKeeper or Compass changes.
**Design / screens.** N/A — deployment rule.
**Business rules.** NFR-01; NFR-02; NFR-03.
**Acceptance criteria.**
1. AC1: The tool makes no outbound network call to an outside service.
2. AC2: There is no integration or data exchange with FORGE, ElfHR, LISTA, StockKeeper or Compass.
3. AC3: No change is needed to any core system during the freeze.
4. AC4: No station-side screen or phone flow exists; the bench gets paper only.
5. AC5: Machine translation by an outside provider is not used unless the rule is changed with Helga's written approval: TBC — [DQ-19](../../requirements.md#dq-19), E5.
6. AC6: Reachability of the questionnaire from outside the network is TBC — G-01, ACT-10.
**Out of scope.** Hosting choice and ownership (US-11.10).
**References.** NFR-01; NFR-02; NFR-03; ACT-10; G-01; [DQ-19](../../requirements.md#dq-19). Depends on: none.

## US-11.7 — Decide how a role is proved before the pilot · NOT READY (DQ-24)
**Background.** Before a pilot, NPE names how a role is proved and who grants each role. The choice is a shared hall-office login per role or individual IT logins hidden from the tool; the station role must also persist when the person behind it changes (NFR-13). Source: FR-AUTH-06, NFR-13, [DQ-24](../../requirements.md#dq-24).
**Story.** As the team, I want a written decision on how a role is proved and who grants it, so that the pilot has an agreed login.
**Design / screens.** N/A — decision record.
**Business rules.** FR-AUTH-06; NFR-13; FR-AUTH-04 (the tool sees only the role).
**Acceptance criteria.**
1. AC1: A dated decision exists in `docs/decisions.md` before the pilot, naming how a role is proved.
2. AC2: The decision names who grants each of the five roles.
3. AC3: The chosen option meets Eira Lund's five written requirements for the split: TBC — see [`EIR-39`](../../knowledge/findings.csv#L292); they are not restated here (rule 1).
4. AC4: Changing the person behind a station's role leaves the cards and history intact (NFR-13): TBC — [DQ-24](../../requirements.md#dq-24), Pip wants a named person behind each role.
5. AC5: Whether a shared login still identifies one elf on a one-person shift is TBC — [DQ-24](../../requirements.md#dq-24) ([`EIR-33`](../../knowledge/findings.csv#L260)).
**Out of scope.** The login screen (US-11.1).
**References.** FR-AUTH-06; NFR-13; [DQ-24](../../requirements.md#dq-24); [`PIP-30`](../../knowledge/findings.csv#L256); [`PIP-33`](../../knowledge/findings.csv#L277). Depends on: IT, the Works Council and Helga (external).

## US-11.8 — Works Council review before any real answer · READY, caveat (DQ-05, DQ-22, DQ-28)
**Background.** No real questionnaire answer is collected before the Works Council has seen the fields, readers, retention and purpose, and no launch happens before it has the design in writing. The row is a gate, built as a record. What it must show depends on open questions. Source: FR-QST-09, NFR-10; [`EIR-04`](../../knowledge/findings.csv#L80).
**Story.** As the team, I want a dated Council review record before go-live, so that no real answer is collected and nothing launches before the Council has seen the design.
**Design / screens.** N/A — gate.
**Business rules.** FR-QST-09; NFR-10; ACT-08.
**Acceptance criteria.**
1. AC1: A dated Works Council review record exists before go-live and before any real questionnaire answer is collected.
2. AC2: The design the Council sees states the stored fields, who reads them, the retention and the purpose.
3. AC3: The questionnaire accepts only test data until AC1 is met: TBC — how the tool enforces this is not stated.
4. AC4: The stored fields are TBC — [DQ-05](../../requirements.md#dq-05) (source conflict).
5. AC5: The minimum group size is TBC — [DQ-22](../../requirements.md#dq-22).
6. AC6: The retention is TBC — [DQ-28](../../requirements.md#dq-28).
**Out of scope.** The Council's decision; this story records that it was shown the design, not that it agreed (AGENTS.md rule 5).
**References.** FR-QST-09; NFR-10; ACT-08; [DQ-05](../../requirements.md#dq-05); [DQ-22](../../requirements.md#dq-22); [DQ-28](../../requirements.md#dq-28); E6. Depends on: US-11.5; US-11.9. Blocks: E6 (collecting any real answer).

## US-11.9 — Write down retention, readers and purpose of contact data · NOT READY (DQ-28)
**Background.** Retention, readers and purpose of email, postal address and preferred station are to be written down and enforced by deletion. No period is set, and no source states who can read them. PERM-14 states that no role sees email or postal address. Source: NFR-12; end-of-season freeing is G-06.
**Story.** As Elf People and the Works Council, I want a written retention rule that the tool enforces by deletion, so that contact data is not kept longer than it is used.
**Design / screens.** N/A — rule and deletion function.
**Business rules.** NFR-12; PERM-14; ENT-10.
**Acceptance criteria.**
1. AC1: A written rule states retention, readers and purpose for email, postal address and preferred station.
2. AC2: The retention period is TBC — [DQ-28](../../requirements.md#dq-28).
3. AC3: When the period ends the tool deletes the data: TBC — the deletion function and its trigger are not specified; G-06 (nothing frees elf records at season end).
4. AC4: No role can read the stored email or postal address (PERM-14).
**Out of scope.** The sending step (E7, [DQ-16](../../requirements.md#dq-16)).
**References.** NFR-12; PERM-14; ENT-10; [DQ-28](../../requirements.md#dq-28); G-06. Depends on: US-11.8.

## US-11.10 — Written cost, hosting, support and ownership before the pilot · NOT READY (DQ-32)
**Background.** Build and the first season are to cost under €50,000. Before a pilot, NPE names hosting, who builds and patches, who supports in January, who owns it afterwards, and what happens if that person leaves. IT's running the tool and a hall role owning the content are to be written down. Nobody is named for the budget ([DQ-32](../../requirements.md#dq-32)). Source: NFR-06, NFR-07, NFR-15.
**Story.** As the sponsor, I want a costed sheet and a written ownership arrangement before the pilot, so that nobody is left carrying the tool unnamed.
**Design / screens.** N/A — document.
**Business rules.** NFR-06; NFR-07; NFR-15.
**Acceptance criteria.**
1. AC1: A costed sheet exists before the pilot, showing build and first-season cost against the €50,000 limit.
2. AC2: The sheet states the total yearly cost, whose time it takes and who pays next year.
3. AC3: A written arrangement names hosting, who builds and patches, who supports in January, who owns it afterwards and what happens if that person leaves.
4. AC4: The split between IT running the tool and a hall role owning content accuracy is written down.
5. AC5: The names and budget holder are TBC — [DQ-32](../../requirements.md#dq-32).
**Out of scope.** The cost itself and the choice of owner.
**References.** NFR-06; NFR-07; NFR-15; ACT-10; [DQ-32](../../requirements.md#dq-32); [`PIP-29`](../../knowledge/findings.csv#L255). Depends on: none.

## US-11.11 — Pilot readiness: scope, browser and printer · NOT READY (DQ-33, G-80)
**Background.** Nothing runs on the live floor before the Night. The first pilot covers Electronics stations with Glowbot boards. The tool works in the hall office browser and printer that NPE names, and none is named. Source: NFR-11, NFR-14.
**Story.** As the team, I want a pilot plan and a tested environment, so that the first run covers only the stations and the equipment that were named.
**Design / screens.** N/A — plan and test.
**Business rules.** NFR-11; NFR-14; NFR-09 (print test).
**Acceptance criteria.**
1. AC1: A pilot plan names the Electronics stations with Glowbot boards and a start after the Night.
2. AC2: No station outside the plan is live.
3. AC3: The pilot months are TBC — [DQ-33](../../requirements.md#dq-33) (February to August or January to August).
4. AC4: The hall office browser and printer are named, and the tool is tested on them: TBC — G-80, not named.
5. AC5: The paper test in NFR-09 is run on that printer.
**Out of scope.** The pilot's results; any floor screen (NFR-01).
**References.** NFR-11; NFR-14; NFR-09; [DQ-33](../../requirements.md#dq-33); G-80. Depends on: US-11.10.

## Dependencies from this epic's stories
| From | Relationship | To | Why |
|---|---|---|---|
| E1 to E10 | is blocked by | US-11.1, US-11.2 | every page needs a role |
| US-11.3 | is blocked by | [DQ-02](../../requirements.md#dq-02), [DQ-03](../../requirements.md#dq-03) | roles and matrix rows are open |
| US-11.3 | relates to | E8 | G-04 seasonal elf and the near-miss form |
| US-11.3 | relates to | E3 | G-07 factory-wide list against "own hall" |
| US-11.8 | blocks | E6 | no real answer before the Council review |
| US-11.9 | relates to | E6, E7 | retention of questionnaire data (G-06) |
| US-11.6 | relates to | E5 | machine translation and outside services ([DQ-19](../../requirements.md#dq-19)) |
| US-11.5 | is blocked by | US-11.8 | the Council sees the log specification |
| US-11.11 | is blocked by | US-11.10 | hosting and ownership named first |
| US-11.7 | blocks | US-11.1 | the pilot login (the demo login is a role picker) |

## Quality gate
| Story | Structure | INVEST | Value/telemetry | NFRs | Edge cases | Traceability | Scope | Consistency | Verdict |
|---|---|---|---|---|---|---|---|---|---|
| US-11.1 | pass | pass | gap — epic value TBC | pass — NFR-04 | gap — failure, lockout | pass | pass | pass | READY, caveat |
| US-11.2 | pass | pass | gap — epic value TBC | pass | gap — G-07, start pages | pass | pass | pass | READY, caveat |
| US-11.3 | pass | gap — too big, DQ-blocked | gap — epic value TBC | pass — PERM, NFR-04 | gap — server check | pass | pass | gap — G-04, G-07 | NOT READY |
| US-11.4 | pass | pass | gap — epic value TBC | pass — NFR-04 | pass | pass | pass | pass | READY |
| US-11.5 | pass | gap — spec missing | gap — epic value TBC | pass — NFR-05 | gap — retention | pass | pass | pass | NOT READY |
| US-11.6 | pass | pass | gap — epic value TBC | pass — NFR-01 to 03 | gap — G-01 reach | pass | pass | pass | READY, caveat |
| US-11.7 | pass | gap — decision pending | gap — epic value TBC | pass | gap — [DQ-24](../../requirements.md#dq-24) | pass | pass | pass | NOT READY |
| US-11.8 | pass | pass | gap — epic value TBC | pass — NFR-10 | gap — enforcement | pass | pass | pass | READY, caveat |
| US-11.9 | pass | gap — period unset | gap — epic value TBC | pass — NFR-12 | gap — deletion | pass | pass | pass | NOT READY |
| US-11.10 | pass | gap — names unset | gap — epic value TBC | pass — NFR-06/07 | gap — owner leaves | pass | pass | pass | NOT READY |
| US-11.11 | pass | gap — not named | gap — epic value TBC | pass — NFR-11/14 | gap — months | pass | pass | pass | NOT READY |

US-11.3 is large (14 rules). It is kept whole as one gate over the matrix; the team may split it per PERM row when the open rows are settled.

## Gaps found in this epic
- **G-79** The start page of Santa, the halls administrator, the hall responsible and the seasonal elf is not stated (only the technician's, Requests). No session length, idle timeout or concurrent-session rule is stated either.
- **G-80** NFR-05 (log retention, what IT logs) and NFR-14 (hall office browser and printer) are Unresolved with no `DQ` row behind them, so no question in §12 says what to settle.

## Coverage
| Requirement | Story |
|---|---|
| FR-AUTH-01 | US-11.1 |
| FR-AUTH-02 | US-11.2, US-11.3 |
| FR-AUTH-03 | US-11.2 |
| FR-AUTH-04 | US-11.4 |
| FR-AUTH-05 | US-11.1 |
| FR-AUTH-06 | US-11.7 |
| ENT-11 | US-11.1, US-11.4 |
| PERM-01 | US-11.2, US-11.3 |
| PERM-02 to PERM-14 | US-11.3 |
| NFR-01, NFR-02, NFR-03 | US-11.6 |
| NFR-04 | US-11.4 |
| NFR-05 | US-11.5 |
| NFR-06, NFR-07 | US-11.10 |
| NFR-10 | US-11.8 |
| NFR-11 | US-11.11 |
| NFR-12 | US-11.9 |
| NFR-13 | US-11.7 |
| NFR-14 | US-11.11 |
| NFR-15 | US-11.10 |
| FR-QST-09 | US-11.8 |
