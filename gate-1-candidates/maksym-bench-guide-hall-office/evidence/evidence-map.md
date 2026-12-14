> **Status.** Proposed by Maksym Dragomirov on 14 December 2026, drafted with AI agents (Claude Opus 5.5 and GPT-6.3 Astra). Builds on Oleg Kuts's [Bench Guide v3.2](../../oleg-bench-guide-v3-1/README.md). Not reviewed by the team. Not a team decision.

# Evidence map · Bench Guide hall-office prototype

**FACT** · The sources are files in this repository. They were read from a local snapshot of it on 14 December 2026. The `knowledge/` files and the review cited below match `main` at commit `5dac237`. The snapshot's business statement is the v3.2 text with fewer inline citations than the committed version. `bot_credentials.md` was not read.

**AI INTERPRETATION** · This is a citation map for this package, not a new evidence base. Every fact traces to a finding in [`knowledge/findings.csv`](../../../knowledge/findings.csv) or to the organisers' synthetic data. `S-3nn`, `E-3nn` and `A-1nn` IDs are local to this package. The stakeholders are simulated interviewees from the organisers' challenge.

## Sources

| ID | File | Type | Notes |
|---|---|---|---|
| S-301 | [`oleg-bench-guide-v3-1/business-statement.md`](../../oleg-bench-guide-v3-1/business-statement.md) | Proposal | Bench Guide v3.2 business statement. Its status line says the team has not reviewed it. |
| S-302 | [`oleg-bench-guide-v3-1/technical-solution-overview.md`](../../oleg-bench-guide-v3-1/technical-solution-overview.md) | Proposal | Bench Guide v3.2 technical overview. Its status line says the team has not reviewed it. |
| S-303 | [`knowledge/findings.csv`](../../../knowledge/findings.csv) | Evidence base | 347 findings: one claim by one speaker each, with a scope or limitation cell. Cite as `[S-303: findings.csv, HAL-61]`. |
| S-304 | [`knowledge/problems.md`](../../../knowledge/problems.md) | Synthesis | Problems P-01 to P-15, each with a strength-of-evidence table. |
| S-305 | [`knowledge/constraints.md`](../../../knowledge/constraints.md) | Constraints | Who must agree to what, and the conditions stakeholders stated. |
| S-306 | [`knowledge/numbers.md`](../../../knowledge/numbers.md) | Figures | What each figure counts and who disputes it. |
| S-307 | [`knowledge/open-questions.md`](../../../knowledge/open-questions.md) | Gaps | OQ-nn open questions. |
| S-308 | [`sample_data/hollow_page_index.csv`](../../../sample_data/hollow_page_index.csv) | Synthetic data | 9,000 wiki index rows from the organisers. Not NPE records. |
| S-309 | [`sample_data/hollow_page_texts.csv`](../../../sample_data/hollow_page_texts.csv) | Synthetic data | 203 wiki page texts from the organisers. Not NPE records. |
| S-310 | `prototype/README.md` in the snapshot | Prior art | The team's earlier "station cards" draft prototype. A different idea, not adopted. Not on `main`. |
| S-311 | [`review/bench-guide-blind-grilling.md`](../../../review/bench-guide-blind-grilling.md) | Critique | The team's blind review of the Bench Guide drafts. |
| S-312 | [`AGENTS.md`](../../../AGENTS.md) | Repository rules | The repo's rules, including rule 6 on confidences. |

## Distinct stakeholders behind the findings used

**FACT** · The findings below come from seven distinct simulated stakeholders, plus the organisers' synthetic data. Each speaker counts once, however many rows they have. [S-303]

| Stakeholder | Role (from S-303, S-305) | Findings used here |
|---|---|---|
| Halvard Pine | Senior setup technician, Electronics | HAL-10, HAL-13, HAL-21, HAL-23, HAL-55, HAL-57, HAL-58, HAL-60–HAL-67 |
| Bram Tinselwood | Chief Elf of the Workshops | BRA-05, BRA-22, BRA-35, BRA-40, BRA-44–BRA-49 |
| Eira Lund | Chair of the Elf Works Council | EIR-05, EIR-14, EIR-33, EIR-34, EIR-39, EIR-40, EIR-49–EIR-51 |
| Pip Kettleby | Head of IT (operates The Hollow wiki) | PIP-05, PIP-07, PIP-24, PIP-30, PIP-33, PIP-35 |
| Saga Mistel | Head of Elf People | SAG-15, SAG-35 |
| Santa | Chief Executive, sponsor | SAN-16, SAN-17 |
| Organisers' data | Synthetic sample | DAT-16, DAT-17, DAT-18 |

## Evidence items

