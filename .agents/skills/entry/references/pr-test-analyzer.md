# Test coverage analysis

For the reviewer: which behaviour could break without a test noticing. Adapted from Anthropic's
claude-plugins-official (Apache-2.0, modified, see [SOURCES.md](SOURCES.md)).

Scope: this run's targets, the files the run changed, and the tests that claim the targets. Judge
**behavioural** coverage, not line coverage. The question is not "is this line run?" but "would a
test fail if this rule broke?"

## Method

1. List the acceptance criteria, business rules and error states of each target, from
   `output/spec/requirements.md` and `domain.md`, and the project-conventions invariants its code
   touches.
2. Map each one to the tests that claim it: those tagged with the target's ID (constitution, **IDs
   and test tags**). `output/test-report.md` counts tests per ID, not per criterion, so read the tests.
3. For each mapped test, ask: **would it still pass with the rule removed?** If so, it is not
   coverage. Typical cases: it asserts only a success status, asserts on a mock, sets up data that
   never reaches the rule, or checks the wrong field.
4. Look for the gaps that cause real bugs:
   - error paths: each documented error status with its code
   - boundaries: zero, one, the limit and one past it; period boundaries on a frozen clock
   - negative validation: missing versus null, wrong type, empty or whitespace text, unknown IDs
   - authorization from the server side: each role against every operation it may not use, with
     the identity taken from the session and never from the request body
   - state changes: every allowed transition and each forbidden one, and what must change in the
     same transaction
   - privacy: data the spec or conventions keep out of storage, responses and exports
   - derived values: read again after each write
5. Audit the existing tests the run touched: compare the run's diff of the test files with the
   `**Existing tests:**` block of each slice. A change, retag or deletion that no slice names is a
   finding. So is a named one that drops an assertion its reason does not cover.
6. Note tests tied to implementation (private helpers, exact SQL, CSS classes), as Low.

## Writing coverage findings

Use the review file's format and the constitution's severity scale:

- **High:** an acceptance criterion or business rule with no test that would fail if it broke,
  including one whose test proves nothing (step 3); an unauthorized change to an existing test.
- **Medium:** an edge case or error state named in the spec, untested.
- **Low:** brittle or implementation-coupled tests, unclear names.

State the behaviour a test must pin and the failure it would catch, for example "no test fails if
a closed order can be edited". Say what, not how: the builder writes the test. Before you report a
gap, check that no other test covers it, at any level. Leave trivial getters out.
