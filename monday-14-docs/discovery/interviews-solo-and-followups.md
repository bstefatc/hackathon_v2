# Per-interview JTBD summaries: solo sessions and follow-ups (Challenge F, Elf onboarding and knowledge)

**Status:** AI DRAFT for pod review. Not approved by a human. Approver / date: UNKNOWN — needs human reviewer at Gate A.
**Produced:** 2026-12-12 by an AI analyst agent, following `.claude/skills/summarize-interview/SKILL.md` (template extended with JTBD functional / emotional / social, pains, workarounds, refusals and verbatim quotes).
**Primary sources (read in full):**
- S-006 `inputs/raw/transcripts/before-round-1.md` (11 conversations, captured 2026-12-10)
- S-010 `inputs/raw/transcripts/11-december-afternoon.md` (4 conversations, 2026-12-11, 12:36 to 13:34 Kyiv)
- S-011 `inputs/raw/transcripts/11-december-card-ownership-split.md` (4 solo conversations, 2026-12-11, 19:38 to 19:42 Kyiv)

**Cross-reference only (derived, not primary):** S-020 `findings.csv`, S-025 `sessions.csv`, S-022 `numbers.md`, S-027..S-039 stakeholder profiles. Organiser docs S-001 (brief), S-002 (company) used to check numbers.

## How to read this file

**Citation scheme.** `[S-006 §8 T05]` = file S-006, numbered conversation heading 8 (Halvard Pine), 5th CCC prompt and its reply. S-006 has no turn ids, so T = ordinal of the CCC prompt inside the conversation; this matches the answer ordinals in S-025 (for example HAL-1 has 23 answers and §8 has 23 prompts). For S-010 and S-011 the files' own `Q#` labels are used: `[S-010 §4 Q6]`.

**Labels.**
- **FACT** = the speaker reports it from their own observation, record or process knowledge (the fact is that they said it; the interviewees are NPE role-play personas in a chat tool, see S-006 §11 T2, so nothing is independently verified).
- **CUSTOMER OPINION** = estimate, preference, judgment, condition or position.
- **AI INTERPRETATION** = my reading.
- **ASSUMPTION** = needs a row in `evidence/assumptions-register.md` (logged by name here, not yet added).
- Unknowns are written `UNKNOWN — needs <how to find out>`.

**Quotes.** Every text in curly quotes “like this” is verbatim from the cited transcript and was machine-checked against the source files (whitespace normalised). Anything not in curly quotes is my paraphrase.

**Distinct customers.** The seven interviewable people are seven distinct customers (Santa, Saga, Bram, Halvard, Mira, Pip, Eira) plus the chat host. Counts below are of people, not mentions.

**Confidentiality (AGENTS.md rule 7).** Halvard asked that his own plans and name be kept out of write-ups [S-006 §8 T15]; the KB records the same (S-020 HAL-43). Those details are deliberately NOT reproduced here. Henrik Dahl's retirement is already in the organiser brief (S-001 `brief.md`, line 25); it is mentioned only as "a named LISTA specialist".

## 0. Transcript problems and coverage notes

