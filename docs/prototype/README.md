# Prototype: (station cards)

A working prototype of the team's four mockups of 14 December 2026: halls, then stations, then a station's boards and cards, and the flow that replaces a card on the floor when a board changes. It is not a remake of `prototypes_v2/` (ElfHub, removed from the tree; `git show 09446be:prototypes_v2/README.md`). It is a different, smaller idea, presented the same way: one working app, screen captures and this README.

> **Status: DRAFT prototype by Claude Code, 14 December 2026, built from the team's mockups. Not reviewed by the team.** No team decision adopts it (see [`decisions.md`](../decisions.md)). Every hall, station, board, card and name in it is invented for the demo. Nothing here is evidence of how NPE works or of what any stakeholder approved.

## How to open it

Open [`app/index.html`](app/index.html) in a browser. It is one file with no build step, no server and no API or backend calls; the page loads Google Fonts. State is kept in the browser's `localStorage`. The app opens on a login page, "Working as": pick one of five roles (Santa, Halls administrator, Electronics hall responsible, Electronics technician, who sees only Requests, Seasonal elf), with no name and no password, and the role decides what you see (R1-37 to R1-40). A **Seasonal elf** sees only the **Questionnaire** tab: before the season each elf gives the hall and station they know best, years of experience, language, email and an optional preferred station, and the answer becomes a free elf (R1-41 to R1-45, Claude Code at Bohdan's request, 15 December 2026, not reviewed). A few days before the season the station's responsible opens **Positions** on a station and fills each free position from a dropdown of free elves, those with most experience at that station first; a selected elf leaves every list, and an elf who reads a language new to the station sends its current cards to "Replace the paper card". The halls administrator can remove an elf from a position, and the elf is free again (R1-46 to R1-54, same author and date, not reviewed). **Log out** in the header goes back to it; it replaced the role dropdown on 15 December 2026 (Claude Code, not reviewed by the team). **Reset demo** in the footer restores the starting data. If the browser blocks storage, the app still runs, and its state lasts until the page is reloaded.

What the demo is for, in five parts (who, why, hypothesis, fix, measure): [`app/README.md`](app/README.md).

A business proposal in the Gate 1 business statement format, built on the 10 December pack, was planned as `business-proposal.md`; it is not in this repo.

Priority 1 business requirements (57 requirements, each marked done, partly or not built in the prototype, checked against the 10 December Gate 1 pack, in Git at `git show 15161b1:prototype/gate-1-pack.md`, not adopted by the team): [`priority_1/business_requirements.md`](priority_1/business_requirements.md).

The Gate 1 pack, rewritten on 15 December 2026 to say what this prototype does and which problems it answers (Claude Code, not reviewed by the team): [`gate-1-pack.md`](gate-1-pack.md).

Problem 2 of the business statement, repeat interruptions, is answered by the **station guide**: a printed binder of questions and answers at each station, kept by the hall's responsible, with a January review. Requirements, reasons and demo script: [`repeat_interruptions/business_requirements.md`](repeat_interruptions/business_requirements.md). Draft by Bohdan with Claude Code, 15 December 2026, not reviewed by the team. The guide is in `domain-schema.sql` since 15 December 2026.

The data model is [`domain-schema.sql`](domain-schema.sql) (SQLite), drawn in [`domain-schema.png`](domain-schema.png): hall → station → position → worker, station → board → card → responsible, and station → guide question. A station's cards and guide come in English and every language its placed elves read. A request names the cards that changed, and a worker gives an email or a postal address. Updated with the prototype by Claude Code, 15 December 2026, and again with a redrawn picture on 16 December 2026, not reviewed by the team.

