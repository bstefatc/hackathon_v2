# Mechanical consistency check: Business Statement, Technical Solution Overview, OST, assumptions, ADRs

- Date: 2026-12-12. Scope: `deliverables/01-business-statement.md` (BS), `deliverables/02-technical-solution-overview.md` (TSO), `discovery/ost.md`, `evidence/assumptions-register.md`, `deliverables/adr/*.md`, `discovery/constraints-and-numbers.md` and `discovery/numbers-crosscheck.md` (used as reference).
- Method: manual reading of BS and TSO, plus grep and scripted ID, link and count checks. Line numbers are for the files as they stand today.
- Status: AI check, not a human review. No file was edited other than this one. Nothing committed.

## Status (counts per category)

| Category | Issues | Breakdown |
|---|---|---|
| 1. Same user / problem / hypothesis / metric wording (§1) | 5 | 2 HIGH, 2 MED, 1 LOW |
| 2. Metrics M1, M2a, M2b, M3 (§2) | 2 | 1 MED, 1 LOW |
| 3. IDs (§3) | 3 | 1 dangling (H1), 2 citation or count errors |
| 4. Dates (§4) | 3 | 1 MED (shared with §2), 1 LOW-MED, 1 LOW |
| 5. Numbers (§5) | 3 | 1 do-not-quote hit (BS L31, L57), 1 MED overgeneralisation, 1 duplicate of §1 |
| 6. Privacy (§6) | 4 | 1 HIGH, 1 MED, 1 LOW, 1 INFO |
| 7. Broken relative links (§7) | 0 | 0 broken markdown links; 3 ambiguous bare refs; 4 planned files not yet created |
| 8. Word counts (§8) | n/a | BS main body 3,897; TSO main body 5,115 (wc -w, before Appendix A) |

Top items to act on before Gate A:
1. Privacy HIGH: `discovery/option-assessment.md` contained an individual-level statement about an interviewee that C-13 forbids. **Redacted by the lead on 2026-12-12; the statement is deliberately not repeated in this note.** Only the hall-level Elf People figure remains.
2. Withdrawal timing: BS uses three different rules (same day, one-shift tolerance, same-shift closure). Pick one.
3. Tally unit: BS counts marks, but TSO L39 and BS L176 say questions.
4. Dangling ID: "H1" is cited 14 times in the TSO and defined nowhere.

---

## 1. Same user, problem, hypothesis and primary metric?

| Element | BS (line) | TSO (line) | OST / other | Finding |
|---|---|---|---|---|
| Customer / user | L27: "a seasonal elf in their first weeks at an Electronics station"; co-primary veteran L31 | L14 and L77: "Only one person uses the software: the station-experienced hall role"; L96 the elf reads paper only | OST OUT-01 L24 owner Bram | **MED.** The BS names the elf as customer. The TSO names the hall role as the software user. Both can be true, but the TSO never states that the paper is for the elf. |
| Problem headline | L38: "Elves in their first weeks ask the setup veteran the same look-up questions every season, because there is no answer at the spot that they can trust." | No headline. FACT base L38–43 | OST OPP-01 L67, OPP-02 L75 | Consistent in substance. The TSO does not restate the headline. |
| Pilot hall | L20, L108, L147: Electronics, Oct–Dec 2027 | L39 Electronics; L45 "Oct–Dec 2027 pilot" | OST EXP-07 L184 Electronics | Consistent. |
| Hypothesis | L108: "...half the baseline... withdrawn the same day... no withdrawn card may stay up beyond one shift" | L36: "implements hypothesis **H1** of 01-business-statement.md §Hypothesis". H1 is not defined. | `option-assessment.md` L17 and §4.4 (L212) state the hypothesis without a label | **HIGH.** Dangling label (see §3). The TSO does not restate the hypothesis text, so it cannot be checked against it. |
| Withdrawal timing | L108 "same day" and "beyond one shift"; L123 "the same day"; L135 (M2b) "100% of withdrawals closed within the same shift" | L60 "withdrawn the same day"; L93 "closed within this shift? yes/no"; AC5 L358 | none | **HIGH.** Three rules: withdraw the same day, tolerate one shift, close within the same shift. The hypothesis and M2b disagree. |
| Primary metric M1: what is counted | L133: "weekly **paper-safe** question marks per newcomer" | L33 and L94: "routine-question curve" / "routine vs hands-on curve"; L36 and L64 name M1 "routine-question half-life" | OST OUT-01 L20 "routine-question half-life"; A-044 "paper-safe" | **MED.** The chart plots "routine" questions, which include revision items. M1 counts "paper-safe", which excludes revision items (decision D2). Different numerator. |
| M1 name | L133 "Routine-question half-life" | L36, L64 "routine-question half-life" | OST L20, L22 | Same name. OK. |
| M1 target | L108 "half"; L133 "≤50% of baseline weeks" | Not restated | OST L22 "≤50% of baseline weeks" | Consistent. The TSO is silent on the target (see §2). |
| The 1,100 tally: unit | L40 "about 1,100 **marks**"; L41 "It counts marks"; L162 "counting marks not minutes"; **L176 "~1,100 questions a season, ~25 of them about 70% of marks"** | **L39 "~1,100 questions a season"** | E-003 (first sentence says "questions", then "marks"); E-004 defines a mark: "Two benches asking the same thing earn two marks" | **HIGH.** The BS contradicts itself (marks at L40, L162; questions at L176). The TSO says questions. A question count and a mark count differ: a mark counts repeats across benches. Use "marks" throughout. |
| TSO restates hypothesis and metric targets | n/a | Not restated (only labels: L36 H1, M1, M2a, M2b, M3) | n/a | **LOW.** A reader of the TSO alone cannot see the targets. |

