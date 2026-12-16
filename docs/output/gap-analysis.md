# Gap analysis: Station Cards prototype vs Bench Guide v3.2

> **Status.** Written by an AI agent (Claude), acting as business analyst and QA, on 15 December 2026. Not reviewed by the team. Findings come from browser sessions ([workflows.md](workflows.md)) traced to requirements ([requirements-coverage.md](requirements-coverage.md)). Recommendations are proposals for the team, not decisions; none is endorsed by a stakeholder.

## Priority scale

| Priority | Meaning |
| --- | --- |
| **P1 Critical** | Undermines the pilot's safety promise or a stated Council/privacy condition. Fix before any demo that claims problem 1 is solved. |
| **P2 High** | A core promised capability is missing or contradicts the statement. Needed for the end-to-end demo. |
| **P3 Medium** | Data integrity, consistency or scope issue that will mislead users or reviewers. |
| **P4 Low** | Usability or cosmetic defect. |

Type: **Missing** (not built) · **Defect** (built, behaves wrongly) · **Contradiction** (built against the statement) · **Rule gap** (business rule undefined in the statement) · **Unverifiable**.

## Summary

| Priority | Count | IDs |
| --- | ---: | --- |
| P1 Critical | 4 | GAP-01, GAP-02, GAP-03, GAP-06 |
| P2 High | 9 | GAP-04, GAP-05, GAP-07, GAP-09, GAP-10, GAP-11, GAP-13, GAP-21, GAP-22 |
| P3 Medium | 8 | GAP-08, GAP-12, GAP-15, GAP-18, GAP-19, GAP-20, GAP-23, GAP-25 |
| P4 Low | 4 | GAP-14, GAP-16, GAP-17, GAP-24 |

```mermaid
quadrantChart
    title Gaps by impact and estimated effort
    x-axis Low effort --> High effort
    y-axis Low impact --> High impact
    quadrant-1 Plan carefully
    quadrant-2 Do first
    quadrant-3 Quick wins
    quadrant-4 Defer
    GAP-01 Interim skippable: [0.2, 0.95]
    GAP-02 Notes excluded and leak names: [0.15, 0.9]
    GAP-03 No station-run check: [0.35, 0.92]
    GAP-06 No login or roles: [0.75, 0.85]
    GAP-04 Card content: [0.3, 0.75]
    GAP-05 History loses text: [0.35, 0.7]
    GAP-07 Stop Card rules: [0.4, 0.72]
    GAP-09 Walk and Change strip: [0.6, 0.7]
    GAP-10 Report metrics: [0.55, 0.65]
    GAP-11 English only: [0.25, 0.6]
    GAP-13 Pull and handover: [0.6, 0.68]
    GAP-08 Duplicate requests: [0.2, 0.45]
    GAP-15 Form loses input: [0.1, 0.3]
```

## P1 Critical

### GAP-01 · Interim (Stop) card can be skipped on a hazardous station
- **Type:** Defect. **Requirements:** BR-17, BR-28; BS L88, L100, L108, L162.
- **Observed:** On K-139 (Ремонт плат, hazardous, out of date after R-3, no interim up) the card was edited and saved without the interim step. The red "Повісити тимчасову зараз" warning disappeared, the card moved to "Замініть паперову", and after the replace tick it became "Чинна". History shows no interim entry.
- **Why it matters:** The statement's safety promise is that a safety station never carries a wrong card between "revision seen" and re-verification. The prototype lets the warning vanish as soon as someone saves text, before any paper changes.
- **Recommendation:** On hazardous stations, block **Зберегти редакцію** (or at least **Підтвердити заміну**) until the interim/Stop Card is confirmed; keep the red flag until then.

### GAP-02 · Near-miss notes are built although the statement excludes them, and the anonymity filter leaks names
- **Type:** Contradiction + Defect. **Requirements:** BR-53, BR-47; BS L145, L181.
- **Observed:** Every card has a near-miss form, stations link to notes, and the report counts them. The filter refused "О 14:30…" (Ukrainian time) but **saved** "Night shift: Mira put the reject in the wrong box at 2pm". The notes page says only the station role can see it, but there is no access control.
- **Why it matters:** Eira said per-station notes can identify a worker (BS L181). v3.2 removed the feature for that reason. A free-text field cannot guarantee "roles only".
- **Recommendation:** Remove near-miss notes from the v3.2 demo (or hide them behind a flag), and drop the note columns from the report. If the team wants to keep them, that is a decision to record in `decisions.md` and take to the Council. A regex filter should not be shown as a privacy safeguard.

