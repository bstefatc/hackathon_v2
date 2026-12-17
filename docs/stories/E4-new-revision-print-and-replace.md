# E4 — New revision, print and replace

> **Status:** draft by Claude Code (requirements-to-stories skill), 16 December 2026. **Reviewed by the team.** Built only from [the baseline](../../requirements.md), a team-reviewed baseline adopted on 17 December 2026 ([`decisions.md` D-04](../decisions.md#d-04)). A proposal file: nothing in it is evidence, and no stakeholder has approved anything in it (AGENTS.md rules 2 and 5). How to read it, gaps G-01 to G-08 and cross-epic dependencies: [README](README.md).

**Epic status:** Draft · **Owner (PO):** TBC · **Capability:** CAP-04 · **Objectives:** OBJ-01

**Epic statement.** In order that the card at every affected station follows a board change quickly and visibly and a role answers for it (OBJ-01), as North Pole Enterprises we want the station's responsible role to write a new revision, print it at once and confirm in one step that the old paper is gone, so that a flagged card becomes current again without an approval queue.

**Background.** CAP-04 serves OBJ-01. The station role writes the new revision ([HAL-29](../../knowledge/findings.csv#L101), a group answer; [HAL-42](../../knowledge/findings.csv#L206), one speaker), but nobody logs in as that role ([DQ-02](../../requirements.md#dq-02)) and no owner of the cards is named ([DQ-01](../../requirements.md#dq-01)). A replaced card may leave spare copies in drawers and aprons ([HAL-57](../../knowledge/findings.csv#L267), a reaction to a described design), and a card can be "fixed" by someone who never stood at the station ([HAL-61](../../knowledge/findings.csv#L339), one speaker); both bear on what the confirmation tick proves ([DQ-10](../../requirements.md#dq-10)). The night crew has no screen at the bench ([DQ-11](../../requirements.md#dq-11)).

**Business value (measurable).**
| Measure | Baseline | Target | How measured |
|---|---|---|---|
| Calendar days from request filed to closed (RULE-09; unit and bucketing open, [DQ-21](../../requirements.md#dq-21)) | TBC — no baseline or target exists (no OKR; see README) | TBC — no baseline or target exists (no OKR; see README) | FR-RPT-01 (E10) |
| Cards in status paper to replace, per station | TBC — no baseline or target exists (no OKR; see README) | TBC — no baseline or target exists (no OKR; see README) | Station bell, FR-VIS-02 (E3) |
| Open change requests at stations with no role | TBC — no baseline or target exists (no OKR; see README) | TBC — no baseline or target exists (no OKR; see README) | FR-RPT-02 (E10) |

**Scope.** In: writing and saving a new revision; printing it at once; confirming replacement with one tick; the "no role, no new revision" rule; the day-change list for the night shift. Out: filing the request and STOP card (E3); card record, statuses, history, print layout and the print refusal rule (E2); translations and the language-arrival tick wording (E5); close of the request itself (E3, US-3.6, fed by confirmation here); report figures (E10); role gating (E11). Baseline §0 exclusions apply.

**Epic-level rules.** RULE-01 (revision + 1 on save); ST-01 rows needs update → paper to replace → current; RULE-02 (request closes on the last confirmation; E3); VAL-04 (replacement needs a saved new revision and the tick); PERM-03, PERM-04, PERM-05; NFR-08 (floor actions take one step plus at most one confirmation, at most 2 clicks); FR-VIS-05 / EC-03 (no role); NFR-04 (nothing about who printed or confirmed).

**Source of truth.** This tool owns the new revision's text, revision number and status. The paper card at every position and the removal of the old one are physical; the tool holds only the tick that it happened (FR-UPD-04) and does not track spare copies (FR-UPD-05, EC-15). Nothing is sent to or read from a core system (NFR-02).

**Dependencies.** Upstream: E3 (flagged cards), E2 (status, history, print rules), E1 (station role). Downstream: E3 (closing a request), E5 (translations and language-arrival replacement), E10 (RULE-09). External: whoever is named as the station's responsible role ([DQ-01](../../requirements.md#dq-01), [DQ-02](../../requirements.md#dq-02), [DQ-36](../../requirements.md#dq-36)), and the night shift for the paper path ([DQ-11](../../requirements.md#dq-11)).

**NFRs considered.** NFR-08 (click count; applies to save, print and confirm), NFR-04 (no per-elf record), NFR-01 (paper at the bench), NFR-09 (printed card, covered in E2). Performance, scalability, accessibility, localisation: no baseline value, not asked here.

**Open questions.** [DQ-02](../../requirements.md#dq-02), [DQ-10](../../requirements.md#dq-10), [DQ-31](../../requirements.md#dq-31), [DQ-01](../../requirements.md#dq-01), [DQ-11](../../requirements.md#dq-11), G-97, G-98.

**Child stories.**
| ID | Title | Readiness |
|---|---|---|
| US-4.1 | Save a new revision of a needs-update card | READY, caveat ([DQ-02](../../requirements.md#dq-02)) |
| US-4.2 | Print a saved revision at once | READY |
| US-4.3 | Confirm replacement in one step with a tick | READY, caveat ([DQ-10](../../requirements.md#dq-10), [DQ-31](../../requirements.md#dq-31), [DQ-02](../../requirements.md#dq-02), G-98) |
| US-4.4 | Refuse a new revision at a station with no role | NOT READY ([DQ-01](../../requirements.md#dq-01)) |
| US-4.5 | Print a day-change list for the night shift | NOT READY ([DQ-11](../../requirements.md#dq-11)) |

---

## US-4.1 — Save a new revision of a needs-update card · READY, caveat (DQ-02)
**Background.** Once a request has flagged a card as needs update, the station's responsible role writes the new steps. Saving raises the revision by one and moves the card to paper to replace. Who actually does this without a login of their own is open. Source: FR-UPD-01, FR-UPD-02, IN-03, PERM-03.
**Story.** As the station's responsible role, I want to edit the steps of a needs-update card and save them as the next revision, so that a corrected card exists for printing.
**Design / screens.** TBC — no design reviewed. The edit form carries the content guidance of US-2.6.
**Business rules.** FR-UPD-01 (editing steps is available on needs-update cards to the role allowed by PERM). FR-UPD-02 and RULE-01 (rev 3 saved → rev 4, status paper to replace, history entry written). PERM-03 (write a new revision: Santa, halls administrator and hall responsible act as "role"; technician and seasonal elf cannot; Unresolved, [DQ-02](../../requirements.md#dq-02)). IN-03 (new revision: steps per language, E5). FR-CARD-01 (a card cannot be saved without numbered steps). ST-01 row 2 (guard: station has a role, FR-VIS-05, US-4.4).
**Acceptance criteria.**
```gherkin
Scenario: save a new revision
  Given a card at revision 3 with status needs update
  When the station's role edits the steps and saves
  Then the card is revision 4
  And its status is paper to replace
  And one history entry exists for the change, with no person

Scenario: card is not needs update
  Given a card with status current
  When the role looks for the edit-steps action
  Then it is not available for creating a new revision (FR-UPD-01 offers it on needs-update cards only)

Scenario: no steps
  Given a card whose steps are all removed
  When the role tries to save
  Then the save is refused with a message (wording TBC)

Scenario: technician or elf cannot write a revision
  Given a technician or a seasonal elf
  Then no edit-steps action is available (PERM-03)

Scenario: cancel mid-edit
  Given steps edited but not saved
  When the role leaves the form
  Then the revision number and status are unchanged

Scenario: revision numbering
  Given a card at revision 4
  When a new revision is saved
  Then it becomes revision 5
```
- TBC — who performs this when nobody logs in as the station role ([DQ-02](../../requirements.md#dq-02)); PERM-03 shows "role" for three logins.
- TBC — translations entered with the new revision and their step count (E5, VAL-03).
**Out of scope.** Print (US-4.2). Confirming replacement (US-4.3). Correcting a revision after saving (G-97). Translation checking (E5).
**References.** FR-UPD-01, FR-UPD-02, IN-03, PERM-03, RULE-01, ST-01, FR-CARD-01, [DQ-02](../../requirements.md#dq-02), G-97. Depends on: US-3.4 (E3), US-2.2, US-2.3 (E2).

## US-4.2 — Print a saved revision at once · READY
**Background.** A saved revision is printable immediately; no approval step stands between saving and printing. Source: FR-UPD-03, PERM-04, NFR-08.
**Story.** As a hall responsible, I want to print a saved revision straight away, so that the corrected card reaches the bench without waiting for anyone.
**Design / screens.** TBC — no design reviewed.
**Business rules.** FR-UPD-03 (print is enabled immediately after save; no approval step). FR-CARD-04 (print is refused for needs update; E2). PERM-04 (Santa and halls administrator print; hall responsible prints own hall; technician and seasonal elf do not; Inferred). NFR-08 (print is one step). NFR-04 (nothing about who printed).
**Acceptance criteria.**
```gherkin
Scenario: print right after save
  Given a revision just saved, status paper to replace
  Then the print action is enabled at once
  And no approval step is shown

Scenario: own hall only
  Given a hall responsible of Electronics
  When they open a card of another hall
  Then they cannot print it (PERM-04)

Scenario: technician cannot print
  Given a technician
  Then no print action is offered (PERM-04)

Scenario: print before save
  Given the card is still needs update
  Then print is refused (US-2.4)

Scenario: nobody is recorded
  When the card is printed
  Then nothing is stored about who printed it (NFR-04)
```
Assumption: Santa and the halls administrator may print cards by extension of their rights in R1-38 (baseline §13, PERM-04).
**Out of scope.** Print layout and gloves test (US-2.5, E2). Station languages on the print (E5).
**References.** FR-UPD-03, PERM-04, NFR-08, FR-CARD-04, NFR-04. Depends on: US-4.1, US-2.4, US-2.5.

## US-4.3 — Confirm replacement in one step with a tick · READY, caveat (DQ-10, DQ-31, DQ-02, G-98)
**Background.** Confirming says the old card is gone from every position and the new one hangs. It takes one step, needs a saved new revision and a tick, and does not wait for spare copies. What the tick proves, and who may give it, is open. Source: FR-UPD-04, FR-UPD-05, VAL-04, IN-04, PERM-05, EC-15, NFR-08.
**Story.** As the station's responsible role, I want to confirm in one step that the old card is gone from every position and the new one hangs, so that the card is current again and the request can close.
**Design / screens.** TBC — no design reviewed.
**Business rules.** FR-UPD-04 and IN-04 (one tick: the old card is gone from every position). VAL-04 (replacement needs a saved new revision and the tick; otherwise refused). ST-01 row 3 (paper to replace → current; history written; request may close under RULE-02). PERM-05 (confirm replacement: Santa, halls administrator, hall responsible act as "role"; Unresolved, [DQ-02](../../requirements.md#dq-02), [DQ-10](../../requirements.md#dq-10)). FR-UPD-05 and EC-15 (no field or block for spare copies; confirmation does not wait for them; Inferred). NFR-08 (at most 2 clicks). NFR-04 (nothing about who confirmed).
**Acceptance criteria.**
```gherkin
Scenario: confirm with the tick
  Given a card at revision 4, status paper to replace
  When the role sets the tick and confirms
  Then the card status becomes current
  And a history entry is written
  And the request closes if this was the last flagged card (RULE-02)

Scenario: confirm without the tick
  Given a card at status paper to replace
  When the role confirms without the tick
  Then confirmation is refused with a message (wording TBC)
  And the status stays paper to replace

Scenario: no new revision saved
  Given a card at status needs update
  When the role tries to confirm replacement
  Then it is refused (VAL-04) and the card stays needs update

Scenario: spare copies in drawers
  Given spare old cards may remain in drawers and aprons
  Then confirmation does not wait for them
  And no field or block for spare copies exists

Scenario: floor action click count
  Then confirming takes at most 2 clicks (NFR-08)

Scenario: cancel before confirming
  Given the confirm dialog is open
  When the role cancels
  Then the status is unchanged

Scenario: language-arrival replacement
  Given a card moved to paper to replace by a language arrival, revision unchanged
  Then TBC — VAL-04 requires a saved new revision, which such a card does not have (G-98)
  And the tick reads "The card in every language of the station hangs at every position" (FR-LNG-04, E5)
```
- TBC — the wording of the normal tick; the baseline quotes only the language-arrival wording.
- TBC — what the tick proves and whether the one confirming must have stood at the station ([DQ-10](../../requirements.md#dq-10)).
- TBC — whether every card hangs at every position of its station ([DQ-31](../../requirements.md#dq-31)).
- TBC — who confirms when nobody logs in as the station role ([DQ-02](../../requirements.md#dq-02)).
**Out of scope.** Closing the request (E3, US-3.6). Tick wording for a language arrival (E5). Tracking spare copies (FR-UPD-05: none).
**References.** FR-UPD-04, FR-UPD-05, VAL-04, IN-04, PERM-05, EC-15, NFR-08, ST-01, RULE-02, [DQ-10](../../requirements.md#dq-10), [DQ-31](../../requirements.md#dq-31), [DQ-02](../../requirements.md#dq-02), G-98. Depends on: US-4.1, US-4.2.

## US-4.4 — Refuse a new revision at a station with no role · NOT READY (DQ-01)
**Background.** Cards at a station with no responsible role should not leave needs update, so that no one can answer for them while it looks as if someone did. The prototype shows "not assigned" but does not block. Source: FR-VIS-05, EC-03, ST-01 row 2 guard.
**Story.** As a hall responsible, I want a new revision refused at a station with no responsible role and the reason shown, so that a card does not look fixed when nobody answers for it.
**Design / screens.** TBC — no design reviewed.
**Business rules.** FR-VIS-05 (writing a revision is refused at a "not assigned" station, with the reason shown; Unresolved, [DQ-01](../../requirements.md#dq-01)). EC-03 (a request at a station with no role leaves its cards needs update, shown "not assigned", counted in RULE-08 and FR-RPT-02; the prototype does not block). FR-VIS-04 (the tile and the list show "not assigned"; E1).
**Acceptance criteria.**
```gherkin
Scenario: revision refused
  Given a card at status needs update at a station shown "not assigned"
  When someone tries to save a new revision
  Then it is refused
  And the reason is shown (wording TBC)
  And the card stays needs update

Scenario: counted for the report
  Given an open request at a station with no role
  Then it counts in the hall's open requests at stations with no role (FR-RPT-02, E10)

Scenario: role assigned later
  Given the station is given a responsible role (US-1.3)
  Then the new revision can be saved (US-4.1)
```
- TBC — whether the rule applies at all; the prototype does not block and [DQ-01](../../requirements.md#dq-01) (who owns the cards) is open.
- TBC — what an elf does while the STOP card hangs at a station nobody answers for (EC-14, [DQ-08](../../requirements.md#dq-08)).
**Out of scope.** Assigning the role (E1, US-1.3). The report count (E10).
**References.** FR-VIS-05, EC-03, FR-VIS-04, ST-01, [DQ-01](../../requirements.md#dq-01), [DQ-08](../../requirements.md#dq-08). Depends on: US-4.1, US-1.3.

## US-4.5 — Print a day-change list for the night shift · NOT READY (DQ-11)
**Background.** The night crew arrives to find cards changed during the day and has no screen at the bench; today word travels person to person ([BRA-40](../../knowledge/findings.csv#L274), [HAL-67](../../knowledge/findings.csv#L348), one speaker each). R1-13 is not built and the form is not designed. Source: FR-UPD-06, OUT-05, EC-16.
**Story.** As a night-shift elf, I want a printed list of the cards that changed during the day, so that I know which cards are new before I start without a screen at the bench.
**Design / screens.** TBC — no design reviewed.
**Business rules.** FR-UPD-06 (a printable day-change list for the hall exists, or an equivalent paper path is defined). OUT-05 (day-change list to the night shift: cards changed during the day). EC-16 (a card changed in the day and the night crew arrives: needs the list). NFR-01 (paper at the bench, no screens). NFR-04 (no per-elf data).
**Acceptance criteria.**
```gherkin
Scenario: list exists
  Given cards that changed during the day in a hall
  When the list is printed in the hall office
  Then it names those cards

Scenario: no change during the day
  Given no card changed
  Then TBC — whether an empty list is printed
```
- TBC — the form of the list, what "changed" counts (flagged, revised or replaced), the cut-off of "the day", who prints it and when ([DQ-11](../../requirements.md#dq-11)).
- TBC — an equivalent paper path if no list is built ([DQ-11](../../requirements.md#dq-11)).
**Out of scope.** Bells and the factory-wide list (E3). Any screen at the bench (NFR-01).
**References.** FR-UPD-06, OUT-05, EC-16, NFR-01, [DQ-11](../../requirements.md#dq-11). Depends on: US-4.3, US-2.3 (E2).

---

## Dependencies from this epic's stories
| From | Relationship | To | Why |
|---|---|---|---|
| US-4.1 | is blocked by | US-3.4 (E3) | only flagged cards are needs update |
| US-4.1 | relates to | US-2.2, US-2.3 (E2) | status move and history entry |
| US-4.1 | relates to | US-2.6 (E2) | edit form carries content guidance |
| US-4.1 | relates to | E5 | steps per language, step count |
| US-4.2 | is blocked by | US-4.1, US-2.4 (E2) | print enabled after save; refused if needs update |
| US-4.2 | relates to | US-2.5 (E2) | layout and one page |
| US-4.3 | is blocked by | US-4.1 | VAL-04 needs a saved revision |
| US-4.3 | relates to | E5 | language-arrival tick, G-98 |
| US-3.6 (E3) | is blocked by | US-4.3 | closing follows confirmation |
| US-4.4 | is blocked by | US-4.1, US-1.3 (E1) | guard on saving; role must be assignable |
| US-4.5 | is blocked by | US-4.3, [DQ-11](../../requirements.md#dq-11) | needs a defined paper path |
| US-4.1, 4.3 | relate to | E11 | PERM-03, PERM-05 role gating |
| US-4.3 | relates to | E10 | closed time feeds RULE-09 |

## Quality gate
| Story | Structure | INVEST | Value/telemetry | NFRs | Edge cases | Traceability | Scope | Consistency | Verdict |
|---|---|---|---|---|---|---|---|---|---|
| US-4.1 | pass | pass | gap — epic value TBC | pass (NFR-04) | pass; actor TBC | pass | pass | pass | READY, caveat |
| US-4.2 | pass | pass | gap — epic value TBC | pass (NFR-08) | pass | pass | pass | pass | READY |
| US-4.3 | pass | pass | gap — epic value TBC | pass (NFR-08) | pass; tick meaning TBC | pass | pass | gap — VAL-04 vs E5 | READY, caveat |
| US-4.4 | pass | pass | gap — epic value TBC | pass | gap — rule may not apply | pass | gap — [DQ-01](../../requirements.md#dq-01) | gap — prototype differs | NOT READY |
| US-4.5 | pass | gap — form unknown | gap — epic value TBC | pass (NFR-01) | gap — empty day | pass | gap — [DQ-11](../../requirements.md#dq-11) | pass | NOT READY |

## Gaps found in this epic
- **G-97** — Once a revision is saved the card is paper to replace, and FR-UPD-01 offers editing only on needs-update cards. A mistake found after saving but before confirmation (a wrong step, a typo) has no path: no edit, no step back to needs update (ST-01 lists none). Affects US-4.1, US-4.3.
- **G-98** — VAL-04 and FR-UPD-04 say replacement is possible only after a new revision is saved, but a language arrival (FR-LNG-02, RULE-06) moves current cards to paper to replace with the revision unchanged, and FR-LNG-04 gives them a confirmation tick. Read literally, such a card can never be confirmed. Affects US-4.3, E5.

## Coverage
| Requirement | Story |
|---|---|
| FR-UPD-01 | US-4.1 |
| FR-UPD-02 | US-4.1 |
| FR-UPD-03 | US-4.2 |
| FR-UPD-04 | US-4.3 |
| FR-UPD-05 | US-4.3 |
| FR-UPD-06 | US-4.5 |
| FR-VIS-05 | US-4.4 |
| IN-03 | US-4.1 |
| IN-04 | US-4.3 |
| OUT-05 | US-4.5 |
| VAL-04 | US-4.3 |
| PERM-03 | US-4.1 |
| PERM-04 | US-4.2 |
| PERM-05 | US-4.3 |
| EC-03 | US-4.4 |
| EC-15 | US-4.3 |
| EC-16 | US-4.5 |
| NFR-08 | US-4.2, US-4.3 |
