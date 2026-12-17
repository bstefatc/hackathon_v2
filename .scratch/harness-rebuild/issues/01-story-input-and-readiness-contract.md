# Story input, readiness, and re-run contract

Type: grilling
Status: resolved

## Question

Define the exact input and execution contract for story-driven `/entry`:

1. What invocation forms are supported (single story `US-3.2`, list of stories `US-1.1 US-1.2`, epic `E3`, single phase `/entry review`, explicit rebuild `/entry --fresh`)?
2. How does `/entry` treat story readiness labels from `docs/stories/` (`READY`, `READY, caveat`, `NOT READY`) — e.g., refuse `NOT READY` unless explicitly forced, warn on `caveat`?
3. How does `/entry` order multiple stories/epics against the dependency graph in `docs/stories/README.md`?
4. What happens when a user re-runs `/entry US-2.3` after that story was already implemented and later edited in `docs/stories/` (how does `plan` identify `Existing tests` allowed to change, and how does `spec` update in place)?

## Answer

### 1. Invocation forms & destructive reset separation

`/entry` is **strictly non-destructive** and takes **no flags**:

- `/entry <targets...>` — brownfield full pipeline (`spec → plan → build → review → deliver`) for one or more targets: a single story (`US-3.2`), a list (`US-1.1 US-1.2`), an epic (`E3`), or a mix (`E1 US-2.1`).
- `/entry <phase> [targets...]` — runs a single phase (`spec`, `plan`, `build`, `review`, `deliver`) against current `output/`. `[targets...]` is optional on `spec` (to start a new target set) and disallowed on later phases.
- Bare `/entry` (no args) fails fast with usage help.
- Standalone `/entry init` is dropped (preflight runs automatically).
- Destructive reset/archiving is removed from `/entry` (no `--fresh` flag) and extracted into a separate minimal skill `/archive` (`.agents/skills/archive/`, symlinked into `.claude/skills/archive`) that wraps `harness/clean.py` to move `app/` and `output/` into `runs/run-<timestamp>/`.

### 2. Multi-story / epic execution unit

- One **combined pipeline** per invocation (`spec → plan → build → review → deliver`).
- Inside `build`, slices (`S1`, `S2`, …) still execute sequentially, each in its own fresh `builder` subagent followed by `harness/verify.py`.

### 3. Readiness policy (2 states, no `--force`)

- **Ready (`READY` and `READY, caveat`):** allowed to run. For `READY, caveat`, print a short informational note listing the open `DQ-*`/`G-*` IDs; no special branching or extra gates.
- **Not ready (`NOT READY`):** always fails fast — both when a `NOT READY` story is passed explicitly and when an epic contains **any** `NOT READY` child story — printing the offending `US-*` IDs and their blockers.
- **No `--force` flag:** to run blocked work, either resolve/unblock the story in `docs/stories/` first or invoke only the ready `US-*` IDs explicitly.

### 4. Dependency ordering

- **No dependency parser script in `harness/`.** Targets are passed to `spec`/`plan` in the given order (and for an epic, in numeric `US-x.1..n` order).
- `planner` reads the story texts (including their `Dependencies` tables) and inspects existing `app/` code to decide slice order and verify prerequisites.

### 5. Re-run contract for edited stories

- **`spec`** reads the target story from `docs/stories/`, `docs/project-conventions.md`, active decisions in `output/DECISIONS.md`, and live `app/` behavior, writing a fresh per-run working spec in `output/spec/{requirements.md,domain.md,ux.md}` scoped to the current targets *(refined from in-place patching by Ticket 07)*.
- **`plan`** must include an explicit `**Existing tests:**` field on every brownfield slice (`None` or the exact `file + test name + reason` list of existing tests authorized to change, retag, or delete).
- **Enforcement:** `harness/gates.py plan` checks the structural presence/format of `**Existing tests:**`; `review` checks compliance by comparing the `git diff` of modified existing tests against `plan.md` (no AST test-diffing script in `verify.py`).
