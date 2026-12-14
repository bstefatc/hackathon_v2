Written by AI agents (Claude Opus, workflow gate1-review) on 14 December 2026 at a teammate's request. Not reviewed by the team. Not a decision. Several of the versions rated here were themselves drafted with Claude agents, H among them, so read the scores with that in mind.

# Gate 1 versions: gaps and ratings, 14 December 2026

## The short version

**Monday needs two documents, not software.** Gate 1 is a business statement and a technical solution overview, pushed by 18:00 Kyiv (slides p.8). Nothing has to be built for it. The demo is on Thursday 17 December.

**The scores in section 5 are not a grade for Gate 1.** They forecast Thursday's demo on the four judging criteria: 5 means strong on stage with nothing important missing, 3 means workable with visible gaps. The scorers were told to score what is written and what exists, not intentions. No version has its app built, which holds "Working solution" at 3 or below. The other criteria lose points for a missing baseline, unsigned human checks and AI behaviour nobody has tested. So the five versions with a total land between 2 and 3. A low score means work is left before Thursday. It does not mean a version fails Gate 1.

**For Monday, read section 2.** It checks each version against what the two documents must contain. In brief:

| | What it is | For Monday |
| --- | --- | --- |
| **H** | A hall-office app that prints a bench card only after a person confirms the answer, with a stated answer for each of the fifteen problems | Both documents exist. All three scorers would submit them after small fixes. |
| **S** | A staff tool that turns conflicting wiki pages into owner-checked cards, shown in prototype captures | Both documents exist. Two scorers would submit them after small fixes; one would not, because they carry internal-gate banners and cite an evidence register that is not submitted. |
| **A** | Bench Guide: a hall-office app with no AI at run time that keeps one current paper edition per station | A proposal. The two documents are still to be written from it. |
| **B** | Station Coach: a tool that helps a technician teach one station; a model drafts, a person checks | A proposal. The two documents are still to be written from it. |
| **C** | Change Control: a hall-office app that keeps bench cards right in one hall, with one AI matching task | A proposal. The two documents are still to be written from it. |
| **R** | A business statement proposing a tally review, an off-floor test and a 2027 pilot, with no software yet | One of the two documents. |
| **V** | A business statement that names no solution | One of the two documents. |

**Whichever version is submitted still needs a person to read it and the team's decision recorded.** That is the team's own rule (AGENTS.md rule 7); the slide asks only for "finalised" documents. No version has it yet (section 1). A, B, C, R and V would also need documents written first.

**The gap lists in section 3 are mostly about Thursday.** A gap marked "blocks Gate 1 today" matters for Monday; the rest are work for the build days.

## How to read this

- **H** Hub with Conflict Desk: two documents and proposal. [gate-1/business-statement.md](../gate-1/business-statement.md), [gate-1/technical-solution-overview.md](../gate-1/technical-solution-overview.md), [proposals/gate-1-hub-proposal.md](../proposals/gate-1-hub-proposal.md) (pull request 21, this branch).
- **A** Bench Guide v3: one proposal file. [proposals/gate-1-bench-guide-zero-runtime-ai.md](../proposals/gate-1-bench-guide-zero-runtime-ai.md) (this branch, revised 13 December).
- **B** Station Coach: one proposal file. [proposals/gate-1-station-coach.md](../proposals/gate-1-station-coach.md) (this branch, revised 13 December).
- **C** Station Knowledge and Change Control: one proposal file. [proposals/gate-1-decision-proposal.md](../proposals/gate-1-decision-proposal.md) (this branch, revised 13 December).
- **S** Starter Kit Studio, shown as ElfHub: two documents and prototype captures. opus-review-2/deliverables/01-business-statement.md and 02-technical-solution-overview.md (pull request 18), prototypes/ and prototypes_v2/ (pull request 20).
- **R** Astra review business statement: statement and briefing. astra-review-2/deliverables/01-business-statement.md and astra-review-2/BRIEFING.md (pull request 17).
- **V** Solution-neutral business statement v0.6: a statement naming no solution. [monday-14-docs/deliverables/01-business-statement.md](../monday-14-docs/deliverables/01-business-statement.md) (this branch).

S and R are not on this branch. A, B and C are the drafts that [proposals/option-scoring-13-december.md](../proposals/option-scoring-13-december.md) rated before their revision of 13 December; this file rates them as revised.

## 1. Gaps that most or all versions share

**Nothing is adopted, signed or read by a person.** Every status line says the team has not reviewed the version, [proposals/README.md](../proposals/README.md) records no decision, and no row of [process/ai-usage-log.md](../process/ai-usage-log.md) names a teammate who signed it. This blocks Gate 1 for whichever version is chosen. All seven.

