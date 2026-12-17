# Requirements coverage: Bench Guide v3.2 vs the Station Cards prototype

> **Status.** Written by an AI agent (Claude), acting as business analyst and QA, on 15 December 2026. Reviewed by the team. Requirements are taken from [`business-statement.md`](../business-statement.md) (Bench Guide v3.2, itself reviewed by the team); evidence comes from browser sessions recorded in [workflows.md](workflows.md). Gap IDs (`GAP-nn`) are in [gap-analysis.md](gap-analysis.md).

## Method

1. Each testable statement in the business statement became one requirement `BR-nn`, cited by line (`BS Lnn`). Quotes from stakeholders were not turned into requirements unless the statement adopts them as the design. Year 2 options and "left out on purpose" items were kept, because they say what the pilot must **not** do.
2. Each requirement was checked against the prototype in the browser (Playwright, Chromium). Where the UI could not show something (stored fields, print layout), stored state and print-media rendering were inspected and are marked so.
3. Classification:

| Class | Meaning |
| --- | --- |
| **Fully Covered** | Observed working as the statement describes. |
| **Partially Covered** | Something exists, but part is missing, optional where it should be enforced, or different in detail. |
| **Not Covered** | No screen, control, field or behaviour for it. |
| **Contradictory** | The prototype does the opposite, or something the statement rules out. |
| **Not Verifiable** | A process, organisational decision or physical act outside the app, or a feature that cannot be exercised with the data provided. |

Evidence tags as in workflows.md: **[O]** observed, **[S]** simulated (a tick records a physical act), **[I]** inferred from text/source, **[M]** missing.

> **Note on a second requirements set.** [`prototype/priority_1/business_requirements.md`](../prototype/priority_1/business_requirements.md) lists 36 requirements checked against the *10 December* pack, not against v3.2. It was not used as the baseline here, because the brief named `business-statement.md`. The two sets disagree in places (for example near-miss notes, which the 10 December pack included and v3.2 excludes).

## Summary

| Class | Count | Share |
| --- | ---: | ---: |
| Fully Covered | 8 | 15% |
| Partially Covered | 15 | 27% |
| Not Covered | 18 | 33% |
| Contradictory | 4 | 7% |
| Not Verifiable | 10 | 18% |
| **Total** | **55** | 100% |

Of the 45 requirements that could be checked in the app, 8 (18%) are fully covered.

### By business problem

| Problem (BS) | Promise | Coverage | Why |
| --- | --- | --- | --- |
| 1. Wrong or stale bench cards (L27–L41) | SOLVE | **Partial** | Out-of-date flagging, print block, interim card, replacement tracking and history exist. Missing: station-run verification, enforced Stop Card, pull/put-back rules, role-gated actions, verifier/date on the card. |
| 2. Repeat interruptions (L43–L54) | REDUCE and MEASURE | **Not covered** | No tally, no tally-to-step path, no S1 measure. |
| 3. Moved returners starting over (L56–L66) | REDUCE | **Not covered** | No First-Hour Walk, no Change strip. The welcome itself is spoken by design. |
| 4. Retiring know-how (L68–L75) | PRESERVE | **Partial** | Event history exists, but old revision text is overwritten and no bench-session or draft capture exists. |

## Traceability matrix

### A. Scope and platform

| ID | Requirement (BS ref) | Status | Evidence | Gap |
| --- | --- | --- | --- | --- |
| BR-01 | One app, no AI (L6, L79, L183) | **Fully Covered** | [O] Single page; rule-based behaviour only; no external calls apart from `favicon.ico` (404). | — |
| BR-02 | Serves **one Electronics hall** (L8, L14) | **Contradictory** | [O] Six halls (Electronics, Woodcraft, Textiles, Books & Games, Assembly & Wrapping, Repair & Refurbish) with factory-wide requests and report. | GAP-12 |
| BR-03 | Runs on one hall-office PC with the existing printer; synthetic data (L79, L146) | **Fully Covered** | [O] Runs locally; state in `localStorage`; footer "Прототип. Усі дані вигадані." Printing uses the browser's print dialog [I]. | — |
| BR-04 | Technicians and leads use the app; newcomers get paper only (L79) | **Partially Covered** | [O] No newcomer screens. But there are no user roles at all, and the near-miss form invites "anyone" on any card. | GAP-06 |

### B. Card creation and verification

