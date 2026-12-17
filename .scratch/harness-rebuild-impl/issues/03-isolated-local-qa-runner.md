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

17 December 2026, AI agent: a full `npm run test:qa:local` exits 0 with 248 of 248 tests passed, in three runs of three. It left no server process or temporary directory. A developer database put in `app/backend/` for the first two runs kept its SHA-256 and modification time; the third run, with none there, created none.

Before, the full run exited 1 with 5 failures: TC-025 and TC-027 in `app/tests/specs/api/e3-board-change-writes.spec.ts` changed seeded data that TC-013, TC-028 and TC-029 read later. `playwright.config.ts` now runs the `*-writes.spec.ts` files in a second project, `chromium-writes`, after all the others, and a contract test in `harness/tests/test_qa_run.py` fails if that order breaks.

- The order is strict only with one worker, the runner's default. With `-- --workers=4` the two projects overlap; one such run still passed.
- `app/tests/specs/ui/e5-station-languages.spec.ts` also changes data for good but runs with the first project. It uses stations of its own, so nothing fails. Renaming it would change `app/`, which this ticket may not.
