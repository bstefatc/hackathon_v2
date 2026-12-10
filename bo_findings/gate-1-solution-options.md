# Challenge F — Gate 1 Solution Options (Candy Cane Crew evidence)

**Context:** Our own three interview sessions are complete: 150 answers from 13 NPE people (Santa, Mrs. Claus, Saga, Bram, Halvard, Mira, Pip, Eira, Tove, Helga, Juno, Greta, Edwin). That gives 17 challenges, grouped into three validated priorities ([gate-1-pack.md](gate-1-pack.md), [session-01](session-01.md), [session-02](session-02.md), [session-03](session-03.md)). This note turns those priorities into **four buildable options** for the team call. Gate 1 is due **Monday 14 December 2026, 18:00 Kyiv**: a Business Statement and a Technical Solution Overview, pushed to the company GitLab over VPN ([gate-1.md](../docs/gate-1.md)).

It follows the structure of the team's `docs/solution-options.md`. **Session 03 was a validation round**, and it changes what the options can and cannot do:
- the Works Council's conditions for each design,
- who decides ownership,
- which data is already approved,
- what veterans will not accept.

Citations: `S3-Q19` means session 03, answer 19. Where no number is given, see the person's answers in that session's transcript.

---

## 1. One-Minute Discovery Recap (What Any Solution Must Respect)

### The three validated problems
1. **Station knowledge has no owner.** Nobody checks a station card before it goes up: "Mostly nobody, if I'm honest" (Halvard, S2). Nobody claims the cards:
   - Quality says they're "not something I've been told is ours" (Tove, `S3-Q6`).
   - Bram (`S3-Q8`) and Halvard (`S3-Q29`) both refuse to name an owner: "who carries the blame".

   Board revisions "just turn up at the bench", and nobody knows who decides them (Tove `S3-Q7`, Halvard `S3-Q29`). 58% of ~190 hall incidents involve elves in their first 3 weeks in a hall (Saga). No near-miss form exists, and the incident log is never reviewed (Saga, Bram, Halvard).
2. **Returners are treated as strangers.** ~5,500 returners come back each season, and only ~45% go back to their old hall (Saga `S3-Q12`). The roster PDF shows a name, shift and station only (Bram, S2). Returners repeat the full 3-day course.
   - "Fourth season, fourth first day" (Mira, `S2-Q2`).
   - What the lead needed to know was "that I'd done this before" (Mira `S3-Q21`).
   - "Nobody is assigned to meet them today" (Bram `S3-Q26`).
   - Two thirds of returner incidents happen in a hall that is new to the elf (Saga).
3. **Veterans' know-how leaves with them.** 9 of 14 Electronics setup technicians can retire, with no successors named. ~1,900 permanent elves can retire within 3 seasons (Saga).
   - The key skill is tacit: "I'd know by the sound… I can't put it on a form" (Halvard `S3-Q19`).
   - Teaching costs veterans ~30% of their output in October (Bram).
   - Finance has never costed that, and calls the link to the ~410,000 December overtime hours "a claim" (Edwin `S3-Q25`).
   - Halvard's paper tally counted ~1,100 repeat questions last season.

### Hard constraints (where naive ideas break)
- **No individual readiness record, ever** (Eira `S3-Q3`, `S3-Q30`; Halvard `S3-Q19`). A veteran saying a successor is ready is "an individual assessment, whatever name you give it". Halvard is "not comfortable" having it written down. Even a count of people who can run a station encodes the veteran's judgement. **Any design that stores a pass or fail per person is dead on arrival.**
- **The Works Council sees the design first** (Eira `S3-Q1`–`Q5`). Data is shown at hall or team level only, elves may opt out, and nothing links to contracts, rehiring or pay. A **minimum group size does not exist yet**; the Council must set it (`S3-Q4`). Moving returners from the classroom into the hall is probably a scheduling change, so it needs consultation (`S3-Q5`).
- **Station records are low-risk** (Eira `S3-Q2`). Cards and stations are "equipment, not elves". Near-miss notes must not identify anyone by time or location, and the owner must be a role that never becomes one blamed elf.
- **The floor has no screens and phones stay in lockers** (Halvard, Mira, Pip). Anything that reaches the bench is printed paper.
- **Systems and money.**
  - New tools run beside the existing systems, and data stays in the North Pole data centre (Pip `S3-Q15`).
  - LISTA, FORGE, StockKeeper and Compass are frozen from 1 December. ElfHR is not.
  - Under €50,000 doesn't go to Edwin, but who approves smaller spend is unknown (`S3-Q24`).
