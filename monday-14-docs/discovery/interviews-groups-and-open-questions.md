# Interview summaries (JTBD) — group rounds and 11-December open-question sessions

**Challenge F — Elf onboarding and knowledge, North Pole Enterprises (NPE)**
**Status:** DRAFT for human review. Not a gate deliverable. Approver: n/a. Drafted by an AI agent on 2026-12-12.
**Primary sources read in full:** S-007 `transcripts/round-1.md` (ROUND-1), S-008 `round-2.md` (ROUND-2), S-009 `round-3.md` (ROUND-3), S-012 `11-december-open-questions.md`, S-013 `11-december-open-questions-2.md`, plus the two team description files S-014 `card-ownership-split-description.md` and S-015 `design-review-description.md`.
**Cross-checked against:** organiser documents S-001 (brief), S-002 (company); derived knowledge base S-016..S-041 (`findings.csv` rows for ROUND-1..3 were compared line by line; rows for the 11-December sessions were not individually compared).
**Method:** follows `.claude/skills/summarize-interview/SKILL.md` (date, participants, background, current solution, likes, problems, key insights, action items), extended with JTBD (functional / emotional / social), workarounds, refusals/requirements and verbatim quotes, as requested.

---

## 0. How to read this file

- **Citation form.** `[S-007 Q8]` = source S-007 (`round-1.md`), the answer to question Q8. For S-012 and S-013 the location is the session code plus question number, e.g. `[S-012 BRA-5 Q2]`. Q-numbers are the team's question ordinals; the reply sits directly under its Q. Full form per AGENTS.md is `[S-007: round-1.md, Q8]`; the short form is used to save space and the S-ID is unambiguous. `[S-002 company.md]` and `[S-001 brief.md]` are organiser documents.
- **Labels.** `FACT` = what the speaker reports from own observation, record or process knowledge (the fact is that they said it; same convention as `evidence/evidence-register.md`). `OPINION` = CUSTOMER OPINION: estimate, preference, judgment, position. `AI` = AI INTERPRETATION (all JTBD lines and all "weak spot" flags are `AI`). `ASSUMPTION` = something this file assumes; none are logged in `evidence/assumptions-register.md` by this task (see section 8).
- **`Q-CARRIED`** marks an answer where the question itself supplied the claim, figure or design, so the answer is a reaction, not independent evidence.
- **Quotes are verbatim** and were machine-checked against the transcripts (section 9). Quotes are given with the speaker's own wording, including hedges.
- **Group rounds are weaker evidence.** In ROUND-1/2/3 several people answered inside one chat, a later speaker may echo an earlier one, and the question text often carries what other speakers said. Every group-round subsection below is tagged `[GROUP - weaker]`. Sessions in S-012/S-013 are one person asked alone (stronger), but the questions were drafted by agents from `open-questions.md` and can also carry premises.
- **Counting rule (AGENTS rule 4).** Distinct people heard across the five transcripts: 13 (Santa, Saga Mistel, Bram Tinselwood, Halvard Pine, Mira Tallow, Pip Kettleby, Eira Lund, Tove Ambersmith, Edwin Ledgerwood, Helga Vinter, Mrs. Claus, Juno Brightwater, Greta Nordberg). Exactly one is a seasonal elf (Mira) and exactly one is a floor-level setup technician (Halvard). Repetition by the same person across sessions is one customer.

---

## 1. Session inventory

| Session | Source | When (Kyiv) | Format | Answers | Speakers (answers actually given, counted by addressee) |
|---|---|---|---|---|---|
| ROUND-1 | S-007 | 2026-12-10 15:41–15:55 | group chat | 60 | Santa 5, Saga 15, Bram 10, Halvard 8, Mira 8, Pip 8, Eira 6 |
| ROUND-2 | S-008 | 2026-12-10 16:42–17:00 | group chat | 60 (incl. 1 platform reply) | Mira 7, Bram 10, Saga 10, Pip 7, Eira 6, Halvard 8, Juno 2, Tove 2, Helga 1, Greta 2, Santa 4, platform ("NPE") 1 |
| ROUND-3 | S-009 | 2026-12-10 17:06–17:14 | group chat, validation round, stopped at 30/60 | 30 | Eira 6, Tove 2, Bram 5, Saga 5, Pip 2, Halvard 4, Mira 2, Edwin 2, Mrs. Claus 2 |
| EIR-6 | S-012 §1 | 2026-12-11 15:49–15:50 | solo | 2 | Eira |
| HOST-4 | S-012 §2 | 15:52 | solo, host answered | 1 | host only (Edwin asked for, not heard) |
| BRA-5 | S-012 §3 | 15:52–15:57 | solo | 6 | Bram |
| SAG-5 | S-012 §4 | 15:52–15:59 | solo | 7 | Saga |
| SAN-3 | S-012 §5 | 15:54–16:00 | solo | 7 | Santa |
| HAL-5 | S-012 §6 | 15:58–16:05 | solo | 4 | Halvard |
| PIP-4 | S-012 §7 | 16:00 | solo | 1 | Pip |
| MIR-5 | S-013 §1 | 16:50–16:53 | solo | 4 | Mira |
| EIR-7 | S-013 §2 | 16:50–16:52 | solo | 3 | Eira |
| HAL-6 | S-013 §3 | 16:50–16:52 | solo | 3 | Halvard |
| PIP-5 | S-013 §4 | 16:53–16:56 | solo | 4 | Pip |
| SAN-4 | S-013 §5 | 16:54 | solo | 1 | Santa |
| SAG-6 | S-013 §6 | 16:54–16:57 | solo | 4 | Saga |

S-014 and S-015 are team descriptions of what stakeholders were *shown*; they contain no stakeholder answers (section 4).

---

## 2. Transcript problems and data-quality notes

1. **ROUND-1 header miscounts.** Header says Saga 16 and Pip 7; counting by addressee gives Saga 15 (Q4–9, 31, 32, 37, 38, 40, 46, 50, 55, 60) and Pip 8 (Q23–26, 33, 42, 48, 52). Total 60 still holds [S-007 header vs Q-list].
2. **ROUND-2 header miscounts.** Header says Mira 8 and Saga 9; by addressee Mira 7 (Q1–5, 45, 55) and Saga 10 (Q12–19, 46, 54). Total 60 holds [S-008 header vs Q-list].
3. **HOST-4 contains no Edwin Ledgerwood speech.** The text is a platform reply; it must not be quoted as Edwin [S-012 HOST-4 Q1].
4. **Availability is inconsistent.** Edwin and Mrs. Claus answered in ROUND-3 [S-009 Q24, Q27], yet the platform later said Edwin "isn't one of the people you can interview" [S-012 HOST-4 Q1], and in ROUND-2 it named Juno, Tove and Helga as askable [S-008 Q41] while later listing only seven people [S-012 HOST-4 Q1]. Result: Tove, Edwin, Helga, Mrs. Claus, Juno and Greta are each heard only in group rounds; none was confirmed alone.
5. **No per-turn timestamps in ROUND-1/2/3** (only the session window). Times exist only in S-012/S-013.
6. **Respondents have no memory across conversations.** Halvard denies a story he told in another chat [S-008 Q50]. Treat each chat as an independent respondent state; repetition across chats is not corroboration by a second observation.
7. **Questions in S-012/S-013 were run by agents** from the "Ask" lines of `open-questions.md` [S-012 header; S-013 header], so the premises were drafted by AI and not by a human analyst.
8. **Respondents sometimes cite organiser documents as their own knowledge** (Saga: "The brief says that field is often empty" [S-009 Q12]; Pip: "what the company context says" [S-009 Q17]). Statements that match S-001/S-002 (38%, 98%, 410,000, no shared identifier, departments report to Mrs. Claus, Works Council rules, Season 2027 budget in February and recruitment from May) are not independent evidence.
9. **Paths in the headers are stale** (`knowledge/findings.csv`, `sources/transcripts/...`); the files now live under `inputs/raw/knowledge-base/` and `inputs/raw/transcripts/`. No effect on content.

---

## 3. Cross-person JTBD map (AI; detail in section 5)

| Person | Job they are hiring the system / process to do | Biggest unresolved blocker they voiced |
|---|---|---|
| Santa | See elves productive from day one and veterans' know-how kept, without anyone feeling measured | Will not choose between the two problems or set a test |
| Saga | Get ~9,500 contracts signed, rostered and through the classroom on time | Roster rule ignores previous hall; no feedback from halls |
| Bram | Keep six halls on plan through Oct–Dec | Teaching hours are invisible in FORGE and unplanned |
| Halvard | Keep Electronics stations safe and teach newcomers without losing his own work | Revisions and cards change with no owner; no named successor |
| Mira | Be useful on a first morning in a new hall | Treated as a first-timer; no one explained the hall |
| Pip | Keep systems stable under the season freeze | LISTA key-person risk; no floor access; ownerless pages |
| Eira | Make sure elves are never tracked, ranked or judged individually | Designs must be seen before anything starts |

---

## 4. What the stakeholders were shown (S-014, S-015) — context, not interviews

- **S-014 (19:38–19:42 Kyiv, 11 Dec).** Three-way card-ownership split shown to Pip (PIP-6), Bram (BRA-6) and Halvard (HAL-7), and two design checks shown to Eira (EIR-8): IT hosts and administers the tool without judging floor accuracy; a rostered, experienced permanent hall role owns the card list and same-day take-downs, recorded by role; setup technicians only flag changes and check wording; formal cross-department ownership and revision-notice rules would go to Mrs. Claus after the January retrospective [S-014 shared description]. Eira was asked about a two-role safety override storing role names only, and about hall-level figures with no side-by-side comparison without Council agreement [S-014 design checks]. Answers are in S-011, which was out of scope for this file.
- **S-015 (10:09–10:18 Kyiv, 11 Dec).** The "First-Morning Pack" was described to eight people (Halvard, Bram, Mira, Saga, Eira, Santa, Pip, Helga). The file states the answers have no transcript in Git and are recorded only as findings (HAL-36..38, BRA-22..24, MIR-19..21, SAG-35/36, EIR-21/22, SAN-09/10, PIP-17/18, HEL-02); the exact wording of several follow-up questions and of two sentences shown to Pip and Helga is "not in Git" [S-015 "What is not in Git"].
- **AI flag.** Both are designs written by the team and put to respondents as a proposal. Reactions to them are reactions to those texts and to nothing else, as both files themselves say. They also mean that the 11-December solo sessions came *after* the team had already framed solutions, so later answers may be shaped by earlier framing in the question wording.

