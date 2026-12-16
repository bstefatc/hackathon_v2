# Problem-to-workflow coverage — report reference

Use this mandatory reference to produce `problem-to-workflow-coverage.md` in the resolved output directory after the other three reports are populated. Use the original business requirements, [workflow report](workflows.md), [requirements coverage reference](requirements-coverage.md), and [gap analysis reference](gap-analysis.md) as the reporting framework; actual findings must come from the business sources and generated audit reports, not the skill templates. Consult [example-problem-to-workflow-coverage.md](example-problem-to-workflow-coverage.md) for the desired presentation and depth only. Its example facts, identifiers, priorities, calculations and estimates are not authoritative. Recalculate everything from the current audit.

The primary audience is business stakeholders and product owners. Explain how the prototype supports each business problem, what remains unresolved, and what should be delivered next. Do not merely produce a traceability matrix. Retain the original skill's evidence, ID, scope and priority conventions. Do not implement fixes.

## Report structure (mandatory)

### Title, status and audit metadata

Use a descriptive title identifying the business source and prototype. Include AI-generated/not team-reviewed status, audit date/run ID, prototype URL, source revisions, roles, scope, limitations, report status and relative links to the three companion reports. State whether this report synthesizes existing evidence or includes new browser checks recorded in the evidence log.

### Business problems

| Problem ID / source locator | Problem | Business commitment / intended outcome | Root cause stated in source | Can the app address the root cause? | Success criterion / baseline |
| --- | --- | --- | --- | --- | --- |

Preserve the source's wording and degree of commitment (e.g. solve, reduce, measure, preserve). Identify explicitly stated problems, including unnumbered ones when genuinely stated; distinguish secondary objectives and inferred opportunities. Do not duplicate problems or invent root causes, thresholds or baselines. Explain the application's role versus organizational and offline work, and identify any out-of-scope root causes.

## 1. Coverage at a glance

### 1.1 Requirement status per problem

| Problem | Fully | Partial | Not covered | Contradictory | Not verifiable | Total | Eligible | Delivery coverage |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |

Include a row per problem, Cross-cutting (shared platform/governance requirements not uniquely allocated), Unmapped if any, and All (distinct). Map each atomic requirement to every directly served problem; explain shared assignments. Cross-cutting-only and unmapped rows account for otherwise unallocated requirements; do not silently omit them. Shared requirements may appear in multiple problem rows, but count each ID once within a row and once in All (distinct). Do not sum overlapping rows to compute overall coverage. Reconcile all five counts and totals with `requirements-coverage.md`.

**Delivery coverage:** `(eligible Fully Covered + 0.5 × eligible Partially Covered) / eligible atomic requirements × 100`. Eligible = positive in-scope application delivery requirements with a determinate status. Missing and contradictory eligible items score zero. Exclude Not Verifiable, organizational/offline-only and purely restrictive requirements from weighted scoring; keep them in the five status counts and original audit denominator. Mixed requirements must already be atomized where independently assessable; otherwise disclose classification limits. Show an eligibility ledger with excluded IDs, reasons, affected problem rows and a single exclusion per ID; show each row's eligible full/partial counts, weighted numerator, denominator and score. Use N/A for denominator zero. Label rounding and explain that weighted partial credit is a planning proxy, not a measured percent of work or realized business benefit. Report restrictive requirement compliance and unverified items separately, with IDs and statuses. Do not hide them behind a high delivery score.

Include a Mermaid `xychart-beta` bar chart titled Delivery coverage by problem (%) using actual computed values, 0–100 axis and the same labels as the table. Include Cross-cutting where applicable. Omit N/A from the plot with an explanation, never replace unknown with zero. Provide the table as the accessible fallback.

### 1.2 Heat map: required capability × state

Legend: 🟩 Fully Covered · 🟨 Partially Covered · 🟥 Not Covered · 🟪 Contradictory · ⬜ Not Verifiable / offline (label which). Blank = not applicable to that problem. Use the same semantic colors throughout. For mixed capability status, split the row or explain the aggregate and show component statuses.

