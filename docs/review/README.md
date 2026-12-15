# review: findings on the Monday 14 December package

Review rounds on the proposals in `monday-14-docs/` (removed from the tree; in Git at commit `09446be`), so the team can review both the proposals and the findings against them.

## All Gate 1 versions side by side (14 December)

[`gate-1-candidates-14-december.md`](gate-1-candidates-14-december.md) rates the seven recent versions of the Gate 1 material and lists verified gaps in each: the hub with its two documents, the three proposal drafts, pull requests 17 and 18 with the prototype captures of pull request 20, and the solution-neutral business statement. It starts with the gaps most versions share and ends with decisions for the team's call. Written by AI agents on 14 December 2026; not reviewed by the team; it names no winner.

## Priority of the fifteen problems against the Gate 1 documents (14 December)

[`gate-1-priority-coverage.md`](gate-1-priority-coverage.md) proposes a severity order of `P-01` to `P-15` and checks how the two files then in `gate-1/` (in Git at commit `09446be`) cover it, judging only what those files say. It finds `P-05` covered thoroughly, `P-06` typed "Not addressed" although the demo withdraws a stale card, `P-04` and `P-10` given one thin row each, no reason given for choosing `P-05` first, and Santa's target quoted without its returner and retirement parts. Written by a Claude agent on 14 December 2026; not reviewed by the team.

## The review rounds

| File | What it is |
|---|---|
| [`review-round-1.md`](review-round-1.md) | Snapshot of the first v0.2 drafts. Ten findings (R1-01..R1-10) to carry forward, plus a verdict per artifact. |
| [`review-round-2.md`](review-round-2.md) | Re-check of every round 1 finding against the current drafts (Resolved / Partial / Open), plus new findings under "Standards" and "Spec". |

The files do not record their author. Their own text labels the verdicts as AI interpretation. A person on the team should confirm which findings they accept. The only edit made to these two files is that links to removed folders are now plain text with a pointer to commit `09446be`; links to local-only sources (`inputs/raw/...`, project files) are shown as plain text because those files are not in this PR.

## Verdicts at a glance

| | Round 1 | Round 2 |
|---|---|---|
| Discovery | Pass with revisions | Pass with revisions |
| Gate A (Business Statement) | **Hold** | **Hold** |
| Gate B (Technical Solution Overview) | **Hold** | **Hold** |
| Before sharing | Fix the privacy finding R1-08 | Hold the broad pack until R1-08 is fixed |

Round 2 outcome on the ten round 1 findings: 8 partial, 2 open (R1-02 comparable baseline, R1-08 confidential material in review notes). **R1-08 has since been fixed** in `monday-14-docs/discovery/consistency-check.md` and `option-assessment.md` (in Git at `09446be`); the redaction was checked with a text search across the pack. Nobody else has re-reviewed that fix yet.

## What decides Gate A and Gate B, per round 2

- **Gate A:** define what makes the historical baseline comparable (shifts, stations, who counts); close the pilot decision table (what happens if M1 or M2a fails alone); specify K1's denominator and separate "fund the preconditions in February" from "commit to the pilot"; restore the required "Customer evidence" and "Current state" headings in the Business Statement.
- **Gate B:** one demo policy for revision questions (the proposed `R3-qualifier` exception is a pending decision, B5); a withdrawal check that proves physical take-down, not just two ticks; a Must list that fits confirmed staffing (43 estimated person-hours against about 40 for three people); fixture provenance for the live demo.
- **Both:** written approvals by named approvers; the GitLab submission route and permitted supporting material.

## Other review material produced with the package

These were inside the package because the two gate documents cite them. The package was removed from the tree; read each with `git show 09446be:<path>`:

- Business Statement critique (`monday-14-docs/discovery/critique-business-statement.md`) (23 findings) and revision log (`monday-14-docs/discovery/revision-log-business-statement.md`)
- Technical Solution Overview critique (`monday-14-docs/discovery/critique-technical-solution-overview.md`) (39 findings) and revision log (`monday-14-docs/discovery/revision-log-technical-solution-overview.md`)
- Evidence audit (`monday-14-docs/discovery/evidence-audit.md`) (51 of 87 findings verified, 24 unverifiable) and consistency check (`monday-14-docs/discovery/consistency-check.md`)

## How to review

1. Read the Business Statement's executive summary and decisions D1–D5, then round 2's Gate A section.
2. Read the Technical Solution Overview's Must list and delivery plan, then round 2's Gate B section.
3. Record each finding's disposition (accept, reject, defer) with a name and date before filling any approver field.
