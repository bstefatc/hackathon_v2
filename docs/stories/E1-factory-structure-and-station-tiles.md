# E1 — Factory structure and station tiles

> **Status:** draft by Claude Code (requirements-to-stories skill), 16 December 2026. **Reviewed by the team.** Built only from [the baseline](../../requirements.md), a team-reviewed baseline adopted on 17 December 2026 ([`decisions.md` D-04](../decisions.md#d-04)). A proposal file: nothing in it is evidence, and no stakeholder has approved anything in it (AGENTS.md rules 2 and 5). How to read it, gaps G-01 to G-08 and cross-epic dependencies: [README](README.md).

**Epic status:** Draft · **Owner (PO):** TBC · **Capability:** CAP-01 · **Objectives:** OBJ-01

**Epic statement.** In order that, when a board changes, the card at every affected station follows quickly and visibly and a role answers for it (OBJ-01), as North Pole Enterprises we want the factory held as hall → station → position, with boards, a stored responsible role per station and a station tile, so that every later epic (cards, change requests, positions, guides) has one structure to hang on.

**Background.** CAP-01 serves OBJ-01. ElfHR holds no stations, so the structure has to be entered by each hall ([SAG-01](../../knowledge/findings.csv#L24), one speaker). Nobody has named an owner for the cards ([BRA-20](../../knowledge/findings.csv#L156), [MRS-01](../../knowledge/findings.csv#L131)), which is why a station's responsible role may read "not assigned" ([DQ-01](../../requirements.md#dq-01)). The organisers' sample extract spells halls 45 ways, so hall names come from one fixed list (IN-10, Inferred).

**Business value (measurable).**
| Measure | Baseline | Target | How measured |
|---|---|---|---|
| Share of stations with a responsible role, per hall (RULE-08) | TBC — no baseline or target exists (no OKR; see README) | TBC — no baseline or target exists (no OKR; see README) | FR-RPT-03, by hall (E10) |
| Stations showing "not assigned" | TBC — no baseline or target exists (no OKR; see README) | TBC — no baseline or target exists (no OKR; see README) | Station tile and list (FR-VIS-04) |

**Scope.** In: hall → station → position structure; boards used at one or more stations; station's responsible role stored or "not assigned"; the station tile and its slots; the fixed hall list; maintenance of the register (G-05, NOT READY). Out: card records and lifecycle (E2); bells and the waiting list (E3); positions, holders and selection (E7, which fills the "Positions: n of m filled" slot); station guide and its counts (E9, which fills the guide slot); station languages (E5); login and role gating (E11). Baseline §0 exclusions apply: classroom course, late-starter content, veterans' succession, early-leaver follow-up, incident review, LISTA.

**Epic-level rules.** FR-ORG-01 (no level above halls); RULE-14 (position and elf at most one each, enforced in E7); VAL-14 (fixed lists); PERM-01 (who sees halls, stations, cards; enforced in E11); NFR-04 (nothing about an elf).

**Source of truth.** This tool owns the structure and the station roles (IN-01, entered by each hall). ElfHR holds none of it and no entity holds any ElfHR data (section 3, NFR-02). The bench gets paper only (NFR-01).

**Dependencies.** Upstream: none (first in build order, E1 → E2 → E3 → E4). Downstream: every other epic. Fills later: positions slot from E7 (FR-POS-01), guide slot from E9 (FR-SG-01). External: hall offices enter the data (IN-01); who maintains fixed lists is open (G-91, G-92).

**NFRs considered.** NFR-01 (hall office only, paper at bench), NFR-02 (no core system), NFR-03 (inside NPE's network), NFR-04 (no per-elf data) apply. Performance, scalability, accessibility, localisation: no baseline requirement, not asked here. NFR-13 (role persists when the person changes) belongs to E11.

**Open questions.** [DQ-01](../../requirements.md#dq-01) (who owns the cards; caveats the role value), [DQ-04](../../requirements.md#dq-04) (who is hall responsible on every shift), G-05, G-91, G-92.

**Child stories.**
| ID | Title | Readiness |
|---|---|---|
| US-1.1 | See the factory as hall, station and position | READY |
| US-1.2 | Use one board at several stations | READY |
| US-1.3 | Store a station's responsible role, or "not assigned" | READY, caveat ([DQ-01](../../requirements.md#dq-01)) |
| US-1.4 | Read a station tile with role, positions and guide slots | READY |
| US-1.5 | Maintain the register of halls, stations, boards and cards | NOT READY (G-05) |

---

## US-1.1 — See the factory as hall, station and position · READY
**Background.** The whole tool hangs on hall → station → position, with no factory record above halls. Halls come from one fixed list, never free text. Source: FR-ORG-01, ENT-01, ENT-03, IN-10, VAL-14.
**Story.** As a halls administrator, I want to see halls, their stations and each station's positions, so that every card, request and placement can be found under exactly one hall and station.
**Design / screens.** TBC — no design reviewed.
**Business rules.** FR-ORG-01 (every station in exactly one hall; every position in exactly one station; no other level). IN-10 / VAL-14 (hall names from one fixed list of six halls, no free text). PERM-01 (hall responsible sees own hall only; Santa and halls administrator see all; enforced in E11).
**Acceptance criteria.**
```gherkin
Scenario: halls list their stations
  Given halls and stations exist in the register
  When the halls administrator opens the halls view
  Then each hall is listed with its stations
  And every station appears under exactly one hall

Scenario: positions belong to one station
  Given a station with 3 positions
  When the halls administrator opens that station
  Then the 3 positions are listed under that station only

Scenario: no level above halls
  When the halls administrator looks for a factory-wide record
  Then none exists; the top level is the hall

Scenario: hall names are picked, not typed
  Given any form or filter that asks for a hall
  When the user chooses a hall
  Then the choice is taken from the fixed list of halls
  And free-text hall names such as "ELEC" or "Electronics Hall" cannot be entered

Scenario: hall responsible sees own hall only
  Given a hall responsible of Electronics
  When they open the halls view
  Then only Electronics and its stations are shown
  And TBC — enforcement is owned by E11; see G-07 for the factory-wide list in E3

Scenario: names of the six halls
  Then TBC — the baseline fixes "six halls" (IN-10) but names none; see G-92
```
**Out of scope.** Creating or retiring halls and stations (US-1.5). Holders of positions and selection (E7). Cards (E2).
**References.** FR-ORG-01, ENT-01, ENT-03, IN-10, VAL-14, PERM-01, G-92. Depends on: none.

## US-1.2 — Use one board at several stations · READY
**Background.** A board can have cards at more than one station; each station keeps its own cards for it. Source: FR-ORG-02, ENT-04.
**Story.** As a hall responsible, I want a board to be usable at more than one station, so that a board that is run at several stations shows the right card at each of them.
**Design / screens.** TBC — no design reviewed.
**Business rules.** FR-ORG-02 (given EL-03 at six stations, each station shows its own EL-03 cards). ENT-04 (board: code, name; used at one or more stations). Each card belongs to exactly one station and one board (relationships, section 3).
**Acceptance criteria.**
```gherkin
Scenario: one board, six stations
  Given board EL-03 is used at six stations
  When the hall responsible opens any one of those stations
  Then that station shows its own EL-03 cards
  And it does not show the EL-03 cards of the other five stations

Scenario: board used at one station only
  Given board EL-04 is used at one station
  When the hall responsible opens that station
  Then its EL-04 cards are shown and no other station lists EL-04

Scenario: a card has exactly one station and one board
  Given a card for EL-03 at one station
  Then the card belongs to that station and to EL-03 only

Scenario: board with no card at a station
  Given EL-03 is not used at a station
  When that station is opened
  Then no EL-03 card is listed for it
```
**Out of scope.** What a change to a shared board does at the other stations (E3, US-3.5, [DQ-06](../../requirements.md#dq-06)). Creating boards (US-1.5).
**References.** FR-ORG-02, ENT-04, [DQ-06](../../requirements.md#dq-06). Depends on: US-1.1.

## US-1.3 — Store a station's responsible role, or "not assigned" · READY, caveat (DQ-01)
**Background.** The station stores a responsible role, not a person, so that the role outlives the people behind it. The role list and the owner of cards are open ([DQ-01](../../requirements.md#dq-01), G-91). Source: FR-ORG-03, FR-VIS-04, ENT-02.
**Story.** As a hall responsible, I want to record a station's responsible as a role from the role list, or leave it "not assigned", so that a card at that station has a role that answers for it, or it is visible that none does.
**Design / screens.** TBC — no design reviewed. TBC — which role edits a station record is not stated (G-05); "hall responsible" is used because IN-01 says each hall enters its structure.
**Business rules.** FR-ORG-03 (a role from the role list or none; free-text person names not accepted). FR-VIS-04 ("not assigned" for a station without role). ENT-02 (hall, name, responsible role or "not assigned", languages derived). NFR-04 (nothing points to an elf).
**Acceptance criteria.**
```gherkin
Scenario: assign a role
  Given a station with no role
  When the hall responsible picks a role from the role list and saves
  Then the station stores that role
  And the station shows the role, not a person

Scenario: leave a station without role
  Given a new station
  When the hall responsible saves it with no role chosen
  Then the station stores "not assigned"

Scenario: a person's name is refused
  When the hall responsible types a person's name in the responsible field
  Then it is not accepted; only a role from the role list can be stored

Scenario: change the role
  Given a station with role A
  When the hall responsible chooses role B and saves
  Then the station shows role B
  And TBC — what happens to cards still waiting for role A is not stated

Scenario: role list content
  Then TBC — the baseline names examples ("setup technician", "shift lead") but defines no role list; see G-91, DQ-01
```
**Out of scope.** Who the role is a person ([DQ-02](../../requirements.md#dq-02): nobody logs in as it). Rostered hours ([DQ-36](../../requirements.md#dq-36)). The report share (E10). Persistence when the holder changes (NFR-13, E11).
**References.** FR-ORG-03, FR-VIS-04, ENT-02, NFR-04, [DQ-01](../../requirements.md#dq-01), [DQ-02](../../requirements.md#dq-02), G-91. Depends on: US-1.1.

## US-1.4 — Read a station tile with role, positions and guide slots · READY
**Background.** The station tile is the hall office's one-glance view of a station. E1 builds the tile and its slots; E7 supplies the positions count and E9 the guide counts. Source: FR-ORG-04, FR-ORG-05, FR-VIS-04.
**Story.** As a hall responsible, I want each station tile to show the responsible role, the positions filled and a link to the station's guide, so that I can see the state of a station without opening it.
**Design / screens.** TBC — no design reviewed.
**Business rules.** FR-ORG-04 (tile reads "Positions: *n* of *m* filled"). FR-ORG-05 (tile links to the guide with printed-sheet and open-question counts). FR-VIS-04 (a station with no role shows "not assigned" on tile and list). The station bell on the tile is E3 (FR-VIS-02).
**Acceptance criteria.**
```gherkin
Scenario: positions slot
  Given a station with 3 positions of which 2 have a holder
  When its tile is shown
  Then the tile reads "Positions: 2 of 3 filled"

Scenario: guide slot
  Given a station guide with 5 printed sheets and 1 open question
  When its tile is shown
  Then the tile shows both numbers
  And selecting the guide link opens that station's guide

Scenario: role slot, role assigned
  Given a station with a responsible role
  Then the tile shows that role

Scenario: role slot, no role
  Given a station with no responsible role
  Then the tile shows "not assigned"

Scenario: station with no holder
  Given a station whose positions are all free
  Then the tile shows the number of positions with none filled, in the same wording
```
**Out of scope.** The bell number (E3). Selecting an elf (E7). The guide itself (E9). The waiting list, where "not assigned" is also shown (E3, US-3.8).
**References.** FR-ORG-04, FR-ORG-05, FR-VIS-04, ENT-02. Depends on: US-1.3; relates to E7 (FR-POS-01) and E9 (FR-SG-01), which supply the counts.

## US-1.5 — Maintain the register of halls, stations, boards and cards · NOT READY (G-05)
**Background.** The structure is entered by each hall (IN-01), yet no requirement creates or retires halls, stations, positions, boards or cards, and FR-SG-01 says creating a station creates its guide. Source: IN-01, FR-ORG-01, FR-SG-01, G-05.
**Story.** As a hall responsible, I want to create, change and retire the stations, positions, boards and cards of my hall, so that the register matches the floor without outside help.
**Design / screens.** TBC — no design reviewed.
**Business rules.** IN-01 (halls, stations, positions, boards, cards, station roles entered by each hall, not from ElfHR). FR-ORG-01 (every station in one hall). VAL-14 (hall names from a fixed list). FR-SG-01 (creating a station creates its one guide; E9). IN-12 (cards are not seeded from The Hollow; E2).
**Acceptance criteria.** Only what the baseline states is written; the rest is pending.
```gherkin
Scenario: create a station
  Given a hall in the fixed list
  When the hall responsible creates a station in it
  Then the station belongs to that hall only
  And exactly one guide for it exists (FR-SG-01)

Scenario: nothing comes from ElfHR
  When the register is filled
  Then no data is read from ElfHR or any core system (NFR-02)
```
- TBC — who may create or retire halls, stations, positions, boards and cards (G-05).
- TBC — how many positions a station gets and who sets "m" in "Positions: n of m filled" (G-05).
- TBC — what retiring a station does to its cards, history, guide and any placed elf (G-05, G-06).
- TBC — how a card is created and its initial status (G-93, E2).
**Out of scope.** Releasing positions and elf records at season end (G-06, E7). Importing from The Hollow (IN-12: not done).
**References.** IN-01, FR-ORG-01, FR-SG-01, IN-12, NFR-02, [DQ-04](../../requirements.md#dq-04), G-05, G-06. Depends on: US-1.1, US-1.2, US-1.3.

---

## Dependencies from this epic's stories
| From | Relationship | To | Why |
|---|---|---|---|
| US-1.2 | is blocked by | US-1.1 | a board is used at stations that must exist |
| US-1.3 | is blocked by | US-1.1 | a role is stored on a station |
| US-1.4 | is blocked by | US-1.3 | the tile shows the role |
| US-1.4 | relates to | E7 (FR-POS-01) | supplies "n of m" positions |
| US-1.4 | relates to | E9 (FR-SG-01) | supplies printed-sheet and open-question counts |
| US-1.5 | is blocked by | US-1.1, US-1.2, US-1.3 | it maintains what they show |
| US-1.5 | relates to | E2 (US-2.1) | cards are created there |
| US-1.5 | relates to | E7 | G-06 season-end release |
| E2–E10 | are blocked by | US-1.1 | all hang on the structure |
| US-1.1 | relates to | E11 | PERM-01 gating |

## Quality gate
| Story | Structure | INVEST | Value/telemetry | NFRs | Edge cases | Traceability | Scope | Consistency | Verdict |
|---|---|---|---|---|---|---|---|---|---|
| US-1.1 | pass | pass | gap — epic value TBC | pass (NFR-01/04) | pass; hall names TBC | pass | pass | pass | READY |
| US-1.2 | pass | pass | gap — epic value TBC | pass | pass | pass | pass | pass | READY |
| US-1.3 | pass | pass | gap — epic value TBC | pass (NFR-04) | gap — role list TBC | pass | pass | pass | READY, caveat |
| US-1.4 | pass | gap — fed by E7/E9 | gap — epic value TBC | pass | pass | pass | pass | pass | READY |
| US-1.5 | pass | gap — scope unknown | gap — epic value TBC | pass | gap — most AC TBC | pass | gap — G-05 | pass | NOT READY |

## Gaps found in this epic
- **G-91** — FR-ORG-03 says a role comes "from the role list", but no requirement defines that list or who maintains it; ACT-05 gives only examples ("setup technician, shift lead, …"). Affects US-1.3.
- **G-92** — IN-10 and VAL-14 require one fixed list of six halls, but the baseline names none of the six and does not say who maintains the list. Affects US-1.1.

## Coverage
| Requirement | Story |
|---|---|
| FR-ORG-01 | US-1.1, US-1.5 |
| FR-ORG-02 | US-1.2 |
| FR-ORG-03 | US-1.3 |
| FR-ORG-04 | US-1.4 |
| FR-ORG-05 | US-1.4 |
| FR-VIS-04 | US-1.3, US-1.4 |
| ENT-01 | US-1.1 |
| ENT-02 | US-1.3, US-1.4 |
| ENT-03 | US-1.1 (holder filled in E7) |
| ENT-04 | US-1.2 |
| IN-01 | US-1.5 |
| IN-10 | US-1.1 |
| VAL-14 (hall list) | US-1.1, US-1.5 |
| G-05 | US-1.5 |
