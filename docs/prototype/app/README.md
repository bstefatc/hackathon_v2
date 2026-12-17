# Station cards: the demo application

> **Status:** draft by Claude Code, 14 December 2026, for the demo of [`index.html`](index.html). The team has reviewed it. It describes a prototype built from the team's mockups, on invented data. No stakeholder has approved it. The team adopted the prototype on 17 December 2026 ([`decisions.md` D-03](../../decisions.md#d-03)), and decided on 14 December 2026 that whoever answers for a card is a role, not a named elf ([D-01](../../decisions.md#d-01)).

## Who has the problem

- **Elves who follow a card at a station.** Newcomers are affected most.
  - When an answer disagrees with the card, "the veteran wins" (`MIR-03`).
  - Mira said a laminated card is not always the latest version, and she can first learn of a change when someone corrects her after a mistake (`MIR-37`, `MIR-36`). She is one worker in Wrapping and Woodcraft.
- **Setup technicians, who fix cards alone.** On the last change on his row, Halvard wrote, laminated and taped up the new card himself, and nobody checked it but him (`HAL-34`).
- **Hall leads and the Head of Workshops.**
  - Each hall keeps its own cards, with no list and no sign-off.
  - Bram learns a card was wrong when an elf does something the wrong way round (`BRA-20`).
- **Quality.** Tove wants rapid notice of changed boards for batch release, but nobody has asked Quality to check cards (`TOV-02`). Tove was heard in a group round only.

The evidence comes mostly from one hall, Electronics, and from one technician's stations. This is problem [`P-06`](../../knowledge/problems.md#p-06-nobody-asked-could-name-an-owner-of-station-cards-or-revision-notices-so-out-of-date-guidance-stays-in-use).

## Why it matters

- **A card that stopped being true gets followed.**
  - Halvard finds an out-of-date card "when somebody follows one and it is wrong" (`HAL-39`).
  - A stale card once led to an incorrect setup that he caught before anyone was hurt (`HAL-11`). That is one account, given alone, and the near miss was never logged.
- **Nobody hears about a board change before the board arrives.** Nobody asked knew of a revision notice reaching the hall first. Halvard spotted the last change when the new boards turned up at his station (`HAL-35`, `BRA-15`, `TOV-03`). This claim is graded Repeated in `P-06`.
- **Nobody is given the job.**
  - "Mostly nobody, if I'm honest," said Halvard, about who checks a card (`HAL-24`).
  - Checking a corrected card is nobody's assigned job (`BRA-41`).
  - Santa does not know who holds it (`SAN-13`), and Mrs. Claus will not settle ownership this season (`MRS-01`).
- **It is what Santa named.** He would care that nobody gets hurt or does the work wrong "because a card said something that stopped being true" (`SAN-08`). Safety comes first (`SAN-11`).
- **The wiki will not cover it.** In Pip's audit, 61% of wiki pages had not been edited in three years and about 1,400 had no owner. The audit measured age and ownership, not accuracy (`PIP-01`). Pip said better search on top of that "just finds the stale ones faster" (`PIP-23`).

Nobody has counted how often a stale card is followed, or how many stations a revision touches (`HAL-17`, `HAL-39`).

## Our hypothesis

If every board change opens a visible request, the following should happen:
- the mechanic who changes the board takes the old card down at once and hangs a STOP card from a ready stack at every position;
- the request marks that board's cards at that station out of date;
- printing those cards is blocked;
- a bell stays on the station and the hall until a named role confirms that the paper at the station has been replaced.

Then a card should stay wrong for days rather than until someone follows it, and fewer elves should follow a card that no longer matches the board. This is untested. The prototype runs on invented data, and nobody at NPE has used it.

## How the prototype answers what we heard

| What we heard | What the demo does |
|---|---|
| No revision notice reaches the hall (`HAL-35`, `BRA-15`) | **Requests** tab. A change request names the hall, the station and the board, and flags that board's cards at that station. |
| The old card and the whiteboard disagree until a new card is printed (`HAL-02`). An out-of-date card is found only when it is followed (`HAL-39`) | A card whose board changed is marked "Needs update", and its print button is disabled. |
| "Between me flagging and that person walking over, a wrong card stays up." An empty hook sends the elf back to the veteran (`HAL-51`, alone, a reaction) | On every station, the mechanic who changes the board takes the old card down at once and hangs a STOP card from a ready stack. The **Board replaced** button appears only after a large tick that the STOP cards hang. Halvard spoke of soldering stations; every station and the mechanic are our design. |
| Nobody checks a corrected card (`HAL-24`, `BRA-41`) | The new revision has to be saved before the replacement can be confirmed. Confirming needs a tick that the old card was removed from every position. |
| Bram learns of wrong cards when an elf gets something wrong (`BRA-20`) | Bells on the hall and the station, and a **Cards** tab listing every card waiting for action. |
| Cards are equipment, not elves, if the owner is a role (`EIR-14`). A name kept behind a screen is still a name (`EIR-31`) | Each station shows a role. No names are stored, and nothing records who did what. |
| An owner must have stood at the station and be told of revisions (`HAL-29`) | The request reaches the station's role, and the card's history shows each step with its revision and request. |
| No near-miss form exists that anyone asked has seen (`HAL-24`, `BRA-15`). Near-miss notes must not identify anyone by shift and station (`EIR-14`) | An anonymous note under each card keeps only the card, the month and the text. Only the station's role reads it, and the **Report** tab counts notes by hall and month. |
| About 30% of new elves have another first language (`SAG-07`) | Each card is written in English, with Polish and Ukrainian versions, and every language must have the same steps. |

