# Prototypes v2: ElfHub

Screen mocks of **ElfHub**, version 2 of the Starter Kit Studio prototype (the v1 mocks are in [`prototypes/`](../prototypes/)). The tool, rules and fixtures are the same; v2 changes the interface and the words. One folder per screen; each holds PNG captures of the working prototype (desktop 1440 px wide, plus 390 px phone width where it matters) and a README saying what each image shows.

> **Status: DRAFT mock, for review.** Gate A (Business Statement) and Gate B (Technical Solution Overview) are **not approved**; no approver or date is recorded. Everything shown is synthetic: the drafting helper is a recorded replay, the hall data is written for the prototype, and roles are played with a switcher. Nothing here is evidence of customer behaviour.

## What is new in v2

- **Named ElfHub**, with a light Santa-and-elves theme: pine green and snow-white, one cranberry accent, a gold star, a tree logo, a candy-stripe bar, a string of lights and a "days to Christmas" chip on Home. Paper (cards and the first-hour sheet) is never decorated, and all decoration can be switched off in the Display menu.
- **Home screen** with role-based next steps.
- **Easier to use:** a "View as the <role>" button wherever a role blocks an action; a clearer five-step stepper with a hint under each step; plain wording instead of "breaker", "probe" and "classifier".
- **Accessibility:** larger type (16 px base), a Display menu (text size, more contrast, reduce motion, festive on or off), a skip link, a page title and focus move on each screen, 40 px controls (48 px on touch), 24 px checkboxes, softer 6, 8 and 12 px corners.
- Two audit-trail rows that were blank in v1 now carry a description.

| Screen | What it covers | Images |
|---|---|---|
| [Home](00-home/) | New in v2. The first screen: the next steps for the role being played, the hall at a glance, and who else is needed. A finished step drops off the list. | 2 states |
| [Topics](01-topics/) | Every topic from the hall's wiki pages, with conflicts, stale pages, quarantined pages and missing owners flagged. Includes the empty and import-error states. | 3 states |
| [Topic workspace](02-topic-workspace/) | Five steps from conflicting pages to a verified card: Source, Safety sort, Draft, Verify, Print. Includes the drafting-helper failure states. | 10 states |
| [Cards](03-cards/) | Every card with its stamp: date checked, valid-until date and the role that checked it. Includes the expired state. | 3 states |
| [First-hour sheet](04-first-hour-sheet/) | The A4 two-sided sheet every first-season elf gets. Hall facts come from the hall lead; the sheet cannot be handed out until it is verified. | 3 states |
| [Owner notes](05-owner-notes/) | A page owner adds what they know as a source, after confirming it is accurate and theirs. | 2 states |
| [Translations](06-translations/) | Reviewed translations of verified cards, with language and safety-glossary checks and a human reviewer. | 3 states |
| [Safety list](07-safety-list/) | The fixed vocabulary that forces an item to be safety-critical, and its review. | 1 state |
| [Hall view](08-hall-view/) | Aggregate-only hall figures for the Elf People analyst, with small-cell suppression and file import rules. | 3 states |
| [Checks](09-checks/) | The prototype's own rules run in the browser: 78 of 78 cases across 11 groups, plus what is not covered, plus the audit trail. | 1 state |
| [About and gates](10-about-and-gates/) | Gate status, what is real versus simulated, and how each MVP item maps to a screen. | 1 state |

## How these were made

Captured from the running prototype (React, Vite, Tailwind) in headless Chrome, driving the app through its own actions so each state is real, not painted. Demo date is fixed at 14 Dec 2026. The prototype source is not part of this folder.

## Checks behind v2

Type check, build and all 78 rule checks pass. No horizontal overflow on 16 routes at 390, 768, 1024 and 1440 px, including at Large and Extra large text. An automated contrast scan of all text outside the printed paper found nothing under WCAG AA, in Standard and More contrast.

## Not shown or not tested

- Real print-dialog output and A5 card stock; the print preview was not re-run for v2.
- A screen reader, Safari or Firefox, a real touch device, and a session with real staff.
- The Display menu and its modes are not shown in the mocks (menus are closed in every capture).
- Live model mode: deliberately unavailable in the prototype.
