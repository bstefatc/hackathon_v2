# 08: Root harness facade, repo documentation alignment, and broken-link closure

**What to build:** Publish the concise (~2-minute read), jury- and teammate-facing 7-section root harness architectural facade populated with live verified baseline and control-run metrics (zero legacy v1/v2 clutter and no duplicated prompt rules), close all five broken cross-repo references (including updating stale toolchain versions in the app README), minimally refresh the root README to show the full end-to-end pipeline, and add targeted pointer rows to the repo working guide.

**Blocked by:** 07: Isolated proof-of-life control run (US-10.6) across /entry and /qa

**Status:** resolved

- [x] Root harness facade document contains the 7 required sections (preserving `## Prerequisites` and `## Budget` headings): Overview & 3-Layer Separation, Architecture & Workflow (Mermaid diagram + compact roles/gates table), `Prerequisites`, Commands & Quick Reference, Artifacts & Guardrails, `Budget`, and Verified Metrics (live intact-app baseline + real `control-run/us-10-6` metrics and branch/commit reference, with zero legacy Run 1/Run 2 metrics).
- [x] All five broken cross-repo references to the harness facade resolve cleanly (app README with toolchain versions updated to Python 3.12 and Node 20+, bundled documentation reference guide, budget reporter docstring, and engine constitution immutability rule).
- [x] Root README is minimally updated (~50–60 lines) to reflect current state and present the full pipeline (`stakeholder-interview -> requirements -> stories -> /entry -> /qa -> app`) with direct links while preserving all existing Gate 1, knowledge-base, and prototype links.
- [x] Repo working guide adds ~4 concise pointer rows to the harness facade, project conventions, user stories, and application without duplicating operational harness rules.
- [x] All markdown links, heading anchors, and skill symlinks across the touched documentation resolve cleanly, and the harness CLI contract suite + live baseline check remain green.

## Comments

Resolved on 17 December 2026 by an AI agent (Claude Code). Evidence, in the order of the criteria:

1. `HARNESS.md`: 7 `##` sections, with `## Prerequisites` and `## Budget`. The Mermaid diagram was rendered. The baseline was measured on this branch: 349 pytest, 219 Vitest, 248 QA, 94 harness tests. The control-run figures come from ticket 07.
2. The five references, all pointing at the existing file and headings: `app/README.md` (Troubleshooting), `.agents/skills/entry/references/documentation.md` lines 8 and 33, `harness/budget.py` line 13, `.agents/skills/entry/constitution.md` line 22. `app/README.md` says Python 3.12 and Node 20+.
3. `README.md`: 47 lines, with the pipeline section. Every earlier link is kept.
4. `AGENTS.md`: 4 rows in "Where things are" and 1 in "Read this first, by task".
5. 74 relative links and anchors in the touched and referring documents resolve, and no symlink in `.claude/skills/` is broken. `preflight.py`, `verify.py`, `npm run test:qa:local` and the contract suite all exited 0.

Left as it was: the `docs/prototype/` row of `AGENTS.md` still names "priority 1 business requirements", which were removed on 16 December 2026, before this rebuild.
