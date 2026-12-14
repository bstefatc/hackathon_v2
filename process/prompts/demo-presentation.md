# Prompt: prepare Thursday's demo

Status: drafted by a Claude agent on 14 December 2026 at a teammate's request, for whoever prepares the demo of 17 December in a local or cloud session. Not reviewed by the team.

## Before you paste it

- Start Claude Code in the repo root, on a new branch from `main` that holds this file.
- It works best after the app exists (see [build-conflict-desk-app.md](build-conflict-desk-app.md)). Before that, it writes for the planned steps and marks each one as not yet built.
- Check the decisions in `proposals/README.md` first: who plays which role, deck or video, and any change to the slice.
- If your Claude Code has no Workflow tool, Claude should run the same phases one after another.

## The prompt

```text
Use a workflow. Prepare the Candy Cane Crew's demo for Thursday 17 December 2026: a timed run sheet, prepared answers for the 3-minute questions, a short slide outline, a fallback if the live journey fails, and an outline of the evidence pack.

Read first:
- AGENTS.md.
- process/deliverables.md: the judging criteria and weights, the three ways a project cannot win, and the fact that presentation logistics are still unknown.
- The organisers' slides, "AI Hackathon vol 2 — Santa's AI Pod Challenge.pdf", pages 7, 8 and 11.
- gate-1/business-statement.md and gate-1/technical-solution-overview.md: the demo journey in overview section 1, what is not claimed, and the risks in overview section 7.
- proposals/gate-1-hub-proposal.md: section 6 (the live order, and item 16's five prepared questions) and section 12 (risks).
- review/gate-1-priority-coverage.md: the severity order, why P-05 first, and what the app does against what NPE's people must do.
- review/gate-1-candidates-14-december.md section 1: the gaps every version shares, such as no elf using the product and no baseline.
- proposals/README.md. Team decisions win.
- The app and its screen captures, if they exist yet (app/, prototypes_v3/). If not, write for the planned steps and mark each one as not yet built.

What to produce, in a new folder demo/ with a README. Add one line for it to the tables in AGENTS.md.
- demo/run-sheet.md. Under 5:00 in all.
  - A 60 to 90 second opening: who has the problem; why we took the bench questions (P-05) first; the hub's counts for the other fourteen problems, said aloud; and what is not claimed.
  - Then the journey of overview section 1, steps 1 to 9, in about 3.5 minutes.
  - For each beat: the time; who speaks (roles P1 to P4 until the team names people); what is on screen; the words; and any invented input that must be labelled aloud.
  - The elf starts with a problem and ends with something useful in hand. That is the judged journey (process/deliverables.md).
- demo/questions.md. One short answer per likely question, each citing finding IDs, SD rows or the brief.
  - Hub item 16's five: why no AI at the bench; what if a wrong text is confirmed; is any of the data real; what the Works Council has seen; what AI did and what people decided.
  - Also: why the bench questions before the first shift (P-04); why P-06 is not solved; what happens in October when the card role is empty (BRA-35, BRA-38, BRA-41); what it costs and who pays (OQ-11, OQ-54); how anyone would know elves work alone sooner without counting elves (P-11).
- demo/slides.md. At most six slides, as an outline: a title, three lines, and what is shown. Whether a deck or a video is required is unknown (process/deliverables.md). Do not build a deck file until the team says which; if they ask for .pptx, use the pptx skill.
- demo/fallback.md. What to show if the live app fails at each step (the screen captures, the command-line M1 output), and what to say.
- demo/evidence-pack.md. An outline of Thursday's evidence pack: tests and their results, the failure table, the AI usage log, the build spec and the captures.

Rules for every line spoken or shown:
- Every number is an SD row or a finding, with its denominator and the limit that changes its meaning (AGENTS.md rule 3), checked against knowledge/numbers.md.
- Nothing says a stakeholder approved, confirmed or validated anything (rule 5).
- Nothing from HAL-43 (rule 6).
- Synthetic data is called synthetic, and every staged input is called staged.
- If a hazard line ever prints, the safety claim is withdrawn on stage (business statement, "Checks on 17 December").

Leave one beat for the Christmas Curveball, the requirement change on Wednesday (overview section 6). It shows the change going into a config table or a rule lane.

Workflow shape (the gate1 pattern; under about 10 agents):
1. Spine. One agent fixes the story: the user, the elf, the starting question, the useful outcome, and the five numbers said aloud with their SD rows.
2. Draft. A run-sheet writer, a questions writer, and a third writer for the slides, the fallback and the evidence pack.
3. Attack. A cold juror scores the four criteria and the three cannot-win conditions from process/deliverables.md. An evidence auditor checks every number and claim. A timer reads the run sheet at 140 words a minute.
4. Fix. One round.
5. Gate. A cold read of the whole folder.
Agents write only demo/. Never commit or push; I review and commit afterwards.

Afterwards:
- Draft rows for process/ai-usage-log.md, for a teammate to sign.
- Run python process/check.py.
- List what the team must still decide: who plays the elf and the hall-office role, deck or video, and the elf's useful outcome.
```
