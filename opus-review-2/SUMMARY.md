# Challenge F (Elf Onboarding): one-place summary

Status: both deliverables are **DRAFT**. Gate A (Business Statement) and Gate B (Technical Solution Overview) are **not approved**: approver and date are empty in both. Every stakeholder is an AI-played persona and all sample data is synthetic, so every figure describes the sample, not the real company. This file summarizes the `deliverables/`, `evidence/` and `discovery/` folders next to it; it adds no new evidence. Where this page and a source document differ, the source document wins.

## 1. The situation in 60 seconds

North Pole Enterprises hires about 9,500 seasonal elves; about 40% are new each year. They get a three-day classroom in early October, then learn at the bench beside a veteran. Nothing current, owned or findable is within reach at the bench, the veteran is the only reliable source, and nobody measures how long it takes a newcomer to work alone. Santa's target: by October 2027 a new elf works alone in half the time, a returner from day one, with no more of the veterans' December, and retiring know-how is kept. Safety comes first and is not traded for speed.

## 2. The documents we have

| Document | What it is |
|---|---|
| [deliverables/01-business-statement.md](deliverables/01-business-statement.md) | **Gate A.** Who has the problem, why it matters, hypotheses H-01 to H-07, metrics, validation plan, 13 open decisions. v0.3 |
| [deliverables/02-technical-solution-overview.md](deliverables/02-technical-solution-overview.md) | **Gate B.** What we build, MVP scope, architecture, AI failure scenarios, tests, demo, plan, risks. v0.3 |
| [deliverables/adr/](deliverables/adr/README.md) | 8 decision records (all "Proposed") |
| [deliverables/c4/](deliverables/c4/README.md) | 6 Mermaid diagrams: context, containers, pipeline, main-journey sequence, AI-failure sequence, card lifecycle |
| [evidence/evidence-register.md](evidence/evidence-register.md), [source-index.md](evidence/source-index.md) | 56 sources, 217 evidence items, 33 contradictions, each statement labelled FACT, CUSTOMER OPINION, AI INTERPRETATION or ASSUMPTION |
| [evidence/assumptions-register.md](evidence/assumptions-register.md) | 50 assumptions (A-001 to A-050) |
| [discovery/interviews-summaries.md](discovery/interviews-summaries.md) | Per-stakeholder interview summaries (jobs, pains, asks vs needs) |
| [discovery/synthesis.md](discovery/synthesis.md) | 9 cross-interview themes, counted by distinct stakeholder |
| [discovery/jtbd-canvas.md](discovery/jtbd-canvas.md) | Jobs-to-be-done for elf, hall head and veteran, Elf People |
| [discovery/ost.md](discovery/ost.md) | Opportunity solution tree: 7 opportunities, 12 solutions scored, 7 rejected, 12 experiments |
| [discovery/assumptions-prioritized.md](discovery/assumptions-prioritized.md) | Impact x risk ranking with a test per top assumption |
| [discovery/sample-data-analysis.md](discovery/sample-data-analysis.md) + `data-tables/` | Analysis of the six sample CSVs, 37 aggregate tables |
| [discovery/solution-brief.md](discovery/solution-brief.md), [prd-lite.md](discovery/prd-lite.md), [ux-notes.md](discovery/ux-notes.md) | One-page brief, requirements with Given/When/Then, UX and paper layouts |
| [discovery/critique-*.md](discovery/critique-business-statement.md), `revision-log-*.md`, `self-check-*.md` | Independent AI reviews (P0 to P3) of each deliverable and what was fixed |

## 3. Who is involved

