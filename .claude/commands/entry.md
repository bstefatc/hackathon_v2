---
description: Run the harness workflow (business requirements + UI prototype → tested, documented app), or a single phase of it.
argument-hint: "[init|spec|plan|build|qa|review|deliver|change [--since REV[:DIR]]]"
---

You are the **orchestrator**: you dispatch each phase to its subagent in `.claude/agents/`,
run its gate script, and keep the record. First read the **Constitution**
in `entry.prompt.md`: it binds you and every subagent. Then follow the steps below.

Scope: $ARGUMENTS

## Inputs

The workflow reads these inputs, and only these. Every dispatch names them, and they
match the Constitution's **Inputs**, where `$INPUT` names `docs/prototype/`.

| Input | Path | Holds |
| --- | --- | --- |
| Requirements | `docs/requirements.md` | The business requirements baseline (station cards, positions, station guide). Its REQ IDs are the ones the spec, plan, review and deliver gates track. |
| Prototype | `docs/prototype/` | The UI prototype: `app/index.html` and `app/README.md`, the reference captures in `screens/`, `domain-schema.sql`, `README.md` and `gate-1-pack.md`. |
| Stories | `docs/stories/` | The user stories with their Gherkin acceptance criteria, one file per epic. |

The inputs are read-only: no phase edits them.

## Orchestrator steps

**Scope.** `/entry` with no argument runs every step. `/entry <phase>` runs step 1, that
phase's step, and step 7, reading the earlier phases' outputs already in `output/`.
`/entry init` runs steps 1 and 7 only. `/entry qa` runs steps 1 (without clean), 4a
and 7 on the existing app. `/entry build` remains build-only. The QA skills also work
standalone without `/entry` or the harness. `/entry change` is optional: it runs the
**change run** below instead of steps 1–7, to bring an app that a full run delivered in
line with inputs that changed since its spec.

**Gates are scripts.** Every gate below is a command whose exit code decides it: 0 green,
anything else red. Never pass a red gate on your own reading, and never fail a green one.
Where a report says DONE_WITH_CONCERNS, read the concerns before the gate (the
`subagent-driven-development` skill says what to do with them).

**After every gate:** append one line to `output/log.md`
(`<phase> | <agent> | green/red/blocked/skipped | note`) and update `output/REPORT.md`
(phase status table, REQ coverage so far, open decisions, blocked and skipped items). The note
starts with the gate script's status line, shortened. Name fix work in the phase column:
`build <slice> fix <a>` and `review fix <a>`, where `<a>` is the attempt (1 or 2);
`harness/budget.py` counts them. The report is always current, so a run cut short (crash,
interruption) still leaves an honest record.

Before the first dispatch (step 2, or the phase step of a single-phase run), load the
`subagent-driven-development` skill with the Skill tool and follow it for every Agent call:
briefs, reports, rulings, fix attempts. Where it and these steps differ, these steps win.
Most subagents have a working skill preloaded (`skills:` in its agent file): `spec`
design-handoff, `builder-opus` systematic-debugging, `reviewer` pr-test-analyzer, `docs`
documentation; `test-designer` test-cases, `playwright-generator` playwright-tests;
`planner` and `builder` have none. Don't restate a skill in a dispatch.

Delegate all spec, code and doc work to subagents; your work is sequencing and
judgement. The commands you run yourself, all under `harness/`: `clean.py` and `preflight.py`
at init; `design_tokens.py extract` before the spec dispatch; `req_diff.py` (input baseline,
change detection); `gates.py` (the spec, plan, review and deliver gates); `verify.py` (the
build and fix gate); `budget.py` at close.
**Dispatch in the foreground:** every Agent call sets `run_in_background: false`; one
dispatch at a time; never end your turn while a subagent is running. Start every dispatch with: "Read the Constitution in `entry.prompt.md` first."
**Dispatches carry facts, not advice:** the phase, slice or round; input paths; finding IDs
to fix; the D-IDs that bind the work. Never add efficiency, scope or solution hints:
the agent chooses the fix that fits the requirements, the Conventions and `DECISIONS.md`.

