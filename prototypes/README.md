# Prototypes: Starter Kit Studio

Screen mocks of the **Starter Kit Studio**, the staff-only tool in the Challenge F "Elf Onboarding" proposal (PR #18, `opus-review-2`). One folder per screen; each holds PNG captures of the working prototype (desktop 1440 px wide, plus 390 px phone width where it matters) and a README saying what each image shows.

> **Status: DRAFT mock, for review.** Gate A (Business Statement) and Gate B (Technical Solution Overview) are **not approved**; no approver or date is recorded. Everything shown is synthetic: the model is a recorded replay, the hall data is written for the prototype, and roles are played with a switcher. Nothing here is evidence of customer behaviour.

| Screen | What it covers | Images |
|---|---|---|
| [Topics](01-topics/) | Where a content editor starts: every topic from the hall's wiki pages, with conflicts, stale pages, quarantined pages and missing owners flagged. | 3 states |
| [Topic workspace](02-topic-workspace/) | The five-step path from conflicting pages to a verified card: Sources, Classes, Draft, Review and verify, Print. Includes the model failure states. | 10 states |
| [Cards](03-cards/) | Every card with its stamp: date checked, valid-until date and the role that checked it. Includes the expired state. | 3 states |
| [First-hour sheet](04-first-hour-sheet/) | The A4 two-sided sheet every first-season elf gets. Hall facts come from the hall lead; the sheet cannot be handed out until it is verified. | 3 states |
| [Owner notes](05-owner-notes/) | A page owner adds what they know as a source, after confirming it is accurate and theirs. | 2 states |
| [Translations](06-translations/) | Reviewed translations of verified cards, with language and safety-glossary checks and a human reviewer. | 3 states |
| [Safety list](07-safety-list/) | The fixed vocabulary that forces a claim to be safety-critical, and its review. | 1 state |
| [Hall view](08-hall-view/) | Aggregate-only hall figures for the Elf People analyst, with small-cell suppression and file import rules. | 3 states |
| [Checks](09-checks/) | The prototype's own rules run in the browser: 78 of 78 cases across 11 groups, plus what is not covered. | 1 state |
| [About and gates](10-about-and-gates/) | Gate status, what is real versus simulated, and how each MVP item maps to a screen. | 1 state |

## How these were made

Captured from the running prototype (React, Vite, Tailwind) in headless Chrome, driving the app through its own actions so each state is real, not painted. Demo date is fixed at 14 Dec 2026. The prototype source is not part of this folder.

## Not shown or not tested

- Real print-dialog output and A5 card stock (print was checked only as PDF and print-media emulation).
- Live model mode: deliberately unavailable in the prototype.
- Browsers other than Chromium, screen readers, real touch devices.
