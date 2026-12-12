# Interview Synthesis: Challenge F "Elf onboarding and knowledge" (North Pole Enterprises)

| | |
|---|---|
| Status | DRAFT v1, 2026-12-12. Pipeline step 2 (Synthesize); input to Gate A (Business Statement) |
| Skill | `discover-interview-synthesis` (`.claude/skills/discover-interview-synthesis/SKILL.md`) |
| Approver (Gate A) | UNKNOWN — needs a human pod member to approve in writing (name + date) before this is used as the Gate A evidence base |
| Prepared by | AI agent. Humans own the decisions; nothing here is a ranking or a decision |
| Inputs | S-024 `problems.md` (P-01..P-15), S-022 `numbers.md`, S-021 `glossary.md`, S-016 KB README (strength grades), 13 stakeholder profiles (S-026..S-040), S-001 brief, S-002 company, `evidence/evidence-register.md` (E-001..E-260), `evidence/finding-id-map.csv` |

## 0. How to read this document

- **Labels.** FACT (stated in a source; for interview rows this means "the speaker said it", not "verified"), CUSTOMER OPINION, AI INTERPRETATION, ASSUMPTION. Candidate assumptions are marked `ASSUMPTION (to log)`; I did not edit `assumptions-register.md`.
- **Citation form.** `[S-006: HAL-1 T04,T05; E-003/HAL-03]` = source ID, session, answer turns, register ID / team finding key. File names for S-IDs are in Appendix B; the register row for each E-ID holds the file, location and the row's own limitation text. Rows from sessions with no transcript in the repo are cited to S-020 (`findings.csv`, "team history only").
- **Provenance caveat (applies to everything below).** Every E-row is a 1:1 import of the team's findings table, which AI agents wrote from the transcripts under human review (S-020). The README says the early rows had a lighter audit and 40 register rows come from sessions with no transcript in Git. Quotes below are reproduced as the KB records them; check them against the transcript before any external use.
- **"Distinct customers" rule.** One named NPE stakeholder counts once per theme however many rows or sessions they gave. The interview host is not a customer (7 rows excluded). Eira Lund counts as one customer and speaks for herself, not for the Council as a body (`EIR-04`). "Customer" here means an internal stakeholder; the end beneficiaries (seasonal elves) are represented by **one** person, Mira Tallow.
  - **Direct** = the person gave an account, observation, figure or admitted gap that bears on the problem itself.
  - **Context** = the person only set conditions, reacted to a described proposal, or commented on the problem's edges. Context people are listed but not added to the count.
  - **Solo-supported** = at least one cited row comes from a session with one speaker (not `ROUND-1..3`, `MIX-1..3`). It does not mean the exact claim was repeated alone; the grade column says that.
  - Counts were computed by script: the finding keys cited in the core sections of `problems.md` (what happens, what it costs, strength table, disputed) were mapped to stakeholders through `finding-id-map.csv`, then I classified each stakeholder direct or context by reading the rows. Row lists are in Appendix A.
