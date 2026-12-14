> **Status.** Proposed by Maksym Dragomirov on 14 December 2026, drafted with AI agents (Claude Opus 5.5 and GPT-6.3 Astra). Builds on Oleg Kuts's [Bench Guide v3.2](../../oleg-bench-guide-v3-1/README.md). Not reviewed by the team. Not a team decision.

# ADR · Bench Guide prototype runs in the browser only

- **Status:** Accepted by the author for the prototype (author's Gate B, Maksym Dragomirov, 14 December 2026). Not a team decision.
- **Date:** 14 December 2026

## Context

Bench Guide v3.2 proposes a Python and SQLite app with PDF prints on one hall-office PC (S-302 §2). The author's Gate A scope is a clickable prototype with synthetic data for walkthroughs. The author's prototyping setup is React, Vite, Tailwind and shadcn with local state.

## Decision

Build the prototype as a browser-only single-page app. Domain rules sit in a pure TypeScript reducer. State is kept in `localStorage`. Printing uses an A6 print stylesheet and the browser print dialog. There is no backend, network or AI.

## Consequences

- Stakeholders can run it from a laptop with `npm run dev`. There is nothing to host.
- The reducer states the proposal's rules (verify gate, print block, Stop Card, non-blocking spares, suppression) in a form a production build could port to SQLite triggers. It does not prove the proposal's schema.
- Browser print output is not a PDF engine. Real A6 printing stays untested (A-102, A-107).
