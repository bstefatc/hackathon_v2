# Report conventions, completion gate and final response

## Report conventions

Use the following report structures. Replace placeholders with actual findings; use N/A with rationale for genuinely inapplicable sections. Use stable IDs across all files, relative Markdown links and readable tables. Include run metadata, scope and limitations in each file. Place the executive summary in `gap-analysis.md` and summarize the same results in the final response.

## Completion gate

Before finalizing, check and correct the reports:

- Every in-scope source requirement is represented exactly once at the atomic level or explicitly excluded with justification.
- Every source-stated business problem is represented; mappings and unmapped items are transparent.
- Every reachable in-scope UI area, role and relevant alternate path is reviewed or explicitly marked partial, blocked or unreviewed.
- All workflow IDs, evidence IDs, requirement IDs, gap IDs and question IDs resolve to their corresponding records; no unsupported observations or fabricated artifacts.
- Each coverage status follows its definition; counts and denominators reconcile; diagrams distinguish observed and unverified behavior.
- The problem-to-workflow report includes per-problem and cross-cutting counts, weighted delivery coverage with eligible denominators and exclusions, a capability heatmap, a problem-to-workflow map, per-problem workflow diagrams and detailed assessments, gap index, work packages, dependency sequence, conditional coverage projections and outcome limitations. Use N/A with rationale when not applicable.
- Reconcile weighted delivery calculations with unique atomic IDs and the unchanged unweighted requirement matrix. Check shared requirements, exclusion reasons, constraint compliance, zero denominators, rounding and fixed projection cohorts; verify that proposed status transitions do not double-count and projected coverage is not presented as observed. Do not equate outcome measurability with application coverage.
- Every missing workflow and proposed work package resolves to a documented source-backed record; gap priorities remain consistent with the original P0–P3 scale. No example-specific facts, priorities, IDs or percentages have been carried into the live audit.
- All four Markdown deliverables exist, contain actual findings or explicit blockers, and have been updated consistently. Check Mermaid syntax where a renderer is available; disclose if diagrams were not render-validated.
- No prototype code/configuration was changed; sensitive information is redacted; any permitted UI-created test data and cleanup status are reported.

Mark each report `Complete within stated scope` or `Partial — blockers/remaining work` based on actual execution. A blocked or limited review is not an exhaustive audit. Never claim completion simply because files exist.

## Final response

Conclude with a concise executive summary containing:

- Actual audit scope, accessible roles and important limitations.
- Number of workflows discovered and whether major journeys can be completed.
- Total assessed requirements, count by each coverage status and fully covered percentage (or N/A).
- Most important business-problem coverage findings and P0/P1 gaps, if any.
- Recommended next steps and open decisions, in priority order.
- Actual paths to all four deliverables, any evidence directory, and any remaining blockers.

Do not implement fixes or modify the prototype. End after delivering the audit and recommendations.