| Person (AI persona) | Role | Why they matter here |
|---|---|---|
| Santa | CEO, sponsor | Sets the outcome; "safety comes first"; wants an old hand to confirm a result; one hall "would tell me something, but I wouldn't call it done"; spend over EUR 500,000 is his |
| Saga Mistel | Head of Elf People | Owns the HR extract, exit survey, incident log, course materials, rosters; source of most headline numbers (several not reproducible) |
| Bram Tinselwood | Chief Elf of the Workshops | Owns the six halls; would roster veterans' hours January to August, not October to December; no live-station changes before the Night |
| Halvard Pine | Senior setup technician, Electronics, 34 seasons | The only bench-level voice: keeps a paper tally of repeat questions; writes some cards unofficially; set conditions for taking part |
| Mira Tallow | Seasonal elf, 4th season (returner) | The only seasonal elf heard; "Nobody has asked me where I'd like to work" |
| Eira Lund | Chair, Elf Works Council | Hall-level and voluntary only; per-elf tracking is "individual tracking by another name". Her positions are hers, not Council decisions |
| Pip Kettleby | Head of IT | Runs The Hollow (wiki); season freeze; wants to know who signs in, which conflicts with the Council |
| Helga Vinter | Data Protection Officer | Written approval for any new use of data; real data may not go to an external model without it |
| Tove Ambersmith | Head of Quality | Safety; not yet asked to review any card |
| Edwin Ledgerwood | CFO | Over EUR 50,000 needs him; wants total cost and who pays in year two |
| Mrs. Claus, Juno Brightwater, Greta Nordberg | COO; data and reporting; inventory | Group rounds only, so thin evidence |

**Evidence limit:** 13 distinct stakeholders, but only **one seasonal elf and one technician in one hall** speak from the floor. Missing: a first-season elf, an early leaver, a night-shift lead, a second hall lead, the Council as a body.

## 4. The problems (as the evidence shows them)

| Problem | Evidence (sample unless stated) | Distinct stakeholders |
|---|---|---|
| **First-season elves feel unprepared** | 25.7% say "prepared well" (217 of 843) vs 42.0% of returners (652 of 1,551); the headline 38% hides this. Part of the gap is expected: returners are survivors with experience | Survey, 2,500 answers |
| **Early leaving** | 13.3% of first-season elves leave within three weeks (164 of 1,237) vs 1.1% of returners. The `left_early` flag shows only 8.1% and is blank for 17.3% | HR extract, 3,000 rows |
| **No current answer at the bench** | "The card, the whiteboard, or me. Mostly they pick me." About 1,100 repeat questions per season at one technician, about 25 questions make about 70% (tally unseen) | 5 (floor voices: 2) |
| **Nobody owns the cards; the wiki contradicts itself** | 61.0% of 9,000 Hollow pages unedited in three years; 17 of 20 actionable page texts sit in conflicting topics (for example three ways to log a reject) | 7 (floor: 1) |
| **First morning has no orientation** | Roster PDF gives hall and shift "and that's it". None of the 21 equipment types in the incident log appears in any of the 112 course slides | 7 (floor: 2) |
| **Veteran teaching time is counted nowhere** | "Nobody plans the teaching hours at all. They just come out of the veterans' output." 30% lower October output is Bram's estimate only | 7 (floor: 1) |
| **Nobody measures time to work alone** | No field in any of the six files holds it; the sponsor's "half the time" has no baseline | 7 (floor: 1) |
| **Know-how retires** | 9 of 14 Electronics setup technicians are retire-eligible within three seasons (eligibility, not forecast) | 6 |
| **Safety exposure** | 190 incidents; 58.9% involve first-season elves (about 1.5 times expected); lathe and soldering are 33.2%; 41 lost time or serious | Log, shares only, no hours |

**Contradictions to keep in mind:** several headline figures do not reproduce ("58% in first three weeks in that hall" cannot be computed, "two thirds of returner incidents in a new hall" is 37.2%, "98% completion" excludes late starters and is 86.5% over all rows); Santa's safety stance conflicts with the speed target; IT wants individual sign-in while the Council would resist it; five classroom days and skipping the classroom for returners have no data support.

## 5. What we want to resolve and how

**Focus (proposal, not approved):** a paper-first, owner-verified **Hall Starter Kit**, piloted in the **Electronics** hall in October 2027.

- **A first-hour sheet** (A4, visual-first, multilingual) for every first-season elf on the first morning. Maps to opportunity O-01, solution SOL-01.
- **Dated, role-owned bench cards** (A5) for repeat lookup questions only. Hands-on and safety items stay with a qualified person. O-02, SOL-02.
- **A hall-level measure**, no per-elf record, reviewed by the Works Council first. O-06, SOL-09.
- Content sources and dependencies: volunteer veteran conversations (SOL-08), a named card-owner role (SOL-12), and AI drafting inside the pod (SOL-03).
- AI is used inside the pod to draft and check; it never meets an elf.

