# E1 — Hall and station register

> **Status:** draft by Claude Code (requirements-to-stories skill), 15 December 2026. **Not reviewed by the team.** Split from one story pack into one file per epic on 15 December 2026. Built only from [`requirements.md`](../requirements.md), an unreviewed draft no team decision adopts. A proposal file: nothing in it is evidence, and no stakeholder has approved anything in it (AGENTS.md rules 2 and 5). How to read it, the cross-cutting constraints and gaps that span epics: [README](README.md).

**Epic status:** Draft · **Owner (PO):** TBC — no team decision · **Capability:** CAP-01

**Epic statement.** In order to know which stations exist, who answers for each and which languages their workers read, as North Pole Enterprises we want a register of halls, stations, responsible roles and workers without names, so that every card, request and guide question has a place and a responsible role to land on.

**Background.** Nobody can name a card owner ([`BRA-20`](../../knowledge/findings.csv?plain=1#L156), [`MRS-01`](../../knowledge/findings.csv?plain=1#L131), [`SAN-13`](../../knowledge/findings.csv?plain=1#L235)) and nobody keeps a list of cards ([`HAL-49`](../../knowledge/findings.csv?plain=1#L248)). The register makes the gaps visible rather than filling them.

**Business value (measurable).**

| Measure | Baseline | Target | How measured |
|---|---|---|---|
| Stations with a responsible role, per hall | TBC — never counted | TBC | FR-RPT-01 "x of y" column |

**Scope.** In: hall and station tiles, the "no responsible" gap, the workers list, administration screens. Out: worker names, surveys, readiness, returner flags (§12 of the source).

**Epic-level rules.** INV-01; BR-06, BR-07, BR-08 (bells); BR-09 (station languages, unresolved).

**Source of truth.** This tool owns halls, stations, roles and workers. Hall names differ across NPE systems with no lookup table ([`SAG-50`](../../knowledge/findings.csv?plain=1#L283), [`DAT-05`](../../knowledge/findings.csv?plain=1#L302)); ElfHR is not read (INV-05).

**Dependencies.** Downstream: every other epic reads stations and roles. External: Elf People and the Works Council for ROQ-06; IT for ROQ-05.

**Open questions.** ROQ-05 (who administers), ROQ-06 (may worker languages be stored), [SG-04](README.md).

**Child stories.** US-101 to US-105.

## US-101 — See every hall with its bells · READY
**Background.** The entry page of the office tool. Source: FR-REG-01; six production halls (company §4, §9).
**Story.** As a halls administrator, I want to see every hall with its station count and bells, so that I can tell at a glance which halls have cards or questions waiting.
**Design.** Prototype halls page (`prototype/screens/`).
**Business rules.** BR-07 (red bell = open requests with a flagged card in the hall); BR-08 (yellow bell = open guide questions summed over the hall's stations). A bell shows only when its count > 0.
**Acceptance criteria.**
```gherkin
Scenario: Six halls listed
  Given 6 halls exist
  When the halls page opens
  Then 6 tiles show, each with the hall name and "N stations"

Scenario: Red bell shown only when a request is open
  Given a hall with 1 open request that flagged a card in the hall
  When the halls page opens
  Then that hall's tile shows a red bell with 1
  And a hall with 0 open requests shows no red bell

Scenario: Yellow bell shown only when a question is open
  Given a hall whose stations hold 3 open guide questions in all
  When the halls page opens
  Then that hall's tile shows a yellow bell with 3
  And a hall with 0 open questions shows no yellow bell
```
**Out of scope.** Comparing halls (US-704).
**References.** FR-REG-01, BR-07, BR-08. Depends on US-302 (requests exist), US-608 (questions exist).

## US-102 — See a hall's stations with their work · READY, caveat ([SG-04](README.md))
**Background.** Source: FR-REG-02, schema `station_tile`.
**Story.** As a hall responsible, I want to see each station of my hall with its workers, cards, responsible role, notes, guide counts and bells, so that I know where work waits.
**Design.** Prototype hall page.
**Business rules.** BR-06 (station red bell = cards not `current`); BR-08 (station yellow bell = open questions).
**Acceptance criteria.**
```gherkin
Scenario: Station tile content
  Given a station with workers, cards, a responsible role and guide sheets
  When its hall page opens
  Then the tile shows the workers count, cards count, responsible role, guide sheet count and open-question count

Scenario: Station with no responsible role
  Given a station with no responsible role
  When its hall page opens
  Then the tile shows "No responsible assigned" in the warning style

Scenario: No open notes
  Given a station with 0 open near-miss notes
  When its hall page opens
  Then no notes link shows on its tile

Scenario: No open questions
  Given a station with 0 open guide questions
  When its hall page opens
  Then only the sheet count shows
```
**Out of scope.** Reading the notes themselves (US-504).
**References.** FR-REG-02, BR-06, BR-08, FR-NM-04. **Caveat:** [SG-04](README.md) (whether roles other than the station responsible may see the open-notes count).

## US-103 — Show a missing responsible role everywhere · READY
**Background.** Nobody could name a card owner ([`BRA-20`](../../knowledge/findings.csv?plain=1#L156), [`MRS-01`](../../knowledge/findings.csv?plain=1#L131), [`SAN-13`](../../knowledge/findings.csv?plain=1#L235)). The prototype stations Lathe, Stuffing and Ribbons and bows have none. Source: FR-REG-03.
**Story.** As a hall responsible, I want a station with no responsible role to show that gap wherever its work is listed, so that nobody assumes someone is looking after its cards.
**Business rules.** A station's responsible role may be empty (ENT-03). EX-04: requests still flag its cards.
**Acceptance criteria.**
```gherkin
Scenario Outline: The gap shows in every place the station's work is listed
  Given a station with no responsible role
  When the <place> is shown
  Then it shows <text>

  Examples:
    | place                | text                                                 |
    | station tile         | "No responsible assigned" in the warning style       |
    | Cards queue row      | "not assigned"                                       |
    | station notes page   | "No responsible assigned. Nobody reads these notes." |
    | hall-and-month report | the station counted under open requests with no role |
```
**Out of scope.** Assigning a role (US-105).
**References.** FR-REG-03, EX-04, FR-Q-01, FR-NM-04, FR-RPT-01.

## US-104 — Keep a station's workers without names · NOT READY (ROQ-06)
**Background.** Station languages are derived from the workers' reading languages (BR-09). Saga would not want Elf People recording which elf speaks which language ([`SAG-36`](../../knowledge/findings.csv?plain=1#L169)); individual records in front of a lead are not approved by default ([`EIR-11`](../../knowledge/findings.csv?plain=1#L122), group); the first answer on storing an elf's station was no ([`EIR-23`](../../knowledge/findings.csv?plain=1#L178)). Source: FR-REG-04.
**Story.** As a halls administrator, I want to keep each station's workers as a code, years of experience and reading language, so that the station's cards come in the languages its workers read.
**Business rules.** INV-01; BR-09; EX-06 (no workers → English only).
**Acceptance criteria.**
```gherkin
Scenario: Workers listed without names
  Given a station with workers
  When its workers page opens
  Then each row shows code, years of experience and language only
  And the data model holds no name field for a worker
```
TBC — whether workers are stored at all. The alternative on record is to set languages per station with no worker rows (ROQ-06). If chosen, this story is replaced by "set a station's languages".
**Out of scope.** Any link to ElfHR (INV-05).
**References.** FR-REG-04, BR-09, ENT-04, ROQ-06.

## US-105 — Administer halls, stations, boards, roles and workers · NOT READY (ROQ-05, rule TBC)
**Background.** The prototype has seed data and no edit screens; any real use needs them. Nobody volunteered to administer a system ([`HAL-45`](../../knowledge/findings.csv?plain=1#L223), [`BRA-30`](../../knowledge/findings.csv?plain=1#L221), [`SAG-43`](../../knowledge/findings.csv?plain=1#L220), groups); Pip: "I already am, more or less" ([`PIP-25`](../../knowledge/findings.csv?plain=1#L222), group). Source: FR-REG-05.
**Story.** As a halls administrator, I want to create, edit and retire halls, stations, boards, responsible roles and workers, so that the register matches the factory.
**Business rules.** INV-01. Retire rule for a station with cards: TBC (source: "rule to be set").
**Acceptance criteria.**
```gherkin
Scenario: New station appears empty
  Given the halls administrator
  When a station is added to a hall
  Then it appears on the hall page with 0 cards

Scenario: Retiring a station that still has cards
  Given a station with cards
  When the administrator tries to retire it
  Then TBC — the system either refuses or requires the cards to move first
```
**INVEST.** Not Small. Split once ROQ-05 is answered: (a) halls and stations, (b) boards, (c) responsible roles, (d) workers (also blocked by ROQ-06).
**Out of scope.** Sign-in and action checks (E8).
**References.** FR-REG-05, PERM-01, ROQ-05.

---

## Proposed dependency links

Proposed only; none is created anywhere. Links from other epics into this one are in those epics' files.

| Story | Link | Story | Reason |
|---|---|---|---|
| US-102 | relates to | US-504 | Tile shows the count of notes that US-504 restricts ([SG-04](README.md)). |

## Quality gate

Gate items: 1 structure, 2 INVEST, 3 value and measure, 4 NFRs, 5 edge and failure cases, 6 traceability, 7 scope, 8 internal consistency. Every story passes 1, 6 and 7; the epic fails 3 ([SG-01](README.md)).

| Story | Readiness | Gaps |
|---|---|---|
| US-101 | READY | — |
| US-102 | READY, caveat | 8: [SG-04](README.md) |
| US-103 | READY | — |
| US-104 | NOT READY | 5: whole behaviour depends on ROQ-06; 4: privacy ([`SAG-36`](../../knowledge/findings.csv?plain=1#L169), [`EIR-11`](../../knowledge/findings.csv?plain=1#L122)) |
| US-105 | NOT READY | 2: not Small (split proposed); 5: retire rule TBC; ROQ-05 |

**Totals.** 5 stories: 2 READY, 1 READY with a caveat, 2 NOT READY.

## Story gaps (SG) found in this epic

None of its own; see the gaps that span epics in the [README](README.md).
