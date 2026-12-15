# Картки станцій: the demo application

> **Status:** draft by Claude Code, 14 December 2026, for the demo of [`index.html`](index.html). The team has not reviewed it. It describes a prototype built from the team's mockups, on invented data. No stakeholder has approved it. The only team decision behind it is that whoever answers for a card is a role, not a named elf ([`proposals/README.md`](../../proposals/README.md#where-this-stands): described as a team decision of 14 December 2026 but not yet recorded). Updated 15 December 2026 by Claude Code, at a teammate's request, after the app gained the checks listed under priority 1 in [`../priority_1/business_requirements.md`](../priority_1/business_requirements.md); not reviewed by the team.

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
- the request marks every card for that board out of date;
- on a hazardous station, an interim "do not guess, ask" card replaces the old card at once;
- printing those cards is blocked;
- a bell stays on the station and the hall until a named role confirms that the paper at the station has been replaced.

Then a card should stay wrong for days rather than until someone follows it, and fewer elves should follow a card that no longer matches the board. This is untested. The prototype runs on invented data, and nobody at NPE has used it.

## How the prototype answers what we heard

| What we heard | What the demo does |
|---|---|
| No revision notice reaches the hall (`HAL-35`, `BRA-15`) | **Запити** tab. A change request for a board flags every card for that board, on every station. |
| The old card and the whiteboard disagree until a new card is printed (`HAL-02`). An out-of-date card is found only when it is followed (`HAL-39`) | A card whose board changed is marked "Потрібне оновлення", and its print button is disabled. |
| "Between me flagging and that person walking over, a wrong card stays up." An empty hook sends the elf back to the veteran (`HAL-51`, alone, a reaction) | On a hazardous station, the old card comes down at once and an interim card goes up: "Не вгадуй. Не вмикай і не продовжуй сам. Спитай: <role>". It is confirmed by hand by the station's role or the shift lead, and a red line stays on the station and hall until it is. No new revision can be written before then. |
| Nobody checks a corrected card (`HAL-24`, `BRA-41`). A card "fixed" by someone who never stood at the station (`HAL-61`) | Only the station's role writes a new revision and confirms the replacement. The role is picked at the top of the page in place of a sign-in, and is not stored. A station with no role cannot update its cards at all. |
| Bram learns of wrong cards when an elf gets something wrong (`BRA-20`) | Bells on the hall and the station, and a **Картки** tab listing every card waiting for action. |
| Cards are equipment, not elves, if the owner is a role (`EIR-14`). A name kept behind a screen is still a name (`EIR-31`) | Each station shows a role. No names are stored, and nothing records who did what. |
| An owner must have stood at the station and be told of revisions (`HAL-29`) | The request reaches the station's role, and the card's history shows each step with its revision and request. |
| Nobody checks a card before it goes up, and cards are not always dated (`HAL-24`, `HAL-44`) | Every card has a review date. When it passes, the station's role checks the card at the station and confirms, or writes a new revision. |
| No near-miss form exists that anyone asked has seen (`HAL-24`, `BRA-15`). Near-miss notes must not identify anyone by shift and station (`EIR-14`) | An anonymous note under each card keeps only the card, the month and the text. Only the station's role reads it, and the **Звіт** tab counts notes by hall and month. |
| About 30% of new elves have another first language (`SAG-07`). Saga wants a reader with the dated original beside the translation (`SAG-36`) | Each card has Ukrainian, English and Polish versions with the same number of steps. Each translation of a new revision waits for a reader role, who sees the dated original beside it. An unchecked translation does not print, and on a hazardous station the original is shown instead. |
| A soldering card shows what to do when something smells wrong (`HAL-23`). Mira would not trust paper with anything that can hurt (`MIR-20`) | Every card of a hazardous station carries a fixed "stop and call <role>" line in its language. Saving a revision needs two ticks: the card says how to check the marking, not what a revision means; and hazards point to a person. A step that says what a revision "means" is refused (`HAL-37`). |
| Night crews can arrive to an empty hook while the note sits in an office tray (`HAL-57`, `HAL-21`) | Each hall prints a sheet for the shift handover: cards changed in the last day and cards still waiting, with what to do at each. |

**What the demo does not fix:**
- **Who files a request.** Nobody could name who decides revisions or announces them (`TOV-02`, `TOV-03`), so the demo assumes someone does.
- **Who owns the cards.** Bram declined to name an owner (`BRA-20`). The confirming role needs rostered hours outside October and the say to pull a wrong card the same day (`BRA-23`). Halvard would do it only if it counts as his job (`HAL-42`).
- **Who reads translations.** The demo has reader roles for English and Polish, but nobody knows who could do it (`OQ-33`).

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