## 2. Metrics: M1, M2a, M2b, M3

| Metric | BS definition, baseline, target, timeframe (L133–136) | TSO reference (line) | OST | Mismatch |
|---|---|---|---|---|
| M1 routine-question half-life | Weeks until paper-safe marks per newcomer reach ≤50% of week-1 level. Baseline UNKNOWN. Oct–Dec 2027 intake; readout Jan 2028 (L133). | L36, L64 name only; L33, L94 plot "routine" (see §1) | OUT-01 L19–23 matches | **MED.** Numerator differs (see §1). **Baseline season label conflict:** L133 asks for a "Season 2026 tally"; L40 and L162 say "last season". E-003 says "last season". It is not stated whether "last season" is 2025 or 2026. Pin the season in the BS. |
| M2a hands-on not below baseline | "Not below baseline"; weeks 1–4; baseline UNKNOWN (L134) | L57 (item 5, guardrail) and L64 | EXP-07 matches | Consistent. The TSO gives no target. (**LOW**, folded into item 2 below.) |
| M2b withdrawn-card exposure | 100% of withdrawals closed within the same shift. Every change, Jan–Dec 2027 (L135). | L60 (item 8); L93 "closed within this shift? yes/no"; AC5 L358 | EXP-09 "Jan–Aug 2027 dry run" | Consistent with the TSO. The hypothesis (L108) says "beyond one shift", which is a different rule (see §1). |
| M3 elves' voice | "Majority agree" (A-043), week 2, anonymous paper slip (L136) | L36 names M3 | EXP-07 matches | Consistent. The TSO gives no target. |
| Pilot success rule | L147: M1 target met **and** M2a and M2b held. K4 stops the pilot on any injury or near miss attributable to a card. | L57 "BS kill K4 (safety)" | EXP-07 L184 | Consistent. |

Issues: (1) M1 numerator and season label (MED, see §1 and §4). (2) The TSO restates no targets or baselines for M1, M2a, M2b, M3 (LOW).

## 3. IDs: existence, dangling references, unreferenced IDs

