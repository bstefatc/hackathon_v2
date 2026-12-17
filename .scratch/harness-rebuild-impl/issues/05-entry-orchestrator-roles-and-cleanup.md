# 05: Cross-harness /entry orchestrator, six vendor-agnostic roles, and legacy entry/output cleanup

**What to build:** Deliver the complete cross-harness, story-driven `/entry` skill and six vendor-agnostic role definitions, symlink it cleanly into Claude skills, and complete the switchover by removing legacy Claude entry wrappers, duplicate internal skills, the legacy root prompt, hardcoded personal settings paths, and the 14 legacy Run 1/Change 1 output files while keeping the existing Station Cards application completely untouched.

**Blocked by:** 02: Story-driven phase gates, preflight decoupling, and tier-aware budget reporting; 04: Domain-agnostic engine constitution, NPE project conventions, bundled references, and /archive skill

**Status:** resolved

- [x] The canonical `/entry` skill (`disable-model-invocation: true`, symlinked into Claude skills) implements the flagless, strictly non-destructive contract: `/entry <targets...>` (combined pipeline with sequential per-slice builder execution), `/entry <phase> [targets...]` (targets allowed on `spec` only), bare `/entry` fails fast with usage help, automatic preflight (no standalone init), and strict 2-state readiness (`READY` and `READY, caveat` proceed with caveat note; any `NOT READY` story or epic child fails fast with blockers and no `--force`).
- [x] All six vendor-agnostic role prompts (`spec`, `planner`, `builder`, `builder-escalation`, `reviewer`, `docs`) declare abstract YAML frontmatter tiers (`fast`, `standard`, `strong`), explicit read-first file lists, capability-based synchronous subagent dispatch, and sequential inline fallback (re-reading files fresh, running every gate/verification script, and tagging inline steps in the log), with zero duplicated feature-specific business rules or vendor tool names.
- [x] The orchestrator and roles implement the 3-mode optional prototype contract (no prototype, fresh bootstrap, incremental brownfield with touched-screen-only checks and missing-screenshot `Medium` findings only when dev Playwright ran) and drop the Gate 1 pack from harness inputs.
- [x] Multi-run output lifecycle resets per-run working artifacts only on a new target run (preserving them on single-phase continuations and never clearing the standalone QA report) while accumulating only the 7-column traceability ledger, ADR-level `Active`/`Superseded` decisions log (strict capture bar, write access restricted to `spec`/`planner`/orchestrator, never builders), and optional extracted tokens.
- [x] Full `/entry` runs autonomously by default and pauses for explicit human confirmation whenever `spec` proposes marking any requested target story as `Status: skipped`.
- [x] Legacy entry artifacts are cleanly removed: root legacy prompt file, legacy Claude `/entry` command wrapper (preventing slash-command collision), six legacy Claude entry agents, five duplicated Claude internal skills, hardcoded personal directory path in Claude settings (preserving allow/deny rules), and all 14 legacy Run 1/Change 1 output files — while keeping the existing application 100% intact.
- [x] Preflight, verification, and budget tier lookup against the new canonical role files all pass cleanly after cleanup.

## Comments

Left for other tickets, found while removing the legacy files:

- Ticket 06: `.claude/agents/test-designer.md:11` and `.claude/agents/playwright-generator.md:11` still tell the agent to read `entry.prompt.md`; `.claude/QA-WORKFLOW.md:5`, `:28` and `:54` describe the old layout.
- Ticket 07: every epic E1 to E11 holds at least one `NOT READY` story, so `/entry E<n>` stops and lists the ready IDs. Run it with story IDs. `output/log.md` now carries `Base tree:` and `Review tree:`, git tree hashes the reviewer diffs.
- Ticket 08: `HARNESS.md` is cited by the constitution and `references/documentation.md` and does not exist yet.
- `app/MAP.md:4` names `output/DECISIONS.md`, and `app/` comments cite old `D-<n>`. That log is in Git at `175aea9:output/DECISIONS.md`; new decisions are numbered above the highest ID cited in `app/`.
- Open question for the team: a `READY` story can depend on a `NOT READY` one (US-8.4 on US-10.5, for example). The planner then builds only the part the target needs and records a decision. Nothing says whether the run should stop instead.
