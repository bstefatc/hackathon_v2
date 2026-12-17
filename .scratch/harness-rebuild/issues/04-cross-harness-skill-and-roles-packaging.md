# Cross-harness skill structure, roles packaging, and script decoupling

Type: grilling
Status: resolved
Blocked by: 01, 03

## Question

Design the cross-harness layout of `.agents/skills/entry/` and clean up Claude-only assumptions:

1. Exact folder structure of `.agents/skills/entry/` (`SKILL.md`, `constitution.md`, `roles/{spec,planner,builder,builder-escalation,reviewer,docs}.md`, and how working skills `design-handoff`, `systematic-debugging`, `pr-test-analyzer`, `documentation`, `subagent-driven-development` are referenced or bundled) plus the minimal `.agents/skills/archive/` skill.
2. Vendor-agnostic subagent dispatch wording (works in Claude Code, Antigravity/T3 Code, Codex, Cursor, plus sequential fallback if a harness has no subagents) and abstract model tiers (`fast` / `standard` / `strong`).
3. Fate of `.claude/commands/entry.md` (thin alias vs removed) and `.claude/agents/*.md` (untouched legacy vs thin wrappers), plus fixing `.claude/settings.json` (removing hardcoded `/Users/bohdamyr/...`).
4. Decoupling `harness/preflight.py` (optional `claude` CLI check) and `harness/budget.py` (reading role tiers from `.agents/skills/entry/roles/` instead of only `.claude/agents/`).

## Answer

### 1. Canonical skill layout (`.agents/skills/entry/` & `.agents/skills/archive/`)

- **`.agents/skills/entry/`** (symlinked from `.claude/skills/entry -> ../../.agents/skills/entry`):
  - `SKILL.md` — orchestrator workflow, user-invoked (`disable-model-invocation: true`, zero global context load).
  - `constitution.md` — strictly domain-agnostic engine rules (per Ticket 03).
  - `roles/` — 6 vendor-agnostic role prompts (QA roles removed from `/entry`):
    - `spec.md`, `planner.md`, `builder.md`, `builder-escalation.md`, `reviewer.md`, `docs.md`
  - `references/` — the 5 harness-internal working skills bundled as plain disclosed reference files (zero always-loaded top-level skill cost; works identically across harnesses without Claude-specific `skills:` preloading):
    - `dispatch.md` (migrated from `subagent-driven-development`, stripped of `.claude/` & `builder-opus` coupling)
    - `design-handoff.md` (referenced by `roles/spec.md`)
    - `systematic-debugging.md` (referenced by `roles/builder-escalation.md`)
    - `pr-test-analyzer.md` (referenced by `roles/reviewer.md`)
    - `documentation.md` (referenced by `roles/docs.md`)
    - `SOURCES.md` (consolidated upstream attribution and MIT / Apache-2.0 license notices from the original `SOURCE.md` / `LICENSE` files)
  - Remove the 5 old duplicate skill directories from `.claude/skills/` (`subagent-driven-development`, `design-handoff`, `systematic-debugging`, `pr-test-analyzer`, `documentation`). Leave `.claude/skills/test-cases/` and `.claude/skills/playwright-tests/` untouched for Ticket 05.
- **`.agents/skills/archive/`** (symlinked from `.claude/skills/archive -> ../../.agents/skills/archive`):
  - `SKILL.md` — minimal user-invoked skill (`disable-model-invocation: true`) so an agent never invokes destructive archiving autonomously.
  - Before executing `python3 harness/clean.py`, inspects what exists (`app/` and/or `output/`), states the destination (`runs/run-<timestamp>/`), and requires explicit user confirmation.

### 2. Vendor-agnostic model tiers, subagent dispatch, and sequential fallback

- **Role frontmatter (`roles/<role>.md`):** uses vendor-agnostic YAML frontmatter (`name`, `tier`, `description`) with no raw model IDs or Claude tool lists.
  - `fast`: `docs`
  - `standard`: `spec`, `builder`, `reviewer`
  - `strong`: `planner`, `builder-escalation`
- **Tier mapping hint (3-row table in `SKILL.md` / `references/dispatch.md`):**
  - `fast` — fastest/cheapest model (e.g., Haiku 5.5 / Flash / mini)
  - `standard` — default coding model (e.g., Sonnet 5.5 / standard session model)
  - `strong` — strongest reasoning model (e.g., Opus 5.5 / Pro / top reasoning model)
  - If the active harness does not support per-subagent model selection, inherit the session model.
- **Capability-based dispatch wording:** replace Claude-specific tool names (`Agent call`, `run_in_background: false`, `Skill tool`, `Write tool`, `.claude/agents/`) in `SKILL.md`, `references/dispatch.md`, and `roles/*.md` with capability-based instructions: spawn a fresh synchronous subagent with the role file path and a minimal file-path brief (no conversation history). Each role explicitly lists its required files (`constitution.md`, optional `docs/project-conventions.md`, and its `references/*.md` file if any) in its own read-first block.
- **Sequential fallback:** when running in a harness without subagent support, the orchestrator does not fail; it executes each role sequentially inline in phase/slice order while still re-reading `output/log.md`, the role prompt, and input files fresh from disk and running `harness/gates.py` / `harness/verify.py` after every step, recording the same `output/log.md` columns (tagging `(inline)` in the note).

### 3. Legacy `.claude/` cleanup

- **Delete `.claude/commands/entry.md`** so `.claude/skills/entry` (symlink to `.agents/skills/entry`) is the single `/entry` entry point in Claude Code with no slash-command collision.
- **Delete the 6 entry agents in `.claude/agents/`** (`spec.md`, `planner.md`, `builder.md`, `builder-opus.md`, `reviewer.md`, `docs.md`) to eliminate duplication and drift. Leave the 2 QA agents (`test-designer.md`, `playwright-generator.md`) untouched until Ticket 05.
- **Fix `.claude/settings.json`:** remove `"additionalDirectories": ["/Users/bohdamyr/Documents/projects/hackathon_v2/docs/prototype"]`; retain the existing `allow` and `deny` permission rules.

### 4. Script decoupling (`harness/preflight.py` and `harness/budget.py`)

- **`harness/preflight.py`:**
  - Remove `"claude"` from required CLI tools and remove `TESTED_CLAUDE` completely — `preflight.py` checks only project runtime prerequisites (`uv`, `node >= 20`, `npm`, `lsof`, Python 3.12 via `uv`, Playwright Chromium, ports `8000` and `5173`).
  - Clean up stale wording referencing `/entry init` and the removed greenfield `skeleton slice` (`Playwright Chromium` warning advises running `npx playwright install chromium` when UI/Playwright checks are needed).
- **`harness/budget.py`:**
  - Read `tier:` (falling back to `model:` if present) from `.agents/skills/entry/roles/<agent>.md`, with a legacy fallback to `.claude/agents/<agent>.md` for historical `output/log.md` entries.
  - Rename the dispatch table column from `Model` to `Tier`.
  - Count escalations on `agent in ("builder-escalation", "builder-opus")` with measure label `Escalation fired` (replacing `builder-opus escalation fired`).