| Family | Cited in BS | Cited in TSO | Defined in | Dangling | Defined but not cited |
|---|---|---|---|---|---|
| OUT / OPP / SOL / EXP | EXP-01–07, 09; SOL-01a–e, g, h | OUT-01; OPP-01–07; SOL-01a–h; SOL-04, 06, 07, 10; EXP-01–04, 08 | `ost.md` | **0** | OUT-00 (cited by quoting brief §9, not by ID); SOL-01 (bare parent); SOL-02, 03, 05, 08, 09 (rejected or parked); OPP-08–11 (parked). All intended. |
| A-### | 15 distinct | 21 distinct (incl. the withdrawn A-041 at L374) | `assumptions-register.md`, 55 rows | **0** missing | 22 not cited in BS, TSO or OST: A-001, 002, 003, 005, 006, 007, 008, 009, 010, 012, 014, 015, 016, 017, 018, 019, 021, 023, 028, 029, 035, 040. Informational. |
| E-### | 84 distinct | 33 distinct | `evidence-register.md`, 260 rows | **0** | 160 rows not cited in BS or TSO. Informational. All 33 TSO "E-### (KB)" labels match their register rows. |
| ADR-0001 to 0008 | n/a | All eight cited (L11, L17–20, L122–128, L140, L152, L158) | `deliverables/adr/` | **0** | 0 |
| F1–F8 | n/a | Defined and cited (L255–266, L62) | TSO | **0** | F4 is "could" and is excluded from the CI list at L62 but included in "All run in CI" at L255. See §9. |
| R1–R8 | n/a | Cited (L18, L57, L80, L87, L110, L260–261, L316–318, L356) | `adr/0003` L33–40 | **0** | 0 |
| K1–K4 | K1 (L144), K2 (L146), K3 (L145), K4 (L147) | K4 (L56), K2 (L321) | BS L143–147 | **0** | 0 |
| D1–D5 | D1–D5 (L17–21) | not cited | BS | **0** | Informational. |
| C-09 | L129 | not cited | `constraints-and-numbers.md` C-09 | **0** | Informational. |
| **H1** | not used | **14 uses**: L36, L53–L61, L63, L65, L66, L372 | **Nowhere.** The BS has no H1 label, and `option-assessment.md` §4.4 (L212) states the hypothesis without a label. | **1 dangling ID** | n/a. Fix: label the BS hypothesis "H1" (BS L108) and cite it, or change all TSO references to "BS §Hypothesis". |
| S-046, S-062 (prior-proposal sources) | n/a | S-062 cited at TSO L255 (F-suite) | `evidence-register.md` L56 and L72 (both rows exist). S-062 also cited in ADR-0001 L65 and ADR-0002, 0003, 0004, 0006, 0007 | 0 | n/a |

Citation and count errors:
- **A-051 is cited for something it does not say.** BS L134 says "a fall means 'gone quiet', not success [A-051]". A-051 says the opposite direction: a fall in routine questions with hands-on steady means elves found answers. **LOW-MED.** Re-cite or reword.
- **BS Appendix F L265 says "All 80 distinct E-IDs cited here".** The BS cites **84**. **LOW.** Correct the count. (The jtbd-canvas (27) and ost (39) counts in the same paragraph are correct.)

## 4. Dates

| Item | BS (line) | TSO (line) | Other source | Finding |
|---|---|---|---|---|
| Gate 1, Mon 14 Dec 18:00 Kyiv | L143, L259 | L214 (Gate B sign-off by 15:00, push by 16:00, 2 h buffer) | C-38; timeline | Consistent. |
| Build Tue 15 to Wed 16 Dec; working slice 15–17 Dec | L142, L176 | L215–216 | ADR-0001 L19 | Consistent. |
| Freeze rule, Wed 16 Dec 12:00 | not in BS | L216, L223, L317 | ADR-0006 L21 | Consistent (BS silent). |
| Demo, Thu 17 Dec | L142, L176 | L206, L217 | S-004 slide 5 | Consistent. |
| Fixtures and held-out key frozen, Sun 13 Dec | not in BS | L202, L213, L271 | n/a | Consistent. |
| Stack skills poll "before Tue 09:00" | not in BS | L152, L326 | ADR-0001 L20 | Consistent. |
| Interview chat closes 20 Dec 23:59 Kyiv | L143, L231 | not in TSO | timeline | Consistent. |
| The Night, 24 Dec 2026 | L227 | not in TSO | C-19; timeline | Consistent. |
| Veterans' rostered hours Jan–Aug | L116, L209 | not in TSO | C-24 | Consistent. |
| Council consultation from Jan 2027 (EXP-04) | L145 | not in TSO | OST EXP-04 | Consistent. |
| Season 2027 budget, Feb 2027 | L149 | not in TSO | C-18 | Consistent. |
| EXP-01 window, Jan–Mar 2027 | L144 | not in TSO | OST L178 | Consistent. |
| EXP-06 deadline, end June 2027 | L146 | not in TSO | OST L183 | Consistent. |
| EXP-05 and EXP-09 window | **L146 stage 4 "Jan–Jun 2027"** covers EXP-05, EXP-06 and EXP-09 | not in TSO | **OST EXP-05 "Feb–Jun 2027" (L182); EXP-09 "Jan–Aug 2027" (L186)**; BS M2b L135 "dry runs Jan–Aug" | **LOW-MED.** Stage 4 ends in June, but EXP-09 runs to August. |
| Pilot, Oct–Dec 2027 | L147, L176 | L45 | OST EXP-07 L184 | Consistent. |
| Readout, Jan 2028 | L133 only | not in TSO | n/a | Consistent (BS only). |
| **Season label of the 1,100 tally** | L40 and L162: "last season"; **L133: "Season 2026 tally"** | L39 "a season" | E-003: "last season" | **MED.** As of Dec 2026, "last season" could mean Season 2025. Pin one season in the BS. (Shared with §2.) |
| 410,000 overtime hours, 1–15 Dec | L98 (no year) | not in TSO | N-10: "Season 2025" (`constraints-and-numbers.md`) | **LOW.** Add "2025". |

