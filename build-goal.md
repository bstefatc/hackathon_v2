> **Status.** Draft by Claude Code for Kostiantyn Morhoyev, 14 December 2026. Not reviewed by the team. It states what the build must achieve by Thursday, not how. The team council decides the how, and records its decisions in a decisions file that does not exist yet (see "Before the council starts").

# Build goal: from Gate 1 to the final demo

This is the brief for the team council that will design the AI delivery system for this week: an orchestrator, dedicated agents, tests, documentation and deployment. That system has to finish the application in one run. The document is self-contained, so an agent that has not seen this conversation can work from it.

## Where we are, Monday 14 December 2026, evening

- **Gate 1 was due at 18:00 Kyiv today** (slides p.8). This document assumes the two documents at the root of this branch are what the pod pushed: [`business-statement.md`](business-statement.md) and [`technical-solution-overview.md`](technical-solution-overview.md), Bench Guide v3.2. **Confirm this first.** Everything below is held against those two documents, and so will the judges' view of Thursday's demo be.
- **This branch, `cleanup/redundant-files`, is the cut for the pod's GitLab.** It is 2 commits behind `origin/main`, and is missing PR 32, which added Oleg's interactive prototype of the v3.2 card process (commit `983e5ce`).
- **The application the Gate 1 overview describes does not exist yet.** Its own component table says so ([§2](technical-solution-overview.md#2-architecture): "None (`app/` absent)").
- **What that overview leans on was removed from this branch** and is only in Git at `09446be`:
  - the SQLite schema, `proposals/bench-guide-schema.sql`;
  - `process/check.py`, `process/guard.py` and `process/ci.py`;
  - the 44 tests in `tests/ai_failures/test_ai_failures.py`;
  - the AI usage log, `process/ai-usage-log.md`.

  Its links to them are broken here, and demo step 6 runs `process.ci`.
- **`decisions.md` does not exist.** `README.md`, `AGENTS.md` and the prototype docs link to it, but it is in no commit. No team decision is recorded anywhere on this branch.
- **The working app in this branch is a different idea:** [`prototype/app/index.html`](prototype/app/index.html), "Картки станцій" (station cards). See decision 1.

## What Thursday requires (fixed by the organisers)

From the organisers' slides (the PDF at the repo root):

| When | What | Source |
| --- | --- | --- |
| Tue 15 – Wed 16 Dec | An end-to-end working slice, mentor feedback, "the Christmas Curveball" (an unannounced change), and failure scenarios, security and human review | slides p.7 |
| Thu 17 Dec | A release candidate, an evidence pack, a 5-minute demo and 3 minutes of questions. This is Gate 2, the final demo. | slides p.7 |
| Judging | Business outcome, working solution (a live end-to-end scenario), engineering quality (tests, architecture, reliability) and AI-first execution (AI across the whole lifecycle), 25% each | slides p.11 |
| A project cannot win if | its main user journey doesn't work; it creates an obvious security, privacy or responsible-AI risk; or the team can't explain or test its important AI failure scenarios | slides p.11 |
| Tools | Claude, provided to every participant. The pod's GitLab repositories, reachable only over the VPN. | slides p.9 |

AI-first execution is a quarter of the score, so **the delivery system is itself part of what is judged.** Its logs, and the record of what humans checked, are demo material. They are not just plumbing.

## Before the council starts: two decisions

The council cannot design the system until the team records these two decisions, with a date, in a new `decisions.md` (`AGENTS.md` rule 7).

### Decision 1: which application we finish

| | A. Bench Guide v3.2, as submitted | B. Station cards prototype |
| --- | --- | --- |
| What it is | A zero-AI hall-office app on `127.0.0.1`: Python, SQLite `STRICT`, PDF prints (Bench Card, Stop Card, First-Hour Walk, Change strip), a read-only Hollow import with rule labels, and a weekly hall report with small cells hidden ([overview §1–3](technical-solution-overview.md)) | One HTML file with state in `localStorage`. Six halls, change requests, interim cards on hazardous stations, bells, review dates, near-miss notes and a report ([prototype README](prototype/README.md)) |
| What exists | The schema (25 tables, 16 triggers), the checkers and the 44 tests, all at `09446be`. Oleg's interactive card-process prototype (`983e5ce`). The six-step demo journey in overview §1 | A working UI with 22 screen captures. A SQLite data model drawn separately (`prototype/domain-schema.sql`). 36 priority 1 requirements ([`business_requirements.md`](prototype/priority_1/business_requirements.md)) |
| What is missing | The app itself: no UI, no server, no PDF output | Tests, a server, a database and PDF output. It also differs from the Gate 1 documents: three languages against English-only, six halls against one, interim cards against the Stop Card, and near-miss notes, which v3.2 does not have |
| Matches what was submitted | Yes | Partly |

**Claude's suggestion, not a team decision:** make A the contract, and reuse B's screens and flow wherever they agree with A. The judges will hold the demo against the submitted overview, and A already has a schema and tests to build on. If the team prefers B, Thursday's demo must say openly where it departs from Gate 1, and why.

An older direction, the Conflict Desk, has build and demo prompts on the unmerged branch `claude/gifted-archimedes-ge1zmb` (`8cfb62d`). Its scope is out of date. Its prompts may still be worth reading for their shape.

### Decision 2: the requirement list the system builds from

The system needs one numbered list of requirements, each with an acceptance check. For A, that list can be the overview's six-step journey (§1), its four schema changes (§3) and the failure table (§5). For B, it can be R1-01 to R1-36. Whichever the team picks, the list becomes the single input to the build, and the Curveball arrives as an edit to it.

## Goals for the application

These hold whichever application is chosen. Each must be shown by a test, not by a claim.

1. **The main journey works end to end, live, in under 5 minutes, every time.** This is the first cannot-win condition. A scripted browser test runs the whole demo journey against a freshly started app with seeded synthetic data. It must pass three times in a row, on a clean machine, before Thursday.
2. **No real NPE data and no elf data.** It holds only synthetic data. There is no table of elves, and reports show roles only, never names (`company §6`, `brief §8`, [overview §3](technical-solution-overview.md#3-data-model-delta-source-labels-roles-and-security)). A test fails the build if either rule breaks.
3. **The Works Council limits hold in every report.** Counts are by hall, small cells are hidden, and there is no per-person, per-bench or per-shift view (overview §3, `EIR-05`, `EIR-50`, `EIR-51`). A test checks each export.
4. **No product AI and no network, if A is chosen.** The app binds to loopback and makes no outbound calls (overview §2 and §5, `AF-E4`). A runtime test proves it.
5. **The safety behaviour the documents promise is enforced in code.**
   - For A: an unclassified or unverified safety station cannot print a Bench Card and shows the Stop Card (`BRA-44`, `BRA-45`).
   - For B: a hazardous station shows the interim card (`HAL-51`).

   Each rule gets a test.
6. **Anyone can run it from one command.** On Windows and macOS, one command installs, seeds and starts the app, and another resets the demo. The README says how.

## Goals for the AI delivery system

This is what the council designs. The goals say what it must achieve; the council picks the orchestration, possibly borrowing from T3 Code.

1. **"First try" means this:** given the chosen application and the requirement list, one run of the system produces a release candidate in which every acceptance check passes. Humans decide, review and merge, but they write no application code. Every time a human has to step in is counted and logged with its reason. That count is the honest measure of "first try".
2. **Planned from the requirements.** Every unit of work traces to a requirement ID, and every requirement has a test. A requirement with no passing test is not done.
3. **Parallel without collisions.** Independent work runs at the same time in isolated copies of the repo. Two agents never edit the same file at once.
4. **Every change is reviewed, by a different model.** Each change is reviewed by a different model from the one that wrote it before a human merges it. The tech overview already promises cross-vendor review (§4).
5. **Tests at three levels, all from one command:**
   - browser tests (Playwright) for every demo step and every screen action;
   - unit and database tests for every rule in goal 5 and every guard in the overview's failure table (§5);
   - the repo checks: IDs and links (`check.py`), claim wording, and the confidentiality scan (`AF-E2`).
6. **Survives the Curveball.** A change to the requirement list re-plans only the work it affects, shows which tests changed, and still reaches green. Target: a mid-size change absorbed within half a day.
7. **Resumable and visible.** A failed or stopped run resumes without redoing finished work. At any moment a teammate can see what is running, what passed, what failed, and what it cost.
8. **Writes its own evidence.** The run produces, without anyone writing it by hand:
   - a test report;
   - the failure-scenario table with each test's result;
   - an AI usage log of which agent and model did what, what a human checked, and what that check changed;
   - screen captures of the journey.

   These are the core of Thursday's evidence pack and of the 45-second "how we used AI" part of the demo.
9. **Documentation stays true.** The README, a short architecture note and the run instructions are regenerated or checked against the code on each release candidate. A doc that names a missing file fails the build, as `check.py` already does for links.
10. **Release is one step, and a human pushes.** The system builds the release candidate, tags it and prepares the push. A teammate pushes to the pod's GitLab over the VPN and opens the commit there to check it.

## Standards from std.md

A teammate asked for the conventions of [std.md](https://std.md) to be set up here. std.md is not a tool and installs nothing. It is a short vocabulary of four ideas. Claude's reading of how they would apply, to be confirmed with the teammate who asked:

| std.md idea | Its meaning, paraphrased | What it would be here |
| --- | --- | --- |
| **standard** | A numbered, versioned rule, marked required, recommended or optional, that can be checked | One `standards.md`: the repo rules from `AGENTS.md`, plus the build's rules (no elf data, loopback only, every requirement has a test). Each rule names the test or checker that enforces it. |
| **entry** | A declared, typed way into the system, with its input checked at the boundary | A list of every way into the app (each screen action, the CSV import, each print, each report export), with its input and its validation. Each entry gets a browser or contract test. |
| **layer** | A bounded responsibility (UI, business, data) that depends only on other layers' declared interfaces | The architecture note names the layers and their interfaces, and a test fails if one layer reaches into another's internals. |
| **value** | A component's worth against a goal, scored on stated, weighted dimensions | Score each work item against the four judging criteria (25% each), and use the score to order the work and decide what to drop when time runs short. |

## Out of scope

- **No AI in the product.** Both Gate 1 documents say so for A. If B is chosen, the same holds unless the team decides otherwise.
- **No real NPE data and no export of data.** See overview §3 on Helga's written approval.
- **Agents never post in the stakeholder chat** unless the person running them asks in that session (`AGENTS.md`).
- **Agents never push to the pod's GitLab.** A teammate does.
- **The repo rules in `AGENTS.md` bind every agent that writes a document,** rules 1 to 9, rule 6 included.
- **No new research or interviews.** The evidence base is closed for the build, unless a mentor or the Curveball reopens it.

## Questions for the council

1. Which parts of T3 Code's orchestration layer can we take as they are, and which need changing for these goals?
2. Which models do which jobs? Claude is provided. Kyw also has Codex and Antigravity through personal subscriptions.
3. What is the token or cost budget for the run, and who stops it?
4. What goes in the evidence pack beyond goal 8? The organisers have not said, so ask a mentor.
5. Who are the two teammates with working VPN and GitLab access for Thursday's push?
6. Does the teammate who asked for std.md want more than the four mappings above?

## Inputs

| What | Where |
| --- | --- |
| Gate 1 documents | [`business-statement.md`](business-statement.md), [`technical-solution-overview.md`](technical-solution-overview.md) |
| Problems and evidence | [`knowledge/problems.md`](knowledge/problems.md), [`knowledge/findings.csv`](knowledge/findings.csv), [`knowledge/constraints.md`](knowledge/constraints.md) |
| Station cards prototype | [`prototype/README.md`](prototype/README.md), [`prototype/app/README.md`](prototype/app/README.md), [`prototype/priority_1/business_requirements.md`](prototype/priority_1/business_requirements.md) |
| v3.2 schema, checkers and tests | `git show 09446be:proposals/bench-guide-schema.sql`, `process/check.py`, `process/guard.py`, `process/ci.py`, `tests/ai_failures/test_ai_failures.py`, `process/ai-usage-log.md` |
| Oleg's v3.2 card-process prototype | `git show 983e5ce:gate-1-candidates/oleg-bench-guide-v3-1/prototype/bench-guide-v3-2.PROTOTYPE.html` |
| Synthetic sample data | [`sample_data/`](sample_data/) |
| Organisers' rules | `AI Hackathon vol 2 — Santa's AI Pod Challenge.pdf`, slides p.7–11 |
