> **Status.** Proposed by Maksym Dragomirov on 14 December 2026, drafted with AI agents (Claude Opus 5.5 and GPT-6.3 Astra). Builds on Oleg Kuts's [Bench Guide v3.2](../oleg-bench-guide-v3-1/README.md). Not reviewed by the team. Not a team decision.

**FACT** · The technical overview for the Bench Guide v3.2 **prototype**. It adapts Oleg's design (S-302) to a local browser mock. The proposal's production architecture (Python, SQLite, PDF on one hall-office PC) is described but not built here.

# Technical Solution Overview · Bench Guide v3.2 prototype

| Field | Value |
|---|---|
| Status | Signed off by the author for the prototype build. Not reviewed by the team |
| Based on | [`01-business-statement.md`](business-statement.md) v1.0 (author's Gate A sign-off, Maksym Dragomirov, 14 December 2026) |
| Author's Gate B sign-off | Maksym Dragomirov (tech lead and PM, in chat) · "Approve as Tech lead + PM" |
| Date signed off | 14 December 2026 |
| Version | 1.0 · 14 December 2026 |

## Proposed solution

**AI INTERPRETATION** · A browser-only, clickable prototype of the hall-office app for one synthetic Electronics hall. It tests hypotheses H1–H5 ([ost.md](evidence/opportunity-tree.md)) as a walkthrough with technicians, a lead and Quality, not on the floor. The A6 Bench Card is the central object: it is written, verified, printed, pulled and replaced on one workbench screen. Design: [DESIGN.md](design/DESIGN.md). Product: [PRODUCT.md](design/PRODUCT.md).

## MVP scope

| Item | Linked hypothesis / opportunity | In / Out |
|---|---|---|
| Role switcher (technician, shift lead, Quality, hall admin), standing in for a personal IT login | Guardrail E-312, A-103 | In (simulated) |
| Station rail with state: Verified, Stop Card, Pulled, Unclassified | H1, H2 · OP-1, OP-4 | In |
| Author a revision: steps, pre-switch-on checks, safety copy, call role | H1, H5 · OP-1, OP-7 | In |
| Verify by running the station (tick and confirm) → `ST-xx · Rev X` goes live with date and role | H1 · OP-2 | In |
| Bench Card print preview and browser print | H1 · OP-1 | In |
| Print block with a reason for unclassified or unverified stations | H2 · OP-4 | In |
| Pull a card (lead), Stop Card at safety stations, Rev B replaces at once, unrecovered spares logged | H2 · OP-3 | In |
| "October: no verifier free" toggle that holds Stop Cards | H2 · OP-4 | In |
| Quality classification of stations | H2 · OP-4 | In |
| Handover checklist against the change strip | H2 · OP-3 | In |
| Read-only Hollow link with rule labels (placeholder, no live owner, not in index, another version) | H3 · OP-5 | In |
| First-Hour Walk and Change strip prints, the same for everyone | H4 · OP-6 | In |
| Revision history, role only | H5 · OP-7 | In |
| Weekly hall report with cells under 5 and single-technician units hidden | Guardrail · A-105 | In |
| Simulated print failure, retry, reset demo | All, state coverage | In |
| Real logins, server, SQLite, PDF engine, real printer, wiki write-back, translation, second hall, near-miss notes | — | Out |

## User experience

Journeys J1–J9 are in the [prototype brief](prototype-brief.md). **v2 design (14 Dec 2026, user-chosen A+B):** home asks "What do you need to do?" with role task buttons, above an advent board of 10 station doors with plain-language status. Each station page shows the card with "What happens next" and one big action. Guided step-by-step flows. A Larger text switch. See [DESIGN.md](design/DESIGN.md).

## Architecture

**AI INTERPRETATION** · A single-page app with no backend. [C4 context and containers](architecture/c4.md). Decision: [ADR 0004](architecture/adr-browser-prototype.md).

```mermaid
flowchart LR
  U["Technician / lead / Quality / hall admin (role picker)"] --> UI["React SPA (Vite, 127.0.0.1)"]
  UI --> ST["State reducer (pure domain rules)"]
  ST --> LS[("localStorage (demo state, optional)")]
  FX["Seed fixtures: 10 synthetic stations + 24 organiser Hollow rows"] --> ST
  UI --> PR["Print stylesheet → browser print dialog"]
```

- **Domain module** (`src/domain/`): pure TypeScript types and a reducer for stations, revisions, card states, pulls, spares, handover and report aggregation. Unit-testable and free of React.
- **Rules:** a revision can go live only with a verify tick and at least one step. Print is allowed only when the station is classified and has a live, unpulled revision. A pull on a safety station shows the Stop Card. Spares never block. Report cells under 5 and single-technician units are hidden.
- **Fixtures** (`src/fixtures/`): invented stations (A-104 safety classes, labelled invented). The Hollow rows are copied from the organisers' synthetic CSVs (S-308, S-309): the page IDs listed in the evidence audit.

## Technology stack

React 19, TypeScript, Vite 8, Tailwind CSS 4 and shadcn/ui (Base UI) from the repository starter. Nunito, Atkinson Hyperlegible and Lexend are self-hosted through @fontsource, with no runtime fetch. Rationale: the repository's prototype standard, with zero backend and zero network.

## Integrations

None. The Hollow is simulated read-only from a synthetic snapshot. FORGE, ElfHR, LISTA and IT logins are not touched (PIP-24).

## Technical requirements

- **Privacy:** no personal fields exist in the data model. Roles only. The report is hall-level and never shows roles (EIR-49–EIR-51). Synthetic data is marked on screen.
- **Security:** dev server bound to `127.0.0.1` (starter default). No external requests. No AI SDK.
- **Reliability:** state survives a reload through `localStorage`. If storage is blocked, the app runs in memory and says so. Reset restores the seed.
- **Accessibility:** keyboard-complete journeys, visible focus, state as word plus shape plus colour, text contrast of 4.5:1 or more ([DESIGN.md](design/DESIGN.md)).
- **Performance:** a static bundle. Interaction feedback within 100 ms. The only delay is a simulated 600 ms in print preparation.

## AI delivery strategy

**FACT** · Models used in this pod, 14 December 2026:
- **Claude Opus 5.5:** discovery, the Business Statement, design and this overview. Browser QA and critique.
- **GPT-6.3 Astra (Codex):** a read-only citation audit of the proposal (68 IDs checked, mismatches applied). Implementation of the clickable mock from PRODUCT.md and DESIGN.md.
- **Human-owned:** Gate A and Gate B sign-offs, the team's choice of package, and any decision to run a floor trial.
The product contains no AI.

## Delivery plan

The author decided on 14 December 2026 for **design deliverables only: design docs, a clickable mock and static screens**. There are no implementation specs (Spec Kit) and no automated test harness.

1. Scaffold the build and run `npm ci`. Implement the clickable mock from PRODUCT.md and DESIGN.md: domain rules, fixtures and views (Astra).
2. `npm run build`, then browser QA of J1–J9 at 1280 px and 390 px (Opus). Fix and retest.
3. Capture static screens of every important screen and state into [`design/screens/`](design/screens/desktop-home.png). Record the evidence in the brief.

## Testing strategy

- Acceptance: J1–J9 in the prototype brief, run in a real browser, with captures as evidence.
- `tsc --noEmit` and the Vite build must pass. No unit or e2e harness (out of scope by request).
- Release gate: every journey passes or is recorded as blocked. No claim of visual QA from a build alone.

## Risks

| Risk | Assumption | Mitigation |
|---|---|---|
| The invented safety classes are mistaken for real ones | A-104 | "Invented for demo" label on the classification and in the report |
| The suppression floor of 5 is read as Council-approved | A-105 | Shown as "proposed floor, pending Council" |
| Pull and replace roles are read as agreed | A-103 | The ledger says "team proposal" next to the pull rule |
| A browser print preview differs from real A6 output | A-102, A-107 | Print CSS at A6. Real printing marked untested |
| Stakeholders treat the mock as approval | — | A footer: "Prototype · synthetic data · no stakeholder has approved this design" |
