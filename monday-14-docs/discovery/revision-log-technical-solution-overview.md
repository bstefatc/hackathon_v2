# Revision log: Technical Solution Overview v0.1 → v0.2 (2026-12-12)

- Author: architect / tech-lead agent (AI). Inputs: `discovery/critique-technical-solution-overview.md` (F-01..F-39), `discovery/consistency-check.md` (TSO items), `deliverables/01-business-statement.md` v0.2, `discovery/revision-log-business-statement.md` §3, `discovery/ost.md`, `evidence/assumptions-register.md` (A-001..A-062). Approver: PENDING (Gate B). Nothing committed.
- Files changed: `deliverables/02-technical-solution-overview.md`; `deliverables/adr/0001..0008` + `README.md`; `deliverables/c4/01..03` + `README.md`; new `deliverables/c4/*.svg` (4 renders). Section names below refer to v0.2.
- **Claims verified before acceptance:** F-01 (v0.1 ADR-0003 R3 row vs v0.1 AC2: confirmed); F-04 (no provenance for `question.category` anywhere in v0.1: confirmed); F-07 (v0.1 c4/03 sequence step "deterministic floor plus T5 matches" vs ADR-0006 §3: confirmed); F-08 (no API key in `inputs/raw/organisers/*`: confirmed by reading slides 5–7); F-16 (`process-prior/deliverables.md`: "This is not the team's own repo": confirmed); F-23 (bundled `claude-api` catalog: Sonnet 5.5 `disabled` → 400, `between_tools` instead; Haiku 5.5 adaptive by default, effort default `medium`; non-default sampling → 400; refusal stop reason: confirmed); F-35 (E-046 says "no floor terminal or phone", not lockers: confirmed); F-36/F-13 (E-124 proviso, E-008 six learners: confirmed in the register); F-28 (v0.1 container PNG: overlapping labels confirmed visually). F-15 (WeasyPrint import failure, Python 3.14.6) is the critic's run; **not re-run by me**, cited as "FACT, critique run".

## 1. Disposition of every critique finding

