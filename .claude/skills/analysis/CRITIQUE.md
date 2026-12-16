# Critique a document

A critique is _adversarial_. It tells the team where the document will fail at Gate 1, before a judge finds out. A paraphrase of the document is not a critique. The user asked for the deep version every time.

## 1. Read around it

Read the document whole (SKILL.md §2), then every document it says it revises, replaces or builds on. Most of what a draft gets wrong is in what it quietly changes from the version before it.

Done when: you can say what the document is for (options memo, Gate 1 business statement, technical overview, pack), whom it is written for, and what it changed or dropped from its predecessor.

## 2. Check it

Work through all six. Each one has found real defects before.

1. **Section by section.** For each section: what it claims, what is new, and your verdict. Compare options in a table (what changed, verdict).
2. **Gate 1 coverage.** Make a table with one row per thing the Gate 1 pages require of this document type, plus one row per judging criterion: covered, partly, or missing. Gaps found before: no hypothesis with a kill condition; a success measure that doesn't track the target outcome (time until an elf works alone, `P-11`); no "how we use AI to deliver"; no cost against the €50,000 line.
3. **Evidence.** Every claim the document leans on traces to a finding ID. For each one, the grade in `problems.md` holds it up (never `Withdrawn`, `Conflicting` or `Not accepted`), its limit is carried, and the ID exists and is not absorbed. Words like "approved", "validated" or "confirmed" need a finding or a dated decision in `docs/decisions.md` behind them. Watch for anything that hints at `HAL-43`.
4. **Constraints.** Hold the design against every condition in `constraints.md`. A condition the document applies to one option often goes missing from the option it recommends: a minimum group size, anonymity in a small hall, no individual readiness record, nothing feeding employment decisions, no frozen system touched, data kept in the NPE data centre.
5. **Safety logic.** Trace each gate the design relies on end to end, and look for a path around it. Examples found before: an owner signs the card in English and the AI translation goes to the bench unsigned; "evals" that are unit tests of the gate and never measure the AI; an input with no source once the kiosk is gone (who collects the questions, who digitises a paper near-miss note); a launch that depends on an owner nobody has named yet.
6. **Consistency.** Check the document against its sibling Gate documents and the prototype in `docs/prototype/`. Both Gate documents must describe the same solution. Name anything dropped silently since the previous version (a component, a stakeholder risk) that a judge could ask about.

Done when: all six are covered, and every defect is specific enough that someone could fix it without asking you what you meant.

## 3. Report

In the user's language. Use this structure:

1. **What it is**: purpose, sources, what changed from its predecessor.
2. **Section by section**: verdicts, with the options table.
3. **Gate 1 coverage**: the table.
4. **Risks and contradictions**: numbered, the most serious first, each with the finding ID or line that shows it.
5. **What to change before the team call**: numbered and concrete, each one answering a risk above. Mark these as your proposals, not team decisions.
