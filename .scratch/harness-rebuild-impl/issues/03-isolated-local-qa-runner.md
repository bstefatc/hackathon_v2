# 03: Isolated local QA runner and Playwright environment wiring

**What to build:** Enable safe, isolated local execution of the standalone QA Playwright suite (including mutating `isolatedServer` E2E specs) via a single root `npm run test:qa:local` command without touching the developer's SQLite database or colliding with running local dev servers. Make the root Playwright base URL configurable via `QA_BASE_URL` while keeping the deployed Render demo URL as the read-only default, add a non-breaking `E2E_API_URL` fallback to the frontend dev server proxy (defaulting to local port `8000`), build the standalone local QA runner script with fresh temporary database seeding, free local ports, pass-through Playwright arguments, and guaranteed teardown, and verify both via automated CLI contract tests and a live baseline run against the existing QA suite.

**Blocked by:** None (can start immediately)

**Status:** ready-for-agent

- [ ] Root Playwright configuration reads `baseURL` from `QA_BASE_URL` and falls back to the deployed Render demo URL when unset, preserving existing read-only remote/CI behavior.
- [ ] Frontend dev server API proxy reads `E2E_API_URL` and falls back to local port `8000` so normal local frontend development remains completely unchanged.
- [ ] A standalone local QA runner script (exposed as `test:qa:local` in root package scripts and completely separate from the dev verification smoke DB) seeds a fresh temporary SQLite database, launches backend and frontend servers on free local ports with `E2E_API_URL` wired to the backend port, runs Playwright from repo root with `QA_BASE_URL` pointing to the frontend port and any pass-through arguments, and terminates both processes and deletes the temporary database on normal or failing exit.
- [ ] Automated CLI tests verify free-port startup, environment variable wiring, temporary database isolation (never modifying the working developer database), exit-code propagation, and clean teardown.
- [ ] Running `npm run test:qa:local` against the untouched Station Cards application executes cleanly without leaving orphaned server processes or modifying the existing local database.
