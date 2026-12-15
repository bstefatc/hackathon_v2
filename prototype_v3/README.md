# Prototype: (station cards)

A working prototype of the team's four mockups of 14 December 2026: halls, then stations, then a station's boards and cards, and the flow that replaces a card on the floor when a board changes. It is not a remake of `prototypes_v2/` (ElfHub, removed from the tree; `git show 09446be:prototypes_v2/README.md`). It is a different, smaller idea, presented the same way: one working app, screen captures and this README.

> **Status: DRAFT prototype by Claude Code, 14 December 2026, built from the team's mockups. Not reviewed by the team.** No team decision adopts it (see [`proposals/README.md`](../proposals/README.md#where-this-stands)). Every hall, station, board, card and name in it is invented for the demo. Nothing here is evidence of how NPE works or of what any stakeholder approved.
>
> **Updated 15 December 2026** by Claude Code, at a teammate's request, to build what [`priority_1/business_requirements.md`](priority_1/business_requirements.md) still marked as missing: who may do what (by role), a hard stop until the interim card is up, a block on stations with no role, card-content rules and a stop-and-call line, a translation reader, and a night-shift sheet. The screen captures below are of the 14 December version and do not show these. Not reviewed by the team.

## How to open it

Open [`app/index.html`](app/index.html) in a browser. It is one file with no build step, no server and no network calls. State is kept in the browser's `localStorage`. **Скинути демо** in the footer restores the starting data. If the browser blocks storage, the app still runs, and its state lasts until the page is reloaded.

What the demo is for, in five parts (who, why, hypothesis, fix, measure): [`app/README.md`](app/README.md).

A business proposal in the Gate 1 business statement format, built on the 10 December pack, was planned as `business-proposal.md`; it is not in this repo.

Priority 1 business requirements (36 requirements, each marked done, partly or not built in the prototype, checked against the 10 December Gate 1 pack, [`gate-1-pack.md`](gate-1-pack.md), kept in this folder and not adopted by the team): [`priority_1/business_requirements.md`](priority_1/business_requirements.md).

The data model is [`domain-schema.sql`](domain-schema.sql) (SQLite), drawn in [`domain-schema.png`](domain-schema.png): hall → station → position, and station → board → card → responsible.

## The flow

A card's status is the whole flow:

| Step | What happens | Card status | Bell |
|---|---|---|---|
| 1. Request | Someone sends a change request for a board on the **Запити** tab. Every card for that board, on every station, goes out of date. Printing it is blocked. | Потрібне оновлення | On the station and the hall |
| 1a. Interim card, hazardous stations only | The old card comes down **at once**. An interim card goes up at every position: "Не вгадуй. Не вмикай і не продовжуй сам. Спитай: <role>". Someone ticks "old card removed, interim card up" and confirms. It is never an empty hook. Until then the station and hall show "Повісити тимчасову зараз" in red. | Потрібне оновлення, interim up | Still on |
| 2. Update | The responsible opens the card and saves a new revision, in every language, with the same number of steps. | Замініть паперову | Still on |
| 3. Replace | The new card is printed and hung at every position, replacing the old card, or the interim card on a hazardous station. Someone ticks that it is done and confirms. | Чинна | Gone once every card is current |

## Who may do what

"Я дію як" at the top of the page picks the role you act in. It stands in for a sign-in by role and is never stored: the history records no person and no role (R1-04, R1-18). It does not tie a role to a hall.

| Action | Who |
|---|---|
| File a change request | Shift lead, setup technician, quality technician, hall lead. The demo's guess: nobody could name who announces revisions (`TOV-02`, `TOV-03`) |
| Confirm the interim card | The station's role, or the shift lead |
| Write a new revision, confirm the paper replacement, confirm a review | The station's role only. A station with no role cannot update its cards |
| Check a translation | The reader role for that language (placeholder, `OQ-33`) |
| Read near-miss notes | The station's role only |
| Leave a near-miss note, print a current card or the night sheet | Anyone |

The six hazardous stations in the demo data are Паяння, Ремонт плат, Розкрій, Токарний верстат, Палітурка and Пакування: stations with hot tools, blades or machines. The interim step answers Halvard's first failure mode: "between me flagging and that person walking over, a wrong card stays up. On a soldering station that's the time somebody gets hurt" (`HAL-51`). He said it alone, reacting to a described design. It is not an approval.

