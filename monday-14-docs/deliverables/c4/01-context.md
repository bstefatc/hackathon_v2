# C4 Level 1: System context, Bench Answers

Status: Draft v0.2, 2026-12-12 (Gate B pending). In sync with `deliverables/02-technical-solution-overview.md` v0.2. Rendered copy: [`01-context.svg`](01-context.svg).

**Reading notes**
- Drawn as a Mermaid `flowchart` with C4 labels (`[Person]`, `[Software System]`) instead of `C4Context`, because the C4 renderer overlapped labels and crossed boxes (critique F-28).
- The elf never touches the software; elves see only printed cards and sheets (ADR-0005).
- **No NPE core system is connected** (LISTA, FORGE, StockKeeper, Compass, ElfHR) [S-002: company.md, §5, §6].
- The external LLM is used **only with synthetic fixtures** in the hackathon; for NPE production it is gated on the DPO's written review (ADR-0007).

```mermaid
flowchart LR
    vet["Setup veteran<br/>[Person]<br/>Answers recurring questions<br/>in own words at the station"]
    role["Station-experienced hall role<br/>[Person]<br/>Captures, confirms, prints,<br/>withdraws, ticks take-downs"]
    lead["Hall lead / Workshops<br/>[Person]<br/>Own-hall figure per intake"]
    elf["First-weeks elf<br/>[Person]<br/>Reads paper only"]

    subgraph sys["Bench Answers - hall-office web app"]
        app["Bench Answers<br/>[Software System]<br/>Questions, extractive AI selection,<br/>deterministic safety rules, confirmation,<br/>PDF, withdrawal and take-down"]
    end

    llm["Anthropic Claude API<br/>[External system]<br/>Synthetic data only"]
    printer["Printer and laminator<br/>[Manual step]"]
    roster["Hall roster<br/>[External, not read by the app]"]
    core["NPE core systems<br/>[NOT integrated]<br/>LISTA, FORGE, StockKeeper,<br/>Compass, ElfHR"]

    vet -- "spoken answer" --> role
    role -- "browser, hall office" --> app
    lead -- "own hall" --> app
    app -- "scrubbed, allowlisted" --> llm
    app -- "PDF" --> printer
    printer -- "card at the exact spot" --> elf
    role -. "looks up duty holder" .-> roster
    app ~~~ core

    classDef ext fill:#eeeeee,stroke:#888888,color:#333333
    classDef off fill:#ffffff,stroke:#bbbbbb,color:#999999,stroke-dasharray: 4 4
    class llm,printer,roster ext
    class core off
```

**Data that crosses the system boundary**

| Flow | Content | Personal data? |
|---|---|---|
| Role to app | Question text, veteran transcript (synthetic in demo), confirmations by **role** | No person identifiers stored; pseudonymous by role where a role is one person (ADR-0004) |
| App to LLM | Allowlisted synthetic documents after the PII scrubber | Blocked pre-network if detected (F5) |
| App to printer | Card, Stop Card, take-down list PDFs | None |
| App to hall lead | One figure per intake, suppressed below `MIN_GROUP_SIZE` (UNKNOWN, Council sets) | None at elf level |
