# C4 Level 3: AI pipeline components + main-journey sequence

Status: Draft v0.2, 2026-12-12 (Gate B pending). Decisions: ADR-0002 (extractive lines), ADR-0003 (validator R0–R9), ADR-0006 (gateway, preview vs commit), ADR-0007 (scrubber), ADR-0008 (models). Rendered copies: [`03-component-ai-pipeline.svg`](03-component-ai-pipeline.svg), [`03-sequence.svg`](03-sequence.svg).

## Component flow

Dashed boxes are deterministic code. The only model call in the Must scope is T3 [Sonnet]. **Every path ends at the validator, and the printed text is always the veteran's sentence.** The question category comes from a human, never from the model.

```mermaid
flowchart TB
    Q["Question + station + spot"] --> CAT["Category - set by a human, stored with category_source = human"]
    Q --> N["R0 normaliser - NFKC, strip Cf, confusables, casefold"]
    N --> R["Retriever - SQL + keyword match on station, spot, part terms"]
    R --> S["PII scrubber + allowlist - pre-network, fail-closed"]
    S -- "hit" --> OFF["Model-off substitute"]
    S -- "clean" --> D["T3 select sentences [Sonnet] JSON: doc id, sentence ids, proposed class"]
    D --> SV["Schema + stop_reason check"]
    SV -- "invalid, timeout, refusal, max_tokens" --> OFF
    OFF --> VB["Verbatim mode - role clicks veteran sentences"]
    SV --> L["Line text = stored veteran sentences, model text ignored"]
    VB --> L
    R --> KF["Keyword conflict floor - Hollow pages and slides sharing terms"]
    L --> V
    CAT --> V
    V["SAFETY VALIDATOR - default-deny, see ADR-0003 rule table"]
    V -- "R1 or R6" --> G["Gap - card prints ask the duty setup lead"]
    V -- "paper or ask_person, with rule trace" --> H["Confirmation by the session role at the station"]
    KF --> H
    H --> P["Confirmed card_version - PDF renderer"]

    classDef det stroke-dasharray: 5 5
    class N,R,S,SV,L,KF,V,VB,G,OFF,CAT det
```

**Change path (preview may call a model; commit never does).** A change is entered for station X (scope: whole station by default, or selected spots). *Preview:* a deterministic floor selects every card and sheet line at X plus every line tagged with a revision token the change names; T5 [Sonnet] may add matches elsewhere (Should, additive only). *Commit:* the role confirms the list; the selected versions are withdrawn, one take-down item per physical spot is created, and the alert stays open until every spot is ticked (F8). The replacement card can be previewed but not confirmed until the old version's take-downs are closed.

## Main-journey sequence (demo, synthetic data)

```mermaid
sequenceDiagram
    autonumber
    actor Vet as Setup veteran
    actor Role as Hall role
    participant UI as Web UI
    participant Core as Domain services
    participant AI as AI pipeline
    participant GW as LLM gateway
    participant LLM as Claude API
    participant Val as Safety validator
    participant PDF as Print renderer

    Role->>UI: Pick role, Electronics (signed session)
    UI->>Core: list questions for session hall
    Core->>Val: rules over questions, human-set categories
    Val-->>UI: paper-candidate or ask a person, with rule trace
    Vet->>Role: Spoken answer, where rev-C rejects go
    Role->>UI: Paste transcript fixture
    UI->>Core: save source_document version 1
    Core->>AI: select sentences for the question
    AI->>GW: T3 request
    GW->>LLM: scrubbed prompt, claude-sonnet-5-5
    LLM-->>GW: sentence ids and proposed class
    GW-->>AI: schema-checked JSON
    AI->>Val: lines built from stored sentences
    Val-->>UI: paper, trace R3-qualifier, slide conflict listed
    Role->>UI: Next question, iron temperature for rev-C
    UI-->>Role: ask a person, trace R2 and R3-meaning
    Role->>UI: Confirm card at the station
    UI->>Core: confirm card_version, session role, ISO week
    Core->>PDF: render A6 card and Stop Card
    PDF-->>Role: PDFs to print and laminate
    Note over Role,Core: Change reported, rev-D moves the tray layout at E-12
    Role->>UI: Enter change for station E-12
    UI->>Core: impact preview
    Core-->>UI: deterministic floor list
    Role->>UI: Commit withdrawal
    UI->>Core: commit, no gateway call
    Core-->>UI: take-down list with 2 spots, alert open
    Role->>UI: Tick spot 1, tick spot 2, met H1 rule yes
    UI->>Core: close take-downs
    Core-->>UI: alert closed, replacement may be confirmed
```

In model-off mode, steps 9–12 are replaced by verbatim mode (the role clicks the sentences). Everything else is identical. With the T5 Should item built, the impact preview also calls the gateway; the commit still does not.
