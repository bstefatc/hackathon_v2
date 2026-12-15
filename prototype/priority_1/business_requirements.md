# Priority 1: business requirements for station card replacement

> **Status:** draft by Claude Code, 14 December 2026. The team has not reviewed it. No NPE stakeholder has approved any requirement here. Each one rests on a problem in [`knowledge/problems.md`](../../knowledge/problems.md) or on a condition a stakeholder stated, cited by ID, and a requirement that leans on a weak claim says so. The only team decision behind it is that whoever answers for a card is a role, described as a team decision of 14 December 2026 but not recorded (`decisions.md` does not exist yet). Updated the same day against the 10 December Gate 1 pack (`git show 15161b1:prototype/gate-1-pack.md`; the file in `prototype/` was rewritten on 15 December 2026), which the team has not adopted either: R1-31 to R1-36 come from it, and section 1 says what was taken and what was not. Revised by Claude Code on 15 December 2026, at Bohdan's request, against the rewritten pack ([`../gate-1-pack.md`](../gate-1-pack.md)) and the prototype as it stands: workers replace positions (R1-01), the workers list breaks R1-19, languages follow the workers (R1-23), the Glowbot board is at six stations (R1-33), and citation limits were added. Revised again the same day after two independent agent reviews (citations; prototype and sibling documents). Not reviewed by the team.

