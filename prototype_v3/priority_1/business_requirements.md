# Priority 1: business requirements for station card replacement

> **Status:** draft by Claude Code, 14 December 2026. The team has not reviewed it. No NPE stakeholder has approved any requirement here. Each one rests on a problem in [`knowledge/problems.md`](../../knowledge/problems.md) or on a condition a stakeholder stated, cited by ID, and a requirement that leans on a weak claim says so. The only team decision behind it is that whoever answers for a card is a role ([`proposals/README.md`](../../proposals/README.md#where-this-stands): described as a team decision of 14 December 2026 but not yet recorded). Updated the same day against the 10 December Gate 1 pack ([`gate-1-pack.md`](../gate-1-pack.md)), which the team has not adopted either: R1-31 to R1-36 come from it, and section 1 says what was taken and what was not. On 15 December 2026, at a teammate's request, Claude Code built the missing parts of the prototype and changed the Prototype column to match what was then tested in the browser; the team has not reviewed that either.

Priority 1 is the smallest thing worth building. When a board changes, the card at the station has to follow: quickly, visibly, and with someone in a role answering for it. That is problem [`P-06`](../../knowledge/problems.md#p-06-nobody-asked-could-name-an-owner-of-station-cards-or-revision-notices-so-out-of-date-guidance-stays-in-use). The working prototype is [`../app/index.html`](../app/index.html). Who has the problem, why it matters, the hypothesis and the measures are in [`../app/README.md`](../app/README.md) and are not repeated here.

A wider draft, `proposals/business-requirements.md` (not in this repo or its Git history), covers all fifteen problems for a different design (the Hall Desk). Its BR-B5, BR-B7, BR-B8 and BR-B9 overlap with this file. The team has not chosen between the two.

## 1. How this follows the 10 December Gate 1 pack

The pack's first priority, "Station knowledge has no owner", grouped three problems: no owner of cards or revision notices (`P-06`), guidance at the bench that is stale and hard to use (`P-05`), and no record of near misses (`P-10`). This file is that priority cut down to the card flow, with what the pack added.

| In the pack | Here |
|---|---|
| One record per station: the current card version, an owner role and a review date | R1-01, R1-02 and R1-17. The review date is new: R1-31 |
| A revision change raises a notice to the hall and a new card is printed; the old card is flagged as superseded | R1-05 to R1-12. The old card is flagged by the "needs update" status, and on a hazardous station it comes down at once (R1-08), which the pack did not have |
| Anonymous near-miss notes per station, read only by the station's role, used only to fix the station | R1-32, with Eira's condition that a note cannot identify anyone by shift and station (`EIR-14`) |
| The output is printed cards, because the floor has no screens | R1-26 |
| Pilot on Glowbot board stations in Electronics, February to August | R1-33 |
| Measures: days from a revision change to the right card at the station; share of cards with an owner role and a review date; near-miss notes per hall | R1-34. The measures themselves are listed once, in [`../app/README.md`](../app/README.md#how-we-will-measure-success) |
| Data stays in the North Pole data centre; new tools run beside the frozen systems | R1-27 and R1-35 |
| Keep each fix under €50,000 | R1-36 |
| Mrs. Claus decides ownership between departments, after the Night | Section 12, item 2 |

**Not taken from the pack:**
- **Incidents in an elf's first three weeks in a hall, season on season, as a measure.** The pack leaned on Saga's 58% (`SAG-08`). It is hers alone, a share of reported incidents only, and Bram had not checked it (`BRA-13`). The organisers' sample cannot reproduce it as she defined it (`DAT-12`, `DAT-13`). Priority 1 does not claim to move it.
- **"No dataset has been analysed yet" and the pack's other counts.** They were true on 10 December. Current figures and their limits are in [`knowledge/numbers.md`](../../knowledge/numbers.md).
- **Priorities 2 and 3 of the pack** (returners, veterans' succession). They stay outside priority 1 (section 11).

## 2. How to read the tables


- **Must** means priority 1 cannot be shown or piloted without it. **Should** means it is needed before a pilot on the floor, but not for the demo.
- **Prototype** says what the demo does today: **Done**, **Partly** or **Not built**.
- IDs are never reused. R1-31 to R1-36 were added later and sit in the section they belong to.

## 3. What the solution holds

| ID | Requirement | Why | Priority | Prototype |
|---|---|---|---|---|
| R1-01 | NPE's structure is held as hall → station → position, with no separate factory record, since there is one. Each station has its own boards and each board has its own cards. | A card is equipment at a station (`EIR-14`). ElfHR stops at hall and shift and holds no stations (brief §3, `SAG-01`), so the hall enters its own. | Must | Done (invented data) |
| R1-02 | Every card has a code, a board, a station, a revision number, a status and numbered steps. | The card and the whiteboard disagree until a new card is printed, and the elf trusts whichever they were shown last (`HAL-02`). A revision number makes the current card visible. | Must | Done |
| R1-03 | A card's status is exactly one of three: current, needs update, or paper to replace. | Keeps the flow simple enough to run on a busy shift (`HAL-57`). | Must | Done |
| R1-04 | Every change of status is written to the card's history, with its revision, time and request. No person is recorded. | Nobody keeps a list of the cards or their dates (`HAL-49`, `HAL-44`). A name kept behind a screen is still a name (`EIR-31`). | Must | Done |

## 4. When a board changes

| ID | Requirement | Why | Priority | Prototype |
|---|---|---|---|---|
| R1-05 | Anyone in an agreed role can file a change request for a board, saying what changed. | Nobody asked knew of a revision notice reaching the hall first. Boards just turn up at the bench (`HAL-35`, `BRA-15`, `TOV-03`). | Must | Done: only the roles on a list can file (keeper of the list: NPE; the demo's list is a guess) |
| R1-06 | A request marks every card for that board, on every station and in every hall, as needing an update. | Nobody can count how many stations a revision touches (`HAL-17`). | Must | Done |
| R1-07 | An out-of-date card cannot be printed. | Keeps a card that has stopped being true from being copied again (`SAN-08`). | Must | Done |
| R1-08 | When a request is filed for a station that has hazards, the old card comes down **at once** and an interim card goes up in its place: "do not guess, ask" plus the role to ask. It is never an empty hook. | "Between me flagging and that person walking over, a wrong card stays up. On a soldering station that's the time somebody gets hurt." An empty hook sends the elf back to the veteran (`HAL-51`, alone, reacting to a described design). Safety comes first (`SAN-11`). | Must | Done: six stations are marked hazardous in the demo data, with a print layout for the interim card and a red count until it is confirmed. No new revision can be written until the interim card is confirmed, by the station's role or the shift lead |
| R1-09 | A request closes by itself once every card it flagged is current again. | Shows when a change is really finished. | Must | Done |

## 5. Updating and replacing the card

| ID | Requirement | Why | Priority | Prototype |
|---|---|---|---|---|
| R1-10 | The role that answers for the station writes the new revision, and saving it raises the revision number. | An owner must have stood at the station and be told of revisions (`HAL-29`). Today Halvard writes cards alone and nobody checks them (`HAL-34`, `HAL-24`). | Must | Done: only the station's role can write it. The role is picked at the top of the page, in place of a sign-in |
| R1-11 | A new revision can be printed as soon as it is saved, and nothing holds back a corrected card. | "A station that's wrong is wrong now, not when the paperwork clears" (`HAL-57`, alone, reacting to a described design). | Must | Done |
| R1-12 | The replacement is confirmed by hand, only after the new revision is saved, and only with a tick that the old card is gone from every position. Confirming takes one step. | Nobody stops to fill in a slip on a busy shift (`HAL-57`). Checking a corrected card is nobody's job today (`BRA-41`). | Must | Done: only the station's role confirms |
| R1-13 | The night shift can see which cards changed during the day, without a screen at the bench. | Night crews can arrive to an empty hook while the note sits in an office tray (`HAL-57`). Halvard could not say what nights receive (`HAL-21`). | Should | Done: a printed sheet per hall for the shift handover lists cards changed in the last day and cards still waiting, with what to do at each. Not tried with a night shift |

## 6. Seeing what waits

| ID | Requirement | Why | Priority | Prototype |
|---|---|---|---|---|
| R1-14 | Each hall shows a bell with the number of its open board requests, and each station shows one with the number of its cards not current. | Today Bram learns that a card was wrong when an elf does something the wrong way round (`BRA-20`). | Must | Done |
| R1-15 | One list shows every card waiting for action across the factory, split into "update the card" and "replace the paper", with the station and the role. | Quality wants rapid notice of changed boards (`TOV-02`, group round only). | Must | Done |
| R1-16 | A station with no role shows "not assigned", and its cards cannot leave "needs update". | Nobody asked could name an owner (`BRA-20`, `SAN-13`, `MRS-01`). The gap must be visible, not hidden. | Must | Done: "not assigned" is shown, and nobody can write a new revision, so the cards stay at "needs update". The shift lead can still hang an interim card |
| R1-31 | Every card carries the date of its next review. The station's role sees, in the hall office, which cards are past it. A review that finds nothing wrong renews the date without a new revision. | Nobody checks a card before it goes up (`HAL-24`), and cards are not always dated, so they cannot be compared (`HAL-44`). Shown an owner by role and review dates that expire, Pip said that is more than most Hollow pages have (`PIP-16`, a reaction, not an approval). How often to review, and whose hours pay for it, is not set (R1-20). | Should | Done: a six-month period (the demo's guess), a review form with a tick that only the station's role can confirm, a count on the station tile and a list on the Картки tab |

## 7. People, roles and privacy

| ID | Requirement | Why | Priority | Prototype |
|---|---|---|---|---|
| R1-17 | Whoever answers for a station is shown and stored as a role, never as a named elf. | Team decision of 14 December 2026. Cards are equipment, not elves, if the owner is a role (`EIR-14`). | Must | Done |
| R1-18 | Nothing records which elf read, printed, confirmed or followed a card. No count is kept per bench, per shift or per elf. | Nothing may track or rank individual elves (company §6, brief §8). A per-bench count points at a person (`EIR-21`). | Must | Done (nothing is recorded; the role picked at the top of the page is not stored) |
| R1-19 | No list of elves, no surveys and no data from ElfHR. | Eira's first answer to storing which stations each elf worked was no (`EIR-23`). The mockups' "ельфи" and "анкети" tabs are out of scope. | Must | Done (not built) |
| R1-20 | The role that confirms cards has rostered hours outside October, and the say to pull a wrong card the same day. | Bram's conditions (`BRA-23`). Halvard will do it only if it counts as his job (`HAL-42`). Without this the flow does not run. | Should (before a pilot) | Outside the tool: an NPE decision |

## 8. Content on the card

| ID | Requirement | Why | Priority | Prototype |
|---|---|---|---|---|
| R1-21 | A card says how to check a board's marking, and never what a revision means or whether a board is a reject. | A card that says what a revision means is wrong the day a new batch arrives (`HAL-37`). Calling a board a reject needs qualified review (`HAL-16`). | Must | Partly: the author ticks that the card says how to check the marking, and a step that says what a revision "means" (in any of the three languages) is refused. Whether a step calls a board a reject is not checked |
| R1-22 | Anything that can hurt someone or depends on the machine points to a person, not to paper. | Mira would not trust from paper anything that can hurt someone (`MIR-20`). A soldering card shows pre-switch-on checks and what to do when something smells wrong (`HAL-23`). | Must | Partly: every card of a hazardous station shows and prints a fixed "stop and call <role>" line in its language, and the author ticks that hazards point to a person. The tool cannot judge which steps need a person |
| R1-23 | Every language of a card has the same number of steps as the original. | Keeps translations in step with the original. | Must | Done |
| R1-24 | A translation goes up only after a reader who knows the language and the station has checked it, with the dated original beside it. Hazard text is not translated until a reader exists. | Saga's condition (`SAG-36`). Nobody checks translated safety wording today (`HAL-58`). Who could do it is open ([`OQ-33`](../../knowledge/open-questions.md#oq-33-who-could-check-a-translated-safety-instruction)). | Should | Done: a new revision sets each translation back to unchecked. A reader role for that language sees the dated original beside it and confirms. An unchecked translation does not print, and on a hazardous station the original is shown in its place. The reader roles are placeholders until `OQ-33` is answered |
| R1-25 | The printed card is readable with gloves on at arm's length, and shows its code, revision and print date. | Halvard's condition for a soldering card (`HAL-23`). Undated cards cannot be compared (`HAL-44`). | Must | Partly: the print layout shows the code, revision and its date in large type, larger steps, and the print date, but no real print was tested |

## 9. Near misses at a station

| ID | Requirement | Why | Priority | Prototype |
|---|---|---|---|---|
| R1-32 | Anyone can leave a near-miss note against a card, in the hall office, without a name. The note keeps the card and the month, never the shift, the time of day or who wrote it. Only the station's role reads the text, and only to fix the card. Counts leave the tool only by hall and month. | Nobody asked has seen a near-miss form or been asked to log one (`HAL-24`, `BRA-15`), and a near miss from a stale card went unlogged (`HAL-11`). Eira: cards are equipment, not elves, provided near-miss notes cannot identify anyone by shift timing and single station (`EIR-14`). Whether a note on a station with one bench still points to one elf is for the Council to judge (R1-30). | Should | Done: the note form under each card refuses a time or a shift in Ukrainian, English or Polish, and the notes page and its link show only to the station's role (picked at the top of the page, not a sign-in) |

## 10. Running it at NPE

| ID | Requirement | Why | Priority | Prototype |
|---|---|---|---|---|
| R1-26 | The tool runs in the hall office. The bench gets paper only: no screens or phones at stations. | Benches have no screens, and phones stay in lockers (`HAL-10`, `MIR-16`). Eira, reacting to a described page, said nothing should bring phones closer to stations (`EIR-17`, `EIR-18`). | Must | Done (one web page, printing) |
| R1-27 | It touches no core system (FORGE, ElfHR, LISTA, StockKeeper) and needs no change during the season freeze. | The freeze from 1 December (company §6). Pip said a small app in a hall office that touches no core system does not need the freeze sign-off (`PIP-17`, his conditions, not an approval). | Must | Done |
| R1-28 | Before a pilot, NPE names where it is hosted, who looks after it in January and who owns it afterwards. | Pip's conditions (`PIP-17`, `PIP-29`). | Should | Not decided |
| R1-29 | Any technical log holds nothing that points to an elf, is kept briefly, and is written down for the Council. | Eira's conditions for a log (`EIR-18`). | Should | The prototype keeps no log |
| R1-30 | The Works Council sees the stored fields, the readers and the design before launch. | Eira: the Council reviews the concrete design first (`EIR-14`, `EIR-05`). | Should | Not done |
| R1-33 | The first pilot covers the Electronics stations that work with Glowbot boards, between February and August, with nothing on the live floor before the Night. | Halvard would not rank stations but put anything with a Glowbot board first, because those boards have had revisions (`HAL-27`, group). Bram named Glowbot boards as his worry (`BRA-16`, group). February to August is quieter, though veterans still need cover (`BRA-17`, group). Live stations are off limits before the Night (brief §7, `BRA-06`). | Should | Partly: the demo data has one Glowbot board, EL-03, at Паяння |
| R1-34 | The tool can produce, by hall and month only, the counts the measures need: days from a request to the paper replaced, requests open with no role, stations with a role, cards past their review date, and near-miss notes. | The measures are in [`../app/README.md`](../app/README.md#how-we-will-measure-success). No count per bench, shift or elf (`EIR-21`). | Should | Done: the Звіт tab, by hall and month, with no minimum group size applied because none is set (`EIR-05`) |
| R1-35 | It runs in the North Pole data centre or on a hall office PC inside NPE's network, and sends nothing to an outside service. | Data stays in the North Pole data centre unless Helga approves otherwise (company §6). Pip said the same of any new tool (`PIP-14`, `PIP-20`, both group). Helga would want to see anything that leaves (`HEL-02`). | Must | Done (one file, no network calls) |
| R1-36 | The build and its first season cost under €50,000, and before a pilot NPE names whose budget pays and who signs. | Over €50,000 needs Edwin (company §6). Below that nobody is named: Edwin assumes the owner of the budget decides (`EDW-01`, group), and Santa referred the question to his heads of department (`SAN-19`). Edwin would want total cost beyond the first build and who pays next year (`EDW-01`). | Should | Not decided |

## 11. Not in priority 1

- Returner placement, the classroom course, late starters, veterans' teaching hours, early leavers, incident review, measuring how fast elves work alone, and LISTA. These are `P-01` to `P-04` and `P-07` to `P-15`. Priority 1 does not claim to touch them.
- Deciding who files board requests. Nobody could name who decides revisions or announces them (`TOV-02`, `TOV-03`), so this is NPE's decision.
- Deciding who owns the cards. Bram declined to name an owner (`BRA-20`). Santa points to Bram (`SAN-13`). Mrs. Claus will not decide this season (`MRS-01`).

## 12. Open before a pilot

1. **R1-08, the interim card, is built and enforced but not tried on the floor.** Open: who decides which stations are hazardous, and whether interim cards are kept ready in the hall office so they can go up within minutes. A card that only prints on demand may arrive too late (`HAL-57`).
2. **Who owns the cards.** Mrs. Claus decides ownership between departments, and will not take it this season (`MRS-01`). Before deciding she wants to hear from the halls and from Quality who writes the cards today, who reads them at the bench, what has gone wrong when one was out of date, and what the owner would give up (`MRS-02`). Bringing her that is the team's next ask, as it was in the pack.
3. Which role, in which hall, gets the rostered hours (R1-20). This is Bram's decision (`SAN-13`).
4. Whether a card hangs at every position of its station, or only at some. The schema assumes every position.
5. Who reads each language (R1-24, `OQ-33`).
6. How often a card is reviewed (R1-31), and whether near-miss notes (R1-32) are acceptable to the Council at all on small stations.
7. Whose budget pays, and who signs below €50,000 (R1-36).
8. Which roles may file board requests (R1-05). The prototype's list is a guess.
9. A real sign-in by role. The prototype's role picker shows the rules but stops nobody, and a role is not tied to a hall.
