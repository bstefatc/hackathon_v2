> **Status.** Draft by AI agent (Gemini 4 Neon) for Candy Cane Crew, 14 December 2026. Not reviewed by the team. Not a team decision.

# Architecture Note (Delivery System & Application Layers)

This note documents the bounded layers enforced by `process/std_checks.py` and the single-provider Claude Code delivery setup specified in [orchestration-setup.md](../orchestration-setup.md).

## 1. AI Delivery Architecture (Zero Runtime Coupling to Product)

- **Headless L4 runner:** `orchestrator/runner.py`, `orchestrator/claude_cli.py`, `orchestrator/worktree.py`, `orchestrator/schemas.py`, `orchestrator/__main__.py` (100% Python 3.11+ stdlib).
- **Deterministic single-command CI:** `process/ci.py`, `process/check.py`, `process/guard.py`, `process/std_checks.py`, `process/doc_truth.py`, `process/evidence.py`.
- **Generic agent mandates & L3 commands:** `.claude/agents/` (5 domain-neutral role prompts) and `.claude/commands/` (thin interactive human-gated drivers).
- **Machine-checked contracts:** `standards.md`, `contracts/profile.json`, `contracts/requirements.json`, `contracts/entries.json`, `contracts/layers.json`.

## 2. Application Layer Boundaries (`contracts/layers.json`)

The emerged application under `app/` enforces strict unidirectional layer boundaries verified via Python AST (`process/std_checks.py`):

| Layer | Path | Allowed Dependencies | Notes |
| --- | --- | --- | --- |
| `ui` | `app/ui` | `service`, `domain` | Loopback web UI and templates; never imports `sqlite3` or `app/data`. |
| `service` | `app/service` | `domain`, `data`, `pdf`, `rules` | Application use cases, role checks, and report suppression logic. |
| `domain` | `app/domain` | *(pure)* | Pure domain types, validation rules, and immutable invariants; no `sqlite3`. |
| `data` | `app/data` | `domain` | SQLite `STRICT` repository layer (`PRAGMA foreign_keys=ON`); never imports `ui` or `service`. |
| `pdf` | `app/pdf` | `domain` | Pure-Python PDF renderer (`fpdf2`/`reportlab`); zero external binaries or network. |
| `rules` | `app/rules` | `domain` | Deterministic rule checks (e.g., read-only source-label rules); zero AI, zero `sqlite3`. |
