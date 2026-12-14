**Draft by Codex · 13 December 2026 · AI review complete · Team review and Gate A approval pending**

# Challenge F · Give Electronics veterans time to teach

**[Read the complete project briefing](BRIEFING.md)** for the one-minute summary, all 13 stakeholder roles, the 15 problems and how we would test the proposal.

**AI INTERPRETATION** · The [Business Statement](deliverables/01-business-statement.md) asks whether to test if clearer directions to routine supplies would give setup technicians more time to teach. First check whether enough questions qualify to justify the work.

**FACT** · One technician recorded about 1,100 questions of all kinds, mostly on day shifts. The share that concerns stable locations is unknown (HAL-03, HAL-05, HAL-52). [P-05](../knowledge/problems.md) grades the tally as repeated evidence from the same person. Two people support the distinction between simple directions and hands-on teaching. The disputed revision lookup is excluded.

**ASSUMPTION** · [H1 and the experiment](discovery/validation.md) propose a 50% reduction in eligible requests per staffed observation hour, subject to net time saved and access to help. This is a proposed threshold for a local test. How soon workers become independent remains unknown (SAN-16, brief §9).

## Review process

**AI INTERPRETATION** · This folder is a separate proposal for discussion. Gate A asks a PM and a customer-facing reviewer to approve the evidence and hypothesis in writing. The Business Statement records each approver and date once received. Technical design follows that decision. Merging this draft grants no approval for spending, measurement or a pilot. The [event requirements](../process/deliverables.md) remain separate.

| Review question | Where to look |
|---|---|
| Which conversations were available? | [Interview notes](discovery/interviews.md) and [cross-interview themes](discovery/synthesis.md) |
| Why start here? | [Jobs, opportunity tree and triage of all 15 problems](discovery/ost.md) |
| Which claims support the proposal? | [Citation register](evidence/evidence-register.md) and [problem inventory notes](evidence/problems.md) |
| What could invalidate it? | [Assumptions](evidence/assumptions-register.md) and [critical review](discovery/gate-a-review.md) |
| What is due for the event? | [Challenge notes](evidence/challenge-brief.md) |

**FACT** · The [session inventory](../knowledge/sessions.csv) includes 66 entries. The interview notes cover the 46 conversations with transcripts, including four host-only conversations. The other 20 entries are recorded as team history only. The [findings table](../knowledge/findings.csv) remains the shared reference.

## Reproduce the sample checks

Run these commands from the repository root with Python 3. The [analysis script](evidence/sample/profile.py) reads the six existing synthetic CSVs in [sample_data](../sample_data/) and prints aggregate counts. No external service or package is needed.

```sh
python astra-review-2/evidence/sample/profile.py
python process/check.py
```
