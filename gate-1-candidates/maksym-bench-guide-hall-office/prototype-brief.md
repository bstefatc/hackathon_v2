> **Status.** Proposed by Maksym Dragomirov on 14 December 2026, drafted with AI agents (Claude Opus 5.5 and GPT-6.3 Astra). Builds on Oleg Kuts's [Bench Guide v3.2](../oleg-bench-guide-v3-1/README.md). Not reviewed by the team. Not a team decision.

# Bench Guide · hall-office prototype

## Scope and decision

**FACT** · Proposal: Oleg Kuts's Bench Guide v3.2 (Challenge F). Its status line says the team has not reviewed it (S-301, S-302). Sources: [evidence register](evidence/evidence-map.md), copied to the ignored `inputs/raw/bench-guide/`.

**AI INTERPRETATION** · The prototype informs one decision: is the card life cycle (author, verify by running the station, print, withdraw, replace, Stop Card, handover, hall report) clear and workable enough to take to technicians, Quality and the Works Council? It is a local, clickable mock for one synthetic Electronics hall.

- **In scope:** the four roles in the proposal (setup technician, shift lead, Quality classifier, hall admin) as a role switcher. 10 synthetic stations. Read-only links to the organisers' synthetic Hollow pages with rule labels. Print previews of the bench card, Stop Card, first-hour walk and change strip. Withdrawal and replacement. Handover check. Weekly hall report with suppression. Revision history.
- **Out of scope:** real NPE data. Elf records of any kind. Logins. A backend. Writing to The Hollow. Translation. Near-miss notes, which belong to the team's earlier station-cards prototype (S-310). Real printing beyond the browser's print dialog.
- **Simulated:** personal IT login (a role picker that says it stands in for one), the printer (browser print), the clock (a fixed demo week), "no verifier free" in October (a toggle).
- **Reset:** a "Reset demo" control restores the seed data. State persists in `localStorage` when available.
- **Stage:** The author (Maksym Dragomirov) signed off Gate A and Gate B for a prototype on 14 December 2026. Neither is a team decision. Built, redesigned (v2, A+B festive direction chosen by the author on 14 Dec 2026) and browser-tested. Deliverables limited by the author (14 Dec 2026) to design docs, a clickable mock and static screens, with no implementation specs.
- **Open assumptions:** A-101–A-111, especially A-103 (who pulls and who replaces), A-104 (invented safety classes) and A-105 (group-size floor).

[Business statement](business-statement.md) · [Product](design/PRODUCT.md) · [Design](design/DESIGN.md) · [Technical overview](technical-solution-overview.md) · [Opportunity tree](evidence/opportunity-tree.md)

## Acceptance and browser checks

**FACT** · Run on 14 December 2026 against `npm run dev` (Vite, 127.0.0.1:5173) in headless Chromium 1248 (Playwright-core 1.57 driver, scripted mouse and keyboard). Viewports: 1280 × 900 and 390 × 844. Fresh seed each run. No console errors. No requests outside the dev server. No horizontal overflow on any route at either width. Captures are in [`design/screens/`](design/screens/desktop-home.png). The rejected first design's captures are not included.

