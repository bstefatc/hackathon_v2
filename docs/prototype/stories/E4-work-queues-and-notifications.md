# E4 — Work queues and notifications

> **Status:** draft by Claude Code (requirements-to-stories skill), 15 December 2026. **Not reviewed by the team.** Split from one story pack into one file per epic on 15 December 2026. Built only from [`requirements.md`](../requirements.md), an unreviewed draft no team decision adopts. A proposal file: nothing in it is evidence, and no stakeholder has approved anything in it (AGENTS.md rules 2 and 5). How to read it, the cross-cutting constraints and gaps that span epics: [README](README.md).

**Epic status:** Draft · **Owner (PO):** TBC · **Capability:** CAP-04 · **Objective:** OBJ-02

**Epic statement.** In order that nobody has to stumble on a wrong card to learn it is wrong ([`BRA-20`](../../knowledge/findings.csv?plain=1#L156)), as North Pole Enterprises we want factory-wide queues of cards waiting for an update or a reprint, and the station's responsible role told when a request touches their station, so that waiting work is seen and someone is told.

**Business value (measurable).**

| Measure | Baseline | Target | How measured |
|---|---|---|---|
| Cards not `current` | TBC | TBC | "Cards (n)" count (US-402) |

**Scope.** In: the two queues, the navigation counts, a notice to the station responsible. Out: anything on the floor (NFR-01).

**Epic-level rules.** BR-01, BR-03, BR-06.

**Source of truth.** Derived from card statuses and requests (E2, E3).

**Dependencies.** Upstream: E2, E3. External: IT for a notice channel (seasonal mailboxes unknown, [`PIP-08`](../../knowledge/findings.csv?plain=1#L74), [`PIP-15`](../../knowledge/findings.csv?plain=1#L149)); Quality may want notice too (ROQ-04).

**Open questions.** ROQ-04, ROQ-11.

**Child stories.** US-401 to US-403.

## US-401 — See the two card queues · READY
**Background.** Bram learns a card was wrong when an elf does it the wrong way round ([`BRA-20`](../../knowledge/findings.csv?plain=1#L156)). Source: FR-Q-01.
**Story.** As a halls administrator, I want two factory-wide lists, cards to update and paper cards to print and hang, so that I can see what work waits and whose it is.
**Acceptance criteria.**
```gherkin
Scenario: Rows in both lists
  Given cards in "needs_update" and cards in "needs_replacement"
  When the Cards queue opens
  Then "update the digital card" lists the "needs_update" cards
  And "print and hang the paper card" lists the "needs_replacement" cards
  And each row shows the card (as a link), board, hall › station, responsible role and revision

Scenario: Station with no responsible role
  Given a queued card at a station with no responsible role
  Then its row shows "not assigned"

Scenario: Empty lists
  Given no card is "needs_update" and none is "needs_replacement"
  When the Cards queue opens
  Then "Every digital card matches its board." shows
  And "No paper card is waiting to be replaced." shows
```
**Out of scope.** —
**References.** FR-Q-01, BR-01, FR-REG-03.

## US-402 — See waiting counts in the navigation · READY
**Background.** Source: FR-Q-02.
**Story.** As a halls administrator, I want the navigation to show how many cards and requests are waiting, so that I notice work from any page.
**Acceptance criteria.**
```gherkin
Scenario: Counts shown
  Given 6 cards not "current" and 4 open requests
  Then the tabs read "Cards (6)" and "Requests (4)"

Scenario: Zero hidden
  Given 0 open requests
  Then the tab reads "Requests" with no count
```
**Out of scope.** —
**References.** FR-Q-02, BR-03, BR-06.

## US-403 — Tell the station responsible about a new request · NOT READY (ROQ-11)
**Background.** An owner must be told of revisions ([`HAL-29`](../../knowledge/findings.csv?plain=1#L101) group, [`HAL-42`](../../knowledge/findings.csv?plain=1#L206)). The prototype shows bells only. There are no screens or phones on the floor ([`HAL-10`](../../knowledge/findings.csv?plain=1#L11), [`MIR-18`](../../knowledge/findings.csv?plain=1#L153)). Source: FR-Q-03.
**Story.** As a station responsible, I want to be told when a request stops a card at my station, so that I can update it the same day.
**Acceptance criteria.** TBC — to be written once the channel is chosen (ROQ-11). Must carry INV-02 and NFR-03: no record of who read the notice.
**Out of scope.** Telling Quality (ROQ-04).
**References.** FR-Q-03, NFR-08, ROQ-11, ROQ-04. Depends on US-302.

---

## Proposed dependency links

Proposed only; none is created anywhere. Links from other epics into this one are in those epics' files.

| Story | Link | Story | Reason |
|---|---|---|---|
| US-401, US-402 | are blocked by | US-302 | Queues count flagged cards. |
| US-403 | is blocked by | US-302 | The notice is triggered by a request. |

## Quality gate

Gate items: 1 structure, 2 INVEST, 3 value and measure, 4 NFRs, 5 edge and failure cases, 6 traceability, 7 scope, 8 internal consistency. Every story passes 1, 6 and 7; the epic fails 3 ([SG-01](README.md)).

| Story | Readiness | Gaps |
|---|---|---|
| US-401 | READY | — |
| US-402 | READY | — |
| US-403 | NOT READY | 5: no AC (ROQ-11); 4: must not log reads (NFR-03) |

**Totals.** 3 stories: 2 READY, 0 READY with a caveat, 1 NOT READY.

## Story gaps (SG) found in this epic

None of its own; see the gaps that span epics in the [README](README.md).