## 5. Numbers

| Number | BS (line) | TSO (line) | Constraint row | Verdict |
|---|---|---|---|---|
| ~9,500 seasonal elves | L28 | not used | N-01 YES | OK |
| ~40% new | L28 | not used | N-04 YES + limit | OK. The 60% and "returning does not mean same hall" limit are not repeated, which is acceptable. |
| 4,000 / 5,500 counts; 23,500; ~3,600; ~5,900 | not used | not used | `numbers-crosscheck.md` rows 3 and 7 flagged | OK (not used). |
| ~1,100 tally | L40, L162 (marks); **L176 (questions)** | **L39 (questions)** | N-24: YES + limit | **HIGH** (see §1). The limit is stated at L40 and L162 and at TSO L39 ("his benches only"). |
| ~25 questions; ~70% | L40, L162, L176 | L39, L53 ("~25 recurring questions" in fixtures) | N-24 | OK. |
| 9 of 14 technicians eligible to retire | L49, L100, L195 (two people; "probably one figure") | not used | N-23 YES + limit | OK. The 9-of-14 and two-person limits are stated. |
| **"most of the people who hold the answers are old enough to retire"** | **L38** | not used | N-23 supports only "9 of 14 setup technicians" | **MED.** Overgeneralised. Replace with "9 of 14 Electronics setup technicians". |
| 38% "prepared well" | L102 ("finishers only"); L136 (M3 row) | not used | N-08 YES + limit | OK. |
| ~190 incidents | L93 ("reported only") | not used | N-11 YES + limit | OK. |
| 410,000 overtime hours | L98 (bare count; "We do not claim onboarding causes it") | not used | N-10 YES as bare count only | OK. |
| €50,000 threshold | L104 | not used | N-15 YES | OK. |
| "Six of them at my elbow" | **L31 and L57, labelled FACT** | not used | **N-26: "NO (memory)"**; OST OPP-04 L95 cites E-008 | **MED (do-not-quote hit).** One recollection, so it should not be labelled FACT. Relabel as CUSTOMER OPINION (one recollection) or drop the label. |
| ≤50% of baseline (target) | L108, L133, L176 | not stated | OST L22; A-042 | OK. Labelled as a team proposal (L133). |
| ~30% language | not used | L179 (labelled as Elf People's figure, one person, proxy) | N-20 YES + limit | OK. |
| MIN_GROUP_SIZE placeholder "10" | not in BS (BS: "not yet set") | L175 (placeholder, not agreed) | C-06; ADR-0004 L57 | OK. |
| Performance targets (1 s, 10 s, 15 s, 3 s, 2 min) | not used | L172 | labelled ASSUMPTION | OK. |
| Recall ≥80%, branch coverage 95%, 14-day logs, 2-season retention | not used | L177, L285, L278 (ASSUMPTION) | ADR-0004 L42 | OK. |
| Print sizes 18 pt / 28 pt | not used | L178 | ADR-0005 L30 | OK. |
| Retire-eligible 1,900; 14%; 45%; 58%; two-thirds; Bram's 30%; 61%; 1,400; ~900 late starters; 98%; 1.4M; 2.1%; 14% early leavers | **none used** | **none used** | N-07, N-09, N-17 to N-22, N-25, N-27, N-16 all "NO" or "YES + limit" | OK. Confirmed absent (grep). |

Do-not-quote hits: one (BS L31 and L57, "Six of them", N-26).

## 6. Privacy check

| # | Severity | Location | Finding | Action |
|---|---|---|---|---|
| P1 | **HIGH** | `discovery/option-assessment.md` (two places, incl. assumption A-101) | An individual-level statement about a named interviewee that breaches C-13 (`constraints-and-numbers.md` L32) and the A-041 note. The content is intentionally not reproduced here. | **Fixed 2026-12-12 by the lead:** both places redacted; A-101 marked withdrawn. |
| P2 | MED | `discovery/interviews-solo-and-followups.md` L111 and L605 | The Halvard background line says the 9-of-14 figure is "[S-006 §8 T15, shared with his consent]". The same turns (T14–T15) hold the confidential request in E-206. The "shared with his consent" claim does not appear in the register. E-206 says HAL-13 is the cleared hall-level fact, which does make the 9-of-14 figure usable. | Confirm that consent exists in writing. Otherwise remove the phrase. |
| P3 | LOW | `evidence/assumptions-register.md` L51 (A-041) | The redacted row still describes the withdrawn item's subject ("a named individual's personal retirement eligibility"). | Shorten to "withdrawn under C-13; content not recorded". |
| P4 | INFO | `constraints-and-numbers.md` L55 (C-26), L112 (N-13), L194, L215; `synthesis.md` T10 | The named LISTA specialist's retirement (Henrik Dahl, March) appears in these files. It is a departure date for a work role, not personal eligibility, and it is absent from BS and TSO (grep). `interviews-solo-and-followups.md` L27 says he is named only as "a named LISTA specialist" in the brief, which is inconsistent with the constraints file. | Accept as a work fact, or name him as "a named LISTA specialist" everywhere. |
| P5 | PASS | BS and TSO | No retirement, age, health or medical detail about any named individual. BS and TSO use only aggregate retirement figures (9 of 14, labelled as two-person and aggregate). Grep for health, medical, sick, age and family terms found nothing relevant. The personas are fictional. | None. |

## 7. Broken relative links in `deliverables/**`

| Check | Result |
|---|---|
| Markdown links `](...)` in `deliverables/**` | 11 links scanned. **0 broken.** |
| Bare file names in backticks that resolve only by convention | BS L73 and L167: `interviews-groups-and-open-questions.md`, `evidence-audit.md` (both resolve in `discovery/`). TSO L100: `02-container.md`, `03-component-ai-pipeline.md` (both resolve in `deliverables/c4/`). **LOW.** Use full paths. |
| Planned files cited but not yet created | TSO L281 `eval/report.md`; L283 `.gitlab-ci.yml`; TSO L189 `spec.md`, `tasks.md` (Spec Kit outputs). Expected, since they are future deliverables. **INFO.** |

## 8. Word counts (main body, before "Appendix A")

| Document | Main body (lines) | wc -w | Prose words (pipes and dashes removed) |
|---|---|---|---|
| BS | L1–179 (Appendix A starts L180) | **3,897** | 3,648 |
| TSO | L1–332 (Appendix A starts L333) | **5,115** | 4,348 |

Method: `awk` up to the first `## Appendix` heading. The `wc -w` figure counts table pipe characters as words, so the prose figure is the better comparison.

## 9. Other findings (outside the eight checks)

1. **MED. TSO acceptance criteria depend on cut items.** AC2 (L355) requires the 2022 slide to be flagged as a conflict, which is MVP item 11 (Should). AC7 (L360) requires the hall view, which is item 12 (Should). The cut line at L223 drops items 11–13 first. After the cut, two main-journey acceptance criteria cannot pass. Either move the conflict flag and hall view into Must, or mark AC2 and AC7 as conditional on those items.
2. **LOW. Two different PostgreSQL triggers.** TSO L146: "PostgreSQL if more than one hall". TSO L173: "6 halls → PostgreSQL". ADR-0001 L54 uses six halls. Align on six.
3. **LOW. F4 in CI.** TSO L62 excludes F4 from the CI list (F4 is "could"). TSO L255 says all F1–F8 run in CI. Align.
4. **LOW. Placeholder in BS header.** BS L10: "every claim citation-checked? (see audit)" is a question left in the header. Replace with a status.
5. **LOW. Count differences between BS Appendix A and OST.** The "moved returners" problem: OST OPP-03 L85 counts 3 direct people (Saga, Bram, Mira); BS A11 (L196) counts 2 (Mira, Halvard). The "retirement" opportunity: OST OPP-05 L102 counts 3 (incl. Bram); BS A10 (L195) counts 2. These are different claims, but the BS does not say so. Add a note.
6. **Checked and consistent.** ADR-0001 to 0008 agree with the TSO on stack, model tiers (Haiku for classification and screening, Sonnet for drafting, Opus offline only), retention, print sizes, the minimum-group placeholder, and the R1–R8 rule list. The 13 quotes checked in BS L31–L66 all appear verbatim in `inputs/raw/`. The TSO's 33 KB labels all match the register.
