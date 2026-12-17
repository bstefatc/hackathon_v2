# E8 — Anonymous near-miss notes

> **Status:** draft by Claude Code (requirements-to-stories skill), 16 December 2026. **Reviewed by the team.** Built only from [the baseline](../../requirements.md), a team-reviewed baseline adopted on 17 December 2026 ([`decisions.md` D-04](../decisions.md#d-04)). A proposal file: nothing in it is evidence, and no stakeholder has approved anything in it (AGENTS.md rules 2 and 5). How to read it, gaps G-01 to G-08 and cross-epic dependencies: [README](README.md).

**Epic status:** Draft · **Owner (PO):** TBC · **Capability:** CAP-06 · **Objectives:** OBJ-02 (supports OBJ-06)

**Epic statement.** In order to find out that a card nearly hurt someone or nearly caused wrong work, as North Pole Enterprises we want any person in the hall office to leave a note against a card without giving a name, a time or a shift, and the station's responsible role to read it only to fix the card, so that no elf gets hurt or works wrongly because a card stopped being true (OBJ-02) and nothing identifies who wrote what (OBJ-06).

**Background.** CAP-06 serves OBJ-02. The baseline's sources for "no name" are [`HAL-11`](../../knowledge/findings.csv#L12) and [`HAL-24`](../../knowledge/findings.csv#L96) (group round, where answers can echo); for who may read the text and why only month is stored, [`EIR-14`](../../knowledge/findings.csv#L125). Note text can point to a single elf at a small station (EC-17), which the Works Council would judge ([DQ-22](../../requirements.md#dq-22)).

**Business value (measurable).**
| Measure | Baseline | Target | How measured |
|---|---|---|---|
| Near-miss notes per hall and month (FR-RPT-04) | TBC — no baseline or target exists (no OKR; see README) | TBC — no baseline or target exists (no OKR; see README) | Count of stored notes by hall and month, per FR-NM-04 and E10 |

**Scope.** In: the note form, VAL-05 refusal, the stored record (card, month, text), who reads the text, the rule that counts leave only by hall and month. Out: the card record (E2); the report screen and small-cell suppression (E10, US-10.3 and US-10.5); login and the role matrix (E11); any per-station, bench or shift view (never built, NFR-04). Baseline §0 exclusions apply (incident review is out).

**Epic-level rules.** RULE-12; VAL-05; PERM-06; PERM-07; NFR-04; NFR-01 (the note is left in the hall office, not at the bench).

**Source of truth.** This tool owns the note (ENT-09: card, month, text). The note is entered by "anyone in the hall office" (IN-05). No core system holds it (NFR-02). Nothing is kept about the writer (NFR-04).

**Dependencies.** Upstream: E2 (a card must exist to be noted against); E11 (a role must open the form, see G-04). Downstream: E10 (note counts, FR-RPT-04). External: Works Council judgement on single-bench stations (EC-17, [DQ-22](../../requirements.md#dq-22)).

**NFRs considered.** Privacy NFR-04 and NFR-05 (no logging that points to the writer; log spec is E11). NFR-01 (hall office only). NFR-08 click count does not apply (not a floor action: the baseline names confirm, select and record as floor actions). Performance, accessibility and localisation: no value in the baseline.

**Open questions.** [DQ-02](../../requirements.md#dq-02) (who reads), [DQ-22](../../requirements.md#dq-22) (group size, EC-17); gaps G-04, G-71, G-72.

**Child stories.**
| ID | Title | Readiness |
|---|---|---|
| US-8.1 | Leave an unnamed note against a card | NOT READY (G-04) |
| US-8.2 | Store only card, month and text | READY, caveat (G-72) |
| US-8.3 | Station role reads the note text, only to fix the card | NOT READY ([DQ-02](../../requirements.md#dq-02)) |
| US-8.4 | Counts leave only by hall and month | READY, caveat ([DQ-22](../../requirements.md#dq-22)) |

## US-8.1 — Leave an unnamed note against a card · NOT READY (G-04)
**Background.** A near miss is told to nobody today; the note is the way in. The form has a text field only. Who can open the form is not settled: PERM-06 and ACT-06 say anyone in the hall office, but the seasonal-elf login opens only the questionnaire and FR-AUTH-01 opens nothing without a role (G-04). Source: FR-NM-01, IN-05, VAL-05.
**Story.** As a seasonal elf, I want to leave a note against a card without giving my name, so that the station's role can fix a card that nearly caused harm.
**Design / screens.** TBC — no design reviewed.
**Business rules.** FR-NM-01 text field only, no name, role or time input. VAL-05 text holding a time or a shift is refused. PERM-06 anyone in the hall office. NFR-04 nothing about the writer.
**Acceptance criteria.**
```gherkin
Scenario: happy path, a note is saved
  Given a card exists and the note form is open for it
  When the person types a note that holds no time and no shift and saves it
  Then one note is stored against that card
  And the person is not asked for a name, a role or a time

Scenario: the form has no identifying input
  Given the note form is open
  Then the only input is the text field
  And no name, role, shift or time field is shown

Scenario: text holding a time is refused
  Given the note form is open
  When the person saves text containing "14:00"
  Then the note is refused with a reason
  And the typed text stays in the field

Scenario: text holding a shift is refused
  Given the note form is open
  When the person saves text containing "night shift"
  Then the note is refused with a reason
  And the typed text stays in the field

Scenario: empty note
  Given the note form is open
  When the person saves with the text field empty
  Then TBC — the baseline states no rule for an empty note

Scenario: who may open the form
  Given a person who is in the hall office
  When they look for the note form
  Then TBC — G-04: no login role is stated for it

Scenario: leaving without saving
  Given the person has typed text
  When they leave the form without saving
  Then TBC — the baseline states no cancel behaviour
```
**Out of scope.** Reading the note (US-8.3); what is stored (US-8.2); choosing a login for the person (E11, G-04); wording of the refusal message (TBC — no message text in the baseline).
**References.** FR-NM-01; IN-05; VAL-05; PERM-06; ACT-06; G-04; G-71. Depends on: E2 (card record); E11 (a role that opens the form).

## US-8.2 — Store only card, month and text · READY, caveat (G-72)
**Background.** The note must not point to an elf, so the time of writing is cut down to the month before saving (RULE-12). Source: FR-NM-02, ENT-09.
**Story.** As the Works Council, I want a note stored with its card and month only, so that no shift, time of day or writer can be recovered from it.
**Design / screens.** N/A — data rule, no screen.
**Business rules.** RULE-12 month is the calendar month in which the note was left. ENT-09 card, month, text. NFR-04 no writer, shift or time stored.
**Acceptance criteria.**
1. AC1: The stored note has exactly card, month and text; the data model has no field for shift, time of day or writer.
2. AC2: A note left on 14 March at 10:02 is stored as March; the 14th and 10:02 are not stored anywhere, including in a technical log (NFR-05, E11).
3. AC3: The timestamp is cut to the month before the record is saved, not afterwards.
4. AC4: Two notes left in the same month on the same card are two records with no field to order them within the month.
5. AC5: TBC — G-72: whether the stored month carries a year, and how long a note is kept, are not stated.
**Out of scope.** The form (US-8.1); who reads the text (US-8.3); retention of notes (G-72).
**References.** FR-NM-02; RULE-12; ENT-09; NFR-04; EC-17; G-72. Depends on: US-8.1.

## US-8.3 — Station role reads the note text, only to fix the card · NOT READY (DQ-02)
**Background.** Only the station's responsible role reads a note's text, and only to fix the card. Nobody logs in as that role ([DQ-02](../../requirements.md#dq-02)), and the prototype shows notes to the hall responsible, the halls administrator and Santa, which the baseline marks Blocked. Source: FR-NM-03, PERM-07.
**Story.** As the station's responsible role, I want to read the notes against my station's cards, so that I can fix a card that nearly caused harm.
**Design / screens.** TBC — no design reviewed.
**Business rules.** FR-NM-03 other roles see no text. PERM-07 role only. ACT-05 the role is stored and shown as a role, never a named elf.
**Acceptance criteria.**
```gherkin
Scenario: happy path, the station's role reads its notes
  Given a station has notes against its cards
  When its responsible role opens the notes for a card
  Then the note text is shown
  And no writer, shift or time is shown

Scenario: other roles see no text
  Given a note exists against a card
  When Santa, the halls administrator, a hall responsible who is not the station's role, a technician or a seasonal elf looks for it
  Then no note text is shown
  # TBC — DQ-02: who counts as "the station's role" when nobody logs in as it; the prototype shows text to hall responsible, halls administrator and Santa

Scenario: station with no responsible role
  Given a station whose responsible role is "not assigned"
  When anyone looks for its notes
  Then TBC — DQ-01, DQ-02: nobody is named to read them

Scenario: the text is used to fix the card
  Given a note is open for reading
  Then TBC — the baseline gives no mark such as "read" or "handled", and no way to link a note to the revision it led to (G-72)
```
**Out of scope.** Writing the new revision (E4); counts (US-8.4); login mechanism for the role (E11, [DQ-02](../../requirements.md#dq-02), [DQ-24](../../requirements.md#dq-24)).
**References.** FR-NM-03; PERM-07; ACT-05; [DQ-01](../../requirements.md#dq-01); [DQ-02](../../requirements.md#dq-02); [DQ-36](../../requirements.md#dq-36); G-72. Depends on: US-8.2; E11 (role gating).

## US-8.4 — Counts leave only by hall and month · READY, caveat (DQ-22)
**Background.** Counts are the only thing that leaves the station role's own view. A hall-month with one note can point to one person (EC-17, EC-18). Source: FR-NM-04, FR-RPT-04.
**Story.** As the halls administrator, I want near-miss counts by hall and month only, so that I can see whether notes are being left without being able to see who or where at bench level.
**Design / screens.** TBC — no design reviewed.
**Business rules.** FR-NM-04 counts by hall and month only. NFR-04 no count per bench, shift or elf. PERM-12 report access (E10). VAL-05 and RULE-12 as stored.
**Acceptance criteria.**
1. AC1: The count shown for a hall and month equals the number of stored notes whose card belongs to a station in that hall and whose month is that month.
2. AC2: No export or screen outside the station role's own view shows notes per station, bench or shift.
3. AC3: No count carries a split by shift, time of day or writer, because none is stored (US-8.2).
4. AC4: A hall-month below the minimum group size is suppressed: TBC — [DQ-22](../../requirements.md#dq-22), no size is set (the rule itself is US-10.5).
5. AC5: A note on a one-bench or single-technician station is handled as EC-17 says: TBC — [DQ-22](../../requirements.md#dq-22), the Council judges.
**Out of scope.** The report screen and the figure's limit text (E10); the group-size value ([DQ-22](../../requirements.md#dq-22)).
**References.** FR-NM-04; FR-RPT-04; EC-17; EC-18; NFR-04; [DQ-22](../../requirements.md#dq-22); [`EIR-21`](../../knowledge/findings.csv#L170) as the baseline cites it for hall-and-month only. Depends on: US-8.2; E10 (US-10.3, US-10.5).

## Dependencies from this epic's stories
| From | Relationship | To | Why |
|---|---|---|---|
| US-8.1 | is blocked by | E2 | a note needs a card record |
| US-8.1 | is blocked by | E11 | a role must open the form (G-04) |
| US-8.3 | is blocked by | E11 | role gating for PERM-07 ([DQ-02](../../requirements.md#dq-02)) |
| US-8.2 | relates to | E11 | technical log must not hold the time (NFR-05) |
| US-8.4 | relates to | E10 | counts shown in US-10.3, suppressed in US-10.5 |
| US-8.3 | relates to | E4 | the role reads notes to fix the card |

## Quality gate
| Story | Structure | INVEST | Value/telemetry | NFRs | Edge cases | Traceability | Scope | Consistency | Verdict |
|---|---|---|---|---|---|---|---|---|---|
| US-8.1 | pass | gap — blocked by G-04 | gap — epic value TBC | pass — NFR-04 | gap — empty, cancel TBC | pass | pass | pass | NOT READY |
| US-8.2 | pass | pass | gap — epic value TBC | pass — NFR-04/05 | gap — year, retention | pass | pass | pass | READY, caveat |
| US-8.3 | pass | gap — role has no login | gap — epic value TBC | pass — PERM-07 | gap — no-role station | pass | pass | gap — prototype differs | NOT READY |
| US-8.4 | pass | pass | gap — epic value TBC | pass — NFR-04 | gap — EC-17 open | pass | pass | pass | READY, caveat |

## Gaps found in this epic
- **G-71** VAL-05 refuses "a time or a shift" with two examples only ("14:00", "night shift"); there is no list of forms (for example "2pm", "late shift", a date) and no rule for a note that names a person, though a free-text note can name one. [DQ-30](../../requirements.md#dq-30) covers this only for guide texts.
- **G-72** Nothing says how long a note is kept, whether it can be marked read or deleted, whether the stored month carries a year, or how a note is tied to the revision it led to. NFR-12 covers only email, postal address and preferred station.

## Coverage
| Requirement | Story |
|---|---|
| FR-NM-01 | US-8.1 |
| FR-NM-02 | US-8.2 |
| FR-NM-03 | US-8.3 |
| FR-NM-04 | US-8.4 |
| RULE-12 | US-8.2 |
| ENT-09 | US-8.2 |
| IN-05 | US-8.1 |
| VAL-05 | US-8.1 |
| PERM-06 | US-8.1 |
| PERM-07 | US-8.3 |
| EC-17 | US-8.4 (and US-8.2 reference) |
| G-04 | US-8.1 |
