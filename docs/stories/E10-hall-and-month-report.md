# E10 — Hall-and-month report

> **Status:** draft by Claude Code (requirements-to-stories skill), 16 December 2026. **Reviewed by the team.** Built only from [the baseline](../../requirements.md), a team-reviewed baseline adopted on 17 December 2026 ([`decisions.md` D-04](../decisions.md#d-04)). A proposal file: nothing in it is evidence, and no stakeholder has approved anything in it (AGENTS.md rules 2 and 5). How to read it, gaps G-01 to G-08 and cross-epic dependencies: [README](README.md).

**Epic status:** Draft · **Owner (PO):** TBC · **Capability:** CAP-11 · **Objectives:** OBJ-07 (bounded by OBJ-06)

**Epic statement.** In order to see whether cards follow board changes and whether newcomer questions are falling, as North Pole Enterprises we want a report of counts by hall and month only, each with its stated limit, so that progress is measured at hall and month level and nothing ranks, tracks or assesses an individual elf or a hall against another (OBJ-07, OBJ-06).

**Background.** CAP-11 serves OBJ-07. The baseline's sources for "hall and month only" are [`EIR-21`](../../knowledge/findings.csv#L170) and [`EIR-49`](../../knowledge/findings.csv#L332); the minimum group size is the Works Council's to set ([`EIR-05`](../../knowledge/findings.csv#L81)), and single-technician units are "as good as a name" ([`EIR-50`](../../knowledge/findings.csv#L333)). No side-by-side ranking of halls is offered ([`EIR-19`](../../knowledge/findings.csv#L157); [`BRA-17`](../../knowledge/findings.csv#L116) is a group round). Two sample-data sources cannot feed any figure (IN-14, IN-15).

**Business value (measurable).**
| Measure | Baseline | Target | How measured |
|---|---|---|---|
| Days from change request to paper replaced, by hall and month (RULE-09, proposal, [DQ-21](../../requirements.md#dq-21)) | TBC — no baseline or target exists (no OKR; see README) | TBC — no baseline or target exists (no OKR; see README) | Filed time and closed time of each request (RULE-02, E3, E4) |
| Share of stations with a responsible role, by hall (RULE-08) | TBC — no baseline or target exists (no OKR; see README) | TBC — no baseline or target exists (no OKR; see README) | Stations with a role divided by all stations in the hall, for example 4 of 5 is 80% |

**Scope.** In: the report screen and its figures FR-RPT-01 to FR-RPT-06, the limit text, small-cell suppression, who sees it, the no-ranking and no-returner rules. Out: the counters themselves (E3, E4, E8, E9 produce the data); the minimum group size value ([DQ-22](../../requirements.md#dq-22), Works Council); returner measures (outside the tool, [DQ-23](../../requirements.md#dq-23)); incident log and exit survey (not usable, IN-14, IN-15); per-station, per-shift or per-person views (never built, NFR-04). Baseline §0 exclusions apply.

**Epic-level rules.** RULE-08; RULE-09 (proposed); RULE-10; OUT-06; PERM-12; NFR-04; OBJ-06 (nothing tracks, ranks or assesses an elf).

**Source of truth.** This tool owns every figure shown, computed from its own records (change requests ENT-08, stations ENT-02, notes ENT-09, monthly counters ENT-15, guide states ENT-13). Nothing is read from ElfHR, the incident log or the exit survey (NFR-02, IN-14, IN-15).

**Dependencies.** Upstream: E3 and E4 (request filed and closed times; closing needs the replacement tick); E1 (stations and role); E8 (notes); E9 (counters). Downstream: the measures named in OUT-06. External: the Works Council for the minimum group size ([DQ-22](../../requirements.md#dq-22)).

**NFRs considered.** Privacy NFR-04 (no per-bench, shift or elf count). NFR-09 print if the report is printed: not stated (TBC). NFR-01 (report is read in the hall office). Not applicable: availability, scalability, accessibility (no value in the baseline).

**Open questions.** [DQ-21](../../requirements.md#dq-21), [DQ-22](../../requirements.md#dq-22), [DQ-23](../../requirements.md#dq-23); gaps G-77, G-78.

**Child stories.**
| ID | Title | Readiness |
|---|---|---|
| US-10.1 | Days from request to paper replaced | NOT READY ([DQ-21](../../requirements.md#dq-21)) |
| US-10.2 | Stations with a role and requests at stations with none | READY |
| US-10.3 | Near-miss notes, guide questions and sheets by hall and month | READY, caveat (G-78) |
| US-10.4 | Print each figure's stated limit | READY, caveat (G-77) |
| US-10.5 | Suppress small hall-month cells | NOT READY ([DQ-22](../../requirements.md#dq-22)) |
| US-10.6 | Who sees the report, and no ranking | READY |
| US-10.7 | Count no returners; use only the tool's own records | READY, caveat ([DQ-23](../../requirements.md#dq-23)) |

## US-10.1 — Days from request to paper replaced · NOT READY (DQ-21)
**Background.** R1-34 names the measure, but no source says whether it is counted per card or per request or in which month. RULE-09 is a proposal: calendar days from filed time to closed time, in the month the request closed. The figure in the prototype shows with its unit undefined. Source: FR-RPT-01, RULE-09.
**Story.** As the halls administrator, I want the days from change request to paper replaced by hall and month, so that I can see whether cards follow board changes.
**Design / screens.** TBC — no design reviewed.
**Business rules.** RULE-09 (Unresolved, [DQ-21](../../requirements.md#dq-21)). RULE-02 closed time is the last flagged card's confirmation. FR-RPT-01 no station, shift or person split.
**Acceptance criteria.**
```gherkin
Scenario: example per the proposed rule
  Given a request filed on 3 February and closed on 7 February
  When the report is shown for the hall
  Then the figure is 4 days, counted in February
  # Assumption: RULE-09 (proposal, DQ-21). Per card vs per request is not settled.

Scenario: request still open
  Given a request has no closed time
  Then it is not counted in any month's figure
  # TBC — DQ-21: not stated whether open requests appear anywhere in this figure

Scenario: request filed in one month and closed in the next
  Given filed on 28 February and closed on 2 March
  Then the days are reported in March

Scenario: many requests in a month
  Then TBC — DQ-21: how they are combined (average, sum, other) is not stated

Scenario: no person or station split
  Then the figure has no split by station, shift or person
```
**Out of scope.** Closing a request (E4, FR-CHG-08); small cells (US-10.5).
**References.** FR-RPT-01; RULE-09; RULE-02; [DQ-21](../../requirements.md#dq-21); G-77. Depends on: E3; E4.

## US-10.2 — Stations with a role and requests at stations with none · READY
**Background.** Two counts that show where nobody answers for a card. Source: FR-RPT-02, FR-RPT-03, RULE-08, EC-03.
**Story.** As the halls administrator, I want the share of stations with a responsible role and the count of open requests at stations with none, so that I can see where cards have no owner.
**Design / screens.** TBC — no design reviewed.
**Business rules.** RULE-08 share per hall is stations with a role divided by all stations in the hall. FR-RPT-02 by hall and month. FR-RPT-03 by hall.
**Acceptance criteria.**
```gherkin
Scenario: share of stations with a role
  Given a hall has 5 stations and 4 have a responsible role
  When the report is shown
  Then the share for the hall is 80%

Scenario: hall with no stations
  Given a hall has no stations
  Then TBC — division by zero is not addressed in the baseline

Scenario: open requests at stations with no role
  Given 2 open requests are at stations whose role is "not assigned" in a hall in March
  Then the count for that hall and March is 2

Scenario: a role is assigned later
  Given a station's role changes from "not assigned" to a role
  Then the share and the count follow the new state
  # TBC — G-78: as at which date a month's open count is taken
```
**Out of scope.** Assigning roles (E1); blocking revisions at a roleless station (E4, FR-VIS-05).
**References.** FR-RPT-02; FR-RPT-03; RULE-08; EC-03; FR-VIS-04; G-78. Depends on: E1; E3.

## US-10.3 — Near-miss notes, guide questions and sheets by hall and month · READY, caveat (G-78)
**Background.** Four count families come from E8 and E9 and are shown as stored. Source: FR-RPT-04, FR-RPT-05, FR-RPT-06, RULE-10, FR-NM-04.
**Story.** As the halls administrator, I want near-miss note counts, new and "already in the guide" question counts and the number of guide sheets and open questions by hall and month, so that I can see whether notes and guide use are moving without seeing anyone.
**Design / screens.** TBC — no design reviewed.
**Business rules.** FR-NM-04; RULE-10 counters keyed by hall and calendar month; FR-RPT-06 sheets and open questions per hall.
**Acceptance criteria.**
1. AC1: The near-miss figure for a hall and month equals the notes stored for that hall and month (E8).
2. AC2: The "new" and "already in the guide" figures equal the ENT-15 counter values, for example two presses in March in Electronics shows 2.
3. AC3: The sheet count and the open-question count per hall match the guide states printed and open (ST-03); whether "closed" sheets count as sheets: TBC — baseline says "guide sheets" without naming states.
4. AC4: No figure is split by station, shift, bench or person.
5. AC5: A figure for a hall-month with no activity shows 0 or is blank: TBC — G-78.
**Out of scope.** Producing the counters (E8, E9); suppression (US-10.5).
**References.** FR-RPT-04; FR-RPT-05; FR-RPT-06; RULE-10; FR-NM-04; ENT-15; G-78. Depends on: E8; E9.

## US-10.4 — Print each figure's stated limit · READY, caveat (G-77)
**Background.** Every figure prints its limit beside it, for example that fewer questions can mean elves stopped asking. Only that one wording is given. Source: FR-RPT-07; the baseline cites [`HAL-12`](../../knowledge/findings.csv#L13) and [`MIR-04`](../../knowledge/findings.csv#L48) for it.
**Story.** As the halls administrator, I want each figure to show its limit, so that nobody reads a figure as more than it says.
**Design / screens.** TBC — no design reviewed.
**Business rules.** FR-RPT-07; OUT-06.
**Acceptance criteria.**
```gherkin
Scenario: each figure shows its limit
  Given the report is shown
  Then every figure has its limit text beside it

Scenario: guide questions figure
  Given the new-questions figure is shown
  Then its limit text says that fewer questions can mean elves stopped asking

Scenario: other figures
  Then the limit text of each other figure is TBC — G-77, no wording in the baseline

Scenario: a figure without a limit
  Then TBC — the baseline does not say whether a figure may be shown without one; the AC says it may not
```
**Out of scope.** Writing the limit wording (the team and the Council, G-77).
**References.** FR-RPT-07; OUT-06; G-77. Depends on: US-10.1 to US-10.3.

## US-10.5 — Suppress small hall-month cells · NOT READY (DQ-22)
**Background.** A hall-month with one newcomer or one note can point to one person. The Works Council sets the minimum group size; none is set. Source: FR-RPT-08, EC-18.
**Story.** As the Works Council, I want any hall-month figure below the minimum group size suppressed, so that a figure cannot point to a single elf.
**Design / screens.** TBC — no design reviewed.
**Business rules.** FR-RPT-08; EC-18 a hall-month with one newcomer or one note is suppressed; NFR-04.
**Acceptance criteria.**
1. AC1: A hall-month cell with fewer than the minimum group size shows as suppressed, not as its number.
2. AC2: The minimum group size is TBC — [DQ-22](../../requirements.md#dq-22), no value is set; it is a setting, not a number fixed in the code.
3. AC3: A cell with one note or one newcomer is suppressed (EC-18), whatever the threshold.
4. AC4: Whether a suppressed cell is included in a total is TBC — [DQ-22](../../requirements.md#dq-22).
5. AC5: Whether the rule covers every figure (days, shares, counts) or only counts is TBC — [DQ-22](../../requirements.md#dq-22).
**Out of scope.** Choosing the threshold (Works Council); single-bench stations' note text (E8, EC-17).
**References.** FR-RPT-08; EC-18; EC-17; [DQ-22](../../requirements.md#dq-22); [`EIR-05`](../../knowledge/findings.csv#L81); [`EIR-50`](../../knowledge/findings.csv#L333). Depends on: US-10.1 to US-10.3.

## US-10.6 — Who sees the report, and no ranking · READY
**Background.** The report is seen by Santa, the halls administrator and a hall responsible for their own hall; it never ranks halls. Source: PERM-12 (Inferred), FR-RPT-09 (Inferred), OBJ-06.
**Story.** As a hall responsible, I want to see my own hall's report and nothing that sets my hall against another, so that the figures are used to see progress and not to compare people or halls.
**Design / screens.** TBC — no design reviewed.
**Business rules.** PERM-12. FR-RPT-09 no sort by hall performance, no league table. Assumption: Santa and the halls administrator see the report by extension of their rights (baseline §13).
**Acceptance criteria.**
```gherkin
Scenario: hall responsible sees own hall
  Given a hall responsible of the Electronics hall
  When they open the report
  Then they see the Electronics figures only

Scenario: Santa and halls administrator
  When Santa or the halls administrator open the report
  Then they see every hall's figures

Scenario: technician and seasonal elf
  When a technician or a seasonal elf looks for the report
  Then it does not open and their start page opens (FR-AUTH-03)

Scenario: no ranking
  Given the report shows several halls
  Then halls are listed in the fixed hall-list order (IN-10)
  And no control sorts them by a figure
  And no league table exists

Scenario: a hall responsible sees no other hall's figure
  Given PERM-12 gives the hall responsible "own"
  Then no other hall's figure is shown to them
```
**Out of scope.** Role login (E11); what each figure counts (US-10.1 to US-10.3).
**References.** PERM-12; FR-RPT-09; IN-10; OBJ-06; [`EIR-19`](../../knowledge/findings.csv#L157). Depends on: E11.

## US-10.7 — Count no returners; use only the tool's own records · READY, caveat (DQ-23)
**Background.** The returner measure stays outside the tool; who runs it is open ([DQ-23](../../requirements.md#dq-23)). The sample incident log has no card or cause field and the exit survey cannot be joined to an elf, so neither feeds a figure. Source: FR-RPT-10, IN-14, IN-15, NFR-02.
**Story.** As the Works Council, I want no returner count and no figure from sources that cannot carry one, so that the report cannot become an individual record.
**Design / screens.** N/A — data rule, no screen.
**Business rules.** FR-RPT-10; IN-14; IN-15; NFR-04; NFR-02 (no ElfHR).
**Acceptance criteria.**
1. AC1: No returner field, count or filter exists in any report or in the data model.
2. AC2: The report reads only the tool's own records; no data from ElfHR, the incident log or the exit survey is imported.
3. AC3: No figure says that cards reduced incidents or exits, because the incident log cannot show it (IN-14) and the survey cannot be joined (IN-15).
4. AC4: Who runs the returner measure outside the tool is TBC — [DQ-23](../../requirements.md#dq-23).
**Out of scope.** The returner measure itself (paper slips, [DQ-23](../../requirements.md#dq-23)).
**References.** FR-RPT-10; IN-14; IN-15; NFR-02; NFR-04; [DQ-23](../../requirements.md#dq-23). Depends on: none.

## Dependencies from this epic's stories
| From | Relationship | To | Why |
|---|---|---|---|
| US-10.1 | is blocked by | E3, E4 | filed and closed times of a request |
| US-10.2 | is blocked by | E1 | stations and roles |
| US-10.3 | is blocked by | E8, E9 | notes and counters |
| US-10.5 | is blocked by | [DQ-22](../../requirements.md#dq-22) | threshold set by the Works Council |
| US-10.6 | is blocked by | E11 | role gating |
| US-10.4, US-10.5 | relates to | US-10.1 to US-10.3 | apply to every figure |
| US-10.7 | relates to | E6 | no returner field in the questionnaire |

## Quality gate
| Story | Structure | INVEST | Value/telemetry | NFRs | Edge cases | Traceability | Scope | Consistency | Verdict |
|---|---|---|---|---|---|---|---|---|---|
| US-10.1 | pass | gap — unit undefined | gap — epic value TBC | pass — NFR-04 | gap — combine rule | pass | pass | pass | NOT READY |
| US-10.2 | pass | pass | gap — epic value TBC | pass | gap — zero stations | pass | pass | pass | READY |
| US-10.3 | pass | pass | gap — epic value TBC | pass — NFR-04 | gap — empty month | pass | pass | pass | READY, caveat |
| US-10.4 | pass | pass | gap — epic value TBC | pass | gap — wording | pass | pass | pass | READY, caveat |
| US-10.5 | pass | gap — no threshold | gap — epic value TBC | pass — NFR-04 | gap — totals | pass | pass | pass | NOT READY |
| US-10.6 | pass | pass | gap — epic value TBC | pass | pass | pass | pass | pass | READY |
| US-10.7 | pass | pass | gap — epic value TBC | pass — NFR-02 | pass | pass | pass | pass | READY, caveat |

## Gaps found in this epic
- **G-77** FR-RPT-07 requires a limit text beside each figure but gives one example only; the wording for the other figures (days, share of stations with a role, near-miss count, sheet and question counts) is not written anywhere.
- **G-78** FR-RPT-02 is "by hall and month" but a request is open or closed at a moment: the baseline does not say whether a month's count is taken at month end, at any time in the month, or by filing month. It also states no empty-state rule (a hall-month with no activity, a hall with no stations).

## Coverage
| Requirement | Story |
|---|---|
| FR-RPT-01 | US-10.1 |
| FR-RPT-02 | US-10.2 |
| FR-RPT-03 | US-10.2 |
| FR-RPT-04 | US-10.3 |
| FR-RPT-05 | US-10.3 |
| FR-RPT-06 | US-10.3 |
| FR-RPT-07 | US-10.4 |
| FR-RPT-08 | US-10.5 |
| FR-RPT-09 | US-10.6 |
| FR-RPT-10 | US-10.7 |
| RULE-08 | US-10.2 |
| RULE-09 | US-10.1 |
| OUT-06 | US-10.1, US-10.3, US-10.4 (held across the report) |
| PERM-12 | US-10.6 |
| EC-18 | US-10.5 |
| IN-14 | US-10.7 |
| IN-15 | US-10.7 |
