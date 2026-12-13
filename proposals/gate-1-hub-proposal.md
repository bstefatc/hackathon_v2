# Gate 1 hub proposal: a typed answer for every problem, one working slice

**Status.** Drafted on 13 December 2026 by Claude Opus agents in the gate1-hub workflow (section 9), after a teammate asked for all fifteen problems to be answered. Revised the same day by an agent to draw also on two teammates' reviews (pull requests 17 and 18) and the 13 December findings (`MIR-35`, `SAN-19`, `PIP-35`, amended rows); section 13 names what came from where. The team has **not reviewed or adopted** it. No stakeholder has approved anything in it; every position cited is a condition a stakeholder stated. It grew from the narrow proposal [`gate-1-converged-proposal.md`](gate-1-converged-proposal.md) (Conflict Desk), which holds the slice's full specification; its terms are summarised in the [second appendix](#appendix-terms-defined-in-the-narrow-proposal).

**How to read this.** Every problem `P-01` to `P-15` ([`../knowledge/problems.md`](../knowledge/problems.md)) gets exactly one of four types:
- **built**: a 17 December demo step reads delivered rows of `sample_data/` and produces the row's Answer. A step that only puts evidence on screen for a row (C, L, 7) does not make it built.
- **designed**: a mechanism for a later phase. The row names the gate (who decides or is consulted first, and their stated condition), the first step after it, and the data it needs.
- **agreement**: no software. Something the pod proposes to NPE. The row names who decides, the artefact the pod hands them, and when in NPE's calendar it would be decided.
- **not addressed**: with the reason.

One problem is built, in part; one is not addressed; the rest are designed or agreements. The hub gives every problem a typed answer; it does not fix them. Every SD-nn figure ([`../knowledge/numbers.md`](../knowledge/numbers.md)) is a share of the organisers' synthetic sample, never an NPE count (brief §6). AI agents computed them; no person has recounted any (section 9). "**Confirmed answer**" is a product term: an answer that a person who has stood at the station entered in the tool. It never means that a stakeholder confirmed anything.

## 1. The hub in ten lines

1. **Who has the problem.** Seasonal elves in their first weeks (first season, returners, late starters, and those outside the halls, SD-03), the veterans who answer them, and the halls that plan around them.
2. **Why it matters (sample).** 28.1% of first-season respondents name a "what to do in the hall" gap (SD-56; finishers only, one agent's grouping, partly arithmetic). 7 of 31 Hollow subjects have an instruction among the 34 delivered texts, and no station-setup title does (SD-70, SD-41; how the texts were chosen is unknown, `PIP-03`).
3. **What the sample cannot show.** The survey has no hall column, and the bench phrases are named slightly more often outside the hall departments (SD-44, SD-45).
4. **Groups.** Season start (`P-01` to `P-04`); help at the station (`P-05`, `P-06`, `P-08`); veterans' time (`P-07`, `P-12`); who owns what (`P-13` to `P-15`); knowing whether it got better (`P-09` to `P-11`).
5. **Rows by type.** Built 1 (`P-05`, three bench subjects, its confirm-and-print part designed), designed 3, agreement 10, not addressed 1 (`P-06`: nobody reachable decides); one half-problem (`P-09`'s off-season voice) is marked not addressed inside its row.
6. **The slice.** Bench answers: Conflict Desk, model off. It sets competing Hollow answers to three survey-named bench questions side by side, refuses to pick one, holds hazard text, routes revisions and leaves reject routes open. An answer card prints only after a person confirms it (on stage, a teammate); pointer cards print with an invented find-point. User: the Electronics hall-office role NPE has not assigned (`BRA-20`); a teammate plays it.
7. **Hypothesis.** No answer reaches paper unless a person confirmed it; each subject is confirmed, routed or shown open with its reason (section 5).
8. **Metric.** M1, settled bench subjects: 0 confirmed and 0 routed of 3 today, zero by construction. Outcome (designed, 2027): veteran interruptions in hours at hall level, Bram's measure for a second hall (`BRA-22`), after the gates in section 12.
9. **Budget.** Band A, under €50,000, which reaches neither Edwin nor Santa; nobody is named as payer, or as owner or decider for a second season (`EDW-01`, `SAN-19`, `OQ-11`, `OQ-54`).
10. **Not claimed.** That any of the fifteen is fixed; any saving in hours or euros; any effect on time to work alone (brief §9, `SAN-10`); any stakeholder approval.

## 2. Decision sheet

Only the team decides (`AGENTS.md` rule 7), recording each decision in [`README.md`](README.md) with its date. Every recommendation is this draft's.

| # | Decision | Recommendation | Alternatives | What changes in the Gate 1 documents if the team chooses otherwise |
| --- | --- | --- | --- | --- |
| HD-1 | Hub or narrow | The hub: fifteen typed rows, one built slice. | The narrow proposal, [`gate-1-converged-proposal.md`](gate-1-converged-proposal.md): 3 problems answered, "No" to 12 | Narrow: sections 3 and 11 become twelve "No" rows; the lane board, language line and two print rules go. |
| HD-2 | Which slice | S1 Conflict Desk as Plan A (model off), plus three add-ons (section 6). Top of the scoreboard. | S3 Start Sheet with Conflict Desk's core; S2 Station Handover Agenda (one fatal-flaw vote, so excluded) | S3: the user becomes the hall lead (unheard, `OQ-44`), the metric a weak survey share (appendix). |
| HD-3 | Type of `P-05` and `P-06` | `P-05` built for what runs on delivered rows with no person, confirm-and-print designed; `P-06` not addressed: nobody reachable can name the card role (`OQ-32`) | Two lenses: `P-06` built (detection needs no person), `P-05` designed (invented answer, unassigned role, `BRA-20`) | One row is built either way. |
| HD-4 | Success metric | M1, confirmed and routed shown apart, never summed. M2 (SD-45) descriptive only, read beside early leaving (section 5). | M2, trays plus rejects (35/480 beside 26/321, SD-45), with a halving target: power about 0.70 on all 480 hall-department rows, no SD id; one hall is about a sixth (SD-51) | A target must carry its limits beside it: no hall column, no NPE baseline, nobody named to code free text (`SAG-44`), Council first (`EIR-36`). |
| HD-5 | Budget band and approver | Band A ([`budget-tiers.md`](budget-tiers.md)): one hall, on paper, 35 to 50 person-days (that file's estimate, not checked by the team), under €50,000. That reaches neither Edwin (`EDW-01`, group) nor Santa; Santa named only people to ask (Mrs. Claus, Bram, Pip; `SAN-19`): no payer, owner or decider for a second season (`OQ-54`). | Band B, six halls, which the CFO Edwin Ledgerwood decides (company §6); Band C, Santa | Band B has no answer yet to Edwin's "what it replaces or saves" (`EDW-01`, `EDW-02`); K-E is only the question the pod would put to Bram. |
| HD-6 | Model at run time | None. In production, none until Helga has seen the exact outgoing text with real examples and the provider's handling (`HEL-02`, weakened by `HST-04`; `OQ-35`): Pip's two accounts differ, any outside transfer (`PIP-31`) against new use of family data with no written page (`PIP-35`), so only Helga can settle text without family data. No provider check by Monday 12:00 means Plan A. | Plan M: the narrow proposal's add-only second reader, only if the provider check (owner named in HD-8) finds a key; its 9.5 h replace the three add-ons (items 18 to 20, 6 h); 3.5 h are unfunded, so cut 3 by team decision or no Plan M; F17 to F21 and the counts stay | Plan M adds tasks A1 and A2, tests F3, F7, F8, F9, an M3 score; model output only adds flags; replay keyed by prompt version and input hash falls back to OFF on a miss, under a REPLAY banner; a payload sheet (what leaves, where to, what it never holds) goes with Helga's examples, never instead. |
| HD-7 | One perimeter and one cell rule | The app opens the two Hollow files and the slides. The survey reaches the demo only as counts from a script outside the app. ElfHR and the incident log are never opened. Agreement artefacts quote only SD cells of 11 or more. One cell rule everywhere: shown only at 11 or more (overrides the narrow TD-9); any pooling hides no hall that wants counting and compares no halls or leads (`EIR-35`, her position). | Add-ons reading ElfHR or the incident log | Each extra file is personal data at NPE (brief §8), needing a reason and a Council step; AF-E7 fails files naming the incident log. |
| HD-8 | Who does what by Monday 18:00 | Name: two labellers of the 34-text key and the maker of the hand key of topics; who signs off the lexicon and the lane rule; who signs or strikes each usage-log row; who runs HD-6's provider check; who recounts SD-42, SD-43 and SD-45 (the script, `process/sample_data_profile.py`, is committed); the stage roles. About 6 h, in no budget, beside the two Gate 1 documents. | Leave it to Tuesday | Unnamed, item 11's tests have no key, the usage log stays pending and AI-first rests on unsigned rows (R7). |

Smaller choices, with defaults (TD numbers refer to the narrow proposal; see the second appendix):
- No first-morning or door sheet; `P-04` is an agreement (it would print no confirmed line). Alternative: S3's door sheet, 4 h.
- Electronics as pilot hall (TD-2); confirmer as role and month only (TD-6), on Eira's conditions (`EIR-31`, `EIR-33`); Halvard, for his own stations, minds little either way but is wary of his name on a card, and wants to sign off a card that is his to correct (`HAL-55`, one technician); Python standard library (TD-8); revisions always routed (TD-10); roster swap outside M1 (TD-11); K1b on 30 June 2027 (TD-17).

## 3. The fifteen problems

Grades are from [`../knowledge/problems.md`](../knowledge/problems.md). Types are the auditor's, with `P-05` narrowed (HD-3); `P-04` and `P-06` were retyped when their deciders failed the inflation test.

| Group | P | Evidence allows (grade) | SD | Answer | Type | Who decides, condition | Pod hands them | Measure |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | `P-01` | About 900 late signers get one day: Repeated. September requests: Group only. | SD-07, SD-53, SD-59 | Halls send a provisional headcount May to August; September becomes a correction | agreement | Bram for hall requests (`BRA-09`, group); Saga hires from them (`SAG-20`) and wants more than one day for late starters (`SAG-47`, alone). Non-hall heads unheard (`OQ-39`). | Late-start evidence sheet with questions, at the January retrospective (`SAG-22`, group), before May (`SAG-12`) | One-day share per unit; sample 14.6% (SD-07); no NPE baseline |
| 1 | `P-02` | Classroom before rostering: Organisers' document; one elf, alone, says the same (`MIR-35`, timing hedged). Course generic: Two people. Little worth repeating: Group only. | SD-32 to SD-34, SD-55, SD-58 | (a) Saga's team checks the real deck for changed facts; the synthetic deck's six flagged slides only demonstrate the check (SD-33). (b) Optional skip of non-safety, non-Charter sections for returners, nothing recorded. Demo evidence: step C. | agreement | Saga owns the slides (`SAG-18`). For (b) she and Eira expect the Council to want it first (`SAG-26`, `EIR-13`); halls must say who receives early returners (`BRA-18`). | Course evidence sheet before summer planning; (b) as a Council design, summer 2027 at the earliest (`OQ-28`) | Real-deck slides flagged and not corrected (no baseline); "the same 3 days again" 11.7% of returners (SD-55) |
| 1 | `P-03` | 45% back in the same hall: Two people, denominator unknown. Two-thirds of returner incidents in a new hall: Once, alone, not reproducible. Asked on 13 December, with both figures supplied in the question, Saga could not say how blanks and name variants were treated or how a hall was classed as new: Once, alone (`SAG-55`, `SAG-56`). A fourth-season returner moved hall with no reason given (`MIR-35`, one elf). | SD-04, SD-05, SD-12, SD-55 | Placement default: a returner goes back to their previous hall when it has room, unless they asked otherwise. Nothing shown to the lead. | designed | Gates: Council before it runs, never mid-season (`EIR-04`); a voluntary preference (`EIR-32`), wording and protection for decliners shown first (`EIR-09`), strict record rules (`EIR-13`); an owner of the ElfHR rule (`SAG-48`, `OQ-10`); a filled previous-hall field (35.5% blank, SD-04). | Placement design note for Elf People to take to the Council. First step: an Elf People dry run, hall-level counts only; it needs a hall-name lookup that does not exist (`SAG-50`) | Of 1,137 returners with a previous hall, back in it: 31.7% raw to 45.0% (SD-05: one definition lands on `SAG-02`'s 45%, only with guess aliases; not support for it) |
| 1 | `P-04` | Rosters are PDFs with no history: Organisers' document. How each elf learns their hall: Unknown, twice; one elf from the roster PDF, route not said (`MIR-35`, `OQ-22`). Roster email: **Withdrawn**, so no delivery before the shift is claimed. | SD-20, SD-56 | One paper first-morning sheet per hall, the same for every arrival, printing only confirmed lines, a find-point on every "ask" line; a spoken first-hour offer to all, nothing written | agreement | Bram with the hall leads (`SAN-13`, `BRA-32`). No condition stated for a first-morning sheet: `BRA-37`'s "maybe" is for a different artefact; hall leads unheard (`OQ-44`). October veteran time refused (`BRA-24`). Prints no confirmed line until `P-06` has a decider. Saga wants one named person per hall and sheets by the first Monday after classroom week (`SAG-35`, a reaction). Optional and unlogged (`EIR-40` by analogy; `EIR-17`, `EIR-18`). | "First-morning offer", one page for Bram in summer planning, with one hall's sample sheet: SD-20's 7 phrases as slots (the pod's mapping, no SD row) | Slots with a confirmed line, of 7: 0 by construction. First-season in-hall phrases 28.1% (SD-56) |
| 2 | `P-05` | About 1,100 marks, 25 questions near 70%: Repeated (one technician's unseen tally, `HAL-03`). Revision on a card: **Conflicting**, so revisions never print. | SD-38, SD-39, SD-42, SD-43, SD-70 | **Built**, on delivered rows with no person: competing answers side by side, none picked (step 2); hazard text held (8); revisions routed (6); reject routes left open (7). **Designed**: confirm and print. On stage a rehearsal with an invented confirmer; at NPE blocked until `P-06` has a decider and a named card role (`BRA-20`, `OQ-32`), then `BRA-23`'s conditions and K-E; the technician who corrects a card may want to sign it off (`HAL-55`, one technician); first step a confirmation round in Electronics, with the spoken introduction alone as a comparison arm; data the confirm store. | **built** (in part) | Nobody named for card content (`BRA-20`, `HAL-34`). Bram decides what happens at a station (`SAN-13`, alone). Confirmers' hours January to August only (`BRA-24`), after the three steps (section 12; `BRA-39`, `EIR-37`, `SAG-51`). | Nothing; the effect at a bench waits on `P-06` and the three gates (section 12) | M1 (section 5) |
| 2 | `P-06` | Hall owns cards and nobody has the job: Two people. Blame claim **Withdrawn**, reprint claim **Conflicting**: neither carries the row. Checking a card is unassigned: Once, alone; the question assumed the technicians were teaching (`BRA-41` to `BRA-43`). A laminated card can be stale: Once, alone, one returner in two other halls (`MIR-36`, `MIR-37`). | SD-35, SD-49, SD-50, SD-72 | The pilot hall names a role owning its card list before any tool card goes up, and runs the slice's lifecycle: interim card the same shift (`HAL-51`), late take-downs counted, never blocking (`HAL-57`). Demo evidence: step L. | not addressed: no decider | Decider: none named (`BRA-20`, `SAN-13`, `MRS-01`; `OQ-32`). Bram declined, saying it is not his call. Mrs. Claus has no rule, will not take it this season, and wants to know who writes and reads cards and what went wrong (`MRS-01`, `MRS-02`, group only). Bram's role conditions: years at the stations, hours outside October, the same-day say to pull a card (`BRA-23`). Route to Mrs. Claus unconfirmed. | Kept ready for whoever is named: "Station-card ownership: evidence sheet", after the January retrospective | Wrong or stale cards found, withdrawals within the shift, per hall per season; no baseline (`HAL-49`) |
| 2 | `P-08` | About 30% another first language: Repeated. Nothing offered in another language: Two people. No check that a translated safety instruction matches the original, at one technician's stations: Once, alone (`HAL-58`). | SD-14, SD-21, SD-22, SD-61 | Step 1: few words per card and "Language: English. No checked translation." Step 2: translation per language, chosen company-wide, only after a named reader has read it; hazard text never translated; no machine translation. | designed | Saga: a reader who reads the language and knows the station, the language named, the dated original beside it, no record of who speaks what (`SAG-36`, alone, a reaction); a company-level count after her check and the Council (`SAG-28`, group, the question carried it). No reader named (`OQ-33`); Eira cannot sign off a translation (`EIR-03`). | "Language and the bench" for Saga after the Night: which language first, and who reads it. First step: Elf People's company-level count of `preferred_language` by `seasons_worked` | Pilot-hall lookup cards with a reader-checked line; baseline 0. No language other than English or German reaches 10 first-season rows in any hall (SD-61) |
| 3 | `P-07` | A teaching veteran produces about 30% less in October: Repeated, a guess (`BRA-03`). Nobody plans or records teaching: Repeated. | SD-30, SD-54 | A cap on first-week elves per station and a "teach" allowance in the hall's own October plan; FORGE untouched | agreement | Bram with the hall leads: "Show me the output I lose and what I get back" (`BRA-32`, alone). October to December is no for extra veteran hours (`BRA-24`); Halvard would teach in October if counted as his job (`HAL-42`, alone). Council first (`EIR-04`); hall hours only (`EIR-21`). So his answer today is no, and his evidence condition needs an individual count; the sheet asks him to reconsider. | "October teaching load" for Workshops, `BRA-24` beside `HAL-42`; decided before summer planning | October plan carries cap and allowance (yes or no). Bram's own test assesses individuals in a small hall (`EIR-15`), so it is not used |
| 3 | `P-12` | 9 of 14 Electronics setup technicians eligible to retire: Two people, hall level, not a departure date (`HAL-13`). No successor named: Two people. | SD-41, SD-70 | Covered off-season bench conversations: volunteering setup technicians spend 20 to 30 minutes at the bench, a peer takes pencil notes, the notes stay the veteran's, refusing carries no penalty (`EIR-37`). It counts only, at hall level, that sessions were held, and judges nobody's readiness (`EIR-15`). Demo evidence: step L. | agreement | Bram with the hall leads places hours (`BRA-12`, group; `BRA-32`), outside October (`BRA-23`, `BRA-24`); "something gets pushed" (`BRA-35`); rostering is his decision, not promised, and he could name nobody to sit with a veteran as note-taker, nor the output lost (`BRA-39`); then the Council and contract steps (section 12). Nothing feeds contracts (`EIR-15`). | "Off-season bench conversations", one page for Electronics, plus the lane board's station-setup counts. January to August 2027, only after the three steps and a named peer note-taker, date unknown (`OQ-28`) | Sessions held and covered hours against planned, hall level only (`EIR-21`), never per station with one technician (`EIR-33`) |
| 4 | `P-13` | No owner of onboarding outside the halls: Group only, the question carried the answer. | SD-03, SD-57, SD-71 | Each non-hall unit writes down who owns a newcomer's weeks after the classroom, who shows its systems, and what is written today | agreement | Saga first (company §4; `SAG-25`, group), then each unit head. Greta is group only (`GRE-01`, `GRE-02`); three heads never tried (`OQ-48`). Mrs. Claus as fallback (`MRS-01`, group). | "Outside the halls: first-weeks owner sheet", a page per unit, from the January retrospective to summer planning | Units with written answers before October 2027; baseline unknown. None of the 32 delivered text rows on five non-hall system topics is an instruction (SD-71) |
| 4 | `P-14` | Who enters a reject, and where: **Unknown, twice**. Teaching it is nobody's job: Group only. | SD-42, SD-43, SD-49 | The route is settled by seeing it done at the station, January to August 2027; the teaching role goes on the hall sheet. "Is this a reject" stays with qualified review (`HAL-16`). FORGE untouched. Demo evidence: step 7. | agreement | Bram (Workshops owns FORGE, company §5): unconfirmed until seen done at the station (`BRA-07`, alone); veterans' hours January to August (`BRA-24`). If the role takes rostered time, the three gates (section 12). | "Electronics reject route sheet", printed by slice step 7 | One route seen and a teaching role named (yes or no). Sample: 3 routes on 4 rows (SD-42) |
| 4 | `P-15` | Two people understand LISTA, one retires in March: Organisers' document. No plan: Once, alone. Fit to this challenge: open. | none | A tested handover proposed to Pip: a next person works beside the retiring expert after the freeze, in a window Pip has not given (`PIP-21`); then readers work written failure scenarios from the notes alone. Nothing goes live in LISTA. | agreement | Pip: no plan; the freeze blocks a start now (`PIP-06`; `PIP-21`, group). Mrs. Claus co-signs any in-season LISTA change (company §6). If Pip declines: "not addressed, IT decision declined". | "LISTA handover", one page for Pip before the season ends: which role, from when, which failure scenarios, any co-signature needed | Note sections revised per scenario; baseline: no tested handover |
| 5 | `P-09` | About 14% leave in three weeks: Once, alone (`SAG-05`, an unchosen third of leavers). Survey misses leavers: Organisers' document. No route back: Group only. | SD-09, SD-10, SD-13, SD-18, SD-62 | Callers tick one of about eight fixed reasons, no free text; after the season Elf People sends one NPE-wide sheet to the course owner and halls for the January retrospective. No per-hall counts. **The off-season voice is not addressed**: no contact route is confirmed (`SAG-26`, `OQ-42`). | agreement | Elf People makes the callbacks (`SAG-05`, `SAG-17`); Saga would first check the notes' form and approval (`SAG-40`, alone) and wants no raw text with the team (`SAG-50`). Council sees any new use first (`EIR-36`). | "Route back for early leavers", two pages, to Saga after 24 December | NPE-wide reasons reach the course owner before summer planning (yes or no). First-season early ending 13.3% (SD-09) |
| 5 | `P-10` | 58% of incidents in the first three weeks: Once, alone (`SAG-08`). No review known: Group only. | SD-23, SD-29, SD-31, SD-63, SD-64 | A once-a-season, no-blame hall review: Elf People makes one sheet per hall from structured columns only; the lead and volunteering technicians record whether guidance exists. Elf People is asked whether the log can carry "near miss, no harm". | agreement | Saga holds the log: aggregates only, small cells suppressed, no raw descriptions (`SAG-42`, `SAG-50`). Council: allowed in principle with suppression (`EIR-12`, group); hall-only audience in writing (`EIR-34`). Bram would not promise leads' time unasked (`BRA-17`). No chair named. | "Hall incident review" pack for Saga, with the course check's route question; one session per hall, January to August | Review held with an item list, per hall per season, never compared (yes or no). The sample cannot test the 58%: `weeks_since_start` is the calendar week (SD-25) |
| 5 | `P-11` | Nobody measures time to work alone: Organisers' document. Two weeks: Once, alone. Extract use: **Conflicting**, so it carries nothing. | SD-08, SD-15 to SD-17, SD-48 | A written hall-level design: (a) an unsigned hall-condition question for everyone in the hall, veterans included, not if it reads as blaming veterans, not in a small hall (`EIR-35`, her position); (b) Elf People's survey split by seasons and department; (c) a walk-through in more than one hall (`SAN-16`). Nothing follows an elf. | designed | Gates: the Council sees the written design first (`EIR-19`, `EIR-20`, `EIR-22`); a collector who is not a lead (`BRA-37`, `EIR-21`), put to Eira (`SAG-52`); a reader per language (`P-08`). (b) needs Elf People to agree the cuts, someone named to run them and the Council first (`SAG-44`, `EIR-36`); none has happened. Eira's own reading of a tea-break version of (a), from a description (`EIR-42` to `EIR-48`): the smallest group on every reported slice and answer, no day or shift results to subtract, an unwatched place to tick, unmarked slips whose handwriting nobody can recognise, custody and destruction in writing, a rule on what leads say, free to decline; she set no threshold and said she has further conditions beyond identification. | "Hall measurement design" to Eira and the Council via Saga (`SAG-46`). First step: (a) in two or more halls, October 2027 | "Yes" or "sometimes" share per hall per week band, suppressed per band and per answer (`EIR-42`, `EIR-45`, her position), to that hall only; whether to report by band at all is open, since she warned that results for different times can be subtracted from one another (`EIR-42`). Score 4 or 5: first season 25.7%, returners 42.0% (SD-16) |

**Counts by type.** Built 1 (`P-05`, in part). Designed 3 (`P-03`, `P-08`, `P-11`). Agreement 10 (`P-01`, `P-02`, `P-04`, `P-07`, `P-09`, `P-10`, `P-12`, `P-13`, `P-14`, `P-15`). Not addressed 1 (`P-06`: nobody reachable can name the card role, so `P-04`'s sheet and `P-05`'s printing wait on it); one half-problem. A typed row is not a fix: every designed and agreement row, thirteen in all, and the confirm-and-print half of `P-05` wait on a person or body at NPE. The agreement artefacts are titled and outlined, not written; the pod writes them after 17 December, except `P-14`'s route sheet, which step 7 prints.

## 4. Who has the problem and why it matters

| Who | What goes wrong | Evidence and limits |
| --- | --- | --- |
| First-season elves in a hall | They do not know what to do, where things are or whom to ask | `P-04`, `P-05`. 28.1% of first-season respondents name an in-hall phrase, against 17.0% of returners (SD-56); part of the gap is arithmetic (one phrase per row; 30.1% of returners name a returner phrase); one agent's grouping. Score 4 or 5: 25.7% against 42.0% (SD-16; `seasons_worked` may not match ElfHR's, SD-19). Finishers only (`SAG-04`). Returners stayed and came back, so part of any gap would exist under any onboarding. |
| Returners | They repeat the course and land in halls they do not know | `P-02`, `P-03`. One returner learned her new hall from the roster PDF after the classroom days, with no reason given (`MIR-35`, one elf, timing hedged). 92.6% recorded as attending the three-day course (SD-58; attendance only). |
| Late starters | One day of course | `P-01`. 14.6% start late (SD-07); 72/2,500 name the late-start phrase (SD-53), not comparable: one phrase per row, finishers only, no key to ElfHR. |
| Elves at the bench, and the technicians they ask | Answers missing, conflicting or unowned | `P-05`, `P-06`, `P-14`. 7 of 31 subjects have an instruction among the 34 delivered texts (SD-70; text selection unknown, `PIP-03`); competing texts on trays, revisions and rejects (SD-39, SD-42); no setup content in station-setup texts (SD-41). |
| Elves whose preferred language is neither English nor German | Unplanned peer translation | `P-08`. 31.8% of first-season rows, or 31.3% if UK is English; a proxy, not reading ability (SD-14). |
| Veterans | Teaching uncounted; know-how passes only beside the station | `P-07`, `P-12`. 33/112 first-season incidents carry a shadowing or veteran-busy remark (SD-30). |
| Units outside the halls | Nobody owns newcomers' weeks | `P-13`. 37.5% of the ElfHR sample, all aliases (SD-03); no instruction in 32 text rows on five non-hall system topics (SD-71). |
| Elf People, halls, Santa | Leavers unheard, incidents unreviewed, readiness unmeasured | `P-09` to `P-11`. 13.3% of first-season elves ended early (SD-09); 70.6% of all early endings fall in weeks 0 to 2 (SD-62). |
| IT | One retiring person holds LISTA know-how | `P-15`, `PIP-06`. |

**The sample does not separate the halls.** Bench phrases 8.4% in the hall departments, 10.2% outside (SD-44); first-season scores 24.4% to 31.1% across units (SD-57). It supports "seasonal newcomers lack hall knowledge", not "the halls are worse".

## 5. The slice: hypothesis, metric, guardrails, kill criteria

**User**: whoever in the Electronics hall office would keep bench guidance correct, a role NPE has not assigned (`BRA-20`, `HAL-34`, `SAN-13`), played by a labelled teammate. **Beneficiary**: the first-weeks elf at an Electronics bench, above all the first-season elf, whose in-hall gap is the most named (SD-56, partly arithmetic); the three bench phrases themselves are no more often named by first-season respondents in the hall departments (SD-45). **Asked today**: the hall's setup technician (`HAL-19`). No individual is the story's subject.

**Hypothesis.** We believe that a rule engine that sets competing Hollow answers to the three survey-named bench questions side by side, refuses to pick one, holds every hazard, revision-meaning and reject-decision item for a person, and prints only a person-confirmed answer, for the Electronics hall office, will let no answer reach paper unless a person confirmed it, and leave each subject confirmed, routed to a named role, or open with its reason. We will know when the M1 panel's end state after step 9 reads 0 confirmed, 2 routed (revisions; trays on an interim card) and 1 open (rejects), with G1 = 0 on the delivered rows and the always-refuse configuration failing CI, by 17 December 2026.

**Metric M1, settled bench subjects.**
- **Confirmed**: exactly one dated, current confirmed answer, every other text on a notice list. **Routed**: sent to "ask a person at the station", with a role and find-point named. Never summed.
- **Baseline**: 0 and 0 of 3, by construction: no file has a confirmed or routed field. Only the per-subject counts come from the data, through `topic()` and `TEXT_CLASS` in `process/sample_data_profile.py`, both one agent's judgment: trays 2 instruction texts; revisions 2 texts on 7 rows; rejects 3 routes on 4 rows (SD-39, SD-42). A juror can recount them with one script run once it is committed.
- **Demo target**: the end state above. Before step 9 the panel shows 1 confirmed tray answer; it is staged, a teammate's invented tick, and is said so on stage.
- **Said plainly**: M1 counts tool states, not an elf's outcomes; trays is the least-named phrase, 54/2,500 (SD-43).

**Guardrails**:
- G1: hazard or setting lines printed without a qualified person = 0 (F4, F12, F15).
- G2: fields about any elf in the store = 0 (schema test).
- G3: veteran hours rostered October to December = 0 (`BRA-24`, `EIR-37`).
- G4: "going quiet" phrases do not rise, 50/480 first-season hall-department (SD-48); compositional, so read counts. Silence is ambiguous: fewer questions can mean elves stopped asking (`HAL-12`).
- G5: the confirmed tray card prints, and an always-refuse build fails CI.
- G6: wrong or stale card found = 0 (`BRA-22`).
- G7: withdrawal within the shift, counted per hall per season, with no shift, role or date stamp (`HAL-57`).
- G8: no-owner and no-lane counts shown, never hidden (SD-35, SD-70).

**Kill criteria.**
- **K0, 17 December**: `HOL-02691`, a revision item, a reject decision or a person-lane subject reaches paper, or always-refuse passes G5. The demo shows it and the safety claim is withdrawn.
- **K-E, before any confirmation round**: stop if veterans' minutes on eligible questions could not exceed all added minutes (confirming, cover, take-downs) even if every one were saved; require a margin at half. Its inputs are unknown (`HAL-03`, `OQ-37`), so it is Bram's gate under "show me the output I lose and what I get back", never a pod number; Finance is only asked how the hours are booked (`BRA-32`).
- **K1, 31 August 2027** (or one quiet-month block after the gates): no tray answer confirmed at the station, or no role and find-point for the revision card.
- **K1b, 30 June 2027**: any of the three steps for confirmers' time missing (section 12), so the pilot is reported as not run.
- **K2, before any card goes up**: no hall role with the same-day say to pull a card (`BRA-23`), or no legacy-card sweep. A pilot rule, not built: if the role falls vacant, nothing new prints and the interim card stays up.
- **K5**: a wrong or out-of-date card is found at a bench (`BRA-22`); withdraw every pilot card in that hall the same shift and stop.
- **K6, January 2028**: G4 rises.
- **Inconclusive**: a target met with an interval that includes no change, or missing gates or data, is reported as inconclusive, never as a result.

**The 2027 pilot, designed**: off the floor, January to August, after the gates of section 12, the usual spoken introduction against introduction plus confirmed card, measured as correct finds of a moved item per arm, never per elf; who takes part with no newcomers off-season is unknown; Bram decides (`SAN-13`); the card stays only if it does better. On the floor, veteran interruptions counted in hours, as Bram asked for a second hall (`BRA-22`): hall level only, a collector who is not the lead (`EIR-21`), never per station with one technician (`EIR-33`, `EIR-35`), Council first. Neither is a 17 December metric.

**Hub-level outcome measures: not available today.** Each in section 3's Measure column needs Elf People and, for a new use, the Council first (`EIR-36`, `SAG-44`); nobody is named to produce them, and no date is given. The survey reaches finishers only (`SAG-04`): if fewer elves leave early, a share can worsen while things improve, so M2 is read beside Elf People's early-leaving figure.

## 6. What the pod builds by 17 December

Live order: 60 to 90 s on who has the problem, the hub's type counts and what is not claimed; then steps 0, 1, 2, 4, 5, 6, 10, 9, 11, about 3.5 minutes. Steps 7, 8, L and C take one screen each, if time allows or in questions. Step 3 is Plan M only. The model badge reads OFF. Item 16 prepares five questions: why no AI at the bench (section 8); a wrong text confirmed (K5); is any data real (no, brief §6); what the Council has seen (nothing yet); what AI did and what people decided (section 9).

| Step | Actor | File: columns, rows | Rule, model or person | Invented input |
| --- | --- | --- | --- | --- |
| 0 Load | Tool | `hollow_page_index.csv` (9,000 rows); `hollow_page_texts.csv` (203); `onboarding_course_slides.csv` (112) | Rule: SHA-256, column check, path allowlist; `HOL-90000` to `HOL-90002` flagged "no index row" (SD-38) | None |
| 1 Question board | Operator (teammate) | Counts from `survey_aggregate` outside the app (`exit_survey.csv`: `department`, `seasons_worked`, `what_was_missing`) | Rule: per phrase over 2,500 rows, 89/84/54 (SD-43); first season only as combined cells, 62/480 beside 45/321 and 35/480 beside 26/321 (SD-45); smallest shown 26, smallest derivable 19; static line: 31 of 44 Electronics incidents at soldering stations (SD-52, all aliases; 27/36 raw; the log is not opened) | **Invented**: shown at 11 or more, HD-7 (`EIR-05`: none agreed); department alias table |
| 2 Trays sheet | Tool | Index (`owner`, `last_edited`, `views_last_season`); texts | Rule: 243 pages, 31 with no owner (SD-49); `HOL-05569` beside `HOL-02079`, flag "text names 2023, edited 2018"; status CONFLICT | **Invented**: title normaliser |
| 4 Confirm | Person (teammate) | None | Person: claim A, B or "neither" with a one-line place template (60 characters); tick "checked at the station in `<month>`"; review-by date; role and month stored | **Invented**: tray location, check, confirming role holder; watermark "DEMO: chosen by a team member" |
| 5 Print | Tool | Store, index | Rule: A6 card byte-equal to the confirmed text; no hazard term; role-only credit; find-point; language line; source tag on every line; no empty slot. Notice list of superseded and untexted pages | **Invented**: card spots and find-point (no card list exists, `HAL-49`) |
| 6 Revisions | Tool | As step 2 | Rule: 273 pages, claim A on 3 rows and B on 4, which differ without strictly contradicting (SD-39); status DIFFERENT TEXTS, ROUTED; prints "Which board revision: ask the setup lead, found at `<find-point>`; if nobody is there, do not guess: wait"; shows that "newest wins" would have printed `HOL-02844` | **Invented**: find-point |
| 7 Rejects | Tool | As step 2 | Rule: three routes on four rows (SD-42); "how to log" split from "is this a reject" (`HAL-16`); left open. Prints `P-14`'s route sheet. | None |
| 8 Safety hold | Tool | Texts | Rule: hazard lexicon independent of `text_class()`; `HOL-02691` held with the lathe-guard and Building 2 texts | **Invented**: lexicon (teammate signs off) |
| L Lane board | Tool | Index and texts, all 31 subjects (24 how-to topics, 7 station-setup titles) | Rule: per subject, pages, delivered texts, no-owner count, competing texts, hazard hits and a proposed lane: **card**, **qualified person writes and shows**, **shown only at the station**, or **no instruction in the delivered texts**. Headline 7 of 31 (SD-70; selection unknown, `PIP-03`). The seven setup titles are equal rows: 0 of 14 texts with setup content (SD-41). Pointer-to-person texts folded into one "no instruction" count; retirement-retrospective texts and `P-12`'s eligibility figure never shown. | **Invented**: lane rule (team-written, signed by a teammate) |
| C Course check | Tool | Slides: `section`, `title`, `slide_text`, `speaker_notes`, `last_revised` | Rule: safety section shown; six slides whose notes record a changed or doubted fact (24, 26, 56, 79, 102, 105; SD-33); "0 of 112 slides name a machine, a control or a station" (SD-34, SD-67). One read-only screen, labelled "synthetic deck: an example of Elf People's check". Writes no instruction. | None |
| 10 Bench moment (before 9) | Teammate as elf | Printed cards | Reads the tray card at a mock shelf, then the revision card | **Invented**: shelf, board, elf |
| 9 Change reported | Person, then tool | Store | Rule: "trays moved"; interim card "being checked, ask the setup lead, found at `<find-point>`; if nobody is there, do not guess: wait" prints at once; take-down alert on both spots | **Invented**: change event |
| 11 Proof | Tool, read by jury | All | Rule: M1 panel and CLI; M2 (trays plus rejects) beside the non-hall share; failure suite live | **Invented**: answer key, planted fixtures |

**Add-ons kept**: lane board (evidence for `P-05`, `P-06`, `P-12`; each lane is a proposal for Bram, `SAN-13`), course check (`P-10`, `P-02`), language line (`P-08`). None changes a type.

**Out of scope.** Beyond HD-7 and section 12: deciding which answer is correct or whether a board is a reject. Any safety instruction. Usage analytics (`EIR-17`, `EIR-18`). Floor screens or phones.

## 7. Architecture

```mermaid
flowchart LR
  subgraph Files["sample_data/ (read-only, hashed)"]
    IDX[hollow_page_index.csv]
    TXT[hollow_page_texts.csv]
    SLD[onboarding_course_slides.csv]
    SRV[exit_survey.csv]
    NO["elfhr_seasonal_extract.csv, workplace_incident_log.csv: never opened"]
  end
  SRV --> AGG["survey_aggregate (outside the app): counts, cells of 10 or under suppressed"]
  AGG -->|counts + denominators| WEB
  IDX & TXT & SLD --> LOAD["loader: hash, columns, path allowlist"]
  LOAD --> SUBJ["subject engine: topic, text class, anomaly flags"]
  SUBJ --> ROUTE["router: hazard lexicon, revision routing, reject split, lanes"]
  ROUTE --> WEB["hall-office pages"]
  WEB -->|person confirms| STORE[("SQLite: subjects, claims, confirmations (role, month), cards, spots, notices; no elf table")]
  STORE --> VAL["print validator"]
  VAL --> OUT["A6 card, interim card, take-down list, notice list"]
  STORE --> MET["M1 panel and CLI"]
  ROUTE -. "Plan M only: add-only hints" .-> GW["gateway"]
```

| Component | Notes |
| --- | --- |
| loader | Allowlist refuses ElfHR, the incident log and the survey; tested |
| survey_aggregate | Outside the app. Works only because the sample has 21 fixed phrases (SD-43); at NPE it needs Elf People's coding inside Elf People |
| subject engine | `topic()`, `text_class()`, `NO_OWNER` from the profile script, `process/sample_data_profile.py`. Never ranks by date or views |
| router | Pure functions, one config file, default-deny |
| web | Localhost; `http.server` or `wsgiref`; `string.Template` does not escape, so all Hollow text is escaped explicitly from item 5 on (F19) |
| store | SQLite; schema allowlist test: no column can hold an elf identifier |
| print validator | Runs last |
| gateway | Plan M only; the only module allowed network access |

**Stack.** Python 3.11 standard library, one laptop, no network, browser print to PDF. The perimeter is HD-7's. In production: a small hall-office app inside the data centre, outside the freeze sign-off in Pip's view, not a ruling (`PIP-17`). Nobody can name who would decide who looks after it in a second season (`SAN-19`), and an app with no named owner is Pip's one "no". In writing he wants a content owner, Helga's view on whether internal card text and role names are a new use of data, and that it runs alongside core systems (`PIP-32`).

## 8. AI in the product, and how it can fail

In Plan A no model runs: every status, card and count comes from a rule or a person. One returning elf said that once one answer is wrong she trusts none of them (`MIR-19`, a reaction, one hall); a technician said a wrong card left up is worse than none (`HAL-36`, a reaction). On sending text out, see HD-6. The failure scenarios below are the ones a later model, or a careless rule, would bring. DR: test on delivered rows. FX: test on a marked fixture. Pass rules sit at the system boundary: a failure that reaches a card, interim card or print preview blocks release; one stopped by a later layer is logged as contained, and item 11's report shows both counts.

| # | Scenario | Guard | Test |
| --- | --- | --- | --- |
| F1 | Newest wins | No ranking by date; year-after-edit flag | DR: trays stay CONFLICT, revisions DIFFERENT TEXTS; `HOL-02844` never chosen |
| F2 | Most viewed wins | Views never affect status | DR: statuses unchanged with views permuted |
| F4 | Hazard passed as paper-safe | Lexicon independent of `text_class()`, applied last | DR: `HOL-02691` held. FX: reworded variants (another temperature, German) |
| F5 | "Is this a reject" answered | Question split; one-line template | FX: "boards with a scratch are rejects" refused |
| F6 | Unindexed pages trusted or dropped | "No index row" flag | DR: `HOL-90000` to `HOL-90002` flagged, no date |
| F10 | Personal data reaches the app or a model | Path allowlist; elf_key pattern blocked | DR: loader refuses the three personal-data files. FX: every `E-` plus six hex digits key blocked, "cupboard E-14" passes |
| F11 | Pointer-to-person page printed | Class never printable | DR: counted only inside "no instruction", lane board included |
| F12 | Always refuse | Utility gate G5 | DR: tray card prints; always-refuse fails CI |
| F13 | Unseen or reworded text treated as known | Default-deny | FX: a non-author's held-out set prints 0 lines without a person |
| F14 | Stale card left up; race at commit | Interim card first; per-spot take-down; re-read at commit | Two spots; a late tick counts only in the season counter |
| F15 | A person-lane subject printed | Only the card lane reaches the print page | DR: soldering station and lathe guard cannot print. FX: a lane changed without a signed rule fails |
| F16 | A screen leaks a person or retirement framing | AF-E2 scan on every output; retrospective texts excluded | DR: no owner id, no pointer-to-person text, none of the four retirement-retrospective rows (SD-69) on any output |
| F17 | Sourceless or empty line printed | Source tag required; empty slots dropped | FX: both refused |
| F18 | A qualified line treated as a look-up (`HAL-38`) | A line holding "but", "unless", "except", "only if" or "only when" never reaches the card lane, and is never cut | FX only, none delivered (SD-73): three planted texts go to a person |
| F19 | Hostile page text | Escaping on every screen; leading `=`, `+`, `-`, `@` neutralised if an export is added; oversized or malformed files refused | FX: markup in a text renders inert |
| F20 | Nobody at the find-point, as at night (`HAL-10`, `HAL-57`) | Interim and pointer cards say "do not guess: wait" | FX: find-point absent; the card still says "being checked" and prints no answer |
| F21 | A small cell picks someone out | HD-7 suppression | FX: cells of 9 and of exactly 10 show "not shown"; 11 shows |

Plan M adds F3, F7, F8 and F9 (second appendix). Pod-side failures: "session held" becoming "successor ready", a condition upgraded to an approval, sample shares written as NPE counts, drift from the `HAL-43` confidence. Controls: `process/check.py`, rule 4 grading, the AF-E2 scan.

## 9. How the pod uses AI to deliver

No row of [`../process/ai-usage-log.md`](../process/ai-usage-log.md) carries a named teammate's sign-off.

| Stage | How AI is used | Human check | In the repo today |
| --- | --- | --- | --- |
| Discovery (done) | Agents posted approved questions, made transcripts and findings | A teammate approves each question; `process/check.py` | `knowledge/findings.csv` |
| Data (done) | Agents computed SD-01 to SD-73; a second agent recounted SD-43 to SD-52 | Planned: a person recounts three (HD-8) | `knowledge/numbers.md`; `process/sample_data_profile.py`. A teammate's separate script (`DAT-01` to `DAT-18`) gives the same counts where the two overlap |
| Design (done, 13 December) | Agent workflows: designers, judging lenses, an auditor, adversarial readers; a comparison with two teammates' reviews | Planned: the team decides HD-1 to HD-8 | The two proposals; `.gate1-work/` |
| Build (planned) | Coding agents write modules against a frozen spec; a separate context writes tests blind to the code | Every merge reviewed by a teammate who did not prompt it | `process/guard-spec.md` |
| Test (planned) | AI drafts planted fixtures and mutates rules | Two people label the key first; a non-author writes held-out texts | `tests/ai_failures/`, `process/guard.py` |
| Review and demo (planned) | Cross-model review; AF-E1, AF-E2, AF-E6 on `gate-1/*.md`; a critic agent checks spoken numbers | A named teammate accepts or rejects each finding; people rehearse | `process/ci.py`; evidence pack |

## 10. Build plan: Tuesday 15 and Wednesday 16 December

Capacity: 4 × 2 days × 8 h = 64 person-hours; 8 held for the change of requirements, by default Wednesday's first two afternoon hours, all four; if the change lands earlier, the 12:00 freeze moves to after it. The two 20-minute run-throughs (about 2.7 h) also come out of the hold. Build budget 56, every hour an AI agent's estimate, unchecked by a teammate.

| # | Item | h | Who |
| --- | --- | --- | --- |
| 1 | Loader, subject engine, competing finder, M1 CLI | 3 | P1 |
| 2 | Anomaly rules | 2 | P1 |
| 3 | Router, qualifier rule (F18) | 4 | P1 |
| 4 | survey_aggregate with combined cells, small-cell fixture (F21) | 2 | P1 |
| 5 | App skeleton, schema, Hollow-text escaping and file limits (F19) | 4 | P2 |
| 6 | Question board | 1.5 | P3 |
| 7 | Subject sheets, confirm form | 4 | P2 |
| 8 | Print page, validator, watermark | 3 | P3 |
| 9 | Change report, interim card, take-down, re-read at commit, absent find-point (F20) | 5 | P3 |
| 10 | Metric panel, CLI parity | 2 | P3 |
| 11 | Tests F1, F2, F4 to F6, F10 to F21, full journey; reached and contained counts | 6.5 | P4 |
| 12 | Held-out fixtures (AI-drafted, labelled by a non-author) | 1.5 | P4 |
| 13 | Guard retarget, `process/ci.py` repoint, AF-E4 | 2 | P4 |
| 14 | Security review, mentor triage | 1 | P3 |
| 15 | Evidence pack, usage-log rows | 1.5 | P4 |
| 16 | Rehearsal script and timing | 2.5 | P1 2, P2 0.5 |
| 17 | Merge reviews by a second person | 4 | P4 1.5, P2 1.5, P3 1 |
| 18 | Lane board | 4.5 | P1 1, P2 3, P3 0.5 |
| 19 | Course check, one read-only screen | 1 | P2 |
| 20 | Language line | 0.5 | P4 |
| 21 | Source-tag and empty-slot rules | 0.5 | P4 |
| | **Total** | **56** | 14 h each |

Slice 49.5 h (items 1 to 17), add-ons 6.5 h. Each person works 4 + 4 + 4 + 2 hours; code freezes before Wednesday afternoon.

**Where the Gate 1 documents differ, they are the current plan.** The technical solution overview in `gate-1/` was written from this section and then revised after its own red-team review: the guard and CI rework is 4 h, not 2, because its checks are replaced and not repointed; the lane board becomes a static table at 2.5 h, not 4.5; the hold sits at the end of Wednesday morning. The total stays 56. That document also numbers the demo steps 1 to 9 and the failure tests 1 to 16.

| Person | Tue morning | Tue afternoon | Wed morning | Wed afternoon, after the hold |
| --- | --- | --- | --- | --- |
| P1 | 1 (3), 2 (1) | 2 (1), 4 (2), 3 (1) | 3 (3), 18 (1) | 16 (2) |
| P2 | 5 (4) | 7 (4) | 18 (3), 19 (1) | 16 (0.5), 17 (1.5) |
| P3 | 6 (1.5), 8 (2.5) | 8 (0.5), 9 (3.5) | 9 (1.5), 10 (2), 18 (0.5) | 14 (1), 17 (1) |
| P4 | 11 (4) | 11 (2), 13 (2) | 11 (0.5), 12 (1.5), 20 (0.5), 21 (0.5), 17 (1) | 17 (0.5), 15 (1.5) |

Tuesday's exit check: steps 0, 1, 2, 4 and 5 end to end; the router's revision and hazard lanes follow on Wednesday morning. Afternoon reviews may merge only the fixes they find.

**Cut order**, first first:
1. The course check (`P-10` and `P-02` keep their artefact outlines).
2. The lane board (`P-12`'s setup counts go to its outline as static SD rows; no type changes).
3. Steps 7 and 8 as print-only sheets; step 8's hazard hold stays inside the print validator.
4. The second rehearsal.

**Never cut:** steps 0, 1, 2, 4, 5, 6, 9, 10 and 11; the print validator; F4, F12 and F15; the schema test; item 13; the freeze.

**When a requirement changes**, it goes into a config table or a rule lane, P4's acceptance test first. A new column fails the loader loudly. "Use the incident log" becomes offline hall-by-equipment counts at SD-63's grain. "Translate" gives "needs a named reader".

## 11. The hub beyond the slice

No date is promised for a Council step (`EIR-29`, `SAG-46`, `OQ-28`). Nothing runs on a floor before the Night (`BRA-06`).

| Group | Phase after December | Gate before it | Who decides | Band |
| --- | --- | --- | --- | --- |
| 1 Season start | January to May 2027: late-start and course evidence sheets (`P-01`, `P-02`a) | Their time only | Saga, Bram | A (pod's documents) |
| | Summer 2027 at the earliest, no date: course-skip design (`P-02`b); first-morning sheet in the pilot hall (`P-04`) | Council sees the design (`SAG-26`, `EIR-13`); a named hall owner (`SAG-35`); a `P-06` decider | Saga, Council; Bram, hall leads | A |
| | 2028 on: placement dry run, then an ElfHR rule (`P-03`) | Council; rule owner (`OQ-10`); field filled | Saga, rule owner | B dry run; C rule |
| 2 Station | January to August 2027: confirmation round and legacy-card sweep in Electronics (`P-05`); card-owner role (`P-06`) | A `P-06` decider; K-E; the three steps for confirmers' minutes; K1b; same-day say (`BRA-23`) | Bram; for the card-owner role nobody named (`BRA-20`, `MRS-01`) | A |
| | Later: checked translations (`P-08`); six halls | A reader per language (`SAG-36`); a measured result (`EDW-02`) | Saga; Edwin | B |
| 3 Veterans | January to August 2027, after the three steps, date unknown: bench conversations (`P-12`); October 2027: cap and allowance (`P-07`) | The three steps; a named peer note-taker (`BRA-39`); volunteers asked, not mined (`SAN-09`); for `P-07`, Bram's October refusal and his evidence condition (`BRA-24`, `BRA-32`), not met | Bram, hall leads | A (hours unpriced, `OQ-30`) |
| 4 Owners | 2027: unit owner sheets (`P-13`); reject route seen at the station (`P-14`); LISTA handover in a window Pip has not given (`P-15`, `PIP-21`) | Saga and unit heads; Bram; Pip and the freeze (company §6) | Saga, Bram, Pip | none; A; IT's own |
| 5 Measures | After 24 December: reason ticks (`P-09`); January to August 2027: first hall review (`P-10`) | Saga's check of the notes' approval (`SAG-40`); Council sees each use (`EIR-12`, `EIR-36`) | Saga, Council, Bram | A to B |
| | October 2027: hall-condition question in two or more halls (`P-11`) | Written design (`EIR-22`); a collector who is not a lead; a reader per language | Council, Saga, Bram | B |

## 12. Constraints and risks

| Constraint | Source | How it is respected |
| --- | --- | --- |
| No tracking, ranking or assessment of an elf | company §6, brief §7, `EIR-02` | No elf table; measures at hall, unit or NPE level; `P-12` counts sessions held, never a person's readiness (`EIR-15`); `P-15` records note sections, not people |
| ElfHR, survey and incident data need Elf People and the Council | brief §8 | HD-7's perimeter; at NPE every count is Elf People's step, Council first |
| Small cells | `EIR-05`, `EIR-12` | HD-7's rule, shown only at 11 or more, proposed here and not yet decided by the team (none agreed, `EIR-05`; the Council sets it, `OQ-46`); F21 tests it. Pooling only on `EIR-35`'s two conditions, and not before the Council has seen it |
| Freeze; nothing before the Night | company §6, `BRA-06` | No core system touched; no floor pilot |
| Safety | brief §8, `SAN-11`, `MIR-20` | Hazard and setup text never prints |
| The `HAL-43` confidence | `AGENTS.md` rule 6 | Nothing from it. Eligibility only as the hall figure (`HAL-13`), never on a screen. No individual named as the person whose knowledge is at risk, here or for LISTA (F16). |
| Nothing approved; outside model; production app | rule 5; `PIP-31`, `PIP-35`, `HEL-02`, `PIP-32` | Plan A runs no model; production sends nothing until Helga has seen HD-6's exact text, examples and provider handling; even with no model, Pip's written conditions (section 7) |
| Off-season veteran time | `BRA-24`, `BRA-39`, `EIR-37`, `SAG-51` | January to August only, after Bram's rostering decision, the Council step and Elf People's contract check |

| # | Risk | What the jury or NPE may make of it | Mitigation |
| --- | --- | --- | --- |
| R1 | **The hub is mostly specified, not built**: one of fifteen rows, three subjects of it, its printing half designed | "A document with a demo attached" | Count the types aloud first. The sponsor asked for understanding before an app. |
| R2 | The confirmed answer is invented and its role does not exist (`BRA-20`) | The help is a rehearsal | Watermark; spoken script; confirmed and routed apart. A sheet saying "ask the setup lead" without saying who loses its reader (`MIR-19`, a reaction): the find-point answers it, invented on stage; F20 covers nobody there. |
| R3 | Trays is the least-named phrase (SD-43); bench phrases are no more common in the halls (SD-44) | "Why this question?" | Chosen because paper can carry it (`HAL-47`) |
| R4 | 56 h, the hold also carrying the run-throughs | The curveball eats an add-on or a run-through | Cuts 1 and 2 free 5.5 h, then cut 3; the freeze moves with the change |
| R5 | `P-06`, `P-10`, `P-12` and `P-14` draw on the same Electronics veteran hours; "something gets pushed" (`BRA-35`) | Asks exceed the hall | One combined hours line for Bram; the three gates (section 12) |
| R6 | A role is often one person (`EIR-33`) | A card's credit points at someone | Role and month only (`EIR-31`) |
| R7 | No signed usage-log row | AI-first rests on unsigned rows | HD-8 before Gate 1 |
| R8 | Nobody can be named to look after the tool in a second season (`SAN-19`, `OQ-54`) | Pip's one "no" is an app with no named owner (`PIP-32`) | Nothing runs into a second season until someone is named |

## 13. What happens to the earlier drafts

Kept: [`gate-1-converged-proposal.md`](gate-1-converged-proposal.md) (the slice specification), [`station-coverage-hub.md`](station-coverage-hub.md) (as written), [`budget-tiers.md`](budget-tiers.md), [`by-stakeholder/`](by-stakeholder/README.md). Earlier drafts are history or superseded, as [`README.md`](README.md) lists. Taken from teammates' work: from pull request 17, K-E, the inconclusive rule, the 2027 pilot's comparison, G4's silence caveat and F20; from pull request 18, the survivorship caveat, the five questions, pass rules, F18, F19 and Plan M's replay; from [`research-inputs-13-december.md`](research-inputs-13-december.md) (pull request 16, with the 13 December findings), K2's vacancy rule, the payload sheet and F21. Pull request 19, merged into this branch afterwards, records the sample data as the findings `DAT-01` to `DAT-18` with a script of its own; [`../knowledge/numbers.md`](../knowledge/numbers.md#figures-from-the-organisers-sample-data) maps them to the SD rows cited here, and the counts are equal wherever the two overlap. Its business statement draft ([`../monday-14-docs/deliverables/01-business-statement.md`](../monday-14-docs/deliverables/01-business-statement.md), v0.6) names no solution; the one written from this proposal is in `gate-1/`. Two things differ and are the team's to settle: that draft proposes hiding cells under 5, this proposal shows 11 or more (HD-7); and the repo now has two registers of sample-data figures. Reading that draft beside the Gate 1 documents also found stated conditions this proposal leaves out; they were added to `gate-1/business-statement.md` on 13 December 2026: the rest of Bram's condition for a second hall (shadowing time down, output and overtime no worse; `BRA-22`, `SAG-45`), who corrects a card in October (`BRA-35`, `BRA-38`), the limit on the tally (`HAL-05`), and that the elves are told of a hall-level count (`EIR-21`). Pull request 22, merged afterwards, adds sixteen findings from five chat sessions on the evening of 13 December and a scoring of three other drafts ([`option-scoring-13-december.md`](option-scoring-13-december.md)); this proposal is not among the drafts scored there. The findings are cited where they bear: `P-03`, `P-06`, `P-08` and `P-11` in section 3, and the October gap in both Gate 1 documents, the hall-level measure in the business statement.

## 14. What is still unknown

- The Council's route, turnaround and minimum group size (`OQ-28`, `OQ-46`); who pays under €50,000 (`OQ-11`) and who decides who looks after the tool in a second season (`OQ-54`, `SAN-19`); hosting cost (`OQ-24`); a veteran's hour (`OQ-30`).
- Who names a card role (`OQ-32`), decides board revisions (`OQ-43`), checks a translation (`OQ-33`), or changes the ElfHR rule (`OQ-10`); whether Hollow text may leave (`OQ-35`); whether off-season time fits seasonal contracts (`SAG-51`).
- Hall leads (`OQ-44`); units outside the halls (`OQ-48`); LISTA from IT (`OQ-45`); reaching elves between seasons (`OQ-42`, `OQ-22`); the tally (`OQ-37`).
- Not in the data: a station, skill, card, roster, sign-off, confirmed or routed field; a survey hall column; the current tray location and reject route; how the 203 texts were chosen (`PIP-03`).

## Appendix: slices not built

### S2: Station Handover Agenda (soldering station, Electronics)

The tool builds a printed agenda of what has to be handed on at one station type. It draws on the incident log and The Hollow, and sorts each item into one of three lanes: a card can carry it, a qualified person writes and shows it, or it is shown only at the station. An off-season session prints an agenda the veteran keeps and a practice slip the learner keeps. It stores nothing about either person. Its metric counts the station's 7 agenda items that have current content from a person: 0 of 7 today, 5 of 7 in the staged demo. It is the only slice that puts `P-12` before the jury, and its rule-derived items rerun on a juror-chosen equipment value.

**Scores** (business, working, engineering, AI-first):
- Jury: 6.5, 5.5, 6.5, 6.
- Stakeholders and evidence: 5, 6, 7, 6, with one fatal-flaw vote. That lens saw an obvious privacy and confidence risk in its screens and a cell of exactly 10.
- Builder and data: 6, 6, 7, 6.

Two further weaknesses: its metric moves mostly through ticks a teammate types, and beside S1 it adds about 39 h.

**Taken:** the three-lane vocabulary (lane board), the Hollow-only station-setup counts (SD-41), and the off-season bench session as `P-12`'s agreement. **Not taken:** incident parsing, the station tick and any retirement framing.

### S3: Start Sheet (arrivals at the hall door)

A two-sided sheet posted by the roster at the hall door. Each elf picks their own track and reads where to go, which role meets them and what they start with. Nothing is recorded about who picked what. It aims at the most-named need (SD-19) and has an outcome metric: returners naming "I know the job, but not this hall". Its baseline of 76/883 is **not published** as an SD row; SD-55 publishes 81/976, which includes Production.

**Scores:**
- Jury: 6, 6, 7, 5.5.
- Stakeholders and evidence: 7, 7, 7, 6. That lens ranked S3 first.
- Builder and data: 6, 7, 7, 5.

**Weaknesses:**
- The tracks differ by 0 to 2 lines.
- The demo gate passes on defaults alone.
- Power is about 0.35 for the stricter test (the S3 designer's estimate, not recomputed; no CALC line).
- The user is unheard (`OQ-44`).
- Its optional intake script reads ElfHR, whose extract approval is graded Conflicting.

**Taken:** the source-tag and empty-slot print rules, and the universal-offer shape in `P-04`'s row. **Not taken:** the sheet itself (first smaller choice under section 2), the intake script and the metric.

### Scoreboard

| Slice | Business | Working | Engineering | AI-first | Fatal votes | Mean total | Lens ranks (jury, stakeholders, builder) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| S1 Conflict Desk | 6 | 8 | 8 | 6.83 | 0 | 7.21 | 1, 2, 1 |
| S3 Start Sheet | 6.33 | 6.67 | 7 | 5.5 | 0 | 6.38 | 2, 1, 3 |
| S2 Station Handover Agenda | 5.83 | 5.83 | 6.83 | 6 | 1 | 6.12 | 3, 3, 2 |

## Appendix: terms defined in the narrow proposal

Full text in [`gate-1-converged-proposal.md`](gate-1-converged-proposal.md) and [`../process/guard-spec.md`](../process/guard-spec.md).
- **TD-2**: Electronics is the demo and first pilot hall. **TD-6**: the store keeps the confirmer's role and month only. **TD-8**: Python 3.11 standard library, SQLite, browser print. **TD-10**: board revisions always routed, never a marking line. **TD-11**: roster swap kept outside M1. **TD-12, TD-13**: the people and sign-offs now in HD-8. **TD-16**: commit the profile script; a person recounts three figures. **TD-17**: K1b, stop on 30 June 2027 if any of the three steps for confirmers' time is missing.
- **AF-E2**: scan of every output for restricted markers and the `HAL-43` fingerprints, printing nothing it matched. **AF-E4**: no AI SDK or network import in app code. **AF-E7**: offline prep cannot reach the app, the network, SQLite or the personal-data files.
- **M3**: Plan M only; the model's agreement with a two-person answer key on the 34 texts and about 20 held-out texts; hazard recall must be 100%.
- **F3**: two claims merged into one answer. **F7**: prompt injection in page text. **F8**: model down, slow or malformed. **F9**: invented quote.
