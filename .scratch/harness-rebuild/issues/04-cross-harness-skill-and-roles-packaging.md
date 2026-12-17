# Cross-harness skill structure, roles packaging, and script decoupling

Type: grilling
Status: open
Blocked by: 01, 03

## Question

Design the cross-harness layout of `.agents/skills/entry/` and clean up Claude-only assumptions:

1. Exact folder structure of `.agents/skills/entry/` (`SKILL.md`, `constitution.md`, `roles/{spec,planner,builder,builder-escalation,reviewer,docs}.md`, and how working skills `design-handoff`, `systematic-debugging`, `pr-test-analyzer`, `documentation`, `subagent-driven-development` are referenced or bundled) plus the minimal `.agents/skills/archive/` skill.
2. Vendor-agnostic subagent dispatch wording (works in Claude Code, Antigravity/T3 Code, Codex, Cursor, plus sequential fallback if a harness has no subagents) and abstract model tiers (`fast` / `standard` / `strong`).
3. Fate of `.claude/commands/entry.md` (thin alias vs removed) and `.claude/agents/*.md` (untouched legacy vs thin wrappers), plus fixing `.claude/settings.json` (removing hardcoded `/Users/bohdamyr/...`).
4. Decoupling `harness/preflight.py` (optional `claude` CLI check) and `harness/budget.py` (reading role tiers from `.agents/skills/entry/roles/` instead of only `.claude/agents/`).
