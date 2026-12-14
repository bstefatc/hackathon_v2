**FACT · Proposal status** · Written by Codex with the requester on 14 December 2026. Awaiting team review.

# Station guidance proposal and grilling results

**FACT · Decision record** · The requester approved Business Statement v0.1 for Gate A as PM and customer-facing reviewer, then Technical Solution Overview v0.1 for Gate B as PM and tech lead on 14 December 2026. These approvals cover design and planning for this candidate. Team selection, spending, a live pilot and release remain open. [Q1–Q38](#grilling-results)

**Full v0.1 documents** · [Business Statement](electronics-station-guidance/01-business-statement.md) · [Technical Solution Overview](electronics-station-guidance/02-technical-solution-overview.md)

## Business statement

**ASSUMPTION · H1** · We believe seasonal workers at an unfamiliar station could resolve routine questions with verified printed guidance and still reach a qualified person for judgment calls. If this works, experienced staff can spend more time teaching. Include both new and returning workers. [Q1–Q9](#business-scope)

**ASSUMPTION · Trial design** · Test a reduction of at least **50% in routine interruption minutes per staffed observation hour** during the first four weeks of the October 2027 intake. Baseline **UNKNOWN — needs observation under usual practice in comparable staffed areas**. Exclude supervision, training and mandatory referrals. A missing or zero baseline makes the comparison inconclusive. [Q2, Q7](#business-scope)

**AI INTERPRETATION** · Compare usual practice, a walkthrough with simple labels and the proposed guidance off the floor first. Choose the least costly option that meets the criteria. For any authorized pilot, match workload and coverage across groups. Check correct completion and access to help even when fewer people ask questions. Deduct preparation, review, translation, replacement and extra peer support from time saved through 23 December 2027. Require a positive balance, no reduction in correct completion, no increase in unmet help or overtime and no attributable production loss. Stop for stale or unsafe guidance, failed escalation or a privacy breach. [Q7–Q9](#business-scope)

## Technical solution overview

**AI INTERPRETATION · Proposed demo** · Run one fictional station offline. Import conflicting examples, show why the rules flag them and block publication until a qualified second person reviews the answer. Print a card, use it and move the example item. Withdraw the old version, show affected displays and verify physical replacement across shifts. A missing copy stays visible as unresolved work. [Q11–Q24](#product-and-demonstration)

```mermaid
flowchart LR
    Staff[Staff browser] -->|React and TypeScript| App[Spring Boot REST API]
    App --> DB[(PostgreSQL)]
    App -->|Reviewed revisions| PDF[Local PDF renderer]
    PDF --> Paper[Printed guidance]
    Paper --> Worker[Worker at station]
    Worker -->|Uncertainty or change| Human[Qualified helper]
    Human -->|Correction| Staff
```

**AI INTERPRETATION · Architecture** · Use one deployable application with modules for intake, review, publication, distribution and reporting. Bind each publication to exact revisions, language editions and displays. Check permissions, expiry and independent approval on the server before issue. Invalidate affected publications and open removal tasks together. Keep the aggregate pilot worksheet separate from operational reporting. [Q17–Q23](#product-and-demonstration) · [Q25–Q31](#architecture-and-delivery)

**FACT · AI boundary** · The requester limited AI to the development process. The application, operational content and translations use no AI. [Q13](#product-and-demonstration) · [Q32–Q38](#architecture-and-delivery)

**AI INTERPRETATION · Delivery** · Developers may use AI to draft code and tests from approved specifications. QA independently derives counterexamples. Security reviewers check access controls, data handling and logs. Run repeatable checks in GitLab CI, rehearse the offline bundle and have a human decide whether to promote it. Demonstrate one engineering suggestion, the human correction and the resulting test. Keep confidential inputs out of external tools. [Q32–Q38](#architecture-and-delivery)

**ASSUMPTION · Before a build or trial** · Verify offline startup on the demo host, CI runner capabilities and qualified review coverage. Rehearse a missed copy and a shift change. Resolve staffing, operational authority and measurement safeguards before any live trial. [Q8](#business-scope) · [Q20–Q23](#product-and-demonstration) · [Q31–Q35](#architecture-and-delivery)

## Grilling results

**FACT** · Q1–Q38 summarize the requester's written decisions on 14 December 2026. The references track this discussion only. Targets and design choices still need testing.

### Business scope

| Decision | Agreed direction |
| --- | --- |
| Q1 | Evaluate repeat questions, responsibility for updates and teaching effort. Measure independence separately. |
| Q2 | Keep safe independence as the long-term goal. Measure staff time, correct completion and access to help. |
| Q3 | Review the full problem list and select one station use case for a detailed test. |
| Q4 | Compare existing candidates independently and reuse lessons without adopting an entire proposal. |
| Q5 | Include first-season workers and returners at unfamiliar stations. Keep help open to everyone. Propose the operating department as owner. |
| Q6 | Separate stable routine answers, changes requiring confirmation, procedures requiring verification and expert judgment. |
| Q7 | Test the 50% reduction in minutes defined in H1. Require positive net time, correct work, reachable help and protection of production and overtime. |
| Q8 | Require an owner, qualified reviewer, backup, protected time and authority to withdraw obsolete material the same day across shifts. |
| Q9 | Compare against a walkthrough with simple labels and choose the least costly option that meets the criteria. |
| Q10 | Record the requester's Gate A approval in both the PM and customer-facing reviewer roles. |

### Product and demonstration

| Decision | Agreed direction |
| --- | --- |
| Q11 | Connect preparation, verification, publication and use at the station. |
| Q12 | Give staff a digital back office and workers printed guidance. Require no new bench devices. |
| Q13 | Use AI only in engineering. Keep the application, guidance preparation and translation free of AI. |
| Q14 | Let existing staff combine responsibilities where time and independent approval permit. |
| Q15 | Demonstrate conflicting sources, verification, issue and use, then move the example item, withdraw the old answer and replace it. |
| Q16 | Cover one hall, one representative station and all four knowledge categories end to end. |
| Q17 | Combine CSV imports with manual contributions. Use deterministic grouping and human review. |
| Q18 | Reuse structured entries across stations and keep their source references. |
| Q19 | Record draft, review, independent approval and publication. Preserve history, expiry and withdrawal. |
| Q20 | Track removal and replacement at designated displays. Rehearse missing loose copies. |
| Q21 | Print a station card, first-day guide, change summary and escalation card. |
| Q22 | Demonstrate human-verified English and German editions. Reopen review when source material changes. |
| Q23 | Separate operational reporting from a manual worksheet with synthetic pilot aggregates. Avoid individual tracking. |
| Q24 | Expand first to a second station sharing one entry once the initial journey works. |

### Architecture and delivery

| Decision | Agreed direction |
| --- | --- |
| Q25 | Build a modular monolith. |
| Q26 | Use React, TypeScript, Tailwind and shadcn/ui with a Java Spring Boot REST API. |
| Q27 | Persist records in PostgreSQL. |
| Q28 | Enforce staff permissions on the server. Use synthetic accounts and prevent self-approval. |
| Q29 | Explain duplicate, alias, missing metadata and conflict flags. Block unknown material pending human review. |
| Q30 | Render PDFs on the server using a packaged browser. |
| Q31 | Package the demo for offline use with Docker Compose and local assets. |
| Q32 | Provide an engineering harness for development, QA, security and CI/CD. Log AI contributions and human decisions. |
| Q33 | Automate critical scenarios and verify the physical handover manually. |
| Q34 | Give QA, security and code reviewers independent contexts and explicit responsibilities. |
| Q35 | Require GitLab CI and a human release decision. A runner outage requires signed equivalent local evidence and explicit acceptance by the release owner. |
| Q36 | Use standard Maven, npm, Compose and GitLab jobs directly. Omit custom launcher scripts. |
| Q37 | Preserve suggestions, human corrections and reproducible test results. Identify simulated failures separately. |
| Q38 | Prioritize essential checks. Defer automated agent orchestration and a dedicated dashboard. |
