# monday-14-docs: Gate 1 package for 14 December ("Bench Answers")

> **Earlier proposal, not the team's choice.** "Bench Answers" is one of several candidate designs. The team has not chosen a solution ([`../proposals/README.md`](../proposals/README.md) records no decision). The business statement was made solution-neutral in draft v0.6 (13 December 2026); the technical solution overview, ADRs, C4 diagrams, discovery and review files below still describe Bench Answers and its H1, M1–M4, K1–K5 and D1–D5, which are not team decisions.

Everything behind the two documents due **Monday 14 December 2026, 18:00 Kyiv**: the Business Statement and the Technical Solution Overview. Produced by an AI-augmented pod workflow (Claude agents under human review) from this team's own evidence. **It is a proposal for team review. It does not replace `../gate-1/`, and nothing here is approved**: the Gate A and Gate B approver and date fields are blank on purpose and only a named teammate may fill them. Reviews of this package are in [`../review/`](../review/README.md).

## Start here

| Read | What it is |
|---|---|
| [`deliverables/01-business-statement.md`](deliverables/01-business-statement.md) | **Gate A.** Who has the problem, why it matters, hypothesis H1, metrics M1–M4, kill criteria K1–K5, a sensitivity box on how big the benefit could be. D1–D5 are recorded as decided on 2026-12-12 by one team member (decision confirmations, not the gate sign-off). |
| [`deliverables/02-technical-solution-overview.md`](deliverables/02-technical-solution-overview.md) | **Gate B.** What we build (a 3-person, 2-day vertical slice), architecture, stack, AI delivery strategy, AI failure scenarios F1–F9, day-by-day plan, Gate-1 submission logistics. |
| [`discovery/option-assessment.md`](discovery/option-assessment.md) | Why Bench Answers: 7 options scored against the judging criteria and the sponsor's brief. Parts of it predate later changes (see the review). |

## Folder map

| Path | Contents | How to use it |
|---|---|---|
| `deliverables/` | The two gate documents, [`adr/`](deliverables/adr/README.md) (8 architecture decision records, status Proposed; ADR-0001's file name still says "weasyprint" but it now chooses Playwright/Chromium for PDFs) and [`c4/`](deliverables/c4/README.md) (context, container and AI-pipeline diagrams as Mermaid plus rendered SVGs). | Push the two documents (and, if permitted, ADRs and C4) to the pod's GitLab repo. Use the SVGs in the demo. |
| `evidence/` | [`evidence-register.md`](evidence/evidence-register.md) (63 sources S-###, 260 evidence rows E-###, distinct-customer counts), [`assumptions-register.md`](evidence/assumptions-register.md) (A-001..A-062), [`finding-id-map.csv`](evidence/finding-id-map.csv). | `grep "KB:HAL-03 " evidence/evidence-register.md` finds the row for a finding. |
| `discovery/` | The analysis behind the documents: per-interview JTBD summaries, synthesis, opportunity solution tree ([`ost.md`](discovery/ost.md)), JTBD canvas, constraints and numbers, evidence audit, two independent AI critiques with revision logs, a consistency check, a self-check, and [`chat-questions-before-monday.md`](discovery/chat-questions-before-monday.md). | Quote figures only after checking `constraints-and-numbers.md` (it lists which numbers are safe to quote). |
| `docs/` | [`ai-usage-log.md`](docs/ai-usage-log.md): which model did which task and the recorded human decisions (human-check cells still `_pending_`); `workflow.md`: the pod workflow the pack follows. | Evidence for the "AI-first execution" criterion. |

Paths written inside these files (for example `discovery/ost.md`, `deliverables/c4/`) are relative to this `monday-14-docs/` folder.

## Where the evidence comes from

The 260 evidence rows were imported 1:1 from the team's findings table in PR #10 (`knowledge/findings.csv`), which AI agents wrote from the interview transcripts. Source paths in the registers (`inputs/raw/...`) were local copies of that branch: `inputs/raw/knowledge-base/*` = `knowledge/*`, `inputs/raw/transcripts/*` = `sources/transcripts/*`, `inputs/raw/proposals-prior/*` = `proposals/*`, `inputs/raw/organisers/*` = `sources/organisers/*`. The raw inputs themselves are not part of this PR, so links into `inputs/raw/` do not resolve here.

## The package in five lines

- **Problem:** first-weeks elves in a hall (first-timers and returners moved to a new hall) ask the setup veteran the same look-up questions every season, because nothing at the spot can be trusted: existing cards have no owner or date and nothing removes stale ones.
- **Proposal ("Bench Answers"):** the veteran gives answers to the hall's recurring look-up questions; AI drafts card text from those answers; a rule-based validator after the model sends anything hands-on or revision-related to "ask a person"; a station-experienced role confirms; paper cards and a first-morning sheet are printed; a change withdraws every dependent card within the shift. Pilot: Electronics hall, Oct–Dec 2027.
- **Primary metric (M1):** paper-safe questions per newcomer in weeks 1–4, one number per intake at hall level, target at most half the Season 2026 baseline (baseline UNKNOWN until the veteran's tally is week-dated and sorted). Nothing tracks or ranks an elf.
- **Honest limits:** it claims only the look-up share of veteran time, not total time-to-independence. The sensitivity box estimates about 3–14 hours saved per technician per season, all labelled as assumptions.
- **Evidence limits:** 13 chat-simulated stakeholders, one seasonal elf, one setup technician. 24 of the 87 findings the earlier proposal leaned on have no transcript in the repo and are marked "derived only" (see [`discovery/evidence-audit.md`](discovery/evidence-audit.md)).

## How this relates to the existing `gate-1/` drafts

The existing drafts propose the First-Morning Pack as phase 1 of the Station Coverage Hub. Both approaches are question-first and hall-level. This package differs in its metric design (M1 was redefined after a critique found the first "half-life" metric could not be evaluated), dated kill criteria, a default-deny rule validator with a faithfulness test (F9), and a vertical-slice build scope. **The two have not been reconciled line by line.** The team should decide which to take forward, or merge the parts it wants.

## Status of review

Two independent review rounds (in [`../review/`](../review/README.md)) rate **both gates "Hold"** and list what must be decided or fixed first. Read them before approving either document. The privacy finding they raised (R1-08) has been fixed in this copy.

## Still open (needs humans)

1. Gate A and Gate B approvals with a named approver and date.
2. The pod's company GitLab URL, plus tested VPN and push access for at least two people, well before Monday 14 December 2026, 18:00 Kyiv.
3. Stack confirmation (Python/FastAPI + SQLite + Playwright proposed; TypeScript is the named fallback), an LLM API key and network access from the demo machine.
4. The questions in [`discovery/chat-questions-before-monday.md`](discovery/chat-questions-before-monday.md) (the stakeholder chat is open to 20 December).
5. Transcripts for the 14 sessions with no transcript in the repo, so the 24 "derived only" findings can be re-audited.
