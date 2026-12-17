# E5 — Station languages and translation

> **Status:** draft by Claude Code (requirements-to-stories skill), 16 December 2026. **Reviewed by the team.** Built only from [the baseline](../../requirements.md), a team-reviewed baseline adopted on 17 December 2026 ([`decisions.md` D-04](../decisions.md#d-04)). A proposal file: nothing in it is evidence, and no stakeholder has approved anything in it (AGENTS.md rules 2 and 5). How to read it, gaps G-01 to G-08 and cross-epic dependencies: [README](README.md).

**Epic status:** Draft · **Owner (PO):** TBC · **Capability:** CAP-09 · **Objectives:** OBJ-02, OBJ-05

**Epic statement.** In order to stop an elf working from a card or guide sheet they cannot read or cannot trust, as North Pole Enterprises we want each station's printed cards and guide sheets to follow the languages of the elves placed there, with a checked, marked translation of every language, so that no elf gets hurt or works wrongly because a card stopped being true for them (OBJ-02) and the newcomer's question is answered in a language they read (OBJ-05).

**Background.** CAP-09 serves OBJ-02 and OBJ-05. The team's requirement is that a language "arrives" at a station when a placed elf reads it, and every current card then moves to paper to replace (FR-LNG-02). Where a station's languages come from is a source conflict ([DQ-17](../../requirements.md#dq-17): the team's `R1-50`/`SG-13` against Elf People at hiring; [`SAG-36`](../../knowledge/findings.csv#L169), one speaker, would not record who reads which language). Nobody checks translated safety wording today ([`HAL-58`](../../knowledge/findings.csv#L328), one speaker); who could check is open ([DQ-18](../../requirements.md#dq-18)). No model runs in the data centre ([DQ-19](../../requirements.md#dq-19); [`PIP-18`](../../knowledge/findings.csv#L175), one speaker).

**Business value (measurable).**

| Measure | Baseline | Target | How measured |
|---|---|---|---|
| Station-language texts with a checked-by role and date, out of all station-language texts (ENT-06) | TBC — no baseline or target exists (no OKR; see README) | TBC — no baseline or target exists (no OKR; see README) | Count of ENT-06 rows with and without checked role and date, by hall only (NFR-04: never by elf) |
| Printed sheets carrying the machine-translated marker (FR-LNG-09) | TBC — no baseline or target exists (no OKR; see README) | TBC — no baseline or target exists (no OKR; see README) | Count of ENT-06 rows with the machine-translated flag |
| Cards moved to paper to replace by a language arrival (RULE-06) | TBC — no baseline or target exists (no OKR; see README) | TBC — no baseline or target exists (no OKR; see README) | Card history entries written by the arrival (FR-CARD-03) |

**Scope.** In: the station's language set (RULE-04); arrival and its effect on card status (RULE-05, RULE-06); the selection-dialog warning; the language-arrival replacement tick; removal not changing statuses; step-count rule for translations; checker, machine-translation marker and fallback. Out: the selection and removal dialogs themselves (E7); writing, printing and confirming a revision (E2, E4); the guide sheet layout and contents (E9); the classroom course and anything else in the baseline's section 0 exclusions.

**Epic-level rules.** RULE-04, RULE-05, RULE-06, VAL-03, VAL-14, NFR-03 (nothing sent to an outside service), NFR-04 (nothing per elf).

**Source of truth.** The language of each placed elf comes from the questionnaire answer (IN-06, IN-11), owned by this tool until [DQ-17](../../requirements.md#dq-17) settles whether Elf People holds it. Card text per language (ENT-06) is owned by this tool. Paper in the station binder is the floor copy (NFR-01). No ElfHR data (NFR-02).

**Dependencies.** Upstream: E6 (language read best, IN-11), E7 (placement and removal events), E2 (card status and history, ST-01), E4 (replacement confirmation). Downstream: E9 (a sheet in every station language, FR-SG-10), E2 (printed card in every station language, OUT-01). External: Elf People ([DQ-17](../../requirements.md#dq-17)), a language checker not yet named ([DQ-18](../../requirements.md#dq-18)), IT and the data protection officer for any machine translation ([DQ-19](../../requirements.md#dq-19)).

**NFRs considered.** NFR-03 (no outside translation service), NFR-04/05 (no per-elf data; the station language list must not become a record of who reads what), NFR-09 (print: one page). Performance, accessibility and availability: no baseline value, not applicable here.

**Open questions.** [DQ-17](../../requirements.md#dq-17), [DQ-18](../../requirements.md#dq-18), [DQ-19](../../requirements.md#dq-19), [DQ-31](../../requirements.md#dq-31), [DQ-05](../../requirements.md#dq-05); gaps G-08, G-81, G-82, G-83.

**Child stories.**

| ID | Title | Readiness |
|---|---|---|
| US-5.1 | Station languages follow the placed elves | NOT READY ([DQ-17](../../requirements.md#dq-17) / G-82) |
| US-5.2 | A new language sends current cards to paper to replace | READY, caveat ([DQ-17](../../requirements.md#dq-17)) |
| US-5.3 | The selection dialog warns of a language arrival | READY, caveat ([DQ-17](../../requirements.md#dq-17)) |
| US-5.4 | A card names the language that arrived | NOT READY (G-08) |
| US-5.5 | Confirm a language-arrival replacement with its own tick | READY, caveat ([DQ-31](../../requirements.md#dq-31)) |
| US-5.6 | Removing an elf leaves card statuses unchanged | READY, caveat ([DQ-17](../../requirements.md#dq-17)) |
| US-5.7 | A translation keeps the original's step count | READY |
| US-5.8 | A translation goes up only after it has been checked | NOT READY ([DQ-18](../../requirements.md#dq-18) / G-81) |
| US-5.9 | Machine translations are marked on every printed sheet | NOT READY ([DQ-19](../../requirements.md#dq-19)) |
| US-5.10 | A language with no text prints a stated fallback | NOT READY ([DQ-19](../../requirements.md#dq-19)) |

## US-5.1 — Station languages follow the placed elves · NOT READY (DQ-17 / G-82)

**Background.** A station's card and guide languages are English plus the language of each elf in its positions. The source of the language is a source conflict ([DQ-17](../../requirements.md#dq-17)); the list of language names does not exist yet (G-82). Source: FR-LNG-01, RULE-04, IN-11, VAL-14.

**Story.** As a hall responsible, I want a station's languages to be English plus the language of every elf holding one of its positions, so that every card and sheet printed for the station is readable by the elves placed there.

**Design / screens.** TBC — no design reviewed.

**Business rules.** RULE-04 (set = {English} ∪ holders' languages); VAL-14 (languages from a fixed list, no free text); ENT-02 (languages are derived, not typed).

**Acceptance criteria.**
```gherkin
Scenario: station with no holders
  Given a station whose positions are all free
  Then its languages are English only

Scenario: a holder adds a language
  Given a station with English as its only language
  When an elf who reads Polish holds one of its positions
  Then the station's languages are English and Polish

Scenario: holders of languages already present
  Given a station whose holders read Polish and English
  Then its languages are English and Polish and no language is listed twice

Scenario: language is never typed freely
  Given the station record
  Then no field lets a user type a language name; the set is derived from holders (VAL-14)

Scenario: where the language comes from
  Given an elf whose language is held in the questionnaire answer
  Then the station uses that language
  And TBC — DQ-17: whether the language instead comes from Elf People at hiring
```

**Out of scope.** Moving card status on arrival (US-5.2); the language list's owner and content (G-82); recording who reads which language per elf beyond the one value (NFR-04).

**References.** FR-LNG-01, RULE-04, ENT-02, IN-11, VAL-14, [DQ-17](../../requirements.md#dq-17), [DQ-05](../../requirements.md#dq-05), G-82; Depends on: E6 (language field), E7 (placement).

## US-5.2 — A new language sends current cards to paper to replace · READY, caveat (DQ-17)

**Background.** When a placed elf reads a language new to the station, every current card moves to paper to replace without a new revision, so the paper on the floor is reprinted in the new language. The language rule is stated; where the language comes from may change ([DQ-17](../../requirements.md#dq-17)). Source: FR-LNG-02, RULE-05, RULE-06, ST-01.

**Story.** As a hall responsible, I want every current card at a station to move to paper to replace when an elf with a new language is placed, so that the paper on the floor is reprinted in every language of the station.

**Design / screens.** TBC — no design reviewed.

**Business rules.** RULE-05 (arrival = language not in the station's languages immediately before the selection; English never arrives); RULE-06 (only current cards move); RULE-01 (revision unchanged); FR-CARD-03 (history entry, no person).

**Acceptance criteria.**
```gherkin
Scenario: a language arrives
  Given a station whose languages are English only
  And it has one current card, one needs-update card and one paper-to-replace card
  When the hall responsible selects an elf who reads Polish into a free position and confirms
  Then the current card becomes paper to replace
  And its revision number is unchanged
  And the needs-update and paper-to-replace cards keep their status
  And one history entry is written for the moved card with revision, time and no person

Scenario: second reader of a language already present
  Given a station whose languages are English and Polish
  When an elf who reads Polish is selected into a free position and confirmed
  Then no card changes status

Scenario: English never arrives
  Given a station whose positions are all free
  When an elf who reads English is selected and confirmed
  Then no card changes status

Scenario: language arrives while a card needs update
  Given a station with a needs-update card
  When a new language arrives
  Then the card stays needs update
  And the next print of that card includes the new language (print part: Inferred, EC-04)

Scenario: selection cancelled
  Given the selection dialog is open for an elf whose language is new
  When the user cancels or presses Esc
  Then no card changes status and the position stays free (VAL-10)
```

**Out of scope.** The dialog warning (US-5.3); naming the language on the card (US-5.4); confirming the replacement (US-5.5, E4); the selection itself (E7).

**References.** FR-LNG-02, RULE-01, RULE-05, RULE-06, ST-01, EC-04, VAL-10, [DQ-17](../../requirements.md#dq-17); Depends on: US-5.1, E7 US for selecting an elf, E2 card status and history.

## US-5.3 — The selection dialog warns of a language arrival · READY, caveat (DQ-17)

**Background.** Before the selection is saved, the dialog must tell the user that the elf's language is new to the station and what will follow. Source: FR-LNG-03.

**Story.** As a hall responsible, I want the selection dialog to warn me when the chosen elf's language is new to the station, so that I know the current cards will move to paper to replace before I press "Yes, select".

**Design / screens.** TBC — no design reviewed. The baseline gives no warning text.

**Business rules.** RULE-05 (when a language is "new"); VAL-10 (nothing is saved before "Yes, select"); NFR-08 (one step plus at most one confirmation: the warning sits inside the existing dialog, not an extra one).

**Acceptance criteria.**
```gherkin
Scenario: warning for a new language
  Given the hall responsible has chosen an elf whose language is not in the station's languages
  When the selection dialog opens
  Then it shows a warning that the station's current cards will move to paper to replace
  And the warning text is TBC — no wording in the baseline

Scenario: no warning for a language already present
  Given the chosen elf's language is already one of the station's languages
  When the selection dialog opens
  Then no language warning is shown

Scenario: no warning for English
  Given the chosen elf reads English
  Then no language warning is shown

Scenario: warning does not add a click
  Given a warning is shown
  Then selecting needs no more than the choice plus one confirmation (NFR-08)
```

**Out of scope.** The dialog's other content (naming elf and position, one-way notice: E7); the card movement (US-5.2).

**References.** FR-LNG-03, FR-POS-07, RULE-05, NFR-08, [DQ-17](../../requirements.md#dq-17); Depends on: E7 US for the selection dialog, US-5.1.

## US-5.4 — A card names the language that arrived · NOT READY (G-08)

**Background.** ST-01 and FR-LNG-02 say the moved card "names the new language", but the card entity holds no such attribute (G-08). The known behaviour is stated; where it is stored, and until when it shows, are not. Source: FR-LNG-02, ST-01, ENT-05.

**Story.** As a hall responsible, I want a card moved by a language arrival to say which language arrived, so that I know why the card needs replacing and which language to add when I print.

**Design / screens.** TBC — no design reviewed.

**Business rules.** ST-01 row "New language arrives at station" (card names the arrived language); RULE-01 (revision unchanged).

**Acceptance criteria.**
```gherkin
Scenario: a moved card names the language
  Given US-5.2 has moved a card to paper to replace because Polish arrived
  When the hall responsible views the card in the station's list
  Then the card says that Polish arrived
  And how and where it says so is TBC — G-08 (ENT-05 holds no such attribute)

Scenario: card moved by a normal board change
  Given a card moved to paper to replace by a new revision (not by an arrival)
  Then it names no arrived language

Scenario: after replacement
  Given a card that named an arrived language
  When the replacement is confirmed (US-5.5)
  Then what happens to the named language is TBC — G-08

Scenario: two languages arrive before the replacement is confirmed
  TBC — G-08: no source says how the card then names them
```

**Out of scope.** The card's other attributes (E2); the arrival rule (US-5.2).

**References.** FR-LNG-02, ST-01, ENT-05, G-08; Depends on: US-5.2.

## US-5.5 — Confirm a language-arrival replacement with its own tick · READY, caveat (DQ-31)

**Background.** Replacing a card because a language arrived needs a different tick from a normal replacement: the card in every language of the station hangs at every position. Whether every card hangs at every position is open ([DQ-31](../../requirements.md#dq-31)). Source: FR-LNG-04, FR-UPD-04.

**Story.** As a station's responsible role, I want the confirmation tick for a language-arrival replacement to say that the card in every language hangs at every position, so that I confirm the right thing before the card returns to current.

**Design / screens.** TBC — no design reviewed.

**Business rules.** FR-LNG-04 (exact wording below); VAL-04 (replacement needs the tick); RULE-01 (revision unchanged); NFR-08 (one step plus at most one confirmation). The performer is the station's responsible role, which nobody logs in as ([DQ-02](../../requirements.md#dq-02)); this story inherits that caveat from E4.

**Acceptance criteria.**
```gherkin
Scenario: language-arrival replacement tick
  Given a card in paper to replace because a language arrived
  When the responsible role opens the confirmation
  Then the tick reads "The card in every language of the station hangs at every position"
  And the normal replacement tick does not appear

Scenario: confirm with the tick
  Given the tick is set
  When the responsible role confirms
  Then the card becomes current
  And its revision number is unchanged
  And a history entry is written with revision, time and change request, and no person

Scenario: confirm without the tick
  Given the tick is not set
  When the responsible role confirms
  Then the confirmation is refused and the card stays paper to replace (VAL-04)

Scenario: normal replacement after a new revision
  Given a card in paper to replace after a new revision, not after an arrival
  Then the normal tick wording is shown (wording in E4)
```

**Out of scope.** Writing the revision (E4); the normal tick wording (E4); who is the performer ([DQ-02](../../requirements.md#dq-02)); whether every position carries the card ([DQ-31](../../requirements.md#dq-31)).

**References.** FR-LNG-04, FR-UPD-04, VAL-04, RULE-01, NFR-08, [DQ-31](../../requirements.md#dq-31), [DQ-02](../../requirements.md#dq-02); Depends on: US-5.2, E4 US for confirming a replacement.

## US-5.6 — Removing an elf leaves card statuses unchanged · READY, caveat (DQ-17)

**Background.** Removing an elf never changes any card's status, even if they were the only reader of a language; the language leaves the station's list for later prints. Source: FR-LNG-05, EC-05.

**Story.** As a halls administrator, I want removing an elf from a position not to change any card's status, so that a departure does not send every card back to paper to replace.

**Design / screens.** TBC — no design reviewed.

**Business rules.** FR-LNG-05; RULE-04 (set recomputed from remaining holders); PERM-10 (only Santa and halls administrator remove).

**Acceptance criteria.**
```gherkin
Scenario: the only reader of a language is removed
  Given a station whose languages are English and Polish because of one elf
  And its cards are in mixed statuses
  When the halls administrator removes that elf and confirms
  Then every card keeps its status
  And the station's languages are English only for later prints (print part: Inferred, EC-05)

Scenario: another reader remains
  Given two elves at the station read Polish
  When one is removed
  Then no card changes status and Polish stays in the station's languages

Scenario: removal cancelled
  Given the removal dialog is open
  When the user cancels
  Then nothing changes

Scenario: language returns later
  Given Polish dropped out of the station's languages
  When another Polish reader is selected
  Then it arrives again (RULE-05) and US-5.2 applies
```

**Out of scope.** The removal dialog (E7); whether a departed elf becomes free again ([DQ-34](../../requirements.md#dq-34), E7).

**References.** FR-LNG-05, EC-05, RULE-04, RULE-05, PERM-10, [DQ-17](../../requirements.md#dq-17); Depends on: US-5.1, E7 US for removing an elf.

## US-5.7 — A translation keeps the original's step count · READY

**Background.** Every language of a card has the same number of steps as the original, so the numbered steps on paper line up across languages. Source: FR-LNG-06, VAL-03, ENT-06.

**Story.** As a station's responsible role, I want a translation with a different step count to be refused, so that the same step number means the same step in every language on the card.

**Design / screens.** TBC — no design reviewed.

**Business rules.** VAL-03 (mismatch refused); ENT-06 (card, language, steps, checked-by role, checked date, machine-translated flag); IN-03 (new revision: steps per language).

**Acceptance criteria.**
```gherkin
Scenario: matching step count
  Given an original with a given number of steps
  When a translation with the same number is saved
  Then it is saved

Scenario: fewer steps
  Given an original with a given number of steps
  When a translation with fewer steps is saved
  Then saving is refused with a message and nothing is stored
  And the typed text stays on screen

Scenario: more steps
  Given an original with a given number of steps
  When a translation with more steps is saved
  Then saving is refused the same way

Scenario: original gains or loses a step in a new revision
  TBC — no source says whether existing translations must then be rewritten before the revision can be saved
```

**Out of scope.** Who checks the translation (US-5.8); the refusal message wording (not in the baseline).

**References.** FR-LNG-06, VAL-03, ENT-06, IN-03; Depends on: E4 US for writing a revision.

## US-5.8 — A translation goes up only after it has been checked · NOT READY (DQ-18 / G-81)

**Background.** A translation goes up only after a reader of that language who knows the station has checked it, with the dated original beside it; hazard text stays in the original until a checker for that language exists. Who checks is open ([DQ-18](../../requirements.md#dq-18)) and nothing marks which steps are hazard text (G-81). Source: FR-LNG-07, FR-LNG-08, ENT-06.

**Story.** As a station's responsible role, I want an unchecked translation never to be printed as checked, so that an elf is never handed a translated safety instruction nobody has verified.

**Design / screens.** TBC — no design reviewed.

**Business rules.** FR-LNG-07; FR-LNG-08; ENT-06 (checked-by role, checked date); RULE-16 (a printed guide sheet shows checking role and check date).

**Acceptance criteria.**
```gherkin
Scenario: checked translation
  Given a translation with a checked-by role and a checked date
  When the card or sheet is printed
  Then it names the language and carries the dated original beside the translation

Scenario: unchecked translation
  Given a translation with no checker recorded
  When the card or sheet is printed
  Then it is not printed as checked

Scenario: hazard text without a checker for the language
  Given a card with hazard steps and no checker recorded for the language
  When it is printed
  Then the hazard steps print in the original only

Scenario: who may check
  TBC — DQ-18: which role checks each language, and how the checker is recorded

Scenario: how a step is known to be hazard text
  TBC — G-81: no attribute identifies hazard steps
```

**Out of scope.** Machine translation (US-5.9); the fallback (US-5.10); stating that a card never interprets a revision (E2, FR-CARD-07).

**References.** FR-LNG-07, FR-LNG-08, ENT-06, RULE-16, [DQ-18](../../requirements.md#dq-18), G-81; Depends on: US-5.7.

## US-5.9 — Machine translations are marked on every printed sheet · NOT READY (DQ-19)

**Background.** The prototype simulates machine translation from a fixed table. Whether machine translation is allowed at all, and where it would run, is open ([DQ-19](../../requirements.md#dq-19)): nothing in the data centre runs a model, and NFR-03 says nothing is sent to an outside service. The marker behaviour is stated. Source: FR-LNG-09, ENT-06.

**Story.** As a hall responsible, I want a machine-translated block to carry a visible marker on every printed sheet, so that an elf and I can tell a machine text from a checked one.

**Design / screens.** TBC — no design reviewed.

**Business rules.** FR-LNG-09; ENT-06 (machine-translated flag); NFR-03.

**Acceptance criteria.**
```gherkin
Scenario: machine-translated block on a printed sheet
  Given a block flagged as machine-translated
  When the sheet is printed
  Then the block carries a visible marker
  And the marker wording is TBC — no wording in the baseline

Scenario: human-translated, checked block
  Given a block not flagged as machine-translated
  Then it carries no machine marker

Scenario: machine translation unavailable
  TBC — DQ-19: whether machine translation is allowed, and what happens when the service is unreachable (NFR-03 forbids outbound calls)
```

**Out of scope.** The translation service itself ([DQ-19](../../requirements.md#dq-19)); checking (US-5.8).

**References.** FR-LNG-09, ENT-06, NFR-03, [DQ-19](../../requirements.md#dq-19), G-83; Depends on: US-5.8.

## US-5.10 — A language with no text prints a stated fallback · NOT READY (DQ-19)

**Background.** A station language with no stored or translated text must never print blank. The two sources disagree on the fallback: English (`R1-53`) or "Translation to come." (`SG-12`); one rule is to be chosen ([DQ-19](../../requirements.md#dq-19)). Source: FR-LNG-10, EC-20.

**Story.** As a hall responsible, I want a language with no text to print a stated fallback, so that an elf never receives a sheet or card with a blank where their language should be.

**Design / screens.** TBC — no design reviewed.

**Business rules.** FR-LNG-10; EC-20.

**Acceptance criteria.**
```gherkin
Scenario: language with no text
  Given a station language for which a card has no stored or translated text
  When the card is printed
  Then that language shows a stated fallback and is not blank

Scenario: which fallback
  TBC — DQ-19: English, or the text "Translation to come." (both occur in the sources)

Scenario: language with text
  Given a station language with a checked translation
  Then the fallback does not appear

Scenario: new language just arrived
  Given a language has just arrived and no translation exists yet
  When the card is printed
  Then the fallback shows for that language
```

**Out of scope.** Producing the translation (US-5.8, US-5.9).

**References.** FR-LNG-10, EC-20, [DQ-19](../../requirements.md#dq-19); Depends on: US-5.1.

## Dependencies from this epic's stories

| From | Relationship | To | Why |
|---|---|---|---|
| US-5.1 | is blocked by | E6 (language field, IN-11) | The language comes from the questionnaire answer |
| US-5.1 | is blocked by | E7 (placement) | Holders define the set |
| US-5.2 | is blocked by | US-5.1; E2 (card status, history) | Needs the set and ST-01 |
| US-5.3 | is blocked by | E7 (selection dialog) | The warning sits inside it |
| US-5.4 | is blocked by | US-5.2 | Names what US-5.2 moved |
| US-5.5 | is blocked by | US-5.2; E4 (confirm replacement) | Replaces the normal tick |
| US-5.6 | is blocked by | E7 (removal dialog) | Reacts to removal |
| US-5.7 | is blocked by | E4 (write a revision) | Applies when steps are saved |
| US-5.8 | is blocked by | US-5.7 | Checks a stored translation |
| US-5.9 | is blocked by | US-5.8 | Marker beside checked state |
| US-5.10 | relates to | E2 (print of the card), E9 (print of the sheet) | Prints at both |
| E9 sheets | is blocked by | US-5.1 | Sheet shows every station language (FR-SG-10) |

## Quality gate

| Story | Structure | INVEST | Value/telemetry | NFRs | Edge cases | Traceability | Scope | Consistency | Verdict |
|---|---|---|---|---|---|---|---|---|---|
| US-5.1 | pass | gap — source unsettled | gap — epic value TBC | pass — NFR-04 | pass | pass | pass | pass | NOT READY |
| US-5.2 | pass | pass | gap — epic value TBC | pass | pass | pass | pass | pass | READY, caveat |
| US-5.3 | pass | pass | gap — epic value TBC | pass — NFR-08 | pass | pass | pass | gap — wording TBC | READY, caveat |
| US-5.4 | pass | gap — not estimable | gap — epic value TBC | pass | gap — TBC cases | pass | pass | gap — G-08 | NOT READY |
| US-5.5 | pass | pass | gap — epic value TBC | pass — NFR-08 | pass | pass | pass | pass | READY, caveat |
| US-5.6 | pass | pass | gap — epic value TBC | pass | pass | pass | pass | pass | READY, caveat |
| US-5.7 | pass | pass | gap — epic value TBC | pass | gap — revision edit TBC | pass | pass | pass | READY |
| US-5.8 | pass | gap — checker unknown | gap — epic value TBC | pass | gap — TBC cases | pass | pass | pass | NOT READY |
| US-5.9 | pass | gap — service unknown | gap — epic value TBC | pass — NFR-03 | gap — TBC cases | pass | pass | pass | NOT READY |
| US-5.10 | pass | gap — rule unchosen | gap — epic value TBC | pass | pass | pass | pass | pass | NOT READY |

## Gaps found in this epic

- **G-81** — FR-LNG-08 says hazard text stays untranslated until a checker exists, but no entity or requirement marks which card steps are hazard text (ENT-05, ENT-06 hold none; FR-CARD-08 is "not enforceable as free text"). The rule cannot be tested as written.
- **G-82** — IN-11 and VAL-14 require the language to come from a list of language names, but no source holds the list, who maintains it or whether Elf People is consulted on it (`SAG-36` notes no list exists). E6 (questionnaire) and E5 both depend on it.
- **G-83** — A guide answer is held in one language (ENT-13, FR-SG-07) yet a printed sheet shows it in every station language (FR-SG-10, OUT-03), and the marker applies to guide sheets (FR-LNG-09). No entity stores a guide translation, its checker or its machine flag: ENT-06 is card text only. Owner of the answer in E9; the translation store and checker are unplaced.

## Coverage

| Requirement | Story |
|---|---|
| FR-LNG-01 | US-5.1 |
| FR-LNG-02 | US-5.2, US-5.4 |
| FR-LNG-03 | US-5.3 |
| FR-LNG-04 | US-5.5 |
| FR-LNG-05 | US-5.6 |
| FR-LNG-06 | US-5.7 |
| FR-LNG-07 | US-5.8 |
| FR-LNG-08 | US-5.8 |
| FR-LNG-09 | US-5.9 |
| FR-LNG-10 | US-5.10 |
| RULE-04 | US-5.1, US-5.6 |
| RULE-05 | US-5.2, US-5.3 |
| RULE-06 | US-5.2 |
| ENT-06 | US-5.7, US-5.8, US-5.9 |
| VAL-03 | US-5.7 |
| EC-04 | US-5.2 |
| EC-05 | US-5.6 |
| EC-20 | US-5.10 |
| G-08 | US-5.4 |
