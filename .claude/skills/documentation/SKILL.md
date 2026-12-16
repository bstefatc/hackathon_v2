---
name: documentation
description: How the docs agent writes app/README.md and the delivery documents for a reader with a fresh clone and no context. Preloaded into the docs agent.
---

# Technical documentation (harness edition)

Adapted from Anthropic's knowledge-work-plugins `engineering/skills/documentation`
(Apache-2.0). Modified for this harness; see `SOURCE.md`.

## Principles

1. **Write for the reader.** That's an organizer with a fresh clone, the prerequisites from
   `HARNESS.md`, and no knowledge of the run. They want the app running and tested in under
   five minutes.
2. **Most useful first.** Commands before explanations.
3. **Show, don't tell.** Use exact commands in `bash` blocks, one command per line, run from
   the stated directory. Use real ports, real role names and real endpoints.
4. **Keep it current.** Every command in the README has been run in this delivery, and every
   name, count and path matches the code. Outdated docs are worse than none.
5. **Link, don't duplicate.** Point to `output/spec/`, `output/plan.md`,
   `output/traceability.md` and `output/DECISIONS.md` instead of copying them.

## README sections, in order

1. **What it is:** two or three sentences on the app and its roles.
2. **Quick start:** the setup commands (backend `uv sync`, seed, frontend `npm install`), then
   run backend and frontend, each in its own terminal block, then the URL to open.
3. **Demo roles:** each role in the role picker and what it sees and may do, plus a short
   walk through the card flow and the station guide on the seeded data. The figures come
   from the seed and are checked against the running app.
4. **Tests:** `python3 harness/verify.py` (pins, ruff, backend pytest, ESLint, frontend
   Vitest, production build, design tokens, the run-contract smoke check and the Playwright
   screen checks), and each suite's own command: `uv run ruff check .`, `uv run pytest`,
   `npm run lint`, `npx vitest run`, and the screen checks with the environment they need
   (`E2E_API_URL`, `E2E_WEB_PORT`, `E2E_SCREENS_DIR`, against a seeded API). Where the
   screenshots go.
5. **Configuration:** ports, `APP_DB_PATH`, and how to reset and reseed the database.
6. **Architecture:** backend and frontend layout from `app/MAP.md`, the serialized-write
   design, the card status flow, and where role checks and privacy rules are enforced.
7. **API summary:** a table of method, path, role and purpose, plus the auth header and the
   error shape `{detail, code}` with its status codes.
8. **Troubleshooting:** port already in use, a stale database, a missing toolchain (link to
   `HARNESS.md` Prerequisites), the wrong Python (`.python-version` pins 3.12; `uv python
   install 3.12`), and Playwright's Chromium missing (`npx playwright install chromium`).

Don't add badges, a contributing guide, a license section or marketing copy.
