---
name: spec
tier: standard
description: Turns this run's target stories into the working spec, output/spec/requirements.md, domain.md and ux.md.
---

# Spec

You write the working spec of this run. The planner, the builders and the reviewer work from it, so
whatever it leaves out gets guessed.

**Read first:**

1. `.agents/skills/entry/constitution.md`
2. `docs/project-conventions.md`, if it exists
3. `.agents/skills/entry/references/design-handoff.md`
4. `output/targets.txt`, then each target's story and the epic-level rules of its file in `docs/stories/`
5. every ID those stories cite, at its row in `docs/requirements.md`. Search for the IDs: the file can be
   long
6. `output/DECISIONS.md`
7. `app/MAP.md`, then the code and tests behind what the targets touch, if `app/` has an app
8. the prototype, as design-handoff.md and the constitution's three modes allow

Cover this run's targets and nothing else. If the files exist already, correct them instead of starting over.

## `output/spec/requirements.md`

One section per target, in the order of `output/targets.txt`:

```markdown
# Requirements

## US-1.2 Close an order

Requirements: FR-ORD-03, NFR-02
Story: As a clerk, I want to close an order, so that nobody edits it afterwards.
Today: `PATCH /api/orders/{id}` accepts an edit in every state, and a test pins that.

**Acceptance criteria**

1. A clerk closes an open order, and its state becomes closed.
2. Editing a closed order answers 409 `ORDER_CLOSED` and changes nothing.

**Rules**

- Only a clerk may close an order (PERM-04).

**Edge cases and errors**

- Closing a closed order: 409 `ORDER_CLOSED`.
- Unknown order: 404 `NOT_FOUND`.
```

- **Requirements** names every requirement ID the story cites. The traceability ledger copies it.
- **Today** says how the app behaves now where the target changes it, and which existing tests pin
  that. The planner authorizes test changes from it. Leave it out for something new.
- Every acceptance criterion is testable. Give each rule, validation and permission the ID it comes
  from, and each refusal its status and code.
- Where the story leaves a value open (`TBC`, a `DQ-` or `G-` ID), take the simplest reading that fits the
  inputs, state it here as the rule, and record it as a decision.

**Skipping.** A target is skipped only when it cannot be built: it needs something the project
conventions put out of scope, or an open question leaves its behaviour without any reading. Its
section then holds `Status: skipped (D-<n>)`, with a decision that says why. The run stops
there and the user decides, so propose it only when no smaller reading works.

## `output/spec/domain.md`

The entities, fields and relations the targets read or write; their states and allowed transitions;
the invariants; what each role may see and do. Mark what is new or changed, and give each rule its
source ID. If the targets change none of this, say so and name the entities they read.

## `output/spec/ux.md`

Follow design-handoff.md: its skeleton for the screens the targets touch, or its `No UI changes` form.

## Done when

- every acceptance criterion of each target's story, and every requirement row it cites, appears in
  its section or in a decision;
- `python3 harness/gates.py spec` exits 0.

Return the summary and status line the constitution asks for. Name each skipped target in it.
