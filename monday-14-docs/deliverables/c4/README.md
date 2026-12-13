# C4 diagrams

Mermaid diagrams in `.md` files, with rendered SVG copies beside them so a different Mermaid version in GitLab cannot break the view. Keep levels 1–2 in sync with the Technical Solution Overview.

| File | Level | Content |
|---|---|---|
| [01-context.md](01-context.md) ([svg](01-context.svg)) | 1, System context | Elf (paper only), veteran, hall role, hall lead; Claude API (synthetic only); printer; NPE core systems **not integrated** |
| [02-container.md](02-container.md) ([svg](02-container.svg)) | 2, Containers | One process: Web UI, domain services, AI pipeline, safety validator, LLM gateway, Playwright print renderer, SQLite, cassettes |
| [03-component-ai-pipeline.md](03-component-ai-pipeline.md) ([svg](03-component-ai-pipeline.svg), [sequence svg](03-sequence.svg)) | 3, Components + sequence | Human-set category + normaliser → retrieve → scrub → T3 sentence selection → validator → confirmation; preview/commit change path; main-journey sequence |

Status: Draft v0.2, 2026-12-12, aligned with `deliverables/02-technical-solution-overview.md` v0.2 and ADR-0001..0008 v0.2. Levels 1 and 2 are drawn as `flowchart` with C4 labels (the `C4Context`/`C4Container` renders overlapped; critique F-28).

**Validation:** every Mermaid block (5) was parsed with mermaid 12.4.1 (`mermaid.parse`) and rendered with `@mermaid-js/mermaid-cli` using local Chrome on 2026-12-12; the SVGs in this folder are those renders. GitLab bundles its own Mermaid version, which was not tested; the SVGs are the fallback.
