# Prompt: build the Conflict Desk and capture its screens

Status: drafted by a Claude agent on 14 December 2026 at a teammate's request, for whoever picks up the build in a local or cloud session. Not reviewed by the team.

## Before you paste it

- Start Claude Code in the repo root, on a new branch from `main` that holds this file.
- Read the status lines of `gate-1/business-statement.md` and `gate-1/technical-solution-overview.md`, and check the decisions in `proposals/README.md`. If the team changed the plan, edit the prompt first.
- The prompt starts with "Use a workflow", which lets Claude run a Workflow script like the team's `.claude/workflows/gate1-*.js`. If your Claude Code has no Workflow tool, it should run the same phases one after another.
- Screen captures need Playwright with Chromium. Cloud sessions have both installed. On a laptop, Claude should ask before installing them.

## The prompt

```text
Use a workflow. Build the Conflict Desk, the working slice described in gate-1/technical-solution-overview.md, and capture its screens the way prototypes_v2/ captures the ElfHub prototype. Today's plan (overview section 6): build Tuesday 15 and Wednesday 16 December, code freeze on Wednesday after the hours held for the Christmas Curveball, release candidate and demo on Thursday 17 December.

Read first:
- AGENTS.md. Its nine rules apply to everything written.
- gate-1/technical-solution-overview.md, all of it, and gate-1/business-statement.md (hypothesis, M1, "Checks on 17 December").
- proposals/gate-1-hub-proposal.md sections 5, 6, 8 and 10: the step table, failure tests F1 to F21, build items 1 to 21. For anything those sections only summarise, the slice's full specification in proposals/gate-1-converged-proposal.md.
- proposals/README.md. Team decisions recorded there win over everything else.
- review/gate-1-priority-coverage.md: open findings on the two documents.
- prototypes_v2/README.md and prototypes_v2/02-topic-workspace/README.md: the capture format to copy.
- .claude/workflows/gate1-write.js: the workflow pattern to copy, with one shared preamble for every agent, phases, Opus agents, a named set of files each agent may write, adversarial readers, one fix round and a cold gate.
Where the two gate-1 files and the hub proposal differ, the gate-1 files are the plan (hub section 10 says so). Number demo steps 1 to 9 and failure tests 1 to 16 as the technical overview does.

What to build (overview sections 1, 2 and 5):
- Python 3.11 standard library only, in a new folder app/ (propose another name if the team has one). http.server bound to 127.0.0.1, sqlite3, browser print to PDF. No AI model and no network library anywhere in app code; a guard check fails the build if one is imported.
- The loader opens only sample_data/hollow_page_index.csv, hollow_page_texts.csv and onboarding_course_slides.csv. It hashes them, checks their columns, refuses any other path and reduces author and owner to a has-owner flag. The app never opens elfhr_seasonal_extract.csv or workplace_incident_log.csv. Survey counts come from a separate script outside app/, with cells of 10 or under shown as "not shown".
- Reuse topic(), text_class(), TEXT_CLASS and NO_OWNER from process/sample_data_profile.py; do not rewrite them.
- Screens and outputs, in the order of the demo journey (overview section 1, steps 1 to 9): load; question board; trays sheet; confirm form; print (A6 card and notice list); revisions (routed card); bench moment and change (interim card, take-down alert); proof (M1 panel, with the same counts on the command line). Also the screens kept for questions: rejects, safety hold, lane board and course check.
- The store has no table or column that could hold an elf identifier. A confirmer is stored as a role from a fixed list plus a month.
- Label every invented input on screen: the watermark "DEMO: chosen by a team member", the invented find-points, the tray location and the change event.
- On the delivered rows the demo must reach this end state. Before the change: 1 confirmed (the staged tray answer). After it: 0 confirmed, 2 routed, 1 open, and 0 hazard or setting lines printed.
- Leave the rules in config tables and rule lanes, so that Wednesday's changed requirement goes into config with its acceptance test written first (overview section 6).

Tests (overview sections 3 and 5):
- The 16 failure tests, a full-journey test from load to the end state, the schema test and the import guard. An always-refuse build must fail.
- A separate agent writes the tests from the spec without seeing the code, as the overview promises.
- Point python -m process.ci at app/. Replace, do not repoint, the checks that test the earlier Bench Guide design (overview section 5).
- python -m process.ci and python process/check.py must both pass.

Screen captures (copy prototypes_v2/):
- Drive the running app with Playwright through its own actions, so each state is real.
- One folder per screen under prototypes_v3/, or a name the team prefers. PNGs at 1440 px wide, plus 390 px where it matters.
- A README in each folder with one caption per image.
- A top-level README with the status banner, a table of screens, how the captures were made, and what was not shown or tested. Unlike prototypes_v2, the source is in the repo, so say where.

Workflow shape (adapt the gate1 pattern; keep under about 10 agents unless I raise the limit):
1. Spec freeze. One agent turns the two gate-1 files, hub sections 6, 8 and 10, and any team decision into process/conflict-desk-spec.md, listing every screen, rule, file and test with the line it comes from.
2. Build. Coding agents by the roles of overview section 6 (P1 rules, P2 app, P3 output), each writing only its own modules.
3. Blind tests. P4's tests, from the spec alone, in a fresh context.
4. Attack. A red team runs the failure table, the privacy rules of section 5, escaping of Hollow text and the bind address. A cold juror walks the demo journey and checks the end state.
5. Fix. One round.
6. Capture. Screenshots and READMEs.
7. Gate. A cold read that runs CI and the journey and reports what passes and what does not.
Each agent writes only the files its task names. Never commit, push or switch branch inside the workflow; I review and commit afterwards.

Raise this with me before building; do not build it silently. review/gate-1-priority-coverage.md finding 3 suggests printing a one-hall first-morning sheet (P-04) through the same print path, so the demo elf ends with something in hand rather than an interim card that says "wait". That needs a team decision recorded in proposals/README.md (AGENTS.md rule 7), and hours taken from the overview's cut line.

Afterwards:
- Draft rows for process/ai-usage-log.md, for a teammate to sign.
- Compare what was built with the overview's plan and cut line.
- List every failing check, with its output.
```
