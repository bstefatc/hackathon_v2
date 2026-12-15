# Discovery review, round 1

| Field | Round 1 |
|---|---|
| Review date | 2026-12-12 |
| Scope | Discovery artifacts checked against local `inputs/raw/`. The Business Statement, Technical Solution Overview, ADRs and evidence register were consulted for traceability. |
| Discovery verdict | **Pass with revisions.** Bench Answers was the strongest candidate for a small synthetic demo. |
| Gate A verdict | **Hold.** The expected business benefit and the comparability of the proposed baseline remain open. |
| Gate B verdict | **Hold.** The proposed demo and the safety rules disagree, and the draft architecture still needs a consistent metric and withdrawal rule. |
| Verification | Document review, transcript spot checks and an independent count of citation IDs. Runtime and demo behavior remain unverified. |

Verdicts and closure checks are **AI INTERPRETATION**. Observations describe the first-round snapshot. Later Claude drafts, revision logs, and supporting files belong in round 2. Written human approvals remain the gate decision under the project workflow (in Git at `09446be`).

## Findings to carry into round 2

| ID | Priority | Round 1 observation | Check in round 2 |
|---|---|---|---|
| R1-01 | Gate A | **FACT.** One Electronics technician reported about 1,100 tally marks last season. About 25 recurring questions accounted for roughly 70% of marks. His tally covered his own benches and shifts. The paper-safe share, minutes recoverable, and hall-wide rate are **UNKNOWN — needs** the tally transcription, classification of questions, and coverage data. S-006, HAL-1 T04–T06 (`inputs/raw/transcripts/before-round-1.md`, local source, not in this PR) · E-003–E-005 (in Git at `09446be`) | The headline and metrics preserve the tally's unit and scope. Any estimate of addressable marks or time has a stated basis. Claims about independent work and veteran time have their own evidence or remain open. |
| R1-02 | Gate A | **FACT.** The revised Business Statement proposed a four-week hall figure with a fixed week-one denominator. The proposed historical numerator came from one technician, while the pilot planned to use at least two veterans. Business Statement, M1 (in Git at `09446be`) · Opportunity Solution Tree, EXP-02 (in Git at `09446be`) | Historical and pilot numerators cover comparable stations and shifts, and the denominator covers the same population. If comparable coverage is unavailable, the approved design specifies a directional comparison and limits the claim accordingly. |
| R1-03 | Gate A | **FACT.** All 87 IDs cited by the prior proposal were accounted for in the audit. It recorded 51 verified, 12 verified with caveats, and 24 unverifiable from supplied transcripts. The option assessment still quoted a derived-only Council reaction. **CUSTOMER OPINION.** Eira said the Council would want to see the written design and warned that a role can identify its sole holder. Evidence audit (in Git at `09446be`) · Option assessment, §0 (in Git at `09446be`) · S-011, EIR-8 (`inputs/raw/transcripts/11-december-card-ownership-split.md`, local source, not in this PR) | Material stakeholder claims cite the strongest available source and preserve its limitations. The pack records Council review and October withdrawal ownership as pending until there is written evidence. |
| R1-04 | Gate A/B | **FACT.** The option assessment and Technical Solution Overview used weekly question half-life. The revised Opportunity Solution Tree and Business Statement used one figure per intake. Option assessment, §4.5 (in Git at `09446be`) · Opportunity Solution Tree (in Git at `09446be`) · Business Statement (in Git at `09446be`) · Technical Solution Overview (in Git at `09446be`) | The decision documents, opportunity tree, demo and tests agree on the primary metric, its unit, baseline, target, timeframe, method and fallback. |
| R1-05 | Gate A/B | **FACT.** Drafts used same-day withdrawal, a one-shift tolerance, and closure within the same shift. **CUSTOMER OPINION.** The technician described the gap between flagging a wrong card and someone physically taking it down as a safety concern. Business Statement, hypothesis and M2b (in Git at `09446be`) · S-011, HAL-7 (`inputs/raw/transcripts/11-december-card-ownership-split.md`, local source, not in this PR) | One rule defines the trigger, accountable role, deadline, and physical take-down confirmation for copies at the bench. The hypothesis, workflow, and acceptance test use it consistently. |
| R1-06 | Gate B | **FACT.** The planned successful demo card used a revision reference that R3 routed to a person. Option assessment, §4.7 (in Git at `09446be`) · ADR-0003, R3 (in Git at `09446be`) | The approved rule, demo fixture and acceptance criteria agree. A test shows the intended paper-safe card prints and the hands-on case routes to a person. |
| R1-07 | Gate B | **FACT.** The draft validator checked that the quoted span occurred in an eligible source. Generated display text was a separate field, with faithfulness reported by spot check. ADR-0002 (in Git at `09446be`) · Technical critique, F-02 (in Git at `09446be`) | The design enforces faithfulness of the printed text and the acceptance evidence shows that inaccurate wording is blocked before print. |
| R1-08 | Before sharing | **FACT.** The option assessment's main passage had been redacted. The consistency check still repeated the confidential claim it flagged. E-206 (in Git at `09446be`) · Consistency check, §6 (in Git at `09446be`) | The pack records the confidentiality finding without reproducing the underlying claim, including in review notes and revision logs. |
| R1-09 | Evidence quality | **FACT.** The sole seasonal-worker respondent was a returner from another hall. The Opportunity Solution Tree's ranking cited five and six stakeholders while its revised priority branches listed five each. JTBD canvases (in Git at `09446be`) · Opportunity Solution Tree, branches and ranking (in Git at `09446be`) | The ranking agrees with branch counts and distinguishes firsthand experience from contextual support. The first-weeks job remains provisional unless direct evidence is added. |
| R1-10 | Demo feasibility | **AI INTERPRETATION.** The technical critique identified a credible risk that the proposed Must scope exceeds the two-day build window. Its effort figures are reviewer estimates. Technical critique, F-03 and §6 (in Git at `09446be`) | The must-have list fits a single end-to-end demo journey, has visible priorities, and matches the acceptance criteria. Report build or rehearsal evidence separately from estimates. |

