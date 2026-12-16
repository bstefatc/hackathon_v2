# Workflow documentation — report reference

Use this reference to create `workflows.md` in the resolved output directory. Do not edit the reference itself. Replace placeholders with evidence-backed findings; leave no unexplained placeholders.

## Required content

- Audit scope, roles and environment; evidence legend.
- Application inventory: `Screen ID | Role | Route/state | Screen/actions | Review status | Evidence IDs | Limitations`.
- Workflow catalog: `Workflow ID | Name | Actors | Business problem IDs | Requirement IDs | End-to-end outcome | Evidence IDs`.
- For each workflow: business objective, actors, trigger, preconditions, main flow, alternate/exception paths, business rules/validations, postconditions, observed vs expected behavior, linked requirements/problems/evidence, limitations and Mermaid diagram.
- Required but missing workflow register: `Missing workflow ID | Name | Business purpose | Actors | Problem / requirement IDs | Expected flow | Missing or blocked capability | Evidence IDs / limitation | Gap IDs (when assigned)`. Use MW IDs only for source-backed required workflows with no meaningful observed implementation; use WF IDs for observed partial flows and identify their missing steps. Do not count MW items as discovered workflows. An inaccessible workflow is unverified, not confirmed missing.
- Evidence log: `Evidence ID | Role | Route/state | Steps and test data (redacted) | Expected | Actual | Evidence type | Result | Screenshot/link`.
- Exploration reconciliation: reviewed/partial/blocked/unreviewed areas and untested branches.

Illustrative diagram pattern only (replace with actual steps and omit unobserved branches or label them explicitly):

```mermaid
flowchart TD
    A[Observed entry] --> B{Observed decision}
    B -->|Valid input| C[Observed outcome]
    B -->|Invalid input| D[Observed validation]
    D --> B
```

## Workflow documentation method

Group connected interactions by business purpose rather than by individual screen. Assign workflow IDs and document actors, trigger, preconditions, inputs, steps, decisions, rules, validations, alternate and exception paths, resulting states, outputs and postconditions.

- Link each step or relevant branch to requirements, business problems, screens and evidence IDs.
- Clearly separate observed current-state behavior from expected but missing steps and inferred behavior. Do not represent an untested or proposed path as implemented.
- Include a valid Mermaid flowchart for each workflow with meaningful branches and outcomes. Use sequence/state diagrams additionally only where they clarify interactions or transitions. Label nodes for expected-but-missing, simulated or unverified behavior when included, and use a legend. Do not fabricate paths to make a diagram look complete.
- Document cross-role handoffs, entry/exit conditions and blocked portions explicitly. If a business process cannot be completed, document the reachable portion and the blocker.

## Report skeleton

Use the following headings and empty table headers as a starting point. Add rows from actual findings; do not treat empty tables or illustrative diagrams as evidence.

# Workflow documentation

## Audit metadata and scope

- Audit date / run ID:
- Prototype URL:
- Requirements sources and revisions:
- In-scope roles and areas:
- Exclusions and limitations:
- Report status: Draft / Complete within stated scope / Partial — blockers/remaining work


## Evidence legend and environment

Describe available roles, test environment and evidence types.

## Application inventory

| Screen ID | Role | Route/state | Screen/actions | Review status | Evidence IDs | Limitations |
| --- | --- | --- | --- | --- | --- | --- |

## Workflow catalog

| Workflow ID | Name | Actors | Business problem IDs | Requirement IDs | End-to-end outcome | Evidence IDs |
| --- | --- | --- | --- | --- | --- | --- |

## Workflow details (repeat for each WF ID)

### WF-ID — Workflow name

- Business objective and linked problems:
- Actors, trigger and preconditions:
- Inputs and test data (redacted):
- Main flow and observed outcome:
- Decisions and alternative/exception paths:
- Rules and validations:
- Resulting state, outputs and postconditions:
- Expected versus observed behavior:
- Linked requirement, screen and evidence IDs:
- Limitations and untested branches:
- Mermaid diagram (based on actual findings):

## Required but missing workflows

| Missing workflow ID | Name | Business purpose | Actors | Problem / requirement IDs | Expected flow | Missing capability | Evidence IDs / limitation | Gap IDs |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |

## Evidence log

| Evidence ID | Role | Route/state | Steps and test data (redacted) | Expected | Actual | Evidence type | Result | Screenshot/link |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |

## Exploration reconciliation

List reviewed, partially reviewed, blocked and unreviewed areas and untested branches. Include permitted test data and cleanup status.