| ID | Requirement (BS ref) | Status | Evidence | Gap |
| --- | --- | --- | --- | --- |
| BR-05 | Bench card session (technician + note-taker) produces a **Draft** card (L85, L96) | **Not Covered** | [M] No "new card" action; no Draft status (states are current / needs_update / replace_paper only). | GAP-21 |
| BR-06 | A card counts as **current only once a technician has run the station** (L86, L97, L150) | **Not Covered** | [O] Save revision → "Замініть паперову" → tick "нова висить" → "Чинна". Nothing asks whether the station was run. The only station check is the periodic review tick (WF-07). | GAP-03 |
| BR-07 | Exact verification check agreed with technicians and Quality (L97) | **Not Verifiable** | Organisational decision. | GAP-03 |
| BR-08 | Wiki edit date never makes a card current (L97) | **Not Verifiable** | [O] No wiki link exists, so the rule cannot be exercised. | GAP-19 |
| BR-09 | Read-only Hollow source; technician links a page by hand; fixed rules flag placeholder / no live owner / other version (L98) | **Not Covered** | [M] No link field, no flags. | GAP-19 |

### C. What the card carries

| ID | Requirement (BS ref) | Status | Evidence | Gap |
| --- | --- | --- | --- | --- |
| BR-10 | Large revision code on every card, e.g. `ST-07 · Rev C` (L99) | **Partially Covered** | [O] Print shows "K-014 · EL-01 · Паяння · Редакція 2" in the normal body size. Revision is numeric; no station code. | GAP-04 |
| BR-11 | Card shows **last-verified date** (L99) | **Not Covered** | [O] Screen shows "Перегляд до <date>" (next review); print shows "Надруковано <date>". Neither is a verified date. | GAP-04 |
| BR-12 | Card shows the **verifier's role** (L99) | **Not Covered** | [O] Neither card nor print shows who verified. Role appears only as the station's "Відповідає". | GAP-04 |
| BR-13 | Card carries steps, pre-switch-on checks readable with gloves on, exact safety wording, role to call, blame-free "stop and call" line (L99) | **Partially Covered** | [O] Steps only. Some seed steps end "Не збігається — клич відповідального". K-115 "Перевірка перед увімкненням" is a separate card. No safety-wording block, no role-to-call line on the normal print. | GAP-04 |

### D. Revision seen, Stop Card, withdrawal

| ID | Requirement (BS ref) | Status | Evidence | Gap |
| --- | --- | --- | --- | --- |
| BR-14 | Technician marks **"revision seen"** at the bench; live card becomes superseded (L87, L100) | **Partially Covered** | [O] A board-level change request on the **Запити** tab flags every card for that board as "Потрібне оновлення" and blocks printing. No per-card "revision seen" action; requester and role not recorded. | GAP-23 |
| BR-15 | Lead pulls a wrong card → needs re-verify (L87) | **Partially Covered** | [O] Any card can be edited without a request (K-100), giving a new revision awaiting paper. No "pull" action, no reason, no "needs re-verify" state. | GAP-13, GAP-14 |
| BR-16 | Superseded card and Change strip go on the lead's handover list until re-verified (L100) | **Partially Covered** | [O] **Картки** tab lists cards to update / replace / review; Positions shows what to swap per position. No Change strip, no shift handover list. | GAP-09, GAP-13 |
| BR-17 | Safety station shows a **Stop Card** while re-verifying (L88, L100) | **Partially Covered** | [O] Hazardous stations get a red "Повісити тимчасову зараз" prompt and a printable interim card. **The step can be skipped**: K-139 went to "Чинна" with no interim recorded. | GAP-01 |
| BR-18 | Plain station stays open while its card is re-verified (L89, L108) | **Fully Covered** | [O] K-116 (Прошивання, not hazardous): no interim prompt; only printing of the stale card is blocked. | — |
| BR-19 | Reprints from hall stock the same day (L100) | **Partially Covered** | [O] Print enabled immediately after a revision is saved. [I] Paper output not tested. | GAP-25 |
| BR-20 | Sorted tally's routine questions become card steps; tally stays hall-level (L54, L101) | **Not Covered** | [M] No tally. | GAP-22 |
| BR-21 | Soldering skill stays at the bench; no card says "joint should be shiny" (L101) | **Not Verifiable** | Content rule; no content check exists, and seed text is invented. | — |
| BR-22 | **Unclassified** stations stay blocked until technicians and Quality classify them (L102, L149) | **Not Covered** | [O] The hazard flag is fixed seed data on six stations; there is no "unclassified" state and no way to classify. | GAP-07 |
| BR-23 | Stop Card wording: *"This station is not checked right now. Do not start it. Call the shift lead."* (L102) | **Contradictory** | [O] Interim card reads (Ukrainian) "ТИМЧАСОВА КАРТКА … Стара інструкція більше не чинна. Не вгадуй. Не вмикай і не продовжуй сам. Спитай: <station role>". Different text and language; calls the station role, not the shift lead. | GAP-07 |
| BR-24 | **Shift lead pulls**; at safety stations **only a technician** puts a new revision up (L105) | **Not Covered** | [O] No roles; any user edits, confirms interim and confirms replacement. | GAP-06, GAP-13 |
| BR-25 | If the hook is free the new revision goes up at once; spares still out logged **unrecovered** (L105) | **Not Covered** | [M] Replacement is one tick for all positions; no per-copy tracking. | GAP-13 |
| BR-26 | Handover: lead checks cards against the Change strip and swaps stale ones (L106) | **Partially Covered** | [O] Positions screen lists per position what to replace or hang. No Change strip, no shift or night view. | GAP-09, GAP-13 |
| BR-27 | Pilot stop rules: a wrong card at a safety station; veterans pulled in weeks Bram cannot spare; an elf hurt (L107, L161–L164) | **Not Verifiable** | Governance rules outside the app. | — |
| BR-28 | October without a free verifier: unverified safety station stays stopped (L108) | **Partially Covered** | [O] Interim panel stays until a new revision is saved, but the interim is optional (BR-17). | GAP-01 |

