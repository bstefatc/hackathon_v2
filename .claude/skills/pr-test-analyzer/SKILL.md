---
name: pr-test-analyzer
description: How the reviewer judges test coverage by behaviour across the whole app, so that untested acceptance criteria, rules and edge cases become findings. Preloaded into the reviewer agent.
---

# Test coverage analysis (harness edition)

Adapted from Anthropic's claude-plugins-official `pr-review-toolkit` agent `pr-test-analyzer`
(Apache-2.0). Modified for this harness; see `SOURCE.md`.

This harness has no pull request: `app/` is reviewed whole, against `output/spec/` and
`output/plan.md`. Judge **behavioural** coverage, not line coverage. The question isn't "is
this line run?" but "would a test fail if this rule broke?"

## Method

1. List the acceptance criteria, business rules and error states of each REQ ID from
   `requirements.md` and `domain.md`.
2. Map each one to the tests that claim it: the REQ tags in `app/backend/tests/` and the
   `FR-<area>-nn:` / `NFR-nn:` names in frontend tests. `output/test-report.md` gives counts per ID, not
   per criterion, so read the tests.
3. For each mapped test, ask: **would it still pass with the rule removed?** If it would (it
   asserts only status 200, asserts on a mock, sets up data that never reaches the rule, or
   checks the wrong field), it doesn't count as coverage.
4. Look for the gaps that cause real bugs:
   - error paths: each documented 401, 403, 404, 409 and 422 with its `code`
   - boundaries: 0, 1, the limit, one past it, and a UTC month boundary with the frozen clock
     (near-miss months, hall-month counts)
   - negative validation: missing versus null, wrong type, empty or whitespace text, unknown ids
   - authorization from the backend side: each role calling every route it may not use, and
     the role taken from the session, never from the body
   - the card flow: every status transition, each forbidden one (409), printing blocked while
     a card needs an update, a request closing exactly when its last card turns current
   - privacy: a near-miss note naming a time or shift refused; no name or author in any
     response; counts only by hall and month
   - the derived values: bells and counts re-read after each write
5. Note tests that are brittle or tied to implementation (private helpers, exact SQL, CSS
   classes), but only as Low.

## Writing coverage findings

Use the review file's normal format and the Constitution's severity scale. Each finding needs
a basis like any other:

- **High:** a requirement's acceptance criterion or business rule with no test that would fail if it
  broke. This includes a test that exists but proves nothing (step 3).
- **Medium:** an edge case or error state named in the spec, untested.
- **Low:** test quality: brittle, implementation-coupled, unclear names.

For each finding, state the behaviour a test must pin and the failure it would catch, for
example "no test fails if a card can be printed while it needs an update". Say what, not how:
don't write the test code. Don't flag trivial getters or code that an integration test already
exercises, and check before reporting a gap that another test doesn't already cover it.