| ID | Label | Statement | Source and limit |
|---|---|---|---|
| E-301 | FACT | Cards are made in the hall by whoever knows the station and fixed with a pen. Halvard has never seen one copied from a wiki page. | [S-303: findings.csv, HAL-63] Halvard alone. He cannot rule out copying he did not see. |
| E-302 | FACT | The next shift hears of a pen correction only if someone tells them aloud. "There's no mark or date on it that I'd trust." | [S-303: findings.csv, HAL-67] Halvard alone. His benches only. |
| E-303 | FACT | "I run the station before I trust the card." He has seen a card "fixed" by someone who never stood at that station. | [S-303: findings.csv, HAL-61, HAL-62] Halvard alone, reacting to a described workflow. |
| E-304 | FACT | New elves will not pull a card they were told is right: "They'll think they are the mistake." | [S-303: findings.csv, HAL-60] Halvard alone. Reaction to a described workflow. |
| E-305 | FACT | Blocking a corrected card until every old copy is returned backfires: "A station that's wrong is wrong now, not when the paperwork clears." Spares sit in drawers and aprons and are not numbered. | [S-303: findings.csv, HAL-57] Halvard alone. Reaction to a described design. Not an approval. |
| E-306 | FACT | Pulling a card is the lead's call today, with no written rule. Bram expects a setup technician to have a say at a safety station. Halvard says whoever knows the station decides what goes back up. | [S-303: findings.csv, BRA-48, HAL-65] Each said alone. Neither assigned pilot authority. **Contradiction kept visible:** the two accounts put the decision with different people. |
| E-307 | FACT | Bram cannot list which stations need a Stop Card. That is for setup technicians and Quality. | [S-303: findings.csv, BRA-44, BRA-45] Bram alone. No station list exists. |
| E-308 | FACT | At a safety station Santa would "rather see a person there than a card nobody has checked". At a plain packing station he would be slower to pull a card. | [S-303: findings.csv, SAN-17] Santa alone. The halls and Quality draw the line. |
| E-309 | FACT | Stale cards are found at handover: "You don't stop the whole floor for one, but you don't leave it hanging either." Bram calls it "a floor problem, not a paperwork problem". | [S-303: findings.csv, HAL-66, BRA-49] Each said alone. No frequency. |
| E-310 | FACT | Eira would call hall-level counts of station cards (checked current, Stop Card up, unchecked) "a record about equipment and about the hall": "as you've described it, I wouldn't open with 'no'". | [S-303: findings.csv, EIR-49] Eira alone. **Not a Council approval.** |
| E-311 | FACT | A single technician or shift, or a report refreshed too often, can make an "unchecked" count "as good as a name". Nobody should ask "whose station is this?". | [S-303: findings.csv, EIR-50, EIR-51] Eira alone. She set no minimum group size (EIR-05). |
| E-312 | FACT | Personal IT logins only. Pip pushes back on shared role sign-ins. Eira listed five written Council requirements, including that logs are never joined with app data. | [S-303: findings.csv, PIP-33, EIR-39] Each said alone. Not decided. |
| E-313 | FACT | In the synthetic Hollow sample, 1,421 of 9,000 pages have no live owner (198 are a deactivated user). 165 of 203 texts are placeholders in nine classes. FORGE rejects are described three ways. | [S-303: findings.csv, DAT-16, DAT-18 · S-308 · S-309] Synthetic sample, not NPE's wiki. Age is not accuracy (DAT-17). |
| E-314 | FACT | A soldering card must show pre-switch-on checks and what to do when something smells wrong, readable with gloves on at arm's length. | [S-303: findings.csv, HAL-23] Group round. A card never replaces watching the newcomer's hands. |
| E-315 | FACT | Offering every elf the first-hour walk and the change list, with nothing recorded about who is a returner, is "the sort of thing we'd accept", in writing, with nothing kept on who used them. | [S-303: findings.csv, EIR-40] Eira alone. Not a Council decision. |
| E-316 | FACT | Nine of 14 Electronics setup technicians are eligible for retirement. No successors are named. | [S-303: findings.csv, HAL-13] Hall-level. No departure dates. |
| E-317 | FACT | October veteran time is already spoken for: "I'd want to know whose hours it is before I say yes." | [S-303: findings.csv, BRA-47, BRA-35] Bram alone. No hours or cost given. |
| E-318 | FACT | Electronics has no floor terminals and phones stay in lockers. An out-of-date card looks exactly like a current one. | [S-303: findings.csv, HAL-10] Halvard, mostly days. |

## Cross-vendor audit · 14 December 2026

**FACT** · GPT-6.3 Astra ran a read-only audit of S-301 and S-302 against S-303–S-309. Claude Opus 5.5 reviewed its report. All 68 finding IDs the proposal cites exist and none is absorbed. The mismatches that matter for this prototype:

| Mismatch | Treatment here |
|---|---|
| *"If it looks wrong, stop and call"* and the Stop Card sentence are Oleg's proposal copy, not stakeholder words. No stakeholder endorsed them (HAL-60 supports the hesitation only). | Labelled **proposal copy** in PRODUCT.md and the UI. |
| HAL-63 cannot show that cards are never copied from the wiki, only that Halvard never saw it. HAL-62 is his own practice. | E-301 and E-303 carry the limit. |
| BRA-35 is about competing technician duties, not printer or stock. Inventory is unknown (PIP-13). | A-107 stays open. |
| A page missing from the index has an **unknown** owner, not no owner. Missing text is not a placeholder. | The prototype labels it "Not in index — owner unknown" (A-108). |
| Cells under 5, a safe refresh interval and the history-share metric have no Council backing (EIR-05). | A-105 stays open. The floor is shown as proposed. |
| Pip gave two different accounts of whether non-family exports need Helga's approval (PIP-31, PIP-35). | Shown as a contradiction. No export in the prototype. |
| "Zero product AI" is a proposal restriction. Pip refused language models on core servers specifically. | Kept as the proposal's choice, not a stakeholder rule. |
| Revision lookup on a card is accepted in four accounts and rejected in HAL-37 (P-05). | Added to the Business Statement contradictions. |