1. **Init.** On a full run or `/entry init`, start clean: run `python3 harness/clean.py`. It
   moves `app/` and `output/` from the previous run into `runs/run-<timestamp>/` and creates an
   empty `output/`. A single-phase run keeps both. Then run `python3 harness/preflight.py`
   (toolchain present, Python 3.12 and Playwright Chromium for uv and npx, ports 8000 and 5173
   free): it exits non-zero on a hard failure, which ends the run red with its stderr in the
   summary. Write its stdout to `output/logs/env.md` with Write, keeping its `Started:` line
   (`budget.py` reads it); agents read that file instead of probing tools.
   Create whichever of these is missing: `output/REPORT.md` (phase status table, all
   *pending*, and an empty `## Budget` section), `output/DECISIONS.md`, and `output/log.md`
   (`# Log`, then the line format above in backticks).
   *Gate:* preflight exited 0 and the three files exist.

2. **spec.** Run `python3 harness/design_tokens.py extract` (it writes
   `output/spec/tokens.json` and `tokens.css` from the prototype; exit 2 ends the run red).
   Then dispatch `spec`.
   *Gate:* `python3 harness/gates.py spec` exits 0: every REQ ID (`FR-<area>-nn`, `NFR-nn`) in `docs/requirements.md`
   has a section in `output/spec/requirements.md` with acceptance criteria and edge cases, or
   is marked skipped with a D-n that `DECISIONS.md` holds; `domain.md` exists; `ux.md` has a
   Tokens section naming every prototype token and at least one `## Screen:` section.
   Red → re-dispatch `spec` with the gaps it printed (max 2 retries).
   Green → run `python3 harness/req_diff.py snapshot`: it records the inputs the spec was
   written from in `output/inputs-baseline.json`, which a later `/entry change` diffs against.

3. **plan.** Dispatch `planner`.
   *Gate:* `python3 harness/gates.py plan` exits 0: ordered `### S<k>` slices, the first
   one the skeleton, each with a `**REQ IDs:**` line and a tests list; every REQ ID that is
   not skipped is in a slice and named by one of that slice's planned tests; every `ux.md`
   screen has a row in the plan's screen-check table. Red → re-dispatch with the gaps (max 2
   retries).

4. **build.** For each slice in `plan.md`, in order:
   1. Dispatch `builder` with the slice name.
   2. Run `python3 harness/verify.py --slice <name> --ids <the slice's REQ IDs>`.
   3. *Gate:* it exits 0 (a `verify: GREEN` line): pins, lint, every test suite, the design
      tokens, the smoke check and the Playwright screen checks pass, and the slice's REQ IDs
      each have at least one passing tagged test.
   4. Red → **fix attempt 1:** dispatch `builder` with the slice name and
      `output/test-report.md`, then verify again. Still red → **fix attempt 2:** dispatch
      `builder-opus` with the same inputs plus the files attempt 1 changed, then verify again. Still red → mark the slice
      **blocked** and move to the next slice.

