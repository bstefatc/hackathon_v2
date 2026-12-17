# Gate 1 pack — Challenge F, Candy Cane Crew

> **Status.** Rewritten by Claude Code on 15 December 2026, at Bohdan's request, to say what the prototype in [`app/index.html`](app/index.html) does today and which problems it answers. Revised the same day after an independent agent review; the returners priority was removed at Bohdan's request because the prototype did not use it, and put back as priority 2 on 16 December, also at Bohdan's request, from the 10 December pack (also on branch `docs/bo-findings-gate-1`, `findings/gate-1-pack.md`), once the prototype built most of it. **Reviewed by the team. Adopted by the team on 17 December 2026** ([`decisions.md` D-03](../decisions.md#d-03)). No stakeholder has approved the pack or the prototype. The 10 December 2026 version, with three priorities and the retired challenge numbers `C1`–`C17`, is in Git: `git show 15161b1:prototype/gate-1-pack.md`. On 16 December 2026, at Bohdan's request, Claude Code added the points of [`../business-statement.md`](../business-statement.md) (Bench Guide v3.2, adopted on 17 December 2026, [`decisions.md` D-02](../decisions.md#d-02)) that this pack lacked and that the prototype now builds, per [`priority_1/business_requirements.md`](priority_1/business_requirements.md): the technician as the trigger, the printed revision code, login by role, and the pre-season questionnaire with positions, now priority 2. Where the business statement and the prototype differ, this pack says what the prototype does. This version uses the problem IDs `P-01`–`P-15` of [`../knowledge/problems.md`](../knowledge/problems.md) and the finding IDs of [`../knowledge/findings.csv`](../knowledge/findings.csv).

15 December 2026, updated 16 December · Candy Cane Crew

## Recommendation

On 10 December we proposed three priorities. Six days later the demo covers all three, in the same order: the station-card flow (priority 1), returner placement through a pre-season questionnaire and positions (priority 2), and the station guide (part of priority 3). Priority 2 answers `P-03` and `P-04` only partly: questionnaire and positions are built in the demo; whether placement uses them is open ([DQ-05](../requirements.md#dq-05) in `docs/requirements.md`). What is not built stays "Not built" in the [problem register](#problem-register).

| # | Priority | Problems | What the prototype has now | Works Council risk | Who decides |
| --- | --- | --- | --- | --- | --- |
| 1 | Station cards follow the board | Part of `P-06`, `P-10` (near misses only), `P-08` (card text only) | **The flow is built; ownership is not.** Change requests per station and board, a STOP card on every station, update and paper replacement with a role answering, bells, change history, anonymous near-miss notes, a hall-and-month report. | Low for cards if the owner is a role: "equipment, not elves" (`EIR-14`). | A gap between departments would normally land on Mrs. Claus (`MRS-01`, group); she will not decide this season (`MRS-02`, group). Santa, alone, points to Bram, who declined to name an owner (`SAN-13`, `BRA-20`). |
| 2 | Returners are treated as strangers | `P-03`, `P-04`; part of `P-08` (languages per station) | **Mostly built: questionnaire and positions.** Every elf answers before the season; positions are filled a few days before, most experienced first; the elf is sent their station and position by email or post (not sent in the demo). No classroom track; the returner measure (S3) is on paper, outside the tool. | Medium to high: the questionnaire stores an individual record of where each elf has most experience (`EIR-23`, `EIR-11`, `EIR-13`), and placing by it needs consultation (`EIR-09`) | Not named. Nobody could say who owns the placement rule (`SAG-16`, `SAG-48`); in the demo the hall responsible and the halls administrator place. |
| 3 | Veterans' know-how at the bench | Part of `P-05`, `P-07`, a little of `P-12` | **Partly built: the station guide.** A printed binder per station of the questions newcomers ask, answered aloud by the veteran once per shift, re-checked each January. No succession planner, no coverage count. | Medium for the guide; high for anything about individual readiness | Not named. Santa points to Bram for what happens at a station (`SAN-13`); Bram has not been asked about the responsible role. |

The demo is one web page for the hall office that prints paper for the bench, on the hall's own printer. The bench gets paper only, because Electronics has no floor terminals and phones stay in lockers (`HAL-10`, `MIR-16`). It touches no core system and runs on invented data. Pip said such an app needs no freeze sign-off, as his condition, not an approval (`PIP-17`). Santa ranked none of this. His test is still the one we use: did anyone get hurt or get it wrong "because a card said something that stopped being true" (`SAN-08`).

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
- **The technician at the bench starts it.** No revision notice reaches the hall; boards turn up at the bench, and Bram said "Board revisions aren't something I decide from my desk" (`HAL-35`, `BRA-15`, `BRA-36`). So the trigger is the person who changes the board. The **Electronics technician** logs in and sees only the **Requests** tab.
- **A change request per station, board and card** (cards since 16 December, R1-55). The technician picks the hall, the station and the board, then ticks which of that board's cards at the station changed, says what changed, and ticks that a STOP card hangs in place of each. Only then does **Board replaced** appear. Only the ticked cards go to "Needs update" and cannot be printed; the board's other cards stay "Current", because not every card of a board changes with a revision. A card already under a STOP card cannot be ticked again. If the same board is used at other stations, their cards stay "Current" until someone files a request there too, and nothing in the demo warns about them (README open point 10).
- **A STOP card, never an empty hook.** The technician takes each changed card down at once and hangs a generic STOP card from a ready stack in its place, on every station. This is meant to answer Halvard's worry that a wrong card stays up until someone walks over (`HAL-51`, alone, a reaction to a described design). It does not wait for a newcomer to pull a card: "They won't pull a card on a station they've been told is right" (`HAL-60`, alone, a reaction). Every station, and the technician doing it, is our design; the business statement's Stop Card wording and its safety-station split are not in the demo. Shown a Stop Card design later, he raised failures on a busy shift and with the night crew (`HAL-57`).
- **Update, then replace the paper.** The station's role saves a new revision in every language of the station, with the same number of steps in each, prints it, and ticks that the new card replaced the STOP card at every position. Then the card is "Current", and a request closes once all its cards are.
- **A revision code on every card.** Each card has a code, a board, a station, a revision number and numbered steps, and the printed card shows the code, the revision and the print date (R1-02, R1-25). This replaces pen fixes nobody can date: "There's no mark or date on it that I'd trust" (`HAL-44`). The demo shows the role that answers for the station, not a verifier, and no real print has been tested with gloves on (`HAL-23`).
- **Bells and lists.** The hall bell counts open requests; the station bell counts cards that are not current. The **Cards** tab lists every card waiting for an update or new paper. Each card keeps its change history, linked to the request, with its revision and time and no person, because a name kept behind a screen is still a name (`EIR-31`).
- **Near-miss notes.** Under every card anyone can leave a note. It keeps the card, the month and the text only. A note naming a time or a shift is refused. The design is that only the station's role reads them, to fix the card (`EIR-14`); in the demo nobody logs in as a station's role, so the Electronics hall responsible, the halls administrator and Santa read them (R1-32).
- **Login by role** (since 15 December, R1-37 to R1-40). Nothing opens before a role is picked on a "Working as" page; **Log out** ends the session. Five roles: Santa sees everything; the halls administrator sees halls and cards and fills positions anywhere; the Electronics hall responsible sees only Electronics, fills its positions and keeps its guides; the Electronics technician sees only Requests; the seasonal elf sees only the questionnaire. The tool keeps the role only, never a name or a login time. The demo has no password. The business statement asks for a personal IT login for every user, because Pip pushed back on shared role sign-ins: "A shared account is the first thing I'd push back on" (`PIP-33`, alone). Eira warned that IT's individual access log can still track who was where: "'never shown to hall leads' is a promise, not a safeguard" (`EIR-39`, alone). How a role is proved is not decided (R1-40).
- **Languages from the positions.** A station's cards and guide come in English plus every language of the elves in its positions (R1-50). When an elf with a new language is placed, every current card of the station goes to "Replace the paper card" (R1-53). Non-English text the demo has no translation for is a copy of the English. The demo data starts clean: every position is empty, so every card is English only until elves are placed.
- **Report.** By hall and month: stations with a role, open requests with no role, average days from request to paper replaced, near-miss notes per month. Counts are by hall and month only, never by bench, shift or elf (`EIR-21`). No minimum group size is applied, because none is set (`EIR-05`); the business statement proposes hiding cells under 5, which the demo does not do. Eira wants the Council to set one before anything is built (`EIR-23`), so showing small counts as they are is itself a question for the Council.

**What it solves, and what it does not.**

| Problem | Answered by the demo? |
| --- | --- |
| No revision notice reaches the hall (`HAL-35`, `BRA-15`) | Partly. A request makes the change visible at one station and its hall, but only if someone files it. Nobody could name who decides or announces revisions (`TOV-02`, `TOV-03`). |
| A wrong card stays up until it is followed (`HAL-39`, `HAL-51`) | Partly, in the demo. The STOP card goes up when the board changes, and printing the old card is blocked, at the one station named in the request. Other stations using the same board are not flagged. Not tried on any floor (`HAL-57`). |
| Nobody checks a corrected card (`HAL-24`, `BRA-41`) | Partly. A role must save the revision and confirm the paper. Who holds that role is not decided (`BRA-23`, `HAL-42`). |
| No record of near misses (`P-10`) | Partly. Card-level notes only; no incident review. |
| Cards in English only; Saga estimates about 30% of new seasonals have a first language that is neither English nor German (`SAG-07`, `P-08`) | Partly. Cards carry a version for each language of the elves in the station's positions, but the demo's translations are simulated, and nobody reads them, which Saga wants (`SAG-36`). |
| Who owns the cards (`P-06`) | No. The demo shows "No responsible assigned" where nobody is named. It cannot fill the gap. |

**Pilot.** Electronics stations that work with Glowbot boards, February to August, nothing on the live floor before the Night (brief §7). The Glowbot choice is weak: it was said in a group round (`HAL-27`, `BRA-16`), and asked alone Halvard named the soldering stations and did not mention Glowbot boards (`HAL-31`). The February to August window was put to him in the question (`HAL-27`, `BRA-17`). In the demo data the Glowbot board, EL-03, is used at six Electronics stations (Component fitting, Soldering, Flashing, Module assembly, Calibration, Board repair), so one Glowbot revision needs six requests.

**Measures.** Days from a change request to the paper replaced, by hall; whether it counts per card or per request, and in which month, is not defined ([DQ-21](../requirements.md#dq-21)). There is no baseline: nobody records the dates today (`HAL-49`). Requests open with no role. Out-of-date cards found in a monthly walk of one hall. Near misses where a card was involved. Santa's December question to a few elves and the veteran (`SAN-08`). Baselines and limits: [`app/README.md`](app/README.md#how-we-will-measure-success). We stop if no role gets rostered hours to confirm cards (`BRA-23`).

**Conditions** (Eira). Cards are "equipment, not elves" if the owner is a role (`EIR-14`); a name kept behind a screen is still a name (`EIR-31`). Near-miss notes must not identify anyone by shift and station (`EIR-14`), and no count is kept per bench or shift (`EIR-21`). **The questionnaire and positions added on 15 December run against this:** storing which station an elf worked was Eira's first no (`EIR-23`), and Saga would not want Elf People to record which elf speaks which language (`SAG-36`). See [priority 2](#priority-2--returners-are-treated-as-strangers). The team should decide whether to keep them or go back to languages per station.

**Who decides.** Mrs. Claus said a gap between departments would normally land on her desk, but she has no rule for settling it (`MRS-01`). She will not decide card ownership this season, and first wants to hear who writes and reads cards today, what went wrong, and what the owner would give up (`MRS-02`). Both were heard only in a group conversation. Asked alone, Santa pointed to Bram for which role keeps the cards (`SAN-13`), but Bram declined to name an owner (`BRA-20`).

## Priority 2 — Returners are treated as strangers

This was priority 2 in the 10 December pack ("Returners are treated as strangers"). It was taken out on 15 December because the prototype had nothing for it, and put back on 16 December at Bohdan's request, now that the prototype builds most of it (R1-41 to R1-56). The business statement ([`../business-statement.md`](../business-statement.md)) keeps the same steps for Year 2, each behind its own Council review. The team has not decided between the two.

**The 10 December proposal, and what is built.**

| 10 December proposal | In the prototype |
| --- | --- |
| An optional summer question to last season's elves: which hall would you like to return to? | **Built, changed.** A pre-season questionnaire for every elf, first-timers included: the station of most experience, years, language, an email or postal address, and an optional preferred station (R1-41, R1-56). Answering is expected of every elf (R1-44), not optional. |
| A view of preferences next to the roster, so staff place returners by hand | **Built, changed.** Positions are filled by hand from a list of free elves, those with most experience at the station first, the preferred station shown but never used to sort (R1-43, R1-47, R1-49). The Electronics hall responsible or the halls administrator places, not Elf People. ElfHR's roster is not touched. |
| A hall intake list for the lead with "returning elf, asked for this hall", and a planned first morning | **Partly.** A filled position shows the elf's code, years and language. There is no "returning" flag and no first-morning plan. The elf is to receive their station and position by email or post before the season (R1-52), which the 10 December pack did not have. |
| A returner classroom track | **Not built** (`P-02`). |
| Measure: share of returners placed in their previous or preferred hall | **Replaced** by the business statement's S3, "First weeks felt better" (R1-57). Not built: paper slips, outside the tool. |
| Data for placement | **New data:** every elf fills in the questionnaire (R1-41, R1-44). No ElfHR data is used (R1-19); every answer in the demo is invented. |


**The problem.** ElfHR treats a returning contract as a fresh hire and places by start date and availability; its previous-hall field "is often empty, and hall names aren't consistent between departments" (`SAG-01`), and nobody owns it (`SAG-23`). Bram: "Half my returning elves are in someone else's hall, and I don't get a say in how the roster lands" (`BRA-29`, his rough figure). ElfHR treats each returner as new, so returners repeat the classroom days (`P-02`). Mira learned her hall from a roster PDF after the classroom days (`MIR-01`, `MIR-35`, one elf), and on her first morning the hall knew nothing of her three Woodcraft seasons (`MIR-22`): a new hall learns she has worked before "Only if I tell them" (`MIR-28`). The most useful thing the lead could have known was that she had worked three seasons before, then her preferred language (`MIR-14`). Saga put roughly two thirds of returner incidents in a hall new to the elf, but could not reproduce the split (`SAG-09`), and the synthetic sample does not reproduce it (`DAT-13`). The roster does not say where to stand (`MIR-16`). About 30% of new seasonals have a first language that is neither English nor German (`SAG-07`, preferred language as a proxy).

**What the prototype does now.**

- **A questionnaire before the season** (R1-41, R1-42). On the **Questionnaire** tab, the only page the seasonal elf sees, every elf answers once: the hall, the station in it they have most experience with, years at it, the language they read best, how their working details reach them (by email or by post, with the email or postal address), and optionally a preferred station. Each answer creates a free elf with a new worker code and no name; an email can answer once, while a postal address may repeat for elves who share a home (R1-56). Santa sees how many have answered (R1-44).
- **The email or postal address is for working details** (R1-52, R1-56). The form says it is very important, because the elf will receive their station and position there a few days before the season. Post is there for elves who do not read an email: Saga could not say whether Elf People holds a personal email for every seasonal elf (`SAG-34`). This is close to the business statement's optional summer message (`MIR-34`), but nothing is sent: the demo sends no email and prints no letter, and which system would send either is not decided.
- **Positions, filled a few days before the season** (R1-46 to R1-49). A station shows its positions. A free position has a dropdown of free elves, with this station's most experienced first, then the rest grouped by the station of their most experience; each shows code, years, language and preferred station. The preferred station is shown, never used to sort or place (R1-43, `EIR-09`). The Electronics hall responsible fills Electronics positions; the halls administrator and Santa fill any.
- **One-way for the responsible** (R1-51, R1-54). A dialog asks "This is a one-way action. Are you sure you want to select this elf?" A placed elf leaves every list. Only the halls administrator (and Santa) can remove an elf, who then becomes free again. Removing an elf changes no card.

**What it solves, and what it does not.**

| Problem | Answered by the demo? |
| --- | --- |
| Returners placed without regard to their hall (`P-03`) | **Partly:** questionnaire and positions are built in the demo; whether placement uses them is open ([DQ-05](../requirements.md#dq-05) in `docs/requirements.md`). The elf's own answer replaces the empty previous-hall field (`SAG-01`, `SAG-23`), and the elves who know the station are listed first when positions are filled. Still needed before real elves: the Council's view, since using this answer in placement is what Eira wants consulted first (`EIR-09`, `EIR-32`), and a decision on who fills positions at NPE and whether ElfHR's roster follows. |
| Nobody knows what to expect on the first shift (`P-04`) | **Partly:** questionnaire and positions are built in the demo; whether placement uses them is open ([DQ-05](../requirements.md#dq-05) in `docs/requirements.md`). The elf learns their station and position by email or by post a few days before the season, and whoever fills the position sees the elf's station of most experience, years and language, which the roster PDF does not carry (`BRA-26`, `MIR-16`, `MIR-28`). Still needed: a system that sends the email or the letter, since nothing is sent in the demo, and a letter posted early enough to arrive. |
| Peer translation (`P-08`) | Partly. Each station's languages come from the elves placed there. |

**Measures** (R1-57, from the business statement). **S3 · First weeks felt better:** anonymous tea-break slips, by hall only, after Council review. Eira warned that an unsigned self-rating is still "a self-assessment of competence" (`EIR-35`, alone, a reaction), and who collects the slips is open: Bram expects "the pile sits on a bench until January" (`BRA-37`), and Saga left to Eira whether Elf People counts as neutral (`SAG-52`). **Santa's December check:** a returner walks in on day one and someone already knows she has been there before (`SAN-08`), asked of a few returners in conversation and never stored. Neither is in the demo's report.

**Conditions.** These are the business statement's reasons for keeping these steps for Year 2, and they apply to the prototype now. An email points to one elf, so the worker is no longer anonymous (`EIR-31`). A record of which stations an elf worked is an individual record (`EIR-23`), and an elf's past seasons in front of a lead are not approved by default (`EIR-11`, group round). Even a bare "returning elf" flag is an individual-level record needing rules on use, retention and no penalty for opting out (`EIR-13`). On a summer message Eira asked what elves were told when they signed and wanted it plainly optional (`EIR-38`, alone, a reaction); Mira would welcome one that does not track her (`MIR-34`, one elf). Using preferences to change rosters needs prior consultation (`EIR-09`). All are positions on described designs, not Council decisions. Before any real answer is collected the Council sees the questionnaire (R1-45, not done). A first-season elf has no station of most experience or years to give, yet both are required; 41.2% of the elves in the organisers' synthetic sample are in their first season (`DAT-01`) ([DQ-25](../requirements.md#dq-25)).

## Priority 3 — Veterans' know-how at the bench

This was part of priority 3 in the 10 December pack.

**The problem.** The same questions reach the veteran every season, because guidance at the bench is hard to find and use (`P-05`). Halvard's paper tally counted about 1,100 marks last season, on his own benches and shifts, mostly days; the team has yet to inspect it (`HAL-03`). Two benches asking the same thing earn two marks (`HAL-04`). Teaching newcomers is planned and counted nowhere (`P-07`); Bram's ~30% October output loss is his guess from walking the floor (`BRA-24`). Veterans near retirement have no named successors (`P-12`).

**What the prototype does now: the station guide.** Requirements `SG-01` to `SG-14` and the demo script: [`repeat_interruptions/business_requirements.md`](repeat_interruptions/business_requirements.md).

- **One printed binder per station.** A contents page, then one question and answer per sheet, grouped by topic, in the station's languages. It sits beside the cards and does not repeat them: an answer that depends on a board points to the card at the workplace. Halvard said a card that says to check the revision is easy, while one that says what the revision means goes wrong with the next batch (`HAL-37`).
- **The newcomer asks the hall's responsible, not the veteran.** The responsible searches the guide in the app. A question already there is shown and counted as "already in the guide". A new one is recorded as open and taken to the veteran once per shift.
- **The veteran answers aloud and never types.** The responsible writes the answer and must tick that it was read back to the veteran. Questions that can hurt someone get the fixed answer "A veteran shows this at the station" (`HAL-42`, `HAL-26`, `MIR-20`, `HAL-52`).
- **Printing.** A sheet prints with a new contents page; the whole guide can print at once. Non-English versions are marked as machine translations and are simulated in the demo.
- **January review.** Two days at the station: a three-question talk with the veteran, then every sheet is confirmed, corrected or removed. Veterans' hours can be rostered January to August, and October to December is no (`BRA-24`, `BRA-35`).
- **Report.** New questions and questions already in the guide, per hall and month, with nothing per station, shift or person (`EIR-26`, `EIR-21`).
- **Demo data.** Every Electronics station has a printed guide, 22 sheets in all, and no open questions, since the clean reset of 16 December. The questions come from the organisers' sample data (exit survey, incident log, The Hollow pages: `DAT-09`, `DAT-11`, `DAT-18`). **The answers are invented**; no veteran gave them.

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
| Works Council | Sees the design first. Hall or team level. No link to contracts, rehiring or pay. | Eira Lund | Counts by hall and month; no names. The questionnaire and positions are the open risk (`EIR-23`, `EIR-11`). Not shown to the Council. |
| Minimum group size | Not set (`EIR-05`). | Works Council | Not applied; small counts are shown as they are. |
| Elf data | ElfHR extracts need Saga's agreement. | Saga Mistel | Uses no ElfHR data. Elves come from the pre-season questionnaire, which every elf fills in; all demo answers are invented. |
| Hosting | Data stays in the North Pole data centre (company §6). | Pip Kettleby, Helga Vinter | One HTML file, no network calls, state in the browser. Host and January owner not named (`PIP-17`, `PIP-29`). |
| Logins | Personal IT logins, never a shared account (`PIP-33`); IT's access log must not track elves (`EIR-39`). | Pip Kettleby, Works Council | Role picked on a login page, no password, no name or login time kept. How a role is proved is open (R1-40). |
| Season freeze | From 1 December, core systems change only with sign-off (company §6). | Pip, Mrs. Claus | Touches no core system. |
| Budget | Over €50,000 needs Edwin; below that, nobody is named (`EDW-01`, `SAN-19`). | Edwin Ledgerwood | Not costed. |

## Asks for Gate 1

- [ ] Agree that the demo covers the station-card flow, returner placement and the station guide, and nothing else.
- [ ] Decide whether priority 2 stays in the pilot, or goes back to the business statement's Year 2 list, given `EIR-23`, `EIR-11`, `EIR-13` and `SAG-36` ([DQ-05](../requirements.md#dq-05)).
- [ ] A Works Council look at the questionnaire before any real answer is collected (R1-45, [DQ-05](../requirements.md#dq-05)).
- [ ] An answer from Pip on how a role is proved at login, given `PIP-33` and `EIR-39` ([DQ-24](../requirements.md#dq-24)).
- [ ] A slot with Mrs. Claus after the Night on who owns station cards, with the evidence she asked for (`MRS-02`, [DQ-01](../requirements.md#dq-01)).
- [ ] An answer from Bram on the role that confirms cards and the hall's responsible for the guide, with their hours (`BRA-23`, `BRA-35`, [DQ-36](../requirements.md#dq-36), [DQ-04](../requirements.md#dq-04)).
- [ ] A Works Council look at the stored fields, the readers, the report and a minimum group size (`EIR-14`, `EIR-05`, `EIR-23`, [DQ-22](../requirements.md#dq-22), [DQ-28](../requirements.md#dq-28)).
- [ ] A name for whoever decides board revisions. Nobody we interviewed knows (`TOV-02`, `TOV-03`, [DQ-03](../requirements.md#dq-03)).

**Open questions**

- Would technicians hang STOP cards, and keep a stack ready, including on the night shift (`HAL-57`, [DQ-07](../requirements.md#dq-07), [DQ-11](../requirements.md#dq-11))?
- Should one board change flag every station that uses the board, not only the one named in the request ([DQ-06](../requirements.md#dq-06))?
- Does a card hang at every position of its station, or only some? The demo assumes every one ([DQ-31](../requirements.md#dq-31)).
- Would Halvard answer a batch of questions once per shift in October, and would Bram release the time (`HAL-42`, `BRA-24`, [DQ-20](../requirements.md#dq-20))?
- Who reads each translation (`SAG-36`, `OQ-33`, [DQ-18](../requirements.md#dq-18))?
- Which system would send elves their working details by email or by post, and how early must a letter leave to arrive before the season (`SAG-34`, [DQ-16](../requirements.md#dq-16))?
- Whose budget pays below €50,000 (`EDW-01`, [DQ-32](../requirements.md#dq-32))?

## Problem register

Every problem in `docs/knowledge/problems.md`, and what the prototype does about it on 16 December 2026. The middle column uses the 10 December pack's numbering.

| Problem | In the 10 December pack | In the prototype |
| --- | --- | --- |
| `P-06` No owner of cards or revision notices | Priority 1 | **Partly:** the card flow, STOP card, roles and bells are built. Ownership is not decided. |
| `P-05` The same questions reach the veteran | Priority 1 and 3 | **Partly:** the station guide is built; untested with anyone. |
| `P-10` No incident review or near-miss record | Priority 1 | **Partly:** anonymous near-miss notes per card. |
| `P-08` Peer translation | — | **Partly:** cards and guide in each language of the elves in the station's positions; translation simulated and unread. |
| `P-07` Veteran teaching planned nowhere | Priority 3 | **Partly:** questions counted per hall and month; January days in the guide. |
| `P-12` No successors for retiring veterans | Priority 3 | **A little:** answers kept in the binder. No succession planning. |
| `P-03` Returners placed without regard to their hall | Priority 2 | **Partly:** questionnaire and positions are built in the demo; whether placement uses them is open ([DQ-05](../requirements.md#dq-05) in `docs/requirements.md`). Positions are sorted by the station of most experience. Not shown to the Council. |
| `P-02` Classroom week; returners repeat it | Priority 2 | Not built. |
| `P-04` Nobody knows what to expect on the first shift | Priority 2 | **Partly:** questionnaire and positions are built in the demo; whether placement uses them is open ([DQ-05](../requirements.md#dq-05) in `docs/requirements.md`). Station and position are to reach the elf by email or post before the season, and the elf's experience is shown when positions are filled. The demo sends no email or letter. |
| `P-14` Nobody teaches FORGE reject logging | — | Only as an open guide question at Testing. |
| `P-09` Early leavers not heard | Runner-up | Not built. |
| `P-01` Late headcount, one-day course | — | Not built. |
| `P-11` Nobody can tell if elves work alone sooner | Priority 3 (part) | Not built. |
| `P-13` No onboarding owner outside the halls | — | Out of scope. |
| `P-15` LISTA know-how with one or two people | Priority 3 (part) | Out of scope. |