**No working software for Thursday.** No version has the app its demo needs. A has 44 passing tests of its own schema, guard rules and offline-prep contract, and S has captures of a prototype whose source is in no pull request. Everything else is still to be built or, for R and V, not yet specified. All seven.

**No elf uses the product.** The judged journey is an elf who starts with the problem and reaches a useful outcome ([process/deliverables.md](../process/deliverables.md)). In every version that names software, its user is staff; the elf is played by a teammate, drawn in a diagram, or absent. All seven.

**No baseline for the outcome the brief asks for.** Bram said nobody writes shadowing hours down (BRA-24). The technician's tally has not arrived, and it does not separate routine questions from work that needs supervision (OQ-37, HAL-05). Santa said he has set no bar for evidence of savings (SAN-14). So no version can show the brief's outcome moving. All seven.

**The card owner every design needs is unassigned.** Asked alone, Bram could not say who owns the station cards and declined to name an owner (BRA-20; P-06, OQ-32). Pip's one "no" is an app with no named owner (PIP-32, his reaction to a written description). All seven.

**October work rests on hours nobody has.** Bram said veterans' hours for shadowing from October to December are a no (BRA-24), and that hall leads would not walk the floor with a clipboard or collect slips when a hall is behind (BRA-37, his reaction to three proposed tasks). Only S names who collects its October data: the hall lead, for a weekly count and a tick per shift, tasks Bram was not asked about. H, A, B, C, R and V name nobody.

**No reader for any translated text.** Saga wants a translated instruction read by someone who reads the language and knows the station, and no reader has been identified for any language (SAG-36, OQ-33). A's, B's and C's check-ins, S's translated card and R's comprehension tests each rely on a translation.

**Hosting, upkeep and the model route are open.** Pip, shown a proposal, would want to know where an app is hosted, who looks after it in January and who owns it afterwards (PIP-17), and Santa named no owner for a small hall tool in its second season, only three people to ask (SAN-19). That part applies to every version with an app, H included. Pip knows of nothing in the data centre set up to run a language model (PIP-18), and whether hall text may go to an outside model is unanswered (OQ-35). That part applies to A, B, C and S, which plan a model, and stays open in R and V, which have not decided on one.

## 2. What could be submitted at 18:00 today

| What Gate 1 and the demo need | H | A | B | C | S | R | V |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Business statement present | yes | no | partly | partly | yes | yes | yes |
| Technical overview present | yes | no | partly | partly | yes | no | no |
| Both describe the same user, problem and measure | yes | n/a | n/a | n/a | partly | n/a | n/a |
| Says who has the problem | yes | yes | yes | yes | yes | yes | yes |
| Says why it matters | yes | yes | partly | yes | yes | yes | yes |
| States a hypothesis | yes | yes | yes | yes | yes | yes | yes |
| Says how success is measured | yes | partly | partly | yes | yes | yes | partly |
| Says what will be built | yes | yes | yes | yes | yes | no | no |
| Gives an architecture | yes | yes | partly | partly | yes | no | no |
| Says how the pod uses AI to deliver it | yes | yes | yes | partly | yes | no | no |
| Has a demo plan for 17 December | yes | yes | yes | yes | yes | no | no |
| Software exists today | no | partly | no | no | partly | no | no |
| Demo runs on the organisers sample files | yes | no | no | partly | partly | n/a | no |
| Status line gives author, date and review state | yes | yes | yes | yes | yes | yes | yes |

H and S are complete pairs, both needing fixes. R and V are one business statement each. A, B and C are proposals still to become both documents.

## 3. Version by version

### H, Hub with Conflict Desk

**What it is.** Two matched documents typing an answer to all fifteen problems, with one slice: an offline app printing only person-confirmed bench cards.

**Strongest.** Its two documents agree and keep elf records out of the app (overview section 5).

**Gaps.**

1. **Still marked unreviewed** (blocks Gate 1 today, as for every version: see section 1). Both status lines await sign-off names; the risks section still lists checks open "As of 13 December". Closes: a dated decision, names, updated risks.
2. **The elf ends waiting.** In demo journey steps 7 and 8, the played elf is told to wait, with no answer. Closes: name the elf's useful outcome in both.
3. **Nothing built yet.** No app exists, the sixteen failure tests are unwritten, and existing tests check an earlier design (overview sections 3 and 5). Closes: name Tuesday's required tests.
4. **Citations need the knowledge base** (blocks Gate 1 today). The business statement says IDs resolve "in the commit that carries this document", the overview "in the Candy Cane Crew repository"; the repository the documents are submitted to may lack knowledge/. Closes: push knowledge/ too, or reword Sources.