Use case diagrams for the login roles, starting with Seasonal elf, Halls administrator and Technician (Claude Code at Bohdan's request, 16 December 2026, not reviewed by the team): [`use-cases/`](use-cases/README.md).

## The flow

A card has three statuses, and they are the whole flow. Simplified on 15 December 2026 by Bohdan with Claude Code, not reviewed by the team: the separate interim-card step for hazardous stations was folded into step 1, and a STOP card now goes up on every station.

| Step | What happens | Card status | Bell |
|---|---|---|---|
| 1. Board changed, STOP card | The mechanic keeps a stack of ready STOP cards. Whoever changes a board takes down each card the change affects, from every position, and hangs a STOP card in its place at once. Not every card of a board changes. It is never an empty hook. On the **Requests** tab the mechanic picks the hall, then one of its stations, then one of the boards that station has cards for (three dependent lists), ticks the board's cards that changed (since 16 December 2026, at Bohdan's request), says what changed and ticks a large box, "STOP card hung in place of each selected card, at every position". The **Board replaced** button appears only after that tick. Only the ticked cards go out of date; the board's other cards stay current, and each card's page says "The board changed: a STOP card hangs at the positions… Update the card so the STOP card can be replaced with the new one". Printing it is blocked. | Needs update | On the station and the hall |
| 2. Update | The responsible opens the card and saves a new revision, in every language, with the same number of steps. | Replace the paper card | Still on |
| 3. Replace | The new card is printed and hung at every position in place of the STOP card. Someone ticks that it is done and confirms. | Current | Gone once every card is current |

The STOP card answers Halvard's first failure mode: "between me flagging and that person walking over, a wrong card stays up. On a soldering station that's the time somebody gets hurt" (`HAL-51`). He said it alone, reacting to a described design. It is not an approval. He spoke of soldering stations; hanging a STOP card on every station, and having the mechanic hang it, is our design, not something a stakeholder asked for.

- The bell on a **hall** counts its open change requests.
- The bell on a **station** counts its cards that are not current: under a STOP card, or with new paper to hang.
- A request closes by itself once all its cards are current.
- Every step is written to the card's change history (**Change history**).

One thing sits beside the flow. Review dates ("review by", "review overdue", "reviewed, no change") were removed on 15 December 2026 at Bohdan's request, so the UI shows only the three statuses.

- **Near-miss notes.** Under every card, anyone can leave a note on what went wrong or nearly did. It keeps only the card, the month and the text: no name, no shift and no time of day. A note that names a time or a shift is refused. The station tile links to the notes, and only the station's role reads them, to fix the card. On a station with no role the page says that nobody reads them.

The **Report** tab gives counts by hall and month only: stations with a role, open requests with no role, the average days from a request to the paper replaced, and near-miss notes per month. The demo data has one closed request, R-4 on Woodcraft's saw board (2.1 days), so that column is not empty.

