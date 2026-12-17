# Multi-run output/ layout and DECISIONS.md sprawl

Type: grilling
Status: resolved
Blocked by: 01, 02

## Question

Define how `output/` behaves across sequential `/entry US-*` runs and how to keep `output/DECISIONS.md` bounded:

1. How do `output/spec/` (`requirements.md`, `domain.md`, `ux.md`), `output/plan.md`, `output/log.md`, `output/REPORT.md`, `output/review-*.md`, and `output/targets.txt` accumulate or reset across sequential `/entry US-*` runs (cumulative files vs per-run overwrites/sections)?
2. What happens to the existing legacy `R1`/`SG` artifacts currently sitting in `output/` (`71` `R1`/`SG` rows, `97` `D-n` decisions, `S0..S10`/`C1.1..C1.7` plan) on this repo when `app/` is kept intact (not wiped via `/archive`)?
3. How do we prevent `output/DECISIONS.md` from growing to 90+ chained `D-n` overrides across runs (e.g., strict criteria for logging a `D-n`, per-story scoping, or an optional human checkpoint after `spec`/`plan`)?

## Answer

### 1. Multi-run `output/` lifecycle: 2 cumulative living artifacts + per-run working artifacts

`output/` splits cleanly into two categories (with `/qa` output isolated):

- **Cumulative living artifacts (persist and accumulate across `/entry` runs):**
  - `output/traceability.md` — 7-column ledger of stories built via `/entry` (upserted per touched story; preserves `/qa`-populated `[TC-nnn]` entries).
  - `output/DECISIONS.md` — cross-run ADR-level decision log (`## Active` / `## Superseded`; see §3).
  - `output/spec/tokens.json` and `output/spec/tokens.css` (optional) — preserved once extracted, governed by the brownfield token guard from Ticket 03.
- **Per-run working artifacts (reset/overwritten ONLY at the start of a new target run — `/entry <targets>` or `/entry spec <targets>` — and preserved across single-phase continuations `/entry plan|build|review|deliver`):**
  - `output/targets.txt` — expanded active target IDs for the run.
  - `output/spec/requirements.md`, `output/spec/domain.md`, `output/spec/ux.md` — fresh working spec scoped strictly to the current run's targets, derived from `docs/stories/`, `docs/project-conventions.md`, live `app/` code, and `output/DECISIONS.md` (`## Active`). Because `docs/stories/`, `docs/project-conventions.md`, and `app/` are the true living sources of truth, keeping `output/spec/{requirements,domain,ux}.md` per-run eliminates stale spec sediment, keeps `reviewer` context small, and lets `gates.py plan` / `verify.py` treat every heading (`## <ID>`, `## Screen:`) in `output/spec/` as active without filtering hacks. *(Refines Ticket 01 §5.)*
  - `output/plan.md` — current run's slices (`S1..Sn`), no multi-run appending.
  - `output/review-*.md` — cleared at the start of a new target run so each run starts cleanly at `review-1.md`.
  - `output/test-report.md` and `output/screens/` — overwritten by `harness/verify.py`.
  - `output/log.md`, `output/logs/env.md`, and `output/REPORT.md` — reset at the start of a new target run so `harness/budget.py` computes exact single-run wall time and agent counts without mixing past runs. Past run reports/plans remain preserved in git history.
- **Standalone `/qa` isolation:**
  - `output/qa/report.md` is owned exclusively by `/qa` (overwritten per `/qa` run) and is **never** cleared or touched by `/entry`'s per-run reset.

### 2. Legacy `R1`/`SG` artifacts in `output/` and git tracking

- **Clean start for `output/` on `be-harness-cleanup`:** remove all 14 legacy Run 1 / Change 1 files currently committed under `output/` (`DECISIONS.md`, `REPORT.md`, `plan.md`, `log.md`, `logs/env.md`, `spec/*`, `traceability.md`, `test-report.md`, `review-1.md`, `review-2.md`, `changes/change-1.md`, `inputs-baseline.json`). Full legacy artifacts remain preserved in git history.
- **Zero impact on `app/` or demo:** verified across `app/` and `harness/` that no runtime code, test suite, or `verify.py` reads `output/` (`app/MAP.md:4` is documentation-only; `gates.py deliver` checks `output/traceability.md` only at the end of an `/entry` run after `docs` generates it). `app/` remains completely intact.
- **Git tracking & `.gitignore`:**
  - `output/` stays **tracked in git** (so the control run's clean artifacts and cumulative `traceability.md` / `DECISIONS.md` are visible to teammates and judges).
  - Add `runs/` (used by `/archive` / `harness/clean.py`) to `.gitignore` so archiving `app/` + `output/` never stages duplicate snapshots into git.

### 3. Bounding `output/DECISIONS.md` sprawl

Three hard rules keep `output/DECISIONS.md` short, high-signal, and free of multi-hop override chains:

1. **Strict ADR-level capture bar:** record a `D-<n>` **only** for:
   - `Status: skipped` / scope reductions or `READY, caveat` (`DQ-*`/`G-*`) interpretations,
   - genuinely ambiguous product or cross-story contracts not settled by `docs/stories/` or `docs/project-conventions.md` that would be costly to reverse,
   - orchestrator rulings (e.g., review exception or `Existing tests` authorization dispute).
   - Routine API/response shapes, validation order, seed IDs, and local build/test/jsdom workarounds belong in `output/spec/`, `output/plan.md`, or code comments — never in `output/DECISIONS.md`.
2. **Write permissions:** only `spec`, `planner`, and the orchestrator may write to `output/DECISIONS.md`. `builder` and `builder-escalation` **never** append `D-<n>` entries; if code/plan mismatch requires a decision, they escalate to the orchestrator.
3. **Two-section layout (`## Active` / `## Superseded`) + `Scope` column:**
   - Row format: `D-<n> | Scope (<US-X.Y> or global) | Question | Choice | Reason`.
   - When a later `D-<m>` overrides an earlier `D-<k>` (or a previously `skipped` story is later implemented), move the old row out of `## Active` into `## Superseded` at the bottom with a `superseded by D-<m>` (or `resolved in <US-X.Y>`) note, preserving the original `D-<k>` ID forever (IDs are never deleted or reused).
   - Agents (`spec`, `planner`, `reviewer`) read **only `## Active`** (filtering to `global` + current run targets), and `harness/gates.py spec` validates that every `Status: skipped` target cites a `D-<n>` present in **`## Active`**.

### 4. Execution autonomy and human checkpoint

- **Autonomous by default:** full `/entry <targets>` runs end-to-end (`spec → plan → build → review → deliver`) without pausing between phases (humans who want manual inspection before coding can invoke `/entry spec <targets>` → inspect → `/entry plan` → `/entry build`).
- **Single mandatory human gate:** if `spec` proposes marking **any** requested target story as `Status: skipped`, the orchestrator **must pause and ask the human for explicit confirmation** before continuing to `plan` and `build` (preventing silent scope cuts).