**Also verified.** Unsigned log rows; answer key labelled by one agent; no hours baseline; answers wait on NPE; no stage fallback; Council packet missing; dropped limits; plan contradictions.

### A, Bench Guide v3

**What it is.** A proposal for a hall-office app without run-time AI, controlling one current paper edition per station.

**Strongest.** It alone has tests anyone can run from the repo, and would drop any AI task not beating manual work (sections 4 and 7).

**Gaps.**

1. **No Gate 1 documents** (blocks Gate 1 today). It writes both documents only after selection (section 8, team sync decisions). Closes: write both from sections 1, 5, 7.
2. **The journey's app is missing.** Every demo step needs the office app, print path and hook-versus-spare tracking, all unbuilt (section 8). Closes: a build list and backup cards.
3. **Measure misses the hypothesis.** The hypothesis predicts fewer interruptions, but the headline census counts current cards; nobody records the hours (BRA-24) (section 7). Closes: one predicted indicator with threshold.
4. **Product AI only planned.** The prep tool calls no model, none is named, and its four failure tests are planned (sections 4 and 6). Closes: name the model; commit two failure tests.

**Also verified.** Scope exceeds hours; planned app checks lack an app; expert check of newcomers; unsigned log; no input screener; unlabelled invented content; October verification unowned; dropped limits.

### B, Station Coach

**What it is.** A proposal for a tool helping a technician teach one station: an office model drafts, a person checks.

**Strongest.** It would drop its own software if a plain template works as well (section 5).

**Gaps.**

1. **No Gate 1 documents** (blocks Gate 1 today). B is a discussion proposal whose architecture is one sentence and a three-row table (section 4). Closes: write both, naming model and host.
2. **Nothing of it exists.** No Station Coach code or tests exist; existing tests load another schema (section 4, automated checks). Closes: cut a minimum Thursday build.
3. **The elf's part is acted.** The software's user is an office facilitator; the learner's walk is played with props, without roles or timings (sections 2 and 4). Closes: a timed step list naming players.
4. **No model, host or fallback.** B wants a real model in the demo but names none, Pip knows of no host (PIP-18), and the demo names no step to take if the live call fails (section 4). Closes: name model and host; add a fallback.

**Also verified.** No success threshold; invented conflict cited to DAT-18; multi-hall condition missing; no hours; two findings stretched; counts can identify one elf; pilot roles unnamed; revision unlogged.

### C, Station Knowledge and Change Control

**What it is.** A proposal for a hall-office app keeping bench cards right in one hall, with one live AI matching task.

**Strongest.** Its planned Model-Off test covers the whole office flow without the model (sections 4.4 and 5.2).

**Gaps.**

1. **Stack unchosen, no documents** (blocks Gate 1 today). The stack is left "to be locked by the team before Monday's Technical Overview" (section 4.1). Closes: name the stack; write both documents.
2. **No elf in the demo.** A technician and an office role act every step, though section 3 calls the demo elf-first (section 5.2). Closes: a final step where an elf reads the card.
3. **Failure tests need stretch features.** The demo shows pre-run results for five failure tests, three of which need stretch features (sections 4.4 and 5.2). Closes: map each test to a built component.
4. **The speed claim is untimed.** The hypothesis says stale guidance is caught faster; no measure times it (sections 1 and 5.1). Closes: reword the hypothesis.

**Also verified.** No keep-or-drop bar; undeclared invented content; translated slips nobody reads; no slip collector; Pip's no omitted; October cover missing; dropped limits; unrecorded review claim.

### S, Starter Kit Studio, shown as ElfHub

**What it is.** Two documents for a staff-only tool turning conflicting wiki pages into owner-verified cards, shown in prototype captures.

**Strongest.** It has screens to show, and tables twelve AI failure scenarios with planned tests.

**Gaps.**

1. **Hall view reveals a hidden cell.** The prototype hides one shift's cell but shows the total and the other shift, so subtraction gives 1 of 4; S marks this as open, for the Works Council to settle (hall-view capture). Closes: hide a second cell, or drop the split.
2. **Invented text under real IDs.** The prototype's reject pages, which S declares as fixtures written for the prototype, differ from the sample rows under the same page IDs (SD-42) (topic workspace capture; About screen). Closes: load the sample rows verbatim.
3. **No elf in the journey.** Every on-screen actor is staff; the elf is only the diagram's last arrow (overview, demo scenario). Closes: a labelled beat where an elf uses the card.
4. **Described stack not built.** The overview specifies Python; the captures show a TypeScript prototype whose source is in neither pull request (technology stack; checks capture). Closes: choose and commit Thursday's code.

