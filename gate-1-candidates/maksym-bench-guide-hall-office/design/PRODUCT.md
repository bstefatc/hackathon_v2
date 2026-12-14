> **Status.** Proposed by Maksym Dragomirov on 14 December 2026, drafted with AI agents (Claude Opus 5.5 and GPT-6.3 Astra). Builds on Oleg Kuts's [Bench Guide v3.2](../../oleg-bench-guide-v3-1/README.md). Not reviewed by the team. Not a team decision.

# Product

<!-- impeccable:product-schema 1 -->

## Platform

web — one hall-office PC (desktop first). The floor gets paper only (E-318).

## Stack

React, TypeScript, Vite, Tailwind CSS and shadcn/ui. Synthetic fixtures and local state. No network calls and no AI at runtime (S-302 §2).

## Users

| Role (stored as role only) | Responsibilities | Permissions in the prototype | Environment | Frequency | Unmet need |
|---|---|---|---|---|---|
| Setup technician | Writes station steps, verifies by running the station, puts a new revision up at safety stations | Author, verify, print, replace | Hall office between station work. Busy in October (E-317) | Weekly, plus every board change | A trusted mark that shows a card is current (E-302, E-303) |
| Shift lead | Pulls suspect cards, swaps stale cards at handover | Pull, handover check, print verified cards | Hall office and floor, "forty things going on" in October (HAL-60) | Every shift | Know which cards are current without walking every hook (E-309) |
| Quality classifier | Classifies stations as safety or plain | Classify | Office | Once per station, then on change | A station list nobody has produced (E-307) |
| Hall admin | Reads the weekly hall report | Read report | Office | Weekly | Equipment-level counts that never point at a person (E-310, E-311) |
| Newcomer, returner, late starter (indirect) | Reads paper cards, walk and change strip | None: they never use the app | Floor, gloves on, at arm's length (E-314) | Every shift | Tell a current card from a stale one. Stop and call when it looks wrong (E-304) |

## Product Purpose

**AI INTERPRETATION** · Make a current station card recognisable on paper, keep unverified cards off safety stations, and give the hall an equipment-level record. Links: [Business Statement](../business-statement.md), [opportunity tree](../evidence/opportunity-tree.md).

| Opportunity | Hypothesis | Metric | Baseline | Target | Timeframe | Method | Evidence |
|---|---|---|---|---|---|---|---|
| OP-1, OP-2 | H1 | S2 verified-edition coverage | UNKNOWN — needs a station walk | UNKNOWN — set by the hall and Quality | Trial weeks 1–4 | Weekly app count plus a floor walk | E-302, E-303, E-318 |
| OP-3, OP-4 | H2 | Wrong or stale cards at safety stations | UNKNOWN (P-10) | 0, the stop rule | Trial weeks 1–4 | Walk by a technician and Quality | E-304–E-309 |
| OP-5 | H3 | Labels judged right | None | UNKNOWN | One session | Technician review of 10 pages | E-313 |
| OP-6 | H4 | S3 first weeks felt better | UNKNOWN | UNKNOWN | First 3 weeks | Anonymous slips after Council review | E-315 |
| OP-7 | H5 | Verified history share | 0 | UNKNOWN | End of trial | App count | E-301, E-316 |

## Positioning

**AI INTERPRETATION** · Unlike The Hollow, "current" here means a technician ran the station, not that someone recently edited a page (PIP-05, DAT-17). Unlike today's pen fixes, every change carries a revision code and a date. Whether technicians will spend the time is unknown (A-101).

## Operating Context

1. **Author → verify → print** (J1, J2). Trigger: a new station, a board revision, or a pulled card. Outcome: a live revision and a printed A6 card. Recovery: the draft is kept and verification can be retried.
2. **Suspect card → pull → Stop Card → replace** (J3, J4). Trigger: anyone sees a fault and fetches the lead (HAL-65). Hand-off from the lead to a technician. Recovery: if nobody can verify, the Stop Card stays up.
3. **Classify** (J5). Quality turns UNCLASSIFIED into safety or plain. Unclassified stations stay blocked.
4. **Handover** (J6). The outgoing lead checks each changed station against the change strip.
5. **Weekly report** (J7). Hall level only, with suppressed cells.

## Capabilities and Constraints