### E. Arrival paper (returners, first-timers, late starters)

| ID | Requirement (BS ref) | Status | Evidence | Gap |
| --- | --- | --- | --- | --- |
| BR-29 | **First-Hour Walk** printed from verified revisions (L92, L109) | **Not Covered** | [M] | GAP-09 |
| BR-30 | **Change strip**: what changed in this hall since last season, never about one elf (L92, L109) | **Not Covered** | [M] | GAP-09 |
| BR-31 | Every arrival, including ~900 late starters, gets both on paper; optional; nothing logged (L109) | **Not Covered** | [M] | GAP-09 |
| BR-32 | Plain orientation, never "what you should already know" (L109) | **Not Verifiable** | No walk content exists to check. | GAP-09 |
| BR-33 | Spoken returner welcome; nothing written down; never changes placement (L110) | **Not Verifiable** | Spoken process. [O] The app keeps no elf records, which is consistent. | — |

### F. History and know-how

| ID | Requirement (BS ref) | Status | Evidence | Gap |
| --- | --- | --- | --- | --- |
| BR-34 | **Every verified revision stays in the app**, roles only in reports (L93, L111) | **Partially Covered** | [O] **Історія змін** lists events (time, revision, event, request). Stored card keeps only the latest steps: K-021 revision 1 text was overwritten. Events carry no role. | GAP-05 |

### G. Measurement and reporting

| ID | Requirement (BS ref) | Status | Evidence | Gap |
| --- | --- | --- | --- | --- |
| BR-35 | Pilot prints **in English only** until translations are checked (L23) | **Contradictory** | [O] Default and UI are Ukrainian; cards carry UK/EN/PL steps; print follows the selected tab; English print still has a Ukrainian station name, "Редакція" and footer. | GAP-11 |
| BR-36 | Reports at **hall level**, never a name (L99, L115) | **Fully Covered** | [O] **Звіт**: hall × month only; banner "Жодного числа на посаду, зміну чи ельфа." | — |
| BR-37 | Hide cells under 5; hide units with one technician or one shift (L117) | **Not Covered** | [O] Cells of 1 and 2 shown; banner says the minimum group size is not set. | GAP-10 |
| BR-38 | **Weekly** snapshots; counts never used to judge a hall's people (L118) | **Not Covered** | [O] Live figures with monthly note columns; no snapshot or publish step. | GAP-10 |
| BR-39 | **S2 verified-edition coverage** (primary): baseline then weeks 1–4; verified current, Stop Card and unchecked counted apart (L122) | **Not Covered** | [O] The report has no coverage measure. The **Картки** tab shows raw queues but no baseline or weekly series. | GAP-10 |
| BR-40 | **Days from revision seen to verified card up**, hall **median** (L123) | **Partially Covered** | [O] "Днів від запиту до заміни паперу, **середнє**" (mean): Electronics 2.9 after R-2 closed. Measures request → paper ticked, not revision seen → verified. | GAP-10 |
| BR-41 | S1 questions per newcomer, neutral observer tally (L124) | **Not Verifiable** | Observer process outside the app. | GAP-22 |
| BR-42 | S3 anonymous tea-break slips (L125) | **Not Verifiable** | Paper process. | — |
| BR-43 | **Verified history share** (L126) | **Not Covered** | [M] | GAP-10 |
| BR-44 | **Bench card-session hours**, hall total only (L127) | **Not Covered** | [M] | GAP-10, GAP-21 |
| BR-45 | Santa's December check asked in conversation, never stored as fields (L129) | **Not Verifiable** | Process. [O] No such fields exist, which is consistent. | — |

