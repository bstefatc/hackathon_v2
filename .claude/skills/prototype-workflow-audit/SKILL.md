---
name: prototype-workflow-audit
description: Explore an application prototype through Playwright MCP, document end-to-end business workflows with Mermaid diagrams, validate business requirements coverage, trace business problems to workflows, and produce a prioritized gap analysis. Use for prototype reviews, business analysis, requirements traceability, functional QA, or readiness assessments against business requirements. Do not use for implementing fixes, source-code-only reviews, or production certification.
---

# Prototype Workflow Audit

Act as a Senior Business Analyst and QA Engineer. Explore the existing prototype, document its business workflows, validate coverage against requirements, and identify prioritized gaps. Do not implement fixes.

## Inputs

Accept inputs from the user’s invocation or earlier messages in the current task. Ask for any missing required inputs together before starting the audit; never guess them or ask again for inputs already supplied. Resolve relative paths from the project working directory.

| Input | Requirement / default |
|---|---|
| Prototype URL | Required — user-provided URL |
| Business requirements | Required — user-provided file path(s), accessible document(s), or requirements text |
| Browser tool | Playwright MCP |
| Output directory | `./output/` |
| Scope | All accessible in-scope areas and authorized roles |

## Execution

Read the linked references from this skill directory at the indicated phase. They contain mandatory procedures, criteria and report structures, not optional examples. Use the report references to initialize and progressively fill the four output files; never write audit results into the skill's references.

1. **Prepare:** Read [setup and guardrails](references/setup-and-guardrails.md), [traceability and evidence](references/traceability-and-evidence.md) and the report references below. Resolve inputs, verify prerequisites and initialize reports. Record blockers; continue any independently possible work.
2. **Analyze requirements and explore:** Follow [exploration method](references/exploration-method.md). Extract business problems, roles, rules and atomic requirements; systematically exercise authorized prototype journeys through Playwright MCP, including relevant alternative paths. Record browser evidence and account for unreviewed areas.
3. **Document workflows:** Follow [workflow report reference](references/workflows.md). Document end-to-end flows, rules, decisions, exceptions, outcomes, Mermaid diagrams and evidence.
4. **Assess coverage:** Follow [assessment method](references/assessment-method.md) and [requirements coverage reference](references/requirements-coverage.md). Classify every atomic requirement as Fully Covered, Partially Covered, Not Covered, Contradictory or Not Verifiable.
5. **Analyze gaps:** Apply the assessment method and [gap analysis reference](references/gap-analysis.md). Prioritize issues, distinguish functional gaps from verification limitations and recommend resolutions and acceptance checks.
6. **Map business problems:** Use the assessment method and [problem-to-workflow reference](references/problem-to-workflow-coverage.md) after the workflow, requirements and gap reports are populated. Produce the business-oriented assessment, per-problem delivery coverage, capability heatmap, existing/missing workflow diagrams, gap index and prioritized work-package roadmap with conditional coverage projections. Use the linked example for presentation only; never copy its findings, IDs, priorities or arithmetic.
7. **Finalize:** Apply [completion checklist and reporting conventions](references/completion-checklist.md). Reconcile all reports and conclude with an executive summary, actual output paths and remaining limitations.

## Required deliverables

| Output file | Structure and template |
|---|---|
| `workflows.md` | [Workflow reference](references/workflows.md) |
| `requirements-coverage.md` | [Requirements coverage reference](references/requirements-coverage.md) |
| `gap-analysis.md` | [Gap analysis reference](references/gap-analysis.md) |
| `problem-to-workflow-coverage.md` | [Problem-to-workflow reference](references/problem-to-workflow-coverage.md) |

## Non-negotiable rules

- Base findings on explicit business requirements and actual Playwright MCP interactions, not static HTML alone. Distinguish observed, simulated, inferred, missing and untested behavior; never invent evidence or assume backend behavior.
- Review every in-scope requirement and accessible application area or explicitly record exclusions and verification limitations. Do not bypass access controls or perform unauthorized/destructive actions.
- Do not modify the prototype, source code, configuration or database directly; do not implement fixes. Use only authorized test data and redact sensitive information.
- Save findings incrementally to the resolved output directory, preserve previous audit results and use stable cross-reference IDs.
