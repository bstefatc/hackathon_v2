# What each budget band can buy

Draft, 11 December 2026. Written by Claude for the team; not reviewed, nothing here is decided. It sizes three versions of a proposal by who has to approve the money, so the team can choose a band before it chooses a design. The problems are in [`../knowledge/problems.md`](../knowledge/problems.md), the rules in [`../knowledge/constraints.md`](../knowledge/constraints.md).

## Who approves which band

| Band | New spending | Who approves | What they said they need | Source |
| --- | --- | --- | --- | --- |
| A | Under €50,000 | Nobody named. Edwin has no rule below the threshold and assumes the owner of the budget it comes from decides. Asked alone, neither Bram nor Santa could say whose budget pays or who signs; both pointed to Edwin, Mrs. Claus or Procurement | Nothing stated | `EDW-01`, `BRA-31`, `SAN-12` |
| B | €50,000 to €500,000 | Edwin Ledgerwood, CFO | Total cost beyond the first build, what it replaces or saves, who pays next year. He would not himself give a euro figure "from a number and a guess" | company §6, `EDW-01`, `EDW-02`, `EDW-03` |
| C | Over €500,000 | Santa | That it helps the elves, respects the Works Council and protects the Night. He offered no budget and set no measure | company §6, `SAN-04`, `SAN-09`, `SAN-10` |

Santa gave the thresholds in one `ROUND-1` answer (`SAN-04`); his `SAN-09` and `SAN-10` criteria were said alone. Edwin gave his in `ROUND-3`, where the question carried the €50,000 line (`EDW-01`, `EDW-03`). The Season 2027 budget is decided in February (brief §2, `SAG-12`), so a band B or C proposal has to be ready for that decision. Whether band A can be paid from a budget that already exists is unknown: in a group reply Saga knew of no budget set aside, Bram said his is overtime and production with no pot for this, and Pip said IT's is spoken for (`SAG-43`, `BRA-30`, `PIP-25`). Santa has set no number and could not say what the February round needs or by when; he left that to Edwin and Mrs. Claus, whom the chat's host does not put on alone (`SAN-04`, `SAN-12`, `HST-07`).