**What the demo does not fix:**
- **Who files a request.** Nobody could name who decides revisions or announces them (`TOV-02`, `TOV-03`), so the demo assumes someone does.
- **Who owns the cards.** Bram declined to name an owner (`BRA-20`). The confirming role needs rostered hours outside October and the say to pull a wrong card the same day (`BRA-23`). Halvard would do it only if it counts as his job (`HAL-42`).
- **Translations.** Saga wants a translation read by someone who knows the language and the station, with the dated original beside it (`SAG-36`). The demo has no reader step.

## How we will measure success

All counts are by hall and by month and describe cards, not elves (`EIR-14`). No count names who confirmed a card, and no count is kept per bench or per shift (`EIR-21`). Eira gave no minimum group size, and the Council sees the design first (`EIR-05`).

| Measure | Where it comes from | Baseline today |
|---|---|---|
| Days from a change request to the paper card replaced, by hall | Card history in the tool | None. Halvard's accounts conflict, from "wasn't weeks" to a week or more (`HAL-35`, `HAL-02`). Comparing card dates with the bench whiteboards and the hall spreadsheet could set one, but nobody has done it, and cards are not always dated (`HAL-44`) |
| Out-of-date cards found in a monthly walk of one hall's stations | A setup technician compares each hanging card with the board in front of them | Unknown (`HAL-39`) |
| Requests still open with no role to confirm them | Requests list and station tiles | Today no role holds the job (`BRA-41`, `SAN-13`) |
| Near misses where a card was involved | An anonymous hall-level note that cannot identify anyone by shift and station (`EIR-14`) | No near-miss form exists that anyone asked has seen (`HAL-24`, `BRA-15`) |
| Santa's own check: did anyone get it wrong because a card had stopped being true? | Asking a few elves and the veteran in December (`SAN-08`) | Not asked yet |

We will **stop** if no role gets rostered hours to confirm cards (`BRA-23`): the flow cannot run without one. We will also **not claim** that elves learn faster. Santa asked for honesty about what can and cannot be shown (`SAN-10`), and he has set no bar for evidence (`SAN-14`).

## Station guide: repeat interruptions

> **Status:** draft by Bohdan with Claude Code, 15 December 2026. Reviewed by the team. Requirements, reasons and the demo script are in [`../repeat_interruptions/business_requirements.md`](../repeat_interruptions/business_requirements.md).

| Route | Screen |
|---|---|
| `#/station/<id>/guide` | The station guide: search, the questions by state (open, closed, printed), the new-question form, print the whole guide. |
| `#/station/<id>/guide/<questionId>` | Enter or change the veteran's answer, with the read-back tick and a preview of the translations. |
| `#/station/<id>/guide/review` | The January review: the three-question talk with the veteran, then confirm, correct or remove each sheet. |

**Changes to the existing app:**
- Each station tile on a hall page links to its guide, with the number of printed sheets and open questions.
- The **Report** tab has a second table: new questions and questions already in the guide, per hall and month.
- The `localStorage` key is now `npe-cardflow-v10` (since the switch to English on 15 December 2026), so a browser holding the old state starts from the new seed.

**State added:** `qa` (station, topic, question, answer, state, checking role, check date), `asks` (counts keyed by hall and month only), `talks` (the January talk per station and season), and `topics` and `langs` on each station. Nothing records who asked, when, or on which shift.

**Demo data:** every Electronics station has a guide, 26 questions in all: Flashing six (four printed, one closed, one open), and the other eight stations one to five each (see below). The hall counts for October to December 2026 are invented. Guides outside Electronics are empty. Translation is a fixed table for the demo questions; any other text prints "Translation to come."

### Electronics guides from the sample data

> **Status:** added by Bohdan with Claude Code, 15 December 2026. Reviewed by the team.

The questions for the eight stations other than Flashing were chosen from the organisers' synthetic sample data: each is a question the data shows coming up at that kind of station. **The answers are invented**, like Flashing's: no veteran gave them. Where the sample data itself gives conflicting or no answer, the question is left open, so the demo shows the guide waiting for the veteran rather than copying The Hollow. Things that can hurt someone get the fixed "the veteran shows this" answer (`MIR-20`, `HAL-52`).