---

## 5. Per-speaker summaries

Each subsection: **Background / role; JTBD (AI); pains; workarounds; refuses / requires; satisfaction signals; key quotes; action items / open questions.** Ordered: Santa, the six main people, then the six heads heard in group rounds only.

---

### 5.1 Santa (sponsor)

**Background.** Sponsor of Challenge F; approves spend over €500,000; sends detail questions to heads of department [S-007 Q3; S-001 brief §4 note]. Recurrent tic: ends with a question back ("who taught you your job?") [S-007 Q1, Q43, Q58; S-008 Q57–60; S-012 SAN-3 Q1; S-013 SAN-4 Q1]. This is persona style, not evidence.

#### 5.1.1 ROUND-1 — 5 answers (Q1, Q2, Q3, Q43, Q58) [GROUP - weaker]
- **JTBD (AI).** *Functional:* have the 5,500 returners productive from day one and keep what veterans know before they retire, without picking one first. *Emotional:* not to lose people as people ("an elf standing at a bench on a first morning" appears in R2). *Social:* be able to say the team talked to the people who do the job.
- **Pains.** What keeps him up is new starters who do not know what to do and veterans of thirty years who will leave [S-007 Q1] (OPINION). Onboarding is not a topic of its own in the January retrospective; it appears as survey score, overtime, the odd incident; he cannot say who speaks for seasonal elves there [S-007 Q58] (FACT).
- **Refuses / requires.** Refuses to pick the problem [Q1], to name a spend figure [Q3], or to choose between the two groups [Q43]. Rules: over €50,000 goes through Edwin, over €500,000 to him. Wants: truly helps elves, respects the Works Council, does not cost the Night [Q3] (FACT/OPINION).
- **Delegation.** Past attempts: points to Saga (onboarding) and Pip (wiki) [Q2].
- **Weak spots.** Q43 question carried the 5,500 returner figure and the framing of two competing problems; Santa did not endorse either.

> "Ha, you want me to pick it for you. I won't. That's your job, and you'll see more of it than I do from this chair." — [S-007 Q1]

> "And I'd want to hear you've talked to the people who do the job, not only the people who run it." — [S-007 Q3]

> "You're asking me to choose between my elves, and I won't." — [S-007 Q43]

> "Not as a topic of its own that I can recall." — [S-007 Q58]

- **Action items.** Ask who represents seasonal elves in the January retrospective (he sent it to Saga; Saga says she speaks only "for what we can count", see 5.2.2).

