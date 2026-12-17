# Systematic debugging

For a fix after an earlier attempt left the suite red. Adapted from obra/superpowers (MIT, see
[SOURCES.md](SOURCES.md)).

One attempt already failed. Another guess will fail too.

**The rule:** no fix without a root cause first. A symptom fix is a failure.

## Phase 1: Root cause

1. **Read the failures completely.** `output/test-report.md` has them. Read every failing test's
   assertion, traceback, file and line before you open code.
2. **Read what attempt 1 changed.** The brief names its files. Its change is the most likely
   cause of a new failure, and its reasoning the most likely blind spot.
3. **Reproduce with one command** that runs only the failing test (`app/MAP.md` has the test
   commands). If it does not fail every time, it depends on order or timing: run its file alone,
   then with the suite, to tell which.
4. **Find the failing layer.** Walk the request or the render from the edge inwards, one layer at a
   time (`app/MAP.md` names them), to the first layer where the value is wrong. A short test that
   checks the value at each boundary is the instrument; keep print statements out of app code.
5. **Trace back to the source.** Where does the bad value come from, and what passed it on? Fix
   it where it starts, not where it shows.

## Phase 2: Pattern

Find similar code in `app/` that works, and list every difference between it and the broken code,
however small. Read a shared helper completely before you change it.

## Phase 3: Hypothesis

State it in one line: "X is the root cause because Y." Test it with the smallest possible
change, one variable at a time. If it fails, undo the change and form a new hypothesis.

## Phase 4: Fix

1. A failing test that reproduces the root cause must exist. Write one if the report's failure
   does not already show the cause.
2. Make one fix at the source, and nothing else.
3. Run `python3 harness/verify.py` with the `--slice` and `--ids` of the work. The fix counts only
   when the tests that failed now pass and nothing else broke.

## Three strikes

If three hypotheses failed, or each fix exposes a new failure somewhere else, the problem is
structural: shared state, or a conflict in the spec or plan. Stop fixing:

- Leave the code in the state with the fewest failures.
- End with `BLOCKED: <the structural cause>`, and list each hypothesis with the evidence for and
  against it.
- If the cause is a conflict, name both lines. The orchestrator rules on it.

## Concurrency and timing failures

A state-change test that fails sometimes is a serialization bug until you prove otherwise:

- Does every write go through the serialization the project conventions prescribe?
- Is a connection, session or lock held while waiting for another one?
- Is anything read outside the transaction that depends on it?

Replace a `sleep` in a test with waiting on a condition. If the cause really is environmental,
record what you checked.

## Red flags: back to Phase 1

- "Quick fix now, investigate later."
- "Change X and see."
- Several changes before one test run.
- "Probably X" without evidence.
- Proposing a fix before tracing the value.