The incident counts below are Electronics rows of `docs/sample_data/workplace_incident_log.csv` (44 after the hall mapping in `DAT-11`), split by description and counted for this table on 15 December 2026. They are not a `DAT` row. They count reported incidents in a synthetic sample, not NPE's records, and give no rate.

| Station | Question | State | Why it is in the guide |
|---|---|---|---|
| Board intake | How do I tell which revision a board is? | printed | "Which board revision is which" is missing for 89 exit-survey respondents (`DAT-09`). The Hollow says rev D has two dots on three pages and is no longer used on four (`DAT-18`). The answer points to the card, which holds the marking. |
| Board intake | Who do I ask when the veteran is busy? | printed | "Who to ask when the veteran is busy" is missing for 83 exit-survey respondents (counted as `DAT-09` counts). Two Electronics incidents have "Veteran was with another new elf". |
| Board intake | What if a batch has boards of a different revision from the card? | closed | The same conflicting revision pages (`DAT-18`). What a revision means stays off paper (`HAL-37`). |
| Component fitting | Where do I get components when the tray is empty? | printed | "How to use my station" (84) and "where things are kept" (54) in the exit survey (`DAT-09`). |
| Component fitting | What if a part does not match the card? | printed | The same "how to use my station" answers. |
| Component fitting | I know the job, but not this hall. Where do I start? | closed | "I know the job, but not this hall": 123, almost all returners (`DAT-09`). Eight Electronics incidents involve an elf marked as usually in another hall or new to this one (`DAT-13` counts returners new to a hall across all halls). |
| Soldering | When do I switch on the extractor? | printed | 8 incidents "Fume exposure, extractor not switched on", one serious. |
| Soldering | Where does the iron go when I am not soldering? | printed | 2 incidents "Burn - iron left out of holder", one serious. |
| Soldering | How do I change the board without touching the tip? | printed, shown by the veteran | 12 incidents "Touched hot tip while changing board", the largest single kind in Electronics; 9 more "Burn to fingers from iron tip". |
| Soldering | What temperature do I set on the iron? | closed | Four soldering-station pages say only "See Halvard."; HOL-02691, last edited 2019 with no views, gives a temperature (`DAT-18`). The answer points to the card. |
| Soldering | Where do I report a burn, or a burn that nearly happened? | open | The course sends incident reports to Building 2, with the trainer's note "Building 2 closed in 2023? Check" (`DAT-15`). Three of 190 incidents record a near miss (`DAT-11`). |
| Module assembly | What do I do if a battery gets hot? | printed | 4 incidents "Battery got hot" at the battery charger. |
| Module assembly | Where are the spare battery trays? | open | "Where things are kept (battery trays!)": 54 (`DAT-09`). The Hollow gives two places: the stores cage since 2023 (HOL-02079) and cupboard E-14 (HOL-05569). |
| Calibration | May I calibrate from the Hollow page about the Glowbot test jig? | printed | 447 index pages have "Glowbot test jig" in the title. The 14 whose text is in the sample are placeholders: "Information correct as of 2016" to "2023", "Old page - do not use", "Ask your team lead", generic login steps (`DAT-18` classes). |
| Calibration | What if the reading does not match the reference? | closed, shown by the veteran | None of those pages gives a procedure. Judging a reading needs a person (`HAL-23`). |
| Testing | How do I avoid a shock from the test lead? | printed, shown by the veteran | 3 incidents "Minor electric shock from test lead". |
| Testing | How do I log a reject in FORGE? | open | Three Hollow pages give three ways (`DAT-18`), and 84 exit-survey respondents miss it (`DAT-09`). |
| Board repair | Where do I keep my hands while the hot-air tool is on? | printed, shown by the veteran | 6 incidents "Burn to wrist" at hot air rework. |
| Board repair | Where do I stand when I watch the veteran work? | printed | 3 of those 6 were new elves shadowing. |
| Final check | May I close a box without the Quality mark? | printed | Course slide day 2, 47: no gift leaves the Depot without a Quality release (`DAT-14` describes the deck). |

The station names, trays, racks and the shelf are the demo's. Which station in the real hall has a battery charger or a test bench is not in the data; the demo puts the charger at Module assembly and the test bench at Testing.

**What was checked, in the in-app browser on 15 December 2026:**
- Searching «cable» left two sheets. "Already in the guide" named the sheet and raised the Electronics count for December from 9 to 10.
- Searching «after flashing» found nothing, said so, and copied the text into the new-question form. Recording the question made it open and raised the "new" count from 2 to 3.
- Saving the answer without the read-back tick was refused and kept the text. With the tick the question became closed, with the role and date.
- Printing produced a contents page grouped by topic and the sheet in three languages, and the question became printed. A second question that was closed stayed closed.
- The report showed the new table with the limit. In the January review, "confirmed" set a new check date, and "removed" took two presses and deleted the question.
- The browser pane served the file without `localStorage`, so state lived in memory; saving across a reload was not checked. `window.print` was replaced by a counter, so nothing was printed on paper. Phone widths were not checked.