#### 5.1.2 ROUND-2 — 4 answers (Q57–Q60) [GROUP - weaker]
- **JTBD (AI).** Wants outcomes verified through the elf at the bench, not through reports.
- **Key finding.** The team put its own top three (returners treated as strangers; station knowledge has no owner; veterans' know-how invisible) to him. He declined to rank or confirm them [Q57]. **No sponsor validation of the three problems exists in these transcripts** (AI; Q-CARRIED framing).
- **What he would accept as proof** (OPINION, all declined to set a formal test): a returner whose first-morning bench "already knows she's been here before" and who does not have to say so; he would ask returners in December [Q58]. For cards, that an elf does not get hurt or get it wrong because a card was out of date, heard from the elf and the veteran next to them [Q59]. For handover, a new person at the bench doing it the way the old hand did, with the old hand not worried about leaving [Q60].

> "I'd want to hear it from the elf, not from a report." — [S-008 Q58]

> "an elf at a bench shouldn't get hurt, or get it wrong, because a card said something that stopped being true" — [S-008 Q59]

> "the old hands deserve to be asked, not mined" — [S-008 Q57]

- **Open question.** How the team measures whether a returner felt known on day one without counting elves individually. `UNKNOWN — needs a Council-agreed hall-level instrument (see Eira 5.7).`

#### 5.1.3 SAN-3 — 7 answers, solo (S-012 §5, 2026-12-11 15:54–16:00)
- **Timeline** (FACT, but restates S-001 brief): Season 2027 budget decided in February, recruitment from May, onboarding planned over the summer [Q1]. Budget approval is Edwin's side; how a proposal gets into the round is for "Edwin and Mrs. Claus" [Q1].
- **Card ownership.** Does not know who holds it; a hall is run by Bram and a one-hall trial is "his call and Mrs. Claus's" [Q2]; wants the people at the stations asked first [Q2]; accounts from Bram and Tove [Q3]; "nobody is made to feel they're being measured" [Q3].
- **Small purchases.** Under €50,000 does not need Edwin; does not know whose budget or signature [Q4]. Freeze: from 1 December nothing goes live in LISTA, FORGE, StockKeeper or Compass without Pip's and Mrs. Claus's sign-off; "can't get in the way of the season" [Q4].
- **Rostered hours.** Does not know if veterans' rostered hours count as spending [Q5]; hours "aren't free" [Q5].
- **Evidence bar.** Has not set one; "nobody measures today how long it takes an elf to work on their own" [Q6]. An unmeasured result he would take on trust and wants to know who is vouching [Q7].

> "those hours aren't free" — [S-012 SAN-3 Q5]

> "a result nobody has measured yet is something I'd have to take on trust, and I'd want to know who's vouching for it" — [S-012 SAN-3 Q7]

- **Action items / open.** Ask Edwin/Mrs. Claus how rostered hours are costed (Santa and the platform both could not say): `UNKNOWN — needs Finance answer; Edwin was not reachable alone (S-012 HOST-4)`.

#### 5.1.4 SAN-4 — 1 answer, solo (S-013 §5, 16:54)
- For a proposal he approves himself (over €500,000) he wants cost in plain numbers, whose time it takes, who ends up doing extra work and whether the payer ever sees the benefit [Q1] (OPINION).

> "Who ends up doing the extra work, and does the person who pays for it ever see the benefit?" — [S-013 SAN-4 Q1]

---

### 5.2 Saga Mistel (Head of Elf People)

**Background.** Elf People hires, trains, rosters and handles the Works Council relationship [S-002 company.md people table]. Owns the course slides (last revised 2022) [S-007 Q6]. Source of most quantitative claims: 45% same hall/team, 14% early leavers, about a third phoned, about 900 late starters, 30% non-English/German, ~1,900 retirement-eligible [S-007 Q8, Q9, Q31, Q37, Q55]. The 58% of ~190 incidents is attributed to her only inside questions in these files [S-007 Q14; S-008 Q40]. All are **Saga-alone** claims; the extract behind them is not in the repo.

#### 5.2.1 ROUND-1 — 15 answers [GROUP - weaker]
- **JTBD (AI).** *Functional:* hire against hall requests, sign contracts in ElfHR, roster by start date and availability, run three classroom days, send PDFs. *Emotional:* wants the early leavers recognised as "real people" and does not want to guess numbers. *Social:* be seen as owner of the course content and of the Council relationship while admitting she cannot see the floor.
- **Current solution.** ElfHR rostering rule on start date and availability; PDFs to halls; three-day course; exit survey; phone calls to about a third of early leavers [Q4, Q8, Q9, Q40].
- **Pains / facts.**
  - Rostering ignores the previous-hall field; about 45% of returners ended up in the hall or team they had worked in before [Q8] (FACT, her review).
  - Every returner signs a fresh contract and sits the full three days again [Q8] (FACT).
  - About 14% of new seasonal elves leave within three weeks; top reasons heard "I didn't know what I was supposed to do" and "I felt I was in the way" [Q9, Q40] (FACT; the 14% was Q-CARRIED in Q9, the reasons were volunteered).
  - Hall requests come late (September), about 900 signed after 1 October and got a one-day course [Q31] (FACT, volunteered before the question repeated it in Q38).
  - No feedback loop from halls on who was ready [Q46]; no formal process turns exit-survey/calls into course changes [Q40].
  - Slides not properly reviewed since 2022; "a few" slides name moved-on systems but she cannot say which [Q6] (FACT / OPINION).
  - Complaints from halls are about the people and numbers not matching; no tracking [Q5].
  - Outside the halls she hears "much less"; cannot say how the ~3,600 other elves learn [Q7] (FACT; the 3,600 was Q-CARRIED).
  - No written owner of retiring elves' knowledge [Q55] (FACT; 1,900 and 9 of 14 were Q-CARRIED).
- **Refuses / requires.** Will not give invented numbers (fix times, top-three complaints, hiring between May and September) [Q5, Q9, Q31]. Roster-rule change must be consulted with the Works Council [Q32]; does not know who can change the rule (Elf People, IT or vendor) [Q32].
- **Satisfaction signals.** Basics (history, Children's Data Charter, safety video, ElfHR and payroll) "haven't really changed" [Q6].
- **Only when asked for one change** (outside the stated constraint): five classroom days instead of three; she concedes it may not be within her own power [Q60].

> "I don't know what happens to those elves once they're on the floor" — [S-007 Q4]

> "every seasonal contract is a fresh hire in ElfHR, so a returner signs a new contract and goes through the full three days again, same as a first-timer" — [S-007 Q8]

> "Nobody comes back to say who turned out ready, who struggled, or what the course should have covered." — [S-007 Q46]

> "five days of classroom instead of three" — [S-007 Q60]

- **Weak spots.** Q60 answer sits outside the question's own constraint (own power, no consultation, no new system). In this chat the same speaker also gave an estimate-free answer for most figures and said "I won't guess" repeatedly: a positive reliability signal on refusal behaviour.
- **Open questions.** Denominator and treatment of blanks for the 45% (she could not reconstruct it, per E-024 in `evidence/evidence-register.md`; not re-checked here); what is dropped in the one-day course.

#### 5.2.2 ROUND-2 — 10 answers [GROUP - weaker]
- **JTBD (AI).** Report what can be counted; protect the basics of the course.
- **Facts.** Speaks in the January retrospective "for what we can count": hires on time, completion, the survey [Q12]. Seasonal elves are gone by 23 December and not in the room [Q12]. No standing contact after the exit survey; Elf People has not asked returners which hall they want [Q13]. No shorter returner course; the only short one is the one-day late-starter course, which is "about timing, not experience" [Q14]. ElfHR holds seasons worked, previous hall, contract dates, onboarding finished, left early; previous hall often empty; none reaches the PDF [Q15]. Does not know who is meant to fill the previous-hall field or where it is lost [Q16]. Course runs only in English and German; no one has asked for other languages; ElfHR holds preferred language; language breakdown never seen [Q17, Q18]. HR, survey, overtime and FORGE output have never been seen on one page [Q19]. Incident log: ID, date, hall, equipment, seasons worked, weeks since start, severity, free text; no language field; she cannot say who reads it after the season [Q46]. Outside the halls, up to each department; no named owner [Q54] (Q-CARRIED: the question quoted Greta).
- **Opinion that conflicts with a customer.** Wary of calling the three days a waste [Q14] vs Mira found only the safety video worth repeating [S-008 Q45].

> "I'd say I speak for what we can count." — [S-008 Q12]

> "It's the people behind the 38% I'd want heard." — [S-008 Q12]

> "so I'm wary of calling them a waste" — [S-008 Q14]

> "I can't point you to a step in our process where somebody owns it." — [S-008 Q16]

- **Weak spot.** Previous-hall "often empty" matches the organiser brief's data note [S-001 brief §6 table], and in R3 she says "The brief says" (section 2 note 8): she may be reciting, not observing. The share of blanks is UNKNOWN (she did not count) [S-009 Q12].

#### 5.2.3 ROUND-3 — 5 answers [GROUP - weaker]
- **Facts / positions.** Gave 45% again unprompted (question did not carry it) and said it came from her anonymised extract [Q12]. The previous-hall blank share: not counted, but her team could count it at team level, anonymised; no timing promise [Q12]. Course content is "mine to look at", but releasing returners early changes where they spend working days, so she expects the Works Council and wants the hall ready to receive them [Q13]. Would not call the history and Charter wasted; open to hearing what returners say they need [Q13]. A summer message: does not know what contact data ElfHR keeps after 23 December; wants Council to see the wording and answering to be optional with no effect on rehiring [Q14]. An aggregate language count "fits" the analysis already approved for the extract, but she would check the approval covers it [Q16, Q-CARRIED design]. Extract fields: department, hall or team, seasons worked, previous hall, contract dates, left early, course attended; approved by Elf People and Works Council for team-level analysis; built "for Elf People's own use" [Q23].

> "The brief says that field is often empty, but I haven't counted how often" — [S-009 Q12]

> "The classroom course is run by Elf People, so the content is mine to look at." — [S-009 Q13]

> "I built it for my 2025 review, for Elf People's own use." — [S-009 Q23]

- **Weak spots.** Q13 follows Eira's Q5 in the same chat with the same two points (consultation on scheduling; halls ready); Saga made the Works Council point alone in ROUND-1 Q32, so independence is plausible but unproven. Whether approval covers use by "our team" is unknown (she said so).
- **Action items.** Ask for the written approval of the extract (see 5.2.4). `UNKNOWN — needs the approval document.`

#### 5.2.4 SAG-5 — 7 answers, solo (S-012 §4, 15:52–15:59)
- **Facts.** Extract (department, hall, seasons worked, previous hall, dates, early leaving, course attended) is approved for team-level analysis by Elf People and the Works Council; she reads "hall-level figures with small groups combined" as inside that approval [Q1] (OPINION on scope). She needs the exact questions and cuts and a promise of nothing per elf, and would combine small groups [Q1]. She cannot say who produces figures and until the 24th her team is fully taken up with the season [Q1, Q3]. She does not have the approval wording, and cannot say whether it covers outsiders [Q2]. No earlier outside request to describe [Q4]. The 410,000 overtime hours (1–15 December) are in ElfHR but a split by permanent/seasonal or hall has not been pulled; the extract does not cover overtime, so that would be a new request needing the Council [Q5]. No hourly cost figure; Finance would have it [Q6]. A design reaches the Council through Eira and goes "on the Council's agenda"; no record of turnaround times [Q7].
- **Circular referral.** Saga points to Eira for how the Council handles a design [Q7]; Eira points to Saga for the same question [S-012 EIR-6 Q2]. Neither knows the route or turnaround.

> "hall-level figures with small groups combined are within what was agreed" — [S-012 SAG-5 Q1]

> "I don't have the exact wording in front of me, so I won't quote it." — [S-012 SAG-5 Q2]

> "Until the 24th, my team is fully taken up with the season." — [S-012 SAG-5 Q3]

> "I haven't kept a record of turnaround times, and I won't guess." — [S-012 SAG-5 Q7]

- **Action items.** Obtain approval wording; agree cuts list; ask after 24 Dec. `UNKNOWN — needs Saga's team capacity date.`

#### 5.2.5 SAG-6 — 4 answers, solo (S-013 §6, 16:54–16:57)
- **Facts.** The one-day course is "a shortened run of the same basics": where NPE came from, the Charter, safety video, ElfHR and payroll [Q1]. About 900 elves started mid-October after classroom week [Q1]. She has no slide-by-slide list of cuts; agenda and slides are Elf People's, last revised 2022; the one-day cut is run by the Training Hall trainers [Q1, Q2]. Late signing is "mostly because the halls sent their headcount requests late" [Q1] (OPINION on cause; Bram independently says the plan and request come in September [S-007 Q11]). Rostering sits with Elf People; she cannot say who set up the assignment rule or how it is configured; changes must be consulted with the Council and she would want the halls' view [Q3]. Referrals: own rostering team, Pip for what is technically possible, Eira for consultation, Bram for halls [Q4].

> "I'd like them to start with more than one day." — [S-013 SAG-6 Q1]

> "mostly because the halls sent their headcount requests late" — [S-013 SAG-6 Q1]

> "I won't pretend there's a neat sign-off chain beyond that." — [S-013 SAG-6 Q3]

- **Tension (AI).** Saga wants longer classroom time for late starters (SAG-6 Q1) and five days for all (R1 Q60), is open to shortening returners' content (R3 Q13), while Mira wants returners out of repeated content (5.5). The classroom length direction is contested.

---

### 5.3 Bram Tinselwood (Chief Elf of the Workshops)

**Background.** Runs six production halls, shift planning [S-002 company.md people table]. Ran Electronics before becoming Chief Elf [S-009 Q9; S-013 HAL-6 Q2 (Halvard)]. Measures October by overtime hours and output against plan [S-008 Q7].

#### 5.3.1 ROUND-1 — 10 answers [GROUP - weaker]
- **JTBD (AI).** *Functional:* make the October intake not damage output or December overtime. *Emotional:* avoid being blamed or ranked; says "I won't rank my halls" [Q10]. *Social:* protect leads' and veterans' time; will not commit them without asking.
- **Pains.** Six new faces at a station with the best setup people standing next to them instead of producing [Q10]. FORGE plan is not firm until September, so headcount per hall goes in then [Q11]. "Half my returning elves are in someone else's hall" [Q11] (stated as own knowledge; in ROUND-3 he softens to "I'm told", see weak spots). FORGE does not distinguish new from old, a new elf is a full pair of hands on paper; shadowing about two weeks costs about 30% of a veteran's output in October, "my own number" [Q12] (Q-CARRIED for the full-hands premise; the 30% is volunteered). Halls keep own spreadsheets as FORGE runs behind [Q13]. Incidents he recalls: Woodcraft lathe guards, soldering in Electronics; has not seen the 58% [Q14]. Roster PDFs arrive around classroom week; pairing is worked out on the floor [Q34]. Station cards belong to the hall; no take-down rule [Q35]. No planned successor naming for setup technicians [Q36]. No one shows leads how to bring new elves up to speed [Q56].
- **Workarounds.** Floor-level pairing; leads' own spreadsheets; leads learn teaching by being shadowed [Q13, Q34, Q56].
- **Refuses / requires.** Would trade rostered teaching time only if seen on paper, notes FORGE does not count shadowing, the plan is not firm until September, nobody measured the teaching cost, and the Works Council must see scheduling changes [Q44].
- **Corrects a false premise** (positive reliability signal): "Spring? I don't send them in spring" [Q11].

> "my best setup people standing next to them instead of producing" — [S-007 Q10]

> "That's my own number, not something FORGE gives me." — [S-007 Q12]

> "nobody has measured what the teaching costs us" — [S-007 Q44]

> "Leads learn it the way I did: someone older stood next to them, and they did the same for the next elf." — [S-007 Q56]

#### 5.3.2 ROUND-2 — 10 answers [GROUP - weaker]
- **JTBD (AI).** Know whether October went well without a metric that measures new-elf ramp-up.
- **Facts.** Lead sees only the roster PDF: name, shift, "a station or team"; no history [Q6] (Q-CARRIED Mira's account). Judges halls by overtime and output vs plan; "Nothing in there tells me how long a new elf took to get going" [Q7]. Hears the same repeat questions from other halls; did not know Electronics kept a tally; no one asked other halls to write them down [Q8] (Q-CARRIED the 1,100). Teaching kit is a laminated card, whiteboard, spreadsheet and "watch me, now you do it"; never seen a lead use The Hollow [Q9]. Nobody brought the 30% language figure to him; leads show and pair [Q10]. When a setup technician leaves, a veteran with their own station picks it up and rejects rise for weeks; nobody tracks it [Q11]. FORGE work mostly at planning desks; nobody teaches new elves FORGE on paper [Q36]. Cannot name a person or step announcing revisions to halls [Q43] (Q-CARRIED: "Quality says it doesn't announce them", which Tove had not said). Incident log not his source; cannot name a case where it changed a station [Q49]. No near-miss form he can point to [Q53].

> "Nothing in there tells me how long a new elf took to get going." — [S-008 Q7]

> "Nobody gave the leads a standard kit for teaching, and I haven't asked for one." — [S-008 Q9]

> "If a veteran pulls a row and nothing gets hurt, I'd expect it to stay on the floor and go no further." — [S-008 Q53]

#### 5.3.3 ROUND-3 — 5 answers [GROUP - weaker]
- **Refuses / requires.** Will not name a role to own station cards: "That's a call about who carries the blame" [Q8]. Any owner is stretched in October [Q8]. Nine of 14 Electronics setup technicians retirement-eligible: "I've heard that number" (does not claim to know it) [Q9, Q-CARRIED]; cannot name three stations; anything with a Glowbot board worries him [Q9]. February to August is quieter (evergreen production) but he will not promise veterans' time and wants to know who covers the work [Q10]. A hall-level question tally is light but still takes a free moment; wants to know who reads it and warns it must not become one more number held against a hall [Q11]. Nobody is assigned to meet returners if they arrive early; no first day planned for returners; "Half of mine, I'm told" are in someone else's hall; will not say yes before asking leads [Q26].

> "I'm not going to name a role for you." — [S-009 Q8]

> "I don't want a tally of questions turning into one more number somebody holds against a hall." — [S-009 Q11]

> "Nobody is assigned to meet them today." — [S-009 Q26]

#### 5.3.4 BRA-5 — 6 answers, solo (S-012 §3, 15:52–15:57)
- **Facts.** Budget and signature for small hall purchases not in his files; over €50,000 goes to Edwin; Edwin or Greta would know the rest [Q1]. Outside the season veterans' hours sit in the hall plan and pulling someone off is his call with hall leads; how hours are booked is Finance's [Q2]. In October teaching hours are not planned at all and "just come out of the veterans' output" [Q2]. A proposal must show output lost and elves able to run a station gained and how fast; also Saga (rosters), Works Council (scheduling) and Edwin if over the limit [Q3]. The roster PDF shows elf, hall or team and shift, not station; matching names to stations is the lead's job on a spreadsheet or whiteboard [Q4]. Output vs plan from FORGE; overtime from ElfHR; hall level only; "Nothing in it shows who was teaching" [Q5]. Who knows: hall leads (spreadsheets), Juno's team (weekly report), Saga (ElfHR overtime) [Q6].

> "I won't put hours in my plan on a promise." — [S-012 BRA-5 Q3]

> "Nothing in it shows who was teaching, so the lost veteran hours don't appear anywhere as their own line." — [S-012 BRA-5 Q5]

- **Weak spots across Bram's sessions (AI).** (a) The PDF "station or team" in R2 Q6 versus "not which station" in BRA-5 Q4. (b) "Half my returning elves" (R1) versus "I'm told" (R3). (c) Never asked directly whether the 30% shadowing loss is measurable: it is his estimate only (R1 Q12; BRA-5 Q5 confirms no line item).
- **Action items.** Interview hall leads (Bram twice defers to them: R1 Q34, R3 Q11, BRA-5 Q6). No hall lead was heard in any of these transcripts.

---

### 5.4 Halvard Pine (senior setup technician, Electronics; 34 seasons per [S-001 brief §4])

#### 5.4.1 ROUND-1 — 8 answers [GROUP - weaker]
- **JTBD (AI).** *Functional:* keep stations running safely and boards sound while newcomers stand at his elbow. *Emotional:* not to be the one who makes a mistake slip through; pride in hearing a drifting station. *Social:* to be asked rather than "mined" (Santa's word, S-008 Q57), with teaching counted as work.
- **Current solution.** Walks the row at end of shift and tells the next person by word; paper tally of questions; laminated cards [Q18, Q45, Q57].
- **Pains / facts.** Board revisions come "from upstream"; route, warning time and annual count unknown to him [Q15, Q16] (FACT). One October morning a board arrived in a revision the learners had not been shown; he caught it before soldering, pulled the row and checked each board; a morning of idleness [Q17] (FACT, single speaker, see weak spots). No night-lead knowledge; handover by word only, nothing written [Q18]. Mid-October is when most newcomers are at his elbow [Q41]. The same questions every year: battery trays, which board revision, logging a reject in FORGE; about 1,100 marks last season, a couple of dozen questions most of them [Q45]. Nobody has asked to see the tally [Q57]. No measure of time to train a successor; subtle drift is learned over many mornings; nobody named to stand next to him [Q51].
- **Satisfaction.** "I make do" [Q15].

> "Never felt it was enough, but I make do." — [S-007 Q15]

> "I caught it before anything was soldered, and we pulled the whole row and checked each board by hand." — [S-007 Q17]

> "That's by word, there's nothing written for it." — [S-007 Q18]

> "And nobody has been named to stand next to me." — [S-007 Q51]

- **Weak spots.** Q17 anecdote: not corroborated; in ROUND-2 Q50 he says "I don't remember telling you that story, so I won't pick it up as if I had" (separate chat, no memory); treat as a single uncorroborated recollection. Q41's 900 figure was Q-CARRIED.

#### 5.4.2 ROUND-2 — 8 answers [GROUP - weaker]
- **Facts / positions.** A soldering-station card must show what to do before switching on and what to do when something smells wrong, readable with gloves on at arm's length; a card never makes him trust someone alone, "I trust them when I've watched their hands" [Q31]. Cards: some his, some inherited, some out of date, found out only when someone follows one [Q31]. Who checks a card before it goes up: "Mostly nobody, if I'm honest"; no Quality step he knows of [Q32]. Safety step to non-EN/DE speakers: shows it slowly with his hands, sometimes a returner nearby helps; not rare with six at his elbow [Q33]. No screen at the bench; rejects are carried to a FORGE terminal [Q34]. The thing he would least like to lose: the sound of a drifting station [Q35]. Would share his tally if present while it is read; wants no extra October typing and use "so the elves get what they need at the station, not so they sit in a hall full of chairs" [Q44] (the question wrongly said Bram told the team no other hall writes questions down; Bram said he could not tell, S-008 Q8). Cards can answer "where is it" and "which revision" if kept honest; "hand in them" questions need a person; FORGE reject logging is a third kind he cannot answer [Q56].

> "Mostly nobody, if I'm honest." — [S-008 Q32]

> "A card won't ever make me trust someone alone, though. I trust them when I've watched their hands." — [S-008 Q31]

> "A station that's drifting sounds different before anything shows on a gauge or a reject" — [S-008 Q35]

> "The ones that need a person are the ones with a hand in them." — [S-008 Q56]

#### 5.4.3 ROUND-3 — 4 answers [GROUP - weaker]
- **Facts / positions.** First of three stations: anything with a Glowbot board, because a station set for one revision "will quietly ruin a run on the next" [Q18] (ECHO RISK: Bram said "Glowbot board" earlier in the same chat, S-009 Q9). Readiness: he knows by sound; he is not comfortable writing "I think you're ready" where the hall reads it [Q19]. February–August is quieter; glad to teach if it is his job and someone covers what he sets down [Q20]. Will not name a card owner ("who carries the blame" echoes Bram's Q8); an owner must have stood at the station, be told when a revision changes, and have time [Q29].

> "I've watched people get hurt by one line on a page." — [S-009 Q19]

> "a rushed teaching is worse than none" — [S-009 Q20]

> "Today the new board just turns up at the bench, and you find out when the station sounds off." — [S-009 Q29]

#### 5.4.4 HAL-5 — 4 answers, solo (S-012 §6, 15:58–16:05)
- **Facts.** Usually the first to notice a newcomer working unaided, from hands, rhythm and the sound; steps back "a pace", then another a day later; "Nobody writes it down" [Q1]. A card can carry revision markings and tray locations; what a revision means for a station comes only from standing next to someone [Q2]. Outside the season he cannot say how long settling the questions would take; "Don't ask me to write it all down and then take October away from me as well" [Q3]. Roster PDF lists teaching as "working"; for it to happen it must be a roster line with counted hours [Q4].
- **Inconsistency.** He rejects "On your row": "We don't really work in rows, we work at stations" [Q1], yet in ROUND-1/2 he spoke of pulling or walking "the row" [S-007 Q17, Q18; S-008 Q50]. Minor; flags that question wording leaks into answers.

> "Nobody writes it down. I just notice I haven't been called for a while." — [S-012 HAL-5 Q1]

> "Don't ask me to write it all down and then take October away from me as well." — [S-012 HAL-5 Q3]

> "Last October I had six elves at my station and the roster simply listed them as working, same as me." — [S-012 HAL-5 Q4]

#### 5.4.5 HAL-6 — 3 answers, solo (S-013 §3, 16:50–16:52)
- **Facts.** Earlier card change: a Glowbot board revision a few seasons back; the card still showed the old layout; noticed because new elves reached for the wrong place; usual flow: he writes it by hand, someone in the hall laminates, it goes up; time not measured; old card probably pulled but "can't swear" [Q1]. Nobody keeps a list of the cards [Q2]; Bram might remember [Q2]. Only the veteran at the station could note teaching time, in pencil, with no screens; cost is attention near a hot tool; fears being counted against [Q3].

> "Cards have a way of hanging about in drawers." — [S-013 HAL-6 Q1]

> "Nobody keeps a list of the cards, so it's down to who remembers." — [S-013 HAL-6 Q2]

> "A veteran who writes down how much time he gives away might find it counted against him." — [S-013 HAL-6 Q3]

- **Halvard summary (AI).** Consistent across five sessions on: card/whiteboard/revision drift, sound-based skill, no named successor, no desire to be an individual assessor, counted-work condition. Single customer; his tally and anecdote cannot be validated outside him.
- **Action items.** Confirm tally transcription; locate whoever laminates cards (named only as "whoever's on the laminator").

---

### 5.5 Mira Tallow (seasonal elf, fourth season)

**Background.** Three seasons in Woodcraft, this season Assembly & Wrapping, nobody said why [S-007 Q19]. The only seasonal-elf voice in all five transcripts. Her phrase "Fourth first day" echoes the brief's quote for her ("Fourth season, fourth first day") [S-007 Q19; S-001 brief §4], so tagline-like phrasing is not independent evidence. Her own first language appears not to be English (and, from "since we share one", not German either): she is a likely informal interpreter [S-009 Q21; S-013 MIR-5 Q4] (AI inference).

#### 5.5.1 ROUND-1 — 8 answers [GROUP - weaker]
- **JTBD (AI).** *Functional:* on day one in a hall, know where things are, who to ask and what to do first. *Emotional:* not to feel "in the way", not to start from zero. *Social:* be recognised as experienced; be asked her hall preference.
- **Current solution.** Contract; three classroom days in first week of October; roster PDF; then laminated card or the elf next to her [Q19, Q21].
- **Pains.** Nothing about the hall itself, machines or who to ask [Q19]. Last opened The Hollow at the classroom tour; no terminals, phones not allowed on the floor [Q21] (FACT; matches Halvard S-008 Q34). No contact between seasons; nobody asked her hall preference; she would have said Woodcraft [Q22]. Translates quietly for newer colleagues; does not count it; does not know if her lead knows [Q39]. In Assembly & Wrapping "it felt like starting from zero again" [Q47]. A friend left in week two (hearsay, relayed): "I don't know what I'm supposed to be doing, and everybody's busy"; they never got the exit survey [Q20] (Q-CARRIED the scenario).
- **Refuses / requires.** Will not rank what she asked ("A ranked list I'd be making up") and corrected a premise: "Ribbon fold was my own example" [Q53].
- **Satisfaction.** Likely to return for a fifth season; wants to be put back where she knows the work, not another year of starting from zero [Q59].

> "Nothing about the hall itself, the machines, or who to ask." — [S-007 Q19]

> "On the floor there are no terminals and phones aren't allowed" — [S-007 Q21]

> "Nobody has asked me where I'd like to work." — [S-007 Q22]

> "It's just what you do when the person next to you is lost." — [S-007 Q39]

> "What would make me stay home is another year of starting from zero in a hall nobody explained." — [S-007 Q59]

#### 5.5.2 ROUND-2 — 7 answers [GROUP - weaker]
- **Facts.** The recurring newcomer question: "Where do I actually find out what I'm supposed to be doing?" [Q1]. First morning in the new hall: name on roster PDF, same welcome as first-timers, put next to a veteran; "I didn't want to be difficult" so she did not say she had done three seasons [Q2]. Knows of no returner group chats [Q3] (Q-CARRIED; the KB records that in another session she said some returners message each other, KB MIR-12, not checked here). Translation is mostly "where things are" and "how do I do this step", sometimes safety on a card; no story of it going wrong; a handful of people a week [Q4, Q5]. Of the three classroom days only the safety video was worth hearing again; payroll once; NPE history and the Hollow tour "where I mostly looked at the clock" [Q45]. "Person to ask": the veteran she was told to follow, then whoever others went to [Q55].

> "Where do I actually find out what I'm supposed to be doing?" — [S-008 Q1]

> "I don't actually know of any group chats like that" — [S-008 Q3]

> "Nothing in those three days told me where things are kept in Woodcraft, let alone Assembly & Wrapping, and that's what I'd actually needed." — [S-008 Q45]

#### 5.5.3 ROUND-3 — 2 answers [GROUP - weaker]
- **Facts / positions.** The one thing the lead should have known: that she had done this before; second: her preferred language; she translated for others herself, "not the same as being planned for" [Q21]. Would answer a short summer message by phone or email, in plain words with a line in her language, if it says replying is optional and changes nothing about being taken back, and if she knows who reads it and that it will not be pinned on her name [Q22].
- **Self-contradiction.** In ROUND-2 Q2 she did not tell the hall; in ROUND-3 Q21 "I had to keep saying" it; in MIR-5 Q1 she told them and "nothing official changed" (5.5.4).

> "Nobody in the hall knew, and I had to keep saying" — [S-009 Q21]

> "I'd tell them all that happily, if I knew who was reading it and that it wouldn't be pinned on my name." — [S-009 Q22]

#### 5.5.4 MIR-5 — 4 answers, solo (S-013 §1, 16:50–16:53)
- **Facts.** A new hall learns of earlier seasons "Only if I tell them"; ElfHR treats every contract as a new hire; once she said it people were nicer and asked her things, "nothing official changed" [Q1]. The roster PDF gives hall or team and shift only, not what to bring, where to go, or who the lead is; for her it was a surprise it said Assembly & Wrapping [Q2]. Contact details on her contract: does not remember exactly; same phone and email for years; nobody contacted her between seasons [Q3]. Episode: a new elf with neither English nor German stood nodding while the lead explained box-taping; Mira showed her and translated; ended well "only because I was standing next to her" [Q4].

> "Only if I tell them." — [S-013 MIR-5 Q1]

> "Nodding is what you do when you don't understand." — [S-013 MIR-5 Q4]

> "It ended okay that time, but only because I was standing next to her." — [S-013 MIR-5 Q4]

- **Mira summary (AI).** Single returner (one customer): all "returner" and "newcomer" claims here are n=1. Strong consistency on: no hall orientation, treated as a first-timer, no contact between seasons, unplanned peer translation. Inconsistent on whether she told the hall. Not yet heard: a first-time seasonal elf, an elf who left early (hearsay only).
- **Action items.** Hear a first-timer and a non-EN/DE first-timer directly (`UNKNOWN — needs interview; not on the platform roster per S-012 HOST-4`).

---

### 5.6 Pip Kettleby (Head of IT; runs The Hollow)

**Background.** IT is 38 people, four on seasonal contracts [S-009 Q15]. Freeze rule from 1 December covers LISTA, FORGE, StockKeeper and Compass; ElfHR is not on the list [S-007 Q33].

#### 5.6.1 ROUND-1 — 8 answers [GROUP - weaker]
- **JTBD (AI).** *Functional:* keep systems up and compliant through the freeze, run The Hollow. *Emotional:* worried about LISTA (Henrik Dahl retires in March, no handover) [Q26]. *Social:* be the gatekeeper for hosting, data and sign-off; wants Mrs. Claus's view on rosters going out as PDFs [Q33].
- **Facts.** Seasonal logins are created from ElfHR contracts around classroom week; every one gets a Hollow login [Q23]. Told that the floor has no terminals and phones are locked away: "That's news to me"; he had read low view counts as "nobody bothers"; his 2025 audit: 61% of pages not edited in three years, about 1,400 ownerless pages, old pages rank first [Q24] (FACT from his audit; floor-access premise Q-CARRIED, so no independent IT confirmation). Cannot split pages by topic; the index can [Q25]. Two people fully understand LISTA; in March one; no handover process; three-month notice [Q26]. Cannot say who knows ElfHR rostering configuration [Q33]. Cannot say about break-room screens or home access; the Training Hall has a screen [Q42]. Does not know hall spaces or edit permissions [Q48]. No documented route for how seasonal IT staff learn systems [Q52].

> "That's news to me. I didn't know the floor had no way in at all." — [S-007 Q24]

> "Two people fully understand LISTA, and in March it'll be one." — [S-007 Q26]

> "I don't have the permissions set-up in my head, and I won't guess whether a hall lead can edit directly or has to come through us." — [S-007 Q48]

#### 5.6.2 ROUND-2 — 7 answers [GROUP - weaker]
- **Facts.** Pulling an export from ElfHR "is not the hard part"; sign-off is: Saga as data owner, the Works Council for anything that could identify or assess an elf, Helga if family data [Q20]. Cannot give a floor map of devices; FORGE is a desktop client; leads or Bram know the floor [Q21]. No formal route to report a wrong page; "Nobody logs those reports" [Q22]. Any new tool must run in the North Pole data centre unless Helga approves otherwise in writing, logins via normal set-up, Saga and Council for elf records, freeze sign-off with Mrs. Claus, run alongside not replace, Edwin over €50,000, no latest date to promise [Q23]. No step hands over pages when an author leaves [Q24]. Cannot name another one- or two-person system besides LISTA [Q25]. No shared identifier across systems; agrees with Juno (Q-CARRIED) and has not checked ElfHR vs FORGE hall names [Q52].

> "Nobody logs those reports, so I'd be making one up, and I won't." — [S-008 Q22]

> "it runs in the North Pole data centre unless Helga Vinter approves otherwise in writing" — [S-008 Q23]

> "There's no shared identifier across our systems; each one has its own" — [S-008 Q52]

#### 5.6.3 ROUND-3 — 2 answers [GROUP - weaker]
- **Facts.** Will not quote weeks or months for a small page beside ElfHR reading a nightly export; "Anything that runs beside our systems and doesn't replace them is how we're meant to add things during the season" [Q15]; data stays in the data centre; Elf People and the Council for employee records; does not know ElfHR export shape [Q15]. Does not know whether ElfHR copies fields from a returner's last contract [Q17].

> "Anything that runs beside our systems and doesn't replace them is how we're meant to add things during the season." — [S-009 Q15]

#### 5.6.4 PIP-4 — 1 answer, solo (S-012 §7, 16:00)
- No tidy rule on who pays in a second season; Finance decides in February, over €50,000 needs Edwin, over €500,000 Santa; Pip knows IT's cost to keep things running, not departmental splits [Q1].

> "Budget for a second season gets decided by Finance in February" — [S-012 PIP-4 Q1]

#### 5.6.5 PIP-5 — 4 answers, solo (S-013 §4, 16:53–16:56)
- **Facts.** "Anyone with a login can edit most pages in the wiki"; pages with an absent owner get no wrong-page note; he does not track corrections or know which pages are right [Q1]. Nobody can say which pages are correct; ask the halls how they handle it [Q2]. Cannot give default security-log content or retention; Helga for what may be kept; own IT team for what logs capture; Council for elf data [Q3, Q4].
- **Contradiction.** In ROUND-1 he would not say whether a hall lead can edit a page [S-007 Q48]; here anyone with a login can edit most pages [Q1]. Which is current is `UNKNOWN — needs Pip/IT confirmation of Hollow permissions`.

> "Anyone with a login can edit most pages in the wiki" — [S-013 PIP-5 Q1]

> "Which pages are correct isn't something anyone has checked" — [S-013 PIP-5 Q2]

- **Pip summary (AI).** Consistent: no floor map, no ownership transfer, no shared identifier, sign-offs required. Respondent corrected his own interpretation when told about the floor (a real insight: low views may reflect no access, not apathy; but that rests on Mira/Halvard, not IT data).

---

### 5.7 Eira Lund (Chair of the Elf Works Council)

**Background.** The Council "Must be consulted on anything that changes how elves' work is measured or scheduled"; the agreement: no tracking or ranking of individual elves' productivity, team and hall-level measures fine, scheduling changes consulted first [S-002 company.md, Works Council rows and constraints bullet]. Eira's answers largely restate that, plus her reading of designs. Repeated stance: she answers a design put in front of her, she will not pre-approve.

#### 5.7.1 ROUND-1 — 6 answers [GROUP - weaker]
- **JTBD (AI).** *Functional:* keep any measurement or assessment of individual elves out; read designs before anything starts. *Emotional:* protect elves from being judged. *Social:* be seen as a partner, not a veto (she says refusing is her opening habit, quoted below).
- **Facts / positions.** Council holds no countable record of member concerns; incident figures sit with Elf People [Q27]. No formal complaint about veterans' unpaid teaching; unpaid extra work would be "a fair question"; she will not accept counting or timing individual elves; hall or team level is "another matter" [Q28]. Any elf can come to the Council without a record; cannot say how many first-week elves reach it; new elves often do not know who the Council is [Q29]. Asking returners where they would like to work, answer as a wish, "is not measuring her"; if answers changed roster building it would be a scheduling matter [Q30]. Anonymous, whole-hall, hall-level-results check-in: "the kind of thing the Council can talk about" with conditions (see design first; nothing feeding contracts, rehiring or pay; free to say no; no small-team identification) [Q49]. Hall-level total teaching hours is not forbidden, but a total built by each elf logging time is "one step from a list of names" [Q54].

> "Opening with "no" to anything that measures elves is my habit, but this one isn't measuring an individual, so I'll answer how I'd look at it." — [S-007 Q49]

> "a total built by asking each elf to log their time is one step from a list of names" — [S-007 Q54]

> "Asking an elf where she'd like to work, and treating the answer as a wish, is not measuring her." — [S-007 Q30]

- **Weak spots.** Q30, Q49, Q54 each put a design in the question (Q-CARRIED); answers are conditional reactions, not endorsements. Q54's premise that "both a veteran setup technician and the Chief Elf say teaching new elves should be counted as real work" cannot be traced to Bram's answers in these transcripts (S-007 Q44 says he would need to see it on paper).

#### 5.7.2 ROUND-2 — 6 answers [GROUP - weaker]
- **Facts / positions.** A lead seeing a returner's history before day one: "No, not as a default"; facts about where someone has been can become a judgement about a person; "If you bring me a design, the Council will read it" [Q26]. The Council formally does not speak for seasonal elves; no routine way to hear them after the contract ends [Q27]. The 2023 Textiles quiz board showed every elf's score in the open with names; taken down within a week; she cannot say what leads did with the scores [Q28] (single speaker, no corroboration). No Council position on returners skipping the classroom; how it is done matters (individual records) [Q29]. Unplanned peer translation could be a workload/fairness matter if it becomes a regular job for the same few, but no elf has raised it [Q30]. Incident review at hall level, grouped, no names is the kind of measure the agreement allows, but a small hall grouped by weeks since start can point at a few elves; wants audience and purpose [Q51].

> "No, not as a default." — [S-008 Q26]

> "The Textiles hall put up a board with every elf's quiz score on it, in the open, where anyone walking past could read it." — [S-008 Q28]

> "Even without names, a small hall grouped by weeks since start can end up pointing at a few elves" — [S-008 Q51]

#### 5.7.3 ROUND-3 — 6 answers (validation round) [GROUP - weaker]
- **Facts / positions (all conditional on reading a design).**
  - Returner hall-preference question with a lead flag "returning elf, asked for this hall": still an individual-level flag; needs rules on use, retention, no effect on rehiring or pay, and plain-words consent [Q1]. She corrected the question: seeing designs first is "a condition, not a courtesy".
  - Station cards with an owner role, review date, anonymous near-miss notes: cards and stations are equipment, not elves, but "anonymous" must be true in practice; a role that quietly becomes one blamed named elf is not fine [Q2].
  - Counting how many elves can run a station alone: in a small hall that is a count of named people; a veteran declaring a successor ready is "one elf deciding another elf's standing" and an individual assessment; needs minimum group size, who sees it, nothing feeding employment decisions, successor can decline [Q3]. No existing minimum group size; the Council would set it [Q4].
  - Returners skipping classroom content: probably wants consultation; the hall must be ready, or it is "not a benefit to the elf" [Q5].
  - Readiness kept as a conversation with a count-only record: moves in the right direction; she will not say it satisfies the Council; the count is still a judgement if the veteran decides who counts [Q30].

> "We do require that it sees a design before anything starts, and that is a condition, not a courtesy." — [S-009 Q1]

> "That is one elf deciding another elf's standing." — [S-009 Q3]

> "I won't make one up in a meeting." — [S-009 Q4]

> "If a returner is sent to the hall in place of the classroom and nobody there has time for them, that is not a benefit to the elf." — [S-009 Q5]

#### 5.7.4 EIR-6 — 2 answers, solo (S-012 §1, 15:49–15:50)
- Does not know how a design reaches the Council or the turnaround; the Council must see a design "before anything starts"; Saga handles the day-to-day relationship and would know [Q1, Q2]. Circular with Saga (see 5.2.4).

> "Seeing it after the fact doesn't count." — [S-012 EIR-6 Q1]

#### 5.7.5 EIR-7 — 3 answers, solo (S-013 §2, 16:50–16:52)
- Two halls' figures side by side: not decided by the Council; she wants to know who the audience is and whether a small hall can point at one person [Q1]. A card showing only the role but a tool keeping the confirmer's name is not anonymous; wants who can look it up, how long, for what; individuals must not be tracked or ranked [Q2]. Inviting an arriving elf to say, only if she wishes, whether she has worked before, with nothing written down, is "a conversation" and not regulated; concern is whether "only if she wished" holds in practice with the lead standing in front of her, and what happens with the answer [Q3].

> "A name kept behind the screen is still a name kept." — [S-013 EIR-7 Q2]

> "we don't regulate conversations" — [S-013 EIR-7 Q3]

- **Eira summary (AI).** Across five sessions she has given **no approval** to any design; she gives conditions. Her tests are repeatable: individual-level vs hall-level; whether "anonymous" survives small groups; role vs named person; consent and no link to contract, rehiring, pay or promotion; design seen before start. One customer; the Council as a body has not been heard.
- **Action items.** Ask the Council (not only the chair) for the minimum group size; `UNKNOWN — needs Council decision, owner Council, per S-009 Q4`.

---

### 5.8 Tove Ambersmith (Head of Quality) — heard only in group rounds

**Background.** Head of Quality: product safety, inspections, recalls [S-002 company.md people table]. Not in the brief's interviewee list [S-001 brief §4]. Four answers total.

#### 5.8.1 ROUND-2 — 2 answers (Q39, Q40) [GROUP - weaker]
- **JTBD (AI).** Ensure nothing leaves the Depot without a Quality release; avoid taking ownership for unrelated floor material.
- **Facts.** No step where Quality reviews station cards before they go up; cannot say if cards count as station instructions [Q39]. Cannot say how a board revision reaches the bench; has not heard that revisions arrive without warning [Q39] (Q-CARRIED the claim). Cannot confirm or dispute Elf People's 58%; no monthly reject or failed-release breakdown; would not tie an October rise to new elves without data [Q40].

> "I don't know of a step where my people review them before they go up, and I won't claim one exists." — [S-008 Q39]

> "I wouldn't tie any rise in October to new elves without seeing it." — [S-008 Q40]

#### 5.8.2 ROUND-3 — 2 answers (Q6, Q7) [GROUP - weaker]
- **Facts / refusals.** Station cards "aren't something I've been told is ours"; cannot say who writes or checks them; nobody has asked Quality to do it; will not say who should own the check ("question about responsibility") [Q6]. If a card is wrong and an elf is hurt she wants to know quickly [Q6]. Does not know who decides a board revision, whether a design team exists, or who heads it; a changed board matters to Quality for batch release [Q7].

> "I won't say who should own that check." — [S-009 Q6]

> "I won't invent a name or a department." — [S-009 Q7]

- **Weak spots.** All four questions carried claims. Q6 said "the Head of Workshops both told us nobody checks a station card"; Bram's answers in S-008/S-009 say he does not know who writes or checks cards, not that nobody checks (S-009 Q8). The quality-side 58% cannot be corroborated. `UNKNOWN — needs the unit that decides board revisions (Workshops/engineering); nobody heard owns it.`

---

### 5.9 Edwin Ledgerwood (CFO) — heard only in a group round

**Background.** Budget and purchasing approvals [S-002 company.md people table]. Two answers (ROUND-3). On 11 December the platform answered instead of him [S-012 HOST-4 Q1].

#### 5.9.1 ROUND-3 — 2 answers (Q24, Q25) [GROUP - weaker]
- **JTBD (AI).** Keep spend within rules and force proposals to show total cost and who pays next year.
- **Facts / positions.** New spending over €50,000 needs his approval, over €500,000 Santa's; below €50,000 "it doesn't come to me", he has no rule on who signs and assumes the owner of the budget decides [Q24]. He would want total cost (not just first build), what it replaces or saves, and who pays next year [Q24]. He has seen no Finance figure for veterans' lost October output and nobody linking it to December overtime; the 410,000 hours are in ElfHR; the 30% is Bram's estimate "as far as I know"; he could price overtime hours if given the mix of who worked them [Q25].

> "Under €50,000, it doesn't come to me." — [S-009 Q24]

> "a link between the two is a claim, not something Finance has checked" — [S-009 Q25]

> "I'd also want to know who pays for it next year." — [S-009 Q24]

- **Weak spots.** Q25 supplied both figures and described them as the "December" total, while the organiser record is overtime in the halls for **1–15 December** only [S-001 brief §5; S-012 SAG-5 Q5]. The €500,000 line was added by Edwin himself, not carried by the question.
- **Action items.** Whether already-rostered veteran hours count as "new spending" is `UNKNOWN — needs Edwin/Finance` (Santa could not say, S-012 SAN-3 Q5; the host said nothing it holds says how rostered hours are costed, S-012 HOST-4 Q1). Who funds below €50,000: UNKNOWN (Santa, Bram, Edwin, Pip all could not say).

---

### 5.10 Helga Vinter (Data Protection Officer) — heard only in a group round

**Background.** Children's Data Charter, approvals for any new use of family data [S-002 company.md people table]. One answer.

#### 5.10.1 ROUND-2 — 1 answer (Q42) [GROUP - weaker]
- **JTBD (AI).** Keep family data inside the North Pole data centre and out of unapproved uses.
- **Facts / positions.** Any new use of family data, including sending it to an external service, needs her written approval; data stays in the North Pole data centre unless she approves otherwise [Q42]. Charter tests: collect only what is needed to deliver a gift, with a parent's consent, keep no longer than two seasons [Q42]. Previous hall and preferred language are elf records, not family data; Elf People and the Works Council decide, "as I understand it" [Q42]. She has not been asked and would not invent a process [Q42].

> "Previous hall and preferred language are elf records, not family data." — [S-008 Q42]

> "because I haven't been asked and I won't invent a process" — [S-008 Q42]

- **Weak spots.** Q42 carried Pip's claim that tools run in the data centre unless she approves; she affirmed it in her own words, so it is partly Q-CARRIED. The scope of "data stays in the North Pole data centre unless I approve otherwise" (family data only or all data) is unstated: `UNKNOWN — needs Helga to say whether it covers elf and Hollow data`. The KB (HEL-01) states she "confirmed the Children's Data Charter covers family data only"; the transcript does not say that (section 7).

---

### 5.11 Mrs. Claus (COO) — heard only in a group round

**Background.** Day-to-day operations across all departments and the season plan; departments report to her except Finance, IT and Data Protection [S-002 company.md people table]. Two answers.

#### 5.11.1 ROUND-3 — 2 answers (Q27, Q28) [GROUP - weaker]
- **JTBD (AI).** Settle cross-department ownership without adding load mid-season.
- **Facts / positions.** A gap between departments would normally land on her desk, but she has no rule for settling whose job it is and "Nobody has brought me station cards or board revision notices as an open question" [Q27]. She will not decide ownership across a table; ownership comes after hearing the people who carry the work [Q27]. To decide she wants: who writes cards and notices today, who reads them at the bench, what has gone wrong when one was out of date, from the halls and from Quality, and what the owner must give up [Q28]. Timing: not this season; "After the Night, once the retrospective has happened" [Q28]; no date promised.

> "Most departments report to me, so a gap between them would normally land on my desk." — [S-009 Q27]

> "Nobody has brought me station cards or board revision notices as an open question" — [S-009 Q27]

> "After the Night, once the retrospective has happened, is when I'd have room to look at it." — [S-009 Q28]

> "I'd want to hear it from the halls and from Quality, not only from one side." — [S-009 Q28]

- **Weak spots.** Q27 said Quality, Workshops and a technician "each told us" that cards and notices belong to nobody in particular. Tove said only that cards are not hers; Bram and Halvard declined to name an owner (S-009 Q6, Q8, Q29). "Belongs to nobody" is the team's inference, not a stated claim by any speaker (AI). The reporting-line sentence restates S-002.
- **Action items.** She is the decision-maker for card/notice ownership and will only look after the retrospective: a Gate-B dependency to state explicitly. S-014's split plan also routes ownership rules to her after January.

---

### 5.12 Juno Brightwater (Data and Reporting Lead) — heard only in a group round

**Background.** Reporting team of 3, nightly exports, weekly season report [S-002 company.md people table]. Two answers.

#### 5.12.1 ROUND-2 — 2 answers (Q37, Q38) [GROUP - weaker]
- **JTBD (AI).** Deliver the weekly season report within a fixed capacity.
- **Facts.** The weekly report is hand-built from LISTA, FORGE, StockKeeper and the Family Help Desk; two people about two days a week, October to December; ElfHR is not a source, so early leavers, onboarding and overtime are not in it [Q37]. She cannot say if anyone asked for onboarding results hall by hall, or if her team ever had a one-off ElfHR, incident-log or exit-survey export; she has not compared hall codes [Q37, Q38]. There is no shared identifier across systems [Q38] (also stated in S-002 company.md §5, so not independent).
- **Requires / refuses.** "Right now my team has no slack in the season" [Q37]. Will not invent cases [Q37, Q38].

> "The weekly season report is built by hand from exports of LISTA, FORGE, StockKeeper and the Family Help Desk." — [S-008 Q37]

> "Right now my team has no slack in the season." — [S-008 Q37]

> "There's no shared identifier between our systems, so I wouldn't assume they match." — [S-008 Q38]

- **Weak spots.** Q37 opened with Saga's description of her report; Q38 named the sources. Pip's later agreement (S-008 Q52) was Q-CARRIED from her answer.
- **Open.** Off-season capacity of her team: `UNKNOWN — not asked`.

---

### 5.13 Greta Nordberg (Head of Inventory and Procurement) — heard only in a group round

**Background.** Central Depot, suppliers, stock levels [S-002 company.md people table; S-008 Q47]. Asked as "whoever heads the Depot", not by name. Two answers.

#### 5.13.1 ROUND-2 — 2 answers (Q47, Q48) [GROUP - weaker]
- **JTBD (AI).** Run the Depot on StockKeeper; no stake in classroom onboarding.
- **Facts.** The Depot runs on StockKeeper and hubs keep stock in spreadsheets [Q47]. She has nothing written down or measured about a new seasonal elf's first week at the Depot and cannot say what goes wrong [Q47]. She cannot name an owner or training step after the classroom; as far as she knows the three days contain nothing specific to StockKeeper or the hub spreadsheets; somebody on the Depot floor or a hub would see it more closely [Q47, Q48].

> "I can't give you a proper picture of a new seasonal elf's first week there, because I haven't got that written down or measured." — [S-008 Q47]

> "I can't point you to a named person for that, and I don't have a training step in front of me." — [S-008 Q48]

- **Weak spots.** Her answers are "I don't know". Saga's later Q54 answer was Q-CARRIED from Greta's, so the two are not independent. The ~3,600 elves working outside the halls have **no first-hand voice** in any transcript (UNKNOWN — needs a Depot or hub lead and a Letters Office/Family Relations lead; not on the platform roster).

---

## 6. AI-flagged contradictions and weak spots

### 6.1 Answers carried by the question (Q-CARRIED)
1. **Sponsor never confirmed the top three problems.** The three problems were the team's framing; Santa declined to rank or confirm [S-008 Q57–Q60].
2. **Saga's figures.** 14% early leavers was in the Q9 question; 30% language in the Q37 question; 900 in the Q38 question and 1,900 / 9-of-14 in the Q55 question (Saga had given 1,900 and 9-of-14 in her earlier solo session S-006, so Q55 repeats her own words). Only the 900 (Q31) and the about-a-third-phoned figure were volunteered first [S-007].
3. **Bram: "full pair of hands."** The Q12 question stated the premise; Bram's own contribution is the 2 weeks and the 30% [S-007 Q12].
4. **Pip: floor has no terminals.** Pip adopted it ("news to me"); he provided no IT-side confirmation, and in ROUND-2 he cannot say what devices are on the floor [S-007 Q24; S-008 Q21]. The claim stands on Mira [S-007 Q21] and Halvard [S-008 Q34] only.
5. **Edwin: both figures were supplied**, and "December" misstates the 1–15 December window [S-009 Q25].
6. **Mrs. Claus: "belong to nobody in particular"** overstates what Tove, Bram and Halvard said [S-009 Q27].
7. **Tove (R2 Q39, R3 Q6)**: the account that nobody checks a card came from the question; the attribution to Bram is not supported by his answers in these five files (Halvard did say "Mostly nobody" [S-008 Q32]).
8. **Halvard R2 Q44**: question said no other hall writes questions down; Bram said he did not know [S-008 Q8].
9. **Eira R1 Q30, Q49, Q54; R2 Q26, Q51; R3 Q1–Q5, Q30; EIR-7**: every answer is a reaction to a design the team wrote; none is an approval. Her R3 Q1 text corrects a question premise ("I haven't said the Council reads a design before saying anything") [S-009 Q1].
10. **Helga: Pip's data-centre claim** was in Q42 and she affirmed it [S-008 Q42]. **Juno**: Q37/Q38 carried the description and source list. **Saga R2 Q54**: carried Greta's answer.

### 6.2 Possible echo of an earlier speaker in the same chat
- Halvard's "Glowbot board" (R3 Q18) follows Bram's (R3 Q9) and does not appear in the other four transcripts. Halvard's later solo answer also names a Glowbot [S-013 HAL-6 Q1], which weakens but does not remove the concern.
- Halvard's "who carries the blame" (R3 Q29) follows Bram's identical phrase (R3 Q8).
- Saga R3 Q13 (Works Council + hall readiness) follows Eira R3 Q5 and the Bram R3 Q26 question wording.
- Saga R2 Q54 follows Greta's answer; Pip R2 Q52 follows Juno's.
- Cleared: Saga R1 Q55 and Pip R1 Q26 both say a three-month notice and no handover, but the earlier solo transcript S-006 holds both statements (outside this file's scope), so no echo conclusion is drawn here.

### 6.3 Self-contradictions and cross-session inconsistencies
| # | Speaker | A says | B says | Note |
|---|---|---|---|---|
| 1 | Mira | R2 Q2: "I didn't want to be difficult", did not tell hall | R3 Q21: "I had to keep saying" it; MIR-5 Q1: said it, "nothing official changed" | Three different accounts of the same morning |
| 2 | Bram | R2 Q6: PDF shows "a station or team" | BRA-5 Q4: shows elf, hall/team, shift; not station | Roster content is unresolved |
| 3 | Bram | R1 Q11: "half my returning elves are in someone else's hall" | R3 Q26: "Half of mine, I'm told" | Confidence softens; Saga's 45% is across NPE, unit differs |
| 4 | Pip | R1 Q48: will not say whether a hall lead can edit | PIP-5 Q1: "Anyone with a login can edit most pages" | Hollow permission model unconfirmed |
| 5 | Halvard | R1/R2: "the row" | HAL-5 Q1: "We don't really work in rows" | Wording leakage from question |
| 6 | Halvard | R1 Q17 tells a near-miss morning | R2 Q50 does not recall it | Single uncorroborated recollection |
| 7 | Saga | R1 Q60: five days for everyone; SAG-6 Q1: late starters need more than one day | R3 Q13: open to shortening returners' content | And contradicts Mira (R2 Q45) who calls most of it waste |
| 8 | Eira / Saga | EIR-6 Q2: Saga knows how a design reaches the Council | SAG-5 Q7: "Eira could tell you how they handle it" | Circular referral |
| 9 | Platform | R2 Q41 lists Juno, Tove, Helga as askable | HOST-4: Edwin "isn't one of the people you can interview"; S-009 had him answer | Roster rule inconsistent |
| 10 | Eira | R1 Q30: asking a preference "is not measuring her" | R3 Q1: same preference plus a lead flag is "still an individual-level flag" | Different designs, not strictly a contradiction |

### 6.4 Single-speaker or single-customer claims
- **Saga alone:** 45% same hall/team, 14% early leavers, about a third phoned, 900 late starters, 30% non-EN/DE, extract approval [S-007; S-009 Q12, Q23; S-012 SAG-5]; the 58% of incidents is attributed to her only inside questions here [S-007 Q14; S-008 Q40].
- **Bram alone:** 30% veteran output loss while shadowing, labelled "my own number" [S-007 Q12]. Edwin: "Bram's estimate" [S-009 Q25].
- **Halvard alone:** the 1,100-mark tally, the near-miss morning, "sound" as the key unwritten skill, the card workflow (handwrite, laminate) [S-007 Q17, Q45; S-008 Q35; S-013 HAL-6 Q1].
- **Eira alone:** 2023 Textiles quiz board; her reading of the Council's conditions [S-008 Q28].
- **Pip alone:** the 2025 audit figures (61%, about 1,400) [S-007 Q24].
- **Mira alone:** every newcomer and returner experience; she is also the only voice for the friend-left-in-week-two story (hearsay) [S-007 Q20].
- **Restating organiser documents (not independent):** 38%, 98%, 410,000, "no shared identifier", Works Council rules, Season 2027 timeline, department reporting lines, the note that previous hall is often empty [S-001; S-002].
- **Missing voices:** night-shift lead (platform: not on offer, S-008 Q41), first-time seasonal elves, hall leads, Depot/hub/Letters Office/Family Relations frontline, Council members besides the chair, Quality floor inspectors.

### 6.5 Positive reliability signals
- Respondents corrected question premises: Bram on "spring" [S-007 Q11], Mira on the ribbon fold [S-007 Q53], Halvard on the story [S-008 Q50] and on "rows" [S-012 HAL-5 Q1], Eira on the design-first claim [S-009 Q1], Bram on 9-of-14 and the 58% [S-007 Q36, Q14].
- Frequent, specific "I won't guess" refusals (Saga, Pip, Greta, Tove, Edwin, Helga). Treat refusals as evidence of what is *not known inside NPE*: `UNKNOWN — needs data owner`.

---

## 7. Where the derived knowledge base disagrees with, or overstates, the transcripts

1. **HEL-01 (Helga).** KB says Helga "confirmed the Children's Data Charter covers family data only". The transcript has her stating her remit is the Charter, any new use of family data needs her written approval, and that previous hall and preferred language "are elf records, not family data" [S-008 Q42]. She never says the Charter or her data-centre rule is limited to family data. Mild overreach in KB; the S-002 reading is also silent.
2. **KB row scope.** All other ROUND-1..3 rows compared (97) are consistent with the transcripts at the level of statements checked; the KB limitation cells already flag most of the Q-CARRIED problems named in section 6.1 (e.g. EDW-02, MRS-01, TOV-01..03, BRA-10, SAG-25, PIP-11, HAL-24, HAL-26, HAL-27). The 11-December rows were not individually compared.
3. **KB-only evidence.** KB MIR-12 says Mira earlier (solo MIR-1) said some returners message each other; that session is not in the five files read here, so the conflict with S-008 Q3 is reported from the KB only.
4. **Standing of the group-only heads.** The KB profile (Tove, Edwin, Helga, Mrs. Claus, Juno, Greta: the KB wording that they were heard only in group rounds) agrees with the transcripts.

---

## 8. Open questions, UNKNOWNs and suggested follow-ups (AI)

| # | Item | Status | Needed from |
|---|---|---|---|
| 1 | Who owns station cards and board-revision notices | UNKNOWN — nobody heard claims it (Tove, Bram, Halvard, Mrs. Claus, Santa) | Mrs. Claus after the retrospective [S-009 Q28]; Bram for one-hall trial [S-012 SAN-3 Q2] |
| 2 | Who decides a board revision and who tells the hall | UNKNOWN [S-009 Q7; S-008 Q43] | Workshops/engineering owner (not identified) |
| 3 | Minimum group size for hall/role-level figures | UNKNOWN — Council to set [S-009 Q4] | Works Council |
| 4 | How long a design takes to get a Council answer; the route | UNKNOWN [S-012 EIR-6 Q1; SAG-5 Q7] | Council/Elf People (circular) |
| 5 | Written approval wording for the 2025 extract and who may use it | UNKNOWN [S-012 SAG-5 Q2] | Saga |
| 6 | Whether veterans' rostered hours count as new spending; who funds under €50,000 | UNKNOWN [S-012 SAN-3 Q4–Q5; BRA-5 Q1] | Edwin / Finance |
| 7 | Cost of an hour (permanent/seasonal) | UNKNOWN [S-012 SAG-5 Q6] | Finance |
| 8 | Overtime split by permanent/seasonal and by hall | UNKNOWN — never pulled [S-012 SAG-5 Q5] | Saga's team after 24 Dec |
| 9 | Which devices exist on the hall floor and break areas | UNKNOWN [S-008 Q21; S-007 Q42] | Hall leads / Bram |
| 10 | Can a hall lead edit Hollow pages | UNKNOWN (conflicting) [S-007 Q48; S-013 PIP-5 Q1] | Pip |
| 11 | How the ~3,600 elves outside halls learn | UNKNOWN [S-007 Q7; S-008 Q47, Q48, Q54] | Depot/hub/Letters Office/Family Relations frontline |
| 12 | Night-shift handover and cover | UNKNOWN [S-007 Q18; S-008 Q41] | Night lead (not on platform roster) |
| 13 | Share of ElfHR previous-hall blanks | UNKNOWN — not counted [S-009 Q12] | Saga's team |
| 14 | Scope of Helga's data-centre approval (family only?) | UNKNOWN [S-008 Q42] | Helga |

**Assumptions to log (not logged by this task).** A-candidate 1: respondents are chat-simulated and have no cross-chat memory (inferred from S-008 Q50). A-candidate 2: Mira is likely a non-English/non-German first-language speaker (inferred from S-009 Q21, S-013 MIR-5 Q4). A-candidate 3: Saga's 14% and 45% reflect one anonymised extract, unreproduced.

---

## 9. Verification note

Every blockquote in section 5 and the quotes in sections 6–7 were machine-checked as exact substrings (after normalising quote marks and whitespace) of the cited answer in `inputs/raw/transcripts/` at the cited Q-location. Nothing under `inputs/raw/` was edited.

---

## 10. Ten most decision-relevant insights

1. The only seasonal-elf account (Mira, n=1) says a returner gets the first-timer welcome and the same three days; Saga independently confirms ElfHR treats each contract as a new hire and the roster rule ignores previous hall, with about 45% back in the same hall/team (Saga alone).
2. Nobody heard owns station cards or board-revision notices; Tove, Bram, Halvard, Mrs. Claus and Santa all decline or do not know, and Mrs. Claus will only look after the retrospective.
3. Santa has not validated the team's top three problems or any success test, and says nobody measures time to work unaided today.
4. The Works Council (Eira) has approved no design; she gives repeatable conditions: hall/role level only, design seen first, no named-person count in small groups, no link to contracts/rehiring/pay, voluntary, minimum group size not yet set.
5. Veterans' teaching time is invisible in FORGE and rosters; Bram wants output lost versus gained before planning hours, Halvard will teach if it is a counted roster line with cover; the 30% and 410,000 hours are unlinked and uncosted (Edwin).
6. A digital-only channel does not reach the floor: no terminals, phones locked away (Mira, Halvard); The Hollow has about 1,400 ownerless pages and Pip cannot map floor devices, so paper cards and sheets remain the realistic channel.
7. Hard constraints: freeze sign-off (Pip plus Mrs. Claus) for LISTA, FORGE, StockKeeper, Compass (ElfHR not listed); run beside systems in the data centre; Edwin above €50,000, Santa above €500,000; budget decided in February; who pays below €50,000 is unknown.
8. Late starters (about 900, one-day course) trace to hall headcount arriving in September after the FORGE plan; Saga and Bram agree on the timing, but the causal link is Saga's opinion.
9. Evidence is thin on the floor: one returner, one setup technician, no hall leads, no first-timers, no night shift, no frontline outside halls; most numbers are single-speaker (Saga, Bram, Halvard) and several answers were carried by the question.
10. Classroom length is contested between customers (Saga wants five days and a longer late-starter course; Mira found only the safety video worth repeating), so changing returners' classroom time also needs Works Council consultation and receiving halls ready.
