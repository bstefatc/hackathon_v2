# Repeat interruptions: the station guide

> **Status:** draft by Bohdan with Claude Code, 15 December 2026. The design was agreed in one conversation, question by question. The team has not reviewed it, and nothing is recorded in `decisions.md`. No NPE stakeholder has approved any part of it. It replaces an earlier draft of this file from the same day (tally sorting, drop threshold, session hours), which was never committed and is withdrawn. Updated by Claude Code on 15 December 2026, at Bohdan's request, to match the app: languages follow the workers (SG-13), questions and corrected translations in any of the station's languages (SG-01, SG-05, SG-06, SG-12), the privacy filter's limits (SG-05, SG-10) and who sees the report (SG-11). Not reviewed by the team.

This answers section 2 of the business statement, [Repeat interruptions: we aim to REDUCE and MEASURE this only](../../business-statement.md#2-repeat-interruptions-we-aim-to-reduce-and-measure-this-only). In the knowledge base that is [`P-05`](../../knowledge/problems.md#p-05-the-same-questions-reach-the-veteran-every-season-because-guidance-at-the-bench-is-hard-to-find-and-use) (the same questions reach the veteran every season) and [`P-07`](../../knowledge/problems.md#p-07-teaching-newcomers-falls-on-veterans-and-is-planned-and-counted-nowhere) (teaching newcomers is planned and counted nowhere).

## 1. The idea in one paragraph

Each station gets a printed binder, the **station guide**: a contents page at the front, then one question and its answer per sheet, grouped by topic, in the station's languages. It sits beside the station cards and does not repeat them. A newcomer looks in the binder first. If the answer is not there, the newcomer goes to the **hall's responsible**, not to the veteran. The responsible searches the guide in the app. A question already in the binder is shown and counted as "already there". A new one is written down, taken to the veteran once per shift (or at once if the newcomer cannot work), answered, read back to the veteran, printed and put in the binder within days. In January the veteran spends two days at the station with the responsible: a short talk about the season, then every sheet is confirmed, corrected or removed, and the binder is reprinted. The veteran never types and never owns pages.

## 2. Why this shape

| Choice | Why | How strong |
|---|---|---|
| The newcomer goes to the hall's responsible, and only the responsible goes to the veteran, in one batch per shift | The veteran is interrupted once per shift, not once per question. | The team's design. Nobody at NPE has tried it. |
| The veteran answers out loud. He does not write, and he owns no pages | "I won't sit in a room and write it all down." He has seen pages "owned by nobody, and wrong a year later while still looking official", and will not be "the owner of a pile of pages" (`HAL-42`). He wants no October typing (`HAL-26`). | One technician, alone. |
| The responsible is a hall role present on every shift in the season | A role covered only from January to August "is empty when the cards go wrong, which is when the new elves arrive" (`BRA-35`). The night crew finds the slip in the office tray in the morning (`HAL-57`). | Bram and Halvard, each alone. |
| The guide is printed and kept at the station, one binder per station | The floor has no terminals and phones are in lockers (`PIP-04`). Newcomers use the station card or a neighbour, not the wiki (`MIR-08`). The question asked every year is where to find out what to do (`MIR-12`). | Pip, and one returning elf. |
| One question per sheet, with a contents page | Anything longer than a page "goes in the bin" (`BRA-37`). Guidance must be readable at arm's length with gloves on (`HAL-23`). | Bram and Halvard, each alone. |
| The guide is part of this app, not The Hollow | 61% of wiki pages had not been edited in three years, and about 1,400 had no owner (`PIP-01`). A "this is wrong" note to a departed owner "sits there" (`PIP-27`). A small hall-office app that does not touch core systems needs no freeze sign-off (`PIP-17`). | Pip's audit measured age and ownership, not accuracy. |
| Every sheet carries who checked it (a role) and when, and is re-checked each January | Pip wants an expert to attest an instruction, with a named owner and a last-verified date (`PIP-05`). | Pip, alone. |
| The January days run from January to August, never October to December | Veterans' hours can be rostered from January to August; October to December is no (`BRA-24`). The hours "exist, but they aren't free": maintenance or the evergreen run slips (`BRA-35`). Seasonal elves leave on 23 December, and no post-season review step exists (`SAG-22`, `SAG-24`). | Bram, alone. The cost is not known. |
| Some questions never get a written answer | Halvard keeps what a revision means and "is this right?" off paper (`HAL-37`). Soldering stays with an experienced technician (`HAL-52`). Calling a board a reject needs qualified review (`HAL-16`). Feel and sound need a person (`HAL-23`). Mira would not trust paper for what can hurt someone (`MIR-20`). | Each said once, alone. |
| Nothing records who asked, when, on which shift or at which bench | Logging an individual's questions is a no (`EIR-26`). Free text can identify someone (`EIR-07`). A count per bench-shift points at a person, so it stays at hall level (`EIR-21`). | Eira's positions, not Council decisions. |

## 3. Cards and the guide

- **A card** hangs on a hook at a workplace. It changes only when a board changes or when the conditions at that workplace that it describes change. The existing card flow handles it.
- **The guide** holds everything else about the station: where things are, what to do when something is off, what not to do alone.
- If an answer depends on a particular board or workplace, it belongs on the card, and the guide sheet says "see the card at your workplace" without repeating it. Halvard already finds the cards, the whiteboard and the hall spreadsheet saying three different things (`HAL-56`). A fourth copy would make it worse.

## 4. A question's states

| State | Means | Gets there when |
|---|---|---|
| **Open** | Written down, no answer yet. It is in the next batch for the veteran. | The responsible records a question that is not in the guide. |
| **Closed** | It has an answer that the veteran confirmed, but the sheet is not printed yet. | The responsible saves the veteran's answer. Changing the answer of a printed question also brings it back here, so it is reprinted. |
| **Printed** | The sheet is in the binder. | The responsible prints the sheet and the new contents page. |

A question the veteran says must be shown by hand is a closed question whose answer is the fixed line "A veteran shows this at the station. Call them." Removing a sheet in January deletes the question; it is not printed again.

## 5. Requirements

IDs are `SG-nn` and are not reused. The earlier draft's `RI-nn` IDs are retired with it. **Must** means the 17 December demo needs it. **Should** means a pilot needs it.

| ID | Requirement | Priority | Prototype |
|---|---|---|---|
| SG-01 | Each station has one guide. A question holds only: station (set by where it is created), topic, question text and answer in English, a corrected translation per language where the responsible wrote one, the role of the veteran who checked it, and the date it was checked. | Must | Done |
| SG-02 | A question is open, closed or printed (section 4). | Must | Done |
| SG-03 | The responsible can search a station's guide by words from the question or the answer. Every word typed must match. With no match the screen says so and copies the search into the new-question form. | Must | Done |
| SG-04 | When a printed question is found, one press shows which sheet to point the newcomer to and adds one to the hall's "already in the guide" count for the month. | Must | Done |
| SG-05 | Recording a new question adds one to the hall's "new" count for the month. The question can be written in any of the station's languages; English is filled from it (simulated, SG-12). The question is refused if it is too short, if it holds a time, a shift or a person's name, or if the same text is already in the guide. The typed text stays on refusal. | Must | Partly: length and duplicate checks work. The filter catches clock times, named shifts and "yesterday", "tonight" or "this morning", but a name only when it follows "elf", "veteran" or "newcomer"; other names and time words get through |
| SG-06 | The responsible enters the veteran's answer in English, may correct the translation for each of the station's languages, picks the veteran's role, and must tick that the answer was read back to the veteran and confirmed. Without the tick nothing is saved. One button fills the fixed "the veteran shows this" answer. | Must | Done |
| SG-07 | Printing a closed question prints its sheet and a new contents page for the station, and the question becomes printed. The sheet shows the question and the answer in every language of the station, with each translation marked as machine or corrected, plus the checking role and date. | Must | Done, translation simulated (SG-12) |
| SG-08 | The whole guide can be printed at once: the contents page and every closed or printed sheet. | Should | Done |
| SG-09 | The January review screen lists every closed and printed sheet with three actions: confirmed (new check date), corrected (opens the answer, and the question goes back to closed), removed (deleted after a second press). | Must | Done |
| SG-10 | The January talk with the veteran is three answers written by the responsible: what changed at the station this season, what was missing from the guide, what in the guide is no longer true. One talk per station and season. Text naming a time, a shift or a person is refused. | Should | Done, with the same filter limits as SG-05 |
| SG-11 | The hall report shows, per hall and month, new questions and questions already in the guide, then the number of sheets in the guides and of open questions. Nothing per station, shift or person. The limit is shown beside it (section 7). | Must | Done. In the demo only the "Santa" viewer of the "Working as" switch opens the Report tab |
| SG-12 | Answers are written in English and machine-translated into the station's other languages; the responsible can correct any translation, and a corrected one is kept. | Must | Simulated: a fixed English-to-Polish-and-Ukrainian table for the demo questions. Any other text, and any French, reads as a copy of the English until corrected by hand. "Translation to come." shows only where a text is empty |
| SG-13 | Each station lists its languages. | Must | Done: English, the working language, plus every language the station's workers read (Polish, Ukrainian and, at Board intake, French in the demo data). The workers list this rests on runs against `EIR-23` and `SAG-36` (see the Gate 1 pack). Where an elf's language comes from is a separate problem, for Elf People at hiring. |
| SG-14 | The station tiles on a hall page link to the station's guide, with the number of printed sheets and of open questions. | Must | Done |

## 6. Demo script (about 3 minutes)

Open `prototype/app/index.html` and press **Reset demo**. Then go to Electronics.

1. On the **Flashing** tile, click "Station guide: 4 sheets · 1 open question". Point at the note: one binder per station, kept by the hall's responsible.
2. Type «cable» in the search. Two sheets remain. On «Where are the spare programmer cables?» press **Already in the binder: show the sheet**. The note says which sheet to show, and the count is recorded.
3. Clear the search and type «after flashing». "Not in the binder", and the text is copied into the new-question form. Make it «Where do I put the board after flashing?», pick **How the work goes**, and press **Record the question**. It shows as open.
4. Press **Enter the veteran's answer**. Type «Put the flashed board in tray «F» to the right of the programmer.» Press save without the tick: refused. Tick it and save: the question is closed.
5. Press **Print the sheet and contents**: the contents page and the sheet in each of the station's languages, the non-English ones marked as machine translations. The question is printed.
6. Open the **Report** tab: new questions and "already in the guide" for Electronics by month, with the limit beneath.
7. Back in the guide, open **January binder review**: the three talk questions, then each sheet with confirmed, corrected and removed.

## 7. Measures

| Measure | Where from | Limit |
|---|---|---|
| New questions per hall per month | The responsible's records in the app | Counts only questions brought to the responsible, not those put to the veteran directly. Fewer new questions is not success on its own: newcomers may simply stop asking (`MIR-04`, `HAL-12`). |
| Questions already in the guide per hall per month | The same | A high number shows that the guide holds answers, but that newcomers did not find them in the binder themselves. |
| Sheets in the guides, and open questions | The guide | Says nothing about whether the answers are right. The January review is the only check. |
| Halvard's paper tally, this season against next | His tally (`HAL-03`) | Marks, not questions or people; one technician's benches, mostly days (`HAL-04`). Kept only as a before-and-after for one hall, if he agrees. |

The first-season figures in the demo are invented.

## 8. Not in scope

- Who translates, and with which service. The demo simulates it. An outside model provider is "the real question" for Pip, and nothing in the North Pole data centre runs a language model (`PIP-17`, `PIP-18`).
- Where a station's languages come from. That is Elf People's at hiring (`SAG-07`, `SAG-28`), a different problem.
- Changes to the card flow. The guide sits beside it.

## 9. Open before a pilot

1. **Who is the hall's responsible.** A role on every shift in the season, in every hall. Nobody at NPE has been asked who could do it or at what cost. Bram is the person to ask.
2. **The cost of two January days per veteran.** Bram said the hours exist but something slips (`BRA-35`). How many veterans, and which days, is not known.
3. **Whether Halvard would answer a batch once per shift.** He said he would teach at the station in October as long as it counts as his job (`HAL-42`). The batch has not been put to him.
4. **The Council's view of the counts and the January notes.** Both are at hall level and hold no names, but the Council sees a new use of data first (`EIR-26`). On a hall with few newcomers, a month's count may still point at someone (`EIR-21`).
5. **Who hosts and looks after the app** in January and afterwards (`PIP-17`).
6. **Not compared with Bench Guide v3.2.** The business statement and technical overview were not checked against this design, so any contradictions with them are not yet listed. The Gate 1 pack in `prototype/` ([`../gate-1-pack.md`](../gate-1-pack.md)) describes this guide as its priority 2.
7. **Not tested:** real printing on paper, a phone, a screen reader, Safari or Firefox, and anyone from NPE.
