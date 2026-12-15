# Problems the evidence shows

This file is the single list of business problems that the interviews and the organisers' documents show about how seasonal elves at NPE learn the job and how veterans' know-how is kept. It holds problems only: what goes wrong, for whom, how we know and how sure we are. It proposes no fix and ranks nothing, because the sponsor declined to rank (`SAN-05`, `SAN-07`) and the team has not chosen; the IDs `P-01` to `P-15` follow an elf's path through the season and then move outward, so a number is a position, not a priority. Every statement cites rows of [findings.csv](findings.csv) or a section of the brief, `sources/organisers/brief.md` (in Git at `09446be`) or company context, `sources/organisers/company.md` (in Git at `09446be`), and each claim carries a grade from [How strong a claim is](README.md#how-strong-a-claim-is). `DAT` rows are the team's counts from the organisers' synthetic sample datasets; they describe the sample, not NPE, and do not change a stakeholder's grade. Where one bears on a claim, its strength cell says so, and a claim only the sample makes is graded `Measured in sample`. Conditions that bind every problem are gathered in [constraints.md](constraints.md) and the figures in [numbers.md](numbers.md).

Rows from the 11 December design-review sessions (`HAL-36` to `HAL-38`, `BRA-22` to `BRA-24`, `MIR-19` to `MIR-21`, `SAG-35`, `SAG-36`, `EIR-19` to `EIR-24`, `SAN-09`, `SAN-10`, `PIP-17`, `PIP-18`, `HEL-02`) were reactions to a proposal described to the speaker. They are used for what they reveal about a problem or as conditions, and are marked as reactions.

## Overview

