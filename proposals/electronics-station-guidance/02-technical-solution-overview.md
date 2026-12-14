**FACT · Proposal status** · Written by Codex with the requester on 14 December 2026. Awaiting team review. Requester approvals apply to this proposal only.

# Technical Solution Overview · Electronics station guidance

| Field | Value |
|---|---|
| Status | Gate B approved · ready for specification and planning |
| Based on | [Business Statement v0.1](01-business-statement.md) · Gate A approved 14 December 2026 by the requester in both roles |
| Approver (GATE B) | Requester · joint PM and tech lead decision |
| Date approved | 14 December 2026 |
| Decision | **FACT** · The requester approved v0.1, the supporting architecture and the development harness in writing. [Decision record](../station-guidance-grilling.md) |
| Version | 0.1 · 14 December 2026 · Challenge F |

**FACT** · [Grilling decisions Q1–Q38](../station-guidance-grilling.md#grilling-results) · [Public challenge sources](01-business-statement.md#source-key) · [Simulated stakeholders](../../AGENTS.md) · [Synthetic datasets](../../README.md#where-we-are)

## Proposed solution

**AI INTERPRETATION · Recommendation** · Give hall staff one place to compare conflicting sources, verify a local answer, publish it on paper and find every designated display affected by a change. The worker at the bench gets a short answer or a specific route to qualified help. The value over a walkthrough and simple labels depends on whether keeping guidance current saves more staff time than it consumes. [H1](01-business-statement.md#hypothesis) · [S-006, lines 370–374 · S-015, §1 · S-017, §§1, 3](01-business-statement.md#source-key)

**FACT · Scope decision** · The requester selected one representative Electronics station, four kinds of knowledge, a digital back office, printed guidance and a complete change scenario. The application uses deterministic rules and human-authored guidance. AI is confined to the engineering process. [Discovery decisions Q11–Q33, 14 December 2026]

## MVP scope

**AI INTERPRETATION** · Each row implements or tests [H1 and the four opportunities](01-business-statement.md#current-state). The first expansion candidate is a second station sharing an entry.

| Item | Hypothesis / opportunity | Scope |
|---|---|---|
| F1 · CSV import, manual entries, provenance, duplicates and competing records | H1 · O1–O3 | In |
| F2 · Version history, independent approval, ownership, expiry and English/German review | H1 · O1–O4 | In |
| F3 · Station card, first-day guide, change summary and escalation card as PDFs | H1 · O1–O4 | In |
| F4 · Immediate withdrawal, display checks, replacement tasks and shift handover | H1 · O2, O4 | In |
| F5 · Operational dashboard and separate manual pilot worksheet with synthetic aggregates | H1 · O4 | In |
| F6 · Staff permissions, local persistence and reproducible offline demo | H1 · O1–O4 | In |
| More populated stations, additional languages, advanced reports and cross-hall reuse | H1 · O1–O4 | Later, after the first journey passes |
| Live system connections, individual worker analytics and autonomous answers | H1 · O1–O4 | Out. No AI in the product or content workflow. |

## User experience

**AI INTERPRETATION · Five-minute demonstration** · Use a clearly marked training station and fictional staff accounts. Show prepared physical cards alongside the live application. Identify the demonstration shelf location as staged. [S-099, pp. 7–8 · E-302](01-business-statement.md#source-key)

1. **Find a conflict.** The coordinator imports the wiki index and text files. Two tray locations come from different contexts. A technician checks the mock shelf, enters the observed location and links both sources.
2. **Make the publication decision.** A separate qualified reviewer checks the entry. Publish the routine location. For board revisions, direct the worker to qualified confirmation. Keep FORGE instructions open until the operator verifies the route. An expert judgment always goes to a person.
3. **Use the answer.** A newcomer follows the printed directions without a phone. Show where to find the duty expert and backup. A blocked or unknown procedure never becomes an instruction.
4. **Move the trays.** Withdraw the old version. Try to print it again and show the refusal. Staff remove the physical card, post the verified help route and hand unresolved locations to the next shift.
5. **Recover.** Verify the new location and translation, publish the replacement, confirm the display and show the version history. A print receipt alone cannot close a display task.

**CUSTOMER OPINION** · A technician says loose copies travel between rows and busy staff may ignore paperwork. The Council chair warns that even a role and a week may identify someone. [S-015: 13-december-bench-guide-checks.md, §§1, 3](../../sources/transcripts/13-december-bench-guide-checks.md)

## Architecture

**AI INTERPRETATION** · One Spring Boot application serves the compiled React interface and REST API. Modules own intake, knowledge, approval, publication, distribution and reporting. They share PostgreSQL transactions. The server renders PDFs using a packaged browser. [C4 context and containers](#c4-context-and-containers) · [ADR 0002](#adr-0002) · [ADR 0003](#adr-0003)

**AI INTERPRETATION · Data model** · A knowledge entry links to one or more stations and source records. Each immutable revision has a category, owner role, review deadline, contributors, reviews and language editions. An edition references its exact source revision. Each publication records the exact editions used, template and designated displays. A display task records the location, affected publication, required action and status. Separate tables hold synthetic staff identities and pooled pilot inputs. There is no learner profile. [F1–F6 · Q18–Q23]

**AI INTERPRETATION · Publication rule** · Draft → In review → Approved → Published. Reject to draft, replace through a new revision, or retire to archive. Withdrawal or expiry disables further issue and creates tasks for every affected display. A source change invalidates dependent translations for review. Check eligibility on every render and download. A change during rendering cancels delivery. Previously downloaded files and paper require physical follow-up. [F2–F4 · ADR 0003]

## Technology stack

**FACT** · Q25–Q31 selected a modular monolith, React, TypeScript, Tailwind, shadcn/ui, Java with Spring Boot, REST, PostgreSQL, server-generated PDFs and Docker Compose. [Requester decisions, 14 December 2026]

**AI INTERPRETATION** · Use Vite for the browser build, Java 25 with Maven, Flyway for PostgreSQL migrations and Chromium controlled through Playwright for Java. Pin compatible versions during the first build after approval. Keep the renderer internal with local templates and fonts. [Spring Boot requirements](https://docs.spring.io/spring-boot/system-requirements.html) · [Playwright PDF](https://playwright.dev/java/docs/api/class-page#page-pdf) · [Q26, Q30, Q36]

## Integrations

**FACT** · Only 200 of 203 wiki texts join the 9,000-row index. Dropping the three unmatched texts hides conflicting FORGE routes. [S-103–104, HOL-01534 and HOL-90000–90002 · E-302](01-business-statement.md#source-key)

**AI INTERPRETATION** · Import both CSVs by page ID, retain unmatched rows and flag absent metadata, ownership gaps, identical text, topic aliases and conflicting structured values. Show source context and the rule behind each warning. Unknown text waits for manual classification. Neither popularity nor edit date establishes correctness. No live wiki, FORGE, LISTA, ElfHR, external translation or identity integration. [F1 · Q17, Q29, Q31]

## Technical requirements

**AI INTERPRETATION** · Enforce permissions on every server operation. Use separate synthetic staff accounts for the demo. Independent approval applies to the actual contributor identity, including people with multiple roles. [Q19, Q28 · S-014, §4 Q4 · S-015, §3](01-business-statement.md#source-key)

| Staff role | Authorized actions |
|---|---|
| Coordinator | Import sources, view, draft, submit, publish approved editions, withdraw, distribute, see operational totals |
| Technician | View, draft, submit, withdraw |
| Qualified reviewer | View, draft, submit, independently approve, publish, withdraw, see operational totals |
| Hall lead | View, withdraw, distribute, see operational totals |

**AI INTERPRETATION** · Use Spring Security for staff sessions and server-side checks. Limit pilot worksheet editing to a separate synthetic analyst permission. Operational roles receive no pilot access by default. Keep the two dashboards separate even when the same person presents both. [Q23, Q28 · A-028](01-business-statement.md#business-assumptions)

**AI INTERPRETATION** · Workers need no account. Keep security records separate from role-based operational reporting. Never join pilot data to identity logs. Only synthetic pilot data is permitted in the demo. Real access, retention, suppression and scheduling need review before a trial. [S-002, §6 · S-017, §2](01-business-statement.md#source-key)

**ASSUMPTION** · One prepared laptop can complete the entire journey in five minutes offline. Check import and PDF timings against that rehearsal, persistence across restart and recovery from an interrupted print. Use a single local Compose startup command with preloaded images, health checks and a persistent database volume. Keep demo reset explicit and isolated. Load capacity beyond this station is **UNKNOWN — needs measured concurrent use**. [A-030–035](#delivery-assumptions)

## AI delivery strategy

**FACT · Engineering decisions** · The requester chose specialized engineering roles, independent QA and review, mandatory checks and human release approval. Standard build tools and GitLab CI jobs provide the [development harness](#development-harness). No custom command scripts are needed. [Q32–Q38, 14 December 2026]

**AI INTERPRETATION** · Product and architecture reviewers use AI to challenge requirements and contracts. Engineers use it for code, tests and diagnosis. QA and code reviewers independently test assumptions in fresh contexts. Security reviews permissions and data handling. DevOps and documentation roles prepare the release bundle and evidence. Humans own operational content, translations, merges and release decisions. Keep confidential inputs out of external AI tools. [Engineering responsibilities](#engineering-responsibilities) · [Delivery decisions](../station-guidance-grilling.md#architecture-and-delivery)

**AI INTERPRETATION** · Demonstrate one engineering decision with its original suggestion, human correction and reproducible test. For instance, a join that drops the three unindexed FORGE texts should fail T1. Label staged failures explicitly. Automated agent orchestration and a dedicated dashboard remain optional. [E-302 · Q37–Q38](../station-guidance-grilling.md#architecture-and-delivery)

## Delivery plan

**AI INTERPRETATION** · Proposed milestones follow the [event schedule](https://github.com/bstefatc/hackathon_v2/blob/942882f79243c02f43b909c521688a017a470bb9/AI%20Hackathon%20vol%202%20%E2%80%94%20Santa%27s%20AI%20Pod%20Challenge.pdf) and [approval workflow](../station-guidance-grilling.md). Gate B precedes specifications and implementation. Owners below are responsibilities for the pod to assign.

| Window | Owner and dependency | Exit evidence |
|---|---|---|
| 14 Dec · design | Scope, harness, ADRs and open risks reviewed | Gate B approved in writing, recorded above |
| 15 Dec · after approval | Engineers and QA establish the harness and implement F1–F3 with F6 | One real import → two distinct accounts → verified PDF, plus rejected cases |
| 16 Dec · integration | Engineers complete F4–F5 and language checks. Independent QA and security review the same candidate | Withdrawal across views, restart, offline rehearsal, reviewed evidence |
| 17 Dec · demonstration | Release owner verifies the candidate and rehearses with the presenter | Five-minute journey, failure examples, evidence pack and three-minute Q&A |

**AI INTERPRETATION** · Defer expansion before cutting the agreed scope. If the end-to-end journey or any mandatory check is at risk, take the scope decision back to the PM and tech lead. [Q24, Q33]

## Testing strategy

**AI INTERPRETATION** · Verify merge requests and the exact merged commit. Run [T1–T8](#acceptance-matrix), resolve security findings, package the verified images and rehearse offline before manual promotion. Missing or skipped required checks block release. If a hosted runner is unavailable, the release owner must explicitly accept equivalent signed local evidence. No automatic production deployment. [F1–F6 · Q33–Q38]

**ASSUMPTION · H1** · The pilot worksheet compares routine interruption minutes per staffed observation hour against usual practice. Require a positive baseline and comparable exposure. Show an inconclusive result for missing or zero denominators. A 50% reduction over four weeks is the proposed target. Also check net time through 23 December 2027, correct completion, reachable help, output and overtime. [Approved measurement plan](01-business-statement.md#success-metrics) · [A-025–029](01-business-statement.md#business-assumptions)

## Risks

**AI INTERPRETATION** · The highest operational risk is an obsolete card remaining on the floor. The highest delivery risk is discovering too late that a required tool or runner is unavailable. Test the actual offline host first, rehearse a missing copy and keep the pilot blocked without a qualified owner, backup, protected time and withdrawal authority. [A-027, A-030–035](#delivery-assumptions) · [S-017, §§1–3](../../sources/transcripts/13-december-evening-checks.md)

**FACT** · [Source key and problem references](01-business-statement.md#source-key) · [Project rules](../../AGENTS.md). [Q references](../station-guidance-grilling.md#grilling-results) identify written requester decisions. No pilot, deployment or business result is represented as completed.


## Delivery assumptions

| ID | ASSUMPTION · To verify |
|---|---|
| A-030 | The prepared laptop can run the packaged app, database, fonts and Chromium offline in the five-minute journey. |
| A-031 | A GitLab runner can execute the same checks as a local build. |
| A-032 | Topic aliases and deterministic comparisons preserve conflicting evidence without silently trusting it. |
| A-033 | Staff can provide qualified review independent of the author and verify each language. |
| A-034 | Location tasks and physical checks can keep old instructions off the floor. |
| A-035 | The team can deliver the agreed scope and independent checks in the available build window. |

## C4 context and containers

### Level 1 · System context

```mermaid
C4Context
    title Electronics station guidance
    Person(author, "Coordinator and technician", "Organize sources and verify a local answer")
    Person(reviewer, "Qualified reviewer", "Checks a contribution independently")
    Person(lead, "Hall lead", "Confirms display changes and handover")
    System(kb, "Station guidance", "Reviews sources and issues versioned documents")
    System_Ext(wiki, "The Hollow", "Read-only sample exports")
    Person(worker, "Seasonal worker", "Uses paper and asks an expert when needed")
    Rel(wiki, kb, "Staff import index and text", "CSV")
    Rel(author, kb, "Draft, publish or withdraw by permission")
    Rel(reviewer, kb, "Review editions and translations")
    Rel(lead, kb, "Resolve display tasks")
    Rel(kb, worker, "Staff distribute verified guidance", "Paper")
    Rel(worker, author, "Ask for help or report stale guidance", "In person")
```

**AI INTERPRETATION** · A worker can report a problem without signing in. The coordinator records the affected guidance and display. A report never becomes an employment record. [S-015, §§1, 3](../../sources/transcripts/13-december-bench-guide-checks.md)

### Level 2 · Containers

```mermaid
C4Container
    title Offline demonstration on one prepared laptop
    Person(staff, "Hall staff", "Separate synthetic accounts")
    System_Ext(files, "Local source files", "Approved synthetic CSVs")
    System_Boundary(system, "Station guidance") {
        Container(ui, "Office interface", "React and TypeScript", "Review queue, approvals, displays and dashboards")
        Container(app, "Application", "Java and Spring Boot", "Serves UI and enforces REST permissions and publication rules")
        ContainerDb(db, "Database", "PostgreSQL", "Sources, editions, approvals, display tasks and aggregate examples")
        Container(renderer, "PDF renderer", "Packaged Chromium", "Local print layouts and fonts only")
    }
    Rel(staff, ui, "Operate through a local browser")
    Rel(files, ui, "Select approved files")
    Rel(ui, app, "Authenticated requests and file upload", "Same-origin HTTP on loopback")
    Rel(app, db, "Transactional reads and writes", "SQL")
    Rel(app, renderer, "Render verified editions", "Playwright for Java")
    Rel(app, ui, "Return current document after recheck", "PDF")
```

**AI INTERPRETATION** · The browser runs on the demo host. Compose runs the application with its private renderer process and the database. Only the application exposes a loopback port. The renderer cannot fetch remote assets or read the database. The [engineering harness](#development-harness) builds and tests the system outside the runtime boundary. [ADR 0002](#adr-0002) · [ADR 0003](#adr-0003)


## ADR 0002

**Deploy one Spring Boot application and PostgreSQL**

**AI INTERPRETATION** · Serve compiled React and TypeScript assets and the REST API from Spring Boot. Authorize actions in server-side services. Keep import, content, review, publication, distribution and reporting in distinct modules with one PostgreSQL database. Run the application and database through Compose with local assets, a persistent volume and readiness checks. AI remains in development tools only. [Q13, Q25–Q32]

### Consequences

**AI INTERPRETATION** · A single transaction can withdraw guidance and create display tasks. The team must coordinate migrations, test role combinations and preload database and browser images. A laptop demonstration leaves production identity, hosting, support and authorization open. [A-030–035](#delivery-assumptions)

### Alternatives considered

**AI INTERPRETATION** · A browser-only prototype is useful for rehearsals but cannot exercise server permissions. Separate services complicate atomic updates and offline packaging. SQLite simplifies setup. PostgreSQL supports the intended shared staff workflow and uses the same engine for testing and demonstration. [Q25–Q27]

## ADR 0003

**Bind each printed document to verified revisions**

**AI INTERPRETATION** · Store the exact approved revisions, language editions, template and display assignments used in a publication. Require an independent qualified reviewer. Render only eligible content server-side. Recheck all dependencies before issue and refuse obsolete requests. Source changes return translations to review. A new draft never edits published history in place. [Q18–Q22, Q28–Q30]

**AI INTERPRETATION** · Staff may remove suspect paper immediately. In one database transaction invalidate affected publications and open one removal task per publication and designated display. A scheduler handles overdue reviews. Every print or retrieval also checks the deadline. Replacement requires separate verification and a physical check. Unresolved copies stay visible across shifts. A verified escalation notice can direct workers to a human while the answer remains unavailable. [Q19–Q21 · S-015, §§1–2]

### Consequences

**AI INTERPRETATION** · Staff can identify affected locations without tracking readers. Unregistered copies and old downloads remain a risk. Stop the pilot on a stale card and use verified human help until the hall resolves the incident. [H1 validation plan](01-business-statement.md#validation-plan)

### Alternatives considered

**AI INTERPRETATION** · Version numbers alone give no replacement worklist. Registering every loose copy depends on a complete inventory and extra shift paperwork. Designated locations give staff a checklist they can rehearse. [Q20 · S-015, §1]

## Development harness

### Engineering responsibilities

**AI INTERPRETATION** · Engineers invoke specialized AI assistance when useful. Give QA and code review separate contexts with approved requirements and the change under review. Keep the implementation author's reasoning out of the initial test design. Human owners remain accountable. [Q34, Q37–Q38](../station-guidance-grilling.md#architecture-and-delivery)

| AI-assisted role | Output | Human decision |
|---|---|---|
| Product and architecture | Acceptance criteria linked to H1, opportunity IDs, API contracts and decision records | PM owns scope. Tech lead owns architecture. |
| Backend and frontend development | Spring services, migrations, UI, unit tests and diffs | Engineers verify behavior, maintainability and dependency choices. |
| QA | Independent edge cases, expected outcomes and reproducible defect reports | QA verifies coverage, test reliability and physical exercises. |
| Security | Permission, input handling, privacy and dependency findings | Security reviewer confirms impact and verifies remediation. |
| Independent code review | Findings against the specification and checks for regression | A human reviewer approves the merge after fixes. |
| DevOps and documentation | CI configuration, release inventory, runbook, traceability and AI log | Release owner verifies the artifact and authorizes demo promotion. |

**FACT** · Automated agent orchestration and a dedicated agent dashboard are stretch options. Production deployment is deferred. [Q38]

### Acceptance matrix

**AI INTERPRETATION · Proposed tools** · Use the [Spring Boot test starter](https://docs.spring.io/spring-boot/reference/testing/index.html) with JUnit for domain and permission tests, [Testcontainers for PostgreSQL](https://java.testcontainers.org/modules/databases/postgres/) for persistence and transaction tests, Vitest for UI logic and Playwright for browser journeys. Use a PDF reader independent of the renderer to assert text and revision IDs. Run the same suite against the packaged app for release smoke checks where applicable. [Q26–Q33]

**AI INTERPRETATION** · Each case below needs an automated check. The manual exercise adds evidence of usability. Use synthetic identities, disposable data and a controllable clock. [Q17–Q33 · F1–F6](02-technical-solution-overview.md#mvp-scope) · [E-302](01-business-statement.md#source-key)

| Case | Layer | Required result |
|---|---|---|
| T1 · Import | CSV and database | Retain all 203 text records, including the three unindexed FORGE records. Show tray candidates side by side. Keep unknown text unclassified. Reject a malformed batch without partial writes. |
| T2 · Permissions | API and database | Unauthorized actions and self-approval fail even for a contributor with two roles. Two distinct authorized accounts can complete review. Check every allowed and denied action against the role table. |
| T3 · Versioning | Domain and database | Editing a published answer creates a revision. Historical content stays immutable. A changed source invalidates dependent translations. Reject approval against an older revision. |
| T4 · Printing | API and PDF | Produce all four templates in both approved languages. Assert edition, identifier and correct display. Block unapproved, expired, withdrawn or stale content, including a withdrawal during render. An implementation that always refuses must fail. |
| T5 · Withdrawal | Browser and database | Mark every affected display, including ones referenced through a shared guide. Repeated withdrawal creates no duplicate tasks. Carry open tasks across restart. Printing never confirms removal. |
| T6 · Worker journey | Browser and PDF | A verified location appears. Revision interpretation and expert judgment refer to qualified help. Conflicting reject procedures remain unpublished. Show a verified backup when the first contact is unavailable. |
| T7 · Measurement | Unit and browser | For synthetic examples, verify minutes divided by staffed exposure, missing or zero baselines, costs exceeding savings and a failed safeguard despite lower interruptions. Never present demo figures as field results. |
| T8 · Recovery | Compose and browser | Offline startup works with preloaded assets. Data survives restart. A failed render produces no issued document. For the first rehearsal, restore a clean snapshot of the same packaged candidate and its synthetic database. Once a prior verified release exists, also rehearse rollback to that bundle with its matching database. |

**AI INTERPRETATION · Manual release test** · A second reviewer checks legibility, translation meaning and version labels on physical copies. Rehearse a moved tray, missing spare and unavailable lead. The incoming shift must see the unresolved warning and find qualified help. Document any unobserved step as unverified. [S-015, §§1–2 · S-017, §§1–4](01-business-statement.md#source-key)
