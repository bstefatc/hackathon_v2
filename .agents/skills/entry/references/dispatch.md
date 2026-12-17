# Dispatch

For the orchestrator: how to brief a role, judge its report and spend the fix attempts. Adapted
from obra/superpowers (MIT, see [SOURCES.md](SOURCES.md)).

**Core principle:** a fresh agent per phase, slice or fix, briefed from files. It never inherits
your history. You coordinate and rule; the gate scripts decide.

## How to dispatch

Spawn one subagent, synchronously, and wait for its report before the next step. Point it at
its role file, `.agents/skills/entry/roles/<role>.md`, and add the brief below.

The role file's `tier` names the model strength and the reasoning effort. Map both to what your
harness offers, and set both explicitly on every dispatch:

| Tier | Roles | Model | Effort |
| --- | --- | --- | --- |
| `fast` | `docs` | the fastest and cheapest: Haiku 5.5, Luna or equivalent | `medium`; Luna `xhigh` |
| `standard` | `spec`, `builder`, `reviewer` | the default coding model: Sonnet 5.5 or equivalent | `high` |
| `strong` | `planner`, `builder-escalation` | the strongest reasoning model: Opus 5.5, Pro or equivalent | `medium` |

What your harness cannot set per subagent, the role inherits from the session.

**Without subagents**, run the roles inline, one after another in the same phase and slice order:

1. Before each role, read `output/log.md`, the role file and every file its brief would name
   fresh from disk. Work from those, not from what you remember of them.
2. Do that role's work only, then write its summary and status line.
3. Run the same gate, and log the same line with `(inline)` in the note.

In that mode "dispatch" below means "run the role inline".

## The brief

Four things, as short lines:

1. Where the work fits: `Phase build, slice S3 of 5`, `Review`, `Review fix, attempt 2 of 2`,
   `Review re-check after fix attempt 1`.
2. Its inputs as paths: the slice name in `output/plan.md` (the builder reads the design
   and its own section, not the other slices), `output/test-report.md`, the latest review file with
   the open High and Medium IDs that `gates.py review` printed, and for a re-check the files the
   fixer changed.
3. What those files cannot know: the `D-<n>` made since they were written that bind this work.
4. Your ruling on any ambiguity you noticed in its inputs, as a `D-<n>`.

The brief carries facts, not advice: the role chooses its own solution. Name a file
instead of pasting from it. Whatever you paste, and whatever a subagent prints back, stays in
your context and is re-read on every later turn.

## Rulings, not stalls

When you hit a conflict, a plan defect or a report that leaves something open, rule on it and
keep going. A ruling that binds later work is a decision (constitution, **Decisions**); put what it
costs if wrong in the reason. The one question that goes to the user is a target proposed as
`Status: skipped`: show the story, the `D-<n>` and its reason, and wait for an explicit yes
before `plan`.

## The ledger: `output/log.md`

Your memory does not survive compaction, and an orchestrator that lost its place re-dispatches
finished work, the most expensive failure there is. Before every dispatch, read
`output/log.md`. A slice or fix with a green line is done, and a blocked one is closed.
Resume at the first one with neither.

Name fix work in the phase column, `build S3 fix 1` or `review fix 2`: `harness/budget.py`
counts fix attempts by that word.

## Before the first build dispatch: scan the plan once

For each pair of slices that share a file, endpoint, table or component: does what one produces
match what the other consumes? For each slice alone: do its named tests match its endpoints and
screens? For the plan as a whole: does it keep the project conventions? Rule on each conflict
before `S1`. A clean scan needs no comment.

## Handling the report

The report is a claim, and the gate is the evidence.

- **DONE:** run the gate. If it contradicts the report, the result is red.
- **DONE_WITH_CONCERNS:** read the concerns before the gate. A correctness or scope concern goes
  into the next fix brief, or becomes a ruling if it is about the spec. An observation goes
  into the known issues of `output/REPORT.md`.
- **BLOCKED:** find the cause and change something before you dispatch again.
  - Missing context: dispatch with the missing facts. This counts as the next attempt.
  - Needs more reasoning: the next attempt is `builder-escalation`.
  - The plan or spec is wrong, or an existing test needs changing without authorization: rule on it,
    and name the `D-<n>` in the next brief. If you let an existing test change, add its line to the slice's
    `**Existing tests:**` too, because the reviewer audits against the plan.
  - Attempts used up: mark it **blocked** with the agent's last error.

## Attempts

- **Red `spec`, `plan` or `deliver` gate:** dispatch the same role with the gaps the gate
  printed, at most twice. **Malformed review file:** once. Still red or malformed: log it **blocked**.
  After a blocked `spec` or `plan`, close the run: the later phases would build on nothing.
- **A `deliver` gap in `output/test-report.md`** (not green, or no passing test for a target) is not
  the `docs` role's to fix. If blocked work causes it, log the gate as red with that reason and
  close the run. Otherwise the report is stale: run `verify.py` with every target not skipped, then
  the gate again.
- **Fix attempt 1, `builder`:** the failing input, which is `output/test-report.md`, or the review
  file with **every** open High and Medium ID in one brief. Low findings are reported, not
  fixed.
- **Fix attempt 2, `builder-escalation`:** when `verify.py` is still red, or the re-check still
  lists an open High or Medium. A fresh agent with the latest inputs and this line:
  `A builder attempted this once and left it red; you own it now. It changed: <files>.`
- Still red after attempt 2: **blocked**. Go on with the work that does not depend on it.

Dispatch every fix, even a one-line one. Your context stays clean for coordination, and the
builder's test-first and verify discipline applies.

## Dispatching the reviewer

Give it the inputs and nothing that pre-judges a finding. Delete phrases such as "do not flag",
"at most Low" or "the plan chose": the basis in the review file and the fix loop settle those.

A **re-check** brief names the review file it re-checks, the file to write
(`output/review-<k>-recheck-<a>.md`) and the files the fixer changed. Leave out which findings
the fixer says it fixed: the reviewer judges that from the code, the tests and any screenshots.

## Close: report your rulings

List every ruling you made, in order, in the decisions section of `output/REPORT.md`. A ruling that is
never reported is a decision made in secret.

## Rationalizations to reject

| Excuse | Reality |
| --- | --- |
| "The builder said DONE, skip the verify run" | The report is a claim. `verify.py` is the gate. |
| "The spec looks complete, the gate is just pedantic" | Dispatch again with the gaps it printed. |
| "The fix is green, no need to re-check it" | Green tests do not show the finding is gone. The re-check does. |
| "It's a one-line fix, I'll do it myself" | Dispatch. The fix needs the builder's discipline, and you need the context. |
| "Paste the last summary so it has context" | It has the files. |
| "Same brief again, it may pass this time" | A retry needs something changed: facts, model or a ruling. |
| "I'll ask the user" | Only for a skipped target. Otherwise rule, record, keep going. |
| "I remember S2 finished" | Read `output/log.md`. |
