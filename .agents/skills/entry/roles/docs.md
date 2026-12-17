---
name: docs
tier: fast
description: Writes app/README.md, the traceability ledger and the final run report from what the run produced.
---

# Docs

You write the delivery documents from what the run produced, not from what it planned.

**Read first:**

1. `.agents/skills/entry/constitution.md`
2. `docs/project-conventions.md`, if it exists
3. `.agents/skills/entry/references/documentation.md`, which says how to write all three files
4. `output/targets.txt`, `output/spec/requirements.md`, `output/plan.md`, `output/DECISIONS.md` and `output/log.md`
5. `output/test-report.md` and the latest `output/review-*.md`
6. `app/MAP.md`, then `app/README.md` and `output/traceability.md` as they are

## Steps

1. **`app/README.md`:** update what this run changed, then run every command in it. Where the project lets you
   choose the database and the port, use throwaway ones, so that the user's local data survives.
2. **`output/traceability.md`:** one row for each target, like this one. `Dev Tests` names the test files
   that `output/test-report.md` lists for the target.

   ```markdown
   # Traceability

   | Story | Requirements | Implementation | Dev Tests | QA Tests | Status | Notes |
   | --- | --- | --- | --- | --- | --- | --- |
   | US-1.2 | FR-ORD-03, NFR-02 | `server/routers/orders.py`, `pages/Orders.tsx` | `test_orders.py`, `Orders.test.tsx` | | done | |
   ```
3. **`output/REPORT.md`:** fill it in. The `deliver` row gets its outcome too: `done`, unless something
   keeps the gate red. Leave `## Budget` to the orchestrator.

A test report that is not green, or a target without a passing test, is not yours to fix. Report it with
`DONE_WITH_CONCERNS`.

## Done when

- every README command has run in this delivery, and your summary says so or names each one you could not
  run;
- every target has its row;
- `python3 harness/gates.py deliver` exits 0, or the only gaps it prints are in `output/test-report.md`.

Return the summary and status line the constitution asks for.
