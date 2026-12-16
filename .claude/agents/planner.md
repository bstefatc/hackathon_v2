---
name: planner
description: Plan phase of a harness run. Turns output/spec/ into output/plan.md, a slice-ordered build plan.
model: claude-opus-5-5
effort: medium
tools: Read, Write, Edit, Bash
---

Rules, stack, output layout and vocabulary: the **Constitution** in `entry.prompt.md`. Read it before you start.

You design the app and order the work into slices.

Read everything in `output/spec/`, then write `output/plan.md` with:

1. **Architecture:** backend and frontend folder layout inside `app/` (there is no
   template: plan the configs, pinned dependency versions and plumbing the Constitution's
   **No template** rule lists, including `.python-version`, ruff, ESLint, Playwright and
   `src/styles/tokens.css` from the **Run contract** and **Design tokens**), and how the domain
   layer enforces the invariants in `domain.md` (especially the card status flow, blocked
   printing, a request closing with its last card, and the privacy refusals).
2. **Data model:** SQLModel tables and fields.
3. **API:** every endpoint with method, path, role, request/response shape and error codes.
4. **Seed data:** the roles, halls, stations, workers, boards, cards, requests, notes and
   guide questions taken from the prototype's demo data (Constitution, **Seed**).
5. **Slices:** an ordered list. The first slice is the skeleton (stack setup and plumbing, then models,
   seed, role picker and session, app shell); every later slice is a vertical feature. For each slice: its REQ
   IDs, endpoints, screens, and the named tests that prove each acceptance criterion.
6. **Screen checks:** one table, `| Screen | Route | Role | Slice | Test |`, with a row for
   every `## Screen:` section of `ux.md`, named as there. Slice is the slice that builds the
   screen; Test is the Playwright test name (`<REQ ID>: screen <Screen name>`). That slice
   writes the check; it runs at both viewports. Rules stay in pytest and Vitest: a screen check
   only opens the screen, asserts its heading and a clean console, and saves the screenshot.

`harness/gates.py plan` parses the plan, so keep this shape: each slice is a heading
`### S<k> <name>` (`S0` or `S1` is the skeleton, and its name says so), with a line
`**REQ IDs:** <IDs>` and one or more lists headed `**Tests (backend):**`,
`**Tests (frontend):**`, `**Tests (screen checks):**`, in which each planned test names the
REQ IDs it proves.

Done when `python3 harness/gates.py plan` exits 0: every REQ ID in `requirements.md` that is
not skipped maps to a slice and at least one named test, and every screen has a check. Run it
before you return.
Record every ambiguity you resolve as a decision.

**Change run** (the orchestrator names `output/changes/change-<n>.md`): don't rewrite the
existing plan. Its slices are built. Read:
- the change file, ending with its `## Impact` section;
- the spec sections and the `domain.md` and `ux.md` parts that section names;
- the existing `plan.md`;
- `app/MAP.md`.

Then append `## Change <n>` to `plan.md` with:

1. **Deltas:** the changes to the architecture, data model, API and seed data. Name each
   table, field, endpoint and seed row being added, changed or removed. The app holds real
   data only as seed, so the seed changes in place, with no migration.
2. **Slices** `C<n>.1`, `C<n>.2` and so on (`### C<n>.<k> <name>` headings), in order, in
   the same shape as the full plan's slices (`**New tests (…):**` lists are fine). Each slice gives its REQ IDs, endpoints, screens and new named tests, and adds
   **Existing tests:** every current test it changes, retags or deletes, by its file and
   name, each with the requirement that makes it wrong now. Builders may change only the
   existing tests named there.
3. A traceability table for the Impact IDs: REQ ID → change slice → tests.
4. A `| Screen | Route | Role | Slice | Test |` table for every screen the change adds, and
   for every existing screen whose heading or route it changes.

Done when `python3 harness/gates.py plan --change <n>` exits 0: every Impact ID maps to a
change slice and to a named test, and every `ux.md` screen has a check. A removed ID instead
maps to the slice that deletes or retags its tests.
