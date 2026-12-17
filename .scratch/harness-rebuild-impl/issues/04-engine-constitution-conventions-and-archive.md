# 04: Domain-agnostic engine constitution, NPE project conventions, bundled references, and /archive skill

**What to build:** Establish the three-layer architecture and safe workspace-reset boundary cleanly alongside the existing setup before switching over `/entry`. Author the strictly domain-agnostic engine constitution, create the concise optional NPE project conventions document (with all duplicated feature-level business rules purged), bundle the five internal harness reference guides inside the entry skill with consolidated attribution and license notices, package the symlinked user-invoked `/archive` skill with explicit human confirmation before moving workspace directories, and add archive snapshots to gitignore.

**Blocked by:** None (can start immediately)

**Status:** resolved

- [x] The engine constitution contains strictly domain-agnostic harness rules (3-layer input model, phase/gate lifecycle, vocabulary, precedence hierarchy, severity definitions, codebase map handoff, ID tagging via the shared matcher, and subagent dispatch/status-line protocol) with zero NPE domain terms or feature-specific business rules.
- [x] The NPE project conventions document (<= ~150 lines, without duplicating full dependency manifests) covers all five project blocks: stack & version pinning, run contract & smoke endpoints, cross-cutting engineering & NPE invariants (including role-picker Bearer session without passwords, Works Council privacy guardrail forbidding individual elf tracking or ranking, API error envelope, UTC + injectable clock, serialized SQLite writes, simulated translation, browser print CSS, offline deterministic seed), project out-of-scope rules, and input caveats plus the `Demo roles` app-README requirement.
- [x] Zero duplicated feature-specific business rules (such as card status transitions, STOP-card printing rules, guide question states, near-miss regexes, or bell recomputation) remain in the constitution or project conventions.
- [x] All five internal harness working guides (`dispatch`, `design-handoff`, `systematic-debugging`, `pr-test-analyzer`, `documentation`) are bundled as plain disclosed reference documents inside the canonical entry skill, stripped of vendor-specific tool/path coupling, with consolidated upstream attribution and MIT/Apache-2.0 license notices.
- [x] The canonical `/archive` skill is user-invoked only (`disable-model-invocation: true`), symlinked into Claude skills, inspects whether application/output directories exist, displays the timestamped archive destination, and requires explicit user confirmation before executing the archive utility.
- [x] The archive snapshots directory (`runs/`) is added to `.gitignore` while run outputs remain tracked in git.

## Comments

**Agent, 17 December 2026.** Notes for ticket 05:

- `references/dispatch.md` is the one home of the tier table, the inline fallback, the retry limits and the pause on a skipped target. `SKILL.md` can point to it.
- The `deliver` gate reads the last `output/test-report.md`, so `SKILL.md` has to run `verify.py --ids <every target not skipped>` after the last build or review fix. A blocked target leaves that gate red; `dispatch.md` says to log it and close.
- The constitution tells roles to leave changes uncommitted, because the reviewer audits existing tests from `git diff`.
- `HARNESS.md` is referenced in the constitution and `references/documentation.md` until ticket 08 creates it.
- "Notifications outside the app" from the old prompt is not in the conventions: `FR-POS-12` asks for a message to each placed elf and is open under `DQ-16`.
