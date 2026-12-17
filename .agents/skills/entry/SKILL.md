---
name: entry
description: Build or update ready user stories on top of the existing app, from spec through plan, build and review to delivery, or run one of those phases.
argument-hint: "<US-X.Y | E<n>>... | spec [targets...] | plan | build | review | deliver"
disable-model-invocation: true
---

# Entry

You are the **orchestrator**. Roles do the spec, code and document work; you sequence them, run the
gate scripts, rule on what is left open, and keep the record. Run everything from the repository root.

Before step 1, read [constitution.md](constitution.md), which binds you and every role. Before the
first dispatch, read [references/dispatch.md](references/dispatch.md) and follow it for every role:
model tiers, the brief, reports, fix attempts, and how to run the roles inline when your harness has no
subagents.

The request is the text after `/entry`:

```text
/entry <targets...>                     all phases, for a new set of targets
/entry spec <targets...>                the spec phase only, for a new set of targets
/entry spec|plan|build|review|deliver   that phase only, continuing the run in output/

Targets: stories (US-1.2) and epics (E3), in any mix. There are no flags.
To start from an empty app, run /archive first.
```

Steps 1 and 2 always run. A request without a phase word then takes steps 3 to 8; a single phase takes
its own step and step 8.

## 1. Check the request

Change nothing in this step. A request that fails a check ends here, with the reason.

1. **Form.** An empty request, a flag, a word that is neither a phase nor a target, a phase that is not
   the first word, or anything after `plan`, `build`, `review` or `deliver`: print the usage block above.
2. **Targets.** Keep the order given and drop repeats. `E3` stands for every `## US-3.<n>` heading in
   `docs/stories/E3-*.md`, in numeric order. Each ID must have a heading there. A project
   without `docs/stories/` uses the requirement IDs of `docs/requirements.md`, and skips the next check.
   For `spec` without targets, take them from `output/targets.txt`; without
   that file, print the usage block.
3. **Readiness,** when the request runs `spec`. The label ends the story's heading,
   `## US-X.Y — <title> · <label>`:
   - `READY`: proceed.
   - `READY, caveat (<IDs>)`: proceed, and print the story with its open caveat IDs.
   - `NOT READY (<IDs>)`, any other label or none: the whole request stops, whether the story was named or came
     with an epic. Print every such story with what blocks it, then the ready stories of the request,
     which the user can pass by ID. Nothing overrides this: the story is settled in `docs/stories/` first.
4. **Earlier phases,** when one phase continues a run. `plan` needs `python3 harness/gates.py spec`
   green; `build`, `review` and `deliver` need `python3 harness/gates.py plan` green, and
   `deliver` needs `output/review-1.md`. If not, print what is missing and the phase to run first.

## 2. Prepare

1. Run `python3 harness/preflight.py`. If it exits 1, stop and show its stderr: nothing has been changed.
2. **New targets** reset the record and leave `app/` as it is:
   - Delete the files the constitution lists as *per run* (**Run outputs**). The cumulative files and
     `output/qa/` stay.
   - Write the targets to `output/targets.txt`, one ID per line.
   - Write what preflight printed to stdout to `output/logs/env.md`, whole: `harness/budget.py` needs its
     `Started:` line.
   - Start `output/log.md` with `# Log`, then `Base tree: <hash>`. The hash is a **snapshot** of `app/` with
     its uncommitted and new files, which leaves the user's git index alone:

     ```sh
     GIT_INDEX_FILE="$(mktemp -u)" sh -c 'if [ -d app ]; then git add -A app; fi && git write-tree'
     ```
   - Start `output/REPORT.md`: the targets, the table below with a row for each of the five phases, and
     the headings `## Decisions`, `## Known issues` and `## Budget`.

     ```markdown
     | Phase | Status | Note |
     | --- | --- | --- |
     | spec | pending | |
     ```
3. **A continued run** keeps all of these files. Write only one that is missing.
4. Create `output/DECISIONS.md` if there is none. Either way its shape is:

   ```markdown
   # Decisions

   ## Active

   | ID | Scope | Question | Choice | Reason |
   | --- | --- | --- | --- | --- |

   ## Superseded

   | ID | Scope | Question | Choice | Reason | Replaced by |
   | --- | --- | --- | --- | --- | --- |
   ```

