# 03: Isolated local QA runner and Playwright environment wiring

**What to build:** Enable safe, isolated local execution of the standalone QA Playwright suite (including mutating `isolatedServer` E2E specs) via a single root `npm run test:qa:local` command without touching the developer's SQLite database or colliding with running local dev servers. Make the root Playwright base URL configurable via `QA_BASE_URL` while keeping the deployed Render demo URL as the read-only default, add a non-breaking `E2E_API_URL` fallback to the frontend dev server proxy (defaulting to local port `8000`), build the standalone local QA runner script with fresh temporary database seeding, free local ports, pass-through Playwright arguments, and guaranteed teardown, and verify both via automated CLI contract tests and a live baseline run against the existing QA suite.

**Blocked by:** None (can start immediately)

**Status:** resolved

- [x] Root Playwright configuration reads `baseURL` from `QA_BASE_URL` and falls back to the deployed Render demo URL when unset, preserving existing read-only remote/CI behavior.
- [x] Frontend dev server API proxy reads `E2E_API_URL` and falls back to local port `8000` so normal local frontend development remains completely unchanged.
- [x] A standalone local QA runner script (exposed as `test:qa:local` in root package scripts and completely separate from the dev verification smoke DB) seeds a fresh temporary SQLite database, launches backend and frontend servers on free local ports with `E2E_API_URL` wired to the backend port, runs Playwright from repo root with `QA_BASE_URL` pointing to the frontend port and any pass-through arguments, and terminates both processes and deletes the temporary database on normal or failing exit.
- [x] Automated CLI tests verify free-port startup, environment variable wiring, temporary database isolation (never modifying the working developer database), exit-code propagation, and clean teardown.
- [x] Running `npm run test:qa:local` against the untouched Station Cards application executes cleanly without leaving orphaned server processes or modifying the existing local database.

## Comments

17 December 2026, AI agent: `npm run test:qa:local` runs all 248 QA tests; 243 pass and 5 fail, the same 5 every time with one worker. All 5 pass on a fresh seed without the writing specs, so the cause is in the QA tests, which this ticket may not change: they expect seeded data that `app/tests/specs/api/e3-board-change-writes.spec.ts` changes earlier in the same run.

- TC-025 revises and confirms K-014 and K-015. It breaks TC-029 (`specs/api/e3-board-change.spec.ts:104`, `specs/ui/e3-board-change.spec.ts:128`) and TC-013 for both cards (`specs/ui/e2-card-print.spec.ts:30`).
- TC-027 files a request at the Lathe. It breaks TC-028 (`specs/ui/e3-board-change.spec.ts:97`), which expects no open request in Woodcraft.

Until that is fixed, a full run exits 1. Two ways to fix it: give the writing cases cards nobody else reads, or run the `*-writes` specs after the others (neither has been tried).
