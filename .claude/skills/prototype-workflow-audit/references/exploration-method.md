# Requirements analysis and browser exploration

## Phase A — Understand the business requirements

1. Read all supplied requirements sources in scope. Extract business problems, objectives, actors, permissions, functional and non-functional requirements, business rules, constraints and acceptance criteria.
2. Record source references for every item. Separate explicitly stated facts from assumptions and interpretation. Do not manufacture acceptance criteria where the source is ambiguous; record open questions.
3. Build the initial requirements matrix and business-problem register. Include rules that are independently assessable as requirement items, linked to their source.
4. Identify expected workflows, important role/state combinations and risk-based negative tests. Use this list to guide browser exploration without biasing observations.

## Phase B — Systematically explore the prototype

1. Open the supplied URL via Playwright MCP. Record the initial state, available navigation and role/session context.
2. Inventory all reachable menus, routes, screens, tabs, dialogs, tables, forms, buttons and meaningful states. Maintain an exploration queue by role, screen and state; mark each entry Reviewed, Partially Reviewed, Blocked or Not Reviewed with a reason where applicable.
3. Follow realistic end-to-end journeys, not just isolated pages. Test navigation, creation/editing, search/filter, approvals/rejections, status transitions, cancellation, recovery and other functions only where relevant to the prototype.
4. Exercise happy paths and applicable alternate/negative paths: required inputs, invalid formats, boundary values, duplicate entries, permission-dependent actions, empty/error states, and allowed/forbidden state transitions. Record which checks were skipped and why. Do not try to bypass access controls.
5. Explore each authorized role and relevant role-specific journey, using the provided accounts or visible role switcher. A role switcher alone does not establish server-side access enforcement. Use fresh or resettable test state when needed and permitted.
6. Revisit ambiguous results safely where practical. Check visible state after navigation or reload if persistence matters, but distinguish UI/session persistence from verified backend persistence.
7. Capture actual steps and outcomes with `EV` IDs and update the inventory, evidence log, workflows and preliminary coverage incrementally. Do not claim a screen has been reviewed based only on navigation labels, HTML or screenshots without meaningful interaction.
8. Reconcile the exploration queue with requirements and discovered links. Stop when reachable in-scope areas and relevant branches have been reviewed or explicitly accounted for; record time/tool/access limitations and remaining checks. Do not imply exhaustive state-space testing.