**Why this over the alternatives:** widest evidence, serves the least-served group (first-season elves), and it is the only set that passes every constraint: nothing per elf, no safety judgement moved to paper or AI without a qualified person, no change to frozen systems, cost plausibly small (UNKNOWN). **Rejected or deferred:** five classroom days, an elf-facing app or chatbot, QR codes (phones are in lockers), an AI Q&A over The Hollow, per-elf trackers and successor registers (Works Council), Hollow clean-up. Returner changes are policy questions asked now, with no build.

**Why Electronics:** honestly, access: the only hall with bench-level evidence and a technician with stated conditions. Its early-leaving rate (14.1%) is not distinctive. Woodcraft is the proposed contrasting second hall, with Bram's agreement.

## 6. Hypotheses and how success is measured

| ID | We believe that... | Proposed target (an AI starting rule for a human to set) |
|---|---|---|
| H-01 | A visual-first first-hour sheet raises "prepared well" and lowers early leaving | Prepared well 25.7% to 34%; early leaving 13.3% to 9% or lower; both directional only |
| H-02 | Dated, owned cards cut repeat questions at carded benches (and elves did not just go quiet) | At least 50% fewer repeat marks than matched uncarded benches |
| H-03 | A named hall role (not a named elf) can keep cards current | 90% of cards verified within 60 days |
| H-04 | A weekly hall-level cohort count the Council accepts gives a usable independence signal | Three written Council answers; no flat refusal |
| H-05 | A volunteer veteran will give 20 to 30 minutes and the notes become cards | Every volunteer confirms the notes are accurate and his own |
| H-06 | An AI aid inside the data centre finds conflicting pages and drafts faster, with a human catching errors | At least 80% recall on known conflicts; 10 of 10 seeded errors caught |
| H-07 | (Policy track, no build) Returners need not repeat Charter and safety; the rostering rule has an owner | Written answers before the February 2027 budget |

**Pilot design:** within-hall, not a randomized test. Cards go on a rule-chosen subset of benches first; matched uncarded benches and the other five halls are comparison. Result is read in **January 2028**, after Santa's October 2027 date. One hall can show direction, not payback, and the smallest detectable change in "prepared well" is about 8 points, so a miss is inconclusive rather than a failure.

**Entry gate:** nothing goes live until a named qualified person signs it, Quality has reviewed the safety-critical list, and any AI-drafted or translated text has had the same sign-off. **Kill criteria** (any one stops the component): an incident linked to a wrong or missing card; a safety-critical item on a lookup card; any per-elf field or published cell below the Council minimum; Council or Santa decline; no named card-owner role by the go/no-go date.

**What is UNKNOWN:** time to work alone (no baseline), euro value of any impact, replacement cost per leaver, cost of the slice and the year-two payer, the pilot-hall survey baseline (the survey has no hall field), the Council's minimum group size.

## 7. The technical solution

**What we build for the hackathon:** the **Starter Kit Studio**, a small staff-only tool that makes the paper trustworthy to produce. No elf has an account, a screen or a record.

**Flow:** import The Hollow export, group by topic, redact names, flag stale or ownerless pages, quarantine injected text; detect conflicting instructions; **abstain and show the conflict** (the tool never picks the source); a setup-technician role picks the source; a safety classifier keeps hands-on and safety items off the card ("Ask a qualified person"); AI drafts every line as a quote from the chosen source; a deterministic validator checks it; a person verifies; the card prints with date, valid-until and role. An unverified or expired card cannot print.

**Architecture:** one Python container (FastAPI, SQLite, server-rendered pages with print CSS) inside the data centre; one LLM gateway as the only way out, with modes `off`, `replay` (recorded synthetic responses, always labelled) and `sandbox-synthetic`; synthetic data only ever goes to a model; the database holds hall-level aggregates and role-only records, never names. **The model may only make a gate stricter, never looser.** With the model off, the workflow still runs.

