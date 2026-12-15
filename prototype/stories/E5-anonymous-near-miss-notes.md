# E5 — Anonymous near-miss notes

> **Status:** draft by Claude Code (requirements-to-stories skill), 15 December 2026. **Not reviewed by the team.** Split from one story pack into one file per epic on 15 December 2026. Built only from [`requirements.md`](../requirements.md), an unreviewed draft no team decision adopts. A proposal file: nothing in it is evidence, and no stakeholder has approved anything in it (AGENTS.md rules 2 and 5). How to read it, the cross-cutting constraints and gaps that span epics: [README](README.md).

**Epic status:** Draft · **Owner (PO):** TBC · **Capability:** CAP-06 · **Objective:** OBJ-05

**Epic statement.** In order to learn of near misses involving a card without pointing at any elf, as North Pole Enterprises we want anyone to leave an anonymous note under a card that only the station's responsible role reads, so that a card that nearly hurt someone gets fixed.

**Background.** Nobody has seen a near-miss form ([`HAL-24`](../../knowledge/findings.csv?plain=1#L96) group, [`BRA-15`](../../knowledge/findings.csv?plain=1#L114) group); near misses are not in the incident log ([`SAG-08`](../../knowledge/findings.csv?plain=1#L31)). Halvard caught a stale-card setup by ear and did not log it ([`HAL-11`](../../knowledge/findings.csv?plain=1#L12), one account).

**Business value (measurable).**

| Measure | Baseline | Target | How measured |
|---|---|---|---|
| Near-miss notes per hall and month | TBC — only 3 of 190 rows in the organisers' synthetic incident log record a near miss ([`DAT-11`](../../knowledge/findings.csv?plain=1#L308)); not NPE's records | TBC | US-701 notes columns |

**Scope.** In: leaving, validating, reading and handling notes. Out: any link to the incident log (INV-05); paper slips (ROQ-22).

**Epic-level rules.** INV-02, BR-14; WF-04 (open → dealt with, one way).

**Source of truth.** This tool. Notes keep card, month and text only.

**Dependencies.** Upstream: E2 (cards), E1 (responsible role). External: Works Council (ROQ-12), team and Eira (ROQ-22).

**Open questions.** ROQ-12, ROQ-13, ROQ-22.

**Child stories.** US-501 to US-505.

## US-501 — Leave an anonymous note under a card · READY, caveat (ROQ-22)
**Background.** Notes must not point at someone by shift and station ([`EIR-14`](../../knowledge/findings.csv?plain=1#L125)). Source: FR-NM-01.
**Story.** As any elf at the station, I want to leave a note under a card about a near miss, without my name, shift or time being kept, so that the card gets fixed and nobody is blamed.
**Business rules.** BR-14; INV-02.
**Acceptance criteria.**
```gherkin
Scenario: Valid note
  Given a valid note under a card
  When it is sent
  Then a row is stored with the card, the month as YYYY-MM and the text
  And "Note left. Thank you." shows
  And no author, time or shift is stored
```
**Out of scope.** Validation (US-502, US-503).
**References.** FR-NM-01, BR-14, INV-02, PERM-05. **Caveat:** ROQ-22 — with no screen at the station ([`HAL-10`](../../knowledge/findings.csv?plain=1#L11), [`MIR-18`](../../knowledge/findings.csv?plain=1#L153)), where an elf leaves the note is open; paper slips can identify people ([`EIR-43`](../../knowledge/findings.csv?plain=1#L320), [`EIR-44`](../../knowledge/findings.csv?plain=1#L321), [`MIR-33`](../../knowledge/findings.csv?plain=1#L269)).

## US-502 — Refuse a note that is too short · READY
**Background.** Source: FR-NM-02.
**Story.** As any elf at the station, I want to be asked for a few more words when my note is too short, without losing what I typed, so that the note says enough to act on.
**Acceptance criteria.**
```gherkin
Scenario: Too short
  Given the note "Hot"
  When it is sent
  Then "Describe briefly what happened (a few words at least)." shows
  And "Hot" stays in the box

Scenario: Length counted after trimming
  Given a note of 9 characters surrounded by spaces
  When it is sent
  Then it is refused
```
**Out of scope.** —
**References.** FR-NM-02.

## US-503 — Refuse a note that gives a time or a shift · READY, caveat (ROQ-13)
**Background.** [`EIR-14`](../../knowledge/findings.csv?plain=1#L125), [`EIR-21`](../../knowledge/findings.csv?plain=1#L170). Source: FR-NM-03.
**Story.** As any elf at the station, I want a note refused if it names a time or a shift, so that it cannot point back to me.
**Acceptance criteria.**
```gherkin
Scenario: Time and shift named
  Given the note "at 14:30 on the night shift the guard…"
  When it is sent
  Then "Do not give a time or a shift: the note must be anonymous." shows
  And the text stays in the box

Scenario Outline: Patterns refused
  Given a note containing <text>
  When it is sent
  Then it is refused

  Examples:
    | text           |
    | 14:30          |
    | 6.15           |
    | night shift    |
    | on my shift    |
    | yesterday      |
    | tonight        |
    | this morning   |
```
**Out of scope.** Names (ROQ-13).
**References.** FR-NM-03. **Caveat:** ROQ-13 (whether notes must also refuse names, as guide text does, and how bare names are caught, EX-09).

## US-504 — Read and handle a station's notes · READY, caveat (PERM-02)
**Background.** The README says only the station's role reads notes; the prototype does not enforce it. Source: FR-NM-04.
**Story.** As a station responsible, I want my station's notes listed open first and newest month first, with a "dealt with" action, so that I can act on each one.
**Acceptance criteria.**
```gherkin
Scenario: Order and handling
  Given Testing has 2 notes, one dealt with
  When its notes page opens
  Then the open note is first
  When the open note is marked dealt with
  Then it is greyed out
  And it cannot be marked open again

Scenario: No responsible role
  Given a station with no responsible role
  When its notes page opens
  Then a banner says "No responsible assigned. Nobody reads these notes."
```
**Out of scope.** Enforcing who may open the page (US-802).
**References.** FR-NM-04, WF-04, PERM-02, FR-REG-03. **Caveat:** PERM-02 unresolved (ROQ-21).

## US-505 — Decide whether notes are allowed at small stations · NOT READY (ROQ-12)
**Background.** At a station with one or two benches, card and month may point to one elf (EX-10; [`EIR-14`](../../knowledge/findings.csv?plain=1#L125), [`EIR-21`](../../knowledge/findings.csv?plain=1#L170), [`EIR-33`](../../knowledge/findings.csv?plain=1#L260)). Source: FR-NM-05.
**Story.** As any elf at a small station, I want the note to be offered only where it cannot point to me, so that leaving one is safe.
**Acceptance criteria.** TBC — to be written after the Works Council's answer (ROQ-12).
**Out of scope.** —
**References.** FR-NM-05, EX-10, ROQ-12.

---

## Proposed dependency links

Proposed only; none is created anywhere. Links from other epics into this one are in those epics' files.

| Story | Link | Story | Reason |
|---|---|---|---|
| US-504 | is blocked by | US-501 | Lists the notes US-501 stores. |
| US-503 | relates to | US-604 | Same shift and time patterns. |

## Quality gate

Gate items: 1 structure, 2 INVEST, 3 value and measure, 4 NFRs, 5 edge and failure cases, 6 traceability, 7 scope, 8 internal consistency. Every story passes 1, 6 and 7; the epic fails 3 ([SG-01](README.md)).

| Story | Readiness | Gaps |
|---|---|---|
| US-501 | READY, caveat | ROQ-22 (no floor screen) |
| US-502 | READY | — |
| US-503 | READY, caveat | ROQ-13 |
| US-504 | READY, caveat | 4: access not enforced until US-802 |
| US-505 | NOT READY | 5: no AC (ROQ-12) |

**Totals.** 5 stories: 1 READY, 3 READY with a caveat, 1 NOT READY.

## Story gaps (SG) found in this epic

None of its own; see the gaps that span epics in the [README](README.md).
