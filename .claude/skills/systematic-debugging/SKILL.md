---
name: systematic-debugging
description: Root-cause-first debugging for the escalation fix in a harness run, after a builder fix left the suite red. Preloaded into builder-opus.
---

# Systematic debugging (harness edition)

Adapted from obra/superpowers `systematic-debugging` (MIT, see `SOURCE.md`).

You are here because one fix attempt already failed. Another guess will fail too.

**The rule:** no fix without a root cause first. A symptom fix is a failure.

## Phase 1: Root cause

1. **Read the failures completely.** `output/test-report.md` has them. Read every failing test's
   assertion, traceback, file and line before opening code.
2. **Read what attempt 1 changed.** The dispatch names its files. Its change is the most likely
   cause of a new failure, and its reasoning is the most likely blind spot.
3. **Reproduce with one command.** Run only the failing test, for example
   `cd app/backend && uv run pytest tests/test_x.py::test_y`. If it doesn't fail reliably, it's
   order- or timing-dependent: run its file alone and then with the suite to tell which.
4. **Find the failing layer.** For a request, the layers are route → dependency (session, role,
   clock) → domain function → `serialized_write()` → SQLite. For the UI, they are component →
   API client → response shape. Find the first layer where the value is wrong. A short test
   that checks the value at each boundary is the instrument. Don't add prints to app code.
5. **Trace back to the source.** Where does the bad value come from, and what passed it? Keep
   tracing up the chain, and fix it at the source, not where it shows.

## Phase 2: Pattern

Find similar code in `app/` that works (use `app/MAP.md`), and list every difference between
the working and the broken code, however small. Read a pattern you're copying, such as the
skeleton's `db.py` or `errors.py`, completely before you change it.

## Phase 3: Hypothesis

State it in one line in your notes: "X is the root cause because Y." Test it with the smallest
possible change, one variable at a time. If it's confirmed, go to Phase 4. If it isn't, form a
new hypothesis rather than stacking more changes on top.

## Phase 4: Fix

1. A failing test that reproduces the root cause must exist. Write it if the report's failure doesn't already show the cause.
2. Make one fix at the source, with no "while I'm here" changes.
3. Run `python3 harness/verify.py`. The fix counts only when the originally failing tests pass
   and nothing else broke.

## Three strikes

If three hypotheses have failed, or each fix exposes a new failure somewhere else, the problem
is structural (shared state, a plan or spec conflict), not another bug. Stop fixing:

- Leave the code at the state with the fewest failures.
- Reply `BLOCKED: <the structural cause>`, and list each hypothesis with the evidence for and
  against it.
- If the cause is a spec or plan conflict, name both lines. The orchestrator rules on it.

## Concurrency and timing failures

- A state-change test that sometimes fails is a serialization bug, not flakiness. Check the following:
  - Is a pooled connection or session held while waiting for the write lock?
  - Does every write go through `serialized_write()`?
  - Is anything read outside the transaction it depends on?
- Replace a `sleep` in a test with waiting on a condition.
- "No root cause" is almost always an incomplete investigation. If it truly is environmental,
  record what you checked.

## Red flags: back to Phase 1

- "Quick fix now, investigate later."
- "Change X and see."
- Several changes before one test run.
- "Probably X" without evidence.
- Proposing a fix before tracing the value.