**MVP (11 items, tiered):**
- **Must (the minimum demo slice):** ingest and hints (01), conflict detection with abstain (02), safety classification (03), grounded drafting and validator (04), verified-owner workflow (05), print-ready A5 card (06), LLM gateway (08), evaluation harness (10).
- **Should:** hall-level read-only view (09), owner-note intake (11), A4 first-hour sheet inside (06).
- **Stretch:** reviewed translation (07). Cut order if time runs out: 07, 11, 09, the A4 sheet.
- Every item links to a hypothesis (H-##) and opportunity (O-##/SOL-##); H-07 has no build by design.

**ADRs (all Proposed):** paper-first, staff-only tool; AI inside the pod with a human deciding; grounded drafting and verified-owner gate; hall-level aggregates, no individual data; LLM gateway, data boundary and model-off fallback; model tiering; Python/FastAPI/SQLite stack; visual-first sheet and reviewed translation.

**Responsible AI:** 12 named failure scenarios, each with detection, mitigation and a test: hallucinated instruction, stale instruction, contradictory pages, wrong language or altered safety word, prompt injection, missing owner or expired card, model outage, reproduced person's name, rubber-stamp review, misclassified safety item, data egress, model drift. Honest residual risk: the validator proves grounding, not truth, so a faithfully quoted wrong page verified by a tired owner is still wrong. The verified-owner gate is a **process control, not a security control**, until IT and the Council agree how a role is asserted.

**AI across the lifecycle:** discovery (ingest, synthesis, assumption ranking), design (alternatives, ADR and C4 drafts, adversarial review in a separate context), build (Spec Kit chain with human review of every merge), test (golden and adversarial cases, independent code review), delivery (evidence pack, demo script). Humans decide scope, safety labels, approvals and release.

**Demo (Thu 17 Dec, 5 minutes):** business case; topic "How to log a reject" shows four pages and three incompatible methods and the Studio refuses to pick; a role picks the source; the "is this a reject" decision becomes "Ask a qualified person"; a draft appears with each line quoted; a seeded wrong draft is rejected live; the owner verifies and the A5 card prints; an unverified card cannot print; a planted instruction is quarantined; the model is switched off and the journey finishes; test counts per slice.

**Plan:** Mon 14 push both documents by 16:00 (deadline 18:00 Kyiv or the pod is disqualified); Tue 15 core path model-off, checkpoint 18:00; Wed 16 drafting, security review, feature freeze 18:00; Thu 17 release candidate and demo.

## 8. Biggest risks and open questions

1. **No human has confirmed the persona evidence (A-001).** The Business Statement proposes a 30-minute call on ten key figures before the deadline.
2. **Eleven MVP items in two build days.** Mitigated by the Must-only minimum slice and two checkpoints.
3. **Monday 18:00 commit deadline.** Don't wait for approvals: push as DRAFT, record approvals later.
4. **No model route for real data.** Organisers haven't answered whether the synthetic sample may go to the hosted model (Q-10).
5. **Council read.** Weekly counts and role sign-offs may look like tracking; no entry form is built until the Council reads the design.
6. **Safety.** Quality hasn't been asked to review the safety-critical list.
7. **One hall, one seasonal elf, one technician.** Findings may not generalize; proof arrives January 2028.
8. **Targets are AI-set.** A human must set or change them.

## 9. Decisions waiting for a human

**Gate A (13 items; 1, 2, 4 and 7 block approval):** define "works alone" and name an outcome owner; get Santa's evidence bar for one hall; set the proposed targets; have a customer-facing human confirm the persona evidence; choose the pilot hall(s) with Bram; decide whether to ask the returner policy questions now; confirm the AI stance; ask for the missing voices and Quality review; set a budget holder and ceiling; start the Council process; confirm which season the sample describes; ask Saga to add a hall field to the December 2026 exit survey.

**Gate B (9 items):** approve MVP scope and cut order; approve the AI stance; approve the stack and name a hosting owner; decide who plays roles in the demo; send the organisers the data question; accept that the owner gate is a process control for now; decide who pushes to GitLab before 16:00 Monday; decide on the AI disclosure line on cards; record both approvals in the documents.

## 10. Known gaps in what was produced

- `discovery/sample-data-analysis.md` names `hollow_page_text_classes.csv`, which was never produced.
- The six Mermaid diagrams parse but were not checked rendered.
- Analysis scripts in `evidence/scripts/` hard-code local paths.
- Size and role estimates in the technical document (pod size, three engineers, costs) are assumptions, not facts.
- Halvard's personal disclosure made in confidence in one session was deliberately left out of every document.
