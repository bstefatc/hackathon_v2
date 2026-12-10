# Gate 1 and the Monday submission

**Hard deadline — Monday 14 December 2026, 18:00 Kyiv time.** The organizers require two finalized documents to be committed and pushed to the pod’s company GitLab repository over the VPN. A missed deadline disqualifies the team. The organizer slides titled “The Monday deadline” and “Start here: interview the North Pole” give the submission rules. The website describes the business statement in [Gate 1 of the challenge brief](https://stakeholder-chat.vercel.app/brief#10-what-youre-expected-to-bring-to-gate-1).

| Required document | What it must cover |
| --- | --- |
| **Business statement** | Who has the problem, why it matters, our hypothesis, and how we will measure success. |
| **Technical solution overview** | What we will build, the architecture, and how the team will use AI to deliver it. |

## Preparing the business statement

| Gate 1 question | What to bring |
| --- | --- |
| Who has the problem, and when? | One group, one task and one point in a shift. Distinguish new hires, returners at a familiar station and returners assigned somewhere new when it matters. |
| Why does it matter? | A specific example of a delay, a safety concern or time a veteran spent helping. Record who observed it and what evidence could show how common it is. |
| What is our hypothesis? | A possible cause, the change we expect to help, and an observation that would make us reconsider. |
| How will we measure success? | An observable definition of safe independent work, a way to establish today’s baseline, a target and a check on safety and veteran time. |

### A starting hypothesis to test

**Possible explanation.** A returning worker can remember the job and still spend their first shift finding out which local procedure applies after a change of station. If that is common, making the current, hall-approved procedure easy to find could reduce avoidable waits.

Mira and Bram described changing halls and relying on experienced workers. In Electronics, Halvard described several benches asking the same revision question, a lag between whiteboard and card updates, and a separate setup task that requires supervision. Check how often stale guidance accounts for a delay and whether the same pattern holds for returners or other halls. [Electronics evidence](interviews/electronics.md) · [Open questions](stakeholder-map.md)

### A proposed measure

Choose one task with a hall lead and agree what someone must demonstrate to do it safely under normal supervision. With the Works Council and Elf People, explore recording only counts for a group of starters.

| Question | Proposed measure |
| --- | --- |
| How long do new starters need? | Number of shifts until at least half of the starting cohort can safely do the agreed task independently. Establish a baseline on the same task before comparing a pilot cohort. |
| Are returners ready on day one? | Share of returning starters in the cohort who meet the same criterion by the end of their first shift. Check whether a change of station affects the interpretation. |
| What did the improvement cost? | Total December coaching time at hall level, with cohort size recorded for context. Ask the hall lead which safety checks must hold in any trial. |

Eira identified a problem with publishing successive cohort counts. If only one worker leaves or receives help between shifts, the difference can identify them. The measures above are proposals for review. The team still needs a reporting interval, group sizes and an audience that protect workers, including early leavers. [Council review of this proposal](interviews/people-wiki-council.md#eira-lund)

The 38% exit-survey figure measures perceived preparedness among responding season finishers. Time to independent work still needs a baseline. The next-October targets are business outcomes. A short hackathon demonstration can test one part of the workflow. [Elf People’s survey account](interviews/people-wiki-council.md#saga-mistel) · [Target outcome](https://stakeholder-chat.vercel.app/brief#9-target-outcome)

## Preparing the technical solution overview

Once we agree on the problem, describe one user journey from the worker’s first action to a useful result. A short overview can cover the architecture by tracing that example through the interface, data sources, any AI component, validation and the final response. Identify who owns the underlying guidance and what happens when the system lacks a trustworthy answer.

Describe how the **team** will use AI during delivery. For example, an assistant could help draft interview questions, compare design options or generate edge cases. Name the human review or test that will check each important output. During the build, record a concrete example of what actually happened so we can show it at final judging. [Final judging rubric](final-demo.md)

## A practical split for four teammates

An assistant can run stakeholder interviews, synthesize the evidence, recommend a focus, draft both documents, build and test the prototype, and prepare the live demo. A short team review is worthwhile when choosing which problem and success measure everyone is prepared to defend. Someone with company GitLab and VPN access must verify the Monday hand-in, and whoever presents should rehearse the main journey and an AI failure case.

If four teammates want distinct roles, these responsibilities can be shared.

- **Interviews.** Reconstruct one specific shift from stakeholder accounts. Check new evidence sources and record disagreements between the floor and the training team.
- **Business statement.** Turn the evidence into a narrow problem and hypothesis. Check the baseline, denominator and group-level measure.
- **Technical overview.** Sketch one end-to-end journey, its data and architecture, and where the team will use AI.
- **Tests and submission.** Identify the likeliest consequential AI failure, draft a test for it and coordinate the company GitLab handoff.

## Before the deadline

- [ ] Agree on one problem using the [interview evidence](stakeholder-map.md) and record what still rests on an assumption.
- [ ] Finalize both documents. Check that the proposed solution addresses the same user, problem and success measure as the business statement.
- [ ] Confirm who has access to the pod’s assigned GitLab project and company VPN.
- [ ] Push both final documents and open the commit in the **company GitLab project** to verify both files are present before 18:00 Kyiv time.
