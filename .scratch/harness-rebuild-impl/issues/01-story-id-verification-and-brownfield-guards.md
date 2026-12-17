# 01: Story-ID verification runner, brownfield guards, and CLI contract tests

**What to build:** Make the deterministic verification runner, pytest requirement-tag plugin, and design-token extractor/checker work cleanly on story-driven brownfield repositories without false failures. Standardize new dev-test tagging and `--ids` verification on Story IDs (`US-X.Y`) while accepting functional (`FR-*`) and non-functional (`NFR-*`) requirement IDs through one shared matcher and numeric sorter. Keep all ~510 legacy `R1-*`/`SG-*` dev tests running as mandatory regression without retagging, filter legacy markers out of active test-report tables into a single collapsed count, keep dev verification strictly separate from the standalone QA Playwright suite, gracefully skip unconfigured brownfield optional tools and missing prototypes/brownfield themes, make role-picker smoke checks conditional, and verify both via automated CLI contract tests and a live baseline run against the untouched Station Cards application.

**Blocked by:** None (can start immediately)

**Status:** resolved

- [x] One shared ID matcher and numeric sorter supports Story IDs (`US-X.Y` sorted by epic and story), functional requirement IDs (`FR-*`), and non-functional requirement IDs (`NFR-*`) without crashing on dotted story numbers.
- [x] The pytest requirement plugin filters marker arguments through the shared ID matcher so legacy `R1-*`/`SG-*` markers never leak into active test-report tables, while every legacy backend and frontend dev test still executes and fails the run if broken.
- [x] The verification test report lists coverage only for active IDs (requested `--ids`, matched tagged test IDs, and active working-spec headings), removes full baseline-requirements scanning, and collapses legacy/untagged passing tests into a single summary count.
- [x] The verification runner never executes the standalone QA Playwright suite; unconfigured brownfield tools (backend linter when undeclared, frontend lint script when absent, dev Playwright when unconfigured) report cleanly as `skipped` with an explanatory note instead of failing.
- [x] Dependency-pinning checks verify lockfile presence and pinned versions without hardcoding a single Python patch string or requiring Playwright in the frontend package.
- [x] Smoke verification keeps the health endpoint mandatory and treats role-picker and session endpoints as conditional (verified when roles return `200`, skipped cleanly on `404`).
- [x] Design-token extraction and checking exit `0` with `skipped` when no prototype is present or when running in brownfield mode against an existing application that has not adopted extracted prototype tokens; fresh bootstraps with a prototype continue to extract and enforce tokens verbatim.
- [x] An automated stdlib `unittest` CLI contract suite covers the external CLI behavior (exit codes, stdout status lines, generated reports, brownfield skips, ID sorting, and plugin filtering) using isolated temporary fixtures without mocking internals.
- [x] Running the updated verification runner directly against the untouched Station Cards application exits green with zero regressions across the 510 legacy dev tests.

## Comments

17 December 2026, implementing agent: the live run counted 568 legacy dev tests (349 pytest + 219 Vitest), all passing, not the 510 this ticket names: that figure came from Run 1. On a machine with Node 26 the Vitest suite needs `NODE_OPTIONS=--no-experimental-webstorage`; without it 217 tests fail on Node's own `localStorage`, before and after this change. Contract suite: `python3 -m unittest discover -s harness/tests`.