Priority 1 is the smallest thing worth building. When a board changes, the card at the station has to follow: quickly, visibly, and with someone in a role answering for it. That is problem [`P-06`](../../knowledge/problems.md#p-06-nobody-asked-could-name-an-owner-of-station-cards-or-revision-notices-so-out-of-date-guidance-stays-in-use). The working prototype is [`../app/index.html`](../app/index.html). Who has the problem, why it matters, the hypothesis and the measures are in [`../app/README.md`](../app/README.md) and are not repeated here. This file is priority 1 of the Gate 1 pack ([`../gate-1-pack.md`](../gate-1-pack.md#priority-1--station-cards-follow-the-board)); the pack's priority 2, the station guide, has its own requirements in [`../repeat_interruptions/business_requirements.md`](../repeat_interruptions/business_requirements.md).

A wider draft, `proposals/business-requirements.md` (not in this repo or its Git history), covers all fifteen problems for a different design (the Hall Desk). Its BR-B5, BR-B7, BR-B8 and BR-B9 overlap with this file. The team has not chosen between the two.

## 1. How this follows the Gate 1 pack

**The pack as rewritten on 15 December 2026.** [`../gate-1-pack.md`](../gate-1-pack.md) now describes the prototype. Its priority 1, "Station cards follow the board", is this file. Its table of what the demo solves maps here as follows: revision notice to the hall, R1-05 and R1-06; a wrong card staying up, R1-07 and R1-08; nobody checking a corrected card, R1-10 to R1-12 and R1-20; near misses, R1-32; languages, R1-23 and R1-24; ownership, R1-16 and section 11. The pack's asks (who owns the cards, which role gets the hours, a Council look, whether the workers list stays) are the open points in section 12; who decides revisions is in section 11. The ask to agree that the demo covers the card flow and the station guide is the team's, not a requirement. The returners priority was dropped from the pack because the prototype does not use it.

**The 10 December pack** (`git show 15161b1:prototype/gate-1-pack.md`). Its first priority, "Station knowledge has no owner", grouped three problems: no owner of cards or revision notices (`P-06`), guidance at the bench that is stale and hard to use (`P-05`), and no record of near misses (`P-10`). This file is that priority cut down to the card flow, with what the pack added.

| In the pack | Here |
|---|---|
| One record per station: the current card version, an owner role and a review date | R1-01, R1-02 and R1-17. The review date is new: R1-31 |
| A revision change raises a notice to the hall and a new card is printed; the old card is flagged as superseded | R1-05 to R1-12. The old card is flagged by the "needs update" status, and the mechanic replaces it at once with a STOP card on every station (R1-08), which the pack did not have |
| Anonymous near-miss notes per station, read only by the station's role, used only to fix the station | R1-32, with Eira's condition that a note cannot identify anyone by shift and station (`EIR-14`) |
| The output is printed cards, because the floor has no screens | R1-26 |
| Pilot on Glowbot board stations in Electronics, February to August | R1-33 |
| Measures: days from a revision change to the right card at the station; share of cards with an owner role; near-miss notes per hall | R1-34. The measures themselves are listed once, in [`../app/README.md`](../app/README.md#how-we-will-measure-success) |
| Data stays in the North Pole data centre; new tools run beside the frozen systems | R1-27 and R1-35 |
| Keep each fix under €50,000 | R1-36 |
| Mrs. Claus decides ownership between departments, after the Night | Section 12, item 2 |

**Not taken from the pack:**
- **Incidents in an elf's first three weeks in a hall, season on season, as a measure.** The pack leaned on Saga's 58% (`SAG-08`). It is hers alone, a share of reported incidents only, and Bram had not checked it (`BRA-13`). The organisers' sample has no incident that mentions a card or a revision (`DAT-12`). Priority 1 does not claim to move it.
- **"No dataset has been analysed yet" and the pack's other counts.** They were true on 10 December. Current figures and their limits are in [`knowledge/numbers.md`](../../knowledge/numbers.md).
- **Priorities 2 and 3 of the 10 December pack** (returners, veterans' succession). They stay outside priority 1 (section 11). Part of priority 3 became the station guide.

## 2. How to read the tables


- **Must** means priority 1 cannot be shown or piloted without it. **Should** means it is needed before a pilot on the floor, but not for the demo.
- **Prototype** says what the demo does today: **Done**, **Partly**, **Not built**, **Not done** (built, then removed or changed), **Not met** (the demo now runs against it), **Not enforced** (possible but not checked), or, for decisions outside the tool, **Not decided**.
- IDs are never reused. R1-31 to R1-36 were added later and sit in the section they belong to.

## 3. What the solution holds

| ID | Requirement | Why | Priority | Prototype |
|---|---|---|---|---|
| R1-01 | NPE's structure is held as hall → station, with no separate factory record, since there is one. A board can be used at several stations, and each station has its own cards for each board it uses. | A card is equipment at a station (`EIR-14`). ElfHR stops at hall and shift and holds no stations (brief §3, `SAG-01`), so the hall enters its own. | Must | Done (invented data). Since 15 December 2026 positions were replaced by workers ([`../domain-schema.sql`](../domain-schema.sql)). The schema says one worker per workplace, but the demo gives Board intake four workers on two workplaces so that it reads Polish and French. This breaks R1-19 |
| R1-02 | Every card has a code, a board, a station, a revision number, a status and numbered steps. | The card and the whiteboard disagree until a new card is printed, and the elf trusts whichever they were shown last (`HAL-02`). A revision number makes the current card visible. | Must | Done |
| R1-03 | A card's status is exactly one of three: current, needs update, or paper to replace. | Keeps the flow simple enough to run on a busy shift (`HAL-57`). | Must | Done |
| R1-04 | Every change of status is written to the card's history, with its revision, time and request. No person is recorded. | Nobody keeps a list of the cards (`HAL-49`, `BRA-20`), and cards are not always dated (`HAL-44`). A name kept behind a screen is still a name (`EIR-31`). | Must | Done |

## 4. When a board changes

| ID | Requirement | Why | Priority | Prototype |
|---|---|---|---|---|
| R1-05 | Anyone in an agreed role can file a change request for a board, saying what changed. | Boards just turn up at the bench (`HAL-35`). Bram and Tove could name no step that announces a revision (`BRA-15`, `TOV-03`, group rounds). `P-06` grades this Repeated. | Must | Done |
| R1-06 | A request marks every card for that board, on every station and in every hall, as needing an update. | Halvard could not count how many stations a revision touches (`HAL-17`, group round). | Must | Not done: since 15 December 2026, at Bohdan's request, a request flags the board's cards at one chosen station only; other stations with the same board are not warned |
| R1-07 | An out-of-date card cannot be printed. | Keeps a card that has stopped being true from being copied again (`SAN-08`). | Must | Done |
| R1-08 | When a board changes, the mechanic who changes it takes the old card down **at once** on every station and hangs a STOP card in its place (changed from hazardous stations only on 15 December 2026, at Bohdan's request): "do not guess, ask". A STOP card from the stack names no role. It is never an empty hook. | "Between me flagging and that person walking over, a wrong card stays up. On a soldering station that's the time somebody gets hurt." An empty hook sends the elf back to the veteran (`HAL-51`, alone, reacting to a described design). Against it: Bram called a Stop Card "a good idea on paper" but left which stations get one to setup technicians and Quality (`BRA-44`, alone, reacting to a scenario), and warned that sending elves to a person idles stations in October (`BRA-46`). Halvard would not stop the whole floor for one stale card (`HAL-66`), and said a new elf in October with the lead busy will not pull a card (`HAL-60`). STOP cards on every station, and the mechanic's part, were not put to anyone at NPE ([README open points 6 and 9](../README.md#open-points-for-the-team)). | Must | Done: a STOP card on every station from the mechanic's ready stack; the request button appears only after the STOP-card tick; since 15 December no station is marked hazardous |
| R1-09 | A request closes by itself once every card it flagged is current again. | Shows when a change is really finished. | Must | Done |

## 5. Updating and replacing the card

| ID | Requirement | Why | Priority | Prototype |
|---|---|---|---|---|
| R1-10 | The role that answers for the station writes the new revision, and saving it raises the revision number. | An owner must have stood at the station and be told of revisions (`HAL-29`, group round). On his last change Halvard wrote the card himself and nobody checked it but him (`HAL-34`, alone); the lead may glance at a card (`HAL-24`). | Must | Partly: saving raises the revision and moves the card to "replace the paper", but anyone the demo lets open the station can save it, including at a station with no role (see R1-16) |
| R1-11 | A new revision can be printed as soon as it is saved, and nothing holds back a corrected card. | "A station that's wrong is wrong now, not when the paperwork clears" (`HAL-57`, alone, reacting to a described design). | Must | Done |
| R1-12 | The replacement is confirmed by hand, only after the new revision is saved, and only with a tick that the STOP card is down and the new card hangs at every position. Confirming takes one step. | Nobody stops to fill in a slip on a busy shift (`HAL-57`, alone, reacting to a described design). Checking a corrected card is nobody's job today (`BRA-41`). | Must | Done |
| R1-13 | The night shift can see which cards changed during the day, without a screen at the bench. | Night crews can arrive to an empty hook while the note sits in an office tray (`HAL-57`). Halvard could not say who covers nights or what they receive (`HAL-21`, `HAL-02`). | Should | Not built |

## 6. Seeing what waits

| ID | Requirement | Why | Priority | Prototype |
|---|---|---|---|---|
| R1-14 | Each hall shows a bell with the number of its open board requests, and each station shows one with the number of its cards not current. | Today Bram learns that a card was wrong when an elf does something the wrong way round (`BRA-20`). | Must | Done |
| R1-15 | One list shows every card waiting for action across the factory, split into "update the card" and "replace the paper", with the station and the role. | Quality cares about changed boards for batch release and wants rapid notice if a wrong card hurts someone (`TOV-02`, group round only). | Must | Done |
| R1-16 | A station with no role shows "not assigned", and its cards cannot leave "needs update". | Nobody asked could name an owner (`BRA-20`, `SAN-13`, `MRS-01`). The gap must be visible, not hidden. | Must | Partly: "not assigned" is shown, but the flow is not blocked |
| R1-31 | Every card carries the date of its next review. The station's role sees, in the hall office, which cards are past it. A review that finds nothing wrong renews the date without a new revision. | Nobody checks a card before it goes up (`HAL-24`), and cards are not always dated, so they cannot be compared (`HAL-44`). Shown an owner by role and review dates that expire, Pip said that is more than most Hollow pages have (`PIP-16`, a reaction, not an approval). How often to review, and whose hours pay for it, is not set (R1-20). | Should | Not done: built on 14 December, removed from the prototype on 15 December 2026 at Bohdan's request |

## 7. People, roles and privacy

| ID | Requirement | Why | Priority | Prototype |
|---|---|---|---|---|
| R1-17 | Whoever answers for a station is shown and stored as a role, never as a named elf. | Described as a team decision of 14 December 2026, not yet recorded. Cards are equipment, not elves, if the owner is a role (`EIR-14`). | Must | Done |
| R1-18 | Nothing records which elf read, printed, confirmed or followed a card. No count is kept per bench, per shift or per elf. | Nothing may track or rank individual elves' productivity (company §6), and any use that could identify or assess an elf needs the Works Council and Elf People (brief §8). A per-bench count points at a person (`EIR-21`, her position on a description). | Must | Done (nothing is recorded) |
| R1-19 | No list of elves, no surveys and no data from ElfHR. | Eira's first answer to storing which stations each elf worked was no (`EIR-23`, a reaction to a teammate's design, not a Council decision). Saga would not want Elf People to start recording which elf speaks which language (`SAG-36`). The mockups' "surveys" tab is out of scope. | Must | **Not met since 15 December 2026:** each station lists its workers by ID, years of experience and language, with no name and no ElfHR data. No surveys. Whether the list stays is an open team decision (section 12) |
| R1-20 | The role that confirms cards has rostered hours outside October, and the say to pull a wrong card the same day. | Bram's conditions (`BRA-23`). Halvard would work on cards February to August if it is his job and someone covers what he sets down (`HAL-27`, group round), but he will not be "the owner of a pile of pages" (`HAL-42`). Without this the flow does not run. | Should (before a pilot) | Outside the tool: an NPE decision |

## 8. Content on the card

| ID | Requirement | Why | Priority | Prototype |
|---|---|---|---|---|
| R1-21 | A card says how to check a board's marking, and never what a revision means or whether a board is a reject. | A card that says what a revision means is wrong the day a new batch arrives (`HAL-37`); a card can say which revision is which, by the markings (`HAL-47`, alone). Calling a board a reject needs qualified review (`HAL-16`). | Must | Not enforced: steps are free text |
| R1-22 | Anything that can hurt someone or depends on the machine points to a person, not to paper. | Mira would not trust from paper anything that can hurt someone (`MIR-20`). A soldering card shows pre-switch-on checks and what to do when something smells wrong (`HAL-23`). | Must | Not enforced |
| R1-23 | A card comes in English and in every language its station's workers read, and every language has the same number of steps as the original. | Saga puts new seasonals whose first language is neither English nor German at about 30%, her estimate (`SAG-07`, `P-08`). Equal steps keep translations in step with the original. | Must | Done: the station's languages follow its workers (English, Polish, Ukrainian, French in the demo data). Text the demo has no translation for is a copy of the English |
| R1-24 | A translation goes up only after a reader who knows the language and the station has checked it, with the dated original beside it. Hazard text is not translated until a reader exists. | Saga's condition (`SAG-36`). Nobody checks translated safety wording today (`HAL-58`). Who could do it is open ([`OQ-33`](../../knowledge/open-questions.md#oq-33-who-could-check-a-translated-safety-instruction)). | Should | Not built |
| R1-25 | The printed card is readable with gloves on at arm's length, and shows its code, revision and print date. | Halvard's condition for a soldering card (`HAL-23`). Undated cards cannot be compared (`HAL-44`). | Must | Partly: the print layout shows code, revision and date, but no real print was tested |

## 9. Near misses at a station

| ID | Requirement | Why | Priority | Prototype |
|---|---|---|---|---|
| R1-32 | Anyone can leave a near-miss note against a card, in the hall office, without a name. The note keeps the card and the month, never the shift, the time of day or who wrote it. Only the station's role reads the text, and only to fix the card. Counts leave the tool only by hall and month. | Nobody asked has seen a near-miss form or been asked to log one (`HAL-24`, `BRA-15`), and a near miss from a stale card went unlogged (`HAL-11`). Eira: cards are equipment, not elves, provided near-miss notes cannot identify anyone by shift timing and single station (`EIR-14`). Whether a note on a station with one bench still points to one elf is for the Council to judge (R1-30). | Should | Partly: notes keep the card, the month and the text, and a notes page per station lists them. A clock time or a named shift is refused, but other time words and names are not filtered. There is no sign-in: the demo's "Working as" switch opens the notes page to the halls administrator and the hall responsible, not to the station's role |

## 10. Running it at NPE

| ID | Requirement | Why | Priority | Prototype |
|---|---|---|---|---|
| R1-26 | The tool runs in the hall office. The bench gets paper only: no screens or phones at stations. | Benches have no screens, and phones stay in lockers (`HAL-10`, `MIR-16`). Eira would not want a break-area page to bring phones closer to the stations (`EIR-18`, her view, not a Council decision). | Must | Done (one web page, printing) |
| R1-27 | It touches no core system (LISTA, FORGE, StockKeeper, Compass, and ElfHR) and needs no change during the season freeze. | The freeze from 1 December covers the first four (company §6). Pip said a small app in a hall office that touches no core system does not need the freeze sign-off (`PIP-17`, his conditions, not an approval). | Must | Done |
| R1-28 | Before a pilot, NPE names where it is hosted, who looks after it in January and who owns it afterwards. | Pip's conditions (`PIP-17`, `PIP-29`). | Should | Not decided |
| R1-29 | Any technical log holds nothing that points to an elf, is kept briefly, is used for security only, and is written down for the Council. | Eira's conditions for a log (`EIR-18`); the Council has not discussed logs. | Should | The prototype keeps no log of its own, but its font requests to Google (R1-35) can be logged outside NPE |
| R1-30 | The Works Council sees the stored fields, the readers and the design before launch. | Eira: the Council reviews the concrete design first (`EIR-14`, `EIR-05`). | Should | Not done |
| R1-33 | The first pilot covers the Electronics stations that work with Glowbot boards, between February and August, with nothing on the live floor before the Night. | Halvard would not rank stations but put anything with a Glowbot board first, because those boards have had revisions (`HAL-27`, group). Bram named Glowbot boards as his worry (`BRA-16`, group). Asked alone, Halvard named the soldering stations and did not mention Glowbot boards (`HAL-31`), so the choice is weak. February to August is quieter, though veterans still need cover (`BRA-17`, group); the window was put to them in the question. Live stations are off limits before the Night (brief §7, `BRA-06`). | Should | Partly: the Glowbot board, EL-03, has cards at six Electronics stations (Component fitting, Soldering, Flashing, Module assembly, Calibration, Board repair). Because of R1-06 one Glowbot revision needs six requests |
| R1-34 | The tool can produce, by hall and month only, the counts the measures need: days from a request to the paper replaced, requests open with no role, stations with a role, and near-miss notes. Cards past their review date were dropped on 15 December with R1-31. | The measures are in [`../app/README.md`](../app/README.md#how-we-will-measure-success). No count per bench, shift or elf (`EIR-21`). | Should | Partly: the Report tab gives stations with a role, open requests with no role and average days per hall over all time, and near-miss notes per hall and month; only the "Santa" viewer sees it. No minimum group size is applied because none is set (`EIR-05`); Eira wants the Council to set one before anything is built (`EIR-23`) |
| R1-35 | It runs in the North Pole data centre or on a hall office PC inside NPE's network, and sends nothing to an outside service. | Company §6 states the data-centre rule for family data under the Children's Data Charter; Pip applies it to any new tool (`PIP-14`, `PIP-20`, both group). Helga, asked alone, read her Charter as covering family data, and would want to see anything that leaves (`HEL-02`). | Must | Partly: one file, and no demo data is sent anywhere, but the page loads its fonts from Google Fonts, so every page open calls an outside service. System or local fonts would remove it |
| R1-36 | The build and its first season cost under €50,000, and before a pilot NPE names whose budget pays and who signs. | Over €50,000 needs Edwin (company §6). Below that nobody is named: Edwin assumes the owner of the budget decides (`EDW-01`, group), and Santa referred the question to his heads of department (`SAN-19`). Edwin would want total cost beyond the first build and who pays next year (`EDW-01`). | Should | Not decided |

## 11. Not in priority 1

- Repeat questions to the veteran and veterans' teaching (`P-05`, `P-07`). The station guide answers part of them, in its own requirements ([`../repeat_interruptions/business_requirements.md`](../repeat_interruptions/business_requirements.md)).
- Returner placement, the classroom course, late starters, early leavers, incident review, measuring how fast elves work alone, successors, and LISTA. These are `P-01` to `P-04`, `P-09` and `P-11` to `P-15`. Priority 1 does not claim to touch them, and the pack no longer carries the returners priority.
- Deciding who files board requests. Nobody could name who decides revisions or announces them (`TOV-02`, `TOV-03`), so this is NPE's decision.
- Deciding who owns the cards. Bram declined to name an owner (`BRA-20`). Santa, alone, points to Bram (`SAN-13`). Mrs. Claus will not decide this season (`MRS-02`, group).

## 12. Open before a pilot

1. **R1-08, the STOP card, is built but not tried on the floor.** Open: whether mechanics would hang STOP cards, whether a STOP card on a harmless station is worth the stopped work, and whether mechanics would keep a stack of STOP cards so they can go up within minutes. Nobody at NPE was asked; Halvard said spare cards today sit in drawers and aprons (`HAL-57`).
2. **Who owns the cards.** A gap between departments would normally land on Mrs. Claus, who has no rule for settling it (`MRS-01`), and she will not take it this season (`MRS-02`). Both were heard only in a group conversation. Before deciding she wants to hear from the halls and from Quality who writes the cards today, who reads them at the bench, what has gone wrong when one was out of date, and what the owner would give up (`MRS-02`). Bringing her that is the team's next ask, as it was in the pack.
3. Which role, in which hall, gets the rostered hours (R1-20). Santa, alone, said this is for Bram (`SAN-13`); Bram declined to name an owner (`BRA-20`).
4. Whether a card hangs at every workplace of its station, or only at some. The schema assumes every workplace, one worker each.
5. Who reads each language (R1-24, `OQ-33`).
6. Whether review dates come back (R1-31, removed from the prototype), and whether near-miss notes (R1-32) are acceptable to the Council at all on small stations.
7. Whose budget pays, and who signs below €50,000 (R1-36).
8. **One request, one station (R1-06).** Should one board change flag every station that uses the board? Today other stations stay "Current" with no warning.
9. **The workers list (R1-19).** Keep it, or go back to languages per station with no list of elves (`EIR-23`, `SAG-36`). This is an ask in the Gate 1 pack.
10. **A Works Council look** at the stored fields, the readers, the report and a minimum group size (R1-30, `EIR-05`, `EIR-23`). This is an ask in the Gate 1 pack.