### GAP-03 · No station-run verification before a card becomes current
- **Type:** Missing. **Requirements:** BR-06, BR-07, BR-51; BS L86, L97, L150.
- **Observed:** The path to "Чинна" is: save text → print (optional) → tick "нова висить". Nothing records that a technician ran the station on the new revision. The only station-check tick is in the periodic review, which does not gate status.
- **Why it matters:** "I run the station before I trust the card" is the definition of *current* in the statement, and a launch precondition.
- **Recommendation:** Add a "Verified at the station" step between "new revision" and "current" (a new status, e.g. *awaiting verification*). Record the verifier's **role** and date, and print both on the card (see GAP-04). Leave the exact check text as a placeholder until technicians and Quality agree it (open question Q-03).

### GAP-06 · No login, roles or permissions
- **Type:** Missing. **Requirements:** BR-04, BR-24, BR-46; BS L105, L144.
- **Observed:** Any user can raise requests, edit cards, confirm interims, confirm replacements and read "role-only" notes.
- **Why it matters:** Two v3.2 rules depend on role: the **shift lead pulls**, and **only a technician** puts a new revision up at safety stations. Pip's personal-login condition comes before real elves.
- **Recommendation:** For the demo, add a simple role switcher (technician / shift lead / Quality) that enforces who may do what. Show it clearly as a stand-in for IT logins. Real authentication stays out of scope until IT agrees it (BS L144).

## P2 High

### GAP-04 · Printed card lacks the required content
- **Type:** Missing. **Requirements:** BR-10 to BR-13; BS L99.
- **Observed:** Print = title, "K-014 · EL-01 · Паяння · Редакція 2", steps, printed date, "replace and discard old card". Missing: large revision code, last-verified date, verifier role, safety wording, role to call, blame-free "stop and call" line, glove-readable pre-switch-on checks.
- **Recommendation:** Extend the print template: a large `<station> · Rev <code>` header, "Verified <date> · by <role>", a fixed safety/role-to-call block, and the blame-free line. Agree with the team whether revisions are letters (Rev C) or numbers.

### GAP-05 · History keeps events, not revisions, and no actor role
- **Type:** Defect/Missing. **Requirements:** BR-34, BR-52; BS L93, L111, L158.
- **Observed:** After K-021 revision 2 was saved, the revision 1 steps no longer existed in stored state. History rows hold time, revision number, event and request, but no role.
- **Why it matters:** Problem 4 (preserve know-how) relies on "every verified revision stays in the app". Mrs. Claus's ownership questions ("who writes, who reads") need roles in the record.
- **Recommendation:** Store each revision's full content as an immutable record, with a "view revision n" link in history. Add the actor **role** (never a name) to each event.

### GAP-07 · Stop Card rules and wording differ; no station classification
- **Type:** Contradiction + Missing. **Requirements:** BR-22, BR-23, BR-50; BS L102, L149.
- **Observed:** The hazard flag is fixed seed data on six stations. There is no "unclassified" status and so no blocked-until-classified behaviour. Interim text is Ukrainian and different ("Не вгадуй… Спитай: <station role>"), not *"This station is not checked right now. Do not start it. Call the shift lead."*
- **Recommendation:** Add station classification (safety / plain / **unclassified**), editable by the technician + Quality roles. Treat unclassified like safety (Stop Card). Use the statement's exact Stop Card wording, in English.

### GAP-09 · No First-Hour Walk and no Change strip
- **Type:** Missing. **Requirements:** BR-16, BR-26, BR-29 to BR-32; BS L92, L106, L109.
- **Why it matters:** These are the only pilot deliverables for problem 3 (returners) and the reference for the lead's handover check.
- **Recommendation:** Generate both from **verified** revisions at hall level: Change strip = cards whose revision changed since a season start date; Walk = ordered stations with their current card titles and the role to find. Print only; log nothing about any elf.

