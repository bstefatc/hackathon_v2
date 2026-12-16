# Coverage assessment and gap analysis

## Phase D — Assess requirements coverage

Evaluate every atomic requirement against browser evidence at the intended role, state and behavior scope. Give one primary classification per item using the following rules:

| Status | Decision rule |
|---|---|
| Fully Covered | All stated in-scope acceptance conditions are demonstrated, including required role and alternate behavior where applicable. |
| Partially Covered | A meaningful subset is demonstrated, but other required behavior is absent, incomplete or unverified. Specify exactly which and why. |
| Not Covered | No meaningful required behavior is present after sufficient targeted exploration of the relevant accessible areas. |
| Contradictory | Observed behavior directly conflicts with an explicit business rule or requirement, even if other portions work. |
| Not Verifiable | Evidence is insufficient to determine coverage: access, ambiguity, test-data, tooling, environmental or backend visibility limitations, or untested conditions. |

Apply Contradictory first when a direct conflict is evidenced; otherwise Fully Covered if all conditions are verified, Partially Covered if a meaningful subset is verified, Not Covered only when absence is supported, and Not Verifiable otherwise. Do not classify a simulated or inferred backend outcome as Fully Covered unless the requirement explicitly asks only for a mock/demo. Clearly state the scope of any UI-only verification. For ambiguous requirements, record clarification needed rather than silently choosing a meaning.

For every item, include source locator, expected behavior, observed behavior, evidence type, linked workflows and evidence, status, rationale, and related gaps/questions. Include any non-functional or backend-only requirement even if not verifiable through the browser.

Report counts and percentages by status using all unique atomic requirements as the denominator (including Not Verifiable). Fully covered rate = Fully Covered / total × 100. If total is zero or unknown, use N/A. Keep partial coverage separate; do not give fractional credit or remove unverified items to inflate the rate. Reconcile counts to the matrix; label rounding.

## Phase E — Analyze and prioritize gaps

Compare expected behavior and outcomes with findings. Identify missing or incomplete functionality, broken workflows, inconsistent behavior, missing/contradicted rules, role/validation issues, usability obstacles affecting business outcomes, unresolved evidence gaps, and functionality not defined in requirements.

Consolidate duplicate findings into root issues only when evidence supports the relationship. Distinguish confirmed functional gaps, verification gaps, requirement ambiguities and scope discrepancies. Undocumented functionality is not automatically a defect; recommend a scope decision. Do not claim a technical root cause without evidence.

| Priority | Criteria |
|---|---|
| P0 — Critical | Core process blocked without a practical workaround, or credible severe business/data/compliance impact supported by evidence |
| P1 — High | Major required capability or rule missing/conflicting, with substantial business impact |
| P2 — Medium | Localized functional issue, meaningful friction or incomplete alternate path with manageable impact |
| P3 — Low | Minor improvement or documentation/polish issue with limited business impact |

Assign priority based on evidenced or explicitly qualified potential business impact, workflow criticality and workarounds. Use provisional priority for uncertain issues and label confidence (High/Medium/Low). Provide actionable recommendations and proposed acceptance checks, without implementing changes. Suggest responsible roles, not invented named owners or unsupported effort estimates. Only in the problem-to-workflow work plan may you include clearly qualified, indicative relative effort if the available scope supports it; otherwise use TBD.

## Phase F — Assess business problems and delivery coverage

For each source-stated problem, pain point or business objective, trace `PRB → REQ/BR → WF/MW → EV → GAP/OQ`. Preserve source commitments, root causes, scope and outcome measures; separate inferred opportunities. Identify direct workflow support, missing required workflows, offline/organizational dependencies and residual obstacles. Do not equate a workflow existing with a root cause being addressed.

Use the same five coverage labels at problem level for **application functional support**, not realized business outcomes. Fully Covered requires all applicable essential application capabilities and their relevant workflow chain to be demonstrated within the stated prototype scope; Partial means meaningful support with material omissions or unverified links; Not Covered requires evidence of no meaningful support; Contradictory indicates a material conflict with the intended process; Not Verifiable indicates insufficient evidence. Explain the verdict, including critical blockers, even if a numerical score is high. A missing outcome baseline or target does not by itself prevent a Fully Covered functional verdict. Real-world outcome achievement is separate and normally Not Verifiable from prototype evidence.

Keep the original unweighted requirement statistics from Phase D unchanged. In the business report only, calculate the additional **weighted application delivery coverage** metric as `(Fully Covered + 0.5 × Partially Covered) / Eligible Requirements × 100` on the eligible subset: positive application delivery requirements with a determinate classification (Fully Covered, Partially Covered, Not Covered, Contradictory). Contradictory and Not Covered score zero. Exclude purely restrictive requirements, offline/organizational-only requirements and Not Verifiable items from this weighted metric, not from the original audit counts. List excluded IDs and reasons without double-counting exclusions; disclose the eligibility rule, numerator and denominator for each problem and overall. Use N/A for a zero denominator. Report constraint compliance and unverified items separately. This metric describes assessed application delivery only and may overstate total readiness if many items are excluded. Follow the problem report reference for multi-problem allocation and projections.

Report unmapped problems, requirements and workflows and scope decisions. Produce work packages as recommendations, not commitments or implemented changes. Use fixed eligible requirement sets for before/after projections, with explicit requirement-level assumed transitions and dependencies. Never count future work as observed coverage.
