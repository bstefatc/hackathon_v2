# E7 — Hall-and-month report

> **Status:** draft by Claude Code (requirements-to-stories skill), 15 December 2026. **Not reviewed by the team.** Split from one story pack into one file per epic on 15 December 2026. Built only from [`requirements.md`](../requirements.md), an unreviewed draft no team decision adopts. A proposal file: nothing in it is evidence, and no stakeholder has approved anything in it (AGENTS.md rules 2 and 5). How to read it, the cross-cutting constraints and gaps that span epics: [README](README.md).

**Epic status:** Draft · **Owner (PO):** TBC · **Capability:** CAP-08 · **Objective:** OBJ-06

**Epic statement.** In order to show whether cards reach the floor and the binder answers questions, inside the Works Council agreement, as North Pole Enterprises we want a report grouped by hall and month only, so that progress is visible and no elf is tracked or ranked (company §6).

**Background.** Hall-level card counts are "a record about equipment and about the hall" ([`EIR-49`](../../knowledge/findings.csv?plain=1#L332), alone, a description). Santa wants results across more than one hall ([`SAN-16`](../../knowledge/findings.csv?plain=1#L279)) and nobody "ranked or watched" ([`SAN-11`](../../knowledge/findings.csv?plain=1#L199)).

**Business value (measurable).**

| Measure | Baseline | Target | How measured |
|---|---|---|---|
| Report cells that break the minimum group size | TBC | 0 | US-703, once ROQ-16 sets the size |

**Scope.** In: the card report, the guide report, small-cell suppression, the side-by-side rule. Out: any count by bench, shift, elf or role holder (INV-03).

**Epic-level rules.** INV-03, INV-04; BR-13, BR-16.

**Source of truth.** Derived from E3 history (BR-13), E5 notes and E6 ask counts.

**Dependencies.** Upstream: E3, E5, E6. External: Works Council (ROQ-16, ROQ-17).

**Open questions.** ROQ-16, ROQ-17, ROQ-25; SG-10.

**Child stories.** US-701 to US-704.

## US-701 — Report cards and notes per hall · READY, caveat (SG-10, ROQ-16)
**Background.** Bram would stop if no role gets hours ([`BRA-23`](../../knowledge/findings.csv?plain=1#L163)). Source: FR-RPT-01.
**Story.** As Santa, I want per hall the stations with a role, open requests at stations with no role, average days from request to paper replaced, and near-miss notes per month, so that I can see whether card changes reach the floor.
**Business rules.** BR-13 (days per request = latest `current` time among its cards in the hall − request time; hall value = mean over closed requests, 1 decimal, with the request count).
**Acceptance criteria.**
```gherkin
Scenario: Days to paper replaced
  Given R-4 at Woodcraft closed 2.1 days after it opened
  And no other request at Woodcraft is closed
  When the report opens
  Then Woodcraft shows "2.1 (1 request)"

Scenario: No closed request
  Given a hall with no closed request
  When the report opens
  Then its days cell shows "—"

Scenario: Stations with a role
  Given a hall with 5 stations, 3 with a responsible role
  When the report opens
  Then it shows "3 of 5"

Scenario: Notes counted whatever their state
  Given a hall with 2 notes in a month, one dealt with
  When the report opens
  Then that month shows 2
```
**Out of scope.** Small-cell suppression (US-703).
**References.** FR-RPT-01, BR-13, INV-03, PERM-04. **Caveats:** SG-10 (a per-hall table shows halls side by side, which US-704 forbids until ROQ-17); ROQ-16.

## US-702 — Report guide asks per hall and month · READY, caveat (ROQ-16)
**Background.** Source: FR-RPT-02.
**Story.** As Santa, I want new asks, repeat asks, printed sheets and open questions per hall and month, with their limit stated, so that I read the numbers for what they can show.
**Acceptance criteria.**
```gherkin
Scenario: Guide table
  Given ask counts for Electronics in December
  When the report opens
  Then Electronics December shows new asks, "already there" asks, printed sheets and open questions
  And the table carries the text "Only questions put to the responsible are counted… Fewer new questions is not yet success: newcomers may simply not dare to ask."
```
**Out of scope.** —
**References.** FR-RPT-02, BR-16, INV-03.

## US-703 — Hide report cells below the minimum group size · NOT READY (ROQ-16)
**Background.** [`EIR-05`](../../knowledge/findings.csv?plain=1#L81), [`EIR-39`](../../knowledge/findings.csv?plain=1#L292)(d), [`EIR-42`](../../knowledge/findings.csv?plain=1#L319), [`EIR-45`](../../knowledge/findings.csv?plain=1#L322). The prototype shows small counts as they are, with "No minimum group size is set yet". Source: FR-RPT-03.
**Story.** As the Works Council, I want every report cell below our minimum group size hidden, so that no count can point to a few elves.
**Acceptance criteria (rule-based).**
- AC1: Given a minimum k and a cell count c with 0 < c < k, the cell shows a suppression mark.
- AC2: No other cell lets c be derived by subtraction ([`EIR-42`](../../knowledge/findings.csv?plain=1#L319)).
- AC3: TBC — the value of k (ROQ-16).
**Out of scope.** —
**References.** FR-RPT-03, INV-03, ROQ-16.

## US-704 — Keep halls from being shown side by side · NOT READY (ROQ-17)
**Background.** Not decided by the Council ([`EIR-30`](../../knowledge/findings.csv?plain=1#L245)); counts must not judge a hall's people ([`EIR-51`](../../knowledge/findings.csv?plain=1#L334), [`BRA-17`](../../knowledge/findings.csv?plain=1#L116) group). Source: FR-RPT-04.
**Story.** As the Works Council, I want no role to see two halls side by side until we say who may, so that halls are not ranked against each other.
**Acceptance criteria.** TBC — to be written after ROQ-17.
**Out of scope.** —
**References.** FR-RPT-04, PERM-04, ROQ-17, SG-10.

---

## Proposed dependency links

Proposed only; none is created anywhere. Links from other epics into this one are in those epics' files.

| Story | Link | Story | Reason |
|---|---|---|---|
| US-701 | is blocked by | US-306 | Days are measured on closed requests. |
| US-702 | is blocked by | US-607, US-608 | Counts the asks they record. |
| US-703 | is blocked by | US-701, US-702 | Suppresses their cells. |
| US-704 | relates to | US-701 | US-701's per-hall table is what US-704 may forbid (SG-10). |

## Quality gate

Gate items: 1 structure, 2 INVEST, 3 value and measure, 4 NFRs, 5 edge and failure cases, 6 traceability, 7 scope, 8 internal consistency. Every story passes 1, 6 and 7; the epic fails 3 ([SG-01](README.md)).

| Story | Readiness | Gaps |
|---|---|---|
| US-701 | READY, caveat | 8: SG-10; 4: ROQ-16 |
| US-702 | READY, caveat | 4: ROQ-16 |
| US-703 | NOT READY | 5: k unknown (ROQ-16) |
| US-704 | NOT READY | 5: no AC (ROQ-17) |

**Totals.** 4 stories: 0 READY, 2 READY with a caveat, 2 NOT READY.

## Story gaps (SG) found in this epic

| ID | Gap | Stories | Linked ROQ | Who answers |
|---|---|---|---|---|
| SG-10 | The per-hall report (FR-RPT-01, FR-RPT-02) lists halls in one table, which is halls side by side; FR-RPT-04 forbids that for any role until the Council decides. | US-701, US-702, US-704 | ROQ-17 | Works Council |