- The bell on a **hall** counts its open change requests.
- The bell on a **station** counts its cards that are not current. A red line counts the cards on a hazardous station still without an interim card.
- A request closes by itself once all its cards are current.
- Every step is written to the card's change history (**Історія змін**).

Two things sit beside the flow:

- **Review dates.** Every card shows "Перегляд до <date>". When the date has passed, the station's role checks the card at the station. If nothing is wrong, they tick and press "Переглянуто, без змін": the date moves six months on and the revision stays. If something is wrong, they edit the card, and the new revision gets a new date too. The station tile shows "Перегляд прострочено: N", and the **Картки** tab lists those cards. Six months is the demo's guess.
- **Near-miss notes.** Under every card, anyone can leave a note on what went wrong or nearly did. It keeps only the card, the month and the text: no name, no shift and no time of day. A note that names a time or a shift, in Ukrainian, English or Polish, is refused. The station tile links to the notes, and only the station's role reads them, to fix the card. On a station with no role the page says that nobody reads them.

Three more checks, added on 15 December 2026:

- **Interim card first.** On a hazardous station, "Оновити картку" stays disabled until the interim card is confirmed, so the old card cannot stay up while the new revision is written (R1-08).
- **Card content.** Saving a revision needs a tick that the card says how to check the marking, not what a revision means, and on a hazardous station a tick that hazards point to a person. A step that says what a revision "means" is refused. Every card of a hazardous station shows and prints "Пахне, іскрить або не так, як на картці: зупинись і клич: <role>" in its language (R1-21, R1-22).
- **Translations.** A new revision sets its English and Polish versions back to unchecked. The reader role for that language sees the dated Ukrainian original beside the translation and confirms. An unchecked translation does not print, and on a hazardous station the Ukrainian original is shown in its place (R1-24, `SAG-36`).

Each hall page links to **Аркуш змін для нічної зміни**: a printable sheet for the shift handover with every card changed in the last day or still waiting, and what to do at each (R1-13, `HAL-57`).

The **Звіт** tab gives counts by hall and month only: stations with a role, cards past review, open requests with no role, the average days from a request to the paper replaced, and near-miss notes per month. The demo data has one closed request, R-4 on Woodcraft's saw board (2.1 days), so that column is not empty.

## Screens

All captures are 1280 px wide. Six screens also have a 390 px phone capture.

| Screen | What it shows | Image |
|---|---|---|
| Halls | Six halls in two rows. Electronics carries a bell with 3 open requests. | [01-halls.png](screens/01-halls.png), [phone](screens/01-halls--mobile.png) |
| Stations | Electronics: nine stations, each with its positions, its cards and the role that answers for it. Three stations carry bells: 2, 1 and 3. The two hazardous ones are marked, each with one card still waiting for an interim card. | [02-stations.png](screens/02-stations.png), [phone](screens/02-stations--mobile.png) |
| Card, current | Паяння › K-014: boards and their cards on the left, a current card with its steps in three languages and a sample on the right. | [03-card-current.png](screens/03-card-current.png) |
| Card, out of date | Прошивання › K-116 after request R-1, on a station that is not hazardous. The request is shown, and printing is blocked with the reason. | [04-card-needs-update.png](screens/04-card-needs-update.png), [phone](screens/04-card-needs-update--mobile.png) |
| Card, editing | The responsible role writes revision 2 of K-116 in all three languages. | [05-card-edit.png](screens/05-card-edit.png) |
| Card, paper to replace | K-015 at revision 2. An interim card already hangs. Print the new card, then confirm the replacement with the tick box. | [06-card-needs-replacement.png](screens/06-card-needs-replacement.png) |
| Change history | K-014 from revision 1 to revision 2, linked to request R-1. | [07-card-history.png](screens/07-card-history.png) |
| Positions | Паяння's three positions and which paper cards to swap at each. | [08-positions.png](screens/08-positions.png) |
| Cards tab | Every card waiting for action across the factory, split into "update" and "replace paper". | [09-todo.png](screens/09-todo.png) |
| Requests tab | A form for a new request, and each request with its progress, including how many interim cards are up on hazardous stations. | [10-requests.png](screens/10-requests.png), [phone](screens/10-requests--mobile.png) |
| Interim card needed | Паяння › K-021 after R-2: a red box says to take the old card down now, print the interim card, and confirm that it hangs. | [11-card-interim-needed.png](screens/11-card-interim-needed.png), [phone](screens/11-card-interim-needed--mobile.png) |
| Interim card, printed | The interim card in print layout: a thick dashed border, "ТИМЧАСОВА КАРТКА", three lines, and the role to ask. | [12-interim-card-print.png](screens/12-interim-card-print.png) |
| Interim card up | Ремонт плат › K-137: an interim card hangs while the role writes the new revision. | [13-card-interim-up.png](screens/13-card-interim-up.png) |
| Review due | Тестування › K-136, past its review date: the role checks it at the station and confirms with a tick. Below, the anonymous near-miss form. | [14-card-review-due.png](screens/14-card-review-due.png) |
| Near-miss notes | Тестування's notes, as only its role would see them: the month, the card and the text, with a button to mark one as dealt with. | [15-near-miss-notes.png](screens/15-near-miss-notes.png) |
| Report | Counts by hall and month only, with the Council's group size still to be set. | [16-report.png](screens/16-report.png), [phone](screens/16-report--mobile.png) |