## Artifact verdicts

All verdicts are **AI INTERPRETATION**.

| Artifact | Round 1 verdict |
|---|---|
| Solo interviews (in Git at `09446be`) and group interviews (in Git at `09446be`) | **Pass.** Preserve speaker context, prompted answers and contradictions. |
| Synthesis (in Git at `09446be`) and JTBD canvases (in Git at `09446be`) | **Pass with caveats.** Keep stakeholder counts and the limits of the newcomer evidence visible. |
| Evidence audit (in Git at `09446be`), constraints and numbers (in Git at `09446be`), and numbers cross-check (in Git at `09446be`) | **Pass as references.** Preserve the limitations when reusing figures, including the unclear denominator behind 98% onboarding completion. |
| Assumptions candidates (in Git at `09446be`) | **Pass as a working list.** Reconcile local IDs with the canonical register before reuse. |
| Opportunity Solution Tree (in Git at `09446be`) and option assessment (in Git at `09446be`) | **Revise.** Align the metric, stakeholder counts, source strength and demo rules. |
| Business critique (in Git at `09446be`), technical critique (in Git at `09446be`), and consistency check (in Git at `09446be`) | **Useful review records.** Recheck against the final drafts and address R1-08 before sharing. |
| Discovery README (in Git at `09446be`) | **Minor revision.** Index the audits, critiques and current references. |

## Round 2 comparison

Use the finished artifacts and the original local inputs. For each finding, record **Resolved**, **Partial**, **Open**, or **Superseded**, with a file and section that support the verdict. For **Superseded**, record the decision that replaced the original premise. Report new findings separately, then give updated discovery, Gate A and Gate B verdicts. Where a claim depends on execution, cite test or rehearsal evidence and identify what remains unverified.