**Also verified.** Model untested; outcome rests on leads judging elves; prototype shows internal-only banners; translated card loses scope; no hours; no human-check record; figures differ from SD-39; October upkeep.

### R, Astra review business statement

**What it is.** A statement and briefing proposing no software yet: a tally review, an off-floor test and a 2027 pilot.

**Strongest.** It sets a numeric target with a cost stop rule (business statement: hypothesis, decision request and validation plan).

**Gaps.**

1. **No technical overview** (blocks Gate 1 today). The briefing defers architecture and AI use until after its internal Gate A (what exists and what comes next). Closes: write or borrow an overview.
2. **Nothing for an elf Thursday.** R names no software, screen, demo user or input (briefing, how we would test the proposal). Closes: name Thursday's flow and user.
3. **No AI role or tests.** R never says whether the product uses AI, and lists no failure scenarios (briefing). Closes: state the AI role and tests.
4. **Measure cannot move before 2027.** The baseline is unknown, and the tally cannot bound it (HAL-05) (business statement, success metrics). Closes: add a labelled demo-scale check.

**Also verified.** Counts split below hall level; no build plan; header names an internal gate; collector unnamed; Quality's role assumed; readers assumed; separate evidence register; one dropped limit.

### V, Solution-neutral business statement v0.6

**What it is.** A business statement naming no solution, with seven candidate hall-level measures.

**Strongest.** Appendix A traces every figure to its kind and limit.

**Gaps.**

1. **No technical overview** (blocks Gate 1 today). V says "No design is chosen" (Summary); the overview beside it is retired. Closes: pair V with an overview.
2. **AI role left open.** Appendix B leaves open whether AI runs at all; no failure scenario is written. Closes: decide where AI runs.
3. **No main journey.** V names no stage elf, starting question or end state (validation plan and kill criteria). Closes: one paragraph naming elf, question, outcome.
4. **No headline, baseline or target.** Appendix B leaves the headline measure and all targets to the team, and Santa set no bar (SAN-14). Closes: name a headline and draft target.

**Also verified.** October collection on declined hours; not showable from sample; falsifiers lack thresholds; no time-to-work-alone method; hosting conditions omitted; small incident cells; pilot hall not the team's; unlogged check.

### The fifteen problems by type of answer

