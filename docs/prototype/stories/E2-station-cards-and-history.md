# E2 — Station cards and history

> **Status:** draft by Claude Code (requirements-to-stories skill), 15 December 2026. **Not reviewed by the team.** Split from one story pack into one file per epic on 15 December 2026. Built only from [`requirements.md`](../requirements.md), an unreviewed draft no team decision adopts. A proposal file: nothing in it is evidence, and no stakeholder has approved anything in it (AGENTS.md rules 2 and 5). How to read it, the cross-cutting constraints and gaps that span epics: [README](README.md).

**Epic status:** Draft · **Owner (PO):** TBC · **Capabilities:** CAP-02, CAP-05 · **Objectives:** OBJ-01, OBJ-03

**Epic statement.** In order to keep the paper card at the hook matching its board, in a language its workers read, as North Pole Enterprises we want each station's cards kept as numbered revisions with text per language, printed only when they match, with a history that is never rewritten, so that no elf follows a card "that stopped being true" ([`SAN-08`](../../knowledge/findings.csv?plain=1#L128)).

**Background.** Out-of-date cards are found only when followed ([`HAL-39`](../../knowledge/findings.csv?plain=1#L180) group, [`BRA-20`](../../knowledge/findings.csv?plain=1#L156), [`MIR-36`](../../knowledge/findings.csv?plain=1#L326)); a card left up after a change is "worse than none" ([`HAL-36`](../../knowledge/findings.csv?plain=1#L159)). Cards are English or German only ([`SAG-39`](../../knowledge/findings.csv?plain=1#L184), [`HAL-10`](../../knowledge/findings.csv?plain=1#L11)); about 30% of new elves prefer neither language ([`SAG-07`](../../knowledge/findings.csv?plain=1#L30), proxy).

**Business value (measurable).**

| Measure | Baseline | Target | How measured |
|---|---|---|---|
| Cards whose printed revision is behind the stored revision | TBC — no count exists ([`HAL-17`](../../knowledge/findings.csv?plain=1#L18), [`HAL-39`](../../knowledge/findings.csv?plain=1#L180)) | TBC | Cards queue, `needs_replacement` list (US-401) |
| Station languages with a stored (not machine) translation | TBC | TBC | TBC — no measure in the source ([SG-01](README.md)) |

**Scope.** In: reading, editing, printing, creating and retiring cards; history and past revisions. Out: the request that flags a card (E3); import from The Hollow ([`DAT-18`](../../knowledge/findings.csv?plain=1#L315), [`DAT-16`](../../knowledge/findings.csv?plain=1#L313)).

**Epic-level rules.** BR-01, BR-04, BR-10, BR-11; INV-06, INV-07; NFR-04, NFR-05.

**Source of truth.** This tool owns card text, revisions and history. The paper card at the hook is the only thing read on the floor (NFR-01).

**Dependencies.** Upstream: E1 (stations). Downstream: E3 sets cards `needs_update`; E4 lists them.

**Open questions.** ROQ-01, ROQ-07, ROQ-10, ROQ-19, ROQ-23, ROQ-26.

**Child stories.** US-201 to US-212.

## US-201 — See a station's cards grouped by board · READY
**Background.** Source: FR-CARD-01.
**Story.** As a station responsible, I want to see my station's cards grouped by board with the out-of-date ones marked, so that I know which cards need work.
**Business rules.** BR-01.
**Acceptance criteria.**
```gherkin
Scenario: Cards grouped by board
  Given Soldering has boards EL-01 and EL-02 with cards
  When the Soldering cards page opens
  Then the side list shows both boards with their cards
  And each card whose status is not "current" carries a bell icon

Scenario: No card in the address
  Given the cards page opens with no card code in the route
  Then the first card opens

Scenario: Card of another station in the address
  Given the route names a card of another station
  When the page opens
  Then "Not found" shows
```
**Out of scope.** Cards of other stations.
**References.** FR-CARD-01, BR-01, EX-13.

## US-202 — Read a card in a station language · NOT READY (ROQ-06, ROQ-07)
**Background.** Elves who read neither English nor German ([`SAG-07`](../../knowledge/findings.csv?plain=1#L30), [`DAT-02`](../../knowledge/findings.csv?plain=1#L299)). Source: FR-CARD-02.
**Story.** As a station responsible, I want to read a card's title, status, code, board, revision and numbered steps in any of the station's languages, so that I can check and print it for workers who read that language.
**Business rules.** BR-09 (station languages, unresolved ROQ-06); BR-11 (machine translation shown and labelled when none is stored, unresolved ROQ-07); EX-05; EX-07.
**Acceptance criteria.**
```gherkin
Scenario: One tab per station language
  Given a station whose languages are en, pl and uk
  When one of its cards opens
  Then three language tabs show

Scenario: Language the station does not offer
  Given a selected language the station does not offer
  When the card opens
  Then the English shows

Scenario: No stored translation
  Given a station language with no stored translation of the card
  When that language is selected
  Then TBC — the source shows the machine translation of the English, labelled as such, but whether an unchecked machine translation may be shown at all is ROQ-07
```
**Out of scope.** Writing translations (US-203).
**References.** FR-CARD-02, BR-09, BR-11, EX-05, EX-07, ROQ-06, ROQ-07.

## US-203 — Save a new card revision in every language · READY, caveat (ROQ-01, ROQ-19)
**Background.** Halvard writes and fixes cards himself ([`HAL-34`](../../knowledge/findings.csv?plain=1#L154), [`HAL-63`](../../knowledge/findings.csv?plain=1#L341)). Source: FR-CARD-03.
**Story.** As a station responsible, I want to save a new revision of a card with its steps in every station language, so that the new paper card can be printed.
**Business rules.** BR-04 (save → revision +1, status `needs_replacement`); BR-10 (same step count in every language); blank lines dropped and lines trimmed before counting.
**Acceptance criteria.**
```gherkin
Scenario: Valid edit saved
  Given card K-014 at revision 1 in status "needs_update"
  And every station language has the same number of steps as the English
  When the edit is saved
  Then K-014 is at revision 2 in status "needs_replacement"
  And a history row is written citing the open request

Scenario: Blank lines ignored when counting steps
  Given the English has 4 steps and the Polish has 4 steps plus 2 blank lines
  When the edit is saved
  Then it is saved with 4 steps in each language
```
**Out of scope.** Invalid edits (US-204). Who may edit (US-802).
**References.** FR-CARD-03, BR-04, BR-10, ST-02. **Caveats:** ROQ-01 (role holder); ROQ-19 (whether a `current` card may be edited with no request; the prototype allows it, ST-05, EX-08).

## US-204 — Refuse an invalid card edit · READY
**Background.** Source: FR-CARD-04.
**Story.** As a station responsible, I want an edit refused when the English is empty or a language has a different number of steps, so that no language version of the card is missing a step.
**Business rules.** BR-10.
**Acceptance criteria.**
```gherkin
Scenario: Empty English
  Given an edit whose English text is empty
  When it is saved
  Then "The English instruction cannot be empty." shows
  And nothing is saved

Scenario: Step counts differ
  Given an edit with 4 English steps and 3 Polish steps
  When it is saved
  Then "Every language must have as many steps as the English (4)." shows
  And nothing is saved
```
**Out of scope.** —
**References.** FR-CARD-04, BR-10.

## US-205 — Print a card for the hook · READY, caveat (ROQ-10)
**Background.** Cards are laminated paper on hooks ([`HAL-57`](../../knowledge/findings.csv?plain=1#L267)) and are not always dated ([`HAL-44`](../../knowledge/findings.csv?plain=1#L217)). Source: FR-CARD-05, NFR-04.
**Story.** As a station responsible, I want to print a card with its code, board, station, revision, print time and a take-down instruction, so that the paper at the hook says which revision it is and what to do with the old one.
**Business rules.** INV-07. NFR-04: one card per sheet, ≤ 15 cm wide, title ≥ 22 pt, steps ≥ 16 pt, 3 pt border.
**Acceptance criteria.**
```gherkin
Scenario: Print a current card
  Given a card in status "current"
  When Print is pressed
  Then the print area holds only that card
  And it shows the title and steps in the selected language
  And it shows "code · board · station · Revision n"
  And it shows "Printed <date time>"
  And it shows "Take the old card down and throw it away"

Scenario: Print layout sizes
  Given the print preview of a card
  Then the card is at most 15 cm wide, the title at least 22 pt, the steps at least 16 pt, with a 3 pt border
```
**Out of scope.** Printing while `needs_update` (US-206).
**References.** FR-CARD-05, INV-07, NFR-04. **Caveat:** ROQ-10 (one language per sheet, or all station languages on one sheet; Mira wants a line in her own language, [`MIR-15`](../../knowledge/findings.csv?plain=1#L112)).

## US-206 — Block printing of a card that no longer matches its board · READY
**Background.** Source: FR-CARD-06, INV-07.
**Story.** As a station responsible, I want printing disabled for a card that needs updating, with the reason shown, so that a wrong card cannot reach the hook.
**Business rules.** INV-07. Printing never changes status (§7 WF-01).
**Acceptance criteria.**
```gherkin
Scenario: Print disabled
  Given card K-116 in status "needs_update"
  When its page opens
  Then Print is disabled
  And "Printing is not available: first update the card for the new board." shows

Scenario: Direct print call refused
  Given card K-116 in status "needs_update"
  When print is called directly, not through the button
  Then nothing is printed
```
**Out of scope.** —
**References.** FR-CARD-06, INV-07.

## US-207 — Show that a STOP card hangs for a card that needs updating · READY
**Background.** Prototype README flow step 1; [`HAL-51`](../../knowledge/findings.csv?plain=1#L259) (alone, reaction to a described design). Source: FR-CARD-07.
**Story.** As a station responsible, I want a card that needs updating to say a STOP card hangs, naming the board and the request, so that I know why the card is stopped and what to do.
**Acceptance criteria.**
```gherkin
Scenario: Card flagged by a request
  Given a card flagged by request R-1
  When its page opens
  Then it reads "Needs update"
  And it names the board and R-1
  And it says a STOP card hangs at the positions
  And it offers "Update card"
```
**Out of scope.** Filing the request (US-301).
**References.** FR-CARD-07, FR-REQ-02. Depends on US-302.

## US-208 — Show a card's sample picture · READY
**Background.** Mira's card showed the finished bow, not the steps ([`MIR-02`](../../knowledge/findings.csv?plain=1#L46), [`MIR-06`](../../knowledge/findings.csv?plain=1#L50)). The prototype uses one fixed drawing for every card. Source: FR-CARD-08.
**Story.** As a station responsible, I want each card to show its own sample picture, or say it has none, so that the picture matches the card.
**Acceptance criteria.**
```gherkin
Scenario: Card with a sample
  Given a card with a sample image
  When it opens
  Then the image shows beside the steps

Scenario: Card without a sample
  Given a card with no sample image
  When it opens
  Then a placeholder states that no sample exists
```
TBC — whether the sample prints on the paper card; the source says only "shows".
**Out of scope.** Uploading the image (not in the source; SG-09).
**References.** FR-CARD-08, ENT-07.

## US-209 — Create and retire a card · NOT READY (ROQ-23)
**Background.** The prototype has 65 seeded cards and no create or retire screen. "Nobody keeps a list of the cards" ([`HAL-49`](../../knowledge/findings.csv?plain=1#L248), [`BRA-20`](../../knowledge/findings.csv?plain=1#L156)). Source: FR-CARD-09.
**Story.** As a station responsible, I want to create a card for a board at my station and retire a card no longer used, so that the card list matches what hangs at the station.
**Business rules.** Codes unique (ENT-07). History never deleted (FR-HIST-01).
**Acceptance criteria.**
```gherkin
Scenario: New card
  Given a new card with an English title and at least 1 step
  When it is saved
  Then it gets a unique code, revision 1 and a history row
  And its status is TBC — the source proposes "needs_replacement" (paper not yet hung); ROQ-23

Scenario: Retired card
  Given a card is retired
  Then it leaves every list and bell
  And its history is kept
```
**Out of scope.** Moving a card between stations (not in the source).
**References.** FR-CARD-09, FR-CARD-03, FR-HIST-01, ROQ-23.

## US-210 — Append a history row on every card status change · READY
**Background.** Source: FR-HIST-01, schema `card_history`.
**Story.** As a station responsible, I want every status change of a card written to a history that is never edited or deleted, so that I can see later when and why a card changed.
**Acceptance criteria (rule-based).**
- AC1: Every status change appends one row with time, revision, status and request (request may be empty).
- AC2: No operation edits or deletes a history row.
- AC3: Given K-021 taken through the full flow, its history reads, newest first: current; replace paper (rev 2); "Board changed, STOP card hangs" (rev 1, R-2); current (rev 1).
**Out of scope.** Who changed it: no actor is stored (INV-01).
**References.** FR-HIST-01, BR-01, ENT-10.

## US-211 — Show a card's history · READY
**Background.** Source: FR-HIST-02.
**Story.** As a station responsible, I want to see a card's history with when, revision, event and request, so that I can follow its changes.
**Acceptance criteria.**
```gherkin
Scenario Outline: Event labels
  Given a history row with status <status>
  When the card's history shows
  Then the event reads <label>

  Examples:
    | status            | label                                         |
    | current           | "Current (paper in place)"                    |
    | needs_update      | "Board changed, STOP card hangs"              |
    | needs_replacement | "New revision, paper waiting to be replaced"  |
```
**Out of scope.** —
**References.** FR-HIST-02. Depends on US-210.

## US-212 — Read a past revision of a card · READY
**Background.** Saga wants the dated original kept beside a translation ([`SAG-36`](../../knowledge/findings.csv?plain=1#L169)); an owner must be findable a year later ([`HAL-42`](../../knowledge/findings.csv?plain=1#L206)). The prototype keeps only the latest text, and the schema does not keep past revisions (ENT-08). Source: FR-HIST-03.
**Story.** As a station responsible, I want to open the text of a past revision in every language, so that I can see what an older paper card said.
**Acceptance criteria.**
```gherkin
Scenario: Open a past revision
  Given K-014 at revision 2
  When revision 1 is opened from its history row
  Then revision 1's steps show in every language it was stored in
```
**Out of scope.** Restoring a past revision (not in the source).
**References.** FR-HIST-03, ENT-08. Needs a schema change: card text kept per revision.

---

## Proposed dependency links

Proposed only; none is created anywhere. Links from other epics into this one are in those epics' files.

| Story | Link | Story | Reason |
|---|---|---|---|
| US-207 | is blocked by | US-302 | Only a request puts a card in `needs_update`. |
| US-203 | is blocked by | US-201 | The edit opens from the card page. |
| US-211 | is blocked by | US-210 | Shows the rows US-210 writes. |
| US-212 | is blocked by | US-210 | Opens a revision from a history row. |
| US-209 | is blocked by | US-203, US-210 | A new card uses the edit form and writes history. |

## Quality gate

Gate items: 1 structure, 2 INVEST, 3 value and measure, 4 NFRs, 5 edge and failure cases, 6 traceability, 7 scope, 8 internal consistency. Every story passes 1, 6 and 7; the epic fails 3 ([SG-01](README.md)).

| Story | Readiness | Gaps |
|---|---|---|
| US-201 | READY | — |
| US-202 | NOT READY | 5: machine-translation case TBC (ROQ-07); station languages ROQ-06 |
| US-203 | READY, caveat | 5: editing a `current` card with no request (ROQ-19) |
| US-204 | READY | — |
| US-205 | READY, caveat | ROQ-10 changes the layout; 4: NFR-04 needs a real-paper check (US-807) |
| US-206 | READY | — |
| US-207 | READY | — |
| US-208 | READY | 5: SG-09 (whether it prints, how it is added) |
| US-209 | NOT READY | 5: starting status TBC (ROQ-23) |
| US-210 | READY | — |
| US-211 | READY | — |
| US-212 | READY | needs a schema change (ENT-08) |

**Totals.** 12 stories: 8 READY, 2 READY with a caveat, 2 NOT READY.

## Story gaps (SG) found in this epic

| ID | Gap | Stories | Linked ROQ | Who answers |
|---|---|---|---|---|
| SG-09 | The source says how a card's sample picture shows, but not how it is added or whether it prints. | US-208 | — | Team |
