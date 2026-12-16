# Traceability and evidence conventions

Preserve existing source IDs. Where absent, assign stable audit IDs and retain the original source locator (file, heading, line or paragraph). Split compound requirements into independently assessable child items, without losing the parent relationship or silently changing meaning. Count atomic requirements once in metrics; show parent rollups separately.

Use these ID prefixes when new identifiers are necessary:

| ID | Meaning |
|---|---|
| `PRB-001` | Business problem, pain point or business objective |
| `REQ-001` / `REQ-001.1` | Requirement / independently testable child |
| `BR-001` | Business rule, linked to source requirements where applicable |
| `WF-001` | Discovered end-to-end workflow (including incomplete observed flows) |
| `MW-001` | Required but missing workflow, supported by source requirements; not an observed flow |
| `WP-001` | Proposed work package in the business coverage roadmap |
| `UI-001` | Screen, dialog or materially distinct UI area |
| `EV-001` | Browser observation or attempted check |
| `GAP-001` | Gap, inconsistency or scope discrepancy |
| `OQ-001` | Open question or decision needed |

Preserve existing IDs even if they use different prefixes. Missing workflow records cite the requirement and relevant absence/blocked evidence, not fabricated successful interactions. Proposed work packages reference existing gap and question IDs.

Record each observation with evidence ID, role, relevant route/screen, initial state, interaction steps, expected result if known, actual visible result, outcome and any evidence limitations. When useful and permitted, save screenshots under `evidence/` and reference relative paths. Evidence records live in the `workflows.md` evidence log; do not invent links, screenshots or successful interactions.

Classify individual findings independently of coverage status:

| Evidence type | Meaning |
|---|---|
| Observed | Directly demonstrated through browser interaction, within the tested scope |
| Simulated | Demonstrably mocked, stubbed or explicitly identified as simulated; do not infer simulation merely from UI appearance |
| Inferred | Plausible interpretation not demonstrated; state the basis and uncertainty |
| Missing | Expected UI behavior absent after sufficient targeted exploration; scope the claim |
| Not tested | Blocked, inaccessible, unsafe to exercise, or otherwise unverified |