| Capability | [Problem ID columns, one per problem] | Existing / missing workflow IDs | Requirement / rule IDs | Gap IDs |
| --- | --- | --- | --- | --- |

Cover all material required capabilities, critical rules, missing flows and cross-cutting constraints. Use as many problem columns as necessary. Show excluded-scope implemented features separately or mark them clearly as contradictions/scope decisions where supported. Include offline processes where relevant and distinguish them from missing app functionality. Preserve IDs and use meaningful names, not merely references.

### 1.3 Problem → workflow map

Include a color-coded Mermaid `flowchart LR` connecting each business problem to existing WF records and required-but-missing MW records, with meaningful names and coverage labels. Show direct support, indirect dependencies (dashed links), offline steps and scope contradictions where applicable. Label business problem nodes with the computed delivery score or N/A. Use multiple diagrams if a single map becomes unreadable; include all material workflows across them. No invented workflows or evidence: if a required missing workflow lacks an MW record, register it in `workflows.md` before finalizing and reconcile links. An inaccessible/unverified path must not be colored missing. Never represent a proposed path as observed.

Recommended Mermaid class definitions (use with actual nodes and valid unique Mermaid node identifiers):

```mermaid
flowchart LR
    classDef ok fill:#cdeccd,stroke:#2e7d32,color:#000
    classDef part fill:#fff3c4,stroke:#b58900,color:#000
    classDef miss fill:#f8d0d0,stroke:#c62828,color:#000
    classDef bad fill:#e6d4f5,stroke:#6a1b9a,color:#000
    classDef out fill:#eeeeee,stroke:#777,color:#000
    classDef prob fill:#dfe9f7,stroke:#1f4e8c,color:#000,font-weight:bold
    P[Example problem]:::prob --> W[Existing partial workflow]:::part
    P --> M[Required missing workflow]:::miss
    M -. dependency .-> O[Offline process]:::out
```

This diagram is a syntax illustration only; replace it in the report with actual findings. Use explicit status text as well as color.

## 2. Problem by problem

Repeat for every source-stated problem, in source order.

### [Problem ID] · [Problem name] — [Business commitment]

**Verdict:** [Functional support status] ([delivery coverage or N/A]). Explain the most consequential working capabilities and residual problem. Explain whether the root cause can actually be addressed by the application, and any critical blocker regardless of numerical coverage.

State actors, intended outcome, and success criteria with source locators. Provide a color-coded Mermaid end-to-end **intended** business process showing actual observed steps, incomplete or missing steps, contradictory rules, decision points, handoffs, offline work and measures. Identify the status of each material step and label WF/MW and GAP IDs in the diagram. Distinguish observed current state from required future state; do not invent missing business logic. Clearly label simulated and untested behavior.

| Area / capability | Existing or missing workflow (state) | What works | What is missing or wrong | Requirement / rule IDs | Evidence IDs | Gap / question IDs | Priority |
| --- | --- | --- | --- | --- | --- | --- | --- |

Include all directly related requirements or clearly grouped IDs; link the evidence and explain any remaining unverified requirements, critical acceptance conditions, dependencies on other problems, scope exclusions and organizational prerequisites. Distinguish software work from offline action. Finish with a practical planning note where useful.

### Cross-cutting (all problems)

| Requirement / capability | State and rationale | Requirement IDs | Evidence IDs | Gap / question IDs | Priority |
| --- | --- | --- | --- | --- | --- |

Include platform, permissions, privacy, safety, reporting and governance constraints as applicable; do not assume they are implemented because no visible violation was found.

## 3. Gap → problem index

| Gap ID | Title | [One column per problem] | Priority |
| --- | --- | --- | --- | --- |