![Halls](screens/01-halls.png)

![Stations in Electronics](screens/02-stations.png)

![Interim card needed on a hazardous station](screens/11-card-interim-needed.png)

![Card with paper to replace](screens/06-card-needs-replacement.png)

## What was checked

- **The whole flow, in the browser.** The starting bells were 3 on Electronics, and 2, 1 and 3 on the three stations.
  - R-2 blocked printing for K-021.
  - Saving revision 2 with a different number of steps in English was refused.
  - Saving it with the same number of steps moved the card to "replace paper".
  - Confirming without the tick was refused.
  - Confirming with the tick made K-021 current, closed R-2, and dropped the Electronics bell to 2 and the Паяння bell to 1.
  - An empty request was refused. A new request for EL-06 flagged its cards and raised the hall bell.
  - The history read: revision 1 current, revision 1 out of date, revision 2 replace paper, revision 2 current.
- **The interim card, in the browser.** At the start, Паяння and Ремонт плат each showed one card still waiting for an interim card, and Electronics showed 2.
  - K-021 showed the red box. Confirming without the tick was refused.
  - With the tick, the interim card was recorded as up and the hall count dropped to 1. The station bell stayed on, because the card itself was still out of date.
  - After the new revision was saved, the confirmation read "Тимчасову картку знято з усіх посад, нова висить". Confirming cleared the interim flag.
  - The history read, newest first: current, replace paper, interim up, out of date, current. It stays in order when steps fall in the same minute.
  - A new request for the Woodcraft lathe board raised "without interim card: 2" on Woodcraft and showed "Тимчасові 0/2" on the request.
  - The interim card printed in Ukrainian with the R-2 reference and the station's role.
- **Review dates and near-miss notes, in the browser.** At the start, Калібрування showed one card past review and Тестування two, and Паяння, Тестування and Токарний верстат each linked to one open note.
  - On K-136, confirming the review without the tick was refused. With the tick, the date moved to 14 June 2027, the revision stayed at 1, and the history added "Переглянуто, без змін".
  - Saving a new revision of K-116 also set its review date to 14 June 2027.
  - A note of a few letters was refused. A note naming "14:30" and the night shift was refused, and the text stayed in the box. A plain note was saved with the card and "2026-12" only.
  - The notes page for Тестування then showed two notes, and marking one as dealt with greyed it out.
  - The **Звіт** tab showed Electronics with 2 cards past review after one was reviewed, and Woodcraft with 2.1 days for R-4.
