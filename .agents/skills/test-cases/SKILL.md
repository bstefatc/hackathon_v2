---
name: test-cases
description: Design or update a lean, risk-based test case catalog from requirements, acceptance criteria, tickets, designs, API contracts, code or diffs. Use for test design, manual cases, coverage gaps and automation candidates, not for writing test code.
argument-hint: "[feature | ticket | paths | diff] [scope / output preferences]"
---

# Test cases

The request is the text after the skill's name, or the invoking agent's brief, or the current conversation. No fixed input format or prior workflow is required.

1. Resolve the requested scope and read project instructions, supplied sources (inline text, screenshots, files or links you can access), relevant code/contracts, and existing tests if accessible. Prefer targeted searches and `MAP.md` over broad scans. If no scope is supplied, use the current task/diff or ask for one; never silently audit the whole repo.
2. Separate required behaviour, observed implementation and assumptions. Requirements/decisions are the oracle; code reveals branches and gaps, not automatically correct behaviour. In code-only mode, label implementation-derived expectations as such. Record conflicts/questions instead of inventing rules.
3. Read [test design techniques](references/test-design.md). Model conditions, equivalence classes, boundaries, decisions, state transitions and risks as applicable. Include meaningful success, failure and permission paths. Pick the smallest set that distinguishes failures; merge equivalent variants or parameterize them. Do not generate a fixed quota.
4. Read the assertions of the existing tests at every layer, not their names alone: backend and frontend unit and component tests (here pytest in `app/backend/tests/` and Vitest in `app/frontend/src/`) before browser and API suites (here `app/tests/`). Mark covered cases with that evidence; a risk that a reliable lower-layer test already proves is `covered`, not a candidate. Choose `unit`, `integration`, `api`, `ui` or `manual` based on the risk; API/UI are candidates, not mandatory copies of every case.
5. Produce the catalog using [case format](references/case-format.md). Prioritize P0/P1; add P2 only for a distinct, justified risk. Each proposed case needs a grounded oracle, concrete data, action and observable expected result. If evidence is insufficient, list a question or blocked case, not an invented test.

Output: honor the requested destination/format. Without one, return the catalog in chat; write a file only when the request or the brief asks for it. Edit no app or test code. Summarize new, covered, manual, blocked and deferred cases; counts describe coverage, not execution.
