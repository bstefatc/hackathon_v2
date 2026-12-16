# E6 — Station guide

> **Status:** draft by Claude Code (requirements-to-stories skill), 15 December 2026. **Not reviewed by the team.** Split from one story pack into one file per epic on 15 December 2026. Built only from [`requirements.md`](../requirements.md), an unreviewed draft no team decision adopts. A proposal file: nothing in it is evidence, and no stakeholder has approved anything in it (AGENTS.md rules 2 and 5). How to read it, the cross-cutting constraints and gaps that span epics: [README](README.md).

**Epic status:** Draft · **Owner (PO):** TBC · **Capability:** CAP-07 · **Objectives:** OBJ-03, OBJ-04

**Epic statement.** In order to answer a newcomer's repeat question from a station binder before it reaches the veteran, as North Pole Enterprises we want each station to keep a guide of questions with answers checked against a veteran, searchable in the hall office, printed as a binder in the station's languages and reviewed every January, so that a sheet can "cut the third time I'm asked, not the first" ([`HAL-36`](../../knowledge/findings.csv?plain=1#L159)).

**Background.** About 25 questions make about 70% of about 1,100 marks ([`HAL-03`](../../knowledge/findings.csv?plain=1#L4), one person, tally not seen). Exit-survey gaps include "which board revision is which" and "who to ask when the veteran is busy" ([`DAT-09`](../../knowledge/findings.csv?plain=1#L306), synthetic sample). Mira will not trust paper on anything that can hurt someone ([`MIR-20`](../../knowledge/findings.csv?plain=1#L166), one worker).

**Business value (measurable).**

| Measure | Baseline | Target | How measured |
|---|---|---|---|
| Repeat asks answered by a printed sheet, per hall and month | TBC | TBC | BR-16, US-702 |
| New questions recorded, per hall and month | TBC | TBC — fewer is "not yet success: newcomers may simply not dare to ask" (FR-RPT-02) | BR-16, US-702 |

**Scope.** In: binder content, answers, translations, search, new questions, printing, January review. Out: import from The Hollow ([`DAT-18`](../../knowledge/findings.csv?plain=1#L315)); answers copied from the onboarding course ([`DAT-14`](../../knowledge/findings.csv?plain=1#L311), [`DAT-15`](../../knowledge/findings.csv?plain=1#L312)); any record of who asked (INV-02).

**Features.**
- **F6.1 Binder content:** US-601 to US-605.
- **F6.2 Search and ask:** US-606 to US-608.
- **F6.3 Print:** US-609.
- **F6.4 January review:** US-610, US-611.

**Epic-level rules.** BR-15 to BR-19; INV-01, INV-02, INV-06; WF-03.

**Source of truth.** This tool owns questions, answers and translations; the veteran is the source of each answer, read back before saving.

**Dependencies.** Upstream: E1. Downstream: E7 (US-702). External: Eira and Bram (ROQ-15); Saga and Halvard (ROQ-07); Halvard and Mira (ROQ-28).

**Open questions.** ROQ-07, ROQ-13, ROQ-14, ROQ-15, ROQ-28; SG-03, SG-05.

**Child stories.** US-601 to US-611.

## US-601 — Keep each station's guide by topic · READY
**Background.** Source: FR-GUIDE-01, schema `guide_question`.
**Story.** As a hall responsible, I want each station's guide kept as questions under three fixed topics, each with its state and who checked it, so that the binder is organised the same way at every station.
**Business rules.** BR-15 (`open` ⇔ no answer; `closed` answered, not printed; `printed` in the binder); INV-06.
**Acceptance criteria (rule-based).**
- AC1: A question's topic is exactly one of "Places and materials", "How the work goes", "When something is wrong".
- AC2: A question in state `open` has no answer.
- AC3: A question in state `closed` or `printed` has an answer.
- AC4: Each question holds an English question, an optional English answer, a topic, a state, a checking role and a check date; no person's name (INV-01).
**Out of scope.** —
**References.** FR-GUIDE-01, BR-15, ENT-12.

## US-602 — Save a veteran's answer after reading it back · READY, caveat (SG-03)
**Background.** Halvard wants to sign off his own corrected text; rough notes stay private until he signs ([`HAL-55`](../../knowledge/findings.csv?plain=1#L265)). A confirmer who never stood at the station confirms a wrong answer ([`HAL-36`](../../knowledge/findings.csv?plain=1#L159), [`HAL-61`](../../knowledge/findings.csv?plain=1#L339)). Source: FR-GUIDE-05.
**Story.** As a station responsible, I want an answer saved only after I tick that I read it back to the veteran, so that what is printed is what the veteran said.
**Acceptance criteria.**
```gherkin
Scenario: Answer saved with the read-back tick
  Given an open question
  And an answer of at least 5 characters
  When the read-back tick is set and the answer is saved
  Then the state is "closed"
  And the checking role and today's date are stored

Scenario: No read-back tick
  Given an answer without the read-back tick
  When it is saved
  Then it is refused
  And the typed text is kept

Scenario: Default checking role
  Given a station with a responsible role
  When the answer form opens
  Then the checking role defaults to the station's responsible role

Scenario: Answer changed on a printed sheet
  Given a question in state "printed"
  When its answer is changed and saved
  Then a warning says the sheet must be reprinted
  And the state is "closed"
```
**Out of scope.** —
**References.** FR-GUIDE-05, INV-01, EX-12. **Caveat:** SG-03 — with no responsible role the source defaults to "setup technician", which is also the board changer's name (ACT-01).

## US-603 — Mark an answer as one the veteran shows at the station · READY, caveat (ROQ-28)
**Background.** A returner must never teach soldering ([`HAL-52`](../../knowledge/findings.csv?plain=1#L262)); Mira will not trust paper on anything that can hurt someone ([`MIR-20`](../../knowledge/findings.csv?plain=1#L166)). Source: FR-GUIDE-06, BR-19.
**Story.** As a station responsible, I want one press to set the fixed hands-on answer in every language, so that hazardous steps are shown in person, not read from paper.
**Acceptance criteria.**
```gherkin
Scenario: Fixed answer set
  Given an answer form
  When "The veteran shows this" is pressed
  Then the English answer reads "A veteran shows this at the station. Call them."
  And each translation is set to that text's translation
```
**Out of scope.** Deciding which topics are hazardous.
**References.** FR-GUIDE-06, BR-19. **Caveat:** ROQ-28 (what a card or guide answer may contain).

## US-604 — Refuse guide text that names a person, a shift or a time · READY, caveat (ROQ-13)
**Background.** No log of an individual's questions ([`EIR-26`](../../knowledge/findings.csv?plain=1#L214)). Source: FR-GUIDE-07.
**Story.** As a station responsible, I want a question, answer, translation or review note refused if it names a person, a shift or a time, so that the binder cannot point at any elf.
**Business rules.** The shift and time patterns of US-503, plus "newcomer", "new elf", "veteran" or "elf" followed by a capitalised word.
**Acceptance criteria.**
```gherkin
Scenario: Name after a trigger word
  Given the text "Ask veteran Halvard"
  When it is saved
  Then it is refused with "Remove the name, shift or time…"
  And the text is kept

Scenario: Applies to every guide text field
  Given a question, an answer, a translation or a review note containing "on the night shift"
  When it is saved
  Then it is refused
```
**Out of scope.** Catching a bare name with no trigger word (EX-09).
**References.** FR-GUIDE-07, INV-01, INV-02, EX-09. **Caveat:** ROQ-13 (pattern-based; "Ask Halvard" passes).

## US-605 — Keep a corrected translation apart from the machine one · READY, caveat (ROQ-07)
**Background.** Saga wants a translation read by someone who reads the language and knows the station ([`SAG-36`](../../knowledge/findings.csv?plain=1#L169)); nobody checks translated safety text today ([`HAL-58`](../../knowledge/findings.csv?plain=1#L328)). Source: FR-GUIDE-09.
**Story.** As a station responsible, I want a hand-corrected translation kept apart from the machine translation, and stored only when it differs, so that the printed sheet can say which kind each translation is.
**Acceptance criteria.**
```gherkin
Scenario: Untouched field follows the machine translation
  Given a translation field that has not been edited by hand
  When the English answer is typed
  Then that field follows the machine translation

Scenario: Edited field stops following
  Given a translation field edited by hand
  When the English answer changes
  Then that field does not change

Scenario: Unchanged translation not stored
  Given a translation equal to the machine translation
  When the answer is saved
  Then no stored translation is written for that language
```
**Out of scope.** Who may correct a translation (ROQ-07).
**References.** FR-GUIDE-09, BR-11, ENT-13, ROQ-07.

## US-606 — Search a station's guide · READY
**Background.** Source: FR-GUIDE-02.
**Story.** As a hall responsible, I want to search a station's guide while a newcomer waits, so that I can find a sheet that already answers the question.
**Acceptance criteria.**
```gherkin
Scenario: Every word must match
  Given the search "cable"
  When it runs
  Then only questions whose question or answer contains "cable", in any stored language, case ignored, show

Scenario: No match
  Given words that match no question
  When the search runs
  Then "Not in the binder. Write the new question down below." shows
  And the search text is copied into an empty new-question field
```
**Out of scope.** Recording the question (US-608).
**References.** FR-GUIDE-02.

## US-607 — Count a repeat question answered by a sheet · READY
**Background.** Source: FR-GUIDE-03, BR-16.
**Story.** As a hall responsible, I want opening a printed sheet from the search to count as a repeat ask for the hall and month, so that the report shows how often the binder answered a question.
**Acceptance criteria.**
```gherkin
Scenario: Repeat ask counted
  Given Electronics has 9 repeat asks in December
  When "Already in the binder: show the sheet" is pressed
  Then Electronics has 10 repeat asks in December
  And nothing about who asked or when in the day is stored
```
**Out of scope.** —
**References.** FR-GUIDE-03, BR-16, INV-02, INV-03.

## US-608 — Record a new question · NOT READY (ROQ-14, SG-05)
**Background.** The prototype stores a question recorded only in Polish or Ukrainian as the English, which breaks INV-06. Source: FR-GUIDE-04.
**Story.** As a hall responsible, I want to record a question that is not in the binder, in any one language, so that a veteran can answer it.
**Business rules.** BR-16 (new ask +1 for the hall and month); WF-03 (recorded as `open`).
**Acceptance criteria.**
```gherkin
Scenario: Nothing filled
  Given no language field is filled
  Then submit is disabled

Scenario: Too short
  Given a filled language with fewer than 8 characters
  When it is submitted
  Then it is refused

Scenario: Duplicate
  Given a question equal, case ignored, to one already at the station
  When it is submitted
  Then "This question is already in the binder. Find it with the search." shows

Scenario: Recorded in English
  Given a new question in English
  When it is submitted
  Then it is stored as "open" with that English text
  And the hall's new asks for the month go up by 1

Scenario: Recorded in another language only
  Given a new question in Polish only
  When it is submitted
  Then TBC — who writes the English source (ROQ-14); storing the Polish as English breaks INV-06
```
**Out of scope.** —
**References.** FR-GUIDE-04, BR-16, INV-06, FR-GUIDE-07, ROQ-14.

## US-609 — Print a sheet or the whole binder · READY, caveat (ROQ-07)
**Background.** Saga wants the language named on the sheet and the dated original beside it ([`SAG-36`](../../knowledge/findings.csv?plain=1#L169)). Source: FR-GUIDE-08.
**Story.** As a hall responsible, I want to print one sheet or the whole binder, with a contents page by topic and each sheet in every station language, so that the binder at the station is complete and says how each translation was made.
**Business rules.** Printing sets the printed questions to `printed` (WF-03).
**Acceptance criteria.**
```gherkin
Scenario: Sheet layout
  Given a closed question at a station with languages en and pl
  When its sheet is printed
  Then it starts a new page with station · topic and the English question
  And for Polish it shows the question and answer labelled "(Polish, corrected translation)" or "(Polish, machine translation)"
  And the footer reads "Checked by: <role>, <date>. Printed <date time>."
  And the question's state is "printed"

Scenario: Translation missing
  Given a station language with no translation of the sheet
  When the sheet is printed
  Then that language shows "Translation to come."

Scenario: Whole binder
  Given a station with closed or printed questions
  When "Print the whole binder" is pressed
  Then a contents page by topic is printed, followed by every closed or printed sheet

Scenario: Nothing to print
  Given a station with no question "closed" or "printed"
  Then "Print the whole binder" is disabled
```
**Out of scope.** —
**References.** FR-GUIDE-08, BR-11, FR-GUIDE-05. **Caveat:** ROQ-07 (whether a machine translation may reach the floor at all).

## US-610 — Record the January review talk · READY, caveat (ROQ-15)
**Background.** Veterans' time January–August could be rostered ([`BRA-24`](../../knowledge/findings.csv?plain=1#L164)); even 20–30 minutes of rostered off-season time triggers scheduling consultation ([`EIR-37`](../../knowledge/findings.csv?plain=1#L290)). Source: FR-GUIDE-10 (first half).
**Story.** As a hall responsible, I want to record, once a season per station, what the veteran said has changed, is missing or is wrong, so that the binder is corrected before the next season.
**Business rules.** BR-17 (season = calendar year, minus 1 before September); BR-18 (one talk per station and season; a new save replaces it); INV-02 (veteran not named).
**Acceptance criteria.**
```gherkin
Scenario: Talk saved
  Given at least one of "changed", "missing" or "wrong" is filled
  When the talk is saved
  Then it is stored for the station and season

Scenario: Empty talk
  Given none of the three fields is filled
  When the talk is saved
  Then it is refused

Scenario: Second save in the same season
  Given a talk already saved for Soldering in season 2026
  When another talk is saved for Soldering in season 2026
  Then it replaces the first

Scenario: Privacy check
  Given a field naming a person, a shift or a time
  When the talk is saved
  Then it is refused as in US-604
```
**Out of scope.** Scheduling the veteran's time.
**References.** FR-GUIDE-10, BR-17, BR-18, ROQ-15.

## US-611 — Confirm, correct or remove each sheet in the January review · READY
**Background.** Source: FR-GUIDE-10 (second half). Split from US-610 to keep both Small.
**Story.** As a hall responsible, I want to confirm, correct or remove each sheet during the January review, so that every sheet in the binder has been looked at this season.
**Acceptance criteria.**
```gherkin
Scenario: Confirmed
  Given a printed sheet
  When "Confirmed" is pressed
  Then its check date is today
  And its state does not change

Scenario: Corrected
  Given a printed sheet
  When its answer is corrected and saved
  Then it behaves as in US-602 (reprint warning, state "closed")

Scenario: Remove needs a second press
  Given a sheet
  When "Remove" is pressed
  Then "Remove for good" is offered
  When "Remove for good" is pressed
  Then the question is deleted
```
**Out of scope.** —
**References.** FR-GUIDE-10, WF-03. Depends on US-610, US-602.

---

## Proposed dependency links

Proposed only; none is created anywhere. Links from other epics into this one are in those epics' files.

| Story | Link | Story | Reason |
|---|---|---|---|
| US-602, US-608, US-610 | are blocked by | US-604 | Every guide text passes the privacy check. |
| US-609 | is blocked by | US-602 | Only closed questions print. |
| US-611 | is blocked by | US-610, US-602 | Review actions follow the talk and reuse the answer form. |

## Quality gate

Gate items: 1 structure, 2 INVEST, 3 value and measure, 4 NFRs, 5 edge and failure cases, 6 traceability, 7 scope, 8 internal consistency. Every story passes 1, 6 and 7; the epic fails 3 ([SG-01](README.md)).

| Story | Readiness | Gaps |
|---|---|---|
| US-601 | READY | — |
| US-602 | READY, caveat | 8: SG-03 |
| US-603 | READY, caveat | ROQ-28 |
| US-604 | READY, caveat | 5: bare names pass (EX-09, ROQ-13) |
| US-605 | READY, caveat | ROQ-07 |
| US-606 | READY | — |
| US-607 | READY | — |
| US-608 | NOT READY | 8: breaks INV-06 (SG-05, ROQ-14) |
| US-609 | READY, caveat | ROQ-07 |
| US-610 | READY, caveat | ROQ-15 |
| US-611 | READY | — |

**Totals.** 11 stories: 4 READY, 6 READY with a caveat, 1 NOT READY.

## Story gaps (SG) found in this epic

| ID | Gap | Stories | Linked ROQ | Who answers |
|---|---|---|---|---|
| SG-03 | "Setup technician" names the board changer (ACT-01, "sees only requests") and is also the default checking role for guide answers (FR-GUIDE-05). | US-602 | ROQ-01 | Team |
| SG-05 | FR-GUIDE-04 stores a non-English question as the English source, which breaks INV-06. | US-608 | ROQ-14 | Team |
