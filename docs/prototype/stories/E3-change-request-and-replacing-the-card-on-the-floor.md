# E3 — Change request and replacing the card on the floor

> **Status:** draft by Claude Code (requirements-to-stories skill), 15 December 2026. **Not reviewed by the team.** Split from one story pack into one file per epic on 15 December 2026. Built only from [`requirements.md`](../requirements.md), an unreviewed draft no team decision adopts. A proposal file: nothing in it is evidence, and no stakeholder has approved anything in it (AGENTS.md rules 2 and 5). How to read it, the cross-cutting constraints and gaps that span epics: [README](README.md).

**Epic status:** Draft · **Owner (PO):** TBC · **Capability:** CAP-03 · **Objectives:** OBJ-01, OBJ-02

**Epic statement.** In order to take a card that no longer matches its board out of use the moment the board changes, as North Pole Enterprises we want the board change filed as a request that stops that board's cards at the station, and the new paper confirmed at the hook, so that a wrong card is replaced in days, not weeks (NFR-08).

**Background.** No revision notice reaches the hall today ([`HAL-35`](../../knowledge/findings.csv?plain=1#L155), [`BRA-15`](../../knowledge/findings.csv?plain=1#L114) group, [`TOV-03`](../../knowledge/findings.csv?plain=1#L193)). Checking a corrected card is nobody's job ([`BRA-41`](../../knowledge/findings.csv?plain=1#L316), [`HAL-24`](../../knowledge/findings.csv?plain=1#L96) group). A wrong card should come down "now, not when the paperwork clears" ([`HAL-57`](../../knowledge/findings.csv?plain=1#L267)).

**Business value (measurable).**

| Measure | Baseline | Target | How measured |
|---|---|---|---|
| Days from request to paper replaced, per hall | TBC — Halvard's accounts range from "wasn't weeks" to "a week or more" ([`HAL-02`](../../knowledge/findings.csv?plain=1#L3), [`HAL-35`](../../knowledge/findings.csv?plain=1#L155)) | TBC (ROQ-25) | BR-13, shown in US-701 |
| Open requests at stations with no role | TBC | TBC | US-701 |

**Scope.** In: filing, flagging, STOP-card tick, request list and progress, automatic close, confirming the paper. Out: withdrawing a request (ROQ-20: no requirement exists, SG-11); periodic checks of unchanged cards (ROQ-29); the night shift's view (ROQ-24).

**Epic-level rules.** BR-02, BR-03, BR-05, BR-12; ST-01 to ST-04.

**Source of truth.** This tool owns requests. **Nothing tells the tool that a board changed** (SG-07): every flow starts with a person filing a request (ROQ-02), and NFR-02 rules out integration with core systems.

**Dependencies.** Upstream: E1, E2. Downstream: E4 (queues), E7 (days measure). External: whoever decides and announces revisions (not yet heard, ROQ-02); Quality (ROQ-04).

**Open questions.** ROQ-01, ROQ-02, ROQ-03, ROQ-08, ROQ-09, ROQ-18, ROQ-20, ROQ-24.

**Child stories.** US-301 to US-309.

## US-301 — File a change request · READY, caveat (ROQ-02)
**Background.** Bench technicians hear a revision first, by sound ([`BRA-36`](../../knowledge/findings.csv?plain=1#L258), [`HAL-51`](../../knowledge/findings.csv?plain=1#L259)). No stakeholder said the board changer would file requests. Source: FR-REQ-01.
**Story.** As a board changer, I want to file a change request naming the hall, station, board and what changed, so that the cards of that board at that station are stopped.
**Business rules.** BR-02 (one board at one station).
**Acceptance criteria.**
```gherkin
Scenario: Cascading choices
  Given the request form opens
  Then the station choice is disabled until a hall is chosen
  And the board choice is disabled until a station is chosen

Scenario: Changing the hall clears the rest
  Given a hall, station and board are chosen
  When the hall is changed
  Then the station and board are cleared

Scenario: Only boards with cards at the station
  Given a station is chosen
  When the board list opens
  Then it shows only boards with cards at that station, each with "(n cards)"
```
**Out of scope.** Validation (US-304), what saving does (US-302).
**References.** FR-REQ-01, BR-02, PERM-03. **Caveat:** ROQ-02 (who files).

## US-302 — Stop a board's cards at the station when a request is saved · READY, caveat (ROQ-08)
**Background.** Nobody can count how many stations a revision touches ([`HAL-17`](../../knowledge/findings.csv?plain=1#L18)). On 15 December 2026 the prototype was changed from flagging every station to one station, at a team member's request. Source: FR-REQ-02.
**Story.** As a board changer, I want saving the request to mark every card of that board at that station as needing an update, so that nobody prints or trusts those cards until they are corrected.
**Business rules.** BR-02; ST-01.
**Acceptance criteria.**
```gherkin
Scenario: Only the named station's cards are flagged
  Given Testing has 3 cards for board EL-05
  And Calibration also has cards for board EL-05
  When a request for EL-05 at Testing is saved
  Then the 3 Testing cards are "needs_update"
  And each has a history row citing the request
  And Calibration's EL-05 cards stay "current"
```
**Out of scope.** A card already under another open request (US-307).
**References.** FR-REQ-02, BR-02, EX-01, FR-HIST-01. **Caveat:** ROQ-08 (should a request flag the board at every station).

## US-303 — Require the STOP-card tick before saving · READY, caveat (ROQ-03, ROQ-18)
**Background.** An empty hook sends the elf to the veteran; a wrong card stays up until the owner arrives ([`HAL-51`](../../knowledge/findings.csv?plain=1#L259)). Source: FR-REQ-03.
**Story.** As a board changer, I want to confirm that a STOP card hangs at every position before the request can be saved, so that the old card is out of use the moment the request exists.
**Acceptance criteria.**
```gherkin
Scenario: Save hidden until ticked
  Given the STOP-card tick is unticked
  Then "Board replaced" is hidden

Scenario: Tick toggles the save action
  When the tick is ticked
  Then "Board replaced" shows
  When the tick is unticked again
  Then "Board replaced" is hidden

Scenario: Submit without the tick
  Given the tick is unticked
  When the request is submitted another way
  Then it is refused with "Tick that a STOP card hangs…"
```
**Out of scope.** —
**References.** FR-REQ-03. **Caveats:** ROQ-03 (every station, or only safety-relevant ones); ROQ-18 ("every position" assumes every card hangs at every workplace).

## US-304 — Refuse an incomplete request · READY
**Background.** Source: FR-REQ-04.
**Story.** As a board changer, I want each missing field named when I save, so that I can complete the request.
**Acceptance criteria.**
```gherkin
Scenario Outline: Missing field
  Given a request with <missing>
  When it is saved
  Then "<message>" shows
  And nothing is saved

  Examples:
    | missing                       | message                                          |
    | no hall                       | Choose a hall.                                   |
    | no station                    | Choose a station.                                |
    | no board                      | Choose a board.                                  |
    | a reason under 5 characters   | Describe what changed (a few words at least).    |
```
**Out of scope.** —
**References.** FR-REQ-04.

## US-305 — List requests with their progress · READY, caveat (SG-08)
**Background.** Source: FR-REQ-05, BR-12.
**Story.** As a board changer, I want to see all requests newest first with where, board, reason, time, state and progress, so that I can see which changes have reached the floor.
**Business rules.** BR-03 (open while any flagged card is not `current`); BR-12 (three steps: STOP cards up, updated, paper replaced; a step is complete when its count = n).
**Acceptance criteria.**
```gherkin
Scenario: Request half way
  Given R-1 flagged 2 cards, one "current" and one "needs_replacement"
  When the requests list opens
  Then R-1 shows "Open"
  And "2. Updated 2/2" shows as complete
  And "3. Paper replaced 1/2" shows as incomplete

Scenario: Order
  Given several requests
  When the requests list opens
  Then they show newest first with code, hall › station, board, reason and time
```
**Out of scope.** —
**References.** FR-REQ-05, BR-03, BR-12. **Caveat:** SG-08 (step 1 is always complete, so it tells nobody anything).

## US-306 — Close a request when all its cards are back in use · READY
**Background.** Request state is derived, not stored (BR-03). Source: FR-REQ-06.
**Story.** As a board changer, I want a request to close by itself once all its cards are current, so that the open count shows only changes still on their way to the floor.
**Acceptance criteria.**
```gherkin
Scenario: Last card confirmed
  Given R-2 flagged one card
  When that card is confirmed "current"
  Then R-2 shows "Closed"
  And the hall's red bell drops by 1
```
**Out of scope.** Closing by hand or withdrawing (ROQ-20).
**References.** FR-REQ-06, BR-03, BR-07. Depends on US-308.

## US-307 — Handle a request that hits cards already under an open request · NOT READY (ROQ-09)
**Background.** The prototype allows it and pushes a `needs_replacement` card back to `needs_update`, so the first request's progress goes back (EX-02). No rule is stated anywhere. Source: FR-REQ-07.
**Story.** As a board changer, I want a defined outcome when I file a request for cards already under an open request, so that neither request's progress is misleading.
**Acceptance criteria.** TBC — to be written once ROQ-09 is settled.
**Out of scope.** —
**References.** FR-REQ-07, EX-02, ROQ-09.

## US-308 — Confirm that the new paper hangs · NOT READY (ROQ-01)
**Background.** Nobody checks a corrected card today ([`BRA-41`](../../knowledge/findings.csv?plain=1#L316)). A confirming role needs rostered hours outside October, years at the stations and the say to pull a card the same day ([`BRA-23`](../../knowledge/findings.csv?plain=1#L163), alone); Bram would stop if no role gets hours. Which role confirms, and whether a named person stands behind it ([`PIP-30`](../../knowledge/findings.csv?plain=1#L256) against [`EIR-31`](../../knowledge/findings.csv?plain=1#L246), [`EIR-33`](../../knowledge/findings.csv?plain=1#L260)), is unresolved and changes who this story is for. Source: FR-CONF-01.
**Story.** As a station responsible, I want to confirm that the STOP card is down and the new card hangs at every position, so that the card is back in use and the request can close.
**Business rules.** BR-05 (only from `needs_replacement`, only by this manual tick); ST-03.
**Acceptance criteria.**
```gherkin
Scenario: Confirmed with the tick
  Given a card in status "needs_replacement"
  When the tick is set and confirm is pressed
  Then the card's status is "current"
  And a history row cites the request

Scenario: Confirm without the tick
  Given a card in status "needs_replacement"
  When confirm is pressed without the tick
  Then "Tick that the STOP card is taken down at every position and the new card hangs." shows
  And the status does not change
```
**Out of scope.** Confirming a card that still needs updating (US-309).
**References.** FR-CONF-01, BR-05, ST-03, PERM-02, ROQ-01, ROQ-18.

## US-309 — Refuse to confirm a card that still needs updating · READY
**Background.** Source: FR-CONF-02, schema trigger `confirm_only_after_update`.
**Story.** As a station responsible, I want the system to refuse to mark a not-yet-updated card as current, so that the paper cannot be signed off before the card text is corrected.
**Acceptance criteria.**
```gherkin
Scenario: No confirm control
  Given a card in status "needs_update"
  When its page opens
  Then no confirm control shows

Scenario: Direct status change refused
  Given a card in status "needs_update"
  When a change to "current" is sent directly
  Then it is rejected with "update the digital card before confirming the paper replacement"
```
**Out of scope.** —
**References.** FR-CONF-02, BR-05, ST-04.

---

## Proposed dependency links

Proposed only; none is created anywhere. Links from other epics into this one are in those epics' files.

| Story | Link | Story | Reason |
|---|---|---|---|
| US-302 | is blocked by | US-301 | Saving acts on the request the form builds. |
| US-302 | is blocked by | US-210 | Flagging writes a history row. |
| US-303 | is blocked by | US-301 | The tick sits on the request form. |
| US-308 | is blocked by | US-203 | Only a saved revision reaches `needs_replacement`. |
| US-306 | is blocked by | US-308 | A request closes when its last card is confirmed. |
| US-305 | relates to | US-306 | Both read the derived open/closed state (BR-03). |

## Quality gate

Gate items: 1 structure, 2 INVEST, 3 value and measure, 4 NFRs, 5 edge and failure cases, 6 traceability, 7 scope, 8 internal consistency. Every story passes 1, 6 and 7; the epic fails 3 ([SG-01](README.md)).

| Story | Readiness | Gaps |
|---|---|---|
| US-301 | READY, caveat | ROQ-02 (filer); SG-07 |
| US-302 | READY, caveat | ROQ-08 |
| US-303 | READY, caveat | ROQ-03, ROQ-18 |
| US-304 | READY | — |
| US-305 | READY, caveat | 8: SG-08 |
| US-306 | READY | 5: no withdraw (SG-11) |
| US-307 | NOT READY | 5: no AC (ROQ-09) |
| US-308 | NOT READY | ROQ-01 decides the confirming role and its conditions ([`BRA-23`](../../knowledge/findings.csv?plain=1#L163)) |
| US-309 | READY | — |

**Totals.** 9 stories: 3 READY, 4 READY with a caveat, 2 NOT READY.

## Story gaps (SG) found in this epic

| ID | Gap | Stories | Linked ROQ | Who answers |
|---|---|---|---|---|
| SG-07 | Nothing tells the tool that a board changed: every flow starts with a person filing a request, and NFR-02 rules out integration with core systems. | E3, US-301 | ROQ-02 | Bram, Halvard |
| SG-08 | Request progress step 1, "STOP cards up", is always complete (BR-12), so it shows nothing. | US-305 | — | Team |
| SG-11 | A request filed by mistake cannot be withdrawn (EX-03); no requirement exists, so no story is written. | US-306 | ROQ-20 | Team |
