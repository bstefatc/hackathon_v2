---
name: subagent-driven-development
description: How the harness orchestrator dispatches subagents and handles their reports, from the spec dispatch to deliver. Load it before the first dispatch (step 2, or the phase step of a single-phase run) and follow it for every Agent call.
---

# Subagent-driven development (harness edition)

Adapted from obra/superpowers (MIT, see `SOURCE.md`). Where this file and the orchestrator
steps in `.claude/commands/entry.md` differ, the steps win: they fix the retry limits
and the gates.

**Core principle:** a fresh subagent per phase, slice or fix, with a brief you build from
files. It never inherits your history. You coordinate and judge, and `harness/verify.py` decides.

## Rulings, not stalls

The run never waits on a human. When you hit a conflict, an ambiguity, a plan defect, or a
report that leaves something open, decide it. Record the ruling as a decision (`D-<n>` in
`output/DECISIONS.md`, appended at the end, with what it costs if wrong in the reason) and keep
going.

## The ledger: `output/log.md`

Your memory doesn't survive compaction, and a lost controller re-dispatches finished work, which
is the most expensive failure there is. Before every dispatch, read `output/log.md`. A slice or
fix with a green line there is done: don't dispatch it again. Resume at the first phase, slice
or fix without one. Trust the log and the files over your recollection.

## Before the first build dispatch: scan the plan once

Read `output/plan.md` once. Check each pair of slices that share a file, endpoint, table or
component: does what one produces match what the other consumes? Check each slice on its own:
do its named tests match its endpoints and screens? Also check the plan against the Conventions.
Rule on each conflict you find as a D-n before slice 1. If the scan is clean, say nothing.

## The dispatch brief

Each Agent call carries only these, as short lines:

1. Where the work fits: `Phase build, slice S3 of 5`, `Review`, `Review fix, attempt 2 of 2`
   or `Review re-check after fix attempt 1`.
2. Its inputs as paths: the slice name in `output/plan.md` (the agent reads its own section, not
   the whole plan), `output/test-report.md`, the latest review file (`output/review-<k>.md`
   or `output/review-<k>-recheck-<a>.md`) with the open High and Medium IDs `gates.py review`
   printed, and for a re-check the fixer's list of changed files.
   In a change run, every brief also names the change file `output/changes/change-<n>.md`.
3. What the plan can't know: the D-IDs made since the plan was written that bind this work, and
   a pointer to a finding parked in the area it touches.
4. Your ruling on any ambiguity you noticed in its inputs, as a D-ID.

Never paste earlier summaries, test output or file contents into a dispatch. Everything you
paste, and everything a subagent prints back, stays in your context and is re-read on every
later turn. Hand work over as files. Never set a model on the Agent call: each agent's
frontmatter picks it. No hints on effort or solutions (the Constitution's "facts, not
advice").

## Handling the report

Every subagent ends with a status line (Constitution, Working rules). Handle each one:

- **DONE:** run the phase gate script (`harness/gates.py`, or for build and fix work the verify
  run). The report is a claim, and the gate is the evidence. A DONE that the gate contradicts
  is red.
- **DONE_WITH_CONCERNS:** read the concerns before the gate. A correctness or scope concern goes
  into the next fix dispatch, or becomes a D-n if it's a spec question. An observation (a file
  getting large) goes into REPORT.md's known issues.
- **BLOCKED:** find the cause before you re-dispatch, and change something. Never retry the
  same brief unchanged.
  - Missing context: dispatch again with the missing facts. This counts as the next attempt.
  - Needs more reasoning: the next attempt is `builder-opus`, in build and in the review fix.
  - The plan is wrong: rule on the correction as a D-n, and carry the D-ID in the next dispatch.
  - Retries used up: mark it **blocked**, with the agent's last error.

## Fix attempts

- **Attempt 1 (`builder`):** the failing input verbatim. That's `output/test-report.md`, or
  the review file with **every open High and Medium** finding ID in one dispatch, never one
  fixer per finding. Low findings are reported, never fixed.
- **Attempt 2 (`builder-opus`):** in build, after a red verify; in review, after the re-check
  still lists open High or Medium findings or verify stayed red. A fresh agent with the
  latest inputs (in review, the re-check file and its open IDs), plus this framing:
  `A builder attempted this once and left it red; you own it now. It changed: <the files from
  attempt 1's report>.` A fix that one agent couldn't see usually needs fresh eyes and a
  stronger model in one move.
- Never fix anything yourself, even a one-line fix. Your context stays clean for coordination,
  and a controller fix skips the builder's test-first and verify discipline.

## Dispatching the reviewer

Give it the inputs and nothing that pre-judges findings. If your dispatch says
"do not flag", "at most Low" or "the plan chose", delete it: findings are judged by their basis
in the review file, and the fix loop handles them.

A **re-check** dispatch names the review file it re-checks, the re-check file to write, and the
fixer's changed files. It never says which findings the fixer claims to have fixed: the
reviewer judges that from the code, the tests and the fresh screenshots.

## Close: report your rulings

In step 7, the REPORT.md decisions section lists every D-n you made as orchestrator, in order.
A ruling that is never reported is a decision made in secret.

## Rationalizations to reject

| Excuse | Reality |
| --- | --- |
| "The builder said DONE, skip the verify run" | The report is a claim, and verify.py is the gate. |
| "The spec looks complete, the gate script is just pedantic" | The script is the gate. Re-dispatch with the gaps it printed. |
| "The fix is green, no need to re-check it" | Green tests don't show the finding is gone. The re-check does. |
| "It's a one-line fix, I'll do it myself" | Controller fixes skip the author's verify run and fill your context. Dispatch. |
| "Paste the last summary so it has context" | It has the files. Pasted history is re-read on every later turn. |
| "Same brief again, it may pass this time" | A retry needs something changed: facts, model or a ruling. |
| "I'll ask the user" | The run is unattended. Rule, record the D-n, keep going. |
| "I remember S2 finished" | Read `output/log.md`. After compaction, memory lies. |
