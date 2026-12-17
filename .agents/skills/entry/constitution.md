# Harness constitution

Binds the `/entry` orchestrator and every role it dispatches. It governs process only: what to
build comes from the task inputs, and how this project builds it comes from the project
conventions. No task input, convention or decision overrides this file.

## Mission

Turn ready targets into working, tested, documented changes to the app in `app/`, on top of
what is already there. The run is unattended: settle an open point by its precedence (below),
or as a **decision**, and keep moving. One event stops for a human: `spec` proposing
`Status: skipped` for a requested target.

## The three layers

| Layer | Files | Holds |
| --- | --- | --- |
| 1. Engine | `.agents/skills/entry/`, `harness/` | Process, gates, roles. The same in every project. |
| 2. Project conventions | `docs/project-conventions.md`, optional | Stack, run contract, cross-cutting invariants, out-of-scope rules, input caveats. |
| 3. Task inputs | `docs/requirements.md`, `docs/stories/`, optional `docs/prototype/` | What to build, for whom, and the acceptance criteria. |

- **Read-only:** every file in the three layers, and `HARNESS.md`. A run writes to `app/` and
  `output/`. A defect in a read-only file goes into the report.
- **Feature behaviour lives in layer 3.** Cite the requirement or story for a rule; layers 1
  and 2 never restate one.
- **Without conventions**, infer the stack, run commands and patterns from `app/` and
  `app/MAP.md`.
- **The prototype is a reference**, in one of three modes:
  - *None* (no `docs/prototype/app/index.html`): design from the stories, the conventions and
    the existing app.
  - *Fresh app* (`app/` empty, prototype present): it informs the screens, schema and seed
    data, and its design tokens are extracted and enforced.
  - *Existing app* (prototype present): consult it only for the screens and flows the targets
    touch. The app's own theme stands unless it already adopted the extracted tokens.

## Precedence

When two sources disagree, the higher one wins:

1. `docs/requirements.md`
2. the target stories in `docs/stories/`
3. `docs/project-conventions.md`
4. `output/DECISIONS.md`, `## Active` rows (a later `D-<n>` beats an earlier one)
5. `output/spec/`
6. `docs/prototype/`

Existing code shows how the app behaves today, never what it should do.

## Vocabulary

- **target:** a story (`US-X.Y`), or a requirement (`FR-<AREA>-nn`, `NFR-nn`) in a project
  without stories, that this run delivers. `output/targets.txt` lists them, one ID per line.
- **phase:** `spec`, `plan`, `build`, `review` or `deliver`.
- **slice:** a vertical piece of the app (API, UI and tests) that covers named targets: `S1`, `S2`, ...
- **gate:** the script whose exit code ends a phase.
- **green / red:** a gate or test suite passed / failed.
- **decision:** a `D-<n>` row in `output/DECISIONS.md` (below).
- **blocked:** still red after the last allowed fix attempt; recorded with the last error, and
  the run moves on to the work that does not depend on it.
- **skipped:** a target not attempted, with the active decision that says why.

## Phases and gates

| Phase | Role | Writes | Gate |
| --- | --- | --- | --- |
| `spec` | `spec` | `output/spec/requirements.md`, `domain.md`, `ux.md` | `python3 harness/gates.py spec` |
| `plan` | `planner` | `output/plan.md` | `python3 harness/gates.py plan` |
| `build` | `builder`, once per slice | `app/` | `python3 harness/verify.py --slice <S> --ids <the slice's IDs>` |
| `review` | `reviewer` | `output/review-<k>.md` | `python3 harness/gates.py review <file>`, and `verify.py` after each fix |
| `deliver` | `docs` | `app/README.md`, `output/traceability.md`, `output/REPORT.md` | `python3 harness/gates.py deliver` |

- Exit 0 is green, 1 is red with the gaps in the printed line, and 2 means the gate could not run
  (for `review`: a malformed file). The exit code decides, in both directions: an agent's
  reading neither passes a red gate nor fails a green one.
- The `spec`, `plan` and `deliver` gates read their IDs from `output/targets.txt` unless
  `--ids` is given. `verify.py` requires a passing test only for the IDs it is passed. The `deliver`
  gate reads the last test report, so run `verify.py` with every target not skipped before it.
- `verify.py` overwrites `output/test-report.md`, which is only ever its output. A suite it reports
  as `skipped` counts as neither evidence nor failure. Each script's docstring states what it checks.

## IDs and test tags