Money is one gate of sixteen. The Works Council, Pip Kettleby, Helga Vinter, Mrs. Claus, Saga Mistel and Bram Tinselwood each hold a gate that no budget opens ([constraints, "Who must approve or be consulted"](../knowledge/constraints.md#who-must-approve-or-be-consulted)). A band A proposal that stores something about an elf still goes to the Council.

## What holds in every band

These come from what stakeholders refused or required. They are stated positions, not decisions (Eira's are her account, not the Council's), but a design that breaks one should expect a no whatever it costs.

- No record about an individual elf. Eira rejected named scores and query histories outright (`EIR-02`, `EIR-26`), and she and Saga, each alone, were against joining HR rows to incidents at the level of a person (`EIR-26`, `SAG-42`). A readiness sign-off she called an individual assessment and set conditions on rather than refusing (`EIR-15`). To a stored per-elf station history her first answer was no, followed by conditions (`EIR-23`). Counts stay at hall level, and the Council sets the smallest group that may be shown (`EIR-05`, `EIR-21`).
- The Council sees the written design before anything starts (`EIR-13`, `EIR-22`). Consultation cannot happen mid-season (`EIR-04`).
- It runs beside LISTA, FORGE, StockKeeper and Compass and changes none of them in the season (company §6, `PIP-20`, `PIP-24`). By Pip's account it is hosted inside the North Pole data centre unless Helga Vinter approves otherwise in writing (`PIP-20`). Helga reads her remit more narrowly, as family data, and said she would want to look at anything that leaves and then say whether it is hers (`HEL-01`, `HEL-02`). Pip read the freeze two ways for two designs: an app in a hall office that touches no core system needs no freeze sign-off (`PIP-17`), while a page reachable from elves' phones could be refused because of the freeze and would need Mrs. Claus's sign-off too (`PIP-16`).
- Halvard in Electronics and Mira in Wrapping each said they have no floor terminal and that phones stay in lockers (`HAL-10`, `MIR-03`, `MIR-16`). For the other halls nobody could say: Bram could not map terminals across the six halls and IT keeps no map (`BRA-15`, `PIP-13`). Whatever an elf uses at the bench is paper.
- Paper carries only answers that do not change and cannot hurt anyone: where things are, where rejects go. Never what a board revision means, never "is this right?" (`HAL-37`, `HAL-38`, `MIR-20`). Halvard has given four accounts of revisions on a card. In three, including the latest, alone on 11 December, a card can carry the lookup: which revision is which, by the markings on the board (`HAL-15`, `HAL-23`, `HAL-47`). In one he would never put "which board revision is this" on a card (`HAL-37`). All four agree that what a revision means for the station stays off paper, and he could not say where the line between the two sits (`HAL-47`). The rule above is therefore the team's, not his.
- Veterans are asked, not mined, in hours that are rostered and counted (`SAN-09`, `HAL-42`, `BRA-23`). When is contested. Bram can roster hours from January to August and says October to December is no (`BRA-24`). Halvard will teach at the station in October, when the questions come and the board is in front of him, and will not sit in a room and write it down (`HAL-42`). A design has to say which work happens in which window. Who agrees that the time counts, and who pays for it, is unsettled in every band (`SAG-35`).
- Safety comes first, and nobody is ranked or watched (`SAN-11`).

## Band A: one hall, on paper, connected to nothing

**What it is.** A small web application used in one hall's office, and the paper it prints. It holds records about stations, questions, answers, cards and the role that confirmed each answer. It holds nothing about elves. That has to include the name of whoever confirmed an answer: asked alone, Eira said a tool that shows a role but keeps the name behind it "isn't anonymous", and that a kept name needs a written purpose, a limit on who can look it up and for how long, and the elf's right to say no (`EIR-31`). Keeping the role only is the simpler design.

**What could be built.**
- A list of the questions newcomers ask in that hall, each with an answer confirmed and dated by a hall role, or a referral to a named role.
- Print layouts for a first-morning sheet and for cards at the exact spot.
- An owner by role and an expiry date on every answer, a way to withdraw an answer, and the list of cards to take down.
- Entry of a hall-level paper tally, if the Council accepts the written design (`EIR-21`, `EIR-22`).
- A hall-level count of the hours veterans spend beside newcomers in October, on the same terms. By Bram's account nobody writes those hours down today (`BRA-24`), Bram's test for a second hall is shadowing time down in hours (`BRA-22`), and it is the cost Edwin has never been shown (`EDW-02`). Eira's condition is hall hours and never a ranking of veterans (`EIR-21`). Halvard, asked alone who could keep such a note, said only the veteran at the station could, on paper, and that "The cost is attention": every mark is a moment not watching a newcomer's hands near a hot tool. He would want to know who it is for, because a veteran who writes down the time he gives away "might find it counted against him" (`HAL-50`). So this count is not free and not yet agreed by the people who would keep it.

**What NPE would give.** A hall willing to go first. Veterans' rostered hours between January and August. One confirming role in the hall, with the say to pull a wrong card the same day (`BRA-23`). Printing. A place to host it, and a named owner and support arrangement afterwards (`PIP-17`, `PIP-18`).

**Problems it touches.** `P-05` and `P-06` in one hall. Parts of `P-04` and `P-14`. It counts `P-07` and gives `P-11` a hall tally without reducing either. `P-08` only if someone who reads the language and knows the station checks each translated line (`SAG-36`). If that reader is an unpaid returner, the band repeats what Eira called a possible fairness issue (`EIR-11`).

**What it leaves alone.** Placement of returners, the classroom week, late starters, successors for retiring technicians, everything outside the halls. One thing about returners needs no system: Eira said a hall inviting an arriving elf to say, if she wishes and with nothing written down, that she has worked before "is a conversation, and we don't regulate conversations"; the Council's interest starts if the answer changes where she is placed or how she is treated (`EIR-32`). Mira said that when she told her new hall, people were friendlier and "nothing official changed" (`MIR-28`).

**Who must agree.** The unnamed budget owner. Pip for hosting. Bram for the hours and the hall. The Council for the tally and for how elves are told. Mrs. Claus only if the confirming role crosses departments (`MRS-01`, `MRS-02`). If a language model drafts anything, two more conditions apply even here: Helga Vinter wants to see exactly what leaves the data centre (`HEL-02`), and Eira wants it written down that nobody reconstructs who gave an unnamed answer (`EIR-22`).

**Where it can fail.** Nothing here lowers the number of newcomers one veteran teaches at once, which is what Halvard asked for (`HAL-08`). Mira wants a sheet to say whom to ask by name and distrusts names because they go out of date (`MIR-19`, `MIR-20`); a named role is our answer, and nobody has asked her whether it settles that. Halvard expects six newcomers on a first morning to ask him anyway, and that a sheet "might cut the third time I'm asked, not the first" (`HAL-36`). Neither Halvard nor Bram could name anyone who has the job of keeping cards current (`HAL-34`, `BRA-20`), and a card left up after a change is worse than none (`HAL-36`). The only tally the team knows of is one technician's, unseen by the team, with no flag for which questions are safe to answer on paper (`HAL-03`, `HAL-05`). Every band leans on veterans' answers, and nine of the fourteen Electronics setup technicians are eligible to retire (`HAL-13`), so the answers and the count in a first hall should not rest on any single veteran.

**Build effort.** 35 to 50 person-days.

## Band B: six halls, reading from the systems NPE has

**What it is.** The band A application in all six halls, fed by read-only exports from existing systems, with the paid time and the cross-department decisions that band A avoids.

**What could be added.**
- Hall headcounts and start dates from an ElfHR export, so sheets are printed for the right number of people on the right morning, late starters included (`SAG-15`, `SAG-35`). The export needs Saga's and the Council's agreement, and no shared identifier is known; hall names may differ and nobody has compared them (`PIP-11`, `JUN-02`).
- Confirmed answers published as owned, dated pages in The Hollow in place of stale ones (`PIP-05`, `PIP-12`).
- A translation step with paid readers for the largest language groups, sized from an aggregate breakdown with small groups combined (`SAG-28`). Saga's conditions: the reader reads that language and knows the station, the language is named on the sheet, and the hall's dated original is kept beside it so the translation comes down with it (`SAG-36`).
- A notice when a board revision changes, with a named sender and receiver. None of the three people asked could say who announces revisions today (`HAL-35`, `BRA-15`, `TOV-02`), so this needs a decision from Mrs. Claus. She said she would have room to look at it after the Night and the retrospective, wants Quality's account as well as the halls' first, and promised no date and no decision (`MRS-01`, `MRS-02`). Tove Ambersmith wants fast notice if a wrong card hurts an elf (`TOV-02`). If boards are bought from suppliers, Procurement may be part of the chain; nobody has been asked.
- An anonymous near-miss note and a hall-level look at incidents by weeks since start, under the Council's suppression rule (`EIR-12`, `EIR-14`).
- A voluntary question to last season's elves about the hall they would like, if contact details exist after 23 December and the Council agrees the wording (`SAG-26`, `MIR-15`, `EIR-09`).
- One page per hall with hall-level figures only, produced by the application and asking nothing of Juno Brightwater's team, which has no spare capacity in the season (`JUN-01`). Eira's condition is that nothing marks one hall or lead against another, and that a figure set beside another hall's becomes a target (`EIR-19`, `EIR-20`). Bram's condition is the same from the halls' side: not "one more number somebody holds against a hall" (`BRA-17`). So each hall would see its own page, and whether leadership may see them side by side goes to the Council. Asked alone, Eira said that is not something the Council has decided and that she wants the team to say which audience it has in mind; the Council's first questions would be what is counted and why, who sees it, and whether a small hall could point at one person (`EIR-30`). Naming that audience is the team's next step, not hers.

**What NPE would give.** Rostered veteran hours in six halls. A confirming role per hall. Readers for translations. IT hosting, support and a security review (`PIP-16`). An owner for revision notices. Elf People's time for the export and the off-season message.

**Problems it touches.** `P-05`, `P-06`, `P-08` and `P-10` across the halls. Parts of `P-01`, `P-04`, `P-09` and `P-11`. A first step on `P-03` (the preference is asked; placement does not change). It does not meet Santa's test that a returner walks in on day one and someone already knows she has been there before (`SAN-08`): telling a lead that an elf is a returner is an individual record in Eira's reading (`EIR-13`), and no band includes it.

**What it leaves alone.** How ElfHR assigns halls, the content and length of the classroom week, how FORGE counts teaching, successors for retiring technicians, departments outside the halls.

**Who must agree.** Edwin for the money. Everyone in band A, plus Saga (export, off-season contact, translation), Mrs. Claus (revision notices and card ownership), Tove Ambersmith for Quality's part in revision notices, and the Council for each data use.

**Where it can fail.** Edwin asks what it replaces or saves, and Edwin has seen no cost for teaching: Bram's 30% is a guess (`BRA-24`), he cannot prove the link to December overtime (`BRA-27`), and Finance has not checked it (`EDW-02`). The honest answer is a measured result from one hall, which argues for running band A first. Bram's own test is close to Edwin's: "Show me the output I lose and what I get back", and he will not plan hours "on a promise" (`BRA-32`). Santa has set no bar for evidence and has not decided what he would accept in place of a measured result; he would want to know who is vouching for it (`SAN-14`). Bram does not know whether any hall other than Electronics writes its repeat questions down (`BRA-14`), so five halls may be starting from nothing.

**Build effort.** 250 to 450 person-days, plus devices and licences if any are bought.

## Band C: change how NPE places, teaches and counts

**What it is.** Changes to the systems and roles that create the problems, across all 9,500 seasonal elves. Software is the smaller part of this band.

**What could be added.**
- ElfHR assigns returners using previous hall and stated preference. Neither Saga nor Pip could say who can change that rule (`SAG-16`, `PIP-10`, `PIP-19`), and any change to rostering goes to the Council first (brief §7, `EIR-04`).
- A classroom week that differs for returners or carries a hall-specific part. Eira and Saga each expect the Council to want to see it (whether it counts as scheduling the Council would decide with a design), and the receiving hall has to be ready (`SAG-26`, `EIR-13`, `EIR-25`, `BRA-18`). Saga's own wish is five days (`SAG-13`, `SAG-41`).
- FORGE's plan carries teaching time and a first-week elf at less than full capacity (`BRA-10`). FORGE is under the season freeze, so a change going live from 1 December needs Pip's and Mrs. Claus's sign-off (company §6).
- Screens off the floor in every hall. IT keeps no map of hall terminals and Pip knew of no inventory (`PIP-08`, `PIP-13`).
- A language model run inside the data centre. Pip knows of nothing there that is set up for one (`PIP-18`).
- A standing role per hall that owns station knowledge, and covered overlap seasons for the nine of fourteen Electronics setup technicians who can retire (`HAL-13`, `SAG-10`, `BRA-23`). Halvard knows no way to hand on the sound of a drifting station except standing someone beside it (`HAL-41`, group), and Santa wants to watch a person who never stood beside the expert do the job (`SAN-03`).
- The same for the Depot, the hubs, the Letters Office and Family Relations, where no onboarding owner was named (`SAG-25`, `GRE-01`).

**Problems it touches.** `P-01` to `P-04`, `P-07`, `P-12` and `P-13`, on top of band B.

**Who must agree.** Santa for the money. The Works Council as a body for rostering, classroom and any measure. Mrs. Claus for roles across departments. Pip for hardware and hosting. The ElfHR and FORGE owners for system changes.

**Where it can fail.** Most of it depends on decisions nobody has taken and on consultations that cannot start before January. Santa asked for honesty about what can be shown (`SAN-10`); a band C proposal with no measured result from a hall asks him to approve on description alone.

**Build effort.** More than 900 person-days, plus vendor work on ElfHR and FORGE, hardware in six halls and new permanent roles.

## Timing against the February budget

This is the team's reading of the calendar; nobody at NPE said it. Nothing can run on a hall floor before the Night (`BRA-06`), so the first season a band A hall can be observed is October 2027. Its result arrives after the February 2027 budget decision (brief §2). "Band A first, then band B with a measured result" therefore means arguing band B in February 2028. Asking for band B in February 2027 means asking Edwin without the saving he wants to see (`EDW-01`, `EDW-02`). What could exist before February 2027 is a build, the written designs the Council and Pip asked for, and veterans' answers collected off-season, none of which measures anything on the floor.

## Which problems each band reaches

| Problem | A | B | C |
| --- | --- | --- | --- |
| `P-01` late starters | no | sheets reach them | headcount timing |
| `P-02` classroom week | no | no | yes |
| `P-03` returner placement | no | preference asked | placement changes |
| `P-04` first shift | one hall, in part | six halls, in part | in part: the lead is still not told who is a returner |
| `P-05` repeated questions | one hall | six halls | all departments |
| `P-06` card ownership | one hall, by local agreement | six halls, with a decision | standing role |
| `P-07` teaching load | counted in one hall, not reduced | counted in six halls, not reduced | planned in FORGE |
| `P-08` language | if a reader exists | paid readers | paid readers |
| `P-09` unheard elves | no | off-season question | off-season question |
| `P-10` incidents and near misses | no | note and review | note and review |
| `P-11` measuring independence | hall tally | hall figures | agreed measure |
| `P-12` retiring know-how | no | no | overlap seasons |
| `P-13` outside the halls | no | no | yes |
| `P-14` FORGE reject route | written down for one hall | six halls | six halls |
| `P-15` LISTA know-how | no | no | no |

`P-15` is IT's own handover problem and no version here addresses it.

## "A web CRM"

The team's working idea is a web application of the CRM kind. Two readings of that differ sharply.

A system of records about stations, cards, questions, answers, owners and revisions fits what the Council chair called "equipment, not elves" (`EIR-14`). Every band above is that.

A system with a record per elf (seasons, halls worked, skills, what they asked, how ready they are) is what Eira Lund called an individual record or assessment in each of the three forms put to her: a returner flag for the lead, a readiness judgment, and a stored station history. To the first two she attached conditions; to the third her first answer was no, then conditions (`EIR-13`, `EIR-15`, `EIR-23`). These are her positions on descriptions, not Council decisions. The two per-elf things she left room for are a voluntary answer the elf gives about themselves, and a count Elf People runs once a season from rosters it already holds without keeping a file (`EIR-09`, `EIR-24`). If the team wants the second reading, the Council consultation is the project, and it cannot start before January. How a design reaches the Council and how long an answer takes is unknown: Eira and Saga, each asked alone, could give neither and named each other (`EIR-29`, `SAG-46`).

Three things heard on 11 December bear on either reading.

- Records that already exist. Eira does not dispute that Elf People holds and sees individual records in ElfHR; that is "the normal HR function". Any new use of them is written down and shown to the Council first (`EIR-27`). Each elf has a key in ElfHR, and Saga's anonymised extract carries it as an `elf_key`; she could not say how it lines up with IDs in other systems, and Pip said there is no shared identifier (`SAG-40`, `PIP-11`). A design that joins systems per elf has no key to join on and a consultation to pass.
- Who would run it. In a group conversation Saga said administering systems is IT's job, Bram said it is not his trade, Halvard said someone else can mind the computers, and Pip said he already administers every system (`SAG-43`, `BRA-30`, `HAL-45`, `PIP-25`). Pip's conditions for hosting something new are in `PIP-18` and `PIP-20`. Nobody was asked who would own the content.
- How success would be counted. Bram wants to see "the output I lose and what I get back", meaning how many elves come out able to run a station and how fast (`BRA-32`). Santa asked how the team would tell that an elf works alone "without counting the elves" (`SAN-14`). Eira treats a count of who can run a station, in a small hall, as an assessment of individuals (`EIR-15`). The three have not been put side by side, and no band resolves it ([constraints, "Conditions stakeholders stated"](../knowledge/constraints.md#conditions-stakeholders-stated)).

## What the team has not decided

- Which hall goes first. Electronics has the only known tally and the only detailed account; that is where the evidence is, not a reason it suits best.
- How answers are created and kept current: veterans asked at the station, a tally, a model's draft, or a mix. Every earlier draft assumed a model drafts and a person confirms ([earlier ideas](earlier-options.md)).
- Whether a language model is used at all. An outside provider needs Helga Vinter to see what leaves (`HEL-02`, `PIP-17`); Pip knows of nothing inside the data centre set up to run one (`PIP-18`).
- Whether to ask for band A now and band B in February, or one of them.

## How the estimates were made

For a proposal he approves himself, Santa wants "the cost in plain numbers", whose time it takes, and an answer to "does the person who pays for it ever see the benefit?"; he did not say who carries the cost after the first season (`SAN-15`).

The person-day figures are Claude's estimates from the scope listed, for a small team building a conventional web application. Nobody at NPE gave a rate or a cost. At an assumed €700 per person-day, €50,000 buys about 70 days and €500,000 about 700. The figures leave out veterans' hours, readers, printing, hosting and devices, because nobody has said what those cost or whether internal hours count as "new spending". Asked alone on 11 December, Santa did not know how rostered hours are counted, Saga had no hourly cost for a veteran or a seasonal elf, and Halvard could not say how long settling his stations' answers would take: "Nobody's ever asked me to do it, and I've never timed it" (`SAN-12`, `SAG-45`, `HAL-48`). All three pointed to Finance or to Bram, and the host does not put Edwin on alone (`HST-07`), so the veterans' side of every band stays uncosted. They also leave out IT's share (hosting, support, security review; 38 staff, quieter from January to September, `PIP-14`, `PIP-18`) and Elf People's share (the export, the off-season message, checking translations), which nobody has been asked to estimate (`SAG-27`). Those questions are in [`../knowledge/open-questions.md`](../knowledge/open-questions.md) under Edwin Ledgerwood and Bram Tinselwood. Until they are answered, treat the band each version falls in as a guess.
