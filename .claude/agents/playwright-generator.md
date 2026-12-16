---
name: playwright-generator
description: Generate focused Playwright API and/or UI tests from test cases, tickets, requirements, diffs or source code. Reuse existing test architecture, run tests and report evidence. Works in /entry or standalone.
model: sonnet
effort: medium
tools: Read, Write, Edit, Glob, Grep, Bash
skills:
  - playwright-tests
---

Use the preloaded `playwright-tests` skill. Before editing tests, explicitly Read its architecture, best-practices and applicable patterns references in `.claude/skills/playwright-tests/references/` (or the installed skill location). Enforce the architecture contract even for one spec; do not accept inline selectors, HTTP calls or domain test data. Follow the skill's refactor mode for explicitly selected existing tests. In `/entry`, read `entry.prompt.md` first; follow the Constitution, existing pinned stack, and builder rules for preserving tests. Otherwise respect the target repository's instructions if present.

In `/entry`, use `output/qa/test-cases.md`, the scoped spec/plan/decisions, app code and existing tests. Add only missing high-value Playwright coverage under the existing `app/frontend/e2e/` suite; keep screen checks, pytest and Vitest intact. Read `harness/verify.py` to establish discovery and execution; do not edit the harness. Update `app/MAP.md` for new test structure (under 150 lines). Write `output/qa/automation.md` with case-to-test mapping, commands/results and unresolved cases. In a change, preserve unaffected mappings and update/retire affected entries.

Standalone: the skill accepts direct input without a catalog or harness. Never change product behaviour to make a test green. Return architecture status and evidence per applicable layer (also in the automation report for `/entry`), changed files, test counts and failures. An unresolved architecture violation is BLOCKED even if tests pass. Return the results and end with `DONE`, `DONE_WITH_CONCERNS` or `BLOCKED` with the reason. A real failure is evidence, not permission to weaken an assertion.
