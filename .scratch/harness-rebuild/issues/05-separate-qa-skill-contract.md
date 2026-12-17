# Standalone QA skill contract and handoff from /entry

Type: grilling
Status: open
Blocked by: 01, 02

## Question

Define the standalone QA skill that replaces inline phase `4a` inside `/entry`:

1. Name, location (`.agents/skills/<qa-skill>/` + symlink in `.claude/skills/`), and relationship to the existing `.claude/skills/test-cases/` and `.claude/skills/playwright-tests/` skills.
2. Input contract (story IDs `US-*`, epic `E<n>`, or `git diff`) and output contract (`docs/test-cases/` + layered Playwright specs in `app/tests/` + coverage/architecture report).
3. How it avoids duplicating unit/Vitest tests written by `/entry` and how it handles server startup / DB state isolation for mutating E2E tests (separate from `verify.py`'s single shared `smoke.db`).
4. Cleanup of `.claude/QA-WORKFLOW.md` (removing ZIP-installation notes and reflecting the real standalone workflow).