### GAP-10 · Report does not produce the v3.2 metrics or privacy floor
- **Type:** Missing/Defect. **Requirements:** BR-37 to BR-40, BR-43, BR-44; BS L117–L127.
- **Observed:** Hall × month counts with cells of 1 and 2 shown; days request→paper as a **mean**; no S2 coverage, no verified-history share, no session hours, no weekly snapshots.
- **Recommendation:** Add S2 (verified current / Stop Card / unchecked per hall, by week, with a baseline snapshot), the median days revision seen → verified, and verified-history share. Suppress cells under 5 and units with one technician or shift (the team's proposed floor). Add a "freeze weekly snapshot" action.

### GAP-11 · Language: English-only print vs three languages
- **Type:** Contradiction. **Requirements:** BR-35; BS L23.
- **Observed:** Ukrainian UI and default; UK/EN/PL steps; the English print still has Ukrainian header/footer.
- **Recommendation:** For the v3.2 demo, print English only and label the other languages "not checked, do not print" (or remove them), until a reader who knows the language and the station exists. Translate the print template.

### GAP-13 · No pull, put-back, unrecovered spares or shift handover
- **Type:** Missing. **Requirements:** BR-15, BR-16, BR-24 to BR-26; BS L87, L104–L106.
- **Observed:** Replacement is one tick for all positions. The Positions screen shows what to swap but there is no pull action, no reason, no per-copy recovery and no shift/night view.
- **Recommendation:** Add a "Pull card" action (lead role) that moves the card to *needs re-verify* with a short reason. Track replacement per position, with "copy not recovered" as an allowed outcome. Add a printable handover list (stale cards + Change strip) per shift.

### GAP-21 · No card creation, Draft status or bench session capture
- **Type:** Missing. **Requirements:** BR-05, BR-44; BS L85, L96, L127.
- **Recommendation:** Add "New card" (Draft) for a station and board; record session duration at **hall level only** (no per-technician totals) to feed the hours metric.

### GAP-22 · No tally intake
- **Type:** Missing. **Requirements:** BR-20, BR-41; BS L54, L101.
- **Recommendation:** Out of scope for the app until Halvard's tally is sorted (a launch precondition). For the demo, at most show a "source: tally item" tag on a step. Do not build per-elf or per-technician counts.

## P3 Medium

### GAP-08 · A second request on the same board is accepted and resets progress
- **Type:** Defect / Rule gap. **Requirements:** BR-14.
- **Observed:** R-5 on EL-01 was accepted while R-1 (EL-01) was open. R-1 dropped from "Тимчасові 2/2 · Оновлено 2/3 · Папір 1/3" to "1/2 · 0/3 · 0/3"; K-015 (revision 2 waiting for paper) returned to "Потрібне оновлення".
- **Recommendation:** Warn on an open request for the same board and offer to append to it, or define how two revisions in flight are handled (rule for the team).

### GAP-12 · Scope: six halls instead of one Electronics hall
- **Type:** Contradiction. **Requirements:** BR-02; BS L8, L14.
- **Recommendation:** Keep only Electronics in the v3.2 demo data, or label the other halls as "not in pilot". A factory-wide report invites hall comparison, which the statement wants to avoid (BS L118).

### GAP-15 · Edit form throws away typed text on a validation error
- **Type:** Defect (usability). **Observed:** After the step-count error, all three text areas showed the stored text again; the user's edits were lost.
- **Recommendation:** Re-render with the submitted values.

### GAP-18 · Periodic review is outside v3.2, and an overdue card stays "current" and printable
- **Type:** Rule gap. **Observed:** K-136 (review due 2026-11-25) showed "Чинна" with print enabled. The 6-month interval is the demo's guess.
- **Recommendation:** Decide whether periodic review belongs in v3.2 at all. If yes, define whether overdue on a safety station means Stop Card.

### GAP-19 · No Hollow (wiki) link or rule-based flags
- **Type:** Missing. **Requirements:** BR-08, BR-09; BS L98.
- **Recommendation:** Optional link field per card plus read-only flags (placeholder / no live owner / other version) computed from the sample wiki data. Never write back.

### GAP-20 · Stations with no owner: live hazardous card and broken text
- **Type:** Defect / Rule gap. **Requirements:** BR-52.
- **Observed:** Токарний верстат (hazardous, "Відповідального не призначено") shows K-146 "Чинна", printable and editable. The note form reads as a broken sentence: "Читає лише ніхто: відповідального не призначено, щоб виправити картку." The interim card falls back to "Спитай: керівник зміни".
- **Recommendation:** Decide whether a safety station with no owner role is "unchecked" (Stop Card). Fix the sentence.

### GAP-23 · Change trigger is board-level and anonymous
- **Type:** Contradiction in detail. **Requirements:** BR-14; BS L100.
- **Observed:** Requests are raised centrally per board, flag every station using that board, and record no requester role.
- **Recommendation:** Add "Revision seen" on the card page (technician role), which can still raise the board-level request. Store the requester's role.

### GAP-25 · Things not verifiable in this session
- **Type:** Unverifiable. Real printing on hall stock; multi-user use on one PC; screen reader and keyboard-only use; browsers other than Chromium; the "board has no cards" validation (unreachable with seed data).
- **Recommendation:** One paper print test on the hall printer before the demo; one keyboard-only pass.

## P4 Low

| ID | Finding | Recommendation |
| --- | --- | --- |
| GAP-14 | Editing a current card without a request records no reason (K-100). | Ask for a one-line reason on ad-hoc revisions. |
| GAP-16 | A new revision with no text change is accepted (K-139, K-100). | Refuse, or point the user to "Переглянуто, без змін". |
| GAP-17 | Replacement can be confirmed without ever printing the new revision. | Warn if no print happened for this revision (a tick still records the physical act). |
| GAP-24 | Breadcrumb station name links to the hall, not the station; `favicon.ico` returns 404. | Point the link to `#/station/:id/cards`; add a favicon. |

## Business rules the statement leaves open

| # | Question | Why it blocks | Who could answer (per BS) |
| --- | --- | --- | --- |
| Q-01 | Who files a "revision seen" / change request, and from where: the card, a board list, or both? | Shapes GAP-23 and permissions. | Team; Halvard, Bram |
| Q-02 | When two changes to one board overlap, does the second restart verification or queue behind the first? | GAP-08. | Team |
| Q-03 | What exactly is the station-run check, and what does the app record (role, date, revision)? | GAP-03; launch precondition. | Technicians and Quality |
| Q-04 | Revision code format: `Rev C` letters or numbers? Per card or per station? | GAP-04. | Team; Halvard |
| Q-05 | Which stations are safety stations, and who may change the classification? | GAP-07; launch precondition. | Santa, Bram, technicians and Quality |
| Q-06 | Is periodic review in v3.2? If so, does overdue on a safety station mean Stop Card? | GAP-18. | Team |
| Q-07 | Are near-miss notes out (as v3.2 says) or does the team revive them for Council review? | GAP-02. | Team, then Council |
| Q-08 | What does a safety station with no owner role show: Stop Card, or live card with a warning? | GAP-20. | Team |
| Q-09 | Season baseline date for the Change strip ("since last season")? | GAP-09. | Team; Bram |
| Q-10 | Week boundaries and freeze time for weekly snapshots; is the floor of 5 adopted? | GAP-10. | Team, then Council |
| Q-11 | Is the demo one hall (v3.2) or six (prototype)? | GAP-12. | Team |
| Q-12 | Language of the demo UI and print: English (v3.2) or Ukrainian/trilingual (prototype)? | GAP-11. | Team |

## Recommended resolution order

1. **Align scope with v3.2 (no code risk, high clarity):** decide Q-07, Q-11, Q-12; remove or flag near-miss notes, other halls and unchecked languages (GAP-02, GAP-12, GAP-11).
2. **Close the safety loop:** enforce the Stop Card on safety stations (GAP-01), add the station-run verification status (GAP-03), the role switcher (GAP-06) and classification with exact wording (GAP-07).
3. **Make the card honest on paper:** print template content (GAP-04) and immutable revisions with roles (GAP-05).
4. **Deliver the floor paper:** Change strip, First-Hour Walk, pull and handover list (GAP-09, GAP-13).
5. **Measure:** S2 coverage, median days, history share, suppression and weekly snapshots (GAP-10).
6. **Tidy:** GAP-08, GAP-15, GAP-14, GAP-16, GAP-17, GAP-20, GAP-24; run the paper and accessibility checks (GAP-25).