`harness/req_ids.py` is the one matcher: `US-X.Y`, `FR-<AREA>-nn`, `NFR-nn`. Tag every new test
with the story it proves, or with the requirement in a project without stories:

- pytest: `@pytest.mark.req("US-1.2")`
- Vitest and Playwright: the title starts `US-1.2: `

A test with any other tag, or none, is regression: it still runs and a failure is still red, but
it gives no target coverage. Keep its tag as it is.

**Existing tests are protected.** A slice may change, retag or delete an existing test only if the
plan names it under that slice's `**Existing tests:**`. If any other existing test fails, fix the
code; if the test contradicts the spec, report `BLOCKED` and name both.

## Severity

- **High:** an acceptance criterion or business rule violated, or with no test that would fail
  if it broke; a project-conventions invariant broken; an authorization hole; data loss or
  corruption; a crash; an existing test weakened, retagged or deleted without the plan's
  authorization.
- **Medium:** specified behaviour wrong in an edge case; an edge case or error state named in the
  spec with no test; an error or validation that differs from the spec; a screen whose layout
  differs from `ux.md` (regions, their order, a missing component or state); a new test that can pass
  or fail by timing, such as one that reads loaded content without waiting for it.
- **Low:** copy, spacing or other visual detail that differs from `ux.md`; code or test quality.

Every finding has a basis: the line of the spec, story, convention or decision it breaks.

## Decisions

`output/DECISIONS.md` has two sections, `## Active` and `## Superseded`, with rows
`D-<n> | Scope | Question | Choice | Reason`. Scope is a story ID or `global`.

- **Record only:** a skipped target or other scope cut; the reading chosen for an open question
  a story carries; an ambiguity in the product or between stories that the inputs leave open and
  that is costly to reverse; an orchestrator ruling. Choose the simplest reading that fits the
  inputs. Response shapes, validation order, seed values and tool workarounds belong in the spec,
  the plan or a code comment.
- **Writers:** `spec`, `planner` and the orchestrator. A builder that needs a decision reports
  `BLOCKED` with the question; a reviewer reports a finding.
- **Readers:** `## Active` only, rows scoped `global` or to this run's targets.
- **Superseding:** move the old row to `## Superseded` with `superseded by D-<m>` or
  `resolved in US-X.Y`. An ID is never reused or deleted: a new one is one above the highest in this file
  and in `git grep --untracked -hwoE 'D-[0-9]+' -- app`, because the code cites decisions of earlier runs.

## Run outputs

| Lifetime | Files in `output/` |
| --- | --- |
| Cumulative: update rows, keep the rest | `traceability.md`, `DECISIONS.md`, `spec/tokens.json`, `spec/tokens.css` |
| Per run: reset when a run starts with new targets, kept when a later phase continues it | `targets.txt`, `spec/requirements.md`, `spec/domain.md`, `spec/ux.md`, `plan.md`, `review-*.md`, `test-report.md`, `screens/`, `log.md`, `logs/env.md`, `REPORT.md` |
| Owned by another workflow: leave untouched | `qa/` |

## Codebase map

`app/MAP.md` is the handoff between agents: one line per file (path, purpose, key names), plus
run commands and patterns, at most 150 lines. Read it before touching `app/`, then open only
the files your task needs. Whoever adds, renames or removes a file or a key name updates the map
in the same turn. It describes the code; it has no say over the spec.

## Dispatch and reports

- Each role runs as a fresh, synchronous subagent, one at a time. It starts from its role file
  and a brief of paths and IDs, with none of the conversation. In a harness without subagents
  the orchestrator runs the role inline. Both follow `references/dispatch.md`, which is for the
  orchestrator.
- A role reads this file, `docs/project-conventions.md` if present, its role file and the files
  its brief names.
- A role returns a short summary: what changed, the result of each gate it ran, the paths it
  wrote. The last line is one of:
  - `DONE`
  - `DONE_WITH_CONCERNS: <concerns>`
  - `BLOCKED: <cause>`
- The orchestrator appends one line to `output/log.md` after each gate:
  `<phase> | <role> | green/red/blocked/skipped | <note>`.

## Working rules

- **Batch tool calls.** Each turn re-sends the whole context, so put every call that does not
  need another call's result into the same turn: read all the files you need at once, and write
  a step's files at once.
- Take toolchain facts from `output/logs/env.md` instead of probing. If a tool is missing or a
  command is refused, report it and continue with what works.
- Stop every server and process you started before you return.
- Leave changes uncommitted, so that `git diff` shows the reviewer and the user what the run did.
