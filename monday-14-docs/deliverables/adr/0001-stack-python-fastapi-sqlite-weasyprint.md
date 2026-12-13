---
artifact: adr
version: "2.0"
created: 2026-12-12
updated: 2026-12-12
status: proposed
---

# ADR-0001: Python + FastAPI + server-rendered HTML + SQLite + Playwright/Chromium PDF for the Bench Answers slice

> File name kept from v0.1 (it says "weasyprint") so existing links do not break. The decision below no longer makes WeasyPrint primary.

## Status

**Proposed (v0.2, 2026-12-12). The tech lead's call** — confirm or swap for the alternative below before build starts on Tue 15 Dec 2026, 09:00.

Supersedes v0.1 in four points (critique F-15, F-16, F-32, F-38):
1. **Primary PDF renderer is Playwright/Chromium `page.pdf()`**, not WeasyPrint. FACT (critique run on the pod's Windows dev machine, 2026-12-12): `pip install weasyprint` succeeded but `import weasyprint` failed (missing Pango/GTK libraries); Playwright with installed Chrome produced a 148 × 105 mm PDF natively when the page had a doctype and an explicit `@page { size: 148mm 105mm }`. WeasyPrint stays optional for Linux.
2. **Python version:** pinned on Tuesday's first hour to the interpreter `make doctor` finds on every pod laptop. FACT (same run): the machine's default is Python 3.14.6, and `uv python install 3.12` failed there. Default: 3.14; minimum 3.12; fall back to 3.12 only if a dependency fails on 3.14 in the Sunday spike.
3. **Cut tooling:** no Alembic (SQLAlchemy `create_all` + `make demo-reset`), no FTS5, no mypy gate. Docker only for the demo machine.
4. **CI is `make ci` locally first.** The company GitLab repo is assigned for the two Gate-1 documents and is "not the team's own repo" [S-042: process-prior/deliverables.md]; a runner there is UNKNOWN.

**Date:** 2026-12-12
**Deciders:** Pod tech lead (PENDING); drafted by the architect agent.

## Context

- Two build days (Tue 15 – Wed 16 Dec) and a live demo on Thu 17 Dec [S-004: hackathon-slides-2026-12-10.md, Slide 5]. "A project cannot win if its main user journey doesn't work" [S-004, Slide 7].
- Pod of 2–3 people; language skills `UNKNOWN — needs the 5-minute skills poll, today (Sat 12 Dec)`.
- The product is a hall-office tool: forms, lists, one LLM step, and print-ready PDF as the only elf-facing output (ADR-0005).
- Production must run inside the North Pole data centre, alongside frozen core systems, never inside them [S-002: company.md, §6; E-190 (PIP-20); E-120 (PIP-14)]. Pip wants the host/patch/support split in writing [E-254 (PIP-29)].

## Decision

| Concern | Choice | Why |
|---|---|---|
| Runtime | Python (3.14 default, ≥ 3.12; pinned by `make doctor` on Tue) | Anthropic SDK + Pydantic structured output; scripting-heavy rules and eval |
| Web | FastAPI + Jinja2 (autoescape on; never `|safe` on source or model text); htmx only where a partial refresh saves time | Forms and tables; no SPA chain |
| Session | Starlette signed-cookie session carrying `hall_id` and `role_id` (ADR-0004) | Server-side hall scoping without personal accounts |
| Data | SQLite file, SQLAlchemy 2.0 `create_all`; `PRAGMA journal_mode=WAL; busy_timeout=5000`; one temp DB file per test and eval run | Zero-ops, resettable |
| Schemas | Pydantic v2 shared by API, LLM output and fixtures | One definition of a card line |
| LLM | Anthropic Python SDK, imported only by `llm_gateway` (ADR-0006, ADR-0008) | Single egress |
| PDF | **Playwright for Python + Chromium `page.pdf(prefer_css_page_size=True)`**, doctype, explicit mm `@page` sizes, every non-local request aborted via `page.route` | Runs natively on Windows; same tool as E2E tests |
| Tests | pytest, Hypothesis (validator fuzzing), Playwright E2E, ruff, a secret scan over code and cassettes | One runner |
| Tooling | `make doctor` (Python version, Chromium present, `ANTHROPIC_API_KEY` present or explicitly absent → off mode, Docker optional), `make ci`, `make demo-reset`; `.env.example` committed | One command per check |
| Packaging | Native on laptops; `docker compose up` only for the demo machine (Should) | Docker is not on PATH on the dev machine (FACT, critique run) |

Excluded: microservices, queues, vector DB, front-end framework, any cloud service besides the LLM API.

## Consequences

### Positive
- One process, one file database; the PDF renderer is a dependency the tests already need.
- Model-off mode is a flag in the same process.

### Negative
- Chromium is ~150 MB per machine; `playwright install chromium` or the local Chrome must be present (`make doctor` checks).
- SQLite has one writer; fine for one hall office. Moving to PostgreSQL is the trigger when **more than one hall** shares one instance (aligned with the TSO; v0.1 said both "more than one hall" and "6 halls").
- Without Alembic, schema changes rebuild the demo DB. Acceptable for synthetic data only.

### Neutral
- No integration with LISTA, FORGE, StockKeeper, Compass or ElfHR.

## Alternatives Considered

- **WeasyPrint primary (v0.1).** Rejected on the Windows evidence above. Optional on Linux/CI; if used, a custom `url_fetcher` limited to the static directory.
- **TypeScript (Next.js + Prisma + SQLite + Playwright PDF).** Equally viable [S-062: gate-1-decision-proposal.md, §4.1]. Switch if the skills poll shows TypeScript strength; ADRs 0002–0008 are language-independent.
- **Spreadsheet + mail-merge PDF.** Cannot host a validator, a failure suite or CI [S-004, Slide 7].

## References
- TSO §Technology stack; `deliverables/c4/02-container.md`; ADR-0004, ADR-0005, ADR-0006
