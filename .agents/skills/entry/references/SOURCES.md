# Sources and licenses

The five guides in this folder are modified copies of third-party work. Each was adapted once for
an earlier version of this harness, and again on 17 December 2026, when the five separate skills
became plain reference files. The commits, copyright line and licenses below are carried
over from the notices those skills shipped with; the upstream repositories were not checked again.

| File | Upstream | Commit | License |
| --- | --- | --- | --- |
| [dispatch.md](dispatch.md) | [obra/superpowers](https://github.com/obra/superpowers), `skills/subagent-driven-development/SKILL.md` | `8ca22dba9a94f28898bbce59f2537ff4d87c747d` | MIT |
| [systematic-debugging.md](systematic-debugging.md) | [obra/superpowers](https://github.com/obra/superpowers), `skills/systematic-debugging/SKILL.md` | `8ca22dba9a94f28898bbce59f2537ff4d87c747d` | MIT |
| [design-handoff.md](design-handoff.md) | [anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins), `design/skills/design-handoff/SKILL.md` | `da38ec1ee89d41e5380e652a97382695003396e7` | Apache-2.0 |
| [documentation.md](documentation.md) | [anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins), `engineering/skills/documentation/SKILL.md` | `da38ec1ee89d41e5380e652a97382695003396e7` | Apache-2.0 |
| [pr-test-analyzer.md](pr-test-analyzer.md) | [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official), `plugins/pr-review-toolkit/agents/pr-test-analyzer.md` | `ce721c1f1d5da2c281588818e072ae01a05d2e73` | Apache-2.0 |

The root LICENSE of `knowledge-work-plugins` has stray text after the license terms, so the
standard Apache-2.0 text is included here. No upstream NOTICE file was shipped with the skills.

## What was modified

All five lost their skill front matter, their assistant-specific tool names and paths, and every rule
about one product. Otherwise:

**dispatch.md**
- Kept: a fresh subagent per unit of work, briefed from files; rulings instead of stalls; a ledger
  that survives compaction; one plan scan; the DONE / DONE_WITH_CONCERNS / BLOCKED contract; no
  unchanged retries; a fresh, stronger agent for the second fix; one fix dispatch for all findings; no
  pre-judging of the reviewer; every ruling reported; the rationalizations table.
- Changed: model tiers, inline fallback and bounded decisions added; two fix attempts instead of
  five rounds.
- Removed: worktrees, commits, SHAs and helper scripts; per-task reviewer seats; the prompt
  templates; `NEEDS_CONTEXT`; finishing a branch.

**systematic-debugging.md**
- Kept: no fix without a root cause; the four phases; one hypothesis and one change at a time; a failing
  test before the fix; the three-strikes stop; waiting on a condition; the red flags.
- Changed: recent changes come from the brief; after three strikes the agent reports `BLOCKED` with
  its evidence; a section on concurrency added.
- Removed: the shell instrumentation example; the section on a human partner's signals; the
  supporting technique files and pressure tests.

**design-handoff.md**
- Kept: the four principles; the per-screen sections (layout, tokens, components, states,
  responsive, edge cases, accessibility).
- Changed: the output is `output/spec/ux.md` in a fixed skeleton; the input is the app, the stories
  and an optional HTML prototype instead of a design tool; a form for runs without screens added.
- Removed: command usage, connector sections, tips, the animation table, rationale prose.

**documentation.md**
- Kept: the five principles; the README, API and architecture contents.
- Changed: six fixed README sections; the traceability ledger and run report added.
- Removed: runbook and onboarding types, the contributing guide, rate limits, pagination and SDK
  examples.

**pr-test-analyzer.md**
- Kept: behavioural rather than line coverage; the list of gaps; test quality checks; saying what a
  missing test must verify; leaving out trivial code and gaps another test covers.
- Changed: it reviews a run's targets and touched files instead of a pull request; severity
  replaces the 1 to 10 rating; "would it still pass with the rule removed?" and the audit of changed
  existing tests added.
- Removed: pull request scenarios, the free-form output format, suggested test code.

## MIT License (dispatch.md, systematic-debugging.md)

Copyright (c) 2025 Jesse Vincent

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

## Apache License 2.0 (design-handoff.md, documentation.md, pr-test-analyzer.md)

Licensed under the Apache License, Version 2.0. The full text is in
[LICENSE-Apache-2.0.txt](LICENSE-Apache-2.0.txt). The copies here are modified, as listed above. The
upstream license files carried the template's copyright line unfilled, so they name no copyright
owner.
