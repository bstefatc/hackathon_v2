# E9 — Station guide

> **Status:** draft by Claude Code (requirements-to-stories skill), 16 December 2026. **Reviewed by the team.** Built only from [the baseline](../../requirements.md), a team-reviewed baseline adopted on 17 December 2026 ([`decisions.md` D-04](../decisions.md#d-04)). A proposal file: nothing in it is evidence, and no stakeholder has approved anything in it (AGENTS.md rules 2 and 5). How to read it, gaps G-01 to G-08 and cross-epic dependencies: [README](README.md).

**Epic status:** Draft · **Owner (PO):** TBC · **Capability:** CAP-10 · **Objectives:** OBJ-05 (supports OBJ-06)

**Epic statement.** In order to stop the same newcomer questions reaching the veteran one by one, as North Pole Enterprises we want each station to have a printed guide that the hall responsible searches, feeds with new questions, answers once from the veteran and reprints, so that the same questions reach the veteran less often and in batches (OBJ-05).

**Background.** CAP-10 serves OBJ-05. The baseline's sources are [`HAL-03`](../../knowledge/findings.csv#L4), [`HAL-08`](../../knowledge/findings.csv#L9), [`HAL-19`](../../knowledge/findings.csv#L20), [`SAN-02`](../../knowledge/findings.csv#L88) and the `SG` requirements; [`MIR-12`](../../knowledge/findings.csv#L109) and [`BRA-14`](../../knowledge/findings.csv#L113) are group rounds, where answers can echo. The January review rests on [`BRA-24`](../../knowledge/findings.csv#L164) (one speaker, cost unknown) and the veteran's batching is not yet put to him ([DQ-20](../../requirements.md#dq-20)). The hall responsible, who does the typing, has no named NPE role ([DQ-04](../../requirements.md#dq-04)).

**Business value (measurable).**
| Measure | Baseline | Target | How measured |
|---|---|---|---|
| New questions and "already in the guide" presses per hall and month (RULE-10, FR-RPT-05) | TBC — no baseline or target exists (no OKR; see README) | TBC — no baseline or target exists (no OKR; see README) | Monthly counters ENT-15, shown in E10. Each figure carries its limit (FR-RPT-07): fewer questions can mean elves stopped asking |
| Guide sheets and open questions per hall (FR-RPT-06) | TBC — no baseline or target exists (no OKR; see README) | TBC — no baseline or target exists (no OKR; see README) | Counts of guide states in E10 |

**Scope.** In: one guide per station; search; "already in the binder"; recording a question; entering the veteran's answer with the read-back tick; the fixed "show it by hand" line; printing a sheet, its contents page and the whole guide; the shift batch; the January review and talk; who keeps guides. Out: station languages and translation rules (E5; the sheet only prints what E5 provides); the report screen (E10); station tiles' links and counts (E1, FR-ORG-05); creating and retiring stations (E1, G-05); login (E11). Baseline §0 exclusions apply (classroom course, veterans' succession).

**Epic-level rules.** RULE-10; RULE-11; RULE-15; RULE-16 (guide part); ST-03; VAL-11; VAL-12; VAL-13; PERM-11; NFR-01 (the guide is paper at the bench, the screen is in the hall office); NFR-04 (nothing about who asked, read or printed); NFR-09 (one page, gloves, arm's length).

**Source of truth.** This tool owns guide questions, answers, check dates, January talks and monthly counters (ENT-12 to ENT-15), entered by the hall responsible from the veteran's spoken answer (IN-08, IN-09). The printed binder at the station is the copy elves read. Languages come from E5 and E7, not from this epic.

**Dependencies.** Upstream: E1 (station and hall); E5 (languages of the sheet, FR-LNG-01); E11 (hall responsible login). Downstream: E10 (RULE-10 counters, sheet and open-question counts); E1 (station tile shows printed-sheet and open-question counts, FR-ORG-05). External: a named NPE role for the hall responsible ([DQ-04](../../requirements.md#dq-04)); the veteran's agreement to batching ([DQ-20](../../requirements.md#dq-20)); IT help for any machine translation ([DQ-19](../../requirements.md#dq-19)).

**NFRs considered.** Privacy NFR-04 (FR-SG-02: no asker, time, shift or bench field). NFR-09 print. NFR-01 paper at the bench. NFR-08 click count: record and answer are floor actions in the baseline's sense only if done at the station; they are done in the hall office, so no click limit is applied here, TBC. Not applicable: availability, scalability (no value in the baseline).

**Open questions.** [DQ-04](../../requirements.md#dq-04), [DQ-17](../../requirements.md#dq-17), [DQ-19](../../requirements.md#dq-19), [DQ-20](../../requirements.md#dq-20), [DQ-30](../../requirements.md#dq-30); gaps G-05, G-73, G-74, G-75, G-76.

**Child stories.**
| ID | Title | Readiness |
|---|---|---|
| US-9.1 | One guide per station, with no asker data | READY, caveat (G-05) |
| US-9.2 | Only the hall responsible keeps the hall's guides | READY, caveat ([DQ-04](../../requirements.md#dq-04)) |
| US-9.3 | Search a station's guide | READY, caveat (G-73) |
| US-9.4 | Point the newcomer to a printed sheet | READY, caveat ([DQ-04](../../requirements.md#dq-04)) |
| US-9.5 | Record a new question | NOT READY ([DQ-30](../../requirements.md#dq-30)) |
| US-9.6 | Enter the veteran's answer, with read-back tick | READY, caveat ([DQ-04](../../requirements.md#dq-04)) |
| US-9.7 | Print a sheet and the contents page | READY, caveat ([DQ-17](../../requirements.md#dq-17), [DQ-19](../../requirements.md#dq-19)) |
| US-9.8 | Print the whole guide | READY, caveat (G-74) |
| US-9.9 | Carry open questions to the veteran once per shift | NOT READY ([DQ-04](../../requirements.md#dq-04), [DQ-20](../../requirements.md#dq-20)) |
| US-9.10 | January review of every sheet | READY, caveat ([DQ-04](../../requirements.md#dq-04)) |
| US-9.11 | Record the January talk | NOT READY ([DQ-30](../../requirements.md#dq-30)) |

## US-9.1 — One guide per station, with no asker data · READY, caveat (G-05)
**Background.** Each station has exactly one guide, and a guide question holds only station, topic, question, answer in one language, the checking veteran's role and the check date. Source: FR-SG-01, FR-SG-02. Nothing in the baseline creates stations (G-05); the guide comes with the station.
**Story.** As the halls administrator, I want every station to have exactly one guide that holds no data about who asked, so that the guide can be kept without tracking any elf.
**Design / screens.** TBC — no design reviewed.
**Business rules.** FR-SG-01; FR-SG-02; ENT-12; ENT-13; NFR-04.
**Acceptance criteria.**
1. AC1: Creating a station creates its guide; a second guide for the same station cannot be created.
2. AC2: A guide question record holds station, topic, question text, answer (one language), checking veteran's role, check date and state (ST-03), and nothing else.
3. AC3: No asker, time, shift or bench field exists on a question or in any guide screen.
4. AC4: Deleting or retiring a station: TBC — G-05, no requirement says what happens to its guide.
**Out of scope.** Creating the station itself (E1, G-05); who keeps the guide (US-9.2).
**References.** FR-SG-01; FR-SG-02; ENT-12; ENT-13; NFR-04; G-05. Depends on: E1.

## US-9.2 — Only the hall responsible keeps the hall's guides · READY, caveat (DQ-04)
**Background.** Search, record, answer, print and review belong to the hall responsible for that hall. Santa and the halls administrator keep no guides; that "no" is inferred from their rights elsewhere (§13 assumption). Source: PERM-11.
**Story.** As the hall responsible, I want to keep my hall's station guides and no one else's, so that the guide stays with the role that carries the questions.
**Design / screens.** TBC — no design reviewed.
**Business rules.** PERM-11 own hall only; ACT-03 present on every shift in the season ([DQ-04](../../requirements.md#dq-04): no NPE role named).
**Acceptance criteria.**
1. AC1: A hall responsible can search, record, answer, print and review guides of stations in their own hall.
2. AC2: A hall responsible opening a guide of another hall is refused (the role's start page opens, FR-AUTH-03).
3. AC3: Assumption: Santa and the halls administrator have no guide controls (baseline §13).
4. AC4: A technician or a seasonal elf has no guide pages (E11 matrix).
5. AC5: The seasonal elf reads the guide on paper only; no guide screen exists at the bench (NFR-01).
**Out of scope.** The login mechanism (E11); who is the hall responsible on each shift ([DQ-04](../../requirements.md#dq-04)).
**References.** PERM-11; ACT-03; [DQ-04](../../requirements.md#dq-04); FR-AUTH-02; NFR-01. Depends on: E11.

## US-9.3 — Search a station's guide · READY, caveat (G-73)
**Background.** The newcomer asks the hall responsible, who searches before recording anything. Every typed word has to match. Source: FR-SG-03, FR-SG-04, RULE-11.
**Story.** As a hall responsible, I want to search a station's guide by words from the question or the answer, so that I answer from the binder when the answer is already there.
**Design / screens.** TBC — no design reviewed.
**Business rules.** RULE-11 a sheet matches when every typed word occurs in its question or answer. Assumption: case and punctuation are ignored (baseline §13).
**Acceptance criteria.**
```gherkin
Scenario: all words must match
  Given a guide holds a sheet with "spare cable" and another with only "cable"
  When the hall responsible searches "spare cable"
  Then only the sheet holding both words is listed

Scenario: another example from the baseline
  Given sheets exist, one holding "after" and "flashing" and one holding only "flashing"
  When the hall responsible searches "after flashing"
  Then only the sheet with both words is listed

Scenario: case and punctuation (assumption)
  Given a sheet holds "Spare Cable."
  When the hall responsible searches "spare cable"
  Then the sheet is listed

Scenario: no match
  Given no sheet matches the typed words
  When the search runs
  Then the screen says there is no match
  And the new-question form opens pre-filled with the search text

Scenario: empty search
  Given the search field is empty
  When the hall responsible searches
  Then TBC — the baseline states no rule for an empty search

Scenario: which sheets are searched
  Given the guide holds open, closed and printed questions
  When the hall responsible searches
  Then TBC — G-73: the baseline does not say whether open questions are searched

Scenario: another hall's guide
  Given the guide belongs to a station in another hall
  When the hall responsible searches
  Then the request is refused (US-9.2)
```
**Out of scope.** Recording the question (US-9.5); ranking or fuzzy matching (not in the baseline).
**References.** FR-SG-03; FR-SG-04; RULE-11; G-73. Depends on: US-9.1; US-9.2.

## US-9.4 — Point the newcomer to a printed sheet · READY, caveat (DQ-04)
**Background.** When the answer is already in the binder, one press shows which sheet to point to and counts it for the hall and month. Source: FR-SG-05, RULE-10, ENT-15.
**Story.** As a hall responsible, I want to press "already in the binder" on a printed question, so that I can point the newcomer to the right sheet and the hall's count of repeated questions rises.
**Design / screens.** TBC — no design reviewed.
**Business rules.** RULE-10 counter keyed by hall and calendar month of the action, +1 per press, never by station, shift or person. FR-SG-05.
**Acceptance criteria.**
```gherkin
Scenario: happy path
  Given a printed question exists at a station of the Electronics hall
  When the hall responsible presses "already in the binder"
  Then the sheet to point to is shown
  And the Electronics "already in the guide" count for the current month rises by one

Scenario: two presses in March
  Given Electronics has no presses in March
  When the hall responsible presses it twice in March
  Then the Electronics and March "already in the guide" count is 2

Scenario: question not yet printed
  Given a question is open or closed but not printed
  When the hall responsible looks for the "already in the binder" control
  Then TBC — the baseline says the control is on a printed question only; what is shown otherwise is not stated

Scenario: nothing about the newcomer is kept
  Given the press is recorded
  Then no station, shift, bench or person is stored with the count
```
**Out of scope.** Showing the counts (E10); the newcomer's own search of the binder (paper).
**References.** FR-SG-05; RULE-10; ENT-15; NFR-04; [DQ-04](../../requirements.md#dq-04). Depends on: US-9.3.

## US-9.5 — Record a new question · NOT READY (DQ-30)
**Background.** A question not in the guide is recorded as open and counts as new for the hall and month. VAL-12 refuses a question that is too short, names a time, shift or person, or repeats text already in the guide; the threshold and the way to spot a name are not defined ([DQ-30](../../requirements.md#dq-30)). Source: FR-SG-06, VAL-12, ST-03.
**Story.** As a hall responsible, I want to record a newcomer's question that the guide does not answer, so that it reaches the veteran and the guide grows.
**Design / screens.** TBC — no design reviewed.
**Business rules.** FR-SG-06; VAL-12; RULE-10 "new" +1 per recorded question; ST-03 (none → open).
**Acceptance criteria.**
```gherkin
Scenario: happy path
  Given a search found nothing and the form is pre-filled with the search text
  When the hall responsible records the question with a topic
  Then the question is stored as open
  And the hall's "new" count for the current month rises by one

Scenario: question holds a time
  Given the new-question form is open
  When the text holds a time such as "14:00" and the question is saved
  Then it is refused with its reason
  And the typed text stays

Scenario: question holds a shift
  When the text holds "night shift" and the question is saved
  Then it is refused with its reason
  And the typed text stays

Scenario: same text already in the guide
  Given the guide holds a question with the same text
  When the hall responsible saves it
  Then it is refused with its reason
  And the typed text stays

Scenario: question too short
  When the text is shorter than the minimum
  Then it is refused
  # TBC — DQ-30: no length threshold is defined

Scenario: question names a person
  When the text names a person
  Then it is refused
  # TBC — DQ-30: no method to detect a name when no names are stored

Scenario: refused question does not count
  Given a question was refused
  Then the "new" count is unchanged
```
**Out of scope.** The wording of the refusal reasons (TBC — no text in the baseline); answering (US-9.6).
**References.** FR-SG-06; FR-SG-04; VAL-12; RULE-10; ST-03; [DQ-30](../../requirements.md#dq-30); [DQ-04](../../requirements.md#dq-04); [`EIR-26`](../../knowledge/findings.csv#L214) as the baseline cites it for no asker data. Depends on: US-9.3.

## US-9.6 — Enter the veteran's answer, with read-back tick · READY, caveat (DQ-04)
**Background.** The veteran answers out loud and never types. The hall responsible enters the answer in one language, picks the veteran's role and ticks that it was read back and confirmed. A fixed line covers "this must be shown by hand". Changing a printed answer reopens it for reprint. Source: FR-SG-07, FR-SG-08, FR-SG-11, FR-SG-15, VAL-11, EC-19.
**Story.** As a hall responsible, I want to enter the veteran's answer after reading it back to him, so that the sheet holds what he said and can be printed.
**Design / screens.** TBC — no design reviewed.
**Business rules.** VAL-11 no save without the read-back tick. ST-03 open → closed; printed → closed on a changed answer. FR-SG-15 answers that depend on a board or workplace say "see the card at your workplace". FR-SG-08 fixed line.
**Acceptance criteria.**
```gherkin
Scenario: happy path
  Given an open question
  When the hall responsible enters the answer, picks the veteran's role, ticks the read-back and saves
  Then the question becomes closed
  And the check date is set to the day of saving

Scenario: no read-back tick
  When the hall responsible saves without the tick
  Then the save is refused
  And the typed answer stays

Scenario: veteran says it must be shown by hand
  Given an open question
  When the hall responsible presses the fixed-answer button
  Then the answer field holds exactly "A veteran shows this at the station. Call them."
  And the read-back tick is still required before saving

Scenario: answer depends on a board or workplace
  Given the answer form is open
  Then it tells the hall responsible to write "see the card at your workplace" and not to repeat the card

Scenario: changing a printed answer
  Given a printed question
  When the hall responsible changes its answer and saves
  Then the question returns to closed
  And it shows for reprint

Scenario: no veteran role picked
  When the hall responsible saves without a veteran's role
  Then TBC — the baseline lists the role as part of the save but does not state the refusal; the list of roles is G-75

Scenario: answer in more than one language
  When the hall responsible enters an answer
  Then it is entered in one language only (ENT-13); other languages come from E5
```
**Out of scope.** Translation of the answer (E5, [DQ-19](../../requirements.md#dq-19)); printing (US-9.7); the veteran's own access (none).
**References.** FR-SG-07; FR-SG-08; FR-SG-11; FR-SG-15; VAL-11; EC-19; ST-03; IN-08; ACT-07; G-75; [DQ-04](../../requirements.md#dq-04). Depends on: US-9.5.

## US-9.7 — Print a sheet and the contents page · READY, caveat (DQ-17, DQ-19)
**Background.** Printing a closed question prints its sheet and a new contents page, and the question becomes printed. A sheet holds question and answer in every station language plus the checking role and date, on one page. Source: FR-SG-09, FR-SG-10, RULE-16, OUT-03, NFR-09.
**Story.** As a hall responsible, I want to print a closed question as a one-page sheet with the contents page, so that the station's binder is up to date for every language read there.
**Design / screens.** TBC — no design reviewed.
**Business rules.** RULE-16 checking role and check date on every guide printout. FR-LNG-09 machine translations carry a visible marker (E5). EC-20 missing translation prints a stated fallback (E5, [DQ-19](../../requirements.md#dq-19)). NFR-09.
**Acceptance criteria.**
```gherkin
Scenario: happy path
  Given a closed question and a station with English and Polish readers
  When the hall responsible prints it
  Then the output has the sheet and a new contents page
  And the question becomes printed
  And the sheet shows question and answer in English and Polish, the checking role and the check date, on one page

Scenario: station with no holders
  Given a station whose languages are English only
  When the sheet is printed
  Then it shows English only

Scenario: language without text
  Given the station has a language with no stored or translated text
  When the sheet is printed
  Then it shows the stated fallback and not a blank
  # TBC — DQ-19: English or "Translation to come" is not chosen

Scenario: machine translation
  Given a block was machine translated
  When the sheet is printed
  Then the block carries a visible marker

Scenario: question not closed
  Given a question is open
  When the hall responsible looks for print
  Then TBC — the baseline says printing is of a closed question; what happens for an open one is not stated

Scenario: paper test
  Given a printed sheet
  Then it fits one page and is read by a gloved tester at arm's length (NFR-09, untested)
```
**Out of scope.** Which languages a station has (E5, E7, [DQ-17](../../requirements.md#dq-17)); translation and its checker (E5, [DQ-18](../../requirements.md#dq-18), [DQ-19](../../requirements.md#dq-19)); the whole-guide print (US-9.8).
**References.** FR-SG-09; FR-SG-10; RULE-16; OUT-03; NFR-09; FR-LNG-01; FR-LNG-09; EC-20; [DQ-17](../../requirements.md#dq-17); [DQ-19](../../requirements.md#dq-19); [DQ-04](../../requirements.md#dq-04). Depends on: US-9.6; E5.

## US-9.8 — Print the whole guide · READY, caveat (G-74)
**Background.** One action prints the contents page and every closed and printed sheet. Source: FR-SG-12, OUT-04. What the contents page lists and in what order is not stated (G-74).
**Story.** As a hall responsible, I want to print the whole guide at once, so that a new binder can be made in one step.
**Design / screens.** TBC — no design reviewed.
**Business rules.** FR-SG-12; OUT-04; NFR-09.
**Acceptance criteria.**
```gherkin
Scenario: happy path
  Given a guide with 3 closed and 4 printed questions and 2 open ones
  When the hall responsible prints the whole guide
  Then the output holds the contents page and 7 sheets
  And the 2 open questions are not printed

Scenario: guide with no closed or printed question
  When the hall responsible prints the whole guide
  Then TBC — the baseline states no empty-guide behaviour

Scenario: state after printing
  Given closed questions are in the whole-guide print
  Then TBC — whether they become printed is not stated (FR-SG-09 states it for one sheet only)

Scenario: contents page
  Then it lists TBC — G-74: contents and order are not defined
```
**Out of scope.** Single sheet print (US-9.7).
**References.** FR-SG-12; OUT-04; G-74; [DQ-04](../../requirements.md#dq-04). Depends on: US-9.7.

## US-9.9 — Carry open questions to the veteran once per shift · NOT READY (DQ-04, DQ-20)
**Background.** The hall responsible carries recorded questions to the veteran once per shift, or at once if the newcomer cannot work. The batching was not put to the veteran ([DQ-20](../../requirements.md#dq-20)). The baseline gives no form of the batch beyond "printable open-question list". Source: FR-SG-16, OUT-08 (Inferred).
**Story.** As a hall responsible, I want a printable list of a station's open questions, and a way to mark one as urgent, so that the veteran is interrupted once per shift unless a newcomer cannot work.
**Design / screens.** TBC — no design reviewed.
**Business rules.** FR-SG-16; OUT-08; FR-SG-02 no asker, time or shift on a question.
**Acceptance criteria.**
```gherkin
Scenario: printable shift batch
  Given a station has open questions
  When the hall responsible prints the open questions
  Then the list holds those questions and nothing about who asked

Scenario: at once path
  Given a newcomer cannot work without an answer
  When the hall responsible uses the "at once" path
  Then TBC — DQ-20: the form of the "at once" path is not defined

Scenario: no open questions
  Given a station has none
  When the hall responsible prints the batch
  Then TBC — no empty behaviour stated

Scenario: how "once per shift" is enforced
  Then TBC — DQ-04, DQ-20: nothing in the baseline times or limits the batch; the system only supplies the list
```
**Out of scope.** The veteran's answer (US-9.6); who the veteran is on a shift ([DQ-04](../../requirements.md#dq-04)).
**References.** FR-SG-16; OUT-08; [DQ-04](../../requirements.md#dq-04); [DQ-20](../../requirements.md#dq-20); [`HAL-42`](../../knowledge/findings.csv#L206). Depends on: US-9.5.

## US-9.10 — January review of every sheet · READY, caveat (DQ-04)
**Background.** In January the veteran and the hall responsible spend two days per station going through every closed and printed sheet. Each sheet is confirmed, corrected or removed. Source: FR-SG-13, FR-SG-17, ST-03, IN-09; [`BRA-24`](../../knowledge/findings.csv#L164) (one speaker, cost unknown).
**Story.** As a hall responsible, I want to go through every closed and printed sheet with the veteran and mark each confirmed, corrected or removed, so that the binder holds only sheets that are still true.
**Design / screens.** TBC — no design reviewed.
**Business rules.** ST-03. FR-SG-17 days between January and August, never October to December. FR-SG-13 removal needs a second press.
**Acceptance criteria.**
```gherkin
Scenario: happy path, confirmed
  Given the review is open and lists every closed and printed sheet
  When the hall responsible presses "confirmed" on a sheet
  Then the sheet keeps its state
  And its check date becomes the day of the press

Scenario: corrected
  When the hall responsible presses "corrected" on a sheet
  Then the answer opens for editing
  And on save the sheet's state is closed (US-9.6)

Scenario: removed needs a second press
  When the hall responsible presses "removed" once
  Then the sheet is not deleted
  When they press it a second time
  Then the sheet is deleted

Scenario: review started outside January to August
  Given today is in October, November or December
  When the hall responsible starts the review
  Then it cannot be started, or it is flagged
  # TBC — the baseline gives both options and does not pick one

Scenario: open questions
  Then they are not listed in the review (the list is closed and printed sheets)

Scenario: leaving the review part way
  Then TBC — the baseline states no rule for a half-finished review
```
**Out of scope.** The January talk (US-9.11); two-day scheduling and rostering ([DQ-36](../../requirements.md#dq-36), [DQ-13](../../requirements.md#dq-13), outside the tool); reprint (US-9.7, US-9.8).
**References.** FR-SG-13; FR-SG-17; ST-03; IN-09; W-05; [DQ-04](../../requirements.md#dq-04). Depends on: US-9.7.

## US-9.11 — Record the January talk · NOT READY (DQ-30)
**Background.** One talk per station and season records what changed, what was missing and what is no longer true. A season is labelled by the year it starts (Assumption in baseline §13). Text naming a time, shift or person is refused, but how a name is detected is not defined ([DQ-30](../../requirements.md#dq-30)). Source: FR-SG-14, RULE-15, VAL-13, ENT-14.
**Story.** As a hall responsible, I want to record one January talk per station and season, so that what the review learnt is kept for the next one.
**Design / screens.** TBC — no design reviewed.
**Business rules.** RULE-15 one talk per station and season. VAL-13 refusal of time, shift or person. ENT-14 station, season, three answers.
**Acceptance criteria.**
```gherkin
Scenario: happy path
  Given no talk exists for the station in the season
  When the hall responsible enters the three answers and saves
  Then one talk is stored for that station and season

Scenario: second talk for the same station and season
  Given a talk exists for the station and season
  When the hall responsible saves another
  Then it is refused

Scenario: text names a time or a shift
  When any answer holds a time or a shift
  Then the talk is refused with its reason
  And the typed text stays

Scenario: text names a person
  When any answer names a person
  Then the talk is refused
  # TBC — DQ-30: no method to detect a name

Scenario: missing answer
  When one of the three answers is empty
  Then TBC — the baseline does not say whether all three are required
```
**Out of scope.** The review itself (US-9.10).
**References.** FR-SG-14; RULE-15; VAL-13; ENT-14; IN-09; [DQ-30](../../requirements.md#dq-30). Depends on: US-9.1.

## Dependencies from this epic's stories
| From | Relationship | To | Why |
|---|---|---|---|
| US-9.1 | is blocked by | E1 | a guide belongs to a station |
| US-9.2 | is blocked by | E11 | hall responsible login and own-hall gating |
| US-9.7 | is blocked by | E5 | sheet languages and fallbacks |
| US-9.3 to US-9.6 | is blocked by | US-9.1, US-9.2 | each acts on one hall's guide |
| US-9.4, US-9.5 | relates to | E10 | RULE-10 counters feed FR-RPT-05 |
| US-9.7, US-9.8 | relates to | E1 | station tile shows printed-sheet and open-question counts (FR-ORG-05) |
| US-9.7 | relates to | E7 | languages come from placed elves |
| US-9.10 | relates to | E10 | sheet counts feed FR-RPT-06 |

## Quality gate
| Story | Structure | INVEST | Value/telemetry | NFRs | Edge cases | Traceability | Scope | Consistency | Verdict |
|---|---|---|---|---|---|---|---|---|---|
| US-9.1 | pass | pass | gap — epic value TBC | pass — NFR-04 | gap — G-05 retire | pass | pass | pass | READY, caveat |
| US-9.2 | pass | pass | gap — epic value TBC | pass — NFR-01 | pass | pass | pass | pass | READY, caveat |
| US-9.3 | pass | pass | gap — epic value TBC | pass | gap — empty search | pass | pass | pass | READY, caveat |
| US-9.4 | pass | pass | gap — epic value TBC | pass — NFR-04 | gap — unprinted state | pass | pass | pass | READY, caveat |
| US-9.5 | pass | gap — [DQ-30](../../requirements.md#dq-30) | gap — epic value TBC | pass — NFR-04 | gap — threshold, name | pass | pass | pass | NOT READY |
| US-9.6 | pass | pass | gap — epic value TBC | pass | gap — role refusal | pass | pass | pass | READY, caveat |
| US-9.7 | pass | pass | gap — epic value TBC | pass — NFR-09 | gap — fallback [DQ-19](../../requirements.md#dq-19) | pass | pass | pass | READY, caveat |
| US-9.8 | pass | pass | gap — epic value TBC | pass — NFR-09 | gap — empty guide | pass | pass | pass | READY, caveat |
| US-9.9 | pass | gap — [DQ-20](../../requirements.md#dq-20) | gap — epic value TBC | pass | gap — at-once form | pass | pass | pass | NOT READY |
| US-9.10 | pass | pass | gap — epic value TBC | pass | gap — refuse or flag | pass | pass | pass | READY, caveat |
| US-9.11 | pass | gap — [DQ-30](../../requirements.md#dq-30) | gap — epic value TBC | pass | gap — name detection | pass | pass | pass | NOT READY |

## Gaps found in this epic
- **G-73** RULE-11 says a sheet matches when every word is in its question or answer, but not which states are searched: an open question has no answer yet, and FR-SG-05 applies "already in the binder" to printed questions only.
- **G-74** What the contents page lists (closed, printed, topics, order) and whether a whole-guide print marks closed sheets as printed are not defined (FR-SG-09, FR-SG-12).
- **G-75** ENT-13 and FR-SG-07 say the hall responsible "picks the veteran's role", but no list of roles is given; the same applies to the "checking veteran role" on the sheet.
- **G-76** Merged into G-83 (defined in [E5](E5-station-languages-and-translation.md)): guide sheets print in every station language, but nothing stores the other languages.

## Coverage
| Requirement | Story |
|---|---|
| FR-SG-01 | US-9.1 |
| FR-SG-02 | US-9.1 |
| FR-SG-03 | US-9.3 |
| FR-SG-04 | US-9.3 |
| FR-SG-05 | US-9.4 |
| FR-SG-06 | US-9.5 |
| FR-SG-07 | US-9.6 |
| FR-SG-08 | US-9.6 |
| FR-SG-09 | US-9.7 |
| FR-SG-10 | US-9.7 |
| FR-SG-11 | US-9.6 |
| FR-SG-12 | US-9.8 |
| FR-SG-13 | US-9.10 |
| FR-SG-14 | US-9.11 |
| FR-SG-15 | US-9.6 |
| FR-SG-16 | US-9.9 |
| FR-SG-17 | US-9.10 |
| RULE-10 | US-9.4, US-9.5 |
| RULE-11 | US-9.3 |
| RULE-15 | US-9.11 |
| RULE-16 (guide part) | US-9.7 |
| ST-03 | US-9.5, US-9.6, US-9.7, US-9.10 |
| ENT-12, ENT-13 | US-9.1 |
| ENT-14 | US-9.11 |
| ENT-15 | US-9.4, US-9.5 |
| IN-08 | US-9.6 |
| IN-09 | US-9.10, US-9.11 |
| OUT-03 | US-9.7 |
| OUT-04 | US-9.8 |
| OUT-08 | US-9.9 |
| VAL-11 | US-9.6 |
| VAL-12 | US-9.5 |
| VAL-13 | US-9.11 |
| PERM-11 | US-9.2 |
| EC-19 | US-9.6 |
