# Gate 1 pack — Challenge F, Candy Cane Crew

> **Status.** Rewritten by Claude Code on 15 December 2026, at Bohdan's request, to say what the prototype in [`app/index.html`](app/index.html) does today and which problems it answers. Revised the same day after an independent agent review; the returners priority was removed at Bohdan's request because the prototype does not use it. **Not reviewed by the team. Not adopted.** No team decision adopts the pack or the prototype, and no stakeholder has approved either. The 10 December 2026 version, with three priorities and the retired challenge numbers `C1`–`C17`, is in Git: `git show 15161b1:prototype/gate-1-pack.md`. This version uses the problem IDs `P-01`–`P-15` of [`../knowledge/problems.md`](../knowledge/problems.md) and the finding IDs of [`../knowledge/findings.csv`](../knowledge/findings.csv).

15 December 2026 · Candy Cane Crew

## Recommendation

On 10 December we proposed three priorities. Five days later we have a working demo of two pieces of work: the station-card flow (the old priority 1) and the station guide (part of the old priority 3). The old priority 2, returners, has no demo and is left out of this pack; its problems stay visible as "Not built" in the [problem register](#problem-register).

| # | Priority | Problems | What the prototype has now | Works Council risk | Who decides |
| --- | --- | --- | --- | --- | --- |
| 1 | Station cards follow the board | Part of `P-06`, `P-10` (near misses only), `P-08` (card text only) | **The flow is built; ownership is not.** Change requests per station and board, a STOP card on every station, update and paper replacement with a role answering, bells, change history, anonymous near-miss notes, a hall-and-month report. | Low for cards if the owner is a role: "equipment, not elves" (`EIR-14`). Raised by the workers list per station (`EIR-23`). | A gap between departments would normally land on Mrs. Claus (`MRS-01`, group); she will not decide this season (`MRS-02`, group). Santa, alone, points to Bram, who declined to name an owner (`SAN-13`, `BRA-20`). |
| 2 | Veterans' know-how at the bench | Part of `P-05`, `P-07`, a little of `P-12` | **Partly built: the station guide.** A printed binder per station of the questions newcomers ask, answered aloud by the veteran once per shift, re-checked each January. No succession planner, no coverage count. | Medium for the guide; high for anything about individual readiness | Not named. Santa points to Bram for what happens at a station (`SAN-13`); Bram has not been asked about the responsible role. |

The demo is one web page for the hall office that prints paper for the bench. It touches no core system and runs on invented data. Pip said such an app needs no freeze sign-off, as his condition, not an approval (`PIP-17`). Santa ranked none of this. His test is still the one we use: did anyone get hurt or get it wrong "because a card said something that stopped being true" (`SAN-08`).

## Evidence base

The pack now rests on the merged knowledge base, not on the three sessions of 10 December.

| Source | What it holds |
| --- | --- |
| [`findings.csv`](../knowledge/findings.csv) | 347 findings, one claim by one speaker each: 13 interviewees, the interview host, and the team's counts of the organisers' sample data (`DAT` rows) |
| [`sessions.csv`](../knowledge/sessions.csv) | 85 chat sessions and sample datasets |
| [`problems.md`](../knowledge/problems.md) | `P-01` to `P-15`, each with the weakest point in its evidence |
| [`numbers.md`](../knowledge/numbers.md) | Every figure, what it counts and who disputes it |

Limits:

- Most of the evidence for priority 1 comes from one hall, Electronics, and one setup technician's stations (`P-06`). Halvard's two accounts of the last card change conflict (`HAL-35`, `HAL-02`).
- The figures the 10 December pack led with are weaker than it said. Saga's 58% of incidents in an elf's first three weeks in a hall is hers alone and unchecked (`SAG-08`, `BRA-13`), and the sample data cannot tie an incident to a card (`DAT-12`). This pack does not claim to move it.
- Nobody at NPE has used the prototype. Every hall, station, board, card, worker and answer in it is invented for the demo.

## Priority 1 — Station cards follow the board

**The problem.** Nobody asked could name an owner of station cards or of the notice that a board revision changed (`P-06`). "Mostly nobody, if I'm honest," said Halvard about who checks a card (`HAL-24`). An out-of-date card is found "when somebody follows one and it is wrong" (`HAL-39`). He spotted the last revision when the new boards turned up at his station (`HAL-35`), and Bram learns a card was wrong when an elf does something the wrong way round (`BRA-20`). No near-miss form exists that anyone asked has seen (`HAL-24`, `BRA-15`).

**What the prototype does now.** Details and checks: [`README.md`](README.md#the-flow) and [`app/README.md`](app/README.md).

- **Halls, stations, boards, cards.** Six halls; Electronics has nine stations. Each station shows its boards, its cards and the role that answers for it. No names of responsibles are stored.
- **A change request per station and board.** On the **Requests** tab the mechanic who changed a board picks the hall, the station and the board, says what changed and ticks that a STOP card hangs at every position. Only then does **Board replaced** appear. That board's cards **at that one station** go to "Needs update" and cannot be printed. If the same board is used at other stations, their cards stay "Current" until someone files a request there too, and nothing in the demo warns about them (README open point 10).
- **A STOP card, never an empty hook.** The mechanic takes the old card down and hangs a generic STOP card from a ready stack, on every station. This is meant to answer Halvard's worry that a wrong card stays up until someone walks over (`HAL-51`, alone, a reaction to a described design). Every station, and the mechanic doing it, is our design. Shown a Stop Card design later, he raised failures on a busy shift and with the night crew (`HAL-57`).
- **Update, then replace the paper.** The station's role saves a new revision in every language of the station, with the same number of steps in each, prints it, and ticks that the new card replaced the STOP card at every position. Then the card is "Current", and a request closes once all its cards are.
- **Bells and lists.** The hall bell counts open requests; the station bell counts cards that are not current. The **Cards** tab lists every card waiting for an update or new paper. Each card keeps its change history, linked to the request.
- **Near-miss notes.** Under every card anyone can leave a note. It keeps the card, the month and the text only. A note naming a time or a shift is refused. The design is that only the station's role reads them, to fix the card (`EIR-14`); the demo has no sign-in, so anyone using it can open the notes page.
- **Workers per station** (since 15 December). Each station lists its workers by ID, years of experience and language. A station's cards and guide come in English plus every language its workers read (Polish, Ukrainian and French in the demo data). Non-English text the demo has no translation for is a copy of the English. See the risk below.
- **Report.** By hall and month: stations with a role, open requests with no role, average days from request to paper replaced, near-miss notes per month. No minimum group size is applied, because none is set (`EIR-05`). Eira wants the Council to set one before anything is built (`EIR-23`), so showing small counts as they are is itself a question for the Council.

**What it solves, and what it does not.**

| Problem | Answered by the demo? |
| --- | --- |
| No revision notice reaches the hall (`HAL-35`, `BRA-15`) | Partly. A request makes the change visible at one station and its hall, but only if someone files it. Nobody could name who decides or announces revisions (`TOV-02`, `TOV-03`). |
| A wrong card stays up until it is followed (`HAL-39`, `HAL-51`) | Partly, in the demo. The STOP card goes up when the board changes, and printing the old card is blocked, at the one station named in the request. Other stations using the same board are not flagged. Not tried on any floor (`HAL-57`). |
| Nobody checks a corrected card (`HAL-24`, `BRA-41`) | Partly. A role must save the revision and confirm the paper. Who holds that role is not decided (`BRA-23`, `HAL-42`). |
| No record of near misses (`P-10`) | Partly. Card-level notes only; no incident review. |
| Cards in English only; Saga estimates about 30% of new seasonals have a first language that is neither English nor German (`SAG-07`, `P-08`) | Partly. Cards carry a version for each language the station's workers read, but the demo's translations are simulated, and nobody reads them, which Saga wants (`SAG-36`). |
| Who owns the cards (`P-06`) | No. The demo shows "No responsible assigned" where nobody is named. It cannot fill the gap. |

**Pilot.** Electronics stations that work with Glowbot boards, February to August, nothing on the live floor before the Night (brief §7). The Glowbot choice is weak: it was said in a group round (`HAL-27`, `BRA-16`), and asked alone Halvard named the soldering stations and did not mention Glowbot boards (`HAL-31`). The February to August window was put to him in the question (`HAL-27`, `BRA-17`). In the demo data the Glowbot board, EL-03, is used at six Electronics stations (Component fitting, Soldering, Flashing, Module assembly, Calibration, Board repair), so one Glowbot revision needs six requests.

**Measures.** Days from a change request to the paper replaced, by hall. Requests open with no role. Out-of-date cards found in a monthly walk of one hall. Near misses where a card was involved. Santa's December question to a few elves and the veteran (`SAN-08`). Baselines and limits: [`app/README.md`](app/README.md#how-we-will-measure-success). We stop if no role gets rostered hours to confirm cards (`BRA-23`).

**Conditions** (Eira). Cards are "equipment, not elves" if the owner is a role (`EIR-14`); a name kept behind a screen is still a name (`EIR-31`). Near-miss notes must not identify anyone by shift and station (`EIR-14`), and no count is kept per bench or shift (`EIR-21`). **The workers list added on 15 December runs against this:** storing which station an elf worked was Eira's first no (`EIR-23`), and Saga would not want Elf People to record which elf speaks which language (`SAG-36`). The team should decide whether to keep it or go back to languages per station.

**Who decides.** Mrs. Claus said a gap between departments would normally land on her desk, but she has no rule for settling it (`MRS-01`). She will not decide card ownership this season, and first wants to hear who writes and reads cards today, what went wrong, and what the owner would give up (`MRS-02`). Both were heard only in a group conversation. Asked alone, Santa pointed to Bram for which role keeps the cards (`SAN-13`), but Bram declined to name an owner (`BRA-20`).

## Priority 2 — Veterans' know-how at the bench

This was part of priority 3 in the 10 December pack.

**The problem.** The same questions reach the veteran every season, because guidance at the bench is hard to find and use (`P-05`). Halvard's paper tally counted about 1,100 marks last season, on his own benches and shifts, mostly days; the team has yet to inspect it (`HAL-03`). Two benches asking the same thing earn two marks (`HAL-04`). Teaching newcomers is planned and counted nowhere (`P-07`); Bram's ~30% October output loss is his guess from walking the floor (`BRA-24`). Veterans near retirement have no named successors (`P-12`).

**What the prototype does now: the station guide.** Requirements `SG-01` to `SG-14` and the demo script: [`repeat_interruptions/business_requirements.md`](repeat_interruptions/business_requirements.md).

- **One printed binder per station.** A contents page, then one question and answer per sheet, grouped by topic, in the station's languages. It sits beside the cards and does not repeat them: an answer that depends on a board points to the card at the workplace. Halvard said a card that says to check the revision is easy, while one that says what the revision means goes wrong with the next batch (`HAL-37`).
- **The newcomer asks the hall's responsible, not the veteran.** The responsible searches the guide in the app. A question already there is shown and counted as "already in the guide". A new one is recorded as open and taken to the veteran once per shift.
- **The veteran answers aloud and never types.** The responsible writes the answer and must tick that it was read back to the veteran. Questions that can hurt someone get the fixed answer "A veteran shows this at the station" (`HAL-42`, `HAL-26`, `MIR-20`, `HAL-52`).
- **Printing.** A sheet prints with a new contents page; the whole guide can print at once. Non-English versions are marked as machine translations and are simulated in the demo.
- **January review.** Two days at the station: a three-question talk with the veteran, then every sheet is confirmed, corrected or removed. Veterans' hours can be rostered January to August, and October to December is no (`BRA-24`, `BRA-35`).
- **Report.** New questions and questions already in the guide, per hall and month, with nothing per station, shift or person (`EIR-26`, `EIR-21`).
- **Demo data.** Every Electronics station has a guide, 26 questions in all. The questions come from the organisers' sample data (exit survey, incident log, The Hollow pages: `DAT-09`, `DAT-11`, `DAT-18`). **The answers are invented**; no veteran gave them.

**A tension the design does not resolve.** The guide takes a batch of questions to the veteran once per shift in October, the month Bram says veterans' hours are not available (`BRA-24`). Halvard would teach at the station in October if it counts as his job (`HAL-42`). The batch has not been put to either of them.

**What it solves, and what it does not.**

| Problem | Answered by the demo? |
| --- | --- |
| The same questions reach the veteran (`P-05`) | Partly. The veteran is asked once per shift, in a batch, and an answered question is in the binder next time. Whether newcomers look in a binder first is untested; newcomers today use the card or a neighbour (`MIR-08`). |
| Teaching is counted nowhere (`P-07`) | Partly. New and already-answered questions are counted per hall and month. Teaching minutes and output loss are not. |
| Know-how leaves with retiring veterans (`P-12`) | A little. Answers a veteran gave stay in the binder, and the January review keeps them current. What Halvard keeps off paper stays off paper (`HAL-37`, `HAL-23`). No successors are named or tracked. |
| A coverage count per critical station, or a record of readiness | No, by design. A veteran's sign-off is an individual assessment (`P-12`), and the Council has set no minimum group size (`EIR-05`). |

**Measures.** New questions per hall per month; questions already in the guide; sheets and open questions; Halvard's tally this season against next, if he agrees (`HAL-03`). Fewer new questions is not success on its own: newcomers may simply stop asking (`MIR-04`, `HAL-12`).

**Conditions.** Logging an individual's questions is a no (`EIR-26`); free text can identify someone (`EIR-07`). The demo refuses text with a time or a shift, and names written after "elf", "veteran" or "newcomer"; other names get through. The responsible must be on every shift in the season, because a role covered only January to August "is empty when the cards go wrong" (`BRA-35`, alone, a reaction to a described design). Sending answers to an outside model provider is "the real question" for Pip and needs Helga Vinter's written approval (`PIP-17`); nothing in the North Pole data centre runs a language model (`PIP-18`).

## Constraints and approvals

The six gates from 10 December still apply. What the prototype does about each:

| Constraint | Rule | Owner | The prototype |
| --- | --- | --- | --- |
| Works Council | Sees the design first. Hall or team level. No link to contracts, rehiring or pay. | Eira Lund | Counts by hall and month; no names. The workers list per station is the open risk (`EIR-23`). Not shown to the Council. |
| Minimum group size | Not set (`EIR-05`). | Works Council | Not applied; small counts are shown as they are. |
| Elf data | ElfHR extracts need Saga's agreement. | Saga Mistel | Uses no ElfHR data. Invented workers only. |
| Hosting | Data stays in the North Pole data centre (company §6). | Pip Kettleby, Helga Vinter | One HTML file, no network calls, state in the browser. Host and January owner not named (`PIP-17`, `PIP-29`). |
| Season freeze | From 1 December, core systems change only with sign-off (company §6). | Pip, Mrs. Claus | Touches no core system. |
| Budget | Over €50,000 needs Edwin; below that, nobody is named (`EDW-01`, `SAN-19`). | Edwin Ledgerwood | Not costed. |

## Asks for Gate 1

- [ ] Agree that the demo covers the station-card flow and the station guide, and nothing else.
- [ ] Decide whether the workers list per station stays, given `EIR-23` and `SAG-36`.
- [ ] A slot with Mrs. Claus after the Night on who owns station cards, with the evidence she asked for (`MRS-02`).
- [ ] An answer from Bram on the role that confirms cards and the hall's responsible for the guide, with their hours (`BRA-23`, `BRA-35`).
- [ ] A Works Council look at the stored fields, the readers, the report and a minimum group size (`EIR-14`, `EIR-05`, `EIR-23`).
- [ ] A name for whoever decides board revisions. Nobody we interviewed knows (`TOV-02`, `TOV-03`).

**Open questions**

- Would mechanics hang STOP cards, and keep a stack ready, including on the night shift (`HAL-57`)?
- Should one board change flag every station that uses the board, not only the one named in the request?
- Does a card hang at every position of its station, or only some? The demo assumes every one.
- Would Halvard answer a batch of questions once per shift in October, and would Bram release the time (`HAL-42`, `BRA-24`)?
- Who reads each translation (`SAG-36`, `OQ-33`)?
- Whose budget pays below €50,000 (`EDW-01`)?

## Problem register

Every problem in `docs/knowledge/problems.md`, and what the prototype does about it on 15 December 2026. The middle column uses the 10 December pack's numbering.

| Problem | In the 10 December pack | In the prototype |
| --- | --- | --- |
| `P-06` No owner of cards or revision notices | Priority 1 | **Partly:** the card flow, STOP card, roles and bells are built. Ownership is not decided. |
| `P-05` The same questions reach the veteran | Priority 1 and 3 | **Partly:** the station guide is built; untested with anyone. |
| `P-10` No incident review or near-miss record | Priority 1 | **Partly:** anonymous near-miss notes per card. |
| `P-08` Peer translation | — | **Partly:** cards and guide in each language the station's workers read; translation simulated and unread. |
| `P-07` Veteran teaching planned nowhere | Priority 3 | **Partly:** questions counted per hall and month; January days in the guide. |
| `P-12` No successors for retiring veterans | Priority 3 | **A little:** answers kept in the binder. No succession planning. |
| `P-03` Returners placed without regard to their hall | Priority 2 | Not built. |
| `P-02` Classroom week; returners repeat it | Priority 2 | Not built. |
| `P-04` Nobody knows what to expect on the first shift | Priority 2 | Not built. |
| `P-14` Nobody teaches FORGE reject logging | — | Only as an open guide question at Testing. |
| `P-09` Early leavers not heard | Runner-up | Not built. |
| `P-01` Late headcount, one-day course | — | Not built. |
| `P-11` Nobody can tell if elves work alone sooner | Priority 3 (part) | Not built. |
| `P-13` No onboarding owner outside the halls | — | Out of scope. |
| `P-15` LISTA know-how with one or two people | Priority 3 (part) | Out of scope. |
