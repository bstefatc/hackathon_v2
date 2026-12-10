# Gate 1 and the Monday submission

**Hard deadline — Monday 14 December 2026, 18:00 Kyiv time.** The organizers require two finalized documents to be committed and pushed to the pod’s company GitLab repository over the VPN. A missed deadline disqualifies the team. The organizer slides titled “The Monday deadline” and “Start here: interview the North Pole” give the submission rules. The website describes the business statement in [Gate 1 of the challenge brief](https://stakeholder-chat.vercel.app/brief#10-what-youre-expected-to-bring-to-gate-1).

| Required document | What it must cover |
| --- | --- |
| **Business statement** | Who has the problem, why it matters, our hypothesis, and how we will measure success. |
| **Technical solution overview** | What we will build, the architecture, and how the team will use AI to deliver it. |

## Decision for the team discussion

> **Updated for our 4-developer team call:** See **[Solution options for the team call](solution-options.md)** for four concrete, full-software product options — including Revision-Locked Station Cards + Verified-Card RAG ("MerryChristmasGPT"), Retiring Veteran Capture & Blind-Handover Verification, Smart Returner Placement, and a combined 4-dev platform. The table below preserves the earlier tabletop baselines from initial discovery.

**Which outcome should the team demonstrate?** Electronics has the clearest test of how software handles conflicting guidance. Wrapping has two observed handoffs, from a veteran to Mira and from Mira to a newer worker, with a concrete error and correction. Either can be reviewed before the source pack arrives.

| Candidate | Evidence | What four teammates could show live |
| --- | --- | --- |
| **Recommended software demo · Find a trustworthy answer at an unfamiliar Electronics bench.** | Three benches asked about a board revision in one morning. An old card stayed pinned up. Halvard says a first-timer may match a readable stamp to a current reference, while uncertain identification and equipment setup go to the shift setup lead. A tray-location question may need only a label. [Halvard, turns 1–5 and 17–23](interviews/electronics.md) | With fictional references, AI drafts a paper card for the lead to check. At the mock bench, a worker matches a legible stamp to the right entry. Test an unreadable stamp, conflicting sources and a request for supervised work. Check the actual handoff in each case. |
| **Hands-on transfer demo · Pass a skill to someone the original expert never taught.** | A veteran taught Mira, who then taught another worker in their shared language. The first fold slipped and the corrected fold held. Mira saw no later shift or inspection result. Bram could not confirm a formal fold standard. [Mira, turns 6–7, Bram, turn 8, and Santa, turn 4](interviews/workshops-and-sponsor.md) | An expert checks an AI-drafted practice card for the missing sequence and tension cue. Using a box and ribbon, one teammate coaches another, who then teaches someone who missed the original lesson. Check whether the fold holds and whether the third teammate can repeat it without coaching. State the team’s practice criterion in advance. |

**What could change the choice?** Seek the tally and classify the frequent entries with a station expert. If they are mostly fixed-location questions, compare a simple label. If they mostly need observed practice, give the transfer demo more weight. A mix of routine revision lookups and necessary referrals favours Electronics. Halvard could confirm the concentration but could not read out per-question counts. [Open evidence and organizer request](stakeholder-map.md#what-would-most-improve-the-evidence)

**What could we claim at the demo?** For Electronics, report correct routine answers, required referrals made and unsafe answers issued, with the number of cases tested in each category. For Wrapping, report whether the learner completed the task unaided under the agreed practice criterion and what correction was needed. A later attempt would test retention over the interval actually observed. Effects on a hall’s readiness, product quality and December coaching time still require field evidence. [Field measures](#a-proposed-measure) · [Work split for four teammates](#a-practical-split-for-four-teammates)

## Preparing the business statement

| Gate 1 question | What to bring |
| --- | --- |
| Who has the problem, and when? | One group, one task and one point in a shift. Distinguish new hires, returners at a familiar station and returners assigned somewhere new when it matters. |
| Why does it matter? | A specific example of a delay, a safety concern or time a veteran spent helping. Record who observed it and what evidence could show how common it is. |
| What is our hypothesis? | A possible cause, the change we expect to help, and an observation that would make us reconsider. |
| How will we measure success? | An observable definition of safe independent work, a way to establish today’s baseline, a target and a check on safety and veteran time. |

### A starting hypothesis to test

**Possible explanation.** Someone new to an Electronics bench can spend part of the shift finding out which instruction applies to a routine task. A current, hall-verified reference that the worker can find and understand could reduce that wait. Returners assigned to unfamiliar stations are one group to test.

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

The team can choose a candidate together, then do these four jobs in parallel. Each produces something the authors of Monday’s two documents can use.

| Owner | First piece of work |
| --- | --- |
| **Source materials** | Locate the organizers’ tally transcription. For the Electronics candidate, seek a sample station card and its revision record. Record which materials are available and which examples the team would need to make for the demo. |
| **Business statement** | Write the affected worker, task and consequence in one paragraph. Attribute the figures and define what would make the team reject the hypothesis. |
| **Technical overview** | Sketch the worker’s first action, where AI assists, who checks the output, and what reaches the bench. Mark the steps that require a person. |
| **Testing and hand-in** | Write the expected result and failure condition for each demo case. Distinguish demo results from proposed hall measures. Confirm who can verify the Monday push in company GitLab over the VPN. |

## Before the deadline

- [ ] Agree on one problem using the [interview evidence](stakeholder-map.md) and record what still rests on an assumption.
- [ ] Finalize both documents. Check that the proposed solution addresses the same user, problem and success measure as the business statement.
- [ ] Confirm who has access to the pod’s assigned GitLab project and company VPN.
- [ ] Push both final documents and open the commit in the **company GitLab project** to verify both files are present before 18:00 Kyiv time.