- **Checks added on 15 December 2026, in the browser on fresh demo data.**
  - As the setup technician, K-021 (hazardous, no interim card) had "Оновити картку" disabled, and its edit page showed no form. As an elf, the interim tick was not offered. As the shift lead, the interim card was confirmed, but writing the revision was still refused.
  - As the setup technician, saving revision 2 without the ticks was refused, a step saying what "Ревізія E означає" was refused, and a save without the hazard tick was refused. With both ticks K-021 moved to "replace paper", with both translations unchecked. Printing in Ukrainian was allowed and in English refused. The shift lead was not offered the replacement tick; the setup technician confirmed it and the card became current.
  - As an elf, the request form had no submit button, the notes link did not show and the notes page was closed.
  - After the hall lead filed a request for the Woodcraft lathe board, the shift lead hung the interim card on Токарний верстат (no role), and no role could write a new revision: the card stayed at "needs update".
  - On K-015 in English, the setup technician saw the Ukrainian original with a note, and printing was disabled. The English reader saw the translation beside the dated original, confirmed it, and English printing was enabled. The history added "translation checked: en". The Polish reader was not offered the English check.
  - Notes naming "Нічна зміна, 14:30", "Night shift at 2pm" and "Nocna zmiana o 2 w nocy" were refused. A plain note, and one that said "після зміни плати" (after the board change), were saved.
  - The Electronics night sheet listed six cards: K-021 and K-139 as urgent with no interim card, K-137 and K-138 with interim cards up, K-116 out of date, and K-015 waiting for its paper.
  - The schema's new triggers were run in SQLite: a revision on a hazardous card with no interim card, and on a station with no role, were refused; a new revision cleared the translation check, and a reader's check was logged.
- **Layout.** No horizontal overflow at 375 px on the halls, card and positions screens. The two tables on the Cards and Requests tabs scroll inside their panel on a phone.
- **Not tested:** real printing (the card, interim-card and night-sheet print layouts exist but were not printed on paper), the 15 December changes at 375 px, a screen reader, Safari or Firefox, a touch device, and anyone from NPE using it.

## Open points for the team

1. **Responsible is a role, not a name.** Described as a team decision of 14 December 2026, but not yet recorded: see [`proposals/README.md`](../proposals/README.md#where-this-stands). The mockups showed a name on each station ("Відповідає: Міра"). The prototype shows only the role ("Відповідає: технік налагодження") and stores no names, because Eira Lund accepted cards as "equipment, not elves" provided the owner is a role (`EIR-14`).
2. **The "ельфи" and "анкети" tabs** on two of the mockups were not built. A list of individual elves runs into the rule that nothing tracks or ranks individual elves (company §6). Eira's first answer to storing which station each elf worked was no (`EIR-23`).
3. **Positions.** Every paper card of a station is assumed to hang at every one of its positions. If cards hang at particular positions, the schema needs a card-to-position link.
4. **No owner, no flow.** Three stations outside Electronics show "Відповідального не призначено". Nobody asked could name an owner of station cards today (`P-06`). The prototype shows the gap, but it cannot fill it.
5. **Which stations count as hazardous** is the demo's guess. NPE would set it per station, for example with the setup technician and Quality.
6. **The interim card on paper.** Interim cards have to be at hand in the hall office before a change arrives, and the night shift has to see them (`HAL-57`). The prototype prints them on demand. The night sheet tells the night shift which ones should be up, but nobody from a night shift has seen it.
7. **Review dates follow the real clock.** The demo dates were set around 14 December 2026. After 20 March 2027, every card in the demo data shows as past review until **Скинути демо** is pressed on a later seed.
8. **Notes on small stations.** On a station with one or two benches, even a month and a card may point to one elf. Whether near-miss notes are acceptable there is the Council's call (`EIR-14`, `EIR-21`). The report shows small counts as they are, because no minimum group size is set (`EIR-05`).
9. **Where change requests come from.** Nobody asked could describe a notice of a board revision reaching the hall (`P-06`). The prototype assumes someone files a request. Who that is, Workshops, Quality or the hall, is not decided.
10. **The role picker is not a sign-in.** It shows the rules for each role, but anyone can pick any role, and a role is not tied to a hall. A pilot needs a real sign-in by role, without names (`EIR-31`).
11. **The card history keeps times to the minute.** On a station with one technician, a minute-stamped "confirmed" can point to one elf. Eira flagged single-technician units and anything that shows who was on (`EIR-49` to `EIR-51`). The report shows hall and month only, but the card's own history does not.

## How the captures were made

Headless Chrome, driven through the DevTools protocol, with each screen opened at its own route on fresh demo data, with the viewport set exactly (1280 px or 390 px wide).
