# E3 — Board change, STOP card and bells

> **Status:** draft by Claude Code (requirements-to-stories skill), 16 December 2026. **Reviewed by the team.** Built only from [the baseline](../../requirements.md), a team-reviewed baseline adopted on 17 December 2026 ([`decisions.md` D-04](../decisions.md#d-04)). A proposal file: nothing in it is evidence, and no stakeholder has approved anything in it (AGENTS.md rules 2 and 5). How to read it, gaps G-01 to G-08 and cross-epic dependencies: [README](README.md).

**Epic status:** Draft · **Owner (PO):** TBC · **Capability:** CAP-03, CAP-05 · **Objectives:** OBJ-01, OBJ-02

**Epic statement.** In order that, when a board changes, the card at every affected station follows quickly and visibly and no elf works wrongly from a card that stopped being true (OBJ-01, OBJ-02), as North Pole Enterprises we want a technician to file a board change request that flags the affected cards, puts up STOP cards and counts what waits, so that a changed board is never followed by a silent, still-trusted card.

**Background.** CAP-03 and CAP-05 serve OBJ-01 and OBJ-02. Nobody could name who decides or announces a revision ([TOV-02](../../knowledge/findings.csv#L130) and [TOV-03](../../knowledge/findings.csv#L193), both group answers; [HAL-35](../../knowledge/findings.csv#L155), one speaker), and nobody can count the stations a revision touches ([HAL-17](../../knowledge/findings.csv#L18), group). An empty hook was called worse than a STOP card ([HAL-51](../../knowledge/findings.csv#L259), a reaction to a described design). Whether a change flags one station or all, and whether a STOP card goes up everywhere, are source conflicts ([DQ-06](../../requirements.md#dq-06), [DQ-07](../../requirements.md#dq-07)).

**Business value (measurable).**
| Measure | Baseline | Target | How measured |
|---|---|---|---|
| Open change requests per hall (RULE-03, hall bell) | TBC — no baseline or target exists (no OKR; see README) | TBC — no baseline or target exists (no OKR; see README) | FR-VIS-01 |
| Calendar days from request filed to closed (RULE-09; unit open, [DQ-21](../../requirements.md#dq-21)) | TBC — no baseline or target exists (no OKR; see README) | TBC — no baseline or target exists (no OKR; see README) | FR-RPT-01 (E10) |
| Cards waiting across the factory, by "update the card" and "replace the paper" | TBC — no baseline or target exists (no OKR; see README) | TBC — no baseline or target exists (no OKR; see README) | FR-VIS-03 |

**Scope.** In: filing a change request (hall, station, board, what changed, ticked cards, STOP-card tick); flagging cards to needs update; the printable STOP card; automatic closing of a request; hall and station bells; the factory-wide waiting list. Out: writing a revision, printing it, confirming replacement (E4); the card record, statuses and history (E2); station structure and "not assigned" (E1); the hall report (E10); role gating (E11). Baseline §0 exclusions apply.

**Epic-level rules.** RULE-02 (request closed exactly when every flagged card is current); RULE-03 (bell counts); ST-02 (change request states); ST-01 (card status, rows owned here: current → needs update); VAL-01, VAL-02 (what a request needs; no second tick on a STOP-covered card); PERM-02 (only a technician files; [DQ-03](../../requirements.md#dq-03)); NFR-04 (no person on history).

**Source of truth.** This tool owns the request, its ticked cards, times and state, and the card statuses it sets (IN-02). Boards and hooks are physical: the technician changes the board, takes down the affected cards and hangs the STOP cards at the bench; the tool only records the technician's tick that this is done (FR-CHG-06). Nothing leaves for a core system (NFR-02, NFR-03).

**Dependencies.** Upstream: E1 (hall, station, board), E2 (card status, history). Downstream: E4 (cards flagged here are revised there; confirmation closes the request), E8 (notes), E10 (RULE-09, FR-RPT-02). E11 gates the technician's Requests-only view. External: Quality, setup technicians and halls for [DQ-03](../../requirements.md#dq-03), [DQ-07](../../requirements.md#dq-07), [DQ-08](../../requirements.md#dq-08).

**NFRs considered.** NFR-01 (office only, paper at the bench), NFR-04 (no person in history), NFR-08 (one step plus at most one confirmation for floor actions; considered for the file action), NFR-09 (STOP card print: one page, gloves, arm's length). Performance and scalability: no baseline value, not asked here.

**Open questions.** [DQ-03](../../requirements.md#dq-03) (who may file), [DQ-06](../../requirements.md#dq-06) (one station or every station), [DQ-07](../../requirements.md#dq-07) (STOP card everywhere or safety-relevant only), [DQ-08](../../requirements.md#dq-08) (whom does an elf ask), [DQ-35](../../requirements.md#dq-35) (two requests on one board), G-07, G-96.

**Child stories.**
| ID | Title | Readiness |
|---|---|---|
| US-3.1 | Start a change request: hall, station, board and what changed | READY, caveat ([DQ-03](../../requirements.md#dq-03)) |
| US-3.2 | Tick the cards that changed | READY |
| US-3.3 | Confirm a STOP card hangs for each ticked card and print it | NOT READY ([DQ-07](../../requirements.md#dq-07), [DQ-08](../../requirements.md#dq-08)) |
| US-3.4 | File the request and flag the ticked cards | READY, caveat ([DQ-06](../../requirements.md#dq-06), [DQ-35](../../requirements.md#dq-35)) |
| US-3.5 | Flag the board's cards at every station that uses it | NOT READY ([DQ-06](../../requirements.md#dq-06)) |
| US-3.6 | Close a request by itself when its cards are current again | READY, caveat ([DQ-35](../../requirements.md#dq-35)) |
| US-3.7 | Show a bell for each hall and each station | READY |
| US-3.8 | List every card waiting across the factory | NOT READY (G-07) |

---

## US-3.1 — Start a change request: hall, station, board and what changed · READY, caveat (DQ-03)
**Background.** A technician who has changed a board tells the tool which hall, station and board and what changed. Who may file is not known. Source: FR-CHG-01, ENT-08, IN-02, PERM-02.
**Story.** As a technician, I want to choose a hall, a station and a board and say what changed, so that the cards of that board can be flagged for update.
**Design / screens.** TBC — no design reviewed. The technician sees only the Requests tab (ACT-04, enforced in E11).
**Business rules.** FR-CHG-01 (the form requires hall, station, board and what changed; filing creates one open request). ENT-08 (request: hall, station, board, what changed, ticked cards, filed time, closed time, state). PERM-02 (only the technician files; Unresolved, [DQ-03](../../requirements.md#dq-03)). VAL-14 (hall from a fixed list).
**Acceptance criteria.**
```gherkin
Scenario: choose hall, station and board
  Given a technician on the Requests tab
  When they choose Electronics, a station of that hall and board EL-03
  Then the form offers the cards of EL-03 at that station for ticking (US-3.2)

Scenario: what changed is required
  Given hall, station and board are chosen
  When what changed is left empty
  Then the request cannot be filed (VAL-01; see US-3.4)

Scenario: board not used at the chosen station
  Given a station that has no card for the chosen board
  Then TBC — the baseline does not say whether such a board is offered at all

Scenario: other roles cannot file
  Given a hall responsible, a halls administrator, Santa or a seasonal elf
  When they look for the file-a-request action
  Then it is not available to them (PERM-02)
  And TBC — which roles file is open (DQ-03)

Scenario: cancel before filing
  Given a half-filled form
  When the technician leaves it without filing
  Then no request is created and no card changes status
```
**Out of scope.** Ticking cards (US-3.2). Validation on filing (US-3.4). Who decides board revisions ([DQ-03](../../requirements.md#dq-03)).
**References.** FR-CHG-01, ENT-08, IN-02, PERM-02, VAL-14, [DQ-03](../../requirements.md#dq-03). Depends on: US-1.1, US-1.2 (E1), US-2.1 (E2).

## US-3.2 — Tick the cards that changed · READY
**Background.** Not every card changes when a board does, so the technician ticks only those that did; a card already under a STOP card cannot be ticked again. Source: FR-CHG-02, FR-CHG-03, VAL-02.
**Story.** As a technician, I want to tick the board's cards at the station that changed, so that only those cards are flagged and the rest stay current.
**Design / screens.** TBC — no design reviewed.
**Business rules.** FR-CHG-02 (at least one card ticked; submitting with no tick is refused with a message). FR-CHG-03 and VAL-02 (a card already under a STOP card is shown but its tick control is disabled).
**Acceptance criteria.**
```gherkin
Scenario: tick changed cards
  Given board EL-03 has three cards at the chosen station, all current
  When the technician ticks two of them
  Then the two are marked for the request and the third is not

Scenario: no card ticked
  Given no card is ticked
  When the technician tries to file
  Then filing is refused with a message (wording TBC)

Scenario: card already needs update
  Given one of the three cards has status needs update
  Then that card is shown
  And its tick control is disabled

Scenario: unticking before filing
  Given two cards are ticked
  When the technician unticks one
  Then only the other remains in the request
```
- TBC — whether a card in status paper to replace is tickable; FR-CHG-03 names only cards "under a STOP card" and ST-01 moves only current cards to needs update.
**Out of scope.** Flagging cards at other stations (US-3.5, [DQ-06](../../requirements.md#dq-06)). The STOP-card tick (US-3.3).
**References.** FR-CHG-02, FR-CHG-03, VAL-02, R1-55 as the baseline's source (team). Depends on: US-3.1.

## US-3.3 — Confirm a STOP card hangs for each ticked card and print it · NOT READY (DQ-07, DQ-08)
**Background.** Before the file button appears the technician confirms that a STOP card hangs in place of each ticked card, so the hook is never empty. Whether this applies at every station or only at safety-relevant ones, and whom an elf asks when nobody is free, are open. Source: FR-CHG-06, FR-CHG-07, OUT-02, EC-14.
**Story.** As a technician, I want to print a STOP card and confirm it hangs in place of each ticked card before I can file, so that no elf follows a card that has stopped being true and no hook is left empty.
**Design / screens.** TBC — no design reviewed.
**Business rules.** FR-CHG-06 (file button hidden until the STOP-card tick is set). FR-CHG-07 (the printable STOP card reads "do not guess, ask", names no role, never leaves an empty hook). OUT-02 (STOP card to the affected hook). VAL-01 (STOP-card tick is required to file). NFR-09 (one page, gloves, arm's length; applies to any printed sheet).
**Acceptance criteria.**
```gherkin
Scenario: file button waits for the STOP-card tick
  Given a request with at least one ticked card
  When the STOP-card tick is not set
  Then the file button is hidden
  When the technician sets the tick
  Then the file button appears

Scenario: STOP card content
  When the STOP card is printed
  Then it reads "do not guess, ask"
  And it has no role field

Scenario: STOP card for each ticked card
  Given two ticked cards
  Then a STOP card is printable for each
  And the single tick states that a STOP card hangs in place of each

Scenario: station idles because nobody is free to ask
  Given a STOP card is up and no one is free to ask
  Then the station idles and output is lost (EC-14)
  And TBC — whom the elf asks; no remedy is defined (DQ-08)
```
- TBC — STOP card at every affected station, or only safety-relevant ones, and who decides which ([DQ-07](../../requirements.md#dq-07)).
- TBC — the wording of the STOP-card tick; the baseline quotes none.
- TBC — whom an elf asks when no veteran is free ([DQ-08](../../requirements.md#dq-08)).
**Out of scope.** Printing a replacement card (E4). Filing itself (US-3.4).
**References.** FR-CHG-06, FR-CHG-07, OUT-02, EC-14, VAL-01, [DQ-07](../../requirements.md#dq-07), [DQ-08](../../requirements.md#dq-08), HAL-51 as the baseline cites it (reaction). Depends on: US-3.2.

## US-3.4 — File the request and flag the ticked cards · READY, caveat (DQ-06, DQ-35)
**Background.** Filing is the moment a request opens and the ticked cards move from current to needs update. Per the current prototype only the ticked cards at the chosen station are flagged, a narrowing the baseline marks Unresolved. Source: FR-CHG-04, ST-02, ST-01 row 1, VAL-01, EC-01, EC-02.
**Story.** As a technician, I want to file the request so that the ticked cards become needs update and an open request exists, so that the station role knows what to rewrite and the hall can see what waits.
**Design / screens.** TBC — no design reviewed.
**Business rules.** VAL-01 (hall, station, board, what changed, at least one ticked card and the STOP-card tick are all needed; each missing item refuses submission with a message). FR-CHG-04 (ticked cards become needs update; unticked cards stay current; history written for each ticked card). ST-02 ((none) → open on filing with at least one ticked card and the STOP-card tick). ST-01 (current → needs update; history entry, station bell +1, request lists the card). EC-01 (per the current prototype other stations are not warned; Unresolved, [DQ-06](../../requirements.md#dq-06)). NFR-04 (no person in history). NFR-08 (floor action: one step plus at most one confirmation).
**Acceptance criteria.**
```gherkin
Scenario: filing a complete request
  Given hall, station, board EL-03, what changed, two ticked cards out of three and the STOP-card tick
  When the technician files
  Then one request exists in state open with its filed time
  And the two ticked cards have status needs update
  And the third card is still current
  And each ticked card has a history entry holding revision, time and the request, and no person
  And the station bell rises by 2

Scenario Outline: a required item is missing
  Given a request lacking <item>
  When the technician tries to file
  Then filing is refused with a message (wording TBC)
  And the typed text and ticks are kept (TBC — baseline states this only for other forms)
  Examples:
    | item |
    | hall |
    | station |
    | board |
    | what changed |
    | any ticked card |
    | the STOP-card tick |

Scenario: board used at six stations, filed at one
  Given EL-03 is used at six stations and the request is filed at one
  Then only the ticked cards at that station change status
  And TBC — the other five stations are not warned in the current prototype (EC-01, DQ-06)

Scenario: second request on the same board while the first is open
  Given a first request holds two cards under STOP
  When a second request is started on the same board
  Then the two cards cannot be ticked again
  And TBC — whether the second request may flag the remaining cards, and when each closes (EC-02, DQ-35)

Scenario: nothing happens before filing
  Given a half-filled request
  Then no card has changed status
```
- TBC — a double press of the file button; the baseline says only that filing creates one open request.
**Out of scope.** Flagging other stations (US-3.5). Writing the new revision (E4). Withdrawing a wrongly filed request: no source defines it (G-96).
**References.** FR-CHG-04, VAL-01, ST-02, ST-01, EC-01, EC-02, NFR-04, NFR-08, [DQ-06](../../requirements.md#dq-06), [DQ-35](../../requirements.md#dq-35), G-96. Depends on: US-3.2, US-3.3; relates to US-2.3 (E2).

## US-3.5 — Flag the board's cards at every station that uses it · NOT READY (DQ-06)
**Background.** The first requirement was that a change to one board flags that board's cards at every station and hall using it, since nobody can count the stations a revision touches ([HAL-17](../../knowledge/findings.csv#L18), group). The prototype narrowed it to ticked cards at one station on 15–16 December. A STOP card on an unchanged card stops work for nothing. Source: FR-CHG-05, [DQ-06](../../requirements.md#dq-06).
**Story.** As a technician, I want one filing to flag the board's cards at every station and hall that uses the board, so that no station keeps working from an old card because nobody counted it.
**Design / screens.** TBC — no design reviewed.
**Business rules.** FR-CHG-05 (Unresolved). EC-01 (current prototype warns no other station). ST-01 (the status move is the same one).
**Acceptance criteria.**
```gherkin
Scenario: every station flagged
  Given board EL-03 used at six stations
  When one request is filed
  Then cards at all six stations are flagged

Scenario: ticked cards and other stations
  Then TBC — how this combines with ticking cards at one station (FR-CHG-02) is not defined (DQ-06)
```
- TBC — whether to flag every card of the board everywhere or only ticked ones ([DQ-06](../../requirements.md#dq-06)).
- TBC — STOP cards at stations the technician does not work at ([DQ-06](../../requirements.md#dq-06), [DQ-07](../../requirements.md#dq-07)).
- TBC — which hall's bell counts a request that spans halls (RULE-03 counts by the request's station).
**Out of scope.** Single-station filing (US-3.4).
**References.** FR-CHG-05, EC-01, [DQ-06](../../requirements.md#dq-06), [DQ-07](../../requirements.md#dq-07). Depends on: US-3.4.

## US-3.6 — Close a request by itself when its cards are current again · READY, caveat (DQ-35)
**Background.** Nobody closes a request by hand; it closes when its last flagged card is current. Source: FR-CHG-08, RULE-02, ST-02 row 2.
**Story.** As a halls administrator, I want each request to close by itself once every card it flagged is current again, so that open requests count only work still waiting.
**Design / screens.** TBC — no design reviewed.
**Business rules.** FR-CHG-08 and RULE-02 (closed exactly when every flagged card is current; the closed time is the time of the last flagged card's confirmation). ST-02 (open → closed on the last flagged card becoming current). ST-02 has no cancel or reopen transition.
**Acceptance criteria.**
```gherkin
Scenario: last card confirmed
  Given a request that flagged two cards, one already current
  When the replacement of the second is confirmed
  Then the request state becomes closed
  And its closed time is the time of that confirmation

Scenario: one card still waiting
  Given a request that flagged two cards, both waiting
  When one is confirmed current
  Then the request stays open

Scenario: no manual close
  When a user looks for a way to close or reopen a request
  Then none exists

Scenario: two requests on one board
  Then TBC — when each closes if a second request flagged the remaining cards (DQ-35)
```
**Out of scope.** Confirming replacement (E4, US-4.3). Reporting days from filed to closed (E10, RULE-09, [DQ-21](../../requirements.md#dq-21)). Withdrawing a request (G-96).
**References.** FR-CHG-08, RULE-02, ST-02, [DQ-35](../../requirements.md#dq-35), [DQ-21](../../requirements.md#dq-21). Depends on: US-3.4; blocked by US-4.3 (E4).

## US-3.7 — Show a bell for each hall and each station · READY
**Background.** A bell is a number that says what waits. Source: FR-VIS-01, FR-VIS-02, RULE-03.
**Story.** As a hall responsible, I want a bell on my hall and on each station showing what waits, so that I see at once where action is needed.
**Design / screens.** TBC — no design reviewed.
**Business rules.** RULE-03 (hall bell = number of open requests whose station is in the hall; station bell = number of the station's cards whose status is not current; counts recompute after every transition). FR-VIS-01 (hall bell). FR-VIS-02 (station bell).
**Acceptance criteria.**
```gherkin
Scenario: hall bell
  Given 2 open requests whose stations are in Electronics
  Then the Electronics bell shows 2

Scenario: station bell
  Given a station with 1 needs-update card and 1 paper-to-replace card
  Then its bell shows 2

Scenario: bell falls after confirmation
  Given a station bell showing 2
  When one card is confirmed current
  Then the bell shows 1 without a manual refresh step being required (TBC — refresh behaviour is not stated; counts recompute after every transition)

Scenario: nothing waits
  Given no open request and no card that is not current
  Then the bell shows 0 or is hidden (TBC — display of zero is not stated)

Scenario: closed request
  Given a request that has closed
  Then it is no longer counted in the hall bell
```
**Out of scope.** The factory-wide list (US-3.8). The tile layout (E1, US-1.4). Report counts (E10).
**References.** FR-VIS-01, FR-VIS-02, RULE-03, BRA-20 as the baseline cites it ([BRA-20](../../knowledge/findings.csv#L156)). Depends on: US-3.4, US-2.2.

## US-3.8 — List every card waiting across the factory · NOT READY (G-07)
**Background.** One list shows every card waiting, in two groups, with station and role. It conflicts with the rule that a hall responsible sees only their own hall. Source: FR-VIS-03, PERM-01, G-07.
**Story.** As Santa, I want one list of every card waiting across the factory, split into what needs a new card and what needs the paper replaced, so that I can see who is holding things up.
**Design / screens.** TBC — no design reviewed.
**Business rules.** FR-VIS-03 (needs-update cards in the first group, paper-to-replace in the second; each row shows station and role). FR-VIS-04 ("not assigned" shown for a station without role). PERM-01 (Santa and halls administrator see all halls; hall responsible sees own hall only).
**Acceptance criteria.**
```gherkin
Scenario: two groups
  Given 1 needs-update card and 2 paper-to-replace cards in different halls
  When Santa opens the list
  Then the group "update the card" holds the needs-update card
  And the group "replace the paper" holds the other two
  And each row shows station and role

Scenario: station without role
  Given a waiting card at a station with no responsible role
  Then its row shows "not assigned" as the role

Scenario: nothing waiting
  Then TBC — the empty-list text is not stated

Scenario: hall responsible opens the list
  Given a hall responsible of Electronics
  Then TBC — one list "across the factory" versus own hall only (G-07)
```
- TBC — whether the halls administrator sees the whole list (PERM-01 says Y for halls, stations, cards).
**Out of scope.** Bells (US-3.7). Day-change list for the night shift (E4, US-4.5). Any ranking of halls (E10, FR-RPT-09).
**References.** FR-VIS-03, FR-VIS-04, PERM-01, G-07, TOV-02 as the baseline cites it ([TOV-02](../../knowledge/findings.csv#L130), group). Depends on: US-2.2, US-1.4.

---

## Dependencies from this epic's stories
| From | Relationship | To | Why |
|---|---|---|---|
| US-3.1 | is blocked by | US-1.1, US-1.2 (E1), US-2.1 (E2) | hall, station, board and cards must exist |
| US-3.2 | is blocked by | US-3.1 | cards offered per chosen board and station |
| US-3.3 | is blocked by | US-3.2 | one STOP card per ticked card |
| US-3.4 | is blocked by | US-3.2, US-3.3 | filing needs ticks and the STOP-card tick |
| US-3.4 | relates to | US-2.2, US-2.3 (E2) | status move and history entries |
| US-3.5 | is blocked by | US-3.4, [DQ-06](../../requirements.md#dq-06) | extends filing to every station |
| US-3.6 | is blocked by | US-3.4, US-4.3 (E4) | closes when replacement is confirmed |
| US-3.7 | is blocked by | US-3.4, US-2.2 | counts requests and non-current cards |
| US-3.8 | is blocked by | US-2.2, US-1.4 | lists non-current cards with station and role |
| US-3.1 | relates to | E11 | technician's Requests-only view and role gating |
| US-3.6 | relates to | E10 | closed time feeds RULE-09 |
| US-3.4 | relates to | E4 (US-4.1) | flagged cards are revised there |

## Quality gate
| Story | Structure | INVEST | Value/telemetry | NFRs | Edge cases | Traceability | Scope | Consistency | Verdict |
|---|---|---|---|---|---|---|---|---|---|
| US-3.1 | pass | pass | gap — epic value TBC | pass (NFR-01) | pass; cancel covered | pass | pass | pass | READY, caveat |
| US-3.2 | pass | pass | gap — epic value TBC | pass | pass; one TBC | pass | pass | pass | READY |
| US-3.3 | pass | gap — scope open | gap — epic value TBC | pass (NFR-09) | gap — no one free | pass | gap — [DQ-07](../../requirements.md#dq-07) | pass | NOT READY |
| US-3.4 | pass | gap — largest story | gap — epic value TBC | pass (NFR-04/08) | pass; two TBC | pass | pass | pass | READY, caveat |
| US-3.5 | pass | pass | gap — epic value TBC | pass | gap — conflicts FR-CHG-02 | pass | gap — [DQ-06](../../requirements.md#dq-06) | gap — vs R1-55 | NOT READY |
| US-3.6 | pass | pass | gap — epic value TBC | pass | pass | pass | pass | pass | READY, caveat |
| US-3.7 | pass | pass | gap — epic value TBC | pass | pass; zero display TBC | pass | pass | pass | READY |
| US-3.8 | pass | pass | gap — epic value TBC | pass | gap — hall responsible | pass | gap — G-07 | gap — vs PERM-01 | NOT READY |

## Gaps found in this epic
- **G-96** — A filed request cannot be withdrawn or corrected: ST-02 has no cancel or reopen, and ST-01 forbids needs update → current directly. A card ticked by mistake, or a request filed at the wrong station, can leave only through a full revision and replacement cycle. [DQ-35](../../requirements.md#dq-35) covers only the two-request case. Affects US-3.4, US-3.6.
- **G-07** (listed in README, used here) — FR-VIS-03 "one list across the factory" against PERM-01 "hall responsible sees own hall only". Affects US-3.8.

## Coverage
| Requirement | Story |
|---|---|
| FR-CHG-01 | US-3.1 |
| FR-CHG-02 | US-3.2 |
| FR-CHG-03 | US-3.2 |
| FR-CHG-04 | US-3.4 |
| FR-CHG-05 | US-3.5 |
| FR-CHG-06 | US-3.3 |
| FR-CHG-07 | US-3.3 |
| FR-CHG-08 | US-3.6 |
| FR-VIS-01 | US-3.7 |
| FR-VIS-02 | US-3.7 |
| FR-VIS-03 | US-3.8 |
| RULE-02 | US-3.6 |
| RULE-03 | US-3.7 |
| ST-02 | US-3.4 (open), US-3.6 (closed) |
| ENT-08 | US-3.1, US-3.4 |
| IN-02 | US-3.1, US-3.2, US-3.3 |
| OUT-02 | US-3.3 |
| VAL-01 | US-3.4 (STOP tick: US-3.3) |
| VAL-02 | US-3.2 |
| PERM-02 | US-3.1 |
| EC-01 | US-3.4, US-3.5 |
| EC-02 | US-3.4, US-3.6 |
| EC-14 | US-3.3 |
| G-07 | US-3.8 |
