---
status: draft-author-signed-off-for-prototype
sources:
  - ../../evidence/bench-guide/evidence-register.md
  - ../../evidence/bench-guide/assumptions-register.md
  - ../../discovery/bench-guide/ost.md
---

> **Status.** Proposed by Maksym Dragomirov on 14 December 2026, drafted with AI agents (Claude Opus 5.5 and GPT-6.3 Astra). Builds on Oleg Kuts's [Bench Guide v3.2](../oleg-bench-guide-v3-1/README.md). Not reviewed by the team. Not a team decision.

**FACT** · Adapted from Bench Guide v3.2 (S-301, S-302), Oleg Kuts's Bench Guide v3.2 proposal. Its status line says the team has not reviewed it. This statement covers a **local clickable prototype only**, with synthetic data.

# Business Statement · Bench Guide v3.2 — verified station cards for one Electronics hall

| Field | Value |
|---|---|
| Status | Signed off by the author for a local prototype only. Not reviewed by the team |
| Author's Gate A sign-off | Maksym Dragomirov (PM and customer-facing reviewer, in chat) · "Approve as PM + customer" |
| Date signed off | 14 December 2026 |
| Version | 1.0 · 14 December 2026 · Challenge F |

**AI INTERPRETATION · Decision requested** — Agree to build a local, clickable prototype of the Bench Guide hall-office app, with synthetic data. It lets technicians, shift leads and stakeholders try the card life cycle: author, verify, print, withdraw, replace, Stop Card, handover, and the hall report. The prototype changes no real system, stores no data about elves and decides nothing about a floor trial.

## Target customer

**FACT** · Electronics setup technicians and shift leads in one hall. They write, fix and pull the laminated station cards (E-301, E-306). Nine of 14 Electronics setup technicians are eligible for retirement, with no named successors (E-316). [S-303: findings.csv, HAL-13, HAL-63, BRA-48]

**FACT** · The people who read the cards are newcomers, moved returners and about 900 late starters on a one-day course. They get paper only: no floor terminals, phones in lockers. [S-303: findings.csv, HAL-10, SAG-15]

## Problem

**FACT** · Nobody can tell a current card from a stale one. "An out-of-date card looks exactly like a current one" (E-318). Pen corrections reach the next shift only by word of mouth: "There's no mark or date on it that I'd trust" (E-302). [S-303: findings.csv, HAL-10, HAL-67]

**FACT** · Cards get "fixed" by someone who never stood at the station. Halvard trusts a card only after he runs the station (E-303). Nobody has written down who may pull a card or put one back (E-306). New elves will not pull a card: "They'll think they are the mistake" (E-304). [S-303: findings.csv, HAL-60–HAL-62, HAL-65, BRA-48]

**FACT** · Nobody can list which stations are safety stations (E-307). [S-303: findings.csv, BRA-44, BRA-45]

## Customer evidence

| Distinct stakeholder | What they said, with limits | Evidence |
|---|---|---|
| Halvard Pine, senior setup technician | Cards are hall-made and pen-fixed. He runs the station before he trusts a card. Blocking a correct card until old copies return "backfires". | E-301–E-305, E-309, E-314. All said alone, mostly days, his own benches. |
| Bram Tinselwood, Chief Elf of the Workshops | Pulling is the lead's call. A technician should have a say at safety stations. He cannot list those stations. October hours are spoken for. | E-306, E-307, E-317. All said alone. |
| Santa, sponsor | At a safety station he would "rather see a person there than a card nobody has checked". | E-308. Alone. |
| Eira Lund, Works Council chair | Hall-level card counts are "a record about equipment and about the hall": "I wouldn't open with 'no'". Small units can still identify a person. | E-310, E-311, E-315. Her view, **not a Council approval**. |
| Pip Kettleby, Head of IT | No shared role sign-ins. The Hollow has no station or revision fields. He wants a named person behind a role. | E-312, PIP-07, PIP-30. |
| Saga Mistel, Head of Elf People | About 900 late starters get a one-day course. Each hall should name one owner of its list. | SAG-15, SAG-35. |

