# Architecture Decision Records

One file per decision: `NNNN-title.md` (Nygard format: Status, Context, Decision, Consequences, Alternatives, References). Use the `develop-adr` skill. All ADRs below are **Proposed** (v0.2, 2026-12-12) until the Gate B approver signs the Technical Solution Overview. Each v0.2 ADR states in its Status section which v0.1 text it supersedes and why (see `discovery/revision-log-technical-solution-overview.md`).

| ADR | Title | Status | v0.2 change | Human owner of the call |
|---|---|---|---|---|
| [0001](0001-stack-python-fastapi-sqlite-weasyprint.md) | Python + FastAPI + SQLite + **Playwright/Chromium PDF** (alt: TypeScript/Next.js). File name kept for links | Proposed | PDF renderer switched from WeasyPrint; Python pinned by `make doctor`; Alembic/FTS5/mypy cut; `make ci` first | Pod tech lead (after skills poll) |
| [0002](0002-grounded-drafting-quoted-spans-no-fine-tuning.md) | Extractive card lines from the veteran's sentences; retrieval, not fine-tuning | Proposed | Printed text = veteran sentence; edits delete only; paraphrase Could behind a containment gate | Tech lead |
| [0003](0003-deterministic-safety-validator-after-model.md) | Deterministic validator after the model; default-deny; rule spec R0–R9 | Proposed | R3 split, `REVISION_POLICY` A/B (D2); human-set category; normaliser; language gate; spec appendix | Tech lead + safety-rule approver (`<NAME>`) |
| [0004](0004-roles-only-data-model-hall-aggregates.md) | Roles-only data model, no elf table; one hall figure per intake | Proposed | `intake_tally`; `met_h1_rule` aggregate only; session binding; schema snapshot test; E-124 proviso | Tech lead (group size: Works Council, UNKNOWN) |
| [0005](0005-paper-pdf-primary-output-no-elf-screens.md) | Paper (PDF) is the only elf-facing output | Proposed | Static human-authored safety block; sheet Should, side 2 Could; spot-check checklist Could | Tech lead / UX |
| [0006](0006-model-off-mode-and-llm-gateway.md) | Model-off mode and one LLM gateway (live / recorded / off) | Proposed | Preview vs commit; live-failure replay labelled; disclosure protocol; T2 removed | Tech lead |
| [0007](0007-synthetic-data-demo-external-llm-boundary.md) | Synthetic-data-only demo; production gated on DPO review | Proposed | No model PII screen; held-out-name tests; fail-closed payload gate; LLM access UNKNOWN | Tech lead (production: Helga Vinter, DPO) |
| [0008](0008-model-tiering-per-ai-task.md) | Model per task: Sonnet 5.5 for T3 (Must); Haiku 5.5 for T1 (Should); Opus 5.5 offline only | Proposed | 5.5-model settings corrected; T1 batched and cached; price source cited | Tech lead |
