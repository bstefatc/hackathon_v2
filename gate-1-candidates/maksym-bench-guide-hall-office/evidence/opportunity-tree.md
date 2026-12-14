> **Status.** Proposed by Maksym Dragomirov on 14 December 2026, drafted with AI agents (Claude Opus 5.5 and GPT-6.3 Astra). Builds on Oleg Kuts's [Bench Guide v3.2](../../oleg-bench-guide-v3-1/README.md). Not reviewed by the team. Not a team decision.

**FACT** · Opportunity Solution Tree for the Bench Guide v3.2 prototype, 14 December 2026. Sources: [evidence register](evidence-map.md), [assumptions](assumptions.md).

# Opportunity Solution Tree · Bench Guide v3.2

**AI INTERPRETATION** · Outcome, opportunities and solutions as this prototype reads the proposal (S-301, S-302). The solutions are Oleg's. The opportunities are grounded in findings. Each prototype feature maps to one node.

```mermaid
flowchart TD
    O["Outcome: no elf follows a wrong or stale card in Electronics<br/>(S2 verified-edition coverage)"]
    O --> OP1["OP-1 Nobody can tell a current card from a stale one<br/>E-302, E-318"]
    O --> OP2["OP-2 Cards are 'fixed' by people who never ran the station<br/>E-303"]
    O --> OP3["OP-3 A wrong card stays up because pulling and replacing is unowned<br/>E-304, E-305, E-306, E-309"]
    O --> OP4["OP-4 Safety stations have no rule for 'nobody can check it now'<br/>E-307, E-308"]
    O --> OP5["OP-5 Wiki text is mostly placeholders and conflicting copies<br/>E-313"]
    O --> OP6["OP-6 Returners and late starters meet a changed hall unprepared<br/>E-315, SAG-15"]
    O --> OP7["OP-7 Station know-how leaves with retiring technicians<br/>E-316"]
    OP1 --> S1["S-1 Printed card with large revision code, verified date and verifier role"]
    OP2 --> S2["S-2 Verify by running the station before a revision goes live"]
    OP3 --> S3["S-3 Withdraw and replace: free hook takes the new revision; spares logged as unrecovered"]
    OP3 --> S4["S-4 Handover check against the change strip"]
    OP4 --> S5["S-5 Stop Card and print block for unclassified or unverified safety stations"]
    OP5 --> S6["S-6 Read-only Hollow link with rule-based labels"]
    OP6 --> S7["S-7 First-hour walk and hall change strip for every arrival"]
    OP7 --> S8["S-8 Full revision history, role-only"]
    O --> G["Guardrail: hall-level report, cells under 5 hidden (A-105)"]
```

| Node | Hypothesis (testable) | Metric · baseline · target · timeframe · method |
|---|---|---|
| S-1, S-2 → OP-1, OP-2 | H1 · Cards verified by running the station and printed with a revision code raise the share of trial stations with a verified current card. | S2 verified-edition coverage · baseline **UNKNOWN — needs a station walk counting cards with a trusted mark** · target **UNKNOWN — set by hall and Quality before the trial** · weeks 1–4 of a February trial · weekly count in the app, checked by a floor walk. |
| S-3, S-4, S-5 → OP-3, OP-4 | H2 · A Stop Card and a print block mean no unverified card hangs at a safety station. | Wrong or stale cards found at safety stations · baseline **UNKNOWN — no record exists (P-10)** · target 0 found in weekly walks · trial weeks 1–4 · walk by technician and Quality. |
| S-6 → OP-5 | H3 · Rule labels catch the placeholder and conflicting pages a technician would otherwise link. | Labels judged right by a technician · baseline none · target **UNKNOWN — set with technicians** · one session · review of 10 pages (A-108). |
| S-7 → OP-6 | H4 · A change strip offered to everyone helps moved returners in the first weeks. | S3 "first weeks felt better" slips · baseline **UNKNOWN** · target **UNKNOWN** · first 3 weeks · anonymous slips after Council review (A-109). |
| S-8 → OP-7 | H5 · Verified history preserves station know-how. | Share of trial stations with verified revision history · baseline 0 (no records, E-301) · target **UNKNOWN** · end of trial · app count. |