Legend: ● direct business impact · ○ indirect impact/dependency · blank = none established. Include every gap from `gap-analysis.md`; explicitly label cross-cutting or unmapped gaps. Reuse existing priorities (P0 Critical, P1 High, P2 Medium, P3 Low) and confidence; do not adopt the example's different priority numbering. Explain significant dependencies.

## 4. Work plan

### 4.1 Work packages

| WP ID | Work package / deliverable | Gaps addressed | Problems | Depends on | Open questions / decisions first | Indicative effort |
| --- | --- | --- | --- | --- | --- | --- |

Group related gaps into actionable business-capability packages. Include scope decisions, core blockers, missing end-to-end capabilities, shared prerequisites, verification/acceptance checks and offline dependencies. Identify for each package the atomic requirements it is intended to change and proposed acceptance checks (refer to the gap register). Explain priority and dependency rationale. Account for all gaps, explicitly listing deferred or out-of-scope items. Use stable WP IDs. Optional relative effort (S/M/L) must have stated assumptions and confidence based on known scope; otherwise use TBD. Do not invent time commitments or implementation details.

### 4.2 Sequence

Provide a Mermaid dependency graph with WP IDs/names, directed prerequisites and any external decisions or offline prerequisites. Distinguish critical/high-priority work, scope decisions and verification activities using labels and color. Sequence foundational capabilities before dependent workflows. Parallelize only independent work. Check graph for cycles and unresolved dependencies. This is a proposed roadmap, not a commitment or implementation.

### 4.3 Expected coverage after each step

| After / work packages | [One column per problem] | Overall (distinct, if useful) |
| --- | --- | --- |
| Current observed delivery coverage | | |
| After stage 1 | | |

Label every future value **conditional projection**. For auditability, include a transition ledger: `Stage | WP IDs | Atomic requirement IDs | Current → assumed status | Preconditions / acceptance check`. Use the same fixed eligible IDs and denominator as current weighted delivery for each problem. Change a requirement's status only if the associated proposed work and its prerequisites would address all relevant acceptance conditions; partial fixes remain partial. Apply each transition once, even when multiple work packages or problems share the requirement. Do not assume gaps closed = requirements fully covered. Keep previously excluded unverified requirements outside the fixed cohort; explain separately how verification or scope decisions may change the denominator in a future audit. If transitions cannot reasonably be estimated, give N/A or TBD with reasons, not invented percentages. Offline outcomes and constraints are not projected as delivered application functionality.

## 5. What this means

Provide a concise stakeholder-oriented executive conclusion: which problems have meaningful functional coverage and which do not; critical missing workflows and contradictions; root causes and outcomes beyond the app; cross-problem dependencies; and the first work packages or decisions to prioritize. Include a short problem-status summary (counts and percentages across unique source-stated problems, separate from requirement statistics) with functional verdict, not real-world outcome status.

## Appendix — Traceability, scope and outcome limitations

Retain compact audit traceability: `Problem ID | Source locator | Intended outcome | Actors | Requirement/rule IDs | WF/MW IDs | Evidence IDs | Functional verdict | Rationale / residual problem | GAP/OQ IDs`. Reconcile with all three companion reports. List unmapped problems, unmapped requirements, workflows without a stated problem, inferred opportunities and scope decisions. Clearly distinguish not covered from not verifiable and explain the actual browser and data limitations. State which outcome measures lack a baseline/target or require production/organizational evidence. Missing success criteria do not automatically prevent full functional support; functional delivery does not establish real-world problem resolution. Do not claim ROI, adoption or business improvement based on synthetic prototype data.

## Final checks

Use actual evidence and source locators, relative links and stable IDs; no unexplained placeholders. Verify all numeric tables and chart labels, the eligibility and projection ledgers, all cross-references, the gap index, and diagram syntax where a renderer is available. If no requirements are available or the review is blocked, retain the structure with explicit limitations and N/A instead of manufacturing scores or workflows. Do not change the prototype or business source documents.
