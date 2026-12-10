# Final demonstration and judging

The team’s product decision is which onboarding problem to solve and what to build for it. At final judging, run a **live end-to-end scenario** in which a worker starts with that problem and reaches a useful outcome. Explain the benefit, show that the system works reliably, and show how the team used AI to deliver it. The organizer source for the criteria below is the *AI Hackathon vol 2* slide “How we judge,” shared on 10 December 2026.

## How the judges score the project

| Criterion | Weight | Evidence we could present |
| --- | --- | --- |
| Business outcome | 25% | One affected group, an observed problem, the expected benefit and a success metric. Distinguish what the demo measures from what the next-season pilot would measure. |
| Working solution | 25% | Run the main user journey live, from the worker’s first action to the result they need. |
| Engineering quality | 25% | Explain the architecture with that same example. Show tests and what the system does when an important dependency or AI response fails. |
| AI-first execution | 25% | Give concrete examples of how the team used AI across discovery, design, implementation and testing. Show an output the team checked and how the check affected the work. |

A team cannot win if its main user journey fails, its project creates an obvious security, privacy or responsible-AI risk, or it cannot explain or test important AI failure scenarios.

One example of AI use is already documented here. An assistant read the written challenge, prepared the knowledge base and drafted stakeholder questions for review. As the project progresses, keep a brief record of the design choices, code and tests where AI contributed and what a teammate verified.

## A possible Challenge F demo

Suppose interviews establish that a returning worker at a different station loses time finding which local instruction is current. A small station guide could demonstrate the following journey.

1. The worker selects their hall and station and asks a routine onboarding question.
2. The guide retrieves an instruction approved for that station. The worker sees the answer, the source and who reviewed it, and can open the underlying instruction.
3. Run a second example in which two sources conflict. Show that the guide identifies the uncertainty and directs the worker to the hall lead. Show the test that catches a confident answer based on the wrong source.
4. Report what happened on the example cases, such as how often the correct source or handoff was returned. For a later hall pilot, propose measuring shifts to safe independent work and veteran coaching time using group-level figures.

This is a candidate to test through interviews. A hands-on skill gap could call for a different product. The sponsor’s next-October target gives the team a business outcome to pursue after the demo. [Challenge outcome](https://stakeholder-chat.vercel.app/brief#9-target-outcome)

## Presentation logistics

The supplied slides establish the live scenario and the rubric. The final presentation date, duration, and any required deck or video format are still unconfirmed. The separate Monday GitLab deadline is in the [submission checklist](gate-1.md).