**Starting data.** Since 15 December 2026 (Claude Code, at Bohdan's request, not reviewed by the team), **Reset demo** gives a clean start before the season: all 60 elves are free and all 58 positions empty, every card is current, no request is open (only the closed R-4), and the guides hold no open questions: every answered sheet is printed. No bell shows anywhere. The four near-miss notes are kept. With no elf in any position, every station's cards and guide come in English only until elves are selected (R1-50). The screens and checks below were made on the older data, with open requests R-1, R-2, R-3 and R-5.

## Screens

All captures are 1280 px wide. Six screens also have a 390 px phone capture. Every capture was taken before 15 December 2026, when the app switched from Ukrainian to English (Claude Code, not reviewed by the team), so the captures show the Ukrainian interface; the station names in this table are the English ones the app now uses.

| Screen | What it shows | Image |
|---|---|---|
| Halls | Six halls in two rows. Electronics carries a bell with 3 open requests (4 since 15 December, when R-1 was split by station into R-1 and R-5). | [01-halls.png](screens/01-halls.png), [phone](screens/01-halls--mobile.png) |
| Stations | Electronics: nine stations, each with its positions, its cards and the role that answers for it. Three stations carry bells: 2, 1 and 3. Captured before 15 December: it still shows the hazardous marks and interim-card lines that were removed. | [02-stations.png](screens/02-stations.png), [phone](screens/02-stations--mobile.png) |
| Card, current | Soldering › K-014: boards and their cards on the left, a current card with its steps in three languages and a sample on the right. | [03-card-current.png](screens/03-card-current.png) |
| Card, out of date | Flashing › K-116 after request R-1. The request is shown, and printing is blocked with the reason. Captured before 15 December: the box does not yet say that a STOP card hangs. | [04-card-needs-update.png](screens/04-card-needs-update.png), [phone](screens/04-card-needs-update--mobile.png) |
| Card, editing | The responsible role writes revision 2 of K-116 in all three languages. | [05-card-edit.png](screens/05-card-edit.png) |
| Card, paper to replace | K-015 at revision 2. Print the new card, then confirm with the tick box that it replaced the STOP card. Captured before 15 December, with the old interim-card wording. | [06-card-needs-replacement.png](screens/06-card-needs-replacement.png) |
| Change history | K-014 from revision 1 to revision 2, linked to request R-1. | [07-card-history.png](screens/07-card-history.png) |
| Positions | Soldering's three positions and which paper cards to swap at each. | [08-positions.png](screens/08-positions.png) |
| Cards tab | Every card waiting for action across the factory, split into "update" and "replace paper". | [09-todo.png](screens/09-todo.png) |
| Requests tab | A form for a new request, and each request with its progress. Captured before 15 December: it still shows the interim-card count and lacks the STOP-card tick. | [10-requests.png](screens/10-requests.png), [phone](screens/10-requests--mobile.png) |
| Interim card needed (removed) | The separate interim-card step of 14 December, no longer in the app. | [11-card-interim-needed.png](screens/11-card-interim-needed.png), [phone](screens/11-card-interim-needed--mobile.png) |
| Interim card, printed (removed) | The 14 December print layout. The app no longer prints STOP cards: the mechanic keeps a stack of them. | [12-interim-card-print.png](screens/12-interim-card-print.png) |
| Interim card up (removed) | The 14 December interim-card note, no longer in the app. | [13-card-interim-up.png](screens/13-card-interim-up.png) |
| Review due (removed) | The 14 December review-date step, no longer in the app. Below it, the anonymous near-miss form, which remains. | [14-card-review-due.png](screens/14-card-review-due.png) |
| Near-miss notes | Testing's notes, as only its role would see them: the month, the card and the text, with a button to mark one as dealt with. | [15-near-miss-notes.png](screens/15-near-miss-notes.png) |
| Report | Counts by hall and month only, with the Council's group size still to be set. | [16-report.png](screens/16-report.png), [phone](screens/16-report--mobile.png) |

![Halls](screens/01-halls.png)

![Stations in Electronics](screens/02-stations.png)

![Card with paper to replace](screens/06-card-needs-replacement.png)

## What was checked

- **The whole flow, in the browser.** The starting bells were 3 on Electronics, and 2, 1 and 3 on the three stations.
  - R-2 blocked printing for K-021.
  - Saving revision 2 with a different number of steps in English was refused.
  - Saving it with the same number of steps moved the card to "replace paper".
  - Confirming without the tick was refused.
  - Confirming with the tick made K-021 current, closed R-2, and dropped the Electronics bell to 2 and the Soldering bell to 1.
  - An empty request was refused. A new request for EL-06 flagged its cards and raised the hall bell.
  - The history read: revision 1 current, revision 1 out of date, revision 2 replace paper, revision 2 current.
- **The STOP card, in the browser, 15 December.** The interim-card checks of 14 December no longer apply; these replaced them.
  - K-116 under R-1 read "Needs update" with "The board changed: a STOP card hangs at the positions", the board, the request and "Update the card so the STOP card can be replaced with the new one". It has no button to print a STOP card.
  - After revision 2 was saved, the confirmation read "STOP card taken down at every position, the new card hangs". Confirming made the card "Current".
  - The history read, newest first: current, replace paper, "Board changed, STOP card hangs", current.
  - **Requests by station, 15 December.** Choosing Electronics listed its nine stations, and choosing Testing listed its two boards, EL-05 and EL-06, with 3 cards each. A request for EL-05 at Testing flagged those 3 cards only: EL-05 cards at Board intake, Component fitting and Calibration stayed current. The requests table now has a "Where" column (hall › station).
  - On the **Requests** tab the **Board replaced** button was hidden, appeared after the STOP-card tick, and hid again when the tick was removed. A request for TX-02 with the tick was saved, and its progress read "1. Board changed, STOP cards up · 2. Updated 0/1 · 3. Paper replaced 0/1".
  - The large tick box was checked in code only; no screenshot of it was looked at.
- **Near-miss notes, in the browser, 14 December.** Soldering, Testing and Lathe each linked to one open note. (The review-date checks of that day no longer apply: review dates were removed on 15 December.)
  - A note of a few letters was refused. A note naming "14:30" and the night shift was refused, and the text stayed in the box. A plain note was saved with the card and "2026-12" only.
  - The notes page for Testing then showed two notes, and marking one as dealt with greyed it out.
  - The **Report** tab showed Woodcraft with 2.1 days for R-4.
- **Layout.** No horizontal overflow at 375 px on the halls, card and positions screens. The two tables on the Cards and Requests tabs scroll inside their panel on a phone.
- **Not tested:** real printing (the card print layout exists but was not printed on paper), a screen reader, Safari or Firefox, a touch device, and anyone from NPE using it.

## Open points for the team

1. **Responsible is a role, not a name.** Described as a team decision of 14 December 2026, but not yet recorded: see [`decisions.md`](../decisions.md). The mockups showed a name on each station ("Responsible: Mira", in Ukrainian). The prototype shows only the role ("Responsible: setup technician") and stores no names, because Eira Lund accepted cards as "equipment, not elves" provided the owner is a role (`EIR-14`).
2. **Workers in positions.** Since 15 December 2026 each station lists its positions and the elf in each: an ID, years of experience and the language they read, never a name. The station's role picks those elves from a list of free elves sorted by the station they worked most (R1-49). This is a list of individual elves, which runs into the rule that nothing tracks or ranks individual elves (company §6). Eira's first answer to storing which station each elf worked was no (`EIR-23`), Saga would not want Elf People to record which elf speaks which language (`SAG-36`), and Eira said an elf's prior seasons in front of a lead is not approved by default (`EIR-11`, group round). Since 15 December the pre-season questionnaire fills this list, and adds an email or a postal address (the elf picks one, since 16 December) and a preferred station to each worker, so a worker now points to one elf or one home (`EIR-31`). It reverses part of R1-19; R1-45 says what the Council would need to see first.
3. **Workplaces.** Since 15 December a station has positions again, each holding at most one elf (`position` in the schema). Every paper card of a station is still assumed to hang at every position, which is why STOP cards go up "at every position". If cards hang at particular positions, the schema needs a link between them.
4. **No owner, no flow.** Two stations outside Electronics show "No responsible assigned". Nobody asked could name an owner of station cards today (`P-06`). The prototype shows the gap, but it cannot fill it.
5. **A STOP card on every station.** Since 15 December the demo hangs a STOP card on every station, not only on hazardous ones, so the demo no longer marks which stations are hazardous. Whether a STOP card on a harmless station is worth the stopped work is not asked of anyone yet.
6. **The STOP card on paper.** The demo assumes mechanics keep a stack of generic STOP cards, so a STOP card names no station's role to ask. STOP cards have to be at hand before a change arrives, and the night shift has to see them (`HAL-57`). The prototype has no night view.
8. **Notes on small stations.** On a station with one or two benches, even a month and a card may point to one elf. Whether near-miss notes are acceptable there is the Council's call (`EIR-14`, `EIR-21`). The report shows small counts as they are, because no minimum group size is set (`EIR-05`).
9. **Where change requests come from.** Nobody asked could describe a notice of a board revision reaching the hall (`P-06`). Since 15 December the prototype assumes the mechanic who changes the board files it and hangs the STOP cards. Nobody at NPE has said mechanics would do this, and the team has not decided it.
10. **One request, one station.** Since 15 December a request flags a board's cards at one station only, at Bohdan's request. If the same board is used at other stations, their cards stay "Current" until someone files a request there too. Nothing in the demo warns about those stations, and nobody can count how many stations a revision touches (`HAL-17`).

## How the captures were made

Headless Chrome, driven through the DevTools protocol, with each screen opened at its own route on fresh demo data, with the viewport set exactly (1280 px or 390 px wide).