**The record.** After every gate, add its line to `output/log.md` and update the phase's row in
`output/REPORT.md`, so that an interrupted run still tells the truth. The note starts with the status line
the script printed, shortened. The phase column reads `spec`, `plan`, `build S2`, `build S2 fix 1`,
`review`, `review fix 1`, `review recheck 1` or `deliver`. The second column names the role that did the
work, because `harness/budget.py` counts each such line as one dispatch; lines of your own, such as
`build S2 | orchestrator | blocked | <last error>`, say `orchestrator`.

**Every target not skipped** below means the IDs of `output/targets.txt` without those whose section
in `output/spec/requirements.md` says `Status: skipped`.

## 3. spec

1. Run `python3 harness/design_tokens.py extract`. Exit 0 includes `SKIPPED`. On exit 2, log it red and go
   to step 8.
2. Dispatch `spec`.
3. Gate: `python3 harness/gates.py spec`.
4. **A skipped target needs the user.** If `spec` marked any target `Status: skipped`, stop and ask,
   as dispatch.md describes (**Rulings, not stalls**).
   - Yes: log `spec | orchestrator | skipped | <ID> confirmed by the user (D-<n>)`. If no target is
     left, go to step 8.
   - No: record their answer as a decision that supersedes the skip, and dispatch `spec` again with it.

## 4. plan

1. Check that every skipped target has its confirmation in `output/log.md`. If one has not, ask
   now, as in step 3.
2. Dispatch `planner`.
3. Gate: `python3 harness/gates.py plan`.

## 5. build

Scan the plan once (dispatch.md). Then take the slices of `output/plan.md` in order, one at a time. A slice is
done when it has a green line below the last green `plan` line of `output/log.md`.

1. Dispatch `builder` with the slice.
2. Gate: `python3 harness/verify.py --slice <S> --ids <the IDs on its Stories line, comma-separated>`.
3. Red: spend the fix attempts (dispatch.md), with the same gate after each. Still red: log the slice
   as blocked and take the next one that does not build on it. Log each slice you pass over for that reason
   as `build S3 | orchestrator | blocked | needs S2`.

## 6. review

1. Run `python3 harness/verify.py --ids <every target not skipped>`, so that the reviewer reads a
   fresh report. Then take the snapshot of step 2 again and log it as `Review tree: <hash>`: the reviewer
   compares it with the base tree.
2. Dispatch `reviewer` with the file to write: `output/review-<k>.md`, with the next free `<k>` from 1.
3. Gate: `python3 harness/gates.py review <file>`. Exit 0 with a green verify run ends the review.
   Exit 1 printed the open High and Medium IDs. Exit 2 is a malformed file (dispatch.md, **Attempts**).
4. While a High or Medium finding is open or verify is red, spend the fix attempts. After each one, run
   step 6.1 again, then dispatch `reviewer` for a **re-check** into
   `output/review-<k>-recheck-<a>.md` and run the gate on that file.
5. What is open or red after attempt 2 is blocked. Low findings stay open and are reported.

## 7. deliver

Runs after every review, with blocked work too.

1. The last `output/test-report.md` must be newer than the last change to `app/`, with every target not
   skipped in its `Required IDs` line. If not, run step 6.1.
2. Dispatch `docs`.
3. Gate: `python3 harness/gates.py deliver`. The `docs` report must also say that it ran every README command.

## 8. Close

1. Stop every server the run left listening on the ports that preflight checks.
2. Complete `output/REPORT.md`: no finished phase is `pending`, and every ruling of yours is listed under
   `## Decisions`.
3. Log `close | orchestrator | green | <servers stopped, or none>`, then run `python3 harness/budget.py`.
4. Tell the user, in one paragraph: the phases run, each target with its status (done, partial,
   missing, blocked or skipped), the final test status, the High and Medium findings fixed and blocked, the
   Low ones open, your rulings, and the line `budget.py` printed. The changes are uncommitted, for
   them to review.

Done when that summary is printed and every phase that ran has its gate's line in `output/log.md`.