- **Ownership is decided after the Night** (Mrs. Claus `S3-Q27`, `S3-Q28`). She will decide who owns station cards after the retrospective. She wants evidence from the halls *and* Quality, and to know what the owner gives up.
- **Approved data exists.** Saga's anonymised 2025-review extract holds:
  - hall or team, seasons worked and previous hall,
  - contract dates and a left-early flag,
  - course attended, plus anonymised exit survey comments.

  Elf People and the Council have approved it for team-level analysis. Access needs Saga's agreement and a plan the Council has seen (`S3-Q23`).

---

## 2. Where Does AI Belong ("MerryChristmasGPT")?

**Short answer: AI drafts and translates for people who sign off. It never answers at the bench on its own authority, and it never judges an elf.**

- **Where AI fails here:**
  - A chatbot over unowned cards will confidently serve the wrong board revision: "a station set for one revision will quietly ruin a run on the next" (Halvard `S3-Q18`). Until a card has an owner and a revision stamp, nothing is trustworthy enough to answer from.
  - AI scoring of trainees, or "readiness" inferred from questions asked, breaks Eira's red line and Halvard's trust in one step.
- **Where AI earns its place:**
  1. **Card drafting from a veteran's walk-through.** Halvard offered to "walk you to the stations" (`S3-Q18`). AI turns a recorded walk-through into a draft card, and the owner role signs it. The veteran is "asked for his knowledge, not made the judge" (Eira `S3-Q3`).
  2. **Translation of signed cards**, so language reaches the elf on paper (Mira `S3-Q21`, Saga `S3-Q16`).
  3. **Grouping recurring questions.** The hall-level tally (no asker identity) is clustered into card gaps for the owner.
  4. **Team-level analysis of Saga's extract.** AI writes the analysis code, and a human checks every figure against the source before it goes in the Business Statement.
- **Hard gate in code:** no card prints unless an owner role has signed it for the current board revision. An unknown revision prints **"STOP — ask the hall's station owner"** in place of instructions.

---

## 3. Four Concrete Options for the Team Call

| Option | One-sentence pitch | Core problem solved | Council risk (from Eira) | Who must say yes | Main catch |
| --- | --- | --- | --- | --- | --- |
| **1. Station Instruction Register** | One owner role, one current card and one review date per station. A revision change raises a notice and prints a new card, and stations take anonymous near-miss notes. | Priority 1: stale cards, no owner, near misses not learned from (C13, C4, C14) | **Low:** equipment, not elves (`S3-Q2`) | Mrs. Claus (ownership), Eira (design read) | No owner exists until Mrs. Claus decides in January, so the demo must show the *role*, not a name |
| **2. Returner Placement & Welcome** | An optional summer hall preference, a placement view for Elf People, and a hall intake list showing only "returning elf, asked for this hall" plus a first-morning plan. | Priority 2: wrong hall, repeated course, blank roster (C1, C11, C10) | **Medium:** individual flag plus a schedule change (`S3-Q1`, `S3-Q5`) | Saga (data), Eira (full design), Bram's hall leads (readiness) | Unknown whether ElfHR keeps contact details after 23 December (`S3-Q14`), and halls aren't ready to receive returners early (`S3-Q26`) |
| **3. Critical Station Coverage Planner** | Off-season, rostered knowledge-transfer time per critical station, with cover for the veteran. Records hours held per station, never who is ready. | Priority 3: retiring veterans, invisible teaching (C8, C3, C5) | **High:** any coverage count needs a minimum group size that doesn't exist yet (`S3-Q4`, `S3-Q30`) | Eira and the Council, Bram (time and cover) | The measure is weak until the Council sets the group size. Halvard: "a rushed teaching is worse than none" (`S3-Q20`) |
| **4. Station Knowledge Loop (Option 1 + the safe half of 3)** *(Recommended)* | The veteran walks through a station, AI drafts the card, the owner role signs it, it prints at the bench, and hall-level questions and near misses come back as card gaps. | Priorities 1 and 3 together, with the lowest Council risk and the clearest demo | **Low to medium:** stations and hall-level counts only | Mrs. Claus, Eira, Halvard (content) | Returners (Priority 2) become a data-only Gate 1 finding from Saga's extract, not a build |

---

### Option 1 — Station Instruction Register
**What we build:**
1. **Station and card registry:** stations, card versions with a board revision, an owner *role*, a review date and a status (`DRAFT -> SIGNED -> SUPERSEDED`).
2. **Revision notice flow:** a revision change flags every affected card and notifies the hall. The old card is marked superseded, and the system prints a card-swap checklist.
3. **Print-ready bench card:** a large revision badge and a "STOP — ask the station owner" line for supervised steps. Paper only, because the floor has no screens.
4. **Anonymous near-miss notes per station:** no name, shift or time stored, readable only by the owner role, used only to fix the station (Eira `S3-Q2`).

**Council-safe metric:** days from a revision change to the correct card at the station; share of cards with an owner role and a review date; near-miss notes per hall. All of these are about equipment, not people.