| ID | Problem in one line | Who has it | Weakest point in the evidence |
| --- | --- | --- | --- |
| [P-01](#p-01-halls-ask-for-headcount-late-so-about-900-elves-start-mid-october-with-a-one-day-course) | Halls ask for headcount in September, so about 900 elves start mid-October with a one-day course | Late-signing elves, the halls that receive them | Elf People has not compared late starters with the October group |
| [P-02](#p-02-the-classroom-week-cannot-prepare-an-elf-for-their-hall-and-returners-sit-all-of-it-again) | The classroom week cannot teach anything about the hall, and returners sit all of it again | All seasonal elves, returners most | No measured link between course length or content and readiness at a station |
| [P-03](#p-03-returners-are-placed-without-regard-to-the-hall-they-know) | Returners are placed without regard to the hall they know or want | Returning elves, receiving leads | The 45% has an unknown denominator; the returner incident split cannot be reproduced |
| [P-04](#p-04-on-the-first-shift-neither-the-lead-nor-the-elf-knows-what-to-expect) | On the first shift neither the lead nor the elf knows what to expect | Every newcomer to a hall, hall leads | How an elf learns their hall is unknown; the roster email was withdrawn |
| [P-05](#p-05-the-same-questions-reach-the-veteran-every-season-because-guidance-at-the-bench-is-hard-to-find-and-use) | The same questions reach the veteran every season, because guidance at the bench is hard to find and use | Newcomers at the bench, the veterans they ask | One technician's tally, unseen by the team, with no flag for what is safe to answer |
| [P-06](#p-06-nobody-asked-could-name-an-owner-of-station-cards-or-revision-notices-so-out-of-date-guidance-stays-in-use) | Nobody asked could name an owner of station cards or revision notices, so out-of-date guidance stays in use | Elves who follow cards, setup technicians | Halvard's two accounts of the last card change conflict; the revision source is unnamed |
| [P-07](#p-07-teaching-newcomers-falls-on-veterans-and-is-planned-and-counted-nowhere) | Teaching newcomers falls on veterans and is planned and counted nowhere | Veterans who teach, hall output | The 30% is one person's guess; neither Bram nor Finance can show a link to overtime |
| [P-08](#p-08-elves-who-read-neither-english-nor-german-depend-on-unplanned-peer-translation) | Elves who read neither English nor German depend on unplanned peer translation | About 30% of new elves, the returners who translate | Language mix unknown; no case of harm recorded |
| [P-09](#p-09-elves-who-struggle-or-leave-early-are-not-heard-and-what-is-heard-has-no-formal-route-back) | Elves who struggle or leave early are not heard, and what is heard has no formal route back | New elves, early leavers, returners between seasons | 14% is one review; callers reach a third of leavers, not chosen carefully |
| [P-10](#p-10-nobody-asked-could-point-to-a-review-of-incidents-or-a-record-of-near-misses) | Nobody asked could point to a review of incidents or a record of near misses | Elves in their first weeks in a hall, halls | The 58% is Saga's alone and unchecked by Workshops or Quality |
| [P-11](#p-11-nobody-can-tell-whether-an-elf-works-alone-sooner) | Nobody can tell whether an elf works alone sooner | Santa, Elf People, Workshops | The two-week baseline is recalled; no dataset has been inspected |
| [P-12](#p-12-station-know-how-held-by-veterans-near-retirement-has-no-named-successors-and-no-known-route-to-pass-on) | Station know-how held by veterans near retirement has no named successors and no known route to pass on | Electronics setup stations, the halls | Eligibility is not a departure date; no measured time to train a successor |
| [P-13](#p-13-nobody-asked-could-name-an-owner-of-onboarding-outside-the-production-halls) | Nobody asked could name an owner of onboarding outside the production halls | About 3,600 seasonal elves in the Depot, hubs, Letters Office, Family Relations and other departments | Rests on group-round rows; Greta's standing as an interviewee is disputed |
| [P-14](#p-14-nobody-asked-could-say-who-records-a-reject-in-forge-and-teaching-it-is-nobodys-job-on-paper) | Nobody asked could say who records a reject in FORGE, and teaching it is nobody's job on paper | Newcomers in Electronics, veterans | One hall; nobody could say who enters a reject |
| [P-15](#p-15-system-know-how-such-as-lista-sits-with-one-or-two-people-and-has-no-tested-handover) | System know-how such as LISTA sits with one or two people and has no tested handover | IT, the systems the season runs on | Outside seasonal onboarding; rests on Pip and the organisers' documents |

## P-01 Halls ask for headcount late, so about 900 elves start mid-October with a one-day course

**Who has it.** Seasonal elves who sign after 1 October, the halls and veterans who receive them in the busiest weeks, and Elf People, who hire against the requests.

**What happens today.** The brief puts hiring between May and September (brief §3), but the halls send their requests in September, once the FORGE plan is firm, mostly as a number per hall (`BRA-09`, `SAG-20`). About 900 new seasonal elves signed after 1 October last season, started mid-month and got a one-day version of the general course; Saga puts the late signing down to the September requests (`SAG-15`, `SAG-47`). Asked alone twice, she could not list what the one-day version leaves out and named the trainers, whom the host does not put on; their first morning on the floor is left to the lead (`SAG-15`, `SAG-47`). Halvard sees his largest group of newcomers in mid-October but cannot tell late starters apart at the bench (`HAL-20`). In October Elf People handles calls about unexpected people or headcounts one at a time (`SAG-14`).

**What it costs.** Saga gave no hall breakdown for the roughly 900 new seasonal elves (`SAG-15`). In the organisers' synthetic sample, 437 of 3,000 started after 6 October (306 first-season elves and 131 returners). All 437 attended the one-day course and 61.6% had blank completion flags (`DAT-06`). Elf People has not compared their readiness, early leaving or survey scores with the October group (`SAG-15`). How often the September number changes what was already hired is unknown (`SAG-20`), and Saga gave no ranking of roster complaints or time to resolve them (`SAG-14`).

**How strong the evidence is.**

| Claim | Findings | Strength |
| --- | --- | --- |
| About 900 new seasonal elves signed after 1 October and got a one-day course | `SAG-15`, `SAG-47` | Repeated. Volunteered in a group round and alone to an open question that did not carry it (`SAG-47`). The synthetic sample counts both first-season elves and returners by start date and has no signing date (`DAT-06`) |
| In the sample, late starters' completion is mostly unrecorded, against 98% for on-time starters | `DAT-06` | Measured in sample |
| Halls send headcount requests in September | `BRA-09`, `SAG-20`, `SAG-15` | Group only on the record: Bram and Saga said it in the same round (`ROUND-1`), and whether Saga repeated the September point in `SAG-4` is not recorded. Bram corrected a question that said "spring" |
| Elf People does not compare late starters with the October group | `SAG-15` | Group only |
| Late starters cannot be told apart at the bench | `HAL-20` | Group only |

**Disputed, withdrawn or unknown.**
- The September timing comes from interviews, not from the brief (brief §3).
- An earlier session file said late starters "arrive in the busiest weeks with the least preparation". No row measures their preparation.

**What any fix would have to respect.**
- Saga: the budget is decided in February, recruitment starts in May and onboarding is planned over the summer (`SAG-12`; brief §2).
- Saga, reacting to a described proposal: there must be an answer for elves who start late (`SAG-35`).
- Organisers: any change to how elves are rostered needs the Works Council (brief §7).

Full conditions: [constraints.md, rostering, placement and classroom changes](constraints.md#rostering-placement-and-classroom-changes).

**Formerly.** C2 (session files); Q-08 in part (review questions); none in the claim ledger; Problem 3 in part (plain enterprise brief); not in a priority (Gate 1 pack).

## P-02 The classroom week cannot prepare an elf for their hall, and returners sit all of it again

**Who has it.** All seasonal elves, about 9,500 in Season 2025, and returners most, about 60% of them (brief §5); Elf People, who own the course.

**What happens today.** Seasonal elves sit three days at the Training Hall in the first week of October, each week's group together (brief §3); late signers get one day (`P-01`). The course is the same for all halls and other departments: company history, the Charter, a 45-minute safety video, payroll and the wiki, in English or German (`SAG-06`, `SAG-18`). Rostering comes after the classroom week, so elves do not yet know their hall, team or shift, and nothing hall-specific can be handed out as the week is sequenced today (`SAG-31`, `SAG-32`; brief §3). Mira described the same pattern every season, with "nothing about the hall itself, the machines, or who to ask" (`MIR-25`), and said the first time her hands met the work was the first shift (`MIR-27`). Saga's team owns the roughly 120 slides and has not completed a full review since 2022, and some slides name systems or rules that have changed (`SAG-18`; brief §6). No slide in the organisers' synthetic sample names a production hall. The notes leave hall rules to the halls. At least eight slides have dated references or notes flagging possible changes (`DAT-14`, `DAT-15`). ElfHR treats every season as a new hire, so the only shorter course is the late starters' one day (`SAG-22`). In her fourth season Mira found only the safety video worth hearing again (`MIR-13`) and had asked to skip the course (`MIR-05`); repeating it is said in the corridor, but elves have not brought it to the Council as a formal complaint (`EIR-25`).

**What it costs.** The 98% completion figure counts elves who attended all three days, and ElfHR has no matching measure of readiness for a station (`SAG-03`; brief §5). Only 38% of survey respondents said onboarding prepared them well, and the survey reaches finishers only (`SAG-04`). In the synthetic survey sample, repeating the three days is the most frequent answer under what was missing, mostly from returning respondents (`DAT-09`). No row measures the time returners spend repeating the course; an earlier session file's "Up to 3 days × ~5,500 returners" was a theoretical upper bound. Saga twice asked for five days (`SAG-13`, `SAG-41`) but has no trial or first-shift outcome to support it and does not know whether it would change what happens in the halls: "I don't see the floor once the elves are on it" (`SAG-41`).

**How strong the evidence is.**

| Claim | Findings | Strength |
| --- | --- | --- |
| The classroom days come before rostering, so nothing hall-specific can be handed out there | brief §3; `SAG-31`, `SAG-32`, `MIR-01` | Organisers' document |
| ElfHR treats a returner as a new hire | `SAG-01`, `SAG-14`, `SAG-22`, `MIR-01` | Repeated |
| The course is generic and has nothing on the hall | `SAG-06`, `MIR-25`, `MIR-13` | Two people. No slide in the synthetic sample names a production hall (`DAT-14`) |
| The slides were last revised in 2022 | brief §6; `SAG-18` | Organisers' document. The synthetic sample's 112 slides were all last revised in 2021 or 2022 (`DAT-14`) |
| In the sample, returning respondents most often name repeating the three days as missing | `DAT-09` | Measured in sample |
| 98% completion measures attendance, not readiness | brief §5; `SAG-03` | Organisers' document |
| A returner finds little worth repeating apart from safety | `MIR-05`, `MIR-13` | Group only. One returner |

**Disputed, withdrawn or unknown.**
- Saga holds that the three days contain what everyone needs, including the Charter and payroll (`SAG-13`, `SAG-41`); Mira's view is one returner's (`MIR-05`).
- Neither three nor five days has a measured effect on readiness at a station; assignment, language and start date could matter as much (`SAG-13`).
- Bram's first reaction to the brief was that he needs elves who can run a station, not elves who have seen a slide (`BRA-28`); he was not asked about the course directly again.

**What any fix would have to respect.**
- Saga would keep Charter and safety coverage for returners and is wary of adding to the classroom week without removing something (`SAG-13`, `SAG-35`).
- Saga and Eira each expect the Council to want to see returners moved out of classroom days; neither could say whether it formally counts as scheduling (`SAG-26`, `EIR-13`).
- Eira: the Council would not object to recognising prior seasons in itself (`EIR-25`).
- Eira and Saga want the receiving hall ready; Bram has not asked his leads who would receive early returners (`EIR-13`, `SAG-26`, `BRA-18`).

Full conditions: [constraints.md, rostering, placement and classroom changes](constraints.md#rostering-placement-and-classroom-changes).

**Formerly.** C7 in part (course content) and C11 (session files); Q-08 (review questions); C-01 in part, C-03 in part, C-04 (claim ledger); Problem 3 in part (plain enterprise brief); Priority 2 in part (Gate 1 pack).

## P-03 Returners are placed without regard to the hall they know

**Who has it.** Returning seasonal elves, about 60% of about 9,500 (brief §5); the hall leads who receive them; Elf People, who roster them.

**What happens today.** ElfHR holds each elf's previous hall, seasons worked and preferred language, but assigns by start date and availability and does not use the previous hall (`SAG-01`, `SAG-14`). In Saga's review of 2025 records about 45% of returners went back to the same hall or team (`SAG-02`); Bram, unprompted, puts half of his returners in someone else's hall and says he gets no say in how the roster lands (`BRA-02`, `BRA-29`). Saga knows of no case of Elf People asking returners which hall they want, and Mira remembered no chance to say (`SAG-38`, `MIR-01`). After three seasons in Woodcraft, Mira learned from a roster PDF that she was in Assembly & Wrapping, "and nobody said why", and in another conversation said again, unasked, that ElfHR "still put me in a different hall" (`MIR-01`, `MIR-25`); there she needed help anew with locations, whom to ask and what to do when something went wrong (`MIR-09`, `MIR-17`). Returners she knew who went back to their old hall were working by lunch (`MIR-01`), though a same-hall returner still meets unannounced changes and may need supervision after a change to a board or guard (`MIR-17`, `BRA-02`). The previous-hall field is often empty and hall names are inconsistent, and Saga said the halls know their veterans better than her records do (`SAG-01`, group); she does not know who is meant to fill the field or at which step it is lost, and Pip does not know whether ElfHR copies it into a new contract (brief §6; `SAG-23`, `PIP-19`). Neither Saga nor Pip could name who can change the assignment rule; asked again alone, Saga could not say who set it up or how it is configured and described no "neat sign-off chain" (`SAG-16`, `SAG-48`, `PIP-10`).

**What it costs.** The 45% compares each returner with the previous hall on record; prior halls can be missing, names vary and Saga could not reconstruct the denominator or explain how blanks and variants were treated (`SAG-02`, `SAG-55`). In the organisers' synthetic sample the same share is 45% only with names normalised and blanks left out, and 29% over all returners, so the figure depends on the denominator (`DAT-04`). Saga put roughly two thirds of reported returner incidents in a hall new to the elf, but cannot say how a hall was classified as new or promise the count can be repeated (`SAG-09`, `SAG-42`, `SAG-56`); the synthetic incident sample does not reproduce it (`DAT-13`). Comparing early leaving of same-hall and moved returners would be new work (`SAG-40`). Mira could not put a number of days on what a move costs her (`MIR-09`). Mira would be surer to return if put back where she knows the work, and would stay home after "another year of starting from zero in a hall nobody explained" (`MIR-26`); that is one elf's intention, not a return rate.

**How strong the evidence is.**

| Claim | Findings | Strength |
| --- | --- | --- |
| Saga could explain neither the treatment of blanks and variants nor the new-hall classification | `SAG-55`, `SAG-56` | Once, alone for these specific questions. Both figures were supplied in the question, so their grades below stay unchanged |
| About 45% of returners went back to the same hall or team; about half are elsewhere | `SAG-02`, `BRA-02`, `BRA-29` | Two people. The synthetic sample gives 45% under one definition only (`DAT-04`) |
| ElfHR treats a returner as a new hire and does not use the previous hall | `SAG-01`, `SAG-14`, `SAG-22`, `MIR-01` | Repeated |
| A move to a new hall makes a returner start over on locations and whom to ask | `MIR-01`, `MIR-09`, `MIR-17` | Repeated. Mira alone in `MIR-1` and `MIR-2` |
| A returner to the same hall asks about changes nobody announced | `MIR-17` | Once, alone |
| Nobody known to Mira or Saga has asked returners which hall they want | `MIR-01`, `SAG-38` | Two people. Mira alone, Saga in a group round |
| The previous-hall field is often empty, with no known owner | brief §6; `SAG-23`, `PIP-19` | Organisers' document for the gaps; the missing owner is Group only. In the synthetic sample 626 of 1,763 returners have none (`DAT-04`) |
| Two thirds of returner incidents were in a hall new to the elf | `SAG-09`, `SAG-42` | Once, alone. Not reproducible by the speaker, and not reproduced from the synthetic sample, where marked cases are 37% of returner incidents, a lower bound (`DAT-13`) |
| In the sample, returning respondents name being put back in their old hall, and knowing the job but not the hall, among what was missing | `DAT-09` | Measured in sample |

**Disputed, withdrawn or unknown.**
- A hall match is a partial measure of familiarity: a same-hall returner can still face a changed station (`BRA-02`, `MIR-17`). ElfHR assigns a hall or team and a shift, not a station (brief §3), and a roster shows who was placed at a station, not who can run it (`EIR-24`).
- Who can change the ElfHR rule, Elf People, IT or the vendor, is unknown; Pip wanted Mrs. Claus's view (`SAG-16`, `PIP-10`).
- Whether hall leads ask returners informally is not ruled out (`SAG-38`).

**What any fix would have to respect.**
- Eira: asking a returner's preferred hall can be voluntary; using preferences, or offering the previous hall, changes the roster and in her view needs prior consultation, which cannot happen midseason (`EIR-09`, `EIR-04`).
- Eira: even a "returning elf, asked for this hall" flag is an individual record, and prior seasons in front of a lead are not approved by default (`EIR-13`, `EIR-11`); a voluntary spoken question with nothing written is "a conversation", but acting on the answer in placement or treatment is something she would want to see first (`EIR-32`).
- Saga and Eira, each alone, were against joining HR rows and incidents at the level of an elf; Saga wants any fresh count aggregate only, with small cells suppressed and the Council seeing the request first (`SAG-42`, `EIR-26`).
- Eira, on a teammate's described design: nothing from a station count should change who is rostered where without consultation (`EIR-24`).

Full conditions: [constraints.md, rostering, placement and classroom changes](constraints.md#rostering-placement-and-classroom-changes) and [data about individual elves](constraints.md#data-about-individual-elves).

**Formerly.** C1 (session files); Q-01 (review questions); C-01 in part, C-02, C-03 in part, C-25 (claim ledger); Problem 3 (plain enterprise brief); Priority 2 (Gate 1 pack).

## P-04 On the first shift neither the lead nor the elf knows what to expect

**Who has it.** Every elf on a first morning in a hall, first-season or returning; the hall leads who receive them.

**What happens today.** Rosters go to the halls as PDFs (brief §3) with names, shifts and halls (`BRA-01`), around the classroom week (`BRA-09`) and days rather than weeks before the first shift (`SAG-32`). The hall lead prints the PDF, posts it by the hall door and matches names to stations mostly from memory, and pairings are worked out on the floor (`BRA-19`, `BRA-09`). By Bram's account the PDF carries no history, so a lead learns an elf's experience by asking, which nobody has time for on a first morning, or by watching (`BRA-26`, `BRA-01`); asked alone, he said matching names to stations lives on the lead's own spreadsheet or whiteboard "as far as I know", and he could not say every hall writes it down (`BRA-33`); Saga does not know what the PDF holds beyond the assignment or whether preferred language reaches it (`SAG-01`, `SAG-16`). How each elf is told their hall is unknown: Saga could not say when asked twice, and knows of nothing sent to elves between the classroom week and the first shift (`SAG-32`, `SAG-34`). The roster does not say where to stand, so Mira arrives early to find her team (`MIR-16`); in her new hall she got the first-timer welcome and was put beside a veteran to follow (`MIR-22`). Asked alone, she said a new hall learns she has worked before "Only if I tell them", and once she did, people were nicer but "nothing official changed" (`MIR-28`). Elves learn their hall "Mostly through the roster PDF", which gives hall or team and shift and nothing else; the rest is asking around (`MIR-29`). She names the question that comes up every year as "where do I actually find out what I'm supposed to be doing?" (`MIR-12`), recalls first-week workers waiting with little direction (`MIR-04`), and found whom to ask by watching whom others went to (`MIR-24`). In the exit survey's free text the common gap is not knowing what to do in the hall in the first days (`SAG-29`).

**What it costs.** Not measured; Saga read the survey comments and did not count them (`SAG-29`). Elf People's callers hear "I didn't know what I was supposed to do" among the top reasons for leaving early (`SAG-05`; see `P-09`). Mira said the most useful thing a lead could have known was that she had worked three seasons before, and that she spent the first few days proving it (`MIR-14`); she gave no count of days.

**How strong the evidence is.**

| Claim | Findings | Strength |
| --- | --- | --- |
| Rosters reach the halls as PDFs with name, shift and hall, and no history | brief §3; `BRA-01`, `BRA-19`, `BRA-26`, `BRA-33` | Organisers' document for the PDFs; Repeated for the content (Bram alone in `BRA-1` and `BRA-5`) |
| How each elf is told their hall is unknown to Elf People | `SAG-32`, `SAG-34` | Unknown, twice |
| The roster reaches each elf by email, on their own phone | `MIR-17`, `MIR-18`, `SAG-32` | Withdrawn |
| Elves report not knowing what to do in their hall in the first days | `SAG-05`, `SAG-29`, `MIR-04`, `MIR-12` | Two people. Saga alone from callbacks and comments, Mira from her own seasons |
| A new hall learns a returner has worked before only if she says so | `MIR-28`, `MIR-22`, `MIR-14` | Once, alone. The two group accounts differed; `MIR-28` reconciles them |

**Disputed, withdrawn or unknown.**
- `MIR-17` against `MIR-18`: Mira first said the roster PDF reaches her by email and she reads it on her phone, from a question that offered email as an option; asked again alone, she did not remember how it arrived.
- `MIR-22` against `MIR-14`: in round 2 Mira did not mention her three seasons; in round 3 she had to keep saying she knew the work. Asked alone, she said the hall knows only if she tells them, and telling changed how people treated her but nothing official (`MIR-28`).
- Bram's round-2 answer says the PDF shows "a station or team" (`BRA-26`, group); alone he said hall or team and shift, with the station not in front of him (`BRA-33`), as in `BRA-01` and the brief. The team has not inspected a blank roster.
- How many days pass between rostering and the first shift is unmeasured (`SAG-32`).

**What any fix would have to respect.**
- Eira: any individual detail shown to a lead, even "returning elf", needs Council rules on use, retention and opting out (`EIR-11`, `EIR-13`).
- Eira, on a described page: no elf should be expected to prepare unpaid, nobody's first morning should go worse for not reading it, and nothing should bring phones closer to stations (`EIR-17`, `EIR-18`).
- Pip: a page reachable from outside the network is his decision; he wants owner, upkeep, hosting, patching and logs named first and gave no approval (`PIP-15`, `PIP-16`).
- Reacting to a described proposal, Mira would ignore material that is general, long, old or contradicts the elf beside her (`MIR-19`), and Saga wants anything for a hall in place before the first Monday after the classroom week (`SAG-35`).

Full conditions: [constraints.md, what may go on a card or sheet](constraints.md#what-may-go-on-a-card-or-sheet) and [logs and analytics](constraints.md#logs-and-analytics).

**Formerly.** C10 and C6 in part (the unaddressed first days) (session files); Q-10 in part (review questions); C-26 (claim ledger); Problem 3 in part (plain enterprise brief); Priority 2 in part (Gate 1 pack).

## P-05 The same questions reach the veteran every season, because guidance at the bench is hard to find and use

**Who has it.** Newcomers at the bench, and the veterans they ask instead of a card or a page.

**What happens today.** Halvard's paper tally, kept since 2022, recorded about 1,100 questions last season, and about 25 questions made up roughly 70% of the marks, the same ones every year; sorting them from memory he made three piles: where things are, which thing is which (the board revision) and how to do something in the system (logging a reject in FORGE) (`HAL-03`, `HAL-19`). One morning a newcomer spent about ten minutes identifying a board revision, two more benches asked the same, and the answer was the stamp in the corner of the board (`HAL-01`). Santa heard the same floor question a week apart and nobody he asked could tell him where the answer lived (`SAN-02`). Halvard and Mira report no screens at the benches and phones kept in lockers (`HAL-10`, `HAL-33`, `MIR-03`, `MIR-16`), so Mira last used The Hollow on the classroom tour (`MIR-08`), and Pip had read the low view counts as "people just don't look" (`PIP-04`). Halvard's first-hour walk of the row (what is hot or live, where spares and glasses are, a good joint from a bad one) is written nowhere and repeated in person every October (`HAL-32`). Most newcomers walk past his old laminated cards to him; the cards that do get read hang at the exact spot and carry an answer that does not change (`HAL-38`). When an answer disagrees with the card, "the veteran wins" (`MIR-03`), and on thinner night shifts an elf who cannot use a card may wait or guess (`HAL-10`).

**What it costs.** The 1,100 marks cover one technician's benches, mostly day shifts, and the team has not seen the transcription (`HAL-03`, `HST-02`). Two benches asking the same thing earn two marks, and the tally holds no names, coaching minutes or record of who stayed silent (`HAL-04`). It mixes routine questions with tasks that need supervision, so no avoidable share or recoverable time can be calculated (`HAL-05`). Halvard gave no count per pile (`HAL-03`) and has never counted card use (`HAL-38`).

**How strong the evidence is.**

| Claim | Findings | Strength |
| --- | --- | --- |
| About 1,100 marks, about 25 questions carry roughly 70%, the same every year | `HAL-03`, `HAL-19` | Repeated |
| The common questions are kinds paper can carry: where things are, and answers that do not change | `HAL-03`, `HAL-14`, `HAL-38`, `MIR-20` | Two people |
| Hands-on skill has to be shown by a person at the station | `HAL-06`, `HAL-07`, `HAL-23`, `MIR-02`, `MIR-20` | Two people. Halvard alone (`HAL-1`) and Mira alone (`MIR-1`); the welcome page only carries Halvard's persona line |
| A bench card can answer "which revision is this board" | `HAL-15`, `HAL-23`, `HAL-37`, `HAL-47`, `HAL-64` | Conflicting. Four accounts say yes, including an open question alone (`HAL-47`); `HAL-37` says never |
| Benches have no screens and phones stay in lockers | `HAL-10`, `HAL-33`, `MIR-03`, `MIR-16`, `MIR-18`, `EIR-18` | Repeated |
| The Hollow is not used on the floor | `HAL-10`, `MIR-08`, `PIP-04` | Two people |
| Every hall lead hears the same repeat questions, with no standard teaching kit, by Bram's account | `BRA-14` | Group only. The question supplied Halvard's tally |

**Disputed, withdrawn or unknown.**
- `HAL-15` and `HAL-23` against `HAL-37`: earlier Halvard allowed a newcomer to match a legible stamp to a current reference, and a card to answer a revision lookup "if kept honest"; reacting to a described proposal, he said he would never put "which board revision is this" on a card, because a card that says what a revision means is wrong the day a new batch arrives. Asked alone later with an open question, he said a card can tell a newcomer "which revision is which, by the markings on the board", that what it means for setup comes from standing beside someone, and that he cannot say where the line sits on paper (`HAL-47`). All four accounts keep what a revision means off the card.
- Whether any hall outside Electronics writes its repeat questions down is unknown to Bram (`BRA-14`).
- Fewer questions may mean elves hesitate to ask rather than know more (`HAL-12`, `MIR-04`; see `P-11`). Reacting to a described proposal, Halvard expected a sheet to cut "the third time I'm asked, not the first" (`HAL-36`); the tally counts both.
- Seasonal wiki accounts are created around the classroom week, and the only screen Pip could confirm is in the training room (`PIP-08`).

**What any fix would have to respect.**
- Halvard would show the tally only if he can stand there while it is read, with no October typing for him, and for help at the station rather than classroom seats (`HAL-26`).
- Halvard: a soldering card must show pre-switch-on checks and what to do when something smells wrong, readable gloved at arm's length (`HAL-23`); reacting to a proposal, he would keep off a card what a revision means and any "is this right?" question (`HAL-37`).
- Mira, reacting to a proposal: she would not trust from paper anything that can hurt someone, depends on the machine or changes in the season (`MIR-20`).
- Eira, on a described design and not as a Council decision: a question count at hall level only, with no record of who asked (`EIR-21`, `EIR-26`); Bram: not "one more number somebody holds against a hall" (`BRA-17`).

Full conditions: [constraints.md, what may go on a card or sheet](constraints.md#what-may-go-on-a-card-or-sheet) and [measurement and counts](constraints.md#measurement-and-counts).

**Formerly.** C4 in part (unreachable on the floor) and C5 (session files); Q-02 and Q-10 in part (review questions); C-05, C-07, C-08, C-09 in part, C-24, C-29 (claim ledger); Problem 1 in part (plain enterprise brief); Priority 1 in part and Priority 3 in part (Gate 1 pack).

## P-06 Nobody asked could name an owner of station cards or revision notices, so out-of-date guidance stays in use

**Who has it.** Elves who follow a card at a station; the setup technicians and hall leads who find and fix wrong cards; Quality, who release batches made at those stations.

**What happens today.** Asked who checks a station card before it goes up, Halvard said "Mostly nobody, if I'm honest": he checks his own against the station and the lead may glance at it (`HAL-24`). Santa, asked alone, does not know who holds the job and said what happens at a station is Bram's to say (`SAN-13`). Each hall keeps its own cards, the lead or whoever set up the station fixes one when it gets in someone's way, by Bram's account there is no list or sign-off, and he learns a card was wrong when an elf does something the wrong way round (`BRA-20`, `BRA-11`). On the last change on his row Halvard wrote, laminated, tried and taped up the new card himself, nobody checked it but him, and nobody ever gave the job to anybody (`HAL-34`); some cards on his stations predate him, and an out-of-date one is found when somebody follows it and it is wrong (`HAL-39`). Nobody asked described a notice of a board revision reaching the hall: Halvard spotted the last change when the new Glowbot boards turned up (`HAL-35`, `HAL-17`), Bram could point to no person or step by which Workshops tells a hall (`BRA-15`), and Tove could name no one who decides revisions and has no process in front of her for announcing them (`TOV-02`, `TOV-03`). Until a new card is printed the card and the whiteboard disagree, and the elf trusts whichever Halvard last pointed at: "It works because I'm standing there" (`HAL-02`). Handover between shifts is spoken, and Halvard could not confirm what nights receive (`HAL-21`, `HAL-33`). A stale card led to an incorrect setup that Halvard caught before anyone was hurt (`HAL-11`). In The Hollow, 61% of about 9,000 pages had not been edited in three years and about 1,400 had no owner; Asked alone, Pip said anyone with a login can edit most pages, a note about a page whose owner left "sits there", and nobody has checked which pages are correct (`PIP-27`); he described no formal route for reporting a wrong page and no offboarding step he knows of to reassign a leaver's pages, and the sample pages carry no structured field for station or revision (`PIP-01`, `PIP-12`, `PIP-07`). The organisers' synthetic Hollow sample has 1,421 pages without a live owner, most of its most-viewed pages were last edited before 2024, and its page texts give conflicting answers on the same task (`DAT-16`, `DAT-17`, `DAT-18`).

**What it costs.** Halvard could not count affected stations or annual revision changes (`HAL-17`), and how often a stale card is followed is unknown (`HAL-39`). Near misses are not recorded (see `P-10`). The wiki audit measured age, ownership and views, not accuracy at a station (`PIP-01`); reacting to a described proposal, Pip said nobody knows which pages are current (`PIP-17`), and better search "just finds the stale ones faster" (`PIP-23`). The cards, the bench whiteboards and the hall spreadsheet could be compared for dates, but nobody has done it (`HAL-44`).

**How strong the evidence is.**

| Claim | Findings | Strength |
| --- | --- | --- |
| Nobody asked knew of a revision notice reaching the hall before the board does | `HAL-17`, `HAL-35`, `BRA-15`, `TOV-02`, `TOV-03` | Repeated |
| Checking a card is unassigned. Setup technicians have authority while leads sign off on stations | `BRA-41` to `BRA-43` | Once, alone for the division of duties. The question assumed technicians were teaching |
| On a described October wrong-card workflow, new elves hesitate to pull a card ("They'll think they are the mistake"), and Halvard has seen a card "fixed" by someone who never stood at that station | `HAL-60`, `HAL-61` | Once, alone. Reaction to a described workflow in Electronics (`HAL-11`); adds an observation to `HAL-36` |
| Halvard knows cards made in the hall and has never seen one copied from a wiki page | `HAL-63` | Once, alone. Short questions about wiki use, limited to his experience |
| Bram calls withdrawal the lead’s decision. Halvard usually decides what goes back up at his benches | `BRA-48`, `HAL-65` | Once, alone for each account. Separate pilot questions, roles offered to Bram. Neither identified a written rule |
| Halvard has found stale cards at handover and relies on spoken notice for pen changes | `HAL-66`, `HAL-67` | Once, alone. His benches, frequency unknown |
| Bram said stopping a pilot over a stale copy depends on station and content | `BRA-49`, `BRA-22` | Once, alone. Offered two options in a different scenario from the earlier proposal. Halvard distinguished stations when prompted but spoke about stopping the floor (`HAL-66`) |
| Bram cannot list which stations need a Stop Card or are safe without a card, deferring to setup technicians and Quality | `BRA-44`, `BRA-45` | Once, alone. Reaction to a described October Electronics scenario (`BRA-10`) |
| Mira can discover a change through correction after a mistake, and the laminated card can be stale | `MIR-36`, `MIR-37` | Once, alone. Her two halls give no evidence of night handover in Electronics |
| The hall owns its station cards in practice, and nobody has been given the job | `BRA-11`, `BRA-20`, `HAL-34`, `BRA-23`, `SAG-35` | Two people |
| Nobody will own the cards because the owner carries the blame | `HAL-29`, `BRA-16`, `HAL-34`, `BRA-20` | Withdrawn |
| After the last change the old card stayed up and a reprint could take a week or more | `HAL-02`, `HAL-34`, `HAL-35`, `HAL-36` | Conflicting |
| 61% of wiki pages unedited for three years, about 1,400 without an owner | `PIP-01` | Once, alone. The team counted 1,421 pages with blank or deactivated owners in the synthetic sample (`DAT-16`). The age share depends on the cutoff (`DAT-17`) |
| Sample pages contradict each other on the same task. The team classified most texts as placeholders or pointers | `DAT-18` | Measured in sample |
| A stale card led to an incorrect setup, caught before harm | `HAL-11` | Once, alone |
| Quality knows of no step that reviews floor cards | `TOV-01`, `TOV-02` | Group only |

**Disputed, withdrawn or unknown.**
- `HAL-02` against `HAL-34`: in the first account the old card stayed pinned up and a reprint could take a week or more; asked alone later, Halvard put the old card in the bin and had the new one up in less than weeks (`HAL-35`). They may describe different changes. A third account alone, of an earlier Glowbot change, has no date, maker or duration, has someone in the hall laminating instead of him, and adds "Nobody keeps a list of the cards" (`HAL-49`). All share that nobody signs after him and nobody has the job.
- Blame as the reason nobody owns the cards was heard only in round 3, where Bram gave it first and Halvard after him (`BRA-16`, `HAL-29`); asked alone, neither mentioned it (`HAL-34`, `BRA-20`). Bram still declined to name an owner; the reason is withdrawn.
- Bram describes leads and setup staff clearing changes and telling the incoming shift (`BRA-04`); Halvard could not verify what nights received (`HAL-02`, `HAL-21`). No night-shift lead was available (`HST-01`, `HST-03`).
- Bram's question told him Quality does not announce revisions, which Tove had not said (`BRA-15`, `TOV-03`).
- Halvard's morning of stopping a row over an unshown revision (`HAL-18`, round 1) may be the same event as `HAL-11`, and he did not take the story up when it was put to him in round 2 (`HAL-24`).
- Tove and Mrs. Claus were heard only in group rounds. The host has repeatedly listed seven interviewees without them and refused Mrs. Claus three times (`HST-04`, `HST-05`, `HST-06`); one host answer named Tove as available and did not name Mrs. Claus (`HST-03`).
- Whether a hall lead can edit a wiki page directly is unknown (`PIP-09`), and older pages rank high in search (`PIP-02`).

**What any fix would have to respect.**
- Santa: he would care that no elf is hurt or wrong "because a card said something that stopped being true", and safety comes first (`SAN-08`, `SAN-11`).
- Halvard: an owner must have stood at the station, be told of revisions and have the time, and he will not own "a pile of pages" (`HAL-29`, `HAL-42`); reacting to a simplified Stop Card workflow, he flagged that in October the lead is overloaded and new elves will not pull a card they were told is right ("They'll think they are the mistake"), noted he has seen a card "fixed" by someone who never stood at that station, declined to design a lightest check, and said he runs the station before trusting a card (`HAL-60` to `HAL-62`). Bram, reacting to a proposal, wants rostered hours outside October and the say to pull a wrong card the same day (`BRA-23`); on an October Stop Card scenario, he called a Stop Card "a good idea on paper" but put which stations get it with setup technicians and Quality, could not list safe stations, and warned that "send them to a person" leaves stations idle when no setup technician is free (`BRA-44` to `BRA-46`).
- Eira: cards are "equipment, not elves", provided the owner is a role and near-miss notes cannot identify anyone (`EIR-14`); a tool that keeps the name of the elf who confirmed an answer "isn't anonymous", and she listed what would have to be true if a name is kept (`EIR-31`). On a hall report with only hall-level counts of station cards (checked current, Stop Card up, unchecked; no names, roles, shift times or durations), she called it a record about equipment and the hall, inside the agreement, and said she would not open with "no" on the description, while flagging small single-technician or single-shift units, frequent refresh showing who was on, and use to compare halls as a verdict on people or ask who was responsible, and wanting to see the design before it runs (`EIR-49` to `EIR-51`; her position, not a Council decision or approval).
- Mrs. Claus has no rule for settling ownership, will not take it this season and promised no date (`MRS-01`, `MRS-02`).

Full conditions: [constraints.md, ownership of cards](constraints.md#ownership-of-cards) and [who must approve or be consulted](constraints.md#who-must-approve-or-be-consulted).

**Formerly.** C13 and C4 in part (stale content) (session files); Q-03 (review questions); C-15, C-16, C-17, C-19, C-28 (claim ledger); Problem 1 (plain enterprise brief); Priority 1 (Gate 1 pack).

## P-07 Teaching newcomers falls on veterans and is planned and counted nowhere

**Who has it.** The veterans and setup technicians who teach in October, and the halls whose output depends on them.

**What happens today.** "Every October I get strangers, and my best people turn into teachers" (brief §3; `BRA-28`). FORGE counts a first-week elf as a head like any other and the veterans who teach at full output, so on paper a hall has more capacity in October than it has; halls correct for it by hand in their own spreadsheets (`BRA-10`). Bram estimates a veteran who teaches produces about 30% less in October, "a guess from walking the floor" (`BRA-03`, `BRA-24`), and shadowing hours are in neither FORGE nor any roster (`BRA-24`). Asked alone, Bram said nobody plans the October teaching hours, which "just come out of the veterans' output", and nothing in his weekly records shows who was teaching (`BRA-32`, `BRA-34`); Halvard said nothing on his roster PDF says "teach", and last October six elves at his station were listed as working, the same as him (`HAL-48`). Halvard recalls six learners at his elbow in October and finishing his own setup after they left (`HAL-08`), and gives every newcomer the same walk round, with the largest group in mid-October (`HAL-20`, `HAL-32`). Leads learn how to teach from older colleagues, with no written instruction Bram knows of (`BRA-12`), and Bram said there is no standard teaching kit (`BRA-14`).

**What it costs.** Bram believes October teaching shows up as December overtime but "can't show you a record that proves it": nothing splits the 410,000 hall overtime hours of 1 to 15 December into coaching and everything else (`BRA-27`, `BRA-10`). Edwin has seen no Finance figure for veterans' lost output and nobody linking it to overtime: "a link between the two is a claim, not something Finance has checked" (`EDW-02`). Bram said nobody writes shadowing hours down, so there is no baseline (`BRA-24`). Asked alone who could, Halvard said only the veteran at the station, on paper: "The cost is attention", and a veteran "might find it counted against him" (`HAL-50`). Saga has not seen the overtime hours split by hall or by permanent and seasonal elves and has no hourly cost; she named Finance, and the host does not put Edwin on alone (`SAG-45`, `HST-07`). Santa: "those hours aren't free" (`SAN-12`). The Council has had no formal complaint about veterans' teaching load (`EIR-08`).

**How strong the evidence is.**

| Claim | Findings | Strength |
| --- | --- | --- |
| A veteran who teaches makes about 30% less in October, and FORGE has no allowance for teaching | `BRA-03`, `BRA-24`, `BRA-10`, `BRA-47` | Repeated. Bram's own guess, not measured |
| Bram wants to know whose October hours a card check takes and has no procedure to reserve and pay for them | `BRA-47` | Once, alone. The question offered paid cover for a stopped station. No hours or payer identified |
| FORGE plans a newcomer as full capacity from the first day | `BRA-10` | Once, alone. The group-round question offered the answer, so only the open answer alone in `BRA-3` counts |
| Nobody plans or records veterans' October teaching hours | `BRA-24`, `BRA-32`, `BRA-34`, `HAL-48` | Repeated. Bram alone in `BRA-4` and `BRA-5`; Halvard alone agrees |
| One technician had six learners at once and finished his setup after they left | `HAL-08`, `HAL-40` | Repeated. Alone in `HAL-1` and again in a group round (`HAL-40`) |
| Neither Bram nor Finance can show a link between October teaching and December overtime | `BRA-27`, `BRA-10`, `EDW-02` | Repeated. Bram alone and in a group round; Edwin in a group round |

**Disputed, withdrawn or unknown.**
- The 30% applies to a teaching veteran, not to every worker, and is one person's guess (`BRA-03`, `BRA-24`).
- Edwin was heard only in a group round; the host twice listed seven interviewees without him (`HST-04`, `HST-05`), and `HST-03` did not name him either.
- An earlier session file said veterans "burn out"; no row supports it.
- Asked alone whose budget pays for a hall purchase under €50,000, Bram and Santa each could not say, and both named people the host will not put on alone (`BRA-31`, `SAN-12`, `HST-07`).

**What any fix would have to respect.**
- Bram: veterans' hours could be rostered January to August, not September, and October to December is no; any count is by hall or station, never by elf (`BRA-24`). Before putting hours in his plan: "Show me the output I lose and what I get back"; Saga, the Council and Edwin over the limit must also agree (`BRA-32`). Reacting to an October Stop Card scenario, he added that if no setup technician is free to check a card, nobody is free to take elves sent from that station either, leaving the station idle and costing output (`BRA-46`).
- Halvard will teach at the station if it counts as his job, but will not "write it all down" in a room; for such time "it'd have to be a line on someone's roster" (`HAL-08`, `HAL-42`, `HAL-48`).
- Eira: rostered teaching time touches how veterans' work is measured and in her view needs consultation; she would not accept counting or timing individual elves to prove the load (`EIR-04`, `EIR-08`).
- Edwin would want a proposal over €50,000 to show total cost, what it replaces and who pays next year (`EDW-01`, `EDW-03`).

Full conditions: [constraints.md, veterans' time and the calendar](constraints.md#veterans-time-and-the-calendar) and [who must approve or be consulted](constraints.md#who-must-approve-or-be-consulted).

**Formerly.** C3 (session files); Q-06 (review questions); C-11, C-12 (claim ledger); Problem 4 in part (plain enterprise brief); Priority 3 in part (Gate 1 pack).

## P-08 Elves who read neither English nor German depend on unplanned peer translation

**Who has it.** About 30% of new seasonal elves (`SAG-07`), and the returners and neighbours who translate for them.

**What happens today.** The course is in English or German (`SAG-06`) and Halvard's station cards are in English (`HAL-10`). Saga can point to nothing offered in another language during or after the course, and as far as she knows nobody has asked for it (`SAG-39`). When an elf does not follow, leads and Halvard demonstrate, and a returner nearby who shares the language ends up helping, which nobody planned (`BRA-25`, `HAL-40`, `HAL-10`). Mira, whose own first language is neither, translates quietly as she goes (`MIR-27`, `MIR-08`): what the lead just said, where something goes, whom to find, sometimes a safety rule on a card, and the "floor words" a dictionary does not give (`MIR-21`, `MIR-23`). People "nod along" to classroom slides and find her at lunch (`MIR-21`). Asked alone, Mira described a first-week elf nodding through a lead's explanation of folding and taping a box, helped only because Mira happened to stand next to her: "Nobody had arranged that" (`MIR-31`). Elves without a shared language copy peers or stand around looking busy (`MIR-12`), and before-shift advice that travels through friendships can miss them (`MIR-04`).

**What it costs.** The 30% uses preferred language as a proxy; comprehension and its effect on readiness were not measured (`SAG-07`), and Saga has not seen it broken down by language (`SAG-23`, `SAG-36`). The organisers' synthetic sample gives 31.8% with language codes expanded and 50.9% without, and a language list for its own rows (`DAT-02`). Mira puts it at a handful of people near her in a typical October week and said not to take that as a number (`MIR-23`); Halvard said with six at his elbow it was not rare (`HAL-40`). Mira has no story of a misunderstanding going wrong at a station (`MIR-23`), and the incident log has no language field (`SAG-24`).

**How strong the evidence is.**

| Claim | Findings | Strength |
| --- | --- | --- |
| About 30% of new seasonal elves have a first language other than English or German | `SAG-07`, `SAG-23`, `SAG-36` | Repeated. The synthetic sample gives 31.8% only with language codes expanded (`DAT-02`) |
| Bench cards are in English | `HAL-10` | Once, alone |
| Nobody could point to anything offered in another language | `SAG-06`, `SAG-39`, `MIR-27` | Two people |
| Halvard knows of no check on the meaning of translated safety instructions at his stations | `HAL-58` | Once, alone. Who could check remains unknown |
| Peers translate, unplanned and uncounted | `HAL-10`, `MIR-08`, `MIR-21`, `MIR-27`, `BRA-25`, `HAL-59` | Two people |
| Peer translation falling on the same few could become a fairness issue | `EIR-11` | Group only |

**Disputed, withdrawn or unknown.**
- Mira has no story of a misunderstanding causing harm, and no row records one (`MIR-23`); an earlier session file's "misunderstood instructions at hot stations" has no support.
- Bram could not say whether every card is in English (`BRA-25`); Halvard says his are (`HAL-10`).
- Which languages, how many elves read each and who could check a translation are unknown (`SAG-36`). Eira said no elf has brought translation to the Council as a complaint (`EIR-11`).

**What any fix would have to respect.**
- Saga, reacting to a proposal, wants a translated instruction read by someone who reads the language and knows the station, with the dated original beside it; she would not record which elf speaks which language (`SAG-36`).
- Saga: an aggregated language breakdown fits her approved team-level analysis, pending a check of the approval; the shape was proposed in the question (`SAG-28`).
- Eira cannot sign off a translation (`EIR-03`).

Full conditions: [constraints.md, translation](constraints.md#translation).

**Formerly.** C9 (session files); none in the review questions; C-06 (claim ledger); Problem 1 in part (plain enterprise brief); not in a priority (Gate 1 pack).

## P-09 Elves who struggle or leave early are not heard, and what is heard has no formal route back

**Who has it.** New seasonal elves, early leavers above all; returners between seasons; Elf People and the halls, who do not learn what went wrong.

**What happens today.** About 14% of new seasonal elves left in their first three weeks; Elf People phones about a third of them, and the reasons heard most are "I didn't know what I was supposed to do" and "I felt I was in the way" (`SAG-05`). Saga has no formal route for what the callers hear to reach the course or the halls, and halls report roster issues rather than task readiness (`SAG-17`). The exit survey goes only to elves who finish the season (`SAG-04`; brief §3), and Mira does not know what happens to her answers (`MIR-04`). Mira saw people stop asking questions in the first week or two, including friends who later left, one in week two before the survey reached her (`MIR-04`). Elves can take worries to the Council without a record, but new elves may not know the channel, and Eira said nothing about learning a station has come to it (`EIR-08`, `EIR-01`). Seasonal elves leave on 23 December, are absent from the January retrospective, have no standing contact with Elf People until the next hire; Mira thinks her phone and email would still reach her, but nobody has ever contacted her between seasons (`SAG-22`, `MIR-01`, `MIR-30`), and lack formal Council representation off-season (`EIR-11`). The retrospective considered onboarding through survey scores, overtime and incidents rather than as its own topic, and Santa could not say who spoke for seasonal elves there (`SAN-06`).

**What it costs.** About 14% is one Elf People review, and the early-leaving field is not always filled in (`SAG-05`, `SAG-23`; brief §6). Among first-season elves in the organisers' synthetic sample, 5.3% have 'Y' and 8.1% have 'Y' or 'yes'. Counting blank flags with a contract end before 23 December raises the share to 13.3% (`DAT-03`). An earlier session file multiplied it by about 4,000 to get about 560 elves a season; that is arithmetic, not a count. Whether leavers are replaced midseason, and at what cost, is unknown (`SAG-21`). Only 38% of survey respondents felt well prepared, and the response rate among finishers is unknown (`SAG-04`); Saga said nobody has split the survey by first-season and returning elves or by department (`SAG-30`); in the synthetic survey sample 25.7% of first-season and 42.0% of returning respondents scored 4 or 5 (`DAT-08`).

**How strong the evidence is.**

| Claim | Findings | Strength |
| --- | --- | --- |
| About 14% of new elves left in their first three weeks; the reasons heard most are not knowing what to do and feeling in the way | `SAG-05`, `SAG-17` | Once, alone. The synthetic sample gives 13.3% for first-season elves when the team counts 'Y', 'yes' and blank flags with an early contract end (`DAT-03`) |
| In the sample, first-season respondents feel less prepared than returning ones | `DAT-08` | Measured in sample |
| The exit survey misses early leavers | brief §3; `SAG-04` | Organisers' document |
| Elf People has no formal route from callbacks to the course or the halls | `SAG-17` | Group only |
| Mira saw elves stop asking and some later leave (no rate or cause) | `MIR-04` | Once, alone. The round-1 repeat answered a question that carried her story |
| Nobody from NPE contacts seasonal elves between seasons | `SAG-22`, `MIR-01`, `MIR-30` | Two people. Mira alone (`MIR-30`), Saga in a group round |
| Seasonal elves are absent from the retrospective and lack off-season Council representation | `SAG-22`, `EIR-11`, `SAN-06` | Group only |

**Disputed, withdrawn or unknown.**
- Saga called the third she reaches "a sample I didn't choose carefully", so the reasons cannot show how often each cause occurs; in round 1 the questions carried the 14% and the third, and only the reasons were volunteered again (`SAG-05`).
- Saga's impression that comments about not knowing what to do come more from the halls is unquantified (`SAG-30`). The synthetic survey sample has no hall field, so it cannot test it (`DAT-10`).
- Some returners message each other before the season through friends of friends (`MIR-04`), though Mira knew of no returner group chats when a question asserted them (`MIR-12`). Contact among elves exists; by Saga's account, standing contact from Elf People does not.

**What any fix would have to respect.**
- Santa: he would listen to elves, including those who leave early, and be convinced by elves saying it felt better "without anyone being ranked or watched along the way" (`SAN-01`, `SAN-11`).
- Eira: an anonymous hall check-in is discussable; a total from each elf logging time is "one step from a list of names", and successive totals can identify someone (`EIR-10`, `EIR-07`).
- Saga would want off-season contact optional, with no effect on rehiring and the Council seeing the wording; Mira would answer on those terms (`SAG-26`, `MIR-15`).
- Saga would first check what form the callback notes are in and whether any approval covers them (`SAG-40`).

Full conditions: [constraints.md, measurement and counts](constraints.md#measurement-and-counts) and [who must approve or be consulted](constraints.md#who-must-approve-or-be-consulted).

**Formerly.** C6 in part (early leaving), C7 in part (no feedback loop) and C12 (session files); Q-09 in part (review questions); C-14 (claim ledger); Problem 3 in part (plain enterprise brief); C6 was the runner-up in the Gate 1 pack's register, not a priority.

## P-10 Nobody asked could point to a review of incidents or a record of near misses

**Who has it.** Elves in their first weeks in a hall; the halls and Workshops, who run the stations; Elf People, who hold the incident log; Quality.

**What happens today.** About 190 workplace incidents in the halls were reported last season (brief §5), and Saga puts about 58% of them as involving someone in their first three weeks in that hall (`SAG-08`). The log records incident ID, date, hall, equipment, seasons, weeks since start, severity and free text, with no language field, and Saga could point to no post-season review step or owner (`SAG-24`). Bram does not get incidents from the log, hears them from hall leads, and has not seen a near-miss form in his halls (`BRA-15`). Nobody has handed Halvard a form or asked him to log near misses (`HAL-24`), and he did not log the setup he caught from a stale card (`HAL-11`). Tove has no breakdown of rejects or failed releases and could not say whether anyone has laid them against start dates (`TOV-01`). Bram remembered incidents at Woodcraft and Electronics stations but had not checked the 58% (`BRA-13`). In the organisers' synthetic log, Woodcraft and Electronics have the most incidents, most Electronics incidents are at soldering stations, and no description mentions a card or a revision (`DAT-11`, `DAT-12`).

**What it costs.** The 58% is a share of reported incidents only: exposure hours, unreported near misses and some start-week data are missing (`SAG-08`; brief §6). Saga could not reproduce the returner share in a new hall or say how it was produced (`SAG-09`, `SAG-42`), and the synthetic sample does not reproduce it (`DAT-13`). Neither Halvard nor Bram gave a count of near misses at NPE (`HAL-24`, `BRA-15`). Three of the 190 synthetic descriptions mention a near miss (`DAT-11`).

**How strong the evidence is.**

| Claim | Findings | Strength |
| --- | --- | --- |
| About 58% of roughly 190 reported incidents involved someone in their first three weeks in that hall | `SAG-08` | Once, alone. The synthetic log starts at week 0 (6–10 October). Weeks 0–2 account for 69 of 166 known values (41.6%, or 36.3% of all 190 rows). Weeks 0–3 cover four weeks (101 of 166, 60.8%, or 53.2% of all 190). The log does not establish when each elf started in that hall, so neither share directly tests Saga's 58% (`DAT-12`) |
| In the sample, soldering stations account for most Electronics incidents | `DAT-11` | Measured in sample |
| Nobody could point to a post-season review, and Bram does not receive the log | `SAG-24`, `BRA-15` | Group only |
| Neither Halvard nor Bram has seen a near-miss form, and Halvard has not been asked to log near misses | `HAL-24`, `BRA-15` | Group only |
| A near miss from a stale card went unlogged | `HAL-11` | Once, alone |

**Disputed, withdrawn or unknown.**
- The 190 is in the brief; the 58% is not, and neither Workshops nor Quality has checked it (`BRA-13`, `TOV-01`). The round-1 question to Bram carried the figure (`BRA-13`).
- That nobody handed Halvard or Bram a form does not show that none exists elsewhere (`HAL-24`, `BRA-15`).
- How "weeks since start" is defined for returners needs checking, and the field is sometimes empty (`SAG-09`, `SAG-24`; brief §6); it is blank in 24 of 190 rows of the synthetic sample (`DAT-12`).
- Tove was heard only in group rounds (`HST-04`, `HST-05` against `HST-03`).

**What any fix would have to respect.**
- Eira: incidents grouped by hall and weeks since start, with no names, are allowed in principle with small-group suppression and the Council seeing the purpose first; she could point to no minimum group size (`EIR-12`, `EIR-05`).
- Saga and Eira, each alone, were against joining HR rows and incidents at the level of an elf (`SAG-42`, `EIR-26`).
- Eira: near-miss notes must not identify anyone by shift timing and station (`EIR-14`).
- Tove wants rapid notice if a wrong card hurts someone (`TOV-02`).

Full conditions: [constraints.md, measurement and counts](constraints.md#measurement-and-counts) and [data about individual elves](constraints.md#data-about-individual-elves).

**Formerly.** C14 (session files); Q-09 in part (review questions); C-13 (claim ledger); Problem 1 in part (plain enterprise brief); Priority 1 in part (Gate 1 pack).

## P-11 Nobody can tell whether an elf works alone sooner

**Who has it.** Santa, who set the target; Elf People and Workshops, who would have to show progress; and elves, if the wrong thing is counted.

**What happens today.** The brief says nobody measures how long it takes an elf to work on their own (brief §9), and Bram said nothing tracks how long a new elf or a station takes to get up to speed (`BRA-22`, `BRA-14`). Readiness is judged by watching the elf work, often in a passing glance, and is not written down (`HAL-06`, `BRA-02`, `MIR-07`); asked alone, Halvard said he is usually the first to notice a newcomer working alone and "Nobody writes it down" (`HAL-46`). The numbers that exist measure something else: 98% completion counts attendance, 38% comes from finishers who answered, and Halvard's tally counts questions put to him (`SAG-03`, `SAG-04`, `HAL-12`). Bram judges halls on overtime and output against plan (`BRA-14`). Saga has never seen HR, survey and overtime data beside FORGE output for one hall (`SAG-24`); the weekly season report is built by hand and leaves out ElfHR, overtime, survey and incidents (`JUN-01`; company §5); and the systems share no child, wish or gift identifier (company §5). That they share no identifier for elves or halls was put to Pip in the question and he agreed, adding that hall names likely differ between ElfHR and FORGE (`PIP-11`); Juno has not compared hall codes (`JUN-02`). Key fields are often blank: previous hall, left early and weeks since start (brief §6; `SAG-23`, `SAG-24`). The organisers' synthetic datasets reached the team on 13 December; the tally transcription has not (`HST-02`). In them the exit survey cannot be joined to the ElfHR sample row by row, and hall names need mapping before any hall count (`DAT-10`, `DAT-05`).

**What it costs.** The only baseline is recalled: about two weeks beside a first-timer and a few days with a same-bench returner (`HAL-09`), about two weeks of shadowing (`BRA-10`). Juno's team spends two people about two days a week on the report from October to December (`JUN-01`).

**How strong the evidence is.**

| Claim | Findings | Strength |
| --- | --- | --- |
| Nobody measures how long an elf takes to work alone | brief §9; `BRA-22`, `BRA-14` | Organisers' document |
| A newcomer needs about two weeks before working without someone beside them | `HAL-09`, `BRA-10`, `BRA-22` | Once, alone |
| Fewer questions may mean hesitation rather than safe independence | `HAL-12`, `MIR-04` | Two people |
| Onboarding and production data are not joined and share no identifier | company §5; `SAG-24`, `JUN-01`, `JUN-02`, `PIP-11` | Organisers' document for child, wish and gift identifiers; Group only for elf and hall data. The synthetic survey sample has no key to the ElfHR sample (`DAT-10`) |
| Saga's anonymised extract is approved for team-level analysis | `SAG-40`, `SAG-27`, `SAG-44`, `EIR-27` | Repeated, and Eira says the same. Their accounts; the team has not seen the approval text, and Saga does not have its wording |
| The team may work from the extract | `SAG-40`, `SAG-27`, `SAG-44` | Conflicting. Yes alone in `SAG-1`; in a group round she could not say; alone in `SAG-5` she called hall-level figures within what was agreed but could not say whether people outside Elf People may use it, and gave no date |

**Disputed, withdrawn or unknown.**
- Santa would want someone who never worked beside the expert to do the task well, with the expert confirming, and said "a document existing wouldn't convince me" (`SAN-03`); Eira calls a veteran's readiness call an individual assessment, and Halvard is not comfortable giving it if it is written where the hall reads it (`EIR-15`, `HAL-28`).
- A single milestone per intake, judged by the lead elf by elf, was put to Eira and not accepted as described (`EIR-19`, `EIR-20`): Not accepted.
- How the 200 full-text wiki pages in the sample were chosen is unknown (`PIP-03`); three of the 203 received are for pages missing from the index (`DAT-18`). Saga could not say how the extract's elf_key lines up with ids in other systems (`SAG-40`).
- Asked alone how a design reaches the Council and how long an answer takes, Eira and Saga each could not say and each named the other (`EIR-29`, `SAG-46`).
- Santa has set no bar for evidence and has not decided what he would accept in place of a measured result (`SAN-14`).
- Juno was heard only in a group round (`HST-04`, `HST-05`; `HST-03` named her as available).

**What any fix would have to respect.**
- Organisers: nothing may track or rank individual elves' productivity; team and hall measures are fine (company §6; brief §7). Eira could point to no minimum group size, and said a group small enough to tell who is who is "individual tracking by another name" (`EIR-02`, `EIR-05`).
- Eira, reacting to described designs and not as a Council decision: remove the elf-by-elf judgment from any figure, feed nothing to contracts, rehiring or pay, and show the Council the design first (`EIR-19`, `EIR-20`, `EIR-22`); who may see two halls' figures side by side the Council has not decided, and she wants the team to propose the audience (`EIR-30`); Bram: no number held against a hall (`BRA-17`).
- Santa asked for honesty about what can and cannot be shown, and for one hall would want to see it working next October (`SAN-10`, `SAN-11`).
- Pip: an ElfHR export is not the hard part, the sign-off from Saga and the Council is (`PIP-11`); Eira: any new use is written down and shown to the Council first (`EIR-27`); Saga wants the exact questions and cuts first (`SAG-44`); Helga, hedging and in a group round, put elf records with Elf People and the Council (`HEL-01`).

Full conditions: [constraints.md, measurement and counts](constraints.md#measurement-and-counts), [data about individual elves](constraints.md#data-about-individual-elves) and [who must approve or be consulted](constraints.md#who-must-approve-or-be-consulted).

**Formerly.** C15 and C3 in part (nothing measures ramp-up) (session files); Q-04 and Q-09 in part (review questions); C-10 (claim ledger); Problem 4 in part (plain enterprise brief); not in a priority (Gate 1 pack).

## P-12 Station know-how held by veterans near retirement has no named successors and no known route to pass on

**Who has it.** The Electronics setup stations and the halls that depend on them; the newcomers who will one day run those stations.

**What happens today.** Nine of 14 Electronics setup technicians are eligible to retire, and Halvard reports no named successors for their stations (`HAL-13`, `HAL-22`, `SAG-10`); about 1,900 permanent elves, roughly 14%, are eligible over three seasons (`SAG-10`). Saga knows of no handover programme, cannot see any hall succession lists and can identify no written owner for passing on station knowledge (`SAG-10`, `SAG-19`); Bram places naming successors with the hall and himself but could identify no planned example or list (`BRA-12`) and could show no documented overlap (`BRA-05`). When a setup technician leaves, another veteran doubles up and output slows with more rejects for weeks (`BRA-14`). Early drift is taught by letting a learner hear and feel it beside the station; the one thing Halvard would least like to see lost is "the sound", which he knows no way to hand over except standing someone next to it for a good few seasons (`HAL-07`, `HAL-22`, `HAL-41`). Asked alone which stations worry him most, Halvard named the soldering stations (`HAL-31`); in a group round he and Bram each put anything with a Glowbot board first, Bram having named it earlier in the same conversation, and neither would rank three stations (`HAL-27`, `BRA-16`). The ordinary notice period is three months (`SAG-19`).

**What it costs.** Eligibility is a planning window, not a departure date, and does not show knowledge loss; Saga has not checked how the date is calculated (`HAL-13`, `SAG-10`). Saga could give no company-wide successor count (`SAG-10`) and no measured time to train a successor (`HAL-22`). The slowdown when a veteran doubles up is described, not measured (`BRA-14`).

**How strong the evidence is.**

| Claim | Findings | Strength |
| --- | --- | --- |
| Nine of 14 Electronics setup technicians are eligible to retire | `HAL-13`, `SAG-10` | Two people |
| Nobody asked could name a successor or a written owner for passing station knowledge on | `HAL-13`, `SAG-10`, `SAG-19`, `BRA-12` | Two people |
| Drift is recognised by sound and feel, and Halvard knows no way to pass it on except beside the station | `HAL-07`, `HAL-22`, `HAL-41` | Repeated |
| When a setup technician leaves, output slows and rejects rise for weeks | `BRA-14` | Group only |
| Glowbot board stations come first among succession worries | `HAL-27`, `BRA-16`, `HAL-31`, `HAL-35` | Group only. Halvard did not repeat the ranking alone (`HAL-31`) |

**Disputed, withdrawn or unknown.**
- `HAL-27` and `BRA-16` against `HAL-31`: alone, Halvard named the soldering stations and not Glowbot boards; he named Glowbot boards alone the next day without being asked how much they worry him (`HAL-35`).
- Santa's test is someone new at the bench doing it the way the old hand did, with the old hand not worried about leaving and the expert confirming (`SAN-03`, `SAN-07`); Eira calls a veteran declaring a successor ready "an individual assessment, whatever name you give it" (`EIR-15`), and Halvard is not comfortable being asked if it is written where the hall reads it (`HAL-28`).
- Reacting to a teammate's described design, Eira's first answer to a stored station history for each elf was no, followed by conditions (`EIR-23`); for a once-a-season count from existing rosters she said "the main objection falls away" but "under these conditions", not yes (`EIR-24`). ElfHR assigns a hall and a shift, not a station (brief §3), and Saga knew of no station-level field (`SAG-01`), so ElfHR probably holds no record of who worked which station; that is an inference, and nobody has inspected the halls' local sheets (`BRA-11`).
- Mira taught a fold that held once after correction; a later unaided attempt and a Quality criterion are missing (`MIR-06`, `BRA-08`).

**What any fix would have to respect.**
- Santa: "the old hands deserve to be asked, not mined" (`SAN-07`, `SAN-09`).
- Eira, as her position: any readiness judgment must not feed contracts, rehiring, pay or promotion and the successor should be able to decline (`EIR-15`); recording a veteran teaching needs agreement on consent, audience, use and retention (`EIR-06`).
- Halvard and Bram would do off-season work only as covered, rostered work, and Halvard will not write it all down in a room (`HAL-27`, `BRA-17`, `BRA-24`, `HAL-42`).
- Bram would trust a worker's safe performance observed by a lead (`BRA-05`).

Full conditions: [constraints.md, data about individual elves](constraints.md#data-about-individual-elves) and [veterans' time and the calendar](constraints.md#veterans-time-and-the-calendar).

**Formerly.** C8 in part (station know-how) (session files); Q-05 and Q-07 (review questions); C-09 in part (claim ledger); Problem 2 in part (plain enterprise brief); Priority 3 (Gate 1 pack).

## P-13 Nobody asked could name an owner of onboarding outside the production halls

**Who has it.** About 3,600 seasonal elves in the Central Depot and hubs, the Letters Office, Family Relations and other departments (the sum of brief §3), and the leads who receive them.

**What happens today.** These elves sit the same classroom course as the halls (`SAG-18`). After it, Saga knows of no named owner of their onboarding; it is up to each department or team lead (`SAG-25`). The Depot runs StockKeeper and the hubs keep stock in spreadsheets, and Greta could name no onboarding owner or training step after the classroom days, which as far as she knows cover nothing specific to either (`GRE-01`). She has nothing written down or measured about a new elf's first week at the Depot (`GRE-02`), and Saga could not say how non-hall elves learn on the job (`SAG-18`).

**What it costs.** Unknown. The team has no data or account from the Depot floor, a hub, the Letters Office or Family Relations (`GRE-02`, `SAG-25`).

**How strong the evidence is.**

| Claim | Findings | Strength |
| --- | --- | --- |
| Nobody could name an owner of onboarding outside the halls after the classroom days | `SAG-25`, `GRE-01` | Group only. The question to Saga carried Greta's answer and the 3,600 |
| The classroom course is the same for other departments | `SAG-18` | Group only |

**Disputed, withdrawn or unknown.**
- Greta was heard only in a group round. The host twice listed seven interviewees without her (`HST-04`, `HST-05`), and `HST-03` did not name her either.
- Saga could not say whether a lead has set something up (`SAG-25`). An earlier session file guessed at hidden early leaving and errors in stock and letters; no row supports it.
- The heads of the Letters Office and Family Relations were not interviewed.

**What any fix would have to respect.**
- Organisers: StockKeeper is under the season freeze from 1 December (company §6).

Full conditions: [constraints.md, who must approve or be consulted](constraints.md#who-must-approve-or-be-consulted).

**Formerly.** C16 and C17 in part (StockKeeper) (session files); none in the review questions; none in the claim ledger; Problem 3 in part (plain enterprise brief); not in a priority (Gate 1 pack).

## P-14 Nobody asked could say who records a reject in FORGE, and teaching it is nobody's job on paper

**Who has it.** Newcomers in the Electronics hall, and the veterans they ask.

**What happens today.** How to log a reject in FORGE recurs every season among Halvard's questions (`HAL-19`, `HAL-03`). Halvard says benches have no screens, so workers carry a rejected board to a FORGE terminal or tell someone who uses one; Halvard does not teach the screens but hears the question every October (`HAL-25`). By Bram's account most FORGE work happens at the planning desks, and nobody has the job of teaching new elves FORGE on paper (`BRA-15`). Neither Halvard nor Bram could say who enters an Electronics reject or where (`HAL-16`, `BRA-07`). Halvard separates describing how to log a reject from deciding that a board is a reject, which needs qualified review (`HAL-16`). IT keeps no map of hall terminals, and Pip could not say whether the FORGE PCs sit in the halls or in planning offices (`PIP-13`).

**What it costs.** Unknown. Halvard gave no tally count for this question (`HAL-16`). An earlier session file's "unlogged or mis-logged rejects" has no row behind it.

**How strong the evidence is.**

| Claim | Findings | Strength |
| --- | --- | --- |
| Nobody can say who enters a reject or where | `HAL-16`, `BRA-07`, `HAL-25`, `BRA-15` | Unknown, twice. The synthetic wiki sample gives three conflicting routes (`DAT-18`) |
| FORGE work sits at planning desks and teaching it to new elves is nobody's job on paper | `BRA-15`, `HAL-25` | Group only |
| Where a rejected board physically goes is an answer that does not change | `HAL-38` | Once, alone. Mira's `MIR-20` is about how to log a reject, in another hall |

**Disputed, withdrawn or unknown.**
- Two things are separate: who enters a reject in FORGE (unknown) and where a rejected board goes (known at the bench, `HAL-38`). Bram treats the route as unconfirmed until seen done at the station and would take Halvard's word over his own (`BRA-07`).
- Why FORGE reject entry is hard was not explained (`HAL-25`).
- In the organisers' synthetic samples, wiki pages give three different ways to log a reject, and 84 survey answers name logging rejects in FORGE as missing (`DAT-18`, `DAT-09`). They show the shape of the problem in the sample, not who enters rejects at NPE.

**What any fix would have to respect.**
- Organisers: FORGE is under the season freeze from 1 December (company §6).
- Halvard: deciding that a board is a reject needs qualified review (`HAL-16`).

Full conditions: [constraints.md, what may go on a card or sheet](constraints.md#what-may-go-on-a-card-or-sheet).

**Formerly.** C17 (session files); none in the review questions; C-18 (claim ledger); Problem 1 in part (plain enterprise brief); not in a priority (Gate 1 pack).

## P-15 System know-how such as LISTA sits with one or two people and has no tested handover

**Who has it.** IT and the systems the season runs on, LISTA first.

**What happens today.** Two people fully understand LISTA, and one of them, Henrik Dahl, retires in March; Pip could point to no handover plan (brief §2; company §5; `PIP-06`). In a group round, to a question that already named the missing plan, he said the season blocks a handover because Henrik is needed to keep LISTA running under the freeze, and that the notice period is three months (`PIP-21`). Pip said nobody maps single-person dependencies outside LISTA and IT has no inventory or tested failover (`PIP-12`). Pip could not say how IT's four seasonal staff learn the systems and has no documented route (`PIP-22`). "Only Margit knows how that works" is a complaint heard across NPE (company §7).

**What it costs.** Not sized. The dependency sits outside the halls and outside seasonal onboarding (`PIP-06`).

**How strong the evidence is.**

| Claim | Findings | Strength |
| --- | --- | --- |
| Two people understand LISTA and one retires in March | brief §2; company §5; `PIP-06` | Organisers' document |
| There is no handover plan for LISTA | `PIP-06`, `PIP-21` | Once, alone. The round-1 question carried the missing plan |
| Nobody maps other single-person system dependencies, by Pip's account | `PIP-12` | Group only |

**Disputed, withdrawn or unknown.**
- How much of this belongs to Challenge F is open: the brief names Henrik Dahl as a reason for acting now (brief §2), but no row ties LISTA to how seasonal elves learn.
- That Pip has no documented route for his seasonal staff does not show that none exists (`PIP-22`).

**What any fix would have to respect.**
- Organisers: LISTA is under the season freeze; any change from 1 December needs Pip's and Mrs. Claus's sign-off (company §6).

Full conditions: [constraints.md, who must approve or be consulted](constraints.md#who-must-approve-or-be-consulted).

**Formerly.** C8 in part (LISTA) (session files); none in the review questions; none in the claim ledger; Problem 2 in part (plain enterprise brief); not in a priority (Gate 1 pack).

## Where the old lists went

The old lists can be read in Git history at commit 1c5ad16: `findings/session-01.md` (in Git at `1c5ad16`) to `findings/session-03.md` (in Git at `1c5ad16`), `evidence/review-questions.csv` (in Git at `1c5ad16`), `evidence/claim-ledger.csv` (in Git at `1c5ad16`), `docs/plain-enterprise-brief.md` (in Git at `1c5ad16`) and `findings/gate-1-pack.md` (in Git at `1c5ad16`).

### Session challenges

| Old ID | Old title | Now | Why |
| --- | --- | --- | --- |
| C1 | Returners are rostered as strangers | P-03 | Same problem |
| C2 | Late headcount, about 900 mid-October starters with a one-day course | P-01 | Same problem |
| C3 | Veterans' teaching time invisible and unplanned | P-07, P-11 | Split: the teaching load is P-07; "nothing measures ramp-up" joins measurement in P-11 |
| C4 | Station knowledge stale and unreachable on the floor | P-05, P-06 | Split: reaching guidance at the bench is P-05; staleness without an owner is P-06 |
| C5 | The same questions every October | P-05 | Same problem |
| C6 | First-weeks dropout with no early signal | P-09, P-04 | Split: early leaving is P-09; the unaddressed first days are P-04 |
| C7 | No feedback loop from halls to onboarding | P-02, P-09 | Split: generic course content is P-02; the missing feedback route is P-09 |
| C8 | Veterans retire with no successors named | P-12, P-15 | Split: station know-how is P-12; LISTA is P-15 |
| C9 | Language gap handled by unpaid peer translation | P-08 | Same problem |
| C10 | Roster PDF tells the hall nothing useful | P-04 | Same problem |
| C11 | Returners repeat the full course | P-02 | Merged with the classroom problem |
| C12 | Seasonal elves have no voice between seasons | P-09 | Merged with early leaving and the missing feedback route |
| C13 | Station instructions and revisions have no owner or change control | P-06 | Same problem |
| C14 | Incidents and near misses are not learned from | P-10 | Same problem |
| C15 | No joined-up view of onboarding outcomes per hall | P-11 | Merged into measurement |
| C16 | Nobody owns new elves outside the halls after day three | P-13 | Same problem |
| C17 | System tasks (FORGE rejects, StockKeeper) taught by nobody | P-14, P-13 | FORGE rejects are P-14; StockKeeper training is part of P-13 |

### Review questions

| Old ID | Question | Now | Why |
| --- | --- | --- | --- |
| Q-01 | Can a returner get a useful first assignment? | P-03 | Same problem |
| Q-02 | Which bench questions could a current reference safely answer? | P-05 | Its evidence and its open point (`HAL-15` and `HAL-23` against `HAL-37`) sit in P-05 |
| Q-03 | Who can declare a station instruction current on the next shift? | P-06 | Same problem |
| Q-04 | Would fewer questions signal that workers can do the task safely? | P-11 | A measurement question |
| Q-05 | Does the Wrapping exercise demonstrate that knowledge survives? | P-12 | Open question about what counts as transfer, recorded under P-12 |
| Q-06 | How much teaching capacity could a pilot change? | P-07 | Its evidence on teaching load is in P-07; the pilot framing is dropped |
| Q-07 | Where is succession exposure highest and what would count as transfer? | P-12 | Same problem |
| Q-08 | Would extra classroom days solve the first-shift problem? | P-02, P-01 | Classroom content is P-02; late starters' one-day course is P-01 |
| Q-09 | Can a hall-level comparison protect workers and still capture early leavers? | P-09, P-10, P-11 | Early leavers, the incident data and measurement each take a part |
| Q-10 | Could workers actually reach and trust a digital reference? | P-05, P-04 | Floor access is P-05; how an elf learns their hall is P-04 |
| Q-11 | How do we keep new tooling within budget, freeze and data-residency rules? | Constraint | Budget, freeze and hosting rules; stated under "What any fix would have to respect" where they bite, and in [constraints.md](constraints.md) |
| Q-12 | How do we reconcile returner onboarding (Priority 2) with v1 scope? | About an earlier proposal, not a problem | Scoping of a draft plan; the returner evidence is in P-02 and P-03 |

### Claim ledger

| Old ID | Claim | Now | Why |
| --- | --- | --- | --- |
| C-01 | About 9,500 seasonal elves, about 40% first-season, about 5,900 in the halls | P-02, P-03 | Size of the groups in "Who has it" |
| C-02 | About 45% of returners went back to the same hall or team | P-03 | Same claim |
| C-03 | ElfHR treats a returner as a new hire and ignores the previous hall | P-03, P-02 | Placement in P-03, repeating the course in P-02 |
| C-04 | The classroom days come before rostering | P-02 | Same claim |
| C-05 | Benches have no screens and phones stay in lockers | P-05 | Same claim |
| C-06 | Bench cards are in English; about 30% have another first language | P-08 | Split into two graded claims: the 30% Repeated, the English cards Once, alone |
| C-07 | About 1,100 marks, about 25 questions carry roughly 70% | P-05 | Same claim |
| C-08 | The common questions are kinds paper can carry | P-05 | Same claim |
| C-09 | Hands-on skill has to be shown by a person at the station | P-05, P-12 | Bench guidance in P-05; tacit station skill in P-12 |
| C-10 | A newcomer needs about two weeks before working alone | P-11 | The only baseline, recalled |
| C-11 | A teaching veteran makes about 30% less in October | P-07 | Same claim |
| C-12 | Bram wants to know whose October hours a card check takes and has no procedure to reserve and pay for them | `BRA-47` | Once, alone. The question offered paid cover for a stopped station. No hours or payer identified |
| FORGE plans a newcomer as full capacity from day one | P-07 | Same claim |
| C-13 | About 58% of roughly 190 incidents in an elf's first three weeks in the hall | P-10 | Same claim |
| C-14 | About 14% of new elves left in their first three weeks | P-09 | Same claim |
| C-15 | 61% of wiki pages unedited for three years, about 1,400 without an owner | P-06 | Same claim |
| C-16 | After the last card change nobody signed after him or took the old card down | P-06 | Recorded as Conflicting |
| C-17 | Nobody will own the cards because the owner carries the blame | P-06 | Recorded as Withdrawn |
| C-18 | Nobody can say who enters a reject or where | P-14 | Same claim |
| C-19 | No notice of a board revision reaches the hall before the board | P-06 | Same claim |
| C-20 | The Works Council allows hall-level measures, forbids ranking, has no fixed group size | Constraint | Stated under P-11 and other problems |
| C-21 | Successive counts from one small group can show who left | Constraint | Stated under P-09 and P-11 |
| C-22 | A single milestone per intake, judged by the setup lead, is acceptable | About an earlier proposal, not a problem | A draft's measure that Eira did not accept; noted under P-11 |
| C-23 | Veterans would give their answers off-season if it counts as work | Constraint | A condition from Halvard, Bram and Saga; stated under P-07 and P-12 |
| C-24 | No hall outside Electronics writes its repeat questions down | P-05 | Now recorded as unknown: Bram does not know (`BRA-14`) |
| C-25 | A returner to the same hall asks about changes nobody announced | P-03 | Same claim |
| C-26 | The roster reaches each elf by email, on their own phone | P-04 | Recorded as Withdrawn |
| C-27 | IT clears anything hosted outside; the DPO is not the gate without family data | Constraint | Hosting and data rules for any tool; no problem rests on it |
| C-28 | The hall owns its cards in practice and nobody has been given the job | P-06 | Same claim |
| C-29 | A bench card can answer "which revision is this board" | P-05 | Recorded as Conflicting |
