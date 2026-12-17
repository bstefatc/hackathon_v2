# 08: Root harness facade, repo documentation alignment, and broken-link closure

**What to build:** Publish the concise (~2-minute read), jury- and teammate-facing 7-section root harness architectural facade populated with live verified baseline and control-run metrics (zero legacy v1/v2 clutter and no duplicated prompt rules), close all five broken cross-repo references (including updating stale toolchain versions in the app README), minimally refresh the root README to show the full end-to-end pipeline, and add targeted pointer rows to the repo working guide.

**Blocked by:** 07: Isolated proof-of-life control run (US-10.6) across /entry and /qa

**Status:** ready-for-agent

- [ ] Root harness facade document contains the 7 required sections (preserving `## Prerequisites` and `## Budget` headings): Overview & 3-Layer Separation, Architecture & Workflow (Mermaid diagram + compact roles/gates table), `Prerequisites`, Commands & Quick Reference, Artifacts & Guardrails, `Budget`, and Verified Metrics (live intact-app baseline + real `control-run/us-10-6` metrics and branch/commit reference, with zero legacy Run 1/Run 2 metrics).
- [ ] All five broken cross-repo references to the harness facade resolve cleanly (app README with toolchain versions updated to Python 3.12 and Node 20+, bundled documentation reference guide, budget reporter docstring, and engine constitution immutability rule).
- [ ] Root README is minimally updated (~50–60 lines) to reflect current state and present the full pipeline (`stakeholder-interview -> requirements -> stories -> /entry -> /qa -> app`) with direct links while preserving all existing Gate 1, knowledge-base, and prototype links.
- [ ] Repo working guide adds ~4 concise pointer rows to the harness facade, project conventions, user stories, and application without duplicating operational harness rules.
- [ ] All markdown links, heading anchors, and skill symlinks across the touched documentation resolve cleanly, and the harness CLI contract suite + live baseline check remain green.