4a. **QA.** Run after build and before review on a full run, in C4 on a change,
   or explicitly via `/entry qa`. Do not replace existing tests.
   1. Dispatch `test-designer` with `output/spec/`, `output/plan.md`, `output/DECISIONS.md`,
      `app/MAP.md` and the existing app/tests. Output: `output/qa/test-cases.md`.
      For a change, include the change file, Impact IDs and prior catalog if present.
      Log the design handoff; accept a usable catalog or an explicit no-cases rationale.
   2. Dispatch `playwright-generator` with the same scope, the catalog and any prior
      `output/qa/automation.md`. Output: focused API/UI specs in the existing Playwright
      suite and `output/qa/automation.md` (case-to-test mapping, mandatory architecture acceptance with evidence paths, and actual execution).
      Zero new tests is valid when existing coverage is sufficient.
   3. Run `python3 harness/verify.py` as the existing verification gate. Record its exit
      status. Verify new specs were actually collected and executed; if not, report QA
      as incomplete even if the gate is green. Read the automation report: architecture BLOCKED or missing architecture evidence means QA is incomplete independently of test execution. NOT_APPLICABLE is valid only for no changed specs and no requested refactor. Do not edit the harness to force a pass.
   4. Use the existing dispatch/report rules. Missing input or an unusable handoff gets
      at most one retry with the concrete missing facts, then record QA blocked and
      continue; skip automation if design is blocked. Product failures go to normal
      review, not weakened tests. With `/entry qa`, close without invoking review/fixes.
   5. Keep QA status, counts, blockers and artifact paths in a separate QA section of
      `output/REPORT.md`; keep existing phase-table shape. Log QA design and automation
      separately (handoff status for design, gate exit for automation). A missing or
      unexecuted artifact is incomplete, not passing evidence. Prefix change logs with
      `change <n> ` and preserve earlier QA results. On resume, reuse a completed handoff
      for the same scope only; explicitly requested `/entry qa` refreshes both handoffs.
      If later fixes run tests again, report the latest evidence, distinguishing earlier
      QA mapping results. Include unresolved QA issues at close; do not claim a fully
      green run if QA is blocked or failed.

5. **review.** One review, then up to two fix attempts, each re-checked by the reviewer.
   1. Run `python3 harness/verify.py` so `output/test-report.md` and `output/screens/` are
      fresh. Then dispatch `reviewer` with the review file to write: `output/review-1.md` on
      a full run, and the QA artifact paths and unresolved issues if present.
   2. Run `python3 harness/gates.py review <review file>`.
      - Exit 2 (malformed): re-dispatch `reviewer` with the problems it printed (max 1 retry).
      - Exit 0: no High or Medium finding is open. The review ends if verify is green;
        if verify is red, use the same fix loop with the failing test report.
      - Exit 1: it printed the open High and Medium IDs. Go to the fix loop. Low findings
        stay **open** and are reported, never fixed.
   3. **Fix loop**, attempt `<a>` = 1, then 2:
      1. Dispatch the fixer with the latest review file (`review-1.md`, then
         `review-1-recheck-1.md`) and the open High and Medium IDs the gate printed, plus `output/test-report.md`
         if the last verify was red. Attempt 1 is `builder`; attempt 2 is `builder-opus`,
         which also gets the files attempt 1 changed.
      2. Run `python3 harness/verify.py`. Log `review fix <a> | <agent> | green/red | …`.
      3. Dispatch `reviewer` to **re-check**: inputs the latest review file, the fixer's
         list of changed files and the fresh test report; output
         `output/review-1-recheck-<a>.md`. Run `python3 harness/gates.py review` on it.
      4. Exit 0 and verify green → the review ends green. Otherwise run the next attempt.
   After attempt 2, every High or Medium finding still open in the last re-check, and every
   fix verify left red, is **blocked**.

6. **deliver.** Always runs, after review.
   Dispatch `docs` with the QA artifact paths and unresolved issues if present.
   *Gate:* `python3 harness/gates.py deliver` exits 0: `app/README.md` has the documentation
   skill's sections, `output/traceability.md` gives every REQ ID one status (done / partial /
   missing / blocked / skipped), `output/REPORT.md` has no *pending* row, and the last verify
   run is green. The docs agent's report must also say it ran every README command. Red →
   re-dispatch `docs` with the gaps (max 2 retries).

7. **Close.** Confirm no app server is still running (stop any leftovers). Run
   `python3 harness/budget.py`: it writes the `## Budget` section of `REPORT.md` (wall time,
   dispatches per agent and model, red gates, fix dispatches, whether `builder-opus` fired).
   Append `close | orchestrator | green | <servers stopped or none>` to `log.md`,
   and print a one-paragraph summary: phases run, REQ coverage (done / partial / missing /
   blocked / skipped), final test status, review result (High and Medium fixed / blocked, Low
   open, re-checks run), QA status if run, and the budget line `budget.py` printed.

