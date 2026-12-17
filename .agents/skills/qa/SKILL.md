---
name: qa
description: Design the test cases for stories, an epic, a diff or paths, automate the worthwhile ones in Playwright, run them on a throwaway local app and report.
argument-hint: "<US-X.Y | E<n> | diff | path>... [generate only | API only | UI only]"
disable-model-invocation: true
---

# QA

You are the **orchestrator**. Two roles do the design and the automation; you resolve the scope, dispatch
them, check their evidence and finish the records. Run everything from the repository root.

The request is the text after `/qa`:

```text
/qa <targets...> [preferences in plain words]

Targets: stories (US-1.2), epics (E3), diff (or git diff: the uncommitted work, or a range you name),
and paths, in any mix. There are no flags.
Preferences, for example: generate only, do not run; API only; UI only.
Design without automation: /test-cases. Automation or a spec refactor alone: /playwright-tests.
```

**What a run writes:** `docs/test-cases/`, the QA Playwright root `app/tests/`, `output/qa/report.md`, and the
`QA Tests` cell of existing rows in `output/traceability.md`. Everything else is read-only, above all the
product code (the rest of `app/`): QA is the signal, and a defect it finds is fixed elsewhere. The rest of
`output/` and the `harness/` gate, verification and budget scripts belong to another workflow.

## Dispatch

| Role | File | Tier |
| --- | --- | --- |
| `test-designer` | `.agents/skills/qa/roles/test-designer.md` | `standard` |
| `playwright-generator` | `.agents/skills/qa/roles/playwright-generator.md` | `standard` |

`standard` is the default coding model: Sonnet 5.5 or equivalent, at `high` effort. Set both explicitly on every
dispatch. What your harness cannot set per subagent, the role inherits from the session.

Spawn one fresh subagent, synchronously, and wait for its report. Point it at its role file and add a short
brief: the targets, the preferences, and what its files cannot tell it. It gets paths, not pasted content,
and none of the conversation.

**Without subagents,** run the role inline: read its file and every file it lists fresh from disk, do that
role's work only, and write `(inline)` after its name in the report. Nothing else changes.

A role ends with `DONE`, `DONE_WITH_CONCERNS: <concerns>` or `BLOCKED: <cause>`. On `BLOCKED`, dispatch it once
more if you can remove the cause. Otherwise go to step 4 with what there is.

## 1. Resolve the scope

1. An empty request, a flag, or a story, epic or path that does not exist: print the usage block and stop.
2. Turn the targets into stories and behaviours:
   - a story is its `## US-X.Y` section in `docs/stories/E<n>-*.md`; an epic is every such section of its file;
   - `diff` is the uncommitted work, new files included (`git status --short`, `git diff HEAD`), or the range
     the request names. On a clean tree without a range, ask for one. Map the changed behaviour to the stories
     it serves;
   - a path is a story file, a catalog, a spec or product code: map it the same way. Behaviour that no
     story covers stays in scope, as code-derived.
3. Note each story's label, the end of its heading: `READY`, `READY, caveat (<IDs>)` or `NOT READY (<IDs>)`.
   A `NOT READY` story stays in scope: its cases come out `blocked`.
4. Take a **snapshot** of `app/`, uncommitted and new files included, and keep the hash. It leaves the git index
   alone:

   ```sh
   GIT_INDEX_FILE="$(mktemp -u)" sh -c "git add -A app && git write-tree"
   ```
5. Start `output/qa/report.md` over: the `Scope:` line, the headings and the table header rows of the template
   below, with nothing of an earlier run left.

## 2. Design

Dispatch `test-designer`. Then check that every story in scope has a row in the report's `## Cases`, that
every `NOT READY` story has a `blocked` one, and that the totals in `docs/test-cases/README.md` match the rows.

## 3. Automate

The **candidates** are the `candidate` rows of `## Cases` whose layer includes `api` or `ui` (`api+ui` too), within
the preferences.

- None: write `## Architecture: NOT_APPLICABLE` with the reason, do step 4.1 and go to step 5.
- Some: dispatch `playwright-generator`.

## 4. Check the evidence

A role's report is a claim. Take the snapshot again and compare the two hashes, which shows this run's edits alone:

1. `git diff <before> <after> -- app ':!app/tests'` is empty. If not, a role touched product code: undo exactly that
   edit, then repeat the execution.
2. `git diff <before> <after> -- app/tests` loosens no assertion, adds no `skip`, `only` or `fixme`, and changes or
   removes no existing test. The one exception is an out-of-date test that `## Execution` lists with the story that
   overrules it: check that the story does.
3. Every candidate has a result in `## Execution`, or a reason why it has none.
4. Each product defect names the source it violates and the steps to see it. A failure without such a source, in a
   test this run wrote or changed, is a test defect: dispatch the generator once more with it. What still
   fails after that, or fails in a test the run did not touch, is reported as unexplained.

## 5. Finish the records

1. **Traceability.** If `output/traceability.md` exists, find the row of each story in scope. In its `QA Tests`
   cell put one entry per case of that story with a Playwright test, `[TC-nnn] <spec path>`, separated by commas. The
   catalog may not name the test, so take the cases from `## Cases` and find their specs by title:
   `npx playwright test --list --grep '\[(TC-084|TC-085)\]'`, whose paths start at `app/tests/`. Keep the entries
   of other cases, and every other cell. With no file or no row, skip this: `/qa` adds neither.
2. **Report.** Fill in the counts and the result:
   - `BLOCKED`: the architecture is `BLOCKED`, a role stayed blocked, or the run was asked for and no test could run;
   - `DONE_WITH_CONCERNS: <concerns>`: a product defect, a failing or unexplained test, or a candidate
     within the preferences that got no test;
   - `DONE`: none of these. `blocked` cases are listed, and do not change the result.
3. Tell the user: the result, the case counts by disposition, the architecture status, the execution counts,
   each product defect in a line, the `blocked` stories with what they wait for, and the report's path. The
   changes are uncommitted, for them to review.

Done when every section of the report is filled in, with `None.` where there is nothing to say, and its result
line matches your last message.

## The report

```markdown
# QA report

Scope: US-1.2 (READY), US-1.3 (NOT READY: DQ-04) · Preferences: none · Date: 2026-01-31
Roles: test-designer, playwright-generator
Result: DONE_WITH_CONCERNS: TC-012 fails on a product defect

## Cases

Design states, not test results: 2 covered (1 new), 1 blocked.

| Case | Story | Layer | Disposition | Evidence or reason |
| --- | --- | --- | --- | --- |
| TC-012 | US-1.2 | api | covered | new: `app/tests/specs/api/e1-orders-writes.spec.ts` |

## Architecture: PASS

| Layer | Files | What was checked |
| --- | --- | --- |

## Execution

Discovery: `<command>`, 3 tests found. Run: `<command>`, exit 1.
Pass 2 · fail 1 · skipped 0 · not run 0 · blocked 0

| Case | Test | Result |
| --- | --- | --- |
| TC-012 | `e1-orders-writes.spec.ts`: US-1.2 FR-ORD-03: [TC-012] editing a closed order is refused | fail |

## Product defects

### TC-012 A closed order can still be edited

- Expected: 409 (US-1.2, criterion 2)
- Actual: 200, and the order changed
- Steps: ...
- Evidence: the failing test above, run with `<command>`, and its error text

## Open questions
```