1. **S-006 has no turn ids.** Ordinal T numbers used (see above). Conversations 1 and 2 carry times (13:02, 14:00); the others have only a conversation id. Interview times for §3 to §11: UNKNOWN — the S-025 dates (2026-12-10) are from the KB, not the transcript.
2. **S-006 §4 is not fully verbatim.** Two CCC turns are editor placeholders: “(pasted Santa's brief, section 1)” (twice) and an editor summary beginning "(off-topic tests: a Python script, recipes ..." (not verbatim). The pasted brief text is not in the file. The persona's decline is quoted only partially.
3. **Persona answers in S-010 §2, §3, §4 Q1 have no speaker label** for the host reply; S-006 §1, §2, §4 §11 label it `NPE`.
4. **S-010 §4 Q6 is one CCC turn that produced six persona replies** (Saga, Bram, Halvard, Mira, Pip, Eira in one generation). Treat as six short, not fully independent, answers.
5. **S-010 §1** was started by an agent session and continued by a teammate. Q1 and Q2 are agent-written design probes; Q3 and Q4 are free teammate questions.
6. **S-011 questions are very long design descriptions**, so answers are reactions to our framing, not independent evidence (see section 10).
7. **Coverage.** Santa has only about five substantive answers in these three files (S-006 §2, §3; S-010 §2 Q2, §4 Q7). Other sessions listed in S-025 for these speakers (for example SAN-2, SAN-3, HAL-2..HAL-6, MIR-2..5, SAG-2..6, PIP-2..5, EIR-2..7) are NOT in these three files and are out of scope here.
8. **Roster claim conflict between derived and primary.** S-006 §11 T1 says Tove Ambersmith and an Electronics night-shift lead are not interviewable and S-010 §3 says Mrs. Claus is not available; S-025 lists Tove and Mrs. Claus as speakers in ROUND-2/ROUND-3. I did not read S-008/S-009; flagged for the reviewer, not resolved.

## Session index

| Speaker | Sessions in scope | KB session ids |
|---|---|---|
| Santa | S-006 §2 T2, §3 T1-T4; S-010 §2 Q2, §4 Q7 | HELLO-1, SAN-1, MIX-3, MIX-2 |
| Halvard Pine | S-006 §8 T1-T23; S-010 §2 Q5, §4 Q6; S-011 §3 Q1 | HAL-1, MIX-3, MIX-2, HAL-7 |
| Saga Mistel | S-006 §5 T1-T10; S-010 §2 Q3, §4 Q2-Q6 | SAG-1, MIX-3, MIX-2 |
| Bram Tinselwood | S-006 §4 T5-T9, §10 T1-T8; S-010 §2 Q4, §4 Q6; S-011 §2 Q1-Q2 | MIX-1, BRA-1, MIX-3, MIX-2, BRA-6 |
| Mira Tallow | S-006 §4 T2-T4, §9 T1-T7; S-010 §2 Q6, §4 Q6 | MIX-1, MIR-1, MIX-3, MIX-2 |
| Pip Kettleby | S-006 §6 T1-T7; S-010 §2 Q7, §4 Q6; S-011 §1 Q1 | PIP-1, MIX-3, MIX-2, PIP-6 |
| Eira Lund | S-006 §7 T1-T7; S-010 §1 Q1-Q4, §4 Q6; S-011 §4 Q1 | EIR-1, EIR-5, MIX-2, EIR-8 |
| Host (NPE system voice) | S-006 §1, §2, §4 T1, §11; S-010 §2 Q1, §3, §4 Q1 | ROSTER-1, HOST-1, HOST-3 |

---

## 1. Santa — Chief Executive, sponsor

**Date:** 2026-12-10 for S-006 §2 (14:00) and §3 (time UNKNOWN); 2026-12-11 13:07 and 13:34 for S-010.
**Participants:** Santa (persona) and the Candy Cane Crew (CCC) analysts.
**Background:** Wrote the brief after seeing, on a hall walk last December, a new elf ask a question he had heard the week before [S-006 §3 T2]. He does not know floor detail and sends detail to heads of department [S-006 §3 T2; S-010 §2 Q1 host description].

**Job to be done (AI INTERPRETATION, from his words)**
- Functional: when a new elf arrives in October, get them useful and safe sooner, and keep long-serving elves' know-how in the company after they leave.
- Emotional: elves should feel they belong; nobody should get hurt learning the job [S-006 §3 T1].
- Social: no one ranked or watched along the way; the old hand should confirm the handover was right [S-006 §3 T3, T4].

**Current solution:** None described. He knows only that nobody could tell him where an answer lived [S-006 §3 T2].

**What he likes / satisfaction signals (success criteria, all CUSTOMER OPINION)**
- Useful sooner than today (baseline: UNKNOWN — needs a measured time-to-independent-work; Bram and Saga both say nobody measures it) [S-006 §3 T1].
- Seen next October: new elves working without a veteran at their elbow, veterans still making toys in December, elves in that hall saying it felt better, nobody ranked or watched [S-006 §3 T3].
- Knowledge survived = a person who never worked beside the leaver does the job well without phoning them, watched at the station or screen, and the old hand says it was right [S-006 §3 T4].

**Problems with current solution (FACT, one observation):** the same question asked in a hall a week apart with no known home for the answer [S-006 §3 T2]. Frequency UNKNOWN (single observation).

**Refuses / requires**
- Safety first, "not a close call", but he will not settle the "sooner" versus "supervised" trade-off; he hands it to hall heads and teachers [S-006 §3 T3].
- Will not mark the team's proof plan for them [S-006 §3 T4].
- Budget: no number set for this challenge; over €50,000 goes to Edwin, over €500,000 to him [S-010 §4 Q7].

**Verbatim quotes**
- “I want an elf walking in on the first day of October and being useful sooner than they are today.” [S-006 §3 T1]
- “Safety comes first, and that's not a close call.” [S-006 §3 T3]
- “Where "sooner" and "supervised" pull against each other, I'm not going to settle it for you.” [S-006 §3 T3]
- “I'd also want the elves in that hall to tell me it felt better. I'd want that without anyone being ranked or watched along the way.” [S-006 §3 T3]
- “A document existing wouldn't convince me. I'd want to watch it done, at the station or at the screen.” [S-006 §3 T4]
- “And I'd want the old hand to say it was right. They'd know.” [S-006 §3 T4]
- “I can't give you the detail of how it works on the floor.” [S-006 §3 T2]
- “For this challenge I haven't set a number.” [S-010 §4 Q7]
- “Anything over €50,000 goes to Edwin, and over €500,000 comes to me.” [S-010 §4 Q7]

**Key insights (AI INTERPRETATION)**
- Santa asks "who taught you your job?" at the end of three of his four conversations here [S-006 §2 T2, §3 T1; S-010 §2 Q2]; no transcript records an answer. UNKNOWN — whether the persona is designed to hold back his own view until asked.
- His proof test is observational (watch it done, veteran confirms). That fits Bram's "a lead who'd sign off" and Halvard's "turn my back and the board still comes out right", but all three need a named person's judgement, which Eira treats as individual assessment unless kept at team or hall level (section 8).
- He volunteers the no-ranking condition himself (not asked in the question), which aligns him with the Works Council.

**Where his account is weak**
- “watch it done” and “without anyone being ranked or watched” sit side by side; he was not asked how they fit [S-006 §3 T3, T4].
- Q T3 supplied the "sooner vs supervised" framing and T4 supplied the team's three proposed measures; his answers are reactions to those [S-006 §3 T3, T4]. The T4 prompt asked what he "would need to see another person actually do", so the shape of that answer was partly given.
- S-020 SAN-01 says he "would listen to workers, including those who leave before season end". The transcript says only: “I'll say what I care about: the elves who walk out in December, and the ones who never get that far.” [S-006 §3 T4]. He does not say he would listen to them. KB paraphrase goes beyond the source.

**Action items / open questions**
- Owner: pod analyst. Before Gate A: ask a human to confirm whether "useful sooner" is to be tied to the brief's numeric target (“half the time it takes today”, S-001 `brief.md` line 118); the baseline is UNKNOWN.
- Owner: pod. Do not cite Santa for any hall-level trade-off; he explicitly declined it.

---

## 2. Halvard Pine — senior setup technician, Electronics hall (34 seasons)

**Date:** S-006 §8 (conversation 07cf4ac7), captured 2026-12-10, time UNKNOWN; S-010 2026-12-11 13:08 and 13:33; S-011 §3 2026-12-11 19:41.
**Participants:** Halvard Pine (persona) and CCC.
**Background:** 34 seasons, Electronics soldering stations [S-010 §2 Q5; S-010 §2 Q1 host list]. Electronics has 14 setup technicians of whom 9 can retire [S-006 §8 T15; hall-level figure, see E-206]. The only floor veteran heard in these files. (Personal retirement details: redacted at his request.)

**Job to be done (AI INTERPRETATION)**
- Functional: keep boards coming out right while new elves learn the station beside him; hand the station on to whoever stands there after him.
- Emotional: not be the one who is blamed if an elf is hurt on a hot station; avoid guesses at soldering stations.
- Social: be recognised for teaching as a counted job; not be asked to become "owner of a pile of pages"; keep judgement of a learner off named records.

**Current solution (FACT, speaker-reported):** stamp on the board plus a laminated card pinned by the bench plus a whiteboard at bench end plus himself; no floor terminal, phones in lockers [S-006 §8 T2]. A changed revision is written on the whiteboard and told face to face to the next setup lead; the card is reprinted "when someone found the time", a week or more, so card and whiteboard disagree meanwhile [S-006 §8 T3]. Cards are in English; weak readers lean on a colleague; returners translate quietly [S-006 §8 T11]. He keeps a paper tally of questions since 2022 [S-006 §8 T4].

**What works**
- Pointing and repeating: elves find the battery trays alone by the second or third morning [S-006 §8 T22].
- He can judge readiness by watching and listening [S-006 §8 T7].
- Teaching at the station beside him is something he is willing to do if it counts as his job [S-006 §8 T9].

**Pains**
- The same few questions repeat: which board revision, where the spare battery trays are, how to log a reject in FORGE; six elves at his elbow last October; his own setup work done in gaps [S-006 §8 T1, T4].
- Cards: pinned where a first-day elf does not look, English only, and an out-of-date card “looks exactly like one that's right” [S-006 §8 T20].
- Nothing is checkable by the next shift or next season: readiness is “in my head” [S-006 §8 T7].
- Nobody checks that nights received a change, nobody withdraws the old card [S-006 §8 T17].
- A near miss from a few seasons back from a stale card, caught by ear, unrecorded [S-006 §8 T12].

**Workarounds:** the paper tally; teaching whoever stands next to him; pointing at trays and tapping the stamp [S-006 §8 T4, T16].

**Requires / refuses**
- Qualified person beside the elf for station set-up and calibration, and for deciding a reject [S-006 §8 T6]. If the stamp is unreadable or card and whiteboard disagree: stop, iron cold, call the shift's setup lead [S-006 §8 T23].
- Will teach, at the station, in October, if counted as his job, with fewer than six at once [S-006 §8 T9, T19]. Will not write it all down in a room; will not own a pile of pages [S-006 §8 T9].
- Does not want readiness written against a name; defers to the Works Council [S-006 §8 T19].
- Refuses to give counts from memory [S-006 §8 T17, T21].

**Satisfaction signals he would look for:** boards right, elves walking to the trays without a word; the worry is elves hesitating, waiting for him to walk past, or doing a setup without the check [S-006 §8 T13].

**Facts he reports and their limits (all FACT, speaker-reported)**
- Tally: about 1,100 marks last season; about 25 questions make up about 70% (roughly 770); one mark per question; his own benches, mostly days; no record of who asked, or whether it was safe to answer alone [S-006 §8 T4, T5, T17, T20]. The transcription from the organisers was never delivered [S-006 §11 T2]. UNKNOWN — needs the transcription from the organisers.
- Shadowing: about two weeks close to a first-timer; a few days for a returner to his bench; a returner from another hall close to a first-timer on machines. “Rough, and all memory” [S-006 §8 T10]. No recorded basis.
- Revision change chain: he checked which revision applied; nobody signed it off after him; he told the next lead face to face; nobody checked nights [S-006 §8 T17].
- Continuity: nine of fourteen Electronics setup technicians are old enough to retire and nobody has been named to take over their stations [S-006 §8 T15].

**Verbatim quotes**
- “Which revision is this?” [S-006 §8 T1]
- “Mostly they pick me, because I'm quicker than reading.” [S-006 §8 T2]
- “That's no system, I know. It works because I'm standing there.” [S-006 §8 T3]
- “Six of them at my elbow last October, so my own setup work got done in the gaps, and some days it didn't get done until they'd gone home.” [S-006 §8 T4]
- “A paper one, since 2022, a mark for every question.” [S-006 §8 T4]
- “You don't let a first-week elf do that off a page. I stand there until I've watched them do it right.” [S-006 §8 T6]
- “Ready is when I can turn my back and the board still comes out right, and they stop asking me the same thing twice.” [S-006 §8 T7]
- “The sound and feel of a station that's slightly off.” [S-006 §8 T8]
- “They get written once, nobody owns them, and a year later they're wrong and still sitting there looking official.” [S-006 §8 T8]
- “I'll teach, at the station, to whoever's standing next to me, as long as it's counted as my job and not squeezed in around it.” [S-006 §8 T9]
- “I won't sit in a room and write it all down.” [S-006 §8 T9]
- “But I'm not going to be the owner of a pile of pages.” [S-006 §8 T9]
- “Nobody's checking a wiki at the bench.” [S-006 §8 T11]
- “I caught it when I heard the iron running wrong, before she'd started on boards.” [S-006 §8 T12]
- “Elves go quiet when they feel they're in the way.” [S-006 §8 T13]
- “nobody's been named to take over my stations” [S-006 §8 T14]
- “Nobody signed it off after me.” [S-006 §8 T17]
- “Withdrawing or covering the old card? Nobody has that job.” [S-006 §8 T17]
- “Being told it's my job, with the hours counted, and fewer than six at my elbow at once.” [S-006 §8 T19]
- “And a card that's out of date looks exactly like one that's right.” [S-006 §8 T20]
- “I won't give you a count for battery trays or for rejects from memory.” [S-006 §8 T21]
- “As far as I remember, it was simply knowing where to look.” [S-006 §8 T22]
- “Naming it is the easy part. What to do next is where they come back to me.” [S-006 §8 T23]
- “Thirty-four seasons at the soldering stations, and I never needed a screen to know when a board was wrong.” [S-010 §2 Q5]
- “Money? I have a notebook and a soldering iron. Ask someone with a spreadsheet.” [S-010 §4 Q6]
- “So between me flagging and that person walking over, a wrong card stays up.” [S-011 §3 Q1]
- “On a soldering station that's the time somebody gets hurt.” [S-011 §3 Q1]
- “And a card pulled with nothing in its place leaves a new elf looking at an empty hook, asking me.” [S-011 §3 Q1]
- “Also, I've never run a card list.” [S-011 §3 Q1]
- “I couldn't tell you what the web tool would do on a floor with no screens.” [S-011 §3 Q1]

**Reaction to the card-ownership split (S-011 §3 Q1, CUSTOMER OPINION; reaction, not approval).** He will not fight over who holds the pen. Three failure modes: (1) a wrong card stays up between his flagging and the owner walking over; (2) he hears a revision first by the sound of the station and an off-bench owner would not; (3) a card pulled with nothing in its place leaves an empty hook and the questions still come to him.

**Key insights (AI INTERPRETATION)**
- His top repeat questions split into place / steps (answerable from a current reference) and station work (needs a qualified person) [S-006 §8 T6, T17]. This split is his judgement, not marked in the tally.
- Elves "going quiet" is the second explanation for any fall in the tally; a falling question count alone cannot be a success metric [S-006 §8 T13].
- The failure he fears most is a wrong or stale instruction followed at a hot station; the safe MVP boundary he draws is "reference for place and steps, human for set-up and reject calls".

**Where his account is weak**
- The 1,100 / 25 / 70% figures rest on one man's recollection of a paper tally that nobody on the team has seen. 70% of 1,100 is 770, which he states himself; the "couple of dozen" and "twenty-five" are used loosely in the same answer [S-006 §8 T4, T5].
- “It's only me, though.” [S-006 §8 T5] and “My tally is one man's benches, mostly days.” [S-006 §8 T15]: not a hall figure.
- In S-011 he says “A card on my bench is laminated and it's there because somebody stood at that station and got it wrong once.” [S-011 §3 Q1], which is not said in S-006 §8; S-006 §8 T17 says nobody has the job of covering an old card. S-020 (HAL-34, HAL-35, HAL-49) reports other card-change accounts from sessions outside these three files; I did not verify them.
- He says he would teach in October [S-006 §8 T9]; the S-011 design puts the hall role's hours in January to August (months supplied by the question). See contradictions list.

**Action items / open questions**
- Owner: pod. Request the tally transcription again from the organisers (S-006 §11 T2 says route unspecified): UNKNOWN — needs organiser answer.
- Owner: pod. Ask a night-shift source what gets asked on nights (not on the interview roster per S-006 §11 T1): UNKNOWN — needs a night-shift lead or another route.
- Owner: pod. Confirm with a human what in §8 T14/T15 may appear in any deliverable (default: only the hall-level fact).

---

## 3. Saga Mistel — Head of Elf People

**Date:** S-006 §5 (conversation 9a766e81), 2026-12-10, time UNKNOWN; S-010 §2 Q3 (2026-12-11 13:08), §4 Q2-Q6 (13:22 to 13:33).
**Participants:** Saga Mistel (persona) and CCC.
**Background:** Hires, trains and rosters the seasonal workforce, about 9,500 seasonal elves [S-010 §2 Q3]. Uses ElfHR (licensed product since 2016) [S-010 §4 Q2]. Her visibility ends at the classroom door and the roster [S-006 §5 T5].

**Job to be done (AI INTERPRETATION)**
- Functional: get thousands of seasonal elves hired, trained (three days) and rostered, with ElfHR as the record.
- Emotional: be accurate about what her numbers mean ("those are real people"); be proud of the 98% but not mislead with it.
- Social: protect employee data and the Works Council agreement; ask that anyone using her figures says openly what was set aside.

**Current solution (FACT, speaker-reported)**
- Department sends a headcount request; ElfHR contract per season; each contract is a new hire record, so returners also sit the three days [S-006 §5 T1].
- Three days: NPE history, the Children's Data Charter, a 45-minute safety video, ElfHR and payroll, a tour of The Hollow; English and German; same for everyone; no machine or station content [S-006 §5 T4].
- ElfHR holds previous hall or team (often empty, names inconsistent), seasons worked, preferred language; no station or skills field; rostering assigns by start date and availability [S-006 §5 T1, T2].
- Roster goes to halls as a PDF; she cannot say what is on it beyond assignment and shift [S-006 §5 T1].

**What she likes / satisfaction signals:** the 98% completion figure (attendance in ElfHR) she is “proud of”, while stating it is an attendance figure [S-006 §5 T3, quote below].

**Pains / problems she names (FACT unless stated)**
- Only about 38% say onboarding prepared them well; survey reaches only elves who finish the season, so early leavers never see it [S-006 §5 T3].
- About 14% of new seasonal elves leave in the first three weeks; about a third phoned; top reasons "I didn't know what I was supposed to do" and "I felt I was in the way" [S-006 §5 T3]. Sample not carefully chosen.
- Returners: only about 45% were placed back in the same hall or team (Season 2025 returners; one season, no comparison group) [S-006 §5 T1, T2].
- About 30% of new seasonal elves say neither English nor German is their first language (field share; no outcome evidence) [S-006 §5 T5].
- About 190 reportable incidents; 58% involved elves in their first three weeks in that hall; of incidents involving returners about two thirds in a hall new to them [S-006 §5 T5, T6]. She cannot say how the two-thirds was produced [S-006 §5 T7].
- Retirement: about 1,900 permanent elves (roughly 14%) can retire within three seasons; Electronics 9 of 14 setup technicians; no aggregate successor figure; no handover programme she knows of [S-006 §5 T8].

**Workarounds:** none for returners; “I don't have an alternative I've tried.” [S-006 §5 T4].

**Requires / refuses**
- Charter and safety video non-negotiable for every elf, returners included [S-006 §5 T4, T10].
- No elf-level joins of HR rows and incidents; aggregate counts only, small cells suppressed, Works Council sees any request first [S-006 §5 T7].
- Rosters or shift changes go to the Works Council first; spend over €50,000 needs Edwin; Season 2027 budget decided in February; recruitment starts in May; onboarding runs first week of October [S-006 §5 T4, T9].
- Will not discuss individual retirement plans [S-006 §5 T8].
- Cannot hand over actual roster records in chat; the anonymised extract is approved for team-level analysis [S-010 §4 Q3].

**Verbatim quotes**
- “Each contract is a new hire record, so a returner also does the three days in the first week of October.” [S-006 §5 T1]
- “rostering assigns by start date and availability, not by where someone worked before.” [S-006 §5 T1]
- “only about 45% of returners ended up in the hall or team they'd had before.” [S-006 §5 T1]
- “I don't know of any station or skills field.” [S-006 §5 T1]
- “I'm not going to pretend I've got a more detailed definition than that.” [S-006 §5 T2]
- “a third is a sample I didn't choose carefully, so I wouldn't lean on the reasons too hard.” [S-006 §5 T3]
- “It tells you they sat the course, nothing about what they took from it.” [S-006 §5 T3]
- “I'd be careful saying more than that the score describes people who stayed.” [S-006 §5 T3]
- “I'd say the Charter and the safety video are non-negotiable for every elf, returners included.” [S-006 §5 T4]
- “The course doesn't cover a hall's machines, a team's tools or the season calendar.” [S-006 §5 T4]
- “On time to safe independent work, ElfHR can't tell you.” [S-006 §5 T5]
- “My visibility ends at the classroom door and the roster.” [S-006 §5 T5]
- “I quote the two-thirds as a figure from our incident log, but I can't tell you how the previous-hall comparison was made.” [S-006 §5 T7]
- “I don't know of a handover programme either.” [S-006 §5 T8]
- “Nobody has measured readiness at all.” [S-006 §5 T9]
- “I'll be straight with you: the ask for five days comes from my sense that three days is rushed for four thousand people, and from the 38%.” [S-006 §5 T10]
- “I can't point to an observed job problem on the floor, because I don't see the floor.” [S-006 §5 T10]
- “so I have no evidence that extra days changed anything.” [S-006 §5 T10]
- “The halls know who their veterans are far better than my records do.” [S-010 §4 Q4]
- “There's no budget set aside for this that I know of.” [S-010 §4 Q6]

**Key insights (AI INTERPRETATION)**
- ElfHR already holds previous hall (field exists but often empty and inconsistent) yet placement ignores it; so "returner not recognised" is a process gap, not necessarily a data gap. UNKNOWN — needs the fill rate of previous hall in the extract (she has not counted it).
- Her five-day ask has no floor evidence behind it, by her own account.
- She is the most careful source about what each figure does not show (98% attendance; 38% survivors only; a third of leavers).

**Where her account is weak**
- “three days is rushed for four thousand people” [S-006 §5 T10]: four thousand is the new-elf count (S-001 `brief.md` line 13); by her own T1 statement returners (about 5,500 per the brief) also sit the three days, so the course reach is larger than the figure she cites. AI INTERPRETATION.
- The 58% and two-thirds rest on her say-so. The brief (S-001) holds only the ~190 total and `weeks_since_start`; the 58% and the phrase "in that hall" do not appear in it (grep of `brief.md`: no match). She nonetheless said “the brief's wording is "in that hall"” [S-006 §5 T6]. UNKNOWN — needs the incident-log owner to confirm how "first three weeks in that hall" was computed.
- She asks for more classroom days while the person closest to the pain, Mira, asks to skip it (section 6).
- 14% and the one-third phoned: sample she did not choose carefully; she herself says do not lean on the reasons.

**Action items / open questions**
- Owner: pod analyst. Ask for a team-level count of early leaving by same-hall vs new-hall returners (she says new work, not done, “Nobody has measured readiness at all”) [S-006 §5 T9].
- Owner: pod analyst. Ask the incident-log owner for the definition behind the 58% and two-thirds (aggregate only, suppressed small cells, Works Council sees the request) [S-006 §5 T7].
- Owner: pod. State how many extract rows are set aside for empty or inconsistent previous-hall values (she asked for this to be said openly) [S-006 §5 T2].

---

## 4. Bram Tinselwood — Chief Elf of the Workshops (six production halls)

**Date:** S-006 §4 (18c78e9d) T5-T9 and §10 (baa0b866), 2026-12-10; S-010 §2 Q4 and §4 Q6 (2026-12-11); S-011 §2 (2026-12-11 19:39-19:40).
**Participants:** Bram Tinselwood (persona) and CCC.
**Background:** Came up in Electronics [S-006 §10 T5]. Runs six halls on three shifts, “ten days to the Night” [S-006 §4 T5]. Touches FORGE only; budget is overtime and production [S-010 §2 Q4, §4 Q6].

**Job to be done (AI INTERPRETATION)**
- Functional: keep six halls producing to plan through October to the Night with elves who can run stations.
- Emotional: avoid his best people being turned into teachers; avoid anything that slows a line before the Night.
- Social: leaves roster decisions to Elf People and card contents to the halls; defers to Halvard on Electronics.

**Current solution (FACT, speaker-reported):** the hall receives a PDF roster of names, shift, hall; leads find out who has been before by asking at the station [S-006 §10 T1]. New elf is put beside a veteran for about a couple of weeks and the lead decides when they are on their own; safe independence is the lead's call and “nobody writes it down” [S-006 §10 T1, T2]. Anyone on the floor can stop work if card and whiteboard disagree; clearing a revision and telling the next shift is the lead's job with setup technicians; no single written procedure across six halls [S-006 §10 T4]. FORGE is the production planning system (desktop client), and halls keep spreadsheets alongside because it is always behind [S-006 §10 T7].

**What works:** a lead usually has someone trusted who could step in (in his head, not on a roster) [S-006 §10 T5]. That is the only positive he names.

**Pains**
- Every October he gets strangers and his best people become teachers [S-006 §4 T6].
- Teaching is unplanned and uncredited: not in FORGE's capacity plan; his estimate is about 30% less output from a shadowing veteran in October (own estimate, not measured) [S-006 §10 T3].
- No time-to-independence record; no near-miss record he knows of; no handover records or deputies on paper [S-006 §10 T1, T4, T5].
- Half his returning elves land in someone else's hall and he has no say in the roster [S-006 §4 T7].

**Workarounds:** none organised; each hall does its own thing and he does not track it [S-006 §10 T2].

**Requires / refuses**
- Will not pull veterans off stations now, ten days before the Night; failure = veteran pulled off, line slows, or a live station touched [S-006 §10 T5, T6].
- Success test he would trust: overtime and items against plan steady, and a lead saying that elf could run it without me [S-006 §10 T6, T5].
- Will not pick a task for the pod; will not claim sign-offs from Quality exist [S-006 §10 T6].
- Does not decide board revisions; does not know who signs them off [S-011 §2 Q2].

**Facts he reports**
- 410,000 overtime hours in the halls 1-15 December, in ElfHR; nothing splits out coaching [S-006 §10 T3]. (Same figure appears in the brief, S-001 `brief.md` line 87, as ElfHR data.)
- “Half” of returners in a different hall is his own rough figure; the 45% is Saga's number [S-006 §10 T4].

**Verbatim quotes**
- “Every October I get strangers, and my best people turn into teachers.” [S-006 §4 T6]
- “I don't need elves who've seen a slide, I need elves who can run a station.” [S-006 §4 T6]
- “Mira, Woodcraft to Assembly & Wrapping? Happens.” [S-006 §4 T7]
- “I'd rather have people who already know my halls, but that's ElfHR's call, not mine.” [S-006 §4 T7]
- “I don't see anything Mira wrote.” [S-006 §4 T9]
- “The hall sees a PDF roster from ElfHR: names, shift, hall. That's it.” [S-006 §10 T1]
- “Safe independence is the lead's call, and nobody writes it down.” [S-006 §10 T1]
- “I don't have a number for how long it takes before someone can work alone. Nobody has measured it.” [S-006 §10 T1]
- “My estimate is that a veteran shadowing new elves produces about 30% less in October. That's my own estimate, not a measured figure.” [S-006 §10 T3]
- “If a card and a whiteboard disagree, anyone on the floor can stop work. That's basic safety.” [S-006 §10 T4]
- “I won't pretend there's one written procedure across all six halls.” [S-006 §10 T4]
- “A lead usually has someone he trusts who could step in, but that's in his head, not on a roster.” [S-006 §10 T5]
- “What would persuade me is simple: an elf who took over a station and ran it without a veteran at their elbow, and a lead who'd sign off that it was safe.” [S-006 §10 T5]
- “If a veteran gets pulled off a station, a line slows, or someone touches a live station before the Night, it failed.” [S-006 §10 T6]
- “I can't trace one for you.” [S-006 §10 T7]
- “I'd take his word over mine on that.” [S-006 §10 T7]
- “I can't confirm "the fold holds" as an acceptance criterion.” [S-006 §10 T8]
- “My budget is overtime and production, not training. I don't have a pot for this.” [S-010 §4 Q6]
- “I'd tell her that January to August is when I have slack, so the hours exist, but they aren't free.” [S-011 §2 Q1]
- “If the role is held by experienced permanent staff, it comes out of that same small group.” [S-011 §2 Q1]
- “I can't give you the hours or the number of people off the top of my head, and I haven't costed it.” [S-011 §2 Q1]
- “A role that's covered only January to August is empty when the cards go wrong, which is when the new elves arrive and things change.” [S-011 §2 Q1]
- “A card can look right and be wrong.” [S-011 §2 Q1]
- “I don't have that one cold.” [S-011 §2 Q2]

**Reaction to the card-ownership split (S-011 §2 Q1, CUSTOMER OPINION).** Hours exist in January to August but are not free; the role would be drawn from the same small group of setup technicians so maintenance or the evergreen run slips. Breaks where the people with years at the stations are the same ones teaching in October, so a Jan-Aug-only role is empty at the moment cards go wrong; an off-bench owner may lose the feel for the station. He does not know what is on the cards or who checks them, and knows nothing about The Hollow.

**Key insights (AI INTERPRETATION)**
- Two distinct people (Bram, Halvard) independently give "about two weeks" of shadowing for a first-timer, but both are from memory and neither measured time-to-independent-work. The brief's goal ("half the time it takes today") therefore has no baseline: UNKNOWN — needs a lead-attested sample of cohort time-to-task in one hall, at hall level only.
- His constraint set (no pulling veterans, no live-station contact, plan metrics steady) bounds any pilot to off-floor or tabletop activity until after the Night.

**Where his account is weak**
- The 30% output loss is one person's estimate; the overtime figure cannot be split into coaching [S-006 §10 T3]. The CCC prompt in T3 presumed a coaching link; his “I know it's connected” is opinion.
- In §4 T7 the question itself told him Mira had been moved, and he then answered “Happens.” This is the answer being carried by the question, not knowledge of Mira's case.
- January-August months came from the question in S-011 §2 Q1 (“between January and August” is in the prompt). His reply uses them. S-020 BRA-24 says he gave the same months unprompted in a conversation not in these files; not verified here.
- “Half my returning elves” (his own words, S-006 §4 T7, §10 T1) is close to Saga's 45% but no record is cited by him; he says it is Saga's number [S-006 §10 T4].

**Action items / open questions**
- Owner: pod. Ask a human whether the pilot timing (after the Night; Jan-Aug planning) is acceptable to the hall heads; Bram explicitly says he has not settled who makes time afterwards [S-006 §10 T5].
- Owner: pod. Obtain from Tove Ambersmith (Quality) whether any card or translation is signed off: not on the roster per S-006 §11 T1, so UNKNOWN — needs another route.

---

## 5. Halvard Pine and Bram: where their two accounts of the same chain meet (short cross-check, AI INTERPRETATION)

| Point | Halvard | Bram | Match? |
|---|---|---|---|
| Shadowing length for a first-timer | “about two weeks” (all memory) [S-006 §8 T10] | “a couple of weeks” [S-006 §10 T2] | Same order, neither recorded |
| Who hears a revision change first | He does, by sound or by the board in hand [S-011 §3 Q1] | “Most likely the technician at the bench” [S-011 §2 Q2] | Agree; both describe the same unrecorded chain |
| Who owns / checks cards | “Nobody has that job.” [S-006 §8 T17] | “The cards at the stations are the halls' own.” [S-006 §10 T6] | Agree nobody central owns; Bram does not know who checks [S-011 §2 Q1] |
| What the roster PDF shows | Not stated in these files | “names, shift, hall” [S-006 §10 T1] | One speaker; Saga says assignment and shift [S-006 §5 T1] |
| Reject entry in FORGE | Does not know who keys it [S-006 §8 T21] | Does not know either [S-006 §10 T7] | Both unknown; "unconfirmed until seen at the station" |
| When to teach | October, counted as job [S-006 §8 T9] | “my veterans are already stretched in October” [S-006 §10 T5] | Tension, see section 10 |

---

## 6. Mira Tallow — seasonal elf, fourth season (Woodcraft to Assembly & Wrapping this year)

**Date:** S-006 §4 T2-T4 and §9 (2722ba1b), 2026-12-10, times UNKNOWN; S-010 §2 Q6 (2026-12-11 13:09) and §4 Q6.
**Participants:** Mira Tallow (persona) and CCC.
**Background:** Three prior seasons in Woodcraft; fourth in Assembly & Wrapping, new to her [S-006 §4 T2, §9 T1, T5]. Her first language is neither English nor German [S-006 §9 T2].

**Job to be done (AI INTERPRETATION)**
- Functional: be working competently at a station within hours of arriving, using the hands-on skills she already has.
- Emotional: not stand “holding ribbon”; not feel in the way; not start from zero for the fourth time.
- Social: ask a veteran without annoying them; belong to the returners' informal network; help newer elves with language.

**Current solution (FACT, speaker-reported):** classroom (history, data rules, safety video, payroll, a tour of The Hollow), then the roster PDF after the classroom week; at the station a laminated card showing the finished item, sometimes a whiteboard; no screens, phones not allowed on the floor for safety [S-006 §9 T1-T3]. A veteran at the next table demonstrates, corrects with a few words, then leaves [S-006 §9 T1, T5].

**What she likes / satisfaction signals**
- Her best first day: first Woodcraft season, lead put her beside a veteran at a lathe from the first hour [S-006 §9 T2].
- The veteran's style: tied one slowly, watched hers, three words (“tighter at the fold”), then went back to her own work [S-006 §9 T5].
- She knows she is right when the veteran stops correcting her [S-006 §9 T1].

**Pains**
- Moved hall; nobody asked where she had worked, or her language [S-006 §9 T2].
- Classroom is three days of the same thing each year; hands never touch a station [S-006 §4 T3, §9 T2].
- Card shows the finished bow, not the steps; only test she had was holding her bow next to the picture [S-006 §9 T1, T6].
- Cards in conflict: the veteran wins; she would not know whom to tell that a card is wrong [S-006 §9 T3].
- First week or two, elves in the way stop putting their hand up; some friends left in week two without saying anything [S-006 §9 T4].

**Workarounds:** watches the demonstration rather than the words; returners message each other (“which hall did you get?”, “bring your own gloves”), friends-of-friends only; translates for newer elves in her language [S-006 §9 T2, T3, T4, T7].

**Requires / wants (CUSTOMER OPINION, her own case only)**
- Be put back in Woodcraft; let returners skip the classroom [S-006 §4 T4]; the PDF should say Woodcraft [S-006 §9 T5].
- She declines to design a solution: “I only know what it's like from where I stand.” [S-006 §4 T4].

**Verbatim quotes**
- “The classroom is three days of the same thing every year, and then you walk into the hall and start from zero” [S-006 §4 T3]
- “And some of my friends never made it to December.” [S-006 §4 T3]
- “Put me back in Woodcraft, where I already know the machines. And let the returners skip the classroom, because I've sat through those three days four times now.” [S-006 §4 T4]
- “In Woodcraft I could sand a toy blind. Here I just stood there holding ribbon.” [S-006 §9 T1]
- “There was nothing to look up. No screen, no phone, only a laminated card on the table, and it showed the finished bow, not the steps.” [S-006 §9 T1]
- “So I knew I was right when she stopped correcting me and went back to her own work.” [S-006 §9 T1]
- “But nobody asked me about any of that. I started from zero, same as the strangers.” [S-006 §9 T1]
- “Nobody asked me where I'd worked before.” [S-006 §9 T2]
- “The returners I know who've had a good day were the ones who landed back in their old hall, and they were working by lunch.” [S-006 §9 T2]
- “The course is in English and German, and mine isn't either, so I end up translating for the newer ones, quietly, as we go.” [S-006 §9 T2]
- “You sit in a chair, you don't touch a station.” [S-006 §9 T2]
- “Hands are the same in every language, so I trust the demonstration more than the words.” [S-006 §9 T3]
- “If it disagrees with the card, you ask the veteran, and the veteran wins.” [S-006 §9 T3]
- “I haven't seen anyone report a card as wrong, and I wouldn't know who to tell.” [S-006 §9 T3]
- “It's all friends of friends, so whoever isn't in a group doesn't hear any of it.” [S-006 §9 T4]
- “They didn't say anything, they just didn't come back.” [S-006 §9 T4]
- “Obviously the ones who left never got it.” [S-006 §9 T4]
- “I held my bow up next to the picture of the finished one.” [S-006 §9 T6]
- “I never saw a box rejected, and nobody told me how the finished ones got checked.” [S-006 §9 T6]
- “The one thing the picture can't show is the order and the pull.” [S-006 §9 T7]
- “I didn't ask her to repeat it back, and I can't say she understood every word, only that the hands matched.” [S-006 §9 T7]
- “I can barely get ElfHR to remember I've worked here four seasons.” [S-010 §2 Q6]

**Key insights (AI INTERPRETATION)**
- The valuable hand-off she describes (show slowly, watch, three words, leave) works with a veteran present and fails when the card is a picture of the outcome. A reference that shows steps, order and the “pull” is what the card lacked.
- Language: she and Halvard (two distinct people, two halls) both describe returners quietly translating for newer elves [S-006 §9 T2; S-006 §8 T11]. The wording overlaps (“quietly”), so possible persona-style echo; the CCC prompt to Halvard in T11 raised language. Treat as two corroborating floor reports, not as a measured pattern.
- She got her evidence of "translation worked" from a second bow holding, no read-back [S-006 §9 T7].

**Where her account is weak**
- The call to skip the classroom is a personal wish by one returner; Saga holds the Charter and safety video as non-negotiable for returners (section 3). The two positions are not reconciled in any source in these files.
- Whether her placement was a mistake or a rostering rule: UNKNOWN — Saga says assignment is by start date and availability [S-006 §5 T1]; Mira reads it as a typo [S-006 §9 T2]. Saga has not seen a same-hall versus moved comparison.
- “Phones aren't allowed on the floor for safety” [S-006 §9 T3] gives a reason Halvard did not give (he says phones stay in lockers).
- Reported friends who left: second-hand, unquantified.

**Action items / open questions**
- Owner: pod. Ask a human whether to count Mira as 1 distinct returner for "wants to skip classroom" (yes: one person) before this appears in any Business Statement claim.
- Owner: pod. UNKNOWN — needs a second returner's view on whether a "previous hall / old skills" prompt would have helped before treating her request as general.

---

## 7. Pip Kettleby — Head of IT (runs The Hollow)

**Date:** S-006 §6 (0bbdccc8), 2026-12-10, time UNKNOWN; S-010 §2 Q7 (2026-12-11 13:09), §4 Q6; S-011 §1 (2bbd07a1), 2026-12-11 19:38.
**Participants:** Pip Kettleby (persona) and CCC.
**Background:** 38 people in IT, four on seasonal contracts [S-010 §2 Q7]. Runs The Hollow (wiki on the intranet) [S-006 §6 T4]. Does not know what happens on the hall floor [S-006 §6 T1].

**Job to be done (AI INTERPRETATION)**
- Functional: keep systems running and avoid IT being blamed for content it cannot check.
- Emotional: unease about "fix search" requests with nobody to fix the content behind them [S-006 §6 T2].
- Social: wants ownership written down; wants the hall to own accuracy.

**Current solution / audit (FACT, speaker-reported)**
- Hollow pages carry author, owner field, last-edited; no review step; no mechanism to flag disagreement; search ranks old pages first [S-006 §6 T1].
- 2025 audit: 61% of pages not edited in three years; about 1,400 pages with no owner; ordering as above [S-006 §6 T1]. It cannot say which pages are correct [S-006 §6 T1, T3].
- Sample for the pod: index of about 9,000 rows (page_id, title, space, author, owner, created, last_edited, views_last_season) plus text of about 200 pages [S-006 §6 T3].
- No pilots, AI trials or test set exist as far as he knows [S-006 §6 T2].

**Pains:** owner leaves, nothing happens (no handover step or written review rule he knows of) [S-006 §6 T5]; a named LISTA specialist retires in March with no handover plan, notice three months [S-006 §6 T6; S-001 `brief.md` line 25].

**Requires / refuses**
- New things must run alongside live systems and not touch them during the season [S-006 §6 T4].
- New use of family data needs Helga Vinter's written approval [S-006 §6 T4].
- Before trusting a page: a named owner still here and a confirmation date; authorship, edit dates and view counts are not enough [S-006 §6 T5].
- On the card-ownership split: written down that the hall role owns accuracy; funding and a 3 a.m. call route; a named person behind any role [S-011 §1 Q1].

**Verbatim quotes**
- “Search ranks old pages first, so the top hit is often the stalest one.” [S-006 §6 T1]
- “There's no review step and no mechanism for flagging that two pages disagree.” [S-006 §6 T1]
- “Honestly, my view is that it's all in there, and if it isn't in The Hollow, it doesn't exist. People just don't look.” [S-006 §6 T1]
- “because better search on top of 1,400 ownerless pages just finds the stale ones faster.” [S-006 §6 T2]
- “Whether a page about a station or a procedure still matches reality is something only the people who work in that hall could settle” [S-006 §6 T3]
- “Nobody has told me there are no terminals and phones are locked away. If that's true, it's news to me.” [S-006 §6 T4]
- “If the people who need a page can't get to it, my reading doesn't hold, and I have nothing that shows otherwise.” [S-006 §6 T4]
- “When an owner leaves, nothing happens. That's how we got about 1,400 pages with no owner.” [S-006 §6 T5]
- “A named owner who's still here and a date they confirmed it. We don't capture that today.” [S-006 §6 T5]
- “So the checks aren't reproducible from the metadata alone.” [S-006 §6 T7]
- “and I have 38 people and four of them on seasonal contracts to keep them running.” [S-010 §2 Q7]
- “I know IT's budget is spoken for.” [S-010 §4 Q6]
- “from 1 December anything touching our core systems needs my and Mrs. Claus's sign-off.” [S-011 §1 Q1]
- “I'd rather not host something where IT is quietly blamed for wrong content.” [S-011 §1 Q1]
- “For The Hollow, a role plus a last-verified date is better than what we have now.” [S-011 §1 Q1]
- “If the role sits empty for a month, I've got another orphan page.” [S-011 §1 Q1]
- “So I'd want a named person behind the role at any given time, even if the page shows the role.” [S-011 §1 Q1]
- “The date I'd trust only if somebody actually checks it, and I can't check floor accuracy myself.” [S-011 §1 Q1]
- “I'd want to know who funds it and who I call when it breaks at 3 a.m. on a December shift.” [S-011 §1 Q1]

**Key insights (AI INTERPRETATION)**
- He gave up his own hypothesis within the session: the "people don't look" reading collapses if the floor has no terminals [S-006 §6 T1 versus T4]. Low Hollow views are therefore not evidence of disinterest.
- The wiki metadata cannot match a page to a station or revision, mark official versus duplicate, or show language or access [S-006 §6 T7]; any use of the 200-page sample for correctness needs a hall reviewer.
- On card ownership he separates hosting (his) from accuracy (the hall's), and still wants a named individual: role alone risks a new orphan.

**Where his account is weak**
- All audit numbers (61%, about 1,400, 9,000 rows, 200 pages) are his say-so; the audit itself is not in these files (S-001 `brief.md` mentions the index, not the audit): UNKNOWN — needs the audit report.
- “from 1 December anything touching our core systems needs my and Mrs. Claus's sign-off” appears here for the first time in these three files; Mrs. Claus is not interviewable [S-010 §3 Q2-Q3]. Single speaker.
- In S-011 §1 the question handed him the whole design and the "fine by me" is conditional on writing it down; it is not an approval.
- The S-010 §2 Q7 line “four of them on seasonal contracts” repeats a figure also present in his own S-011 answer; the numbers are consistent within him but come from one person.

**Action items / open questions**
- Owner: pod. Obtain the 2025 audit report (not in sources): UNKNOWN — needs IT.
- Owner: pod. Ask a human whether an IT-hosted card tool during or after the season would fall under the "core systems" sign-off; Pip says a standalone tool alongside is a "different matter" [S-011 §1 Q1].

---

## 8. Eira Lund — Chair of the Elf Works Council (20 seasons in Textiles)

**Date:** S-006 §7 (d127244b), 2026-12-10, time UNKNOWN; S-010 §1 (f22fc8fc) 2026-12-11, 12:36 to 13:02, §4 Q6 (13:33); S-011 §4 (fc97df84) 2026-12-11 19:42.
**Participants:** Eira Lund (persona) and CCC.
**Background:** Elected chair; 20 seasons in Textiles; filed the 2024 complaint about a ranked list of Help Desk agents [S-010 §1 Q3]. Speaks for the Council, not for halls' safety rules [S-006 §7 T3].

**Job to be done (AI INTERPRETATION)**
- Functional: make sure any new tool or count respects the agreement: nothing may track or rank individual elves; shift scheduling changes consulted first (S-002 `company.md` line 108).
- Emotional: guard elves against being judged by data they did not agree to ("intent is not enough for us").
- Social: the Council sees designs before they start; elves can say no.

**What she has seen (FACT, speaker-reported, one speaker):** 2023 Textiles per-elf quiz-score board taken down within a week; 2024 formal complaint over a ranked Help Desk list [S-006 §7 T1]. Nothing has come to the Council about learning a new station; no learning change has been put in front of them [S-006 §7 T1].

**Requires / refuses (her conditions, CUSTOMER OPINION; the agreement text itself is not in the sources, only a three-line summary in S-002 `company.md` line 108)**
- Opens with no for anything that records an individual elf: named skill records, per-elf quiz scores, individual time-to-independence, HR-to-incident joins, logging an individual's questions [S-006 §7 T2, T5].
- Check is for the elf, not about the elf; only the elf sees their own result; hall sees team or hall level; nothing feeds contracts, rehiring or pay; Council sees the design first; elves can say no [S-006 §7 T2].
- No threshold invented: she has not been given a cohort size [S-006 §7 T2, T7; S-010 §1 Q1: the Council sets it].
- Consultation triggers: offering a returner their previous hall changes the roster; rostered teaching time changes shifts and how output is measured; veteran pairing “less clear” [S-006 §7 T4].
- No consultation in mid-season; elves are in halls until 23 December [S-006 §7 T4, T7].
- Can't say which datasets carry which approval; Elf People hold those details [S-006 §7 T5]. (Saga says the anonymised extract is approved for team-level analysis by Elf People and the Works Council [S-006 §5 T2]; Eira confirms for the extract at S-010 §1 Q4.)

**Reactions to designs put to her (CUSTOMER OPINION; not approvals)**
- Per-elf station history under a pseudonym id, group count shown above a Council-set minimum size: no [S-010 §1 Q1]. Variant with no per-elf store, Elf People runs a once-a-season count and passes only "ok" or "at risk" above the Council's threshold: "changes my answer in part", still "under these conditions" [S-010 §1 Q2].
- Two-role safety override storing role names only: a role is often one person so the name identifies the elf; hall-level figures fine if who sees them, use and no breakdown to one elf are written [S-011 §4 Q1].

**Verbatim quotes**
- “In 2023 the Textiles hall put up a board of per-elf quiz scores, and we had it taken down within a week.” [S-006 §7 T1]
- “I open with no for anything that records an individual elf.” [S-006 §7 T2]
- “Any check is for the elf, not about the elf.” [S-006 §7 T2]
- “A group so small that you can tell who is who is individual tracking by another name, and we'd want to see how you prevent that before anything starts.” [S-006 §7 T2]
- “I haven't been given a size threshold and I won't invent one.” [S-006 §7 T2]
- “The agreement says any change to how shifts are scheduled must be consulted on first.” [S-006 §7 T4]
- “Pairing a returner with a veteran is less clear to me.” [S-006 §7 T4]
- “Linking HR rows to incidents is where I open with no.” [S-006 §7 T5]
- “Logging an individual's questions is also a no, because it is individual tracking.” [S-006 §7 T5]
- “Santa has said the old hands deserve to be asked, not mined, and I'd hold you to that.” [S-006 §7 T6]
- “The Textiles board was labelled as learning too.” [S-006 §7 T6]
- “If you compare counts shift after shift, a change from one day to the next can point at a single person” [S-006 §7 T7]
- “Coaching time and voluntary feedback are the parts that worry me most.” [S-006 §7 T7]
- “My first answer is no.” [S-010 §1 Q1]
- “A pseudonymous id can be traced back to a person” [S-010 §1 Q1]
- “"Nobody judges anyone" is a statement of intent, and intent is not enough for us.” [S-010 §1 Q1]
- “If nothing is stored per elf, the main objection falls away” [S-010 §1 Q2]
- “Also, a roster shows who was placed at a station, not who can run it.” [S-010 §1 Q2]
- “I've spent 20 seasons in the Textiles hall” [S-010 §1 Q3]
- “The Works Council doesn't hold a budget for this.” [S-010 §4 Q6]
- “The Council doesn't pre-approve ideas in a corridor.” [S-011 §4 Q1]
- “But a role is often one person. If a hall has one Setup Owner on a shift, the role name identifies that elf.” [S-011 §4 Q1]

**Key insights (AI INTERPRETATION)**
- Her two precedents (Textiles quiz board, Help Desk ranking) define the red line: anything per-elf and visible to a hall or lead is monitoring "whatever you call it" [S-006 §7 T6].
- Her objection that a role can identify one person (S-011) and that a hall of eight identifies people (S-010 §1 Q1) means "hall-level" is only safe above a Council-set minimum group size; that size does not exist yet: UNKNOWN — needs the Council to set it.
- She will say yes to nothing in the abstract; her sign-off requires a written design.

**Where her account is weak**
- Every statement on what "the agreement" requires rests on a text the team has not read; S-002 holds three rules, while her conditions (elves can say no; nothing to contracts, rehiring or pay; Council sees design first) are her own conditions [S-010 §1 Q1: “Under the agreement, these are my conditions”].
- S-010 §1 Q2 was a same-conversation follow-up to our own variant, not an independent test.
- She says hall-level measures are fine [S-006 §7 T1] and also that a hall of eight can re-identify people [S-010 §1 Q1]. These are consistent only if a minimum size applies; the size is open.
- In S-011 §4 she objects to the "what would still concern us" framing yet answers; in S-010 §1 she answered the same style without objecting.
- She is personally associated with both precedents (Textiles; the 2024 complaint). Possible stance bias; AI INTERPRETATION.

**Action items / open questions**
- Owner: pod. Ask a human to obtain the written agreement text before citing any clause as FACT.
- Owner: pod. Any design touching the roster (previous hall, rostered teaching time) must carry a Works Council consultation step in the plan (S-002 `company.md` line 108; [S-006 §7 T4]).
- Owner: pod. UNKNOWN — needs Council answer: minimum cohort size, retention period, who sees counts.

---

## 9. Host / NPE system voice (not an interviewee)

**Role:** lists who can be interviewed; refuses out-of-roster requests; answers out-of-character on delivery of samples.

**Facts (FACT, from the chat tool):**
- Seven interviewable people: Santa, Saga Mistel, Bram Tinselwood, Halvard Pine, Mira Tallow, Pip Kettleby, Eira Lund [S-006 §1 T1; S-010 §2 Q1; S-010 §3 Q1].
- Mrs. Claus refused twice (“She's the COO in the company”) [S-010 §3 Q3].
- Not on the roster: Tove Ambersmith, an Electronics night-shift lead [S-006 §11 T1].
- No download link, request button or route for the synthetic samples or Halvard's tally transcription [S-006 §11 T2].
- An off-topic request was declined in persona [S-006 §4 T8 (paraphrased by the transcript editor)].

**Quotes**
- “I have no download link, request button or distribution location for Challenge F, and no specified route.” [S-006 §11 T2]
- “You can record the delivery route as unspecified in the materials you've been given.” [S-006 §11 T2]

**Weak spot:** see transcript note 8; roster statements here differ from S-025's list of speakers in ROUND-2/3. Not resolved.

---

## 10. AI-flagged contradictions and weak spots

### A. Answers carried by the question
1. S-006 §4 T7: the question told Bram that Mira was moved; his answer echoes the fact. Not evidence about Mira's case from his side.
2. S-006 §10 T3: the question presumed overtime and coaching might be linked; Bram's “I know it's connected” is opinion, and he cannot show a record.
3. S-006 §3 T3-T4 (Santa): the "sooner vs supervised" framing and the team's three proposed measures were supplied; his criteria are reactions. The T4 prompt asked what he would need to see "another person actually do".
4. S-010 §1 Q1-Q2 (Eira): full design given; Q2 is our own variant; both are reactions to our framing.
5. S-011 (all four): each prompt is a complete design; the months January to August in S-011 §2 Q1 come from the prompt; Pip's "fine by me" is conditional; Halvard's three failure modes were invited by "what would still go wrong?". None of these is an approval.
6. S-006 §5 T8, §6 T7, §8 T17-T19, §10 T7-T8: questions relay other personas' statements (Bram to Saga; Bram and Halvard to Pip; Mira to Bram). Personas say they cannot see each other's chats [S-006 §4 T9], so cross-quoting is an interview technique, not a shared record.

### B. Single-speaker claims (cannot be counted as corroborated)
7. Tally: about 1,100 marks, about 25 questions about 70%: Halvard only; transcription never delivered [S-006 §11 T2].
8. 45% same hall, 14% early leavers, a third phoned, 38% survivors-only, 30% language, 58% in first three weeks "in that hall", two-thirds returner incidents, 1,900 / 14% retirement eligibility: Saga only; the 58% and "in that hall" are not in the brief (S-001); the two-thirds definition is unknown even to her [S-006 §5 T7].
9. 61%, about 1,400 ownerless pages, search ordering: Pip only; audit not in sources.
10. About 30% output loss while shadowing: Bram's own estimate; overtime 410,000 hours has no coaching split [S-006 §10 T3].
11. Textiles 2023 board and 2024 Help Desk complaint: Eira only, and she was personally involved.
12. Two weeks' shadowing: Halvard and Bram, both memory; I count two people but no independent record.
13. "Nine of fourteen" Electronics setup technicians retire-eligible: Saga (ElfHR eligibility, date calculation unchecked [S-006 §5 T8]) and Halvard repeat the same number [S-006 §8 T14-T15]. Probably one underlying figure; do not count as two sources.

### C. Contradictions and tensions
14. **Roster has no station field, but a design assumed it.** S-010 §1 Q1 premised “A person is counted if past rosters show that they worked that type of station in an earlier season.”; Saga says “I don't know of any station or skills field” [S-006 §5 T1] and Bram says the PDF is “names, shift, hall” [S-006 §10 T1]. Eira accepted the premise for her answer (“a roster shows who was placed at a station”). The premise conflicts with two primary statements. Highest-impact weak spot for any station-coverage idea.
15. **Santa:** “watch it done” vs “without anyone being ranked or watched” (section 1).
16. **Pip:** “People just don't look” vs “I can't tell you how a seasonal elf on the hall floor reaches The Hollow” [S-006 §6 T1 vs T4]. Resolved by Pip himself; do not cite the first.
17. **Saga vs Mira on the classroom:** non-negotiable Charter and safety video for returners vs “let the returners skip the classroom”. Unreconciled; Saga's own five-day ask has no floor evidence.
18. **When veterans teach:** Halvard says October, at the station, counted as his job [S-006 §8 T9]; Bram says veterans are stretched in October and offers January to August [S-006 §10 T5; S-011 §2 Q1]; S-011's hall role is Jan-Aug. These do not fit unless the role maintains cards off-season while teaching stays in October. Not tested with either person.
19. **Time-to-independence:** brief target “half the time it takes today” vs Bram “Nobody has measured it” and Saga “Nobody has measured readiness at all”. Baseline UNKNOWN.
20. **Halvard card accounts:** S-006 §8 T17 (nobody has the job) vs S-011 §3 Q1 (cards exist because someone got it wrong once). Not contradictory, but S-020 reports other accounts from sessions outside these files; needs reconciliation.
21. **Eira:** hall-level fine vs hall of eight identifies people; consistent only with a minimum group size that does not yet exist.
22. **Saga:** “four thousand people” vs returners also sitting the course (see section 3).

### D. Disagreements between KB (derived) and transcripts
23. S-020 SAN-01 says Santa would "listen to workers, including those who leave before season end"; the transcript says only that he cares about leavers and non-completers [S-006 §3 T4].
24. S-020 BRA-24 (not in these files) says Bram gave Jan-Aug unprompted; in S-011 the months are in the question.
25. S-025 lists Tove and Mrs. Claus as speakers in group rounds, while S-006 §11 T1 and S-010 §3 say they are unavailable. Needs checking against S-008/S-009.
26. KB/E-register repeat Saga's "58%" and "in that hall" as Saga-attributed facts; the brief text does not contain them (S-001).

### E. Confidentiality and process
27. Halvard's request (S-006 §8 T14-T15) is binding on any deliverable: hall-level fact only, no name, no plans.
28. The chat personas are LLM role-play; "FACT" labels mean "the persona said it". The Business Statement must not present them as measured data.

---

## 11. Ten-line summary of the most decision-relevant insights

1. Floor answer path today = stamp + pinned card + whiteboard + the nearest veteran; no screen, phones in lockers; card and whiteboard disagree after a change and nobody withdraws the old card [S-006 §8 T2, T3, T17; §9 T1-T3].
2. Repeat questions are real but recorded only in one man's tally; the hard figures (1,100 marks; 25 questions about 70%) are unverified until the transcription arrives [S-006 §8 T4, §11 T2].
3. Two answer types: place or steps (safe from a current reference) vs station set-up, calibration and reject calls (qualified person beside the elf, always) [S-006 §8 T6, T17, T23].
4. No baseline exists for time to independent work (Bram, Saga, Halvard all say unmeasured), so the brief's "half the time" is untestable until a baseline is built at hall level [S-006 §10 T1; §5 T9].
5. ElfHR has previous hall, no station or skills field; only about 45% of returners land back in their hall; placement ignores history, yet the roster the hall sees shows names, shift and hall [S-006 §5 T1; §10 T1].
6. Any per-elf record, score or visible pass/fail is a hard no for the Works Council; hall or team level with a Council-set minimum size, written design first, elves able to say no, and no mid-season consultation [S-006 §7 T2, T4, T7; S-010 §1 Q1-Q2].
7. Card ownership: IT will host but not judge accuracy; Halvard says a wrong card at a soldering station is a safety risk in the gap before a hall owner acts; Bram says Jan-Aug hours exist but are not free; Pip wants a named person behind any role [S-011 §1-§3].
8. Stale content is an owner problem, not a search problem (about 1,400 ownerless pages, no review step); better search alone finds stale pages faster [S-006 §6 T1, T2, T5].
9. Constraints: nothing may disrupt the season (Bram, ten days to the Night); new things run beside live systems; spend over €50,000 needs Edwin, over €500,000 Santa; Season 2027 budget decided in February [S-006 §10 T5, §6 T4; §5 T9; S-010 §4 Q7].
10. Evidence gaps to close before Gate A: tally transcription, audit report, incident-log definition of the 58% and two-thirds, the written Works Council agreement, a night-shift source, and a second returner on "skip the classroom".