The five columns count problems shown working in the demo (planned, not built, except in S's prototype captures), designed for later, proposed as agreements, only mentioned, and not addressed.

| Version | To be shown working in the demo | Designed for later | Agreement proposed to NPE | Mentioned only | Not addressed |
| --- | --- | --- | --- | --- | --- |
| **H** | 1 | 3 | 10 | 0 | 1 |
| **A** | 0 | 6 | 0 | 4 | 5 |
| **B** | 4 | 3 | 0 | 1 | 7 |
| **C** | 0 | 6 | 0 | 7 | 2 |
| **S** | 5 | 2 | 2 | 4 | 2 |
| **R** | 0 | 2 | 0 | 13 | 0 |
| **V** | 0 | 0 | 0 | 14 | 1 |

## 4. What one version has that another lacks

- H plans its demo conflict verbatim from the sample (overview, demo journey); B uses seeded fixtures, and S's prototype rewrites the sample rows.
- C plans a Model-Off test of the whole office flow (sections 4.4 and 5.2); B's demo names no step to take if its live model call fails.
- A would keep an AI task only if it beats the manual baseline (sections 4 and 7), a bar C and S lack.
- R has a numeric threshold and cost stop rule (business statement: hypothesis, decision request and validation plan), which B and V lack.

## 5. Ratings for Thursday

These scores forecast the demo on 17 December; the scorers were told to score what is written and what exists, not intentions. They are not a grade for Gate 1, which asks for two documents (see the short version). The scale runs from 1 to 5: 5 is strong on stage with nothing important missing, 3 is workable with visible gaps, 1 would be marked down hard.

Cells read judge / engineer / sponsor → mean (spread); spread is highest minus lowest.

| Version | Business outcome | Working solution | Engineering quality | AI-first execution | Total of four |
| --- | --- | --- | --- | --- | --- |
| **H** | 3 / 3 / 3 → 3.00 (0) | 2 / 2 / 2 → 2.00 (0) | 3 / 3 / 3 → 3.00 (0) | 2 / 2 / 2 → 2.00 (0) | 2.50 / 2.50 / 2.50 → 2.50 (0.00) |
| **A** | 2 / 2 / 2 → 2.00 (0) | 2 / 2 / 2 → 2.00 (0) | 3 / 3 / 3 → 3.00 (0) | 2 / 2 / 3 → 2.33 (1) | 2.25 / 2.25 / 2.50 → 2.33 (0.25) |
| **B** | 2 / 2 / 2 → 2.00 (0) | 1 / 1 / 1 → 1.00 (0) | 2 / 2 / 2 → 2.00 (0) | 3 / 3 / 3 → 3.00 (0) | 2.00 / 2.00 / 2.00 → 2.00 (0.00) |
| **C** | 2 / 2 / 2 → 2.00 (0) | 1 / 1 / 2 → 1.33 (1) | 2 / 2 / 2 → 2.00 (0) | 3 / 3 / 3 → 3.00 (0) | 2.00 / 2.00 / 2.25 → 2.08 (0.25) |
| **S** | 3 / 3 / 3 → 3.00 (0) | 3 / 3 / 3 → 3.00 (0) | 3 / 2 / 2 → 2.33 (1) | 3 / 3 / 3 → 3.00 (0) | 3.00 / 2.75 / 2.75 → 2.83 (0.25) |
| **R** | 3 / 3 / 3 → 3.00 (0) | not scorable | not scorable | 1 / 1 / 1 → 1.00 (0) | not scorable: no technical part |
| **V** | 2 / 3 / 3 → 2.67 (1) | not scorable | not scorable | 1 / 1 / 1 → 1.00 (0) | not scorable: no technical part |

| Version | Main journey | Security, privacy, responsible AI | AI failure scenarios | Could be submitted today as it stands |
| --- | --- | --- | --- | --- |
| **H** | risk / risk / risk | pass / pass / pass | risk / risk / risk | with small fixes / with small fixes / with small fixes |
| **A** | risk / risk / risk | risk / risk / risk | risk / risk / risk | no / no / no |
| **B** | risk / risk / risk | risk / risk / risk | risk / risk / risk | no / no / no |
| **C** | fail / fail / fail | risk / pass / risk | risk / risk / risk | no / no / no |
| **S** | risk / risk / risk | risk / risk / fail | risk / risk / risk | with small fixes / with small fixes / no |
| **R** | fail / fail / fail | risk / risk / risk | fail / fail / fail | no / no / no |
| **V** | fail / fail / fail | pass / pass / pass | fail / fail / fail | no / no / no |

On A's AI use, the sponsor gave 3 for its keep-or-drop rule; the others saw no named model. On C's working solution, the sponsor credited its Model-Off demo; the others saw no code. On S's engineering, the judge credited its records and diagrams; the others saw checks on an unbuilt design; separately, only the sponsor failed S on privacy. On V's business outcome, the judge gave 2 for its unchosen headline, the others 3 for careful sourcing. R and V have no technical part, so working solution and engineering quality could not be scored. The three scorers are one model taking three stances, not three vendors.

## 6. Decisions for the call

1. Choose one version or a stated merge, recorded with a date in proposals/README.md.
2. Decide who plays the elf, their starting question and the useful outcome they reach.
3. Decide whether any model runs, and what Pip (PIP-17, PIP-18) and Helga (OQ-35) are told.
4. Pick one success measure with a baseline and threshold, or claim no outcome (SAN-14).
5. Name the sample rows the demo reads; label every invented station fact on stage.
6. Choose all fifteen problems or one slice, and how to present the unassigned card owner (OQ-32).
7. Assign the four engineers' hours, and name who signs the usage log.

## How this was made, and what was not checked

- Per version: one digest, three gap finders with different lenses (the jury; NPE's people and the evidence rules; the engineer who has to build it) and one refuter.
- 163 gaps were raised; the refuters merged duplicates and kept at most twelve per version, 84 in all; 30 were dropped as not confirmed; the remaining 49 were duplicates merged into a kept gap or fell outside the twelve.
- Three scorers; a script computed means and spreads.
- The writing and checking were run twice, because the first text was too compressed to read. Section 1 was then rewritten by hand in full sentences, by the session that drafted H; one more read-only reader checked it, and its corrections are applied. The short version at the top was added by hand afterwards, by the same session, when a teammate found the file hard to read; it restates sections 2 and 5 and nobody has re-read it.
- No person has read this.
- The prototype's source was unavailable, so that it runs is taken from its README.
- The statements about S and R were checked against snapshots of pull requests 17, 18 and 20, not this branch, when the gaps were refuted and once more after writing.
- Only A's tests were run, and no hour estimate was checked.