**FACT · Contradictions kept visible.**
- Bram says pulling a card is the lead's call. Halvard says whoever spots a suspect card fetches him, and whoever knows the station decides what goes back up (E-306).
- Pip wants a named person behind each role (PIP-30). Eira warns a role held by one elf on a shift identifies that elf (EIR-33).
- Halvard once described an old card staying up and a reprint taking a week or more. Later, alone, he said the old card went in the bin and the new one was up sooner. These may be different events. [S-304: problems.md, P-06]
- Four accounts accept a board-revision lookup on a card. HAL-37 rejects it. [S-304: problems.md, P-05]
- Pip gave two accounts of whether exports without family data need Helga Vinter's approval (PIP-31, PIP-35).

## Current state

**FACT** · Whoever knows the station makes the card in the hall and fixes it with a pen (E-301). The lead decides to pull a card (E-306). At handover the lead walks the row and says aloud what is open. Nobody confirms what nights received (HAL-21). Quality knows of no step that reviews floor cards. [S-303: findings.csv, HAL-21, HAL-63, BRA-48 · S-304: problems.md, P-06]

## Business impact

**FACT** · Halvard caught one wrong setup from a stale card before anyone was hurt. That is one account, and it was not logged. [S-304: problems.md, P-06, HAL-11]

**UNKNOWN — needs a station walk** · How many cards are stale today, and how often a stale card is followed (HAL-39).
**UNKNOWN — needs a Finance link** · Cost of October teaching time. Bram's 30% output loss is his guess. [S-306: numbers.md]
**ASSUMPTION** · Six person-days in January–February would cover verification (A-111).

## Hypothesis

**AI INTERPRETATION** · Technicians who verify a card by running the station, and print it with a large revision code, a verified date and their role, make current cards recognisable on paper. If a Stop Card and a print block keep unverified cards off safety stations, no elf follows a wrong card at a dangerous station. Mapped to the tree in [ost.md](evidence/opportunity-tree.md) (H1–H5).

## Success metrics

| Metric | Baseline | Target | Measurement method | Timeframe |
|---|---|---|---|---|
| S2 · Verified-edition coverage (primary): share of trial stations with a verified current card, Stop Card up, or unchecked | UNKNOWN — needs a station walk | UNKNOWN — set by the hall and Quality before the trial | Weekly count in the app, checked by a floor walk | Trial weeks 1–4 |
| Wrong or stale card found at a safety station (stop rule) | UNKNOWN — no record (P-10) | 0. Any one stops the trial (S-301, Conditions) | Weekly walk by a technician and Quality | Trial weeks 1–4 |
| Verified history share | 0 (no records today, E-301) | UNKNOWN | App count | End of trial |
| **Prototype test (this sign-off):** stakeholders complete each journey unaided and say whether the flow matches the floor | Not run | Every journey completed, mismatches recorded | Moderated walkthrough of the prototype | Before Gate B sign-off of a trial |

## Validation plan

**AI INTERPRETATION** · This approval covers the clickable prototype only.
1. Build the journeys in the [prototype brief](prototype-brief.md) with synthetic stations and the organisers' synthetic Hollow pages.
2. Walk a technician, a shift lead and Quality through it. Record where the flow differs from their floor (A-101, A-103, A-106).
3. Kill the trial idea if technicians cannot author and verify a card faster than by hand (A-101), or if nobody will classify safety stations (A-104).
4. A floor trial needs separate approvals first: a Works Council design review (EIR-34, EIR-39), Helga Vinter's written view before real data (PIP-24, PIP-35), personal IT logins (PIP-33) and someone who owns the hours (BRA-47).

## Confidence

- **Known (FACT):** the card problem as Halvard describes it, the missing pull rule, and the stakeholders' conditions. Each comes from one or two people, mostly alone.
- **Uncertain:** stale-card frequency, the safety station list, who pulls and who replaces, the group-size floor, and whether technicians have the time (A-101–A-111).
- **Not approved by anyone:** every stakeholder reaction above is a view on a description. None is an approval.

## Statement

We believe that **Electronics setup technicians and shift leads** experience **station cards nobody can tell are current, with no owned way to pull and replace them**, resulting in **wrong setups at safety stations (one caught before harm, unlogged) and unplanned teaching**. By providing **a hall-office app that prints station-verified, revision-coded cards, with a Stop Card and a print block for unverified safety stations**, we expect to improve **verified-edition coverage** from **UNKNOWN (needs a station walk)** to **a target the hall and Quality set** within **weeks 1–4 of a February 2027 trial**. We will validate this first through **a moderated walkthrough of a local clickable prototype**, then a single-hall trial if separately approved.