**Constraints (FACT):** no elf table and no names. Roles only (EIR-14, EIR-33). No AI in the product. No writes to The Hollow in season (PIP-24). Hall-level reports only, with no hall-vs-hall verdicts (EIR-34, EIR-51). Synthetic data only until Helga Vinter's written view (PIP-35). Confidences in the transcripts stay out (S-312, rule 6).

| Requirement and priority | Opportunity and hypothesis | Role and journey | Screen and action | Scope, consequence and undo | Acceptance check | Source and design rule |
|---|---|---|---|---|---|---|
| R1 Must · Verify only after running the station | OP-2 · H1 | Technician · J1 | Station › Verify | Makes a revision live. The old revision becomes superseded and stays in history. Not undoable: a new revision fixes it. | Refused without the tick or with empty steps | E-303 · to be specified at design |
| R2 Must · Card shows revision code, date, role, checks and stop-and-call wording | OP-1 · H1 | Technician, lead · J2 | Print preview | Read-only | Every field shows. Text is legible at A6 | E-302, E-314 |
| R3 Must · Print blocked for unclassified or unverified stations | OP-4 · H2 | Any · J2, J4 | Print | Shows the reason and the next step | Block plus reason | E-307, E-308 |
| R4 Must · Pull a card, then a Stop Card at a safety station | OP-3 · H2 | Lead · J3 | Station › Pull card | Card is withdrawn. Reversible only by verifying a new revision | Stop Card printable at once | E-304, E-306, A-103 |
| R5 Must · Free hook takes the new revision at once. Missing spares logged | OP-3 · H2 | Technician · J3 | Station › Hang new revision | Non-blocking spare log | Spares never block | E-305, A-106 |
| R6 Must · Classify stations | OP-4 · H2 | Quality · J5 | Stations › Classify | Changes what print allows | Unclassified stays blocked | E-307, A-104 |
| R7 Should · Handover check | OP-3 · H2 | Lead · J6 | Handover | Ticks are per station. A stale safety card raises the stop rule | Stop rule shown | E-309 |
| R8 Must · Hall report with suppression | Guardrail | Hall admin · J7 | Report | Read-only, weekly snapshot | Cells under 5 and single-technician units hidden | E-310, E-311, A-105 |
| R9 Should · Hollow link with rule labels | OP-5 · H3 | Technician · J1 | Station › Link page | Read-only | Three labels from synthetic pages | E-313, A-108 |
| R10 Should · Walk and change strip | OP-6 · H4 | Any · J8 | Print | Nothing recorded about the reader | Same output for everyone | E-315, A-109 |
| R11 Should · Revision history | OP-7 · H5 | Any | Station › History | Read-only, role only | Full sequence shown | E-316 |

States to cover: loading, true empty, filtered empty, success, invalid input, simulated print failure with retry, permission refusal by role, extreme data (long step text, 12 steps), October "no verifier free".

## Brand Commitments

Terms from the proposal: **Bench Card**, **Stop Card**, **First-Hour Walk**, **Change strip**, **revision** (`Rev A`), **verified**, **unrecovered spare**, **safety station**, **UNCLASSIFIED**. Stop Card copy: *"This station is not checked right now. Do not start it. Call the shift lead."* Card line: *"If it looks wrong, stop and call."* Both are **the proposal team's copy** (S-301), not stakeholder words. No stakeholder has endorsed them.

## Evidence on Hand

Seven distinct stakeholders plus synthetic data (see the [evidence register](../evidence/evidence-map.md)). Most findings were said alone and once. Contradictions: who pulls and who replaces (E-306), named person versus role (PIP-30, EIR-33), and the reprint delay (P-06). Missing: the stale-card rate, the safety list, the group-size floor and October hours. Fixtures (stations, steps, revisions) are invented and are not evidence.

## Product Principles

1. **Safety beats throughput at safety stations**, and only there (E-308). Plain stations stay open.
2. **"Current" means run at the station**, never "recently edited".
3. **Never block a correct card on paperwork** (E-305).
4. **Equipment, not elves.** Show roles, never names. Reports are hall-level only.
5. **Paper is the product**: the screen exists to produce trustworthy paper.

## Accessibility & Inclusion

Every journey completes by keyboard with visible focus. Status never relies on colour alone: always a word and a shape. Print layouts are legible at arm's length (large revision code, at least 11 pt body). Plain English, short sentences, for readers outside EN/DE (A-110). Targets at least 24 px, 44 px for primary actions.