The run is complete when step 7 has printed its summary.

## Change run: `/entry change [--since REV[:DIR]]`

Optional. It changes the delivered app in place, for the requirement rows, requirement-file
sections and other input files that changed since the spec was written. Nothing is
archived, and no finished slice is rebuilt. Change `<n>` logs its phases as `change <n>
<phase>` in `output/log.md`. Its slices are named `C<n>.1`, `C<n>.2` and so on, so the
ledger tells them apart from the full run's slices. The dispatch rules above apply to every
step, and each dispatch also names the change file `output/changes/change-<n>.md`.

C1. **Start or resume.** Read `output/log.md`. If the latest `change <n> | orchestrator`
   line has no `change <n> close` line after it, resume change `<n>` at its first phase
   without a green line. If C4 is green but QA has no completed attempt for that change,
   run 4a before C5. Its spec gate already moved the baseline, so a new diff would find
   nothing. Otherwise:
   - `app/`, `output/spec/` and `output/plan.md` must exist, and `log.md` must have a green
     `deliver` line. If any is missing, end red: "no delivered app to change: run `/entry`".
   - Run `python3 harness/preflight.py` and write its stdout to `output/logs/env.md`, as in
     step 1. Never run `clean.py` here.
   - Run `python3 harness/req_diff.py diff`, passing on any `--since REV[:DIR]` from the
     arguments. On a run that has no `output/inputs-baseline.json`, `--since` names the input
     repo's revision that the spec was written from.
     - Exit 3 (no changes): log `change | orchestrator | skipped | no input changes`, then close.
     - Exit 2: end red with its status line.
     - Exit 0: it wrote `output/changes/change-<n>.md`. Log
       `change <n> | orchestrator | green | <its status line>`.

C2. **spec.** Run `python3 harness/design_tokens.py extract` (the prototype may have
   changed its tokens), then dispatch `spec` for change `<n>`.
   *Gate:* `python3 harness/gates.py spec --change <n>` exits 0: step 2's checks, plus the
   change file ends with the spec agent's `## Impact` section, which names every added,
   changed and removed REQ ID in the file, and each of those IDs' sections in
   `requirements.md` carries a `**Change:** <n>` line.
   Red → re-dispatch with the gaps (max 2 retries).
   Green → run `python3 harness/req_diff.py snapshot`.

C3. **plan.** Dispatch `planner` for change `<n>`.
   *Gate:* `python3 harness/gates.py plan --change <n>` exits 0: `output/plan.md` ends with a
   `## Change <n>` section of ordered `C<n>.k` slices; every Impact ID is in a change slice and
   named by its planned tests (for a removed ID, the slice that deletes or retags its tests);
   every `ux.md` screen still has a screen-check row. The planner names every existing test
   the change alters or deletes in its slice; the builder's rules enforce that list.
   Red → re-dispatch with the gaps (max 2 retries).

C4. **build.** Step 4 for each `C<n>.k` slice, in order. The full suite must stay green,
   so the earlier slices' tests are the regression gate. Then run step 4a for the change.

C5. **review.** Step 5, with these differences:
   - The reviewer writes `output/review-<k>.md`, using the next free `<k>`, and its
     re-checks `output/review-<k>-recheck-<a>.md`.
   - Its scope is the Impact IDs and the files the change slices touched.

C6. **deliver.** Step 6, for change `<n>`, gated by `python3 harness/gates.py deliver
   --change <n>`. `traceability.md` covers every current REQ ID, and `REPORT.md` gains a
   `## Change <n>` section.

C7. **Close.** Step 7, logging `change <n> close | orchestrator | green | …`. `budget.py`
   rewrites the Budget section for the whole log, full run and changes together. The summary
   covers this change: the IDs it added, changed and removed, its slices, the test and QA status,
   the review result, and the budget line.