- **Grades.** The ten grades from S-016 "How strong a claim is" (Organisers' document, Repeated, Two people, Once alone, Group only, Unknown twice, Never asked, Withdrawn, Conflicting, Not accepted). A theme gets a headline grade and, where it differs, the grade of its weakest load-bearing claim.

### Spot-check of `problems.md` against the register (21 claims)

FACT. I compared headline values and limitation wording of these rows with the problem statements: `SAG-15`/`SAG-47` (about 900 late starters), `SAG-02` (45%), `SAG-05` (14%, a third), `SAG-08` (58% of ~190), `SAG-09` (two thirds), `BRA-03` (30%), `HAL-03` (1,100 marks, 25 questions, 70%), `HAL-13`/`SAG-10` (9 of 14, ~1,900), `HAL-37`/`HAL-47` (card and revision, read against `HAL-15`/`HAL-23` via their limitation text), `HAL-02`/`HAL-34`/`HAL-35` (card change), `MIR-17`/`MIR-18` (roster email), `PIP-01` (61%, 1,400), `EDW-02`, `BRA-02`, `SAG-22`. No value mismatch found. Observations the team should know:

1. The KB README says "twenty" sessions have no transcript, then "21"; the register marks 40 rows as team-history-only. Treat both counts as approximate.
2. `problems.md` P-01 leans on a repeat of the 900 figure in `SAG-4`; row E-037 says whether that question carried the figure "is not recorded". The unprompted repeat is `SAG-6` (`E-252/SAG-47`), which is what the Repeated grade should rest on.
3. Saga called the 58% "the brief's wording" (`SAG-1` T06). The brief has ~190 incidents and no 58% (S-038 profile). No row records the remark. The 58% is therefore Saga's alone.
4. AI INTERPRETATION, from S-022: 98% "attended all three days" and "about 900 got one day" cannot both hold for the same denominator. Nobody at NPE raised it.
5. Twelve of Mira's 29 rows and 19 of Saga's 46 come from group or shared sessions, where questions carried answers in several cases (S-038, S-034 "weak or conflicts").

## 1. Research overview

FACT: 260 findings from 13 named NPE people plus the chat host, 10 to 11 December 2026, in solo sessions, three group rounds (`ROUND-1..3`) and shared sessions (`MIX-1..3`) [S-020: findings.csv; S-016: README]. Seven people were interviewable alone (Santa, Saga, Bram, Halvard, Mira, Pip, Eira); six were heard only in group rounds (Tove, Mrs. Claus, Edwin, Helga, Juno, Greta), and the host contradicted itself about who may be asked [S-008: ROUND-2 T41; E-136/HST-03 | S-020: HOST-2 T01; E-176/HST-04] [S-016: README; S-036: not-yet-heard].

| Stakeholder | Role (organiser doc) | Rows | Group/shared rows | No-transcript rows | Standing |
|---|---|---|---|---|---|
| Halvard Pine | Senior setup technician, Electronics, 34 seasons | 50 | 17 | 8 | Interviewable; veteran voice, one hall |
| Saga Mistel | Head of Elf People | 46 | 19 | 7 | Interviewable; owns course, ElfHR, survey, incident log |
| Bram Tinselwood | Chief Elf, Workshops (six halls) | 35 | 15 | 5 | Interviewable; only hall manager heard |
| Eira Lund | Chair, Elf Works Council | 33 | 9 | 6 | Interviewable; positions not Council decisions |
| Pip Kettleby | Head of IT (runs The Hollow) | 30 | 12 | 4 | Interviewable |
| Mira Tallow | Seasonal elf, 4th season | 29 | 12 | 6 | Interviewable; the only seasonal elf heard |
| Santa | CEO, sponsor | 15 | 5 | 2 | Interviewable; refuses to rank or set a test |
| Tove Ambersmith | Head of Quality | 3 | 3 | 0 | Group only; host inconsistent |
| Edwin Ledgerwood | CFO | 3 | 3 | 0 | Group only; host refused him alone |
| Helga Vinter | Data Protection Officer | 3 | 2 | 1 | One group, one solo answer; host then said she cannot be interviewed |
| Mrs. Claus | COO | 2 | 2 | 0 | Group only; refused three times |
| Juno Brightwater | Data and Reporting Lead | 2 | 2 | 0 | Group only |
| Greta Nordberg | Head of Inventory and Procurement | 2 | 2 | 0 | Group only |

AI INTERPRETATION: The evidence base is deep on Electronics (Halvard) and on Elf People (Saga), thin on every other hall, and has **no** hall leads, night-shift leads, trainers, first-season elves, early leavers, Depot/hub/Letters Office/Family Relations floor staff, or Finance/Quality/Council as bodies [S-036: not-yet-heard]. Eira's 33 rows are mostly conditions (21 of them in the topic "Worker data" in the map), so she appears as context in most themes by design; this is not a weak signal, it is her role as a veto holder.

## 2. Themes, distinct-customer counts and evidence strength

Target outcome (S-001: brief §9), split for mapping: **A** = a new seasonal elf works without a veteran at their elbow in half today's time; **B** = a returning elf does so from day 1 without taking more of veterans' December; **C** = what long-serving elves know does not retire with them; **M** = nobody measures time to work alone today, and deciding how, within the Works Council agreement, is part of the job.

### Summary table (computed from `finding-id-map.csv`)

| Theme | P-IDs | Outcome | Distinct customers (direct) | Of which seasonal elves | Solo-supported | Context only | Headline grade (weakest key claim) |
|---|---|---|---|---|---|---|---|
| T1 Generic classroom, late signers, returners repeat | P-01, P-02 | A, B | 3 | 1 | 2 | Eira, Halvard | Two people (Group only) |
| T2 Returners placed blind; first shift unannounced | P-03, P-04 | A, B | 3 | 1 | 3 | Eira, Pip | Two people (Once, alone) |
| T3 Bench guidance unreachable; same questions every year | P-05, P-14 | A | 5 | 1 | 5 | Eira | Repeated (Conflicting on cards for revisions) |
| T4 Nobody owns station cards or revision notices | P-06 | A, C | 6 | 0 | 4 | Eira, Saga | Two people (Conflicting, Withdrawn on sub-claims) |
| T5 Teaching load on veterans is unplanned and uncounted | P-07 | B (and A) | 4 (2 on the load, 2 on "no figure exists") | 0 | 3 | Eira, Santa | Repeated, but Bram's own estimate |
| T6 Peer translation for non-English/German elves | P-08 | A | 4 | 1 | 3 | Eira | Two people (Group only) |
| T7 Struggling and early-leaving elves are not heard | P-09 | A | 3 | 1 | 2 | Eira | Once, alone |
| T8 No review of incidents or near misses | P-10 | A (safety) | 4 | 0 | 2 | Eira | Once, alone (Group only) |
| T9 Nobody can measure time to work alone | P-11 | M (A, B) | 6 | 1 | 5 | Eira, Helga, Santa | Organisers' document (Once, alone for baseline) |
| T10 Retiring station know-how, no named successors | P-12 | C | 3 | 0 | 3 | Eira, Mira, Santa | Two people (Group only) |
| T11 LISTA know-how with one or two people | P-15 | C | 1 | 0 | 1 | none | Organisers' document (Once, alone for "no plan") |
| T12 Nobody owns onboarding outside the halls | P-13 | A (scope) | 2 | 0 | 0 | none | Group only |

AI INTERPRETATION: Counts are small everywhere (maximum 6 of 13). No theme has a first-season elf, an early leaver or a hall lead as a direct customer. The strongest counts (T3, T4, T9) are driven by the six people who were interviewable alone; the highest-count themes are not necessarily the highest-impact ones, because impact is mostly UNKNOWN (section 6).

### T1. The classroom week is generic, comes before rostering, and late signers and returners get a poor fit (P-01, P-02; outcomes A, B)

- FACT (organiser documents): three days at the Training Hall in the first week of October, before rostering; ~120 slides, last revised 2022; 98% = attended all three days; 38% said it prepared them "well" [S-001: brief §3, §5, §6].
- FACT (Saga, reported record): about 900 new elves signed after 1 October and got a one-day version; she could not list what it drops [S-013: SAG-6 T01,T02; E-252/SAG-47]. She volunteered the figure in a group round first [S-007: ROUND-1 T31,T38; E-037/SAG-15]. Reason given: the halls send headcount requests in September; Bram said the same in the same round [S-007: ROUND-1 T11,T34; E-061/BRA-09].
- FACT (Saga, process account): the course is the same for all halls and departments [S-006: SAG-1 T04,T05; E-028/SAG-06]; ElfHR treats a returner as a new hire so there is no shorter track [S-008: ROUND-2 T12,T13,T14; E-101/SAG-22].
- CUSTOMER OPINION (Mira): the course had "nothing about the hall itself, the machines, or who to ask" [S-007: ROUND-1 T19; E-207/MIR-25]; as a fourth-season returner she found only the safety video worth hearing again [S-008: ROUND-2 T45; E-109/MIR-13].
- CUSTOMER OPINION (Saga): wants five days [S-006: SAG-1 T10; E-035/SAG-13], but has no trial and said "I don't see the floor once the elves are on it" [S-007: ROUND-1 T60; E-200/SAG-41].
- CUSTOMER OPINION (Bram): needs elves who can run a station, not elves who have seen a slide [S-006: MIX-1 T06; E-203/BRA-28].
- **Distinct customers: 3 direct** (Saga, Mira, Bram); 1 seasonal elf; solo-supported 2 (Saga, Mira; Bram's rows are group-only). Context: Eira (repeating the course is said "in the corridor", no formal complaint, Council would not object to recognising prior seasons [S-008: ROUND-2 T29; E-191/EIR-25]); Halvard (largest group of newcomers arrives mid-October but he cannot tell late starters apart [S-007: ROUND-1 T41; E-020/HAL-20]).
- **Grade:** sequencing before rostering and 98% as attendance = Organisers' document; ElfHR new-hire treatment = Repeated; generic course = Two people (Saga, Mira); returners find little worth repeating = Group only (one returner); readiness effect of 3 vs 5 days = never measured.
- AI INTERPRETATION: because the classroom precedes rostering (brief §3), it cannot carry hall-specific content as sequenced today; Saga's five-day ask and Bram's "station not slide" view address different problems, and no row shows more days would change what happens in the halls.

### T2. Returners are placed without regard to the hall they know, and the first shift is unannounced (P-03, P-04; outcomes A, B)

- FACT (Saga, reported record): ~45% of returners went back to the same hall or team; ElfHR holds the previous hall but assigns by start date and availability [S-006: SAG-1 T02; E-024/SAG-02 | S-006: SAG-1 T01,T02; E-023/SAG-01]. She cannot reconstruct the denominator [S-006: SAG-1 T02; E-024/SAG-02]. Bram, unprompted, puts half of his returners in another hall and says he has no say [S-006: BRA-1 T01,T04; E-054/BRA-02 | S-006: MIX-1 T07; E-204/BRA-29].
- FACT (Mira, observation): placed in a new hall after three seasons in Woodcraft "and nobody said why" [S-006: MIR-1 T02,T05; E-044/MIR-01]; a new hall learns she has worked before "Only if I tell them" [S-013: MIR-5 T01; E-240/MIR-28]; elves learn their hall "Mostly through the roster PDF" [S-013: MIR-5 T02; E-241/MIR-29].
- FACT (Bram, process account): roster PDFs carry name, shift and hall or team, no history; leads match names to stations from memory [S-006: BRA-1 T01; E-053/BRA-01 | S-012: BRA-5 T04; E-228/BRA-33]. Saga could not say how an elf is told their hall, asked twice [S-020: SAG-2 T04; E-146/SAG-32 | S-020: SAG-3 T02; E-147/SAG-34].
- FACT (Saga): survey comments and callbacks say elves did not know what to do in the hall in the first days [S-020: SAG-2 T01; E-140/SAG-29 | S-006: SAG-1 T03; E-027/SAG-05].
- **Distinct customers: 3 direct** (Saga, Bram, Mira); 1 seasonal elf; solo-supported 3. Context: Eira (previous hall in front of a lead is not approved by default; changing placement triggers consultation [S-009: ROUND-3 T01,T05; E-123/EIR-13 | S-006: EIR-1 T04; E-079/EIR-04]); Pip (does not know whether ElfHR copies the previous hall; nobody can name who can change the rule [S-009: ROUND-3 T17; E-189/PIP-19 | S-007: ROUND-1 T33; E-075/PIP-10]). Santa names the first-shift gap in his round-1 answer but no finding row exists for it (S-039), so he is not counted.
- **Grade:** 45% same hall = Two people (Saga, Bram; Bram's is a rough figure, possibly heard from Saga); ElfHR new-hire = Repeated; not knowing what to do on day 1 = Two people (Saga, Mira); roster arrives by email = Withdrawn; how elves are told their hall = Unknown, twice; two-thirds of returner incidents in a new hall = Once, alone, not reproducible [S-006: SAG-1 T06,T07; E-031/SAG-09 | S-006: SAG-1 T07; E-201/SAG-42].
- AI INTERPRETATION: placement (Elf People's rule, Workshops' consequence) has no owner either side can name [S-013: SAG-6 T03,T04; E-253/SAG-48]; this is the one theme where Elf People and Workshops point at each other.

### T3. Guidance at the bench is hard to reach, so the same questions reach the veteran every season (P-05, P-14; outcome A)

- FACT (Halvard, reported record): paper tally since 2022, ~1,100 marks last season, ~25 questions ≈ 70%, same every year, in three piles (where things are, which thing is which, how to do something in the system) [S-006: HAL-1 T04,T05; E-003/HAL-03 | S-007: ROUND-1 T45,T57; E-019/HAL-19]. One newcomer spent ~10 minutes identifying a board revision; the answer was the stamp on the board [S-006: HAL-1 T01,T02; E-001/HAL-01].
- FACT (Santa, observation): heard the same floor question a week apart and nobody could say where the answer lived [S-006: SAN-1 T02; E-087/SAN-02].
- FACT (Halvard, Mira, Pip): benches have no screens, phones stay in lockers, The Hollow is not used on the floor [S-006: HAL-1 T02,T11,T20; E-010/HAL-10 | S-006: MIR-1 T03; E-046/MIR-03 | S-007: ROUND-1 T21,T39; E-051/MIR-08]; Pip had read low views as "people just don't look" [S-006: PIP-1 T01,T04; E-069/PIP-04].
- CUSTOMER OPINION (Halvard, Mira): hands-on skill has to be shown beside the station [S-006: HAL-1 T06,T07; E-006/HAL-06 | S-006: MIR-1 T01,T05; E-045/MIR-02]. Hall leads all hear the same repeat questions, with no teaching kit (Bram, prompted by the tally) [S-008: ROUND-2 T07,T08,T09,T11; E-112/BRA-14].
- FACT (P-14): neither Halvard nor Bram could say who records a reject in FORGE or where [S-006: HAL-1 T21; E-016/HAL-16 | S-006: BRA-1 T07; E-059/BRA-07].
- **Distinct customers: 5 direct** (Halvard, Mira, Santa, Pip, Bram); 1 seasonal elf; solo-supported 5, but Bram's repeat-question claim is Group only and prompted. Context: Eira (no log of who read what; phones near stations [S-020: EIR-2 T02; E-151/EIR-18]).
- **Grade:** tally = Repeated (Halvard, twice alone); no screens = Repeated; common questions are kinds paper can carry = Two people; hands-on must be shown = Two people; Hollow unused on floor = Two people; **card answers "which revision" = Conflicting** (`HAL-37` never vs `HAL-15`/`HAL-23`/`HAL-47` yes for the lookup, no for what a revision means); tally mixes routine and supervised tasks so no avoidable share can be calculated [S-006: HAL-1 T17; E-005/HAL-05].
- AI INTERPRETATION: one technician's tally (not inspected by the team) is the only quantity; the 70% describes concentration of questions, not recoverable time.

### T4. Nobody asked could name an owner of station cards or revision notices (P-06; outcomes A, C)

- FACT (Halvard, observation): the last card check was "Mostly nobody, if I'm honest" [S-008: ROUND-2 T32,T50; E-095/HAL-24]; he wrote, laminated and posted the last card himself and nobody was ever given the job [S-020: HAL-3 T01; E-153/HAL-34]; until a reprint "It works because I'm standing there" [S-006: HAL-1 T03,T18; E-002/HAL-02].
- FACT (Bram, process account): each hall keeps its own cards, no list, no sign-off; he learns a card was wrong when an elf does something wrong [S-020: BRA-3 T01; E-155/BRA-20]; he can point to no step by which Workshops tells a hall about a board revision [S-008: ROUND-2 T36,T43,T49,T53; E-113/BRA-15].
- FACT (Santa, Tove, Mrs. Claus): none knows who holds the job. Santa "I don't know who holds that today" [S-012: SAN-3 T02,T03; E-234/SAN-13]; Tove knows of no Quality step and no process announcing revisions [S-009: ROUND-3 T06,T07; E-129/TOV-02 | S-008: ROUND-2 T39; E-192/TOV-03]; Mrs. Claus has no rule and will not decide before the Night [S-009: ROUND-3 T27; E-130/MRS-01 | S-009: ROUND-3 T28; E-193/MRS-02].
- FACT (Pip, reported record): 61% of ~9,000 wiki pages unedited for three years, ~1,400 without an owner [S-006: PIP-1 T01,T03; E-066/PIP-01]; nobody has checked which pages are correct [S-013: PIP-5 T01,T02; E-249/PIP-27].
- FACT (Halvard, observation): a stale card led to an incorrect setup he caught, unlogged [S-006: HAL-1 T12; E-011/HAL-11].
- **Distinct customers: 6 direct** (Halvard, Bram, Pip on observed practice; Santa, Tove, Mrs. Claus on "no owner known"); 0 seasonal elves; solo-supported 4 (Tove and Mrs. Claus are Group only). Context: Eira (cards are "equipment, not elves" if the owner is a role [S-009: ROUND-3 T02; E-124/EIR-14]); Saga (wants any hall material in place before the first Monday [S-020: SAG-4 T01; E-167/SAG-35]).
- **Grade:** no revision notice reaches the hall = Repeated (Halvard, Bram, Tove; the Bram question carried a claim Tove had not made [S-008: ROUND-2 T39; E-192/TOV-03]); hall owns cards in practice and nobody has the job = Two people (Halvard, Bram); blame as the reason nobody owns = **Withdrawn**; how fast a card is replaced = **Conflicting** (`HAL-02` vs `HAL-34`/`HAL-35`/`HAL-49`); 61%/1,400 = Once, alone; stale-card setup error = Once, alone.

### T5. Teaching newcomers falls on veterans and is planned and counted nowhere (P-07; outcome B, and A)

- CUSTOMER OPINION (Bram, Estimate): a teaching veteran produces about 30% less in October, "a guess from walking the floor" [S-006: BRA-1 T03; E-055/BRA-03 | S-020: BRA-4 T03; E-163/BRA-24]; FORGE counts a first-week elf as a full head [S-007: ROUND-1 T12,T44; E-062/BRA-10]; nobody plans the teaching hours [S-012: BRA-5 T02,T03; E-227/BRA-32].
- FACT (Halvard, observation): six learners at his elbow one October, own setup finished after they left [S-006: HAL-1 T04,T09,T19; E-008/HAL-08]; nothing on his roster PDF says "teach" [S-012: HAL-5 T03,T04; E-238/HAL-48].
- CUSTOMER OPINION (Bram): believes teaching shows up as December overtime but "I can't show you a record that proves it" [S-006: BRA-1 T03; E-202/BRA-27]. FACT (Edwin, group only): no Finance figure; "a link between the two is a claim, not something Finance has checked" [S-009: ROUND-3 T25; E-132/EDW-02]. FACT (Saga, alone): has never seen the 410,000 hours split by hall or by permanent/seasonal [S-012: SAG-5 T05,T06; E-231/SAG-45].
- **Distinct customers: 4 direct** = 2 on the load (Bram, Halvard) + 2 confirming no figure exists (Edwin, Saga); 0 seasonal elves; solo-supported 3 (Edwin is group only). Context: Eira (no formal complaint; would not accept timing individual elves [S-007: ROUND-1 T27,T28,T29; E-083/EIR-08]); Santa ("those hours aren't free" [S-012: SAN-3 T01,T04,T05; E-233/SAN-12]).
- **Grade:** 30% = Repeated (Bram, twice alone) but an **Estimate** with no second source; nobody plans or records hours = Repeated (Bram alone and Halvard alone agree); six learners = Repeated; link to overtime = not shown by anyone (Bram and Edwin both say so); FORGE full-capacity = Once, alone.
- ASSUMPTION (to log): "teaching is the cause of December overtime", which the brief's target implicitly relies on, has no evidence beyond Bram's belief.

### T6. Elves who read neither English nor German depend on unplanned peer translation (P-08; outcome A)

- FACT (Saga, reported record, proxy): ~30% of new elves have a first language other than English or German, using preferred language as a proxy [S-006: SAG-1 T05; E-029/SAG-07]; course is English or German, nothing offered otherwise [S-006: SAG-1 T04,T05; E-028/SAG-06 | S-008: ROUND-2 T17; E-183/SAG-39].
- FACT (Halvard, Bram): cards are in English (Halvard); leads demonstrate and a returner sharing the language helps, unplanned [S-006: HAL-1 T02,T11,T20; E-010/HAL-10 | S-008: ROUND-2 T10; E-187/BRA-25].
- FACT (Mira, observation): translates quietly, including sometimes a safety rule on a card; a first-week elf nodded through a box-folding explanation, helped only because Mira stood nearby: "Nobody had arranged that" [S-006: MIR-1 T02; E-209/MIR-27 | S-013: MIR-5 T04; E-243/MIR-31].
- **Distinct customers: 4 direct** (Saga, Mira, Halvard, Bram); 1 seasonal elf (a translator, not a recipient); solo-supported 3 (Bram Group only). Context: Eira (could become a fairness issue; no complaint [S-008: ROUND-2 T26,T27,T30; E-121/EIR-11]).
- **Grade:** 30% = Repeated (Saga, but a proxy, never broken down by language); peers translate = Two people; nothing offered in another language = Two people; fairness issue = Group only; harm from a misunderstanding = **none recorded** [S-008: ROUND-2 T04,T05; E-185/MIR-23].

### T7. Elves who struggle or leave early are not heard, and what is heard has no formal route back (P-09; outcome A)

- FACT (Saga, reported record): ~14% of new elves left in the first three weeks; Elf People phones about a third; reasons heard "I didn't know what I was supposed to do" and "I felt I was in the way" [S-006: SAG-1 T03; E-027/SAG-05]. No formal route from callbacks to the course or halls [S-007: ROUND-1 T40,T46,T50; E-039/SAG-17]; exit survey misses leavers (brief §3; [S-006: SAG-1 T03; E-026/SAG-04]).
- FACT (Mira, observation): saw elves stop asking questions in week one or two, some later left [S-006: MIR-1 T04; E-047/MIR-04]; nobody has contacted her between seasons [S-013: MIR-5 T03; E-242/MIR-30].
- CUSTOMER OPINION (Santa): cares about the elves who leave early, could not say who speaks for seasonal elves at the January retrospective [S-006: SAN-1 T01,T03,T04; E-086/SAN-01 | S-007: ROUND-1 T58; E-091/SAN-06].
- **Distinct customers: 3 direct** (Saga, Mira, Santa); 1 seasonal elf; solo-supported 2 (Santa Group only). Context: Eira: elves can reach the Council without a record, nothing on learning a station has come to it, seasonal elves lack off-season representation [S-007: ROUND-1 T27,T28,T29; E-083/EIR-08 | S-008: ROUND-2 T26,T27,T30; E-121/EIR-11]. This is partly contrary evidence on severity (no complaints), not a denial.
- **Grade:** 14% = **Once, alone** (and "a sample I didn't choose carefully"); between-season contact = Two people (Mira alone, Saga in a group); retrospective absence = Group only.

### T8. Nobody asked could point to a review of incidents or a record of near misses (P-10; outcome A, safety)

- FACT (organiser doc): ~190 reported hall incidents last season [S-001: brief §5]. FACT (Saga, reported record): ~58% involved someone in their first three weeks in that hall [S-006: SAG-1 T05,T06; E-030/SAG-08]; log has no language field and she knows of no post-season review [S-008: ROUND-2 T19,T46; E-103/SAG-24].
- FACT (Bram, Halvard): Bram hears incidents from leads not the log, has seen no near-miss form [S-008: ROUND-2 T36,T43,T49,T53; E-113/BRA-15]; nobody asked Halvard to log near misses and he did not log his [S-008: ROUND-2 T32,T50; E-095/HAL-24 | S-006: HAL-1 T12; E-011/HAL-11]. FACT (Tove): no breakdown of rejects or failed releases against start dates; cannot confirm the 58% [S-008: ROUND-2 T39,T40; E-128/TOV-01].
- **Distinct customers: 4 direct** (Saga, Bram, Halvard, Tove); 0 seasonal elves; solo-supported 2 (Saga, Halvard). Context: Eira (grouped incident review with suppression is discussable; refuses person-level joins [S-008: ROUND-2 T51; E-122/EIR-12 | S-006: EIR-1 T05; E-213/EIR-26]).
- **Grade:** 58% = Once, alone and unchecked by Workshops or Quality; no review / no near-miss form = Group only; stale-card near miss = Once, alone. That nobody was handed a form does not show none exists.

### T9. Nobody can tell whether an elf works alone sooner (P-11; outcome M, A, B)

- FACT (organiser doc): "Today nobody measures how long it takes an elf to work on their own" [S-001: brief §9]. FACT (Bram): nothing tracks it [S-020: BRA-4 T01; E-161/BRA-22]. FACT (Halvard): readiness is judged by watching, "Nobody writes it down" [S-012: HAL-5 T01; E-236/HAL-46]; Mira: judged by a passing glance [S-006: MIR-1 T05,T06; E-050/MIR-07].
- FACT (Saga, Juno, Pip): data sets are not joined and share no identifier for elves or halls; the weekly report excludes ElfHR, overtime, survey, incidents [S-008: ROUND-2 T19,T46; E-103/SAG-24 | S-008: ROUND-2 T37,T38; E-134/JUN-01 | S-008: ROUND-2 T20,T52; E-117/PIP-11]; key fields often blank [S-001: brief §6].
- FACT (Halvard, Bram, recalled): baseline about two weeks beside a first-timer, a few days for a same-bench returner [S-006: HAL-1 T10,T16; E-009/HAL-09 | S-007: ROUND-1 T12,T44; E-062/BRA-10].
- CUSTOMER OPINION (Eira, Council position, reacting to a described design): a single milestone per intake judged elf by elf was **Not accepted** as described [S-020: EIR-3 T01; E-156/EIR-19 | S-020: EIR-3 T02; E-157/EIR-20]. Santa "has set no bar" for evidence [S-012: SAN-3 T06,T07; E-235/SAN-14].
- **Distinct customers: 6 direct** (Bram, Halvard, Saga, Juno, Pip, Mira); 1 seasonal elf; solo-supported 5 (Juno is Group only). Context: Eira, Helga (elf records sit with Elf People and the Council [S-008: ROUND-2 T42; E-133/HEL-01]), Santa.
- **Grade:** nobody measures = Organisers' document; two-week baseline = Once, alone (two recollections, one from a group round); fewer questions may mean hesitation = Two people [S-006: HAL-1 T13,T20; E-012/HAL-12 | S-006: MIR-1 T04; E-047/MIR-04]; extract approved for team-level analysis = Repeated (Saga, Eira) but the approval text is unseen, and whether the team may use it is **Conflicting** across Saga's sessions [S-006: SAG-1 T02,T05,T09; E-199/SAG-40 | S-009: ROUND-3 T12,T23; E-106/SAG-27]; the team holds none of the five datasets [S-006: SAG-1 T09; E-033/SAG-11].
- AI INTERPRETATION: "half the time" has no measured baseline; the recalled two weeks makes the target about one week, but that is arithmetic on a recollection, not a metric. The measure itself is the Works Council's to consult on.

### T10. Station know-how held by veterans near retirement has no named successors and no known route (P-12; outcome C)

- FACT (Saga, an Elf People figure; hall-level only): 9 of 14 Electronics setup technicians are eligible to retire; no named successors are reported [S-006: SAG-1 T08; E-032/SAG-10]. (Personal retirement details of any individual are withheld at the person's request, C-13.) Saga knows of no handover programme and cannot see hall succession lists [S-007: ROUND-1 T55; E-041/SAG-19].
- FACT (Bram): no list of successors, no documented overlap [S-007: ROUND-1 T36,T56; E-064/BRA-12 | S-006: BRA-1 T05; E-057/BRA-05]; when a setup technician leaves, output slows and rejects rise for weeks (Group only) [S-008: ROUND-2 T07,T08,T09,T11; E-112/BRA-14].
- CUSTOMER OPINION (Halvard): drift is learned by sound and feel, passed on only by standing beside the station for seasons [S-006: HAL-1 T08,T19; E-007/HAL-07 | S-008: ROUND-2 T35; E-181/HAL-41].
- **Distinct customers: 3 direct** (Halvard, Saga, Bram); 0 seasonal elves; solo-supported 3. Context: Santa (test = a newcomer does it as the old hand did, the old hand confirms [S-006: SAN-1 T04; E-088/SAN-03]); Eira (veteran declaring a successor ready is an individual assessment [S-009: ROUND-3 T03,T30; E-125/EIR-15]); Mira (taught a fold that held once [S-006: MIR-1 T06,T07; E-049/MIR-06]).
- **Grade:** 9 of 14 and no named successor = Two people; sound/feel = Repeated (Halvard); slowdown = Group only; which stations worry most = Group only for Glowbot, and Halvard alone named the soldering stations [S-020: HAL-2 T02; E-137/HAL-31]. Eligibility is a planning window, not a departure date.

### T11. System know-how such as LISTA sits with one or two people (P-15; outcome C)

- FACT (organiser docs): two people fully understand LISTA; Henrik Dahl retires in March [S-001: brief §2; S-002: company §5]. FACT (Pip, alone): knows of no handover plan [S-006: PIP-1 T06; E-071/PIP-06]; the season freeze blocks starting one [S-007: ROUND-1 T26; E-210/PIP-21]; no inventory of other single-person dependencies [S-008: ROUND-2 T22,T24,T25; E-118/PIP-12].
- **Distinct customers: 1 direct** (Pip). Grade: existence = Organisers' document; no plan = Once, alone (the group-round question carried the missing plan). Out of seasonal onboarding scope on the KB's own reading [S-024: problems.md P-15].

### T12. Nobody asked could name an owner of onboarding outside the production halls (P-13; outcome A, scope)

- FACT (organiser doc): ~3,600 of ~9,500 seasonal elves work outside the halls (arithmetic on brief §3, see section 4). FACT (Saga, Greta, both group-only): same classroom course; no named owner or training step after it [S-008: ROUND-2 T54; E-104/SAG-25 | S-008: ROUND-2 T47,T48; E-135/GRE-01]; Greta has nothing written or measured [S-008: ROUND-2 T47; E-197/GRE-02].
- **Distinct customers: 2 direct** (Saga, Greta), both Group only, and Saga's answer came from a question that carried Greta's. Grade: **Group only**. Cost: UNKNOWN. Heads of the Letters Office and Family Relations were not interviewed.

## 3. Notable quotes (as recorded in the KB; verify against transcripts before external use)

| Quote | Who | Label | Source |
|---|---|---|---|
| "Every October I get strangers, and my best people turn into teachers." | Workshops (Bram) | CUSTOMER OPINION | [S-001: brief §3] [S-006: MIX-1 T06; E-203/BRA-28] |
| "Mostly nobody, if I'm honest" (who checks a card) | Halvard | CUSTOMER OPINION | [S-008: ROUND-2 T32,T50; E-095/HAL-24] |
| "It works because I'm standing there." | Halvard | CUSTOMER OPINION | [S-006: HAL-1 T03,T18; E-002/HAL-02] |
| "Only if I tell them" (does a new hall learn she has worked before) | Mira | FACT (observation) | [S-013: MIR-5 T01; E-240/MIR-28] |
| "Nobody had arranged that" (peer translation) | Mira | FACT (observation) | [S-013: MIR-5 T04; E-243/MIR-31] |
| "I can't show you a record that proves it" (teaching and overtime) | Bram | CUSTOMER OPINION | [S-006: BRA-1 T03; E-202/BRA-27] |
| "a link between the two is a claim, not something Finance has checked" | Edwin (group only) | FACT (admitted gap) | [S-009: ROUND-3 T25; E-132/EDW-02] |
| "A document existing wouldn't convince me." | Santa | Sponsor criterion | [S-006: SAN-1 T04; E-088/SAN-03] |
| "Help elves learn. Don't count them." | Eira | CUSTOMER OPINION | [S-001: brief §4] |
| "I don't see the floor once the elves are on it" | Saga | FACT (admitted gap) | [S-007: ROUND-1 T60; E-200/SAG-41] |

## 4. Who is affected and how many

Rule applied: only organiser-document numbers are used to size groups. Stakeholder-reported figures are listed separately and must not be used as sizing.

| Group | Number | Source | Status |
|---|---|---|---|
| Seasonal elves, Season 2025 | ~9,500 | [S-001: brief §3, §5; S-002: company §2] | Not disputed |
| New to NPE / returning | ~40% / ~60% (Santa: about 4,000 / about 5,500) | [S-001: brief §1, §5] | Not disputed as a count. Qualified: returning is not familiar with the hall; ElfHR treats returners as new hires [S-006: SAG-1 T01,T02; E-023/SAG-01]. 4,000/5,500 equals 42%/58% of 9,500 (our arithmetic, S-022) |
| In the six halls | ~5,900 | [S-001: brief §3] | Not disputed; split per hall UNKNOWN |
| Depot and 7 hubs / Letters Office / Family Relations / other | ~1,400 / ~1,100 / ~800 / ~300 | [S-001: brief §3] | Not disputed. ~3,600 outside the halls is our arithmetic (9,500 less 5,900), not a stakeholder figure |
| Permanent elves | ~14,000 | [S-001: brief §5] | Not disputed. Number of veterans who teach: UNKNOWN, no organiser figure |
| New again next year | about four in ten | [S-001: brief §2] | Forecast |
| Hall overtime, 1 to 15 December | 410,000 hours | [S-001: brief §5] | **Disputed as a cause measure**: covers every cause; nobody can split out coaching [S-006: BRA-1 T03; E-202/BRA-27 | S-009: ROUND-3 T25; E-132/EDW-02 | S-012: SAG-5 T05,T06; E-231/SAG-45] |
| Hall incidents reported last season | ~190 | [S-001: brief §5] | Reported only; near misses not logged [S-008: ROUND-2 T32,T50; E-095/HAL-24] |
| Onboarding completion | 98% | [S-001: brief §5] | **Qualified by its owner**: counts attendance of all three days, not readiness [S-006: SAG-1 T03,T09; E-025/SAG-03]; sits awkwardly with ~900 one-day starters (AI INTERPRETATION) |
| "Prepared well" | 38% | [S-001: brief §1, §5] | **Qualified**: finishers who answered only; response rate UNKNOWN; never split by returner status or hall [S-006: SAG-1 T03; E-026/SAG-04 | S-020: SAG-2 T02; E-141/SAG-30] |
| Wiki pages in The Hollow | ~9,000 | [S-001: brief §3, §5] | Not disputed; which are current is unknown [S-002: company §5] |
| People who fully understand LISTA | 2 (one retires in March) | [S-001: brief §2; S-002: company §5] | Not disputed |
| Weekly season report effort | 2 people, ~2 days a week | [S-002: company §5] | Not disputed |

**Stakeholder-reported figures (not organiser documents; quote with attribution and grade).** About 900 late starters (Saga; Repeated). About 45% of returners to the same hall (Saga; Two people with Bram's rough "half elsewhere"). About 14% left in three weeks and a third phoned (Saga; Once, alone). About 58% of incidents in first three weeks in the hall (Saga; Once, alone, unchecked). Two thirds of returner incidents in a new hall (Saga; Once, alone, not reproducible). About 30% first language neither English nor German (Saga; Repeated, proxy). A teaching veteran ~30% less output (Bram; Repeated, Estimate; not the same 30% as Saga's). About 1,100 question marks, ~25 questions ≈ 70% (Halvard; Repeated). 9 of 14 Electronics technicians retire-eligible and ~1,900 permanent elves ~14% (Halvard, Saga; Two people / Once, alone). 61% of pages unedited, ~1,400 ownerless (Pip; Once, alone). About two weeks to work alone (Halvard, Bram; Once, alone). Full list with limitations: [S-022: numbers.md].

AI INTERPRETATION by theme, where the burden falls: T1, T2, T3, T6, T7 on the ~4,000 new and ~5,500 returning elves (for T2, only the returners who land outside their hall); T3, T4, T5, T10 on veterans in the six halls (headcount UNKNOWN); T8 on first-weeks elves in the halls; T12 on ~3,600 elves with no named onboarding owner.

## 5. Contradictions and disagreements (surfaced, not smoothed)

### 5a. Between stakeholders

| # | Between | Account A | Account B | Status |
|---|---|---|---|---|
| 1 | Elf People vs Workshops on the classroom | Saga: three days hold what everyone needs, five would make elves ready [S-006: SAG-1 T10; E-035/SAG-13 | S-007: ROUND-1 T60; E-200/SAG-41] | Bram: needs station-runners, not slide-watchers [S-006: MIX-1 T06; E-203/BRA-28]; Mira: only the safety video is worth repeating [S-008: ROUND-2 T45; E-109/MIR-13] | Open. Saga herself says she cannot see the floor [S-007: ROUND-1 T60; E-200/SAG-41]; no trial of 5 days |
| 2 | Elf People vs Workshops on placement | Saga: ElfHR assigns by start date and availability; halls know their veterans better than her records [S-006: SAG-1 T01,T02; E-023/SAG-01 | S-007: ROUND-1 T04,T05,T08; E-036/SAG-14] | Bram: roster is ElfHR's call, half his returners land elsewhere, no say [S-006: MIX-1 T07; E-204/BRA-29] | Open. Each names the other; nobody can name who can change the rule [S-013: SAG-6 T03,T04; E-253/SAG-48 | S-007: ROUND-1 T33; E-075/PIP-10] |
| 3 | IT vs the floor | Brief quote: "It's all in The Hollow. Nobody looks." (IT) [S-001: brief §3] | Halvard, Mira: no screens, phones in lockers [S-006: HAL-1 T02,T11,T20; E-010/HAL-10 | S-006: MIR-1 T03; E-046/MIR-03]. Pip later reads low views differently [S-006: PIP-1 T01,T04; E-069/PIP-04] | Partly resolved by Pip |
| 4 | Workshops vs Quality vs Santa vs COO on card ownership | Bram: hall leads and setup staff (group) [S-007: ROUND-1 T13,T35; E-063/BRA-11]; alone, cannot say [S-020: BRA-3 T01; E-155/BRA-20] | Tove: not Quality's [S-009: ROUND-3 T06,T07; E-129/TOV-02]; Santa: Bram's to say [S-012: SAN-3 T02,T03; E-234/SAN-13]; Mrs. Claus: after the Night [S-009: ROUND-3 T28; E-193/MRS-02]; Pip: IT could host, a hall role owns accuracy [S-011: PIP-6 T01; E-254/PIP-29] | Open; nobody holds it |
| 5 | Workshops vs the floor on revision notice | Bram: leads and setup staff clear changes and tell the incoming shift [S-006: BRA-1 T02,T04; E-056/BRA-04] | Halvard: could not verify what nights get [S-007: ROUND-1 T18; E-021/HAL-21]; learns of a revision when the board turns up [S-020: HAL-3 T02; E-154/HAL-35]; Bram himself can point to no notice step [S-008: ROUND-2 T36,T43,T49,T53; E-113/BRA-15] | Open; no night-shift lead reachable |
| 6 | Sponsor and Workshops vs the Council on judging readiness | Santa: the expert confirms [S-006: SAN-1 T04; E-088/SAN-03]; Bram: a lead's observation of safe performance [S-006: BRA-1 T05; E-057/BRA-05] | Eira: a lead deciding elf by elf, or a veteran declaring a successor ready, is an individual assessment [S-009: ROUND-3 T03,T30; E-125/EIR-15 | S-020: EIR-3 T01; E-156/EIR-19]; Halvard uncomfortable if it is written where the hall reads it [S-009: ROUND-3 T19; E-099/HAL-28] | **Direct conflict** with the target's measurement requirement; Eira's milestone design was Not accepted |
| 7 | Workshops vs the Council on hall measures | Bram: counts by hall, never by elf, and no "number held against a hall" [S-020: BRA-4 T03; E-163/BRA-24 | S-009: ROUND-3 T10,T11; E-115/BRA-17] | Eira: hall figures discussable, but a hall figure can become a target; who sees two halls side by side is undecided [S-020: EIR-3 T01; E-156/EIR-19 | S-013: EIR-7 T01; E-244/EIR-30] | Compatible on elf-level, open on audience |
| 8 | Workshops vs Elf People vs Council on veterans' time | Bram: Jan to Aug only, never Oct to Dec [S-020: BRA-4 T03; E-163/BRA-24]; Halvard: teaches if it is "a line on someone's roster" [S-012: HAL-5 T03,T04; E-238/HAL-48] | Eira: rostered teaching touches how veterans' work is measured, needs consultation [S-006: EIR-1 T04; E-079/EIR-04 | S-007: ROUND-1 T27,T28,T29; E-083/EIR-08]; Saga wants to know who pays [S-020: SAG-4 T01; E-167/SAG-35] | Open |
| 9 | Workshops vs Finance vs Elf People on cost of teaching | Bram: teaching shows up as December overtime [S-006: BRA-1 T03; E-202/BRA-27] | Edwin: "a claim" [S-009: ROUND-3 T25; E-132/EDW-02]; Saga: has never seen the hours split [S-012: SAG-5 T05,T06; E-231/SAG-45] | Unresolved; no data held by anyone asked |
| 10 | Elf People vs the Council on the extract | Saga: extract approved for team-level analysis [S-006: SAG-1 T02,T05,T09; E-199/SAG-40] | Eira first could not say which datasets carry which approval [S-006: EIR-1 T05; E-213/EIR-26], later said the same as Saga [S-010: EIR-5 T04; E-217/EIR-27]; text unseen | Plausibly consistent; approval text UNKNOWN |
| 11 | IT vs the Council on logs | Pip wants logs in case something goes wrong [S-020: PIP-2 T02; E-149/PIP-16] | Eira refuses any log that lets anyone count who read what [S-020: EIR-2 T02; E-151/EIR-18] | Open; she would take a minimal technical log to the Council |
| 12 | IT vs Data Protection on reach | Pip: anything outside the network needs Helga's written approval [S-020: PIP-3 T01; E-173/PIP-17] | Helga: her remit is family data; she would decide once she has seen what goes out [S-008: ROUND-2 T42; E-133/HEL-01 | S-020: HELGA-1 T01; E-175/HEL-02] | Open |
| 13 | Council vs elves-in-the-corridor | Saga, Mira, Halvard see repeating, translation and teaching load as real | Eira: no formal complaint on teaching load, translation, classroom [S-007: ROUND-1 T27,T28,T29; E-083/EIR-08 | S-008: ROUND-2 T26,T27,T30; E-121/EIR-11 | S-008: ROUND-2 T29; E-191/EIR-25] | Not a contradiction of fact; shows the Council is not the channel elves use (AI INTERPRETATION) |

### 5b. Within a person

| Person | Conflict | Rows |
|---|---|---|
| Halvard | Card changes: three accounts (old card stayed up, reprint a week or more / new card up in less than weeks, old one binned / an earlier change, someone else laminated) | [S-006: HAL-1 T03,T18; E-002/HAL-02 | S-020: HAL-3 T01; E-153/HAL-34 | S-020: HAL-3 T02; E-154/HAL-35 | S-013: HAL-6 T01,T02; E-247/HAL-49] |
| Halvard | Can a card carry a revision lookup? Yes if kept honest / never / yes for "which is which", no for what it means | [S-006: HAL-1 T23; E-015/HAL-15 | S-008: ROUND-2 T31,T56; E-094/HAL-23 | S-020: HAL-4 T02; E-159/HAL-37 | S-012: HAL-5 T02; E-237/HAL-47] |
| Halvard | Worst-hit stations: Glowbot first (group, after Bram) vs soldering (alone) vs Glowbot next day unprompted. Blame as the reason nobody owns cards: group only, absent alone | [S-009: ROUND-3 T18,T20; E-098/HAL-27 | S-020: HAL-2 T02; E-137/HAL-31 | S-020: HAL-3 T02; E-154/HAL-35 | S-009: ROUND-3 T29; E-100/HAL-29 | S-020: HAL-3 T01; E-153/HAL-34] |
| Mira | How the roster reaches her: email (after an option list) vs does not remember vs "Mostly through the roster PDF" | [S-020: MIR-2 T02; E-144/MIR-17 | S-020: MIR-3 T01; E-152/MIR-18 | S-013: MIR-5 T02; E-241/MIR-29] |
| Mira | Telling the hall about her seasons: did not mention it / had to keep saying it / "Only if I tell them" | [S-008: ROUND-2 T02; E-184/MIR-22 | S-009: ROUND-3 T21; E-110/MIR-14 | S-013: MIR-5 T01; E-240/MIR-28] |
| Saga | Wants five days, and is wary of adding to the classroom without removing something | [S-006: SAG-1 T10; E-035/SAG-13 | S-007: ROUND-1 T60; E-200/SAG-41 | S-020: SAG-4 T01; E-167/SAG-35] |
| Saga | Whether the team may use the extract: yes alone / could not say in a group / could not say whether outsiders may | [S-006: SAG-1 T02,T05,T09; E-199/SAG-40 | S-009: ROUND-3 T12,T23; E-106/SAG-27 | S-012: SAG-5 T01,T02,T03,T04; E-230/SAG-44] |
| Bram | Card owner: hall lead and setup staff (group) vs cannot say (alone). Months for veteran hours: Feb to Aug (question) vs Jan to Aug (alone). Roster shows "station or team" (group) vs hall or team and shift, no station (alone) | [S-007: ROUND-1 T13,T35; E-063/BRA-11 | S-020: BRA-3 T01; E-155/BRA-20 | S-009: ROUND-3 T10,T11; E-115/BRA-17 | S-020: BRA-4 T03; E-163/BRA-24 | S-008: ROUND-2 T06; E-188/BRA-26 | S-012: BRA-5 T04; E-228/BRA-33] |
| Santa | Wants to watch a transfer done, yet wants nobody "ranked or watched along the way"; was not asked how the two fit | [S-006: SAN-1 T04; E-088/SAN-03 | S-006: SAN-1 T03; E-198/SAN-11] |
| Eira | Refused a person-level join of HR rows and incidents, then said grouped incident review is allowed; different designs, not a reversal. First "no" to a stored station history, then conditions | [S-006: EIR-1 T05; E-213/EIR-26 | S-008: ROUND-2 T51; E-122/EIR-12 | S-010: EIR-5 T01; E-177/EIR-23 | S-010: EIR-5 T02; E-178/EIR-24] |

## 6. What Santa, Bram and Eira would accept or veto

None of them approved anything. Santa and Bram gave conditions; Eira's are her positions, not Council decisions (`EIR-04`, `EIR-20`). Santa approves spending over EUR 500,000, Bram controls veteran hours Jan to Aug ("my call as Chief Elf, with the hall leads"), Eira's Council must be consulted before anything changes how elves are measured or scheduled [S-002: company §6] [S-007: ROUND-1 T03; E-089/SAN-04 | S-012: BRA-5 T02,T03; E-227/BRA-32].

| | Santa (sponsor) | Bram (Workshops) | Eira (Council chair) |
|---|---|---|---|
| **Would accept as evidence** | Elves and veterans telling him it felt better "without anyone being ranked or watched" [S-006: SAN-1 T03; E-198/SAN-11]; one hall working next October, new elves without a veteran at their elbow, veterans making toys in December [S-006: SAN-1 T03; E-198/SAN-11]; a returner recognised on day 1, checked by asking a few returners [S-008: ROUND-2 T58,T59; E-127/SAN-08]; someone new doing the job as the old hand did, old hand confirming [S-006: SAN-1 T04; E-088/SAN-03 | S-008: ROUND-2 T57,T60; E-126/SAN-07]; honesty about what can and cannot be shown [S-020: SAN-2 T02; E-172/SAN-10] | Hall-level result for a second hall: veterans interrupted less in October, shadowing hours down, output and overtime no worse [S-020: BRA-4 T01; E-161/BRA-22]; a lead observing safe performance [S-006: BRA-1 T05; E-057/BRA-05]; "Show me the output I lose and what I get back" [S-012: BRA-5 T02,T03; E-227/BRA-32] | A written design the Council sees before the season; a design she expects the Council to read as helping elves learn, not counting them (her expectation of an unseen document) [S-020: EIR-4 T02; E-170/EIR-22]; aggregates at hall or team level with a rule for small groups [S-006: EIR-1 T02,T05,T06; E-077/EIR-02 | S-020: EIR-3 T01; E-156/EIR-19]; voluntary, nothing written down [S-013: EIR-7 T03; E-246/EIR-32] |
| **Would accept as a design element** | Plain-number cost and whose time it takes [S-013: SAN-4 T01; E-251/SAN-15]; asking old hands, not mining them [S-008: ROUND-2 T57,T60; E-126/SAN-07] | Rostered teaching time if costed "on paper" [S-007: ROUND-1 T12,T44; E-062/BRA-10]; a card-owner role with real roster hours outside October, years at stations, same-day authority to pull a card [S-020: BRA-4 T02; E-162/BRA-23]; Jan to Aug veteran hours, covered [S-020: BRA-4 T03; E-163/BRA-24] | Cards as "equipment, not elves" with a role owner and no identifying near-miss notes [S-009: ROUND-3 T02; E-124/EIR-14]; anonymous hall check-in [S-007: ROUND-1 T49,T54; E-085/EIR-10]; incident counts by hall and weeks since start with suppression [S-008: ROUND-2 T51; E-122/EIR-12]; optional phone page, no sign-in, nothing logged, same text on paper [S-020: EIR-2 T01; E-150/EIR-17] |
| **Would veto or refuse** | An elf hurt "so that someone can be useful a week sooner" [S-006: SAN-1 T03; E-198/SAN-11]; a card that "stopped being true" hurting someone [S-008: ROUND-2 T58,T59; E-127/SAN-08]; veterans treated as a source to be mined [S-020: SAN-2 T01; E-171/SAN-09]; a proposal that "costs us the Night" or does not respect the Works Council [S-007: ROUND-1 T03; E-089/SAN-04] | Live stations, slower lines or pulled veterans before the Night [S-006: BRA-1 T06; E-058/BRA-06]; veteran hours Oct to Dec [S-020: BRA-4 T03; E-163/BRA-24]; any count by elf [S-020: BRA-4 T03; E-163/BRA-24]; "one more number somebody holds against a hall" [S-009: ROUND-3 T10,T11; E-115/BRA-17]; hours on a promise [S-012: BRA-5 T02,T03; E-227/BRA-32]; a pilot that leaves a wrong card at a bench [S-020: BRA-4 T01; E-161/BRA-22]; administering a system [S-010: MIX-2 T06; E-220/BRA-30] | Named scores, linkable skill records, individual timing [S-006: EIR-1 T02,T05,T06; E-077/EIR-02]; elf-by-elf readiness feeding contracts, rehiring, pay, promotion [S-009: ROUND-3 T03,T30; E-125/EIR-15 | S-020: EIR-3 T02; E-157/EIR-20]; logs of who read what [S-020: EIR-2 T02; E-151/EIR-18]; joining HR rows to incidents per person [S-006: EIR-1 T05; E-213/EIR-26]; previous hall or "returning elf" shown to a lead by default [S-008: ROUND-2 T26,T27,T30; E-121/EIR-11 | S-009: ROUND-3 T01,T05; E-123/EIR-13]; kept names behind an "anonymous" card [S-013: EIR-7 T02; E-245/EIR-31]; consultation mid-season [S-006: EIR-1 T04; E-079/EIR-04] |
| **Will not say or set** | A figure, a ranking, a test, a bar for evidence [S-007: ROUND-1 T03; E-089/SAN-04 | S-007: ROUND-1 T01,T43; E-090/SAN-05 | S-012: SAN-3 T06,T07; E-235/SAN-14]; no budget offered | Who signs under EUR 50,000 [S-012: BRA-5 T01; E-226/BRA-31]; which veteran could confirm answers [S-020: BRA-4 T02; E-162/BRA-23]; which card owner [S-009: ROUND-3 T08,T09; E-114/BRA-16] | A minimum group size ("a decision for the Council as a body") [S-006: EIR-1 T02,T05; E-080/EIR-05]; a process or turnaround for a design reaching the Council [S-012: EIR-6 T01,T02; E-224/EIR-29] |

AI INTERPRETATION: the three would agree on hall-level counts, voluntary participation and a result Santa can observe in one hall. They would clash on any single readiness judgement (rows 6 and 7 above). The sponsor-side tests (Santa's confirmation by the expert, Bram's lead observation) must be redesigned to avoid per-elf judgement or taken to Eira as written designs.

## 7. What the evidence does NOT show

- **A baseline.** Time for a new elf to work alone: UNKNOWN — needs hall-level observation or a one-off request to Elf People and Workshops under a Council-approved design; only recalled "about two weeks" exists [S-006: HAL-1 T10,T16; E-009/HAL-09 | S-007: ROUND-1 T12,T44; E-062/BRA-10].
- **Any effect.** No row shows that any intervention (five days, cards, a returner day, successors) makes elves ready sooner; Saga has no trial [S-007: ROUND-1 T60; E-200/SAG-41].
- **Time elves actually lose to the course or generic content.** The earlier "up to 3 days x ~5,500 returners" was a theoretical bound, not data [S-024: problems.md P-02].
- **The cost of veterans' teaching and its link to overtime**: UNKNOWN — needs ElfHR overtime split by hall and permanent/seasonal (a new request to the Council) and Finance's rate [S-012: SAG-5 T05,T06; E-231/SAG-45 | S-009: ROUND-3 T25; E-132/EDW-02]. The 30% is one estimate.
- **Why elves leave and how many.** 14% is one review; the reasons come from a third reached by phone [S-006: SAG-1 T03; E-027/SAG-05]. Early leaving by hall, by late-start status, or by same-hall vs moved returners: UNKNOWN — needs the extract [S-007: ROUND-1 T40,T46,T50; E-039/SAG-17 | S-007: ROUND-1 T31,T38; E-037/SAG-15 | S-006: SAG-1 T02,T05,T09; E-199/SAG-40].
- **First-season elf voice.** No first-season elf, early leaver or recipient of translation was heard; the only elf is a fourth-season returner and a translator.
- **Hall leads, night shift, trainers, non-Electronics halls.** Five halls are known through Bram, Mira (Woodcraft, Assembly & Wrapping) and Saga. Night-shift handover is unverified [S-007: ROUND-1 T18; E-021/HAL-21].
- **Anything outside the halls** (~3,600 elves): UNKNOWN, no floor account [S-008: ROUND-2 T47; E-197/GRE-02 | S-008: ROUND-2 T54; E-104/SAG-25].
- **Near-miss rate, incident rate per hour, or page accuracy.** Not recorded [S-008: ROUND-2 T32,T50; E-095/HAL-24 | S-006: SAG-1 T05,T06; E-030/SAG-08 | S-006: PIP-1 T01,T03; E-066/PIP-01].
- **Successor risk.** Eligibility is not departure; no company-wide successor count; no time to train a successor [S-006: SAG-1 T08; E-032/SAG-10 | S-007: ROUND-1 T51; E-022/HAL-22].
- **Whether the Council would accept any specific design.** Only reactions to descriptions exist; text of the agreement uninspected [S-006: EIR-1 T02,T05; E-080/EIR-05].
- **Money.** No budget, no owner for spend under EUR 50,000, no rule for second-season cost [S-007: ROUND-1 T03; E-089/SAN-04 | S-012: SAN-3 T01,T04,T05; E-233/SAN-12 | S-012: BRA-5 T01; E-226/BRA-31 | S-012: PIP-4 T01; E-239/PIP-26].
- **The five datasets and Halvard's tally transcription** have not been received by the team [S-006: SAG-1 T09; E-033/SAG-11]; every dataset-based number is the owner's recollection.
- **Representativeness.** One season, one returner, one Electronics veteran. Six stakeholders were heard only in groups where a later speaker can echo an earlier one [S-016: README].
- **Whether LISTA belongs in this challenge.** No row ties it to seasonal onboarding [S-024: problems.md P-15].

## 8. Insights and recommendations (AI INTERPRETATION; for human decision at Gate A)

The sponsor declined to rank problems [S-007: ROUND-1 T01,T43; E-090/SAN-05]; the team must choose. This section ranks nothing; it shows where the evidence is strongest.

1. **Evidence-strength view.** T3 (bench guidance), T4 (ownership) and T9 (measurement) have the most distinct customers (5, 6, 6) and the most solo-supported rows. T2 has three solo-supported customers including the only elf. T1, T5, T6, T7, T8, T10 rest on 2 to 4 customers with at least one Estimate or Once-alone claim at the core. T11 and T12 should be scoped out or flagged.
2. **Outcome coverage.** Outcome A is described by many but never measured. Outcome B ("without taking more of veterans' December") rests on Bram's guess and has no cost data; the returner half rests on Saga, Bram and Mira. Outcome C has Halvard, Saga and Bram, no dates and no successor list.
3. **Measurement is a constraint-driven design problem, not a data-gathering one.** Any hypothesis (metric, baseline, target, timeframe, method) will have baseline UNKNOWN; the first hypothesis should state how the baseline will be taken, at hall or team level, in writing to the Council before October.
4. **Resolve the card-ownership gap with a named human, not a tool.** Santa, Tove, Mrs. Claus and Bram each could not or would not name an owner, and each pointed elsewhere. Mrs. Claus said she has room to look at it only after the Night and the retrospective [S-009: ROUND-3 T28; E-193/MRS-02].
5. **Ask Eira for the Council path now.** Neither she nor Saga could describe how a design reaches the Council or how long it takes [S-012: EIR-6 T01,T02; E-224/EIR-29 | S-012: SAG-5 T07; E-232/SAG-46]; this schedules everything else.
6. **Treat early quantities as hypotheses.** 900, 45%, 14%, 58%, 30% are each one person's figure; request the datasets (Saga's team could produce some counts [S-008: ROUND-2 T15,T16,T18; E-102/SAG-23]) before quoting them as baselines.
7. **Hear the missing voices before Gate B if the chat allows**: first-season elves, hall leads, night-shift leads, trainers. The host's answers on who is reachable conflict [S-008: ROUND-2 T41; E-136/HST-03 | S-020: HOST-2 T01; E-176/HST-04]; at least ask in the live chat.
8. **ASSUMPTION (to log):** that "returner familiar with the hall" is the right proxy for "can work from day 1". Brief §9 asks for returners to be productive from day 1, but Bram says a same-hall returner can still need supervision after a change to a board or guard [S-006: BRA-1 T01,T04; E-054/BRA-02 | S-020: MIR-2 T02; E-144/MIR-17].

## Appendix A. Counting method and row lists

Computed from `evidence/finding-id-map.csv` (260 rows; columns E-ID, KB finding ID, Stakeholder, Session, Turns, S-ID, Topic, Signal). For each P-nn, finding keys cited in the sections "What happens today", "What it costs", "How strong the evidence is" and "Disputed, withdrawn or unknown" of S-024 were mapped to stakeholders; keys in "What any fix would have to respect" supplied context only. Host rows (`HST-*`) were dropped. Direct/context classification is mine, by reading the rows. Theme counts are the union of the constituent problems. The CSV's own "Topic" column is the KB's 14 topics, which do not map one-to-one to P-nn, so it was not used to define themes.

**T1 Course fit** (3 direct: Bram Tinselwood, Mira Tallow, Saga Mistel; context: Eira Lund, Halvard Pine)
- Bram Tinselwood: E-061 E-203
- Mira Tallow: E-044 E-048 E-109 E-207 E-209
- Saga Mistel: E-023 E-025 E-026 E-028 E-035 E-036 E-037 E-040 E-042 E-101 E-142 E-146 E-200 E-252
- context rows: Eira Lund: E-123 E-191; Halvard Pine: E-020

**T2 Returner placement and first shift** (3 direct: Bram Tinselwood, Mira Tallow, Saga Mistel; context: Eira Lund, Pip Kettleby)
- Bram Tinselwood: E-053 E-054 E-061 E-145 E-188 E-204 E-228
- Mira Tallow: E-044 E-047 E-052 E-108 E-110 E-143 E-144 E-152 E-184 E-186 E-207 E-208 E-240 E-241
- Saga Mistel: E-023 E-024 E-027 E-031 E-036 E-038 E-101 E-102 E-140 E-146 E-147 E-182 E-199 E-201 E-253
- context rows: Eira Lund: E-079 E-084 E-121 E-123 E-150 E-151 E-178 E-213 E-246; Pip Kettleby: E-075 E-148 E-149 E-189

**T3 Bench guidance** (5 direct: Bram Tinselwood, Halvard Pine, Mira Tallow, Pip Kettleby, Santa; context: Eira Lund)
- Bram Tinselwood: E-059 E-112 E-113
- Halvard Pine: E-001 E-003 E-004 E-005 E-006 E-007 E-010 E-012 E-014 E-015 E-016 E-019 E-094 E-096 E-138 E-139 E-158 E-159 E-160 E-237
- Mira Tallow: E-045 E-046 E-047 E-051 E-143 E-152 E-165
- Pip Kettleby: E-069 E-073 E-119
- Santa: E-087
- context rows: Eira Lund: E-151 E-169 E-213

**T4 Card/notice ownership** (6 direct: Bram Tinselwood, Halvard Pine, Mrs. Claus, Pip Kettleby, Santa, Tove Ambersmith; context: Eira Lund, Saga Mistel)
- Bram Tinselwood: E-056 E-063 E-113 E-114 E-155 E-162
- Halvard Pine: E-002 E-011 E-017 E-018 E-021 E-095 E-100 E-139 E-153 E-154 E-158 E-179 E-216 E-247
- Mrs. Claus: E-130 E-193
- Pip Kettleby: E-066 E-067 E-072 E-074 E-118 E-173 E-212 E-249
- Santa: E-234
- Tove Ambersmith: E-128 E-129 E-192
- context rows: Eira Lund: E-124 E-245; Saga Mistel: E-167

**T5 Teaching load** (4 direct: Bram Tinselwood, Edwin Ledgerwood, Halvard Pine, Saga Mistel; context: Eira Lund, Santa)
- Bram Tinselwood: E-055 E-062 E-064 E-112 E-163 E-202 E-203 E-226 E-227 E-229
- Edwin Ledgerwood: E-132
- Halvard Pine: E-008 E-020 E-138 E-180 E-238 E-248
- Saga Mistel: E-231
- context rows: Eira Lund: E-079 E-083; Santa: E-233

**T6 Language** (4 direct: Bram Tinselwood, Halvard Pine, Mira Tallow, Saga Mistel; context: Eira Lund)
- Bram Tinselwood: E-187
- Halvard Pine: E-010 E-180
- Mira Tallow: E-047 E-051 E-108 E-166 E-185 E-209 E-243
- Saga Mistel: E-028 E-029 E-102 E-103 E-168 E-183
- context rows: Eira Lund: E-078 E-121

**T7 Voice/early leaving** (3 direct: Mira Tallow, Saga Mistel, Santa; context: Eira Lund)
- Mira Tallow: E-044 E-047 E-108 E-242
- Saga Mistel: E-026 E-027 E-039 E-043 E-101 E-102 E-141
- Santa: E-091
- context rows: Eira Lund: E-076 E-082 E-083 E-085 E-121

**T8 Incident learning** (4 direct: Bram Tinselwood, Halvard Pine, Saga Mistel, Tove Ambersmith; context: Eira Lund)
- Bram Tinselwood: E-065 E-113
- Halvard Pine: E-011 E-095
- Saga Mistel: E-030 E-031 E-103 E-201
- Tove Ambersmith: E-128
- context rows: Eira Lund: E-080 E-122 E-124 E-213

**T9 Measurement** (6 direct: Bram Tinselwood, Halvard Pine, Juno Brightwater, Mira Tallow, Pip Kettleby, Saga Mistel; context: Eira Lund, Helga Vinter, Santa)
- Bram Tinselwood: E-054 E-062 E-112 E-161
- Halvard Pine: E-006 E-009 E-012 E-099 E-236
- Juno Brightwater: E-134 E-196
- Mira Tallow: E-047 E-050
- Pip Kettleby: E-068 E-117
- Saga Mistel: E-025 E-026 E-033 E-102 E-103 E-106 E-199 E-230 E-232
- context rows: Eira Lund: E-077 E-080 E-125 E-156 E-157 E-170 E-217 E-224 E-244; Helga Vinter: E-133; Santa: E-088 E-172 E-198 E-235

**T10 Retiring know-how** (3 direct: Bram Tinselwood, Halvard Pine, Saga Mistel; context: Eira Lund, Mira Tallow, Santa)
- Bram Tinselwood: E-057 E-060 E-063 E-064 E-112 E-114
- Halvard Pine: E-007 E-013 E-022 E-098 E-099 E-137 E-154 E-181
- Saga Mistel: E-023 E-032 E-041
- context rows: Eira Lund: E-081 E-125 E-177 E-178; Mira Tallow: E-049; Santa: E-088 E-126 E-171

**T11 LISTA** (1 direct: Pip Kettleby; context: none)
- Pip Kettleby: E-071 E-118 E-210 E-211

**T12 Outside halls** (2 direct: Greta Nordberg, Saga Mistel; context: none)
- Greta Nordberg: E-135 E-197
- Saga Mistel: E-040 E-104


## Appendix B. Source key

S-001 `organisers/brief.md`; S-002 `organisers/company.md`; S-006 `transcripts/before-round-1.md`; S-007 `round-1.md`; S-008 `round-2.md`; S-009 `round-3.md`; S-010 `11-december-afternoon.md`; S-011 `11-december-card-ownership-split.md`; S-012 `11-december-open-questions.md`; S-013 `11-december-open-questions-2.md`; S-016 `knowledge-base/README.md`; S-020 `knowledge-base/findings.csv` (also the cite for sessions with no transcript); S-021 `glossary.md`; S-022 `numbers.md`; S-024 `problems.md`; S-026..S-040 `knowledge-base/stakeholders/*` (S-036 not-yet-heard, S-038 Saga, S-039 Santa). All under `inputs/raw/`. Full table: `evidence/evidence-register.md`.
