# Test design — select techniques by risk

| Technique | When to use | Minimal useful selection |
| --- | --- | --- |
| Equivalence partitioning | Inputs, role groups, response categories | One representative per materially distinct valid/invalid class; separate missing/null/empty only if handled differently. |
| Boundary value analysis | Ordered values, sizes, ranges, dates | At each relevant boundary, test the boundary and adjacent value(s) that distinguish valid/invalid or different rules. Use actual domain precision, not guessed limits. |
| Decision tables | Business rules with interacting conditions | One case per feasible distinct outcome/rule; collapse don't-care conditions. Include denied combinations and priority conflicts. |
| State transitions | Workflows, lifecycle, retries | Allowed transitions, important forbidden transitions, terminal states and repeated events where relevant. Check state after rejection. |
| Scenario/use-case testing | User journeys or cross-component contracts | One representative critical journey, alternate paths only if they expose different risk. |
| Pairwise/combinatorial | Several independent factors | Use valid pairwise combinations when full Cartesian coverage is excessive; explicitly cover high-risk higher-order interactions. |
| Error guessing / exploratory | Historical defects, concurrency, unusual inputs | Target credible regressions, races, retries, stale sessions and recovery. Use exploratory charters where an exact oracle is unavailable. |
| Code/branch analysis | Existing implementation or diff | Inspect guards, side effects, errors and changed call sites. Derive tests of observable contracts; don't mirror every branch or private helper. |

## Risk checklist (apply only where relevant)
- Permissions: anonymous, allowed/denied role, resource ownership, cross-tenant access.
- Data: validation, exact boundaries, duplicate/missing records, persistence and atomicity.
- Workflow: ordering, idempotency, invalid transitions, conflict, interrupted operations.
- API: contract/status/error code, meaningful response fields and state after writes/rejections.
- UI: critical task, input feedback, loading/empty/error states, keyboard/accessibility or responsive behaviour where required.
- Regression: changed behaviour, previous incidents, shared dependencies and high-impact side effects.

## Stop rules
- P0: critical data/security or core workflow; P1: important business rules and credible regressions; P2: lower-impact distinct behaviours. Priority is risk, not test type.
- Select the lowest trustworthy test layer. A real HTTP contract or browser integration adds value only where a lower layer cannot expose the same failure.
- For every candidate ask: what specific defect would this catch, and which assertion would fail? If no answer, remove it.
- Deduplicate by precondition + action + distinct oracle/risk, not by title. Parameterize genuinely equivalent mechanics; don't hide different business rules in one opaque mega-case.
- Stop when significant rules/risks are covered or explicitly deferred/blocked. No quota, permutations for their own sake, trivial getter tests or happy-path clones.

References: [ISTQB CTFL v4.0, test analysis and design](https://istqb.org/certifications/certified-tester-foundation-level-ctfl-v4-0/); [ISTQB model-based testing](https://istqb.org/certifications/certified-tester-model-based-tester-ct-mbt/). Layer selection, priority and stop rules are project guidance, not ISTQB mandates.