| ID | Sev | Disposition | Change location (v0.2) |
|---|---|---|---|
| F-01 | P0 | ACCEPTED (both of the critic's options combined) | R3 split into R3-meaning / R3-id / R3-qualifier; `REVISION_POLICY = A|B` (default A) per D2; B5 decision with fallback `R3_QUALIFIER = block` + revision-free twin question. ADR-0003 Decision §4 + appendix; TSO B5, AC1, AC2, Appendix C key table |
| F-02 | P0 | ACCEPTED (preferred option: extractive) | Printed line = stored veteran sentences; model `text` ignored; whole-sentence spans; protected tokens; paraphrase only as Could behind a containment gate. F9 added (5 planted mutations). Gating G2 computed from rendered PDF text by a separate script (not trivially satisfiable); G4. ADR-0002; ADR-0003 R1; TSO §Testing 2–3 |
| F-03 | P0 | ACCEPTED | Must = vertical slice MV-01..MV-10 (~43 h ±40% vs ~40 net for 3, Appendix D); Should pre-sorted MV-11..16; Could MV-17..20; freeze decision tree; Curveball window Wed 12–15. TSO §MVP scope, §Delivery plan |
| F-04 | P1 | ACCEPTED | Category human-set (`category_source = human`), model category discarded (test), null → ask; validator default-deny (paper needs R7 pass and no rule). ADR-0003 Decision §1–2, R7 |
| F-05 | P1 | ACCEPTED | R0 normaliser (NFKC, Cf strip+flag, confusables, casefold, dash/quote unify, umlaut-fold pass), shared with scrubber; Hypothesis fuzz. ADR-0003 §3 + appendix; TSO F3 |
| F-06 | P1 | ACCEPTED | R9 language/script gate; Ukrainian + French hands-on fixtures. ADR-0003 R9; TSO F3, AC3 |
| F-07 | P1 | ACCEPTED | Preview (may call T5) vs commit (pure); invariant test with raising stub; sequence diagram rewritten. ADR-0006 §3; c4/02 invariant 2; c4/03 |
| F-08 | P1 | ACCEPTED | Risk row 2; Integrations row UNKNOWN; ask today; cassettes by Tue 17:00. TSO §Risks, §Integrations, §Delivery plan; ADR-0007 §3 |
| F-09 | P1 | ACCEPTED | Signed session with `hall_id` + `role_id`; hall scope from session, 403 test (AC8); stated plainly that it binds a role, not a person. ADR-0004; TSO §Technical requirements |
| F-10 | P1 | ACCEPTED | ≥ 40 held-out items, ≥ 1/3 human-written, first run kept, post-hoc log, rule-of-three bound reported, first run live then replayed. TSO §Testing 3; ADR-0006 §6 |
| F-11 | P1 | ACCEPTED | Disclosure protocol (live badge, first-minute statement, labelled replay with recording date, Q&A live question, call log). ADR-0006 §5; TSO §Delivery plan, Appendix C |
| F-12 | P1 | ACCEPTED | T2 removed; held-out names, Cyrillic, diacritic in F5; fail-closed capitalised-token gate; production consequence stated. ADR-0007; ADR-0008; TSO F5 |
| F-13 | P1 | ACCEPTED | "Pseudonymous by role"; schema snapshot allowlist test; cohort-of-6 suppression demo (AC-S1); `met_h1_rule` aggregate only; free text scrubbed on write; no totals beside suppressed cells. Weekly tally replaced by `intake_tally` (also BS M1). ADR-0004; TSO §Technical requirements, Appendix A |
| F-14 | P1 | ACCEPTED | Day plan rebuilt per the critic's proposal. TSO §Delivery plan |
| F-15 | P1 | ACCEPTED | Playwright/Chromium primary; WeasyPrint optional; `make doctor`; Python 3.14 default, ≥ 3.12, pinned Tue. ADR-0001 (file name kept for link stability) |
| F-16 | P1 | ACCEPTED | `make ci` local first; GitLab CI = Could MV-20; risk row 13. ADR-0001; TSO §Testing 4 |
| F-17 | P1 | PARTLY | Gate-1 logistics section with `<PUSHER-1>`, `<PUSHER-2>`, `<VERIFIER>` placeholders, push whole `deliverables/` + `docs/ai-usage-log.md`, draft push Sunday. **Cannot be done by an agent:** getting the URL, testing VPN, writing real names, approvals |
| F-18 | P1 | ACCEPTED | AC1–AC8 depend only on Must; conflict = keyword floor (Must); hall view and sheet moved to AC-S1/AC-S2; translation removed. TSO Appendix B |
| F-19 | P1 | PARTLY | Rule spec committed as ADR-0003 appendix (what Gate B approves); approver named as a role with `<NAME>` placeholder. `rules/lexicon_v0.yml` itself is a build artefact (Tue), outside my write scope |
| F-20 | P2 | ACCEPTED | Safety block = human-authored static text per station (`station_safety_block`), outside AI path and R2. ADR-0003 §7; ADR-0005 §6 |
| F-21 | P2 | ACCEPTED | Edits = token deletion only; protected tokens. ADR-0002 §3–4; TSO §User experience 3 |
| F-22 | P2 | ACCEPTED | Change scope (station or spots); replacement previewable, confirm blocked until closure (no reprint deadlock). TSO UX 5, AC5; c4/03 |
| F-23 | P2 | ACCEPTED | Model settings corrected; `stop_reason` handling; fault-injection test. ADR-0008; ADR-0006 §4; TSO §Testing 4 |
| F-24 | P2 | ACCEPTED | Timed 5-min script: model-off default, live only on T3, one live failure proof, F-suite output for the rest. TSO Appendix C |
| F-25 | P2 | PARTLY | Risk-based review rule replaces "every merge". Filling the human-check column of the usage log needs real humans; my rows say `_pending_` |
| F-26 | P2 | ACCEPTED | Injection fixtures in transcript, question, change description, slide footer; escaping test. TSO F6 |
| F-27 | P2 | ACCEPTED | Autoescape, no `|safe`, Playwright route blocking, WeasyPrint `url_fetcher` if used; `<img src=http://…>` test. ADR-0001; TSO F6 |
| F-28 | P2 | ACCEPTED | Context and container redrawn as flowcharts with C4 labels; SVGs committed. c4/01, c4/02, README |
| F-29 | P2 | ACCEPTED | Drift removed: translation gone everywhere; T2 gone; category input drawn in c4/03; hall lead scoped by session |
| F-30 | P2 | ACCEPTED | T1 one cached batch call, Should. ADR-0008 |
| F-31 | P2 | ACCEPTED | Performance = targets to measure Sunday; no p95 claims below 20 samples. TSO §Technical requirements |
| F-32 | P2 | ACCEPTED | Alembic, FTS5, mypy cut; coverage target on `validator/` only. ADR-0001; TSO MV-21 |
| F-33 | P2 | ACCEPTED | Risk rows for LLM access, Curveball, scope/illness, toolchain/CI/Gate-1. TSO §Risks |
| F-34 | P3 | ACCEPTED | H1 now defined in BS v0.2; TSO header says "H1 = the Hypothesis blockquote" and quotes its withdrawal rule |
| F-35 | P3 | ACCEPTED | "no floor terminal or phone for Mira in Wrapping". TSO FACT base; ADR-0002 |
| F-36 | P3 | ACCEPTED | E-124 proviso quoted. ADR-0004 Context; TSO Privacy row |
| F-37 | P3 | ACCEPTED | Re-validated v0.2 blocks myself (5/5 parse, 5/5 render, mermaid 12.4.1 + mmdc). TSO Appendix F; c4/README |
| F-38 | P3 | ACCEPTED | WAL, `busy_timeout`, per-run temp DB. ADR-0001 |
| F-39 | P3 | ACCEPTED | Price source = bundled `claude-api` catalog (cached 2026-11-03, read 2026-12-12). ADR-0008 |

**Rejected outright: none.** Partly: F-17, F-19, F-25 (the remaining parts need humans or are outside my write scope).

## 2. Consistency-check and BS-revision items

| Item | Disposition | Where |
|---|---|---|
| Undefined H1 | Done: points at the BS Hypothesis blockquote; rule quoted | TSO header, §Proposed solution |
| One withdrawal rule | Done: H1 wording; `met_h1_rule` tick "ticked down before the next shift started"; "same day" removed | TSO UX 5, MV-08, AC5; ADR-0004 |
| M1 re-pointed (no half-life, no weekly curve) | Done: M1 definition quoted; hall view = one figure per intake (Should), `intake_tally` | TSO §Proposed solution, MV-12, AC-S1; ADR-0004, ADR-0005 |
| "marks" vs "questions" | Done: "~1,100 marks (all questions)" | TSO FACT base |
| M2c / M4 hooks | Done: M2c printed checklist (Could MV-18, ADR-0005 §5), EXP-10 legacy list; M3/M4 explicitly outside the tool (MV-24) | TSO MVP |
| PostgreSQL trigger inconsistent | PARTLY: aligned to one rule, "once more than one hall shares an instance" (not "six halls"): SQLite's single writer is the reason, and per-hall instances would not need it | TSO §Technology stack; ADR-0001 |
| F4 CI inclusion inconsistency | Done: F4 is Out (MV-21); stated once | TSO §Testing 2 |
| AC2/AC7 depend on Should | Done | TSO Appendix B |
| D2 Option A/B support | Done: config flag; key covers both | ADR-0003 |
| K1–K5, D1–D5 dates | Referenced only; not restated (BS owns them) | — |

## 3. Self-check (scripted, 2026-12-12)

- Every `E-###` (49 distinct), `A-###` (21 distinct; A-041 not used), `S-###` cited in the TSO, ADRs and C4 exists in the registers; every `OPP-/SOL-/EXP-` exists in `discovery/ost.md`; every `H1, M1, M2a, M2b, M2c, M3, M4, K1–K5, D1–D5` exists in BS v0.2. Script: grep of IDs against `evidence/evidence-register.md`, `evidence/assumptions-register.md`, `discovery/ost.md`, `deliverables/01-business-statement.md`.
- Old terms ("half-life", "routine-question", `tally_week`, `closed_same_shift`, "same day") remain only in "replaced X" notes.
- Every MVP item MV-01..MV-24 maps to H1/an M-metric and an OPP/SOL/EXP node, or is Out with a reason.
- Mermaid: 5 blocks, 5 valid (mermaid 12.4.1 `parse`), 5 rendered with `mmdc` + local Chrome; SVGs committed in `deliverables/c4/`.
- TSO main body: 4,256 words (`wc -w` up to Appendix A, pipes counted; v0.1: 5,115).

## 4. Candidate assumptions for the register owner (not written by me)

- R3-qualifier reading of D2 Option A is acceptable to the Gate A approver (B5).
- ~43 person-hours Must estimate (Appendix D) fits a three-person pod on Tue–Wed (extends A-024).
- The pod has API access to `claude-sonnet-5-5` from the demo network (currently UNKNOWN).

## 5. Remaining weaknesses (stated, not fixed)

- Sentence *selection* can still pick the wrong veteran sentence for a question; only human confirmation and the key's expected sentence IDs catch it.
- Default-deny + R4 numbers rule will over-block; the false-ask rate may make few cards printable in the demo fixture set.
- Must estimate is at capacity for three people and over it for two.
- LLM access, GitLab URL, pushers, safety-rule approver and both gate approvals are all still human-pending.