### H. Conditions before real elves and launch

| ID | Requirement (BS ref) | Status | Evidence | Gap |
| --- | --- | --- | --- | --- |
| BR-46 | **Personal IT login** for every user, never shared (L144) | **Not Covered** | [O] No login. Notes page: "У прототипі входу немає." | GAP-06 |
| BR-47 | App stores **roles only**, never names (L99, L145) | **Partially Covered** | [O] Structured data holds roles only. Free-text near-miss note "Night shift: Mira put the reject in the wrong box at 2pm" was **saved** with name, shift and time. | GAP-02 |
| BR-48 | Synthetic data until Helga's written view; no export without her written approval (L146) | **Fully Covered** | [O] Invented data; no export function. | — |
| BR-49 | No core system changes (L147) | **Fully Covered** | [O] Standalone page, no network calls. | — |
| BR-50 | Launch needs a **safety-station list** (L149) | **Partially Covered** | [O] Six stations flagged "Небезпечна станція" (the README calls this the demo's guess); not editable. | GAP-07 |
| BR-51 | Launch also needs: station-run check, sorted tally, answer to "whose hours", IT/hall split in writing (L150–L153) | **Not Verifiable** | Organisational preconditions. | GAP-03, GAP-22 |
| BR-52 | Pilot **does not name the card owner**; its records answer Mrs. Claus's questions (who writes, who reads, what went wrong) at hall level (L156–L159) | **Partially Covered** | [O] Each station shows a responsible **role**, or "Відповідального не призначено". Report counts "Станцій з роллю". But history records no actor role, so "who writes" cannot be answered from records. | GAP-05, GAP-20 |

### I. Things the pilot must not do

| ID | Requirement (BS ref) | Status | Evidence | Gap |
| --- | --- | --- | --- | --- |
| BR-53 | **No anonymous near-miss notes per station** (left out on purpose, L181) | **Contradictory** | [O] Every card has a "Майже-випадок з цією карткою" form; stations link to notes; the report counts notes per hall and month. | GAP-02 |
| BR-54 | No counts of who can run a station, no readiness sign-offs (L182) | **Fully Covered** | [O] None present. | — |
| BR-55 | Year 2 options (summer message, placement back, shorter track) are not in the pilot (L173–L177) | **Fully Covered** | [O] None present. | — |

## Functionality in the prototype that the business statement does not define

| ID | Feature | Observed | Assessment |
| --- | --- | --- | --- |
| EXT-01 | Six halls, factory-wide requests, queues and report | [O] | Conflicts with the one-hall scope (BR-02). |
| EXT-02 | Cards in three languages (UK, EN, PL) with a same-step-count rule | [O] | Conflicts with English-only printing (BR-35). The step-count rule is a useful guard. |
| EXT-03 | Periodic review dates: "Перегляд до", 6 months (`REVIEW_MONTHS = 6`, "the demo's guess"), overdue counts, "Переглянуто, без змін" | [O] | Not in v3.2. Overlaps the missing station-run check, but does not gate "current". |
| EXT-04 | Near-miss notes with time/shift filter and "Розглянуто" triage | [O] | Explicitly excluded (BR-53). |
| EXT-05 | Board-level change requests with three-stage progress (interim / updated / paper) and auto-close | [O] | A different trigger model from per-card "revision seen" (BR-14). |
| EXT-06 | Positions view per station | [O] | Useful for handover; the statement does not define positions. |
| EXT-07 | Bells and counters on halls, stations and the nav | [O] | Supports the "handover list" idea. |
| EXT-08 | "Зразок" (sample) image placeholder on each card | [O] | Not in the statement. |
| EXT-09 | Report column "Відкриті запити без ролі" | [O] | Not a v3.2 metric; it relates to ownership evidence (BR-52). |
| EXT-10 | **Скинути демо** reset | [O] | Demo-only. |

## What could not be verified

- **Real printing** on the hall printer and stock (only print-media rendering was checked).
- **Multi-user use** on one PC: state is per browser profile; concurrent use was not tested.
- **Accessibility** (screen reader, keyboard-only flow, glove-readable print size) and browsers other than Chromium.
- The **"board has no cards"** request validation: every seed board has cards, so it cannot be triggered.
- All organisational, governance and paper processes marked *Not Verifiable* above.
