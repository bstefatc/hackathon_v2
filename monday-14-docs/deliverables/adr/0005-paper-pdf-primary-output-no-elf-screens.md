---
artifact: adr
version: "2.0"
created: 2026-12-12
updated: 2026-12-12
status: proposed
---

# ADR-0005: Paper (print-ready PDF) is the only elf-facing output; no elf-facing screens

## Status

**Proposed (v0.2, 2026-12-12).** Supersedes v0.1 in these points (critique F-20, F-03; Business Statement v0.2):
- The station **safety block** is human-authored static text, outside the AI path (it was undefined in v0.1).
- Hackathon scope: the A6 card, the Stop Card and the take-down list are **Must**; the first-morning sheet side 1 is **Should**; side 2 "Different in this hall" is **Could**; translations are **out**.
- Usage is inferred from **M1, one hall figure per intake** (Business Statement v0.2), not from a "routine-question curve".
- New Could artefact: a printed **spot-check checklist** for M2c.

**Date:** 2026-12-12
**Deciders:** Pod tech lead (PENDING).

## Context

- **FACT (speaker-reported):** Electronics workers leave phones in lockers and have no floor terminals [E-010 (HAL-10)]. Mira had no floor terminal or phone in Wrapping [E-046 (MIR-03)]. IT keeps no map of hall terminals or printers [E-119 (PIP-13)].
- **CUSTOMER OPINION (unverified rows):** Eira does not want a log of who read what [E-151 (EIR-18); E-150 (EIR-17)]. Pip treats an outside-reachable page as a likely refusal in the freeze [E-149 (PIP-16)].
- Santa: "I'm not asking you for an app" [S-002: company.md, §1].
- A soldering-station card must be readable with gloves on at arm's length and must show pre-switch-on checks and what to do when something smells wrong [E-094 (HAL-23)].
- Cards that work hang at the exact spot [E-160 (HAL-38), unverified].

## Decision

PDF for printing is the only artefact an elf sees. The software is used in the hall office only.

1. **Exact-spot card** (A6 landscape, 148 × 105 mm): one question, the veteran's sentence(s) (ADR-0002), the station **safety block**, "ask a person" as role plus find-point, card ID, version, "confirmed week W". Body ≥ 18 pt, heading ≥ 28 pt; meaning never by colour alone (ASSUMPTION A-027 class; gloved arm's-length print test).
2. **Stop Card** (one per spot, hung behind the card): "Card pulled — ask the duty setup lead". **AI INTERPRETATION:** meant to answer the "empty hook" Halvard described [E-258 (HAL-51)]; not yet shown to him.
3. **Take-down list** (A4): spots whose card must come down by the H1 rule, each with a tick box; mirrored by the open alert on screen (F8).
4. **First-morning sheet** (A4) — Should: side 1 = safety block, then the hall's look-up lines. Side 2 "Different in this hall" for returners moved from another hall [E-052 (MIR-09)] — Could.
5. **Spot-check checklist** (A4) — Could: per station, the current card IDs and versions with "card / whiteboard / tool agree? yes/no" boxes, for the fortnightly second-person check in M2c; mismatches are entered as a change and withdrawn under H1.
6. **Safety block provenance:** per station, human-authored, versioned (`station_safety_block`), approved by the safety-rule approver (ADR-0003). No model writes or edits it; ADR-0003 R2 does not apply to it.

## Consequences

### Positive
- Nothing to install, log or secure at the bench. No reading log can exist.
- Works on nights, with gloves, with no network on the floor.

### Negative
- Paper goes stale on the wall. Mitigations: the H1 withdrawal rule, take-down list, Stop Card, "confirmed week" on every card, the M2c spot-check (pilot), and the EXP-10 legacy-card audit before the pilot.
- We cannot know whether a card was read; the evidence is M1 (hall figure per intake) and M3 (week-2 slip), both outside the tool. That is intended.
- Printing and laminating are manual; printer availability per hall is UNKNOWN [E-119 (PIP-13)].

### Neutral
- The demo shows PDFs on screen and, if a printer is on site, one physical card.

## Alternatives Considered
- **Phone page / kiosk / chatbot.** Rejected for the MVP (context above; option O5 in `discovery/option-assessment.md` §2).
- **Printed QR codes.** Rejected: need a phone at the bench, and scanning creates a reader log.

## References
- `deliverables/c4/01-context.md`; TSO §User experience; ADR-0003, ADR-0004