| Journey and role | Initial data and steps | Expected result | Browser, viewport and input | Observed result and evidence | Fix and retest |
|---|---|---|---|---|---|
| J1 Author and verify · technician | Home › Put up a new card › ST-06 › write 3 steps › Review card › Verify without tick, then without checks, then complete | Missing safety fields shown inline before review. Refusals keep the draft and offer "Go back and fix". Rev A goes live | Chromium, 1280 and 390, mouse + keyboard fill | Pass. Inline "Add at least one check…" and "Add a safety note." "Run the station first…" refusal. Draft kept. ST-06 "Ready to use". `*-j1-*.png` | Critique: refusal came too late. Inline validation and "Go back and fix" added. Retest pass |
| J2 Print · technician | ST-10 Print. ST-01 with Demo › Next print fails › Print Rev C › Retry | Block with reason. Inline error, Retry prints | Same | Pass. Block explains classification. Error then Retry called print. `*-j2-print-failed.png` | — |
| J3 Pull and replace · lead then technician | Lead: Something looks wrong › ST-01 › reason › confirm. Tech: Fix a card that was taken down › ST-01 › guided Rev D › tick › Verify › Hang (spares 0 of 2) | Stop Card. Rev D live at once. Unrecovered spares logged, never blocking | Same | Pass. Stop Card copy shown. Writing runs inside the guided flow (`#/task/fix/ST-01`). Rev D "Ready to use". History logs unrecovered spares. `*-j3-*.png` | Critique: Write left the guided flow. Now routed through it. Retest pass |
| J4 October hold | Demo › October toggle › ST-02 Write Rev B | Verify unavailable with the hold message | Same | Pass. "No setup technician is free…" `*-j4-october.png` | — |
| J5 Classify · Quality | Sort a station › ST-10 › Plain › Classify | Station sorted, no longer blocked | Same | Pass. `*-j5-sort.png` | — |
| J6 Handover · lead | Handover › ST-07 Stale copy found | Row turns to a Stop tag with "Take it down now" and a "Take the card down" button | Same | Pass. `*-j6-stale.png` | Critique: the stale row kept a green tag. Fixed. Retest pass |
| J7 Hall report · admin | Report | Counts 1–4 hidden, By shift withheld, Council note | Same | Pass. `*-j7-report.png` | — |
| J8 Walk and change strip | Prints | Same output for everyone, "Nothing about who reads this is recorded" | Same | Pass. `*-prints.png` | v1 overflowed by 96 px at 390. Fixed in v1 and passes in v2 |
| J9 States and recovery | Larger text on · filter "zzz" · Reset demo (confirm) · Tab focus | Reflows without overflow. Filtered-empty state. Reseed. Visible focus | Same | Pass. Focus ring 3 px solid evergreen. `*-j9-*.png` | — |

**Not tested:** real printing on A6 stock, a screen reader, Firefox and Safari, a physical touch device, 200% browser zoom, and any real user. Visual QA used captures inspected by Claude Opus 5.5, plus an independent Opus critique.

**Independent critique · Claude Opus 5.5, 14 Dec 2026.** Verdict: fix. Six issues and one P3: the stale handover row kept a green tag; evidence IDs and jargon in the main UI; refusals only after review; Write left the guided flow; the Stop door tag was cramped; tags and hall links were too small on phones; Prints tabs instead of a segmented control; slashed-zero numerals. GPT-6.3 Astra applied all of them. Every journey above was rerun at both widths afterwards and passes.

## Handoff

- **Run:** `cd gate-1-candidates/maksym-bench-guide-hall-office/app && npm ci && npm run dev`, then open http://127.0.0.1:5173/. `npm run build` passes. Demo menu: Reset demo, October hold, Next print fails. State is in `localStorage` key `bench-guide-demo-v1`.
- **Designs:** [DESIGN.md](design/DESIGN.md) v2 (A+B), the [options sheet](design/redesign-options.html) (options A, B and C as shown to the author), and static screens in [`design/screens/`](design/screens/desktop-home.png).
- **Simulated, not integrated:** login (a role picker), the printer (browser print), the clock (fixed 14 Dec 2026), The Hollow (bundled synthetic rows), October hold and print failure (toggles).
- **Limitations:** stations, steps and safety classes are invented (A-104). The suppression floor of 5 is proposed (A-105). The pull and replace roles are a team proposal (A-103). The gold door frame is decorative at 2.14:1.
- **Models:** GPT-6.3 Astra ran the citation audit and implemented v1, the v2 UI and the critique fixes. Claude Opus 5.5 ran discovery, design, gates, browser QA and small fixes, plus the independent critique pass.
