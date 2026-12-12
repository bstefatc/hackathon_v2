# C4 Level 2: Containers, Bench Answers

Status: Draft v0.2, 2026-12-12 (Gate B pending). Stack per ADR-0001 (tech lead's call). One process, one SQLite file. Rendered copy: [`02-container.svg`](02-container.svg).

Drawn as a `flowchart` with C4 labels instead of `C4Container`: the v0.1 C4 render had overlapping edge labels (critique F-28).

```mermaid
flowchart TB
    role["Hall role<br/>[Person]<br/>session: hall + role"]
    lead["Hall lead<br/>[Person]<br/>own hall only"]

    subgraph app["Bench Answers - one process"]
        direction TB
        web["Web UI<br/>[FastAPI + Jinja2]<br/>Questions, Answer and confirm,<br/>Changes and take-down, Hall figure.<br/>Mode badge LIVE / RECORDED / OFF"]
        core["Domain services<br/>[Python, Pydantic]<br/>cards, versions, gaps,<br/>impact preview, commit withdrawal,<br/>take-down, hall figure"]
        pipe["AI pipeline<br/>[Python]<br/>retrieve, select sentences,<br/>keyword conflict floor"]
        val["Safety validator<br/>[pure Python, no network]<br/>R0 normaliser, R1-R9"]
        gw["LLM gateway<br/>[Anthropic SDK]<br/>only egress: scrubber, allowlist,<br/>stop reason, schema, cassettes"]
        pdf["Print renderer<br/>[Playwright + Chromium]<br/>A6 card, Stop Card, take-down list"]
        db[("SQLite<br/>no elf table")]
        cas[("Cassettes<br/>[JSON files]")]
    end

    llm["Claude API<br/>[External]<br/>claude-sonnet-5-5"]

    role --> web
    lead --> web
    web --> core
    core --> pipe
    pipe --> val
    pipe --> gw
    gw --> llm
    gw --> cas
    val --> core
    core --> db
    core --> pdf

    classDef ext fill:#eeeeee,stroke:#888888,color:#333333
    classDef det stroke-dasharray: 5 5
    class llm ext
    class val,pdf det
```

**Offline (not in the request path), same repo:** `fixtures/` + `make demo-reset` (synthetic hall data); `eval/` (held-out run, `eval/report.md`); `tests/` (pytest, Hypothesis, F-suite, Playwright E2E) run by `make ci` in model-off mode.

**Key invariants (enforced by tests)**
1. Only `gateway` imports the Anthropic SDK (import check).
2. Commit withdrawal, take-down and print never call `gateway` (test with a gateway stub that raises). Impact *preview* may.
3. The schema matches an approved snapshot of tables and columns; no person table (snapshot test).
4. Nothing reaches `pdf` that has not passed the validator and been confirmed under a session role (contract test).
5. Every query is scoped by the session's hall; another hall's ID returns 403.
