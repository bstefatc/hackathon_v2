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

The assistant followed Halvard’s account of repeated questions to his paper tally. His description of a floor without terminals changed the proposed demo below. After comparing other interviews, the team learned that his tally has no safety classification and that an obsolete card stayed pinned up through a revision change. These give the demo two concrete cases to test. [Interview evidence](interviews/electronics.md#what-changed-after-the-other-interviews)

## A possible Challenge F demo

If checking current instructions is the problem the team selects, the Electronics example needs an output a worker can actually use at the bench. The workflow and owner below are proposals to check with a hall lead.

1. At an off-floor workstation, a lead selects a station and a routine question that workers have repeatedly asked.
2. The lead checks the proposed answer against the current source and issues a dated, revision-specific paper card. At a mock bench, demonstrate whether the worker can find the answer and who to ask if the revision differs.
3. Run a second example with conflicting sources or a task requiring supervision. Show the handoff to a qualified person and the test that prevents the system from issuing unverified guidance.
4. Report what happened on the example cases, such as how often the correct source or handoff was returned. For a later hall pilot, propose measuring shifts to safe independent work and veteran coaching time using group-level figures.

This is a candidate for team review. The next check is whether a hall expert can classify the recurring questions and validate a current reference. Mira’s Wrapping example also shows when supervised demonstration helps. [Outstanding evidence](stakeholder-map.md#what-would-most-improve-the-evidence) · [Challenge outcome](https://stakeholder-chat.vercel.app/brief#9-target-outcome)

## Presentation logistics

The supplied slides establish the live scenario and the rubric. The final presentation date, duration, and any required deck or video format are still unconfirmed. The separate Monday GitLab deadline is in the [submission checklist](gate-1.md).
