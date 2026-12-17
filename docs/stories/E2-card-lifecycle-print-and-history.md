# E2 — Card lifecycle, print and history

> **Status:** draft by Claude Code (requirements-to-stories skill), 16 December 2026. **Reviewed by the team.** Built only from [the baseline](../../requirements.md), a team-reviewed baseline adopted on 17 December 2026 ([`decisions.md` D-04](../decisions.md#d-04)). A proposal file: nothing in it is evidence, and no stakeholder has approved anything in it (AGENTS.md rules 2 and 5). How to read it, gaps G-01 to G-08 and cross-epic dependencies: [README](README.md).

**Epic status:** Draft · **Owner (PO):** TBC · **Capability:** CAP-02 · **Objectives:** OBJ-01, OBJ-02

**Epic statement.** In order that the card at every affected station follows a board change and no elf works wrongly because a card stopped being true (OBJ-01, OBJ-02), as North Pole Enterprises we want each card held with a code, board, station, revision, one of three statuses, numbered steps and a history, and printed only when it is allowed, so that the paper at the bench can be trusted and its past traced without naming anyone.

**Background.** CAP-02 serves OBJ-01 and OBJ-02. Cards are paper at the bench; the tool holds their record and status. A printed card whose steps are out of date is the harm OBJ-02 names ([SAN-08](../../knowledge/findings.csv#L128), group). Pages in The Hollow are mostly placeholders or pointers (IN-12), so cards are not seeded from it. Review dates were removed from the prototype on 15 December and have no interval or hours ([DQ-09](../../requirements.md#dq-09)).

**Business value (measurable).**
| Measure | Baseline | Target | How measured |
|---|---|---|---|
| Cards whose status is not current, per station (RULE-03) | TBC — no baseline or target exists (no OKR; see README) | TBC — no baseline or target exists (no OKR; see README) | Station bell, FR-VIS-02 (E3) |
| Cards past their review date (FR-CARD-10) | TBC — no baseline or target exists (no OKR; see README) | TBC — no baseline or target exists (no OKR; see README) | Overdue list, US-2.8; blocked by [DQ-09](../../requirements.md#dq-09) |

**Scope.** In: card record and its six mandatory attributes; the three statuses and the ST-01 transition table; revision rule; history entries; refusing print of a needs-update card; printed card content and layout; edit-form guidance; review date and overdue list (blocked). Out: filing a change request and STOP card (E3, owns the transition current → needs update); writing a revision, confirming replacement (E4, owns needs update → paper to replace → current); language arrival (E5, owns the language transition); near-miss notes (E8); creating cards (E1, US-1.5, G-05). Baseline §0 exclusions apply.

**Epic-level rules.** RULE-01 (revision arithmetic); RULE-16 (printed card shows code, revision, print date); ST-01 (card status); FR-CARD-03 and NFR-04 (history holds no person; nothing records who read, printed or confirmed); NFR-09 (one page, gloves, arm's length); PERM-04 (who prints; owned by E4).

**Source of truth.** This tool owns card records, statuses, revisions and history (IN-01, entered by each hall). The paper card at the bench is what the elf reads (NFR-01). The Hollow is not a source (IN-12). Nothing is exchanged with core systems (NFR-02).

**Dependencies.** Upstream: E1 (stations and boards). Downstream: E3 (flags cards), E4 (revises, prints, confirms), E5 (languages on the card), E8 (notes against a card), E10 (counts). External: a hall printer and browser NPE has not named (NFR-14, E11).

**NFRs considered.** NFR-04 (no per-elf record; applies to history and print), NFR-09 (print; applies), NFR-01 (paper at the bench), NFR-03 (no outbound calls). Performance, scalability, accessibility, localisation: no baseline requirement, not asked here. Retention of history: not stated in the baseline (NFR-05 covers technical logs only).

**Open questions.** [DQ-09](../../requirements.md#dq-09) (review dates), [DQ-12](../../requirements.md#dq-12) (what a card may say about revisions), [DQ-01](../../requirements.md#dq-01) (who owns cards; guard on saving a revision), G-93, G-94, G-95.

**Child stories.**
| ID | Title | Readiness |
|---|---|---|
| US-2.1 | Keep a card with its six mandatory attributes | READY, caveat (G-93) |
| US-2.2 | Hold a card in one of three statuses and move it only as ST-01 allows | READY, caveat ([DQ-01](../../requirements.md#dq-01), [DQ-09](../../requirements.md#dq-09)) |
| US-2.3 | Write every status change to the card's history without a person | READY, caveat (G-94) |
| US-2.4 | Refuse to print a card that needs update | READY |
| US-2.5 | Print a card that can be read with gloves on | READY |
| US-2.6 | Show content guidance on the card edit form | NOT READY ([DQ-12](../../requirements.md#dq-12)) |
| US-2.7 | Renew a card's review date without a new revision | NOT READY ([DQ-09](../../requirements.md#dq-09), [DQ-02](../../requirements.md#dq-02)) |
| US-2.8 | List cards past their review date | NOT READY ([DQ-09](../../requirements.md#dq-09)) |

---

## US-2.1 — Keep a card with its six mandatory attributes · READY, caveat (G-93)
**Background.** A card is the record of one paper instruction at one station for one board. Source: FR-CARD-01, ENT-05, IN-12.
**Story.** As a hall responsible, I want a card saved only when its code, board, station, revision number, status and numbered steps are all present, so that no card exists half-filled at the bench or in the tool.
**Design / screens.** TBC — no design reviewed.
**Business rules.** FR-CARD-01 (a card cannot be saved with any of the six missing). ENT-05 (each card belongs to exactly one station and one board). IN-12 (cards are not seeded from The Hollow). No further validation row exists for card fields.
**Acceptance criteria.**
```gherkin
Scenario: complete card is saved
  Given a hall responsible editing a card for station S and board EL-03
  When code, board, station, revision number, status and numbered steps are all present and they save
  Then the card is stored

Scenario: one attribute missing
  Given a card with no steps
  When the hall responsible saves
  Then the save is refused with a message (wording TBC)
  And the same holds for each of code, board, station, revision number and status left empty

Scenario: board used at several stations
  Given EL-03 is used at six stations
  Then each of the six cards has its own station and its own steps

Scenario: no import from The Hollow
  When cards are entered into the tool
  Then no card is created from a Hollow page
```
- TBC — how a card is created and which status and revision it starts with; ST-01 has no creation transition (G-93).
- TBC — whether the card carries the next review date and print date at save (ENT-05; [DQ-09](../../requirements.md#dq-09), G-95).
**Out of scope.** Who may create cards and retire them (E1, US-1.5). Revising the steps of an existing card (E4). Translations (E5).
**References.** FR-CARD-01, ENT-05, IN-12, G-93, G-05. Depends on: US-1.2 (E1).

## US-2.2 — Hold a card in one of three statuses and move it only as ST-01 allows · READY, caveat (DQ-01, DQ-09)
**Background.** A card is in exactly one status: current, needs update, paper to replace. ST-01 lists the allowed moves; the stories that trigger each move live in E3, E4 and E5. Source: FR-CARD-02, ST-01, RULE-01.
**Story.** As a hall responsible, I want a card's status to be one of three values and to change only by the allowed transitions, so that "current" always means the paper at the bench can be trusted.
**Design / screens.** TBC — no design reviewed.
**Business rules.** FR-CARD-02 (no other value storable). ST-01 (rows: current → needs update on a filed request with STOP-card tick, E3; needs update → paper to replace on new revision saved, E4; paper to replace → current on replacement confirmed with tick, E4; current → paper to replace on language arrival, E5; current → current on review finding nothing wrong, US-2.7). Not allowed: needs update → current directly; printing while needs update. RULE-01 (new revision = previous + 1; review renewal and language arrival leave the revision unchanged).
**Acceptance criteria.** Rule-based.
- AC1: Only the values current, needs update and paper to replace can be stored; any other value is refused.
- AC2: A card moves between statuses only by the five ST-01 rows; any other move (for example needs update → current) is refused and the status stays as it was.
- AC3: Saving a new revision of a card at revision 4 stores revision 5 and status paper to replace.
- AC4: A review renewal leaves a card at revision 4 and at status current; a language-arrival replacement leaves it at revision 4 and moves it to paper to replace.
- AC5: Only cards in status current move on a language arrival; needs-update and paper-to-replace cards keep their status (RULE-06, E5).
- AC6: The ST-01 guard "station has a role" on saving a new revision is TBC — FR-VIS-05 is Unresolved ([DQ-01](../../requirements.md#dq-01); US-4.4).
- AC7: The review-renewal row is TBC — [DQ-09](../../requirements.md#dq-09) removed review dates from the prototype.
**Out of scope.** The triggers themselves: filing (E3), saving and confirming (E4), language arrival (E5). History entries (US-2.3).
**References.** FR-CARD-02, ST-01, RULE-01, FR-VIS-05, [DQ-01](../../requirements.md#dq-01), [DQ-09](../../requirements.md#dq-09). Depends on: US-2.1.

## US-2.3 — Write every status change to the card's history without a person · READY, caveat (G-94)
**Background.** Each card keeps a history of what happened to it, with revision, time and change request, and never who. Source: FR-CARD-03, ENT-07, NFR-04.
**Story.** As a halls administrator, I want each status change recorded in the card's history with its revision, time and change request, so that I can trace what happened to a card without any person being tracked.
**Design / screens.** TBC — no design reviewed. TBC — who may view the history and where it is shown is not stated.
**Business rules.** FR-CARD-03 (after any transition one history entry with revision, time and change request; no user, role-holder or name field). ENT-07 (card, revision, time, change request; never a person). NFR-04 (nothing about which elf read, printed, confirmed or followed a card).
**Acceptance criteria.**
```gherkin
Scenario: transition writes one entry
  Given card C at revision 3 with status needs update
  When a new revision is saved and the card becomes revision 4
  Then exactly one history entry exists for that change
  And it holds revision, time and change request

Scenario: no person is recorded
  When any history entry is inspected
  Then no user, role-holder or name field exists on it

Scenario: ticked cards each get an entry
  Given a request ticks two cards
  When it is filed
  Then each ticked card has its own history entry (FR-CHG-04)

Scenario: no per-elf data from print or confirm
  When a card is printed or a replacement confirmed
  Then nothing is stored about which elf read, printed or confirmed it

Scenario: change with no change request
  Given a language-arrival replacement or a review renewal
  Then TBC — the change-request field of the entry has no value to hold; see G-94
```
**Out of scope.** The transitions (E3, E4, E5). Retention of history: TBC — not stated. Report counts (E10).
**References.** FR-CARD-03, ENT-07, NFR-04, G-94. Depends on: US-2.2.

## US-2.4 — Refuse to print a card that needs update · READY
**Background.** A card whose steps are no longer true must not reach the bench. Source: FR-CARD-04.
**Story.** As a hall responsible, I want printing refused for a needs-update card and allowed for the other two statuses, so that no out-of-date card is printed.
**Design / screens.** TBC — no design reviewed.
**Business rules.** FR-CARD-04 (print disabled or refused for needs update; allowed for current and paper to replace). ST-01 (any printing while needs update is not allowed). PERM-04 (who prints; E4 owns it, Inferred).
**Acceptance criteria.**
```gherkin
Scenario: needs-update card
  Given a card with status needs update
  When the hall responsible tries to print it
  Then printing is disabled or refused

Scenario: current card
  Given a card with status current
  When they print it
  Then the card is printed

Scenario: paper-to-replace card
  Given a card with status paper to replace
  When they print it
  Then the card is printed

Scenario: status changes while the print page is open
  Given the print page of a current card is open
  And the card has since become needs update
  When they press print
  Then printing is refused
```
**Out of scope.** Print layout (US-2.5). Printing a saved revision at once (E4, US-4.2). Who may print (PERM-04, E4).
**References.** FR-CARD-04, ST-01, PERM-04, SAN-08 (group). Depends on: US-2.2.

## US-2.5 — Print a card that can be read with gloves on · READY
**Background.** The printed card goes to every position of the station; it must show code, revision and print date, fit one page and be readable with gloves at arm's length. The layout exists in the prototype, but no real print has been tested. Source: FR-CARD-05, FR-CARD-06, RULE-16, OUT-01, NFR-09.
**Story.** As a seasonal elf, I want a printed card with its code, revision and print date, large enough to read gloved at arm's length, so that I can tell which card I hold and follow it without handling it.
**Design / screens.** TBC — no design reviewed.
**Business rules.** FR-CARD-05 and RULE-16 (every printout carries code, revision, print date). FR-CARD-06 and NFR-09 (gloves, arm's length, one page, paper test on the hall printer). OUT-01 (printed card goes to station, every position; steps in every station language).
**Acceptance criteria.**
```gherkin
Scenario: printout carries the three values
  Given a current card of board EL-03 at revision 4
  When it is printed
  Then the printout shows code, revision and print date

Scenario: one page
  Given a card with all its steps
  When it is printed on the hall printer
  Then it fits one page

Scenario: gloved reading test
  Given a printout on real paper
  When a gloved tester holds it at arm's length without handling it
  Then the tester can read the code, revision and steps

Scenario: station languages
  Given a station whose languages are English and Polish
  When the card is printed
  Then the steps appear in English and in Polish
  And a missing translation prints a stated fallback, not a blank (E5, DQ-19)

Scenario: print date
  Then TBC — whether the print date is the date of this printing or a stored value; see G-95
```
**Out of scope.** Refusing print by status (US-2.4). Translation checking and fallback wording (E5). Which printer and browser (NFR-14, E11). Printed guide sheets (E9).
**References.** FR-CARD-05, FR-CARD-06, RULE-16, OUT-01, NFR-09, G-95. Depends on: US-2.1; relates to E5.

## US-2.6 — Show content guidance on the card edit form · NOT READY (DQ-12)
**Background.** A card must say how to check a board's marking, and must not say what a revision means or whether a board is a reject. The speaker accounts conflict ([DQ-12](../../requirements.md#dq-12)). Anything that can hurt someone or depends on the machine must point to a person, not to paper steps; enforcement is open. Source: FR-CARD-07, FR-CARD-08.
**Story.** As a station's responsible role, I want the edit form to show what a card may and may not say, so that a card does not interpret a revision or put dangerous steps on paper.
**Design / screens.** TBC — no design reviewed.
**Business rules.** FR-CARD-07 (content guidance shown on the edit form; the review checklist rejects a card that interprets a revision). FR-CARD-08 (the edit form carries the rule for hazardous or machine-dependent content; not enforceable as free text).
**Acceptance criteria.**
```gherkin
Scenario: guidance on the edit form
  Given a station's responsible role editing a card
  When the edit form opens
  Then guidance on how to check a board's marking is shown
  And guidance that the card must not say what a revision means or whether a board is a reject is shown

Scenario: hazardous or machine-dependent content
  When the form is shown
  Then the rule that such content points to a person and not to paper steps is shown
```
- TBC — the wording of both guidance texts ([DQ-12](../../requirements.md#dq-12)).
- TBC — whether a card may say which revision is which by the board's markings ([DQ-12](../../requirements.md#dq-12), P3).
- TBC — how FR-CARD-08 is enforced; not enforceable as free text ([DQ-12](../../requirements.md#dq-12)).
- TBC — the review checklist: who reviews and when is not stated.
**Out of scope.** The edit form's fields and saving a revision (E4, US-4.1). Station guide content rules (E9, FR-SG-15).
**References.** FR-CARD-07, FR-CARD-08, [DQ-12](../../requirements.md#dq-12), [DQ-02](../../requirements.md#dq-02). Depends on: US-4.1 (E4, edit form).

## US-2.7 — Renew a card's review date without a new revision · NOT READY (DQ-09, DQ-02)
**Background.** A card carries a next review date; a review that finds nothing wrong renews it without a new revision. Review dates were removed from the prototype on 15 December; interval and hours are unset. Source: FR-CARD-09, RULE-01, ST-01 last row.
**Story.** As a station's responsible role, I want to renew a card's review date when a review finds nothing wrong, so that the card stays current without a pointless new revision.
**Design / screens.** TBC — no design reviewed.
**Business rules.** FR-CARD-09 (renewing sets a new date and leaves the revision number unchanged). RULE-01 (renewal does not change the revision). ST-01 (current → current, new review date).
**Acceptance criteria.**
```gherkin
Scenario: renewal
  Given a current card at revision 4 with a review date
  When the review finds nothing wrong and the date is renewed
  Then the card has a new review date
  And it is still revision 4 and status current

Scenario: card is not current
  Given a card with status needs update
  When a renewal is attempted
  Then TBC — the baseline gives renewal only for current cards (ST-01); refusal wording TBC
```
- TBC — the review interval and what the new date is ([DQ-09](../../requirements.md#dq-09)).
- TBC — whether renewal writes a history entry (ST-01 lists none; G-94).
- TBC — who performs a renewal when nobody logs in as the role ([DQ-02](../../requirements.md#dq-02)).
- TBC — whether review dates exist at all in the product ([DQ-09](../../requirements.md#dq-09)).
**Out of scope.** The overdue list (US-2.8). Rostered hours ([DQ-09](../../requirements.md#dq-09), [DQ-36](../../requirements.md#dq-36)).
**References.** FR-CARD-09, RULE-01, ST-01, [DQ-09](../../requirements.md#dq-09), [DQ-02](../../requirements.md#dq-02). Depends on: US-2.2.

## US-2.8 — List cards past their review date · NOT READY (DQ-09)
**Background.** The station's role should see in the hall office which cards are past their date. A date passing in October to December falls when nobody's hours are rostered. Source: FR-CARD-10, EC-21.
**Story.** As a station's responsible role, I want to see which of my station's cards are past their review date, so that overdue cards are noticed in the hall office.
**Design / screens.** TBC — no design reviewed.
**Business rules.** FR-CARD-10 (a card past its date is listed for its station's role). EC-21 (a date passing October to December is listed overdue; nobody's hours are rostered then).
**Acceptance criteria.**
```gherkin
Scenario: overdue card is listed
  Given a card past its review date
  When the station's role opens the overdue list
  Then the card is listed for its station's role

Scenario: date passes October to December
  Given a card whose review date passes in November
  Then the card is listed overdue
  And TBC — nobody's hours are rostered then; the baseline gives no remedy (DQ-09)

Scenario: nothing overdue
  Given no card past its date
  Then the list is empty (wording TBC)
```
- TBC — the review interval, who has the hours, whether this list exists ([DQ-09](../../requirements.md#dq-09)).
- TBC — who views it when nobody logs in as the station role ([DQ-02](../../requirements.md#dq-02)).
**Out of scope.** Renewal (US-2.7). Bells (E3).
**References.** FR-CARD-10, EC-21, [DQ-09](../../requirements.md#dq-09), [DQ-36](../../requirements.md#dq-36). Depends on: US-2.7.

---

## Dependencies from this epic's stories
| From | Relationship | To | Why |
|---|---|---|---|
| US-2.1 | is blocked by | US-1.2 (E1) | a card needs a station and a board |
| US-2.1 | relates to | US-1.5 (E1) | G-05/G-93: creation path undefined |
| US-2.2 | is blocked by | US-2.1 | transitions act on cards |
| US-2.3 | is blocked by | US-2.2 | one entry per transition |
| US-2.4 | is blocked by | US-2.2 | refuses by status |
| US-2.5 | is blocked by | US-2.1 | prints card attributes |
| US-2.5 | relates to | E5 | steps in every station language, fallback |
| US-2.6 | is blocked by | US-4.1 (E4) | guidance sits on the edit form |
| US-2.7, US-2.8 | are blocked by | [DQ-09](../../requirements.md#dq-09) | review dates may not exist |
| US-2.2 | relates to | E3, E4, E5 | they trigger its transitions |
| US-2.4 | relates to | US-4.2 (E4) | print at once after save |
| US-2.2 | relates to | US-4.4 (E4) | guard when a station has no role |

## Quality gate
| Story | Structure | INVEST | Value/telemetry | NFRs | Edge cases | Traceability | Scope | Consistency | Verdict |
|---|---|---|---|---|---|---|---|---|---|
| US-2.1 | pass | pass | gap — epic value TBC | pass (NFR-04) | gap — start status TBC | pass | pass | pass | READY, caveat |
| US-2.2 | pass | pass | gap — epic value TBC | pass | pass; two guards TBC | pass | pass | pass | READY, caveat |
| US-2.3 | pass | pass | gap — epic value TBC | pass (NFR-04) | gap — empty request field | pass | pass | pass | READY, caveat |
| US-2.4 | pass | pass | gap — epic value TBC | pass | pass | pass | pass | pass | READY |
| US-2.5 | pass | pass | gap — epic value TBC | pass (NFR-09) | pass; paper test pending | pass | pass | pass | READY |
| US-2.6 | pass | gap — depends on E4 | gap — epic value TBC | pass | gap — texts TBC | pass | pass | pass | NOT READY |
| US-2.7 | pass | gap — may not exist | gap — epic value TBC | pass | gap — interval TBC | pass | pass | pass | NOT READY |
| US-2.8 | pass | gap — may not exist | gap — epic value TBC | pass | gap — hours TBC | pass | pass | pass | NOT READY |

## Gaps found in this epic
- **G-93** — ST-01 starts from "current" and no requirement says how a card is created, who creates it, or which status and revision it starts with (see also G-05). Affects US-2.1.
- **G-94** — FR-CARD-03 and ENT-07 require every history entry to hold a change request, but a language-arrival replacement (FR-LNG-02) and a review renewal (FR-CARD-09) have none; the baseline does not say what the entry holds then. Affects US-2.3, US-2.7.
- **G-95** — ENT-05 lists "print date" as a card attribute while FR-CARD-05 shows it on every printout; the baseline does not say whether it is the date of this printing or a stored value, which also touches NFR-04 (nothing about who printed). Affects US-2.5.

## Coverage
| Requirement | Story |
|---|---|
| FR-CARD-01 | US-2.1 |
| FR-CARD-02 | US-2.2 |
| FR-CARD-03 | US-2.3 |
| FR-CARD-04 | US-2.4 |
| FR-CARD-05 | US-2.5 |
| FR-CARD-06 | US-2.5 |
| FR-CARD-07 | US-2.6 |
| FR-CARD-08 | US-2.6 |
| FR-CARD-09 | US-2.7 |
| FR-CARD-10 | US-2.8 |
| RULE-01 | US-2.2 (applied in US-2.7; E4 and E5 triggers) |
| RULE-16 | US-2.5 (guide-sheet half: E9) |
| ST-01 (as a whole) | US-2.2 (rows triggered in E3, E4, E5, US-2.7) |
| ENT-05 | US-2.1, US-2.5 |
| ENT-07 | US-2.3 |
| IN-12 | US-2.1 |
| OUT-01 | US-2.5 |
| NFR-09 (print) | US-2.5 |
| EC-21 | US-2.8 |
