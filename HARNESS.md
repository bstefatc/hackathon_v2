# Development harness

> **Status:** written by an AI agent (Claude Code), 17 December 2026. **Not reviewed by the team.**

How AI agents turn user stories into tested changes to the Station Cards app in [`app/`](app/README.md).

## Overview and three layers

| Layer | Where | Holds |
| --- | --- | --- |
| Engine | `entry`, `qa` and `archive` in [`.agents/skills/`](.agents/skills/), scripts in [`harness/`](harness/) | Process, roles, gates |
| Project conventions | [`docs/project-conventions.md`](docs/project-conventions.md) | Stack, run contract, rules for every feature |
| Task inputs | [`docs/requirements.md`](docs/requirements.md), [`docs/stories/`](docs/stories/README.md), optional [`docs/prototype/`](docs/prototype/README.md) | What to build |

**`/entry`** builds stories on top of the existing app. **`/qa`** tests them separately and reports defects. **`/archive`** clears the app away, after asking.

## Architecture and workflow

```mermaid
flowchart LR
    I["Interviews"] --> R["Requirements"] --> S["User stories"]
    S --> spec
    subgraph entry["/entry"]
        spec --> plan --> build --> review --> deliver
        review -. "fix, at most 2" .-> build
    end
    deliver --> A[("app/")]
    S --> TD
    A --> TD
    subgraph qa["/qa"]
        TD["test-designer"] --> PG["playwright-generator"]
    end
    PG --> Q["Test cases, QA tests, QA report"]
```

Each role is a fresh agent that works from files. Its [tier](.agents/skills/entry/references/dispatch.md#how-to-dispatch) sets the model and effort. In `/entry`, a script decides whether a phase passed.

| Phase | Role (tier) | What must pass |
| --- | --- | --- |
| start | orchestrator | every story ready; `preflight.py` |
| spec | `spec` (standard) | `gates.py spec` |
| plan | `planner` (strong) | `gates.py plan` |
| build | `builder` (standard), per slice | `verify.py`: dev suites, a test per story |
| review | `reviewer` (standard) | `gates.py review`, `verify.py` |
| deliver | `docs` (fast) | `gates.py deliver` |
| second fix | `builder-escalation` (strong) | the checks that were red |
| `/qa` | `test-designer`, `playwright-generator` (standard) | no script: the orchestrator checks the evidence |

## Prerequisites

- [`uv`](https://docs.astral.sh/uv/) with Python 3.12, Node 20+ with `npm`, and `lsof`. Ports 8000 and 5173 must be free.
- On Node 26, set `NODE_OPTIONS=--no-experimental-webstorage`, or the frontend tests fail.
- For the QA suite, also:

  ```bash
  npm ci
  npx playwright install chromium
  (cd app/frontend && npm ci)
  ```

Check the machine with `python3 harness/preflight.py`.

## Commands and quick reference

Run everything from the repository root. The skills take no flags.

| Command | Does |
| --- | --- |
| `/entry US-1.2 US-1.4` | All phases for these stories, or for an epic (`E3`) |
| `/entry plan` | One phase of the current run |
| `/qa US-1.2` | Test cases and QA tests; also takes an epic, `diff` or path |
| `/archive` | Moves `app/` and `output/` to `runs/` |
| `python3 harness/verify.py --ids US-1.2` | All dev suites; `--ids` requires a passing test per story |
| `python3 harness/gates.py plan` | One gate; `review` also takes the file |
| `npm run test:qa:local` | The QA suite on a throwaway app; plain `npx playwright test` goes to the shared demo |

Claude Code finds the skills by itself. Point any other agent at the `SKILL.md`.

## Artifacts and guardrails

`/entry` writes to `output/`. `traceability.md` (story to code to tests) and `DECISIONS.md` last across runs; [most other files](.agents/skills/entry/constitution.md#run-outputs) are reset for new stories. `/qa` writes `output/qa/report.md`.

- **Ready stories only:** one `NOT READY` story [stops the request](.agents/skills/entry/SKILL.md#1-check-the-request).
- **Existing tests are protected:** only the plan [can authorize a change](.agents/skills/entry/constitution.md#ids-and-test-tags).
- **Dev and QA tests stay apart:** `verify.py` never runs the QA suite, and [`/qa`](.agents/skills/qa/SKILL.md) never edits product code.
- **A person decides** whether to skip a story, and reviews the uncommitted result.

## Budget

There is no spending cap. When `/entry` closes, `harness/budget.py` writes to `output/REPORT.md` the wall time (pauses included), dispatches by role and tier, red gates, fixes and escalations. Dispatches of `/qa` are not counted.

An interactive run cannot record its cost. A headless one prints `total_cost_usd`; add it to the report by hand:

```bash
claude -p "/entry US-1.2" --output-format json
```

## Verified metrics

**The app as it is** on branch `be-harness-cleanup-run`, 17 December 2026, all green:

| Suite | Tests | Command |
| --- | ---: | --- |
| Backend (pytest) and frontend (Vitest) | 349 and 219 | `python3 harness/verify.py` |
| QA (Playwright) | 248 | `npm run test:qa:local` |
| Harness scripts | 94 | `python3 -m unittest discover -s harness/tests` |

**Control run**, the same day, in Claude Code: `/entry US-10.6`, then `/qa US-10.6`. All gates ended green, with no product defect found. Cost and tokens were not measured.

| Measure | Result |
| --- | --- |
| Time, `/entry` | 12 min 14 s, then about 10 min for a second `review` and `deliver` |
| Time, `/qa` | 26 min 48 s, up to 19.5 min of it a network failure |
| Dispatches | 12: 3 fast, 8 standard, 1 strong |
| Review | 2 reviews, 1 fix, 1 re-check; the first review missed two flaky new tests |
| Dev tests | pytest 349 to 354, Vitest 219 to 225; the plan authorized deleting one old test and editing four |
| QA tests | 248 to 251 |

Commit `434a35f` on branch `control-run/us-10-6` is not merged or pushed: it opens only on the machine that ran it. Effort levels changed during the run; today's tier settings came after it. [Full record](.scratch/harness-rebuild-impl/issues/07-isolated-control-run-us-10-6.md#comments).