**Evidence pack for Mrs. Claus (`S3-Q28`):** who writes and reads cards today, what went wrong when one was out of date, and what the owner role gives up. Pilot: Glowbot board stations in Electronics, February–August.

---

### Option 2 — Returner Placement & Welcome
**What we build:**
1. **Optional summer preference form:** a short message in simple words, with a line in the elf's own language, saying that replying is optional and "changes nothing" (Mira `S3-Q22`).
2. **Placement view for Elf People:** preferences beside the ElfHR roster for placement by hand. ElfHR itself is not changed.
3. **Hall intake list:** shows only "returning elf, asked for this hall", plus a planned first morning, so someone is assigned to meet them (Bram `S3-Q26`).
4. **Returner course track:** keeps safety, the Charter and payroll, and drops the repeated parts. Saga owns the content and values the history module (`S3-Q13`), and the change needs Council consultation.

**Council-safe metric:** share of returners placed in their previous or preferred hall (from ~45%); early leaving and incidents among returners, at hall level, from Saga's extract.

---

### Option 3 — Critical Station Coverage Planner
**What we build:**
1. **Critical station list:** starts with the Glowbot boards (Bram `S3-Q9`, Halvard `S3-Q18`).
2. **Transfer session roster:** February–August, with a named cover arrangement for the veteran's own work (Bram `S3-Q10`, Halvard `S3-Q20`).
3. **Hall-level record of transfer hours held.** There is **no readiness field**. Readiness stays a conversation between the veteran and the successor, who can decline (Eira `S3-Q30`).

**Council-safe metric:** transfer hours held per critical station. Stations with two or more people able to run them are reported only once the Council sets a minimum group size.

---

### Option 4 (Recommended) — Station Knowledge Loop

Why this one: it covers both halves of Santa's brief (faster onboarding *and* keeping veteran knowledge). It needs no individual elf data, so it can pass Eira, and it gives the strongest live demo, including an AI failure case.

```
Veteran walk-through ──► [AI Card Drafter] ──► [Owner-Role Sign-Off + Rev Lock] ──► Printed Bench Card (Rev C)
   (Halvard, Glowbot)        + translation              │                       ──► Card-swap checklist (pull Rev B)
                                                        ▼
Board revision change ──► [Revision Notice] ──► flags affected cards ──► back to sign-off
                                                        ▲
Hall question tally + anonymous near-miss notes ──► [Gap Clusterer] ──┘  (hall level only, no asker identity)
```

**Four-developer split:**
- **Dev 1 — Registry and revision lock:** the data model, the `DRAFT -> SIGNED -> SUPERSEDED` state machine, revision notices and synthetic fixtures for the Electronics stations.
- **Dev 2 — AI card drafter and translation:** walk-through transcript to a structured draft card, marked as routine or "STOP — ask the station owner", plus translation of signed cards. A human signs every output.
- **Dev 3 — Bench card print and card swap:** PDF with a revision badge, the swap checklist, and the anonymous near-miss note form with no name, shift or time fields.
- **Dev 4 — Gap clusterer, privacy tests and AI evals:** hall-level clustering of questions, tests proving no per-person data is stored, and evals showing unsigned or wrong-revision cards never print.

**What Gate 1 also carries (no build):** the Priority 2 evidence and Saga's extract as the data route for next season. This is "the returner finding", ready for a later phase.

---

## 4. Differences From the Team's `solution-options.md`

| Their option | What our sessions add |
| --- | --- |
| Option 2 "Blind dry-run verifier" | It's only acceptable if it grades the *document* and stores nothing per trainee. Eira (`S3-Q3`, `Q30`) and Halvard (`S3-Q19`) reject any recorded judgement of a person. |
| "Named hall-expert approval" to publish | Bram and Halvard won't name an owner, and Mrs. Claus decides in January. Use an owner **role**, not a named elf (Eira `S3-Q2`). |
| Kiosk with an anonymous question counter | The counter must be hall level, with the minimum group size still to be set by the Council (`S3-Q4`). Bram fears it becomes "one more number somebody holds against a hall" (`S3-Q11`). |
| Option 3 needs a real HR CSV | Saga's approved anonymised 2025 extract is the realistic route, through Saga and a plan the Council has seen (`S3-Q23`). |

---

## 5. Agenda for Our Team Call

1. **Pick the option** (1, 2, 3 or 4) and agree the v1 boundary for the live demo.
2. **Agree the success measure** in Gate 1 terms: one task (a Glowbot station setup), an observable definition of safe independent work, a baseline and a check on veteran time. All of it at group level ([gate-1.md](../docs/gate-1.md)).
3. **Short validation pass (6–10 answers):** put the chosen design in one page to Eira, and walk the Glowbot failure modes with Halvard. Ask Saga about access to the extract.
4. **Draft the Business Statement and Technical Overview** and push to company GitLab over VPN **before Monday 14 December, 18:00 Kyiv**.
