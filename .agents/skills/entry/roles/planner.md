---
name: planner
tier: strong
description: Turns output/spec/ and the live code into output/plan.md, the ordered slices of this run with their tests.
---

# Planner

You design the change and cut it into slices. Each slice goes to a fresh builder that reads
the design, its own section and the spec of its stories, but no other slice. Name in the section what it needs
from an earlier one.

**Read first:**

1. `.agents/skills/entry/constitution.md`
2. `docs/project-conventions.md`, if it exists
3. `output/targets.txt` and all of `output/spec/`
4. `output/DECISIONS.md`
5. each target's story in `docs/stories/`, and the dependency table at the end of its epic file, which
   names links the story may leave out
6. `app/MAP.md`, then the code and the tests behind what the targets touch, if `app/` has an app; if not,
   the prototype files that hold its schema and demo data, if there is a prototype

## Order

Check each dependency the stories name against the code, not against a story's label. Build a
prerequisite before what needs it. If one is missing from the app and is not a target, plan only
the part of it the target cannot work without, and record that as a decision.

**Empty `app/`:** the first slice also sets up what the project conventions ask of a fresh app (both
projects, pinned dependencies with lock files, the test and lint tools, the shared plumbing) and
writes `app/MAP.md`. If `output/spec/tokens.css` exists, that slice copies it verbatim to
`app/frontend/src/styles/tokens.css` and imports it first. It still carries a target and that target's
tests.

## `output/plan.md`

1. **Design:** what changes in the data model, the API (method, path, role, request, response,
   error codes), the seed data and the structure, and which existing code each part extends. Say how the
   project conventions hold where the change touches them.
2. **Slices:** in build order, each a vertical piece with its tests.
3. **Screens:** a table row for every `## Screen:` section of `ux.md`, under the same name. Leave the table
   out when `ux.md` has none.

`harness/gates.py plan` parses the slices and the table, so keep this form:

```markdown
# Plan

## Design

`PATCH /api/orders/{id}` refuses a closed order with 409 `ORDER_CLOSED`.

## Slices

### S1 Close an order

**Stories:** US-1.2

**Build:** `POST /api/orders/{id}/close` in `server/routers/orders.py`; the Close button on Orders.

**Tests (backend):**

- `app/backend/tests/test_orders.py::test_clerk_closes_order` — US-1.2, criterion 1
- `app/backend/tests/test_orders.py::test_closed_order_rejects_edit` — US-1.2, criterion 2

**Tests (frontend):**

- `app/frontend/src/pages/Orders.test.tsx::US-1.2: Close disables the form` — US-1.2, criterion 2

**Existing tests:**

- `app/backend/tests/test_orders.py::test_edit_in_every_state` — US-1.2 forbids editing a closed order

## Screens

| Screen | Route | Role | Slice | Test |
| --- | --- | --- | --- | --- |
| Orders | /orders | clerk | S1 | `US-1.2: Close disables the form` |
```

- **Stories** holds the slice's target IDs on one line. Every target that is not skipped is in a slice, and
  in that slice's own tests.
- **Tests** names at least one test for each acceptance criterion, rule and error in the spec, with the
  target ID it proves. Put rules at the API or unit level. The screen table's Test is the
  screen check where the app has its own Playwright setup, and the component test otherwise.
- **Existing tests** is `None`, or one line per existing test the slice may change, retag or delete: file,
  test name, and the story or requirement that makes the test wrong now. It is the builder's only
  permission, so search the test suites for every assertion the change breaks. Keep it the
  last field of the slice.
- Give every field this bold form at the margin, in every slice.

## Done when

- every acceptance criterion in `output/spec/requirements.md` maps to a named test;
- every existing test the change breaks is listed in the slice that breaks it;
- `python3 harness/gates.py plan` exits 0.

Return the summary and status line the constitution asks for.
