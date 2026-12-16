# E8 — Access, privacy and go-live readiness

> **Status:** draft by Claude Code (requirements-to-stories skill), 15 December 2026. **Not reviewed by the team.** Split from one story pack into one file per epic on 15 December 2026. Built only from [`requirements.md`](../requirements.md), an unreviewed draft no team decision adopts. A proposal file: nothing in it is evidence, and no stakeholder has approved anything in it (AGENTS.md rules 2 and 5). How to read it, the cross-cutting constraints and gaps that span epics: [README](README.md).

**Epic status:** Draft · **Owner (PO):** TBC · **Capability:** CAP-09

**Epic statement.** In order to run the tool for real inside IT's and the Works Council's conditions, as North Pole Enterprises we want role-based access checked on the server, no read or activity log, and the written operating and Council records in place before go-live, so that IT can host it and the Council can let it run.

**Background.** The prototype has a "Working as" switch with no sign-in; it gates pages, not actions. Pip refuses shared role sign-ins ([`PIP-33`](../../knowledge/findings.csv?plain=1#L277)); Eira refuses any log of who read what ([`EIR-18`](../../knowledge/findings.csv?plain=1#L152)).

**Business value (measurable).**

| Measure | Baseline | Target | How measured |
|---|---|---|---|
| Go-live conditions met (NFR-10, NFR-11, NFR-12) | 0 of 3 | 3 of 3 | US-805 to US-807 records |

**Scope.** In: page and action access, no activity log, operating record, Council submission, pre-use checks. Out: the sign-in mechanism itself until ROQ-21 is answered.

**Epic-level rules.** INV-01, INV-05; PERM-01 to PERM-07; NFR-02, NFR-03.

**Source of truth.** TBC — where roles come from depends on ROQ-21.

**Dependencies.** External: IT (Pip), Works Council (Eira), Helga (ROQ-21, ROQ-27).

**Open questions.** ROQ-05, ROQ-21, ROQ-27; [SG-06](README.md).

**Child stories.** US-801 to US-807.

## US-801 — Open only the pages a role covers · READY, caveat (ROQ-21)
**Background.** Source: PERM-01, PERM-03, PERM-04 (`PROTO:canSee`).
**Story.** As Santa, I want each role to open only the pages it covers, so that the board changer sees requests, a hall responsible sees one hall and only I see the report.
**Acceptance criteria.**
```gherkin
Scenario Outline: Pages per role
  Given the role <role>
  Then it can open <pages>

  Examples:
    | role                | pages                                                         |
    | Santa               | every page                                                    |
    | board changer       | requests only; card codes are not links                       |
    | halls administrator | halls, stations, cards, workers, notes, guide, Cards queue    |
    | hall responsible    | its own hall and that hall's stations, cards and guide       |
```
**Out of scope.** Checking actions (US-802); sign-in (ROQ-21).
**References.** PERM-01, PERM-03, PERM-04. **Caveat:** ROQ-21; PERM-02 for the station responsible is unresolved.

## US-802 — Check every action against the role on the server · NOT READY (ROQ-21)
**Background.** The prototype has no action gating (agent read of L385, L562). Source: PERM-07.
**Story.** As IT, I want every action checked against the actor's role on the server, not only hidden pages, so that a role cannot change what it may not change.
**Acceptance criteria.**
```gherkin
Scenario: Edit posted by a role without PERM-02
  Given a role without PERM-02
  When it posts a card edit
  Then the request is refused
```
TBC — how the actor's role is known (ROQ-21: no shared role sign-ins, [`PIP-33`](../../knowledge/findings.csv?plain=1#L277); individual logins need IT, the Council and Helga).
**Out of scope.** —
**References.** PERM-07, PERM-02, ROQ-21.

## US-803 — Send a role away from pages it may not see · READY
**Background.** Source: PERM-06, EX-13.
**Story.** As a halls administrator, I want a page outside my role, or an unknown address, to send me somewhere useful, so that I am never left on a broken page.
**Acceptance criteria.**
```gherkin
Scenario: Page outside the role
  Given a role that may not see a page
  When that page's address opens
  Then the role's landing page shows

Scenario: Breadcrumb to a forbidden page
  Given a breadcrumb pointing to a page the role may not see
  Then it shows as plain text, not a link

Scenario: Unknown address
  Given an unknown hall, station, card or question in the address
  When it opens
  Then "Not found" shows with a link to halls
```
**Out of scope.** —
**References.** PERM-06, EX-13.

## US-804 — Keep no read or activity log · READY, caveat (ROQ-21)
**Background.** [`EIR-17`](../../knowledge/findings.csv?plain=1#L151), [`EIR-18`](../../knowledge/findings.csv?plain=1#L152), [`EIR-39`](../../knowledge/findings.csv?plain=1#L292). Source: NFR-03.
**Story.** As the Works Council, I want the tool to keep no read log, page analytics or per-user activity log, so that nobody can see who read or asked what.
**Acceptance criteria (rule-based).**
- AC1: No analytics script is loaded on any page.
- AC2: Server logs hold nothing that points to an elf.
- AC3: Log retention is written down.
- AC4: TBC — what IT's security log may keep (ROQ-21; [`PIP-16`](../../knowledge/findings.csv?plain=1#L150), [`PIP-28`](../../knowledge/findings.csv?plain=1#L251)).
**Out of scope.** —
**References.** NFR-03, INV-02, ROQ-21.

## US-805 — Write down who runs the tool · READY, caveat (ROQ-05, ROQ-27)
**Background.** Pip's one "no" is an app with no named owner ([`PIP-32`](../../knowledge/findings.csv?plain=1#L276)); Santa wants whole-year cost and a named owner ([`SAN-18`](../../knowledge/findings.csv?plain=1#L281)). Source: NFR-10. An enabler, not a software change.
**Story.** As IT, I want a written owner, host, patcher, January caretaker and 3 a.m. December contact before go-live, so that the tool is never left without someone answerable.
**Acceptance criteria (rule-based).**
- AC1: A document names each of: owner, host, patcher, January caretaker, 3 a.m. December contact.
- AC2: It is signed by IT and the content owner.
- AC3: TBC — whether the 1 December freeze sign-off and Helga's written view are also needed (ROQ-27).
**Out of scope.** —
**References.** NFR-10, NFR-02, ROQ-05, ROQ-27.

## US-806 — Give the Works Council the design in writing · READY
**Background.** [`EIR-04`](../../knowledge/findings.csv?plain=1#L80), [`EIR-07`](../../knowledge/findings.csv?plain=1#L83), [`EIR-13`](../../knowledge/findings.csv?plain=1#L124), [`EIR-20`](../../knowledge/findings.csv?plain=1#L158). Source: NFR-11. An enabler.
**Story.** As the Works Council, I want to receive the design in writing, outside the season, before the tool runs, so that we can set our conditions.
**Acceptance criteria (rule-based).**
- AC1: A dated record shows the Council received the design.
- AC2: The date is outside October–December (NFR-09).
**Out of scope.** The Council's answers (ROQ-12, ROQ-16, ROQ-17).
**References.** NFR-11, NFR-09.

## US-807 — Check what the prototype never tested · READY
**Background.** Source: NFR-12, prototype README "Not tested". An enabler.
**Story.** As the team, I want real printing, a screen reader, Safari and Firefox, touch devices and someone from NPE each checked once, so that the tool is known to work before use.
**Acceptance criteria (rule-based).**
- AC1: Each of the five checks is done once and recorded with its date and result.
- AC2: The real-paper check covers the NFR-04 sizes (US-205).
**Out of scope.** Fixing what the checks find.
**References.** NFR-12, NFR-04.

---

## Proposed dependency links

Proposed only; none is created anywhere. Links from other epics into this one are in those epics' files.

| Story | Link | Story | Reason |
|---|---|---|---|
| US-802 | is blocked by | US-801 | Actions are checked against the same role model. |

## Quality gate

Gate items: 1 structure, 2 INVEST, 3 value and measure, 4 NFRs, 5 edge and failure cases, 6 traceability, 7 scope, 8 internal consistency. Every story passes 1, 6 and 7; the epic fails 3 ([SG-01](README.md)).

| Story | Readiness | Gaps |
|---|---|---|
| US-801 | READY, caveat | ROQ-21 |
| US-802 | NOT READY | 5: mechanism TBC (ROQ-21) |
| US-803 | READY | — |
| US-804 | READY, caveat | AC4 TBC (ROQ-21) |
| US-805 | READY, caveat | AC3 TBC (ROQ-27) |
| US-806 | READY | — |
| US-807 | READY | — |

**Totals.** 7 stories: 3 READY, 3 READY with a caveat, 1 NOT READY.

## Story gaps (SG) found in this epic

None of its own; see the gaps that span epics in the [README](README.md).
