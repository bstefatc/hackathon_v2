# Session 2 handoff

Supersedes session-1.md, which is removed from this branch (in Git at `88834fe`).

## Context

This is Candy Cane Crew's repo for the AI Hackathon vol 2, Challenge F, "Elf onboarding and knowledge", at North Pole Enterprises (NPE). Gate 1 went in on 14 December 2026 as Bench Guide v3.2 ([business-statement.md](business-statement.md), [technical-solution-overview.md](technical-solution-overview.md)). 15 and 16 December are build days, and the 5-minute live demo is on 17 December.

[AGENTS.md](AGENTS.md) holds the repo rules. The main ones are one fact in one place, nothing written as approved, the scope limit carried with every claim, and never repeating the `HAL-43` confidence. The user writes in Ukrainian; answer in Ukrainian. Interface copy is Ukrainian and documents are English.

The demo app is [prototype/app/index.html](prototype/app/index.html). It is one HTML file with no build step and its state in `localStorage`; **Reset demo** in the footer restores the seed. It has two parts:
- the **station-card flow** (problem 1, wrong cards: `P-06`), which this session reworked;
- the **station guide** (problem 2, repeat interruptions: `P-05`, `P-07`), committed in `c853a7f`.

## Repo state

Branch `gitlab-main`, last commit `c853a7f` ("Prototype: station guide for repeat interruptions"). **Nothing from session 2 is committed.** Modified files:

- [prototype/app/index.html](prototype/app/index.html): the card-flow changes below. The storage key is now `npe-cardflow-v14`.
- [prototype/README.md](prototype/README.md): the flow table, screens table, "What was checked" and open points 5, 6, 9 and the new 10.
- [prototype/app/README.md](prototype/app/README.md): the hypothesis and the "what we heard → what the demo does" table.
- [prototype/domain-schema.sql](prototype/domain-schema.sql): `hazard`, `interim_up` and `review_due` were dropped with their triggers, and `change_request.station_id` was added. It loads cleanly with `sqlite3 :memory: < prototype/domain-schema.sql`.
- [prototype/priority_1/business_requirements.md](prototype/priority_1/business_requirements.md): R1-08 is rewritten for the STOP card, and R1-06 and R1-31 are now "Not done", with the reasons.
- `session-1.md` (tracked; removed from this branch, in Git at `88834fe`) is stale. It describes a tally-based design that `c853a7f` replaced with the station guide. Its workflow `.claude/workflows/interruptions-web.js` no longer exists.

`decisions.md` now exists on this branch and records no team decision yet.

## Settled decisions

All of these were the user's own requests in this session. They are not team decisions.

1. **A card has only three statuses: Чинна → Потрібне оновлення → Замініть паперову → Чинна.**
   - The separate interim-card step for hazardous stations is gone, and so is the hazardous marking of stations.
   - Review dates are gone as well: "Перегляд до", "Перегляд прострочено", "Переглянуто, без змін", the review section on the Картки tab and the column in Звіт. The user said they are not needed.
2. **The STOP card replaces the interim card, on every station.**
   - The mechanic who changes a board keeps a stack of ready, generic STOP cards and hangs one at every position at once. The app does not print STOP cards.
   - A card in "Потрібне оновлення" shows: "Відбулись зміни: на посадах висить STOP-картка", then the board, the request and its reason, then "Оновіть картку, щоб замінити STOP-картку новою".
3. **The Запити tab is the mechanics' space.**
   - The form "Механік змінив плату" has three dependent dropdowns: Хол → Станція (the stations of that hall) → Плата (only the boards that station has cards for, with a card count). Then come "Що змінилось" and a large bold red tick box, "STOP-картку повішено на всіх посадах".
   - The **Плату замінено** button stays hidden until the box is ticked.
4. **A request flags one station only.** Only that board's cards at the chosen station go out of date.
   - The seed's old R-1 spanned two stations, so it was split into R-1 (Паяння) and R-5 (Прошивання). R-4 is now at Розкрій. The Electronics hall bell is 4.
   - The requests table gained a "Де" column (hall › station).

## Results so far

Each change was checked in the built-in browser pane by driving the page with JavaScript:
- the full card flow, from request through update to confirmed replacement;
- the history labels;
- the STOP-tick gate: the button is hidden, then shown, then hidden again;
- the dependent dropdowns;
- a per-station request: EL-05 at Тестування flagged 3 cards, and the EL-05 cards at Приймання плат, Монтаж компонентів and Калібрування stayed current;
- that no "Перегляд", "тимчасов" or "Небезпечн" text remains on the main screens.

Screenshots of the Запити form looked right.

## Known issues

1. **Other stations with the same board are not warned.** A per-station request leaves the cards for that board at other stations "Чинна", which contradicts the earlier R1-06 and `HAL-17`. It is recorded as open point 10 in prototype/README.md, and the user has not decided anything further.
2. **A STOP card from the stack names no role to ask.** It is recorded as open point 6 in prototype/README.md and in R1-08.
3. **The screen captures in `prototype/screens/` predate session 2.** They still show interim cards, hazardous marks and the old request form. They are labelled stale in the README but were not retaken.
4. **The Gate 1 documents were not changed.** They still describe Bench Guide v3.2 (for example, "Stop Card" only on safety stations, and verification dates). Check them against the prototype before the demo.
5. **No team decision is recorded** for any of the above.
6. **Not tested:** printing on paper, a screen reader, a real phone, Safari or Firefox, and anyone from NPE.

## Next steps

1. **Answer the user's open question, asked just before this handoff:** "як розвязана проблема інцидентів на станціях" (how the prototype addresses incidents at stations). Start from `P-10` in [knowledge/problems.md](knowledge/problems.md) (around line 351): no incident review and no near-miss record. Note that the 58% figure (`SAG-08`) is Saga's alone, said once, and that `DAT-11` is from the synthetic sample. Then map it to what the prototype does:
   - the STOP card answers the failure mode in `HAL-51` (Halvard alone, a reaction, not an approval);
   - anonymous near-miss notes sit under each card, keeping only the card, the month and the text, and only the station's role reads them (`EIR-14`);
   - the Звіт tab counts by hall and month only.

   Say plainly what it does not solve. Grade claims as AGENTS.md requires.
2. Review the uncommitted diff and commit only if the user asks:
   ```bash
   git diff --stat && git status --short
   ```
3. Decide with the user whether to delete or replace the stale `session-1.md` (already removed from this branch; in Git at `88834fe`).
4. Optionally, retake the captures in `prototype/screens/` (1280 px and 390 px), and bring the Gate 1 documents in line with the three-status, STOP-card and per-station flow.
