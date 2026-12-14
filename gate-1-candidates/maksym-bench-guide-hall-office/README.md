> **Status.** Proposed by Maksym Dragomirov on 14 December 2026, drafted with AI agents (Claude Opus 5.5 and GPT-6.3 Astra). Builds on Oleg Kuts's [Bench Guide v3.2](../oleg-bench-guide-v3-1/README.md). Not reviewed by the team. Not a team decision.

# Bench Guide · hall-office design and clickable mock

This package turns Oleg's [Bench Guide v3.2](../oleg-bench-guide-v3-1/README.md) into **design documents, a clickable mock and static screens**, so the team can try the card life cycle before choosing a package. It does not change Oleg's proposal. It reads it, keeps its scope and shows what it could look like on a hall-office screen.

The mock runs in a browser on your own machine. It uses synthetic data only, sends nothing over the network and has no AI, login or backend. Nothing in it is approved by a stakeholder; the footer of every screen says so.

![Home screen: start with a task, then the whole hall as an advent board of station doors](design/screens/desktop-home.png)

## Try it

```
cd gate-1-candidates/maksym-bench-guide-hall-office/app
npm ci
npm run dev
```

Open http://127.0.0.1:5173/. Needs Node 20.19+ or 22.12+.

- **"I'm a…"** in the header switches role: setup technician, shift lead, Quality classifier, hall admin. It stands in for a personal IT login (`PIP-33`); only the role is stored.
- **Three task buttons** on the home screen: *Put up a new card*, *Check a card*, *Fix a card that was taken down*. Each is a guided flow with a step count.
- **The station board** shows all ten synthetic stations. Station 02 has a Stop Card up; 06 and 10 have no card yet or are not sorted.
- **Handover**, **Arrival prints** and **Hall report** sit above the board.
- **Demo** menu: *Reset demo*, *October hold* (no setup technician free to verify) and *Next print fails*.
- **Larger text** toggle in the header.

State lives in the browser's `localStorage` (`bench-guide-demo-v1`). *Reset demo* restores the seed.

No time to run it? The [static screens](design/screens/desktop-home.png) cover every journey at desktop (1280 px) and phone (390 px) width. File names start with `desktop-` or `mobile-`, then the journey (`j1` to `j9`).

## What to review

| Document | What it answers |
| --- | --- |
| [Business statement](business-statement.md) | What the prototype is for, who it serves, the hypotheses it tests, and the contradictions in the evidence. |
| [Technical solution overview](technical-solution-overview.md) | How a browser mock stands in for Oleg's Python and SQLite app, what is simulated, and the risks. |
| [Design](design/DESIGN.md) | The visual direction: colours with measured contrast, type, layout, the plain-language label table, and the role task buttons. |
| [Product](design/PRODUCT.md) | Users, requirements R1–R11, constraints, and which copy is Oleg's proposal wording. |
| [Redesign options](design/redesign-options.html) | The three directions considered (A gift tags, B advent board, C night-shift lantern). A+B was chosen. Open it in a browser. |
| [Prototype brief](prototype-brief.md) | Scope, the nine tested journeys with results, the independent design critique, and what was not tested. |
| [Evidence map](evidence/evidence-map.md) and [assumptions](evidence/assumptions.md) | Which finding supports each claim, and the eleven assumptions (`A-101`–`A-111`) the mock rests on. |
| [Opportunity tree](evidence/opportunity-tree.md) | How each screen maps to an opportunity and a hypothesis. |
| [C4](architecture/c4.md) and [ADR](architecture/adr-browser-prototype.md) | Why the mock is browser-only. |

**Questions for reviewers**

1. Does the card life cycle match how a hall works: write, verify by running the station, print, take down, replace, Stop Card, handover?
2. Who takes a card down and who puts the new one up (`A-103`)? The mock follows Oleg's proposal: the shift lead takes it down; at safety stations only a setup technician puts a new one up.
3. Is the festive look right for a hall office, or too much?
4. Is the hall report's hiding rule (counts under 5 hidden, `A-105`) worth testing with Eira?

## What is invented

Stations, steps and safety classes are invented (`A-104`). The suppression floor of 5 is proposed, not set by the Council (`A-105`, `EIR-05`). The Stop Card sentence and *"If it looks wrong, stop and call"* are Oleg's proposal copy, not stakeholder words. The Hollow rows are the organisers' synthetic pages. Login, printer, clock (fixed at 14 December 2026), October hold and print failure are simulated.

## How it was made

GPT-6.3 Astra audited every citation against `knowledge/findings.csv` and built the UI. Claude Opus 5.5 ran discovery, design and browser QA, plus an independent critique whose six fixes were applied and retested. All nine journeys pass in headless Chromium at both widths, with no console errors and no network requests. Not tested: real A6 printing, a screen reader, Firefox, Safari, touch devices and any real user.
