> Superseded for the current candidates by the [13 December option scoring](../../proposals/option-scoring-13-december.md).

# Option Assessment: Challenge F, Elf onboarding and knowledge

> **Status.** Independent AI draft (lead-strategist agent), 12 Dec 2026. **Not approved.** This is a recommendation; the human team decides. It is input to GATE A (`deliverables/01-business-statement.md`), not the gate itself. Approver: _pending_ · Date: _pending_.
> **Citation convention.** `HAL-03/E-003` = row `HAL-03` of [S-020: knowledge-base/findings.csv], imported 1:1 as `E-003` in `evidence/evidence-register.md`. The register gives the primary transcript (S-006..S-013) for each row. "(group)" = said in a group round (weaker). Organiser docs: [S-001 brief §n], [S-002 company §n], [S-004 slides, Slide n]. Prior drafts: [S-062 gate-1-decision-proposal.md], [S-061 earlier-options.md], [S-046 budget-tiers.md], [S-063 station-coverage-hub.md]. Problems `P-nn` = [S-024: knowledge-base/problems.md].
> **Labels:** **FACT** (in a source) · **CUSTOMER OPINION** · **AI INTERPRETATION** · **ASSUMPTION** (proposed `A-1xx`, not yet logged; log them in `evidence/assumptions-register.md` if adopted).

---

## 0. Recommendation in 15 lines

1. **Recommend: "Bench Answers": veteran-confirmed answers to the questions that keep a veteran at the newcomer's elbow.** This is a question-first hybrid. Change control and withdrawal stay in as its safety backbone. It is not the centre of the product.
2. **Who:** first-weeks elves at Electronics stations (first-timers, and returners moved from another hall), and the setup veteran they interrupt. Pilot hall: Electronics.
3. **Problem (FACT):** one veteran's tally holds ~1,100 questions a season. ~25 questions make up ~70% of the marks, the same every year [HAL-03/E-003]. Nobody can say where the answers live [SAN-02/E-087]. No card has an owner, and stale ones stay up [HAL-34/E-153, BRA-20/E-155].
4. **How it works:** the veteran answers the hall's recurring questions in their own words, at the station. AI drafts arm's-length card text that cites that answer. Deterministic rules plus the model send anything hands-on to "ask a person". A role holder who has stood at the station confirms. Output is paper at the exact spot, plus a two-sided first-morning sheet with a "different in this hall" side. A change withdraws every dependent line the same day.
5. **Why it beats the prior draft:** the prior draft is centred on a hall-office role that does not exist today, and it measures tool hygiene. This option is centred on the elf and the veteran's time, and it measures a hall-level learning curve (§3).
6. **The honesty gap, partly closed:** we split "veteran at the elbow" into (a) look-ups that paper can safely carry and (b) hands-on supervision, which stays human. We claim only (a). Whether (a) is big enough to halve elbow time is **UNKNOWN**: the tally counts marks, not minutes [HAL-04/E-004, HAL-05/E-005].
7. **Hypothesis:** if a hall's recurring look-up questions are answered by veteran-confirmed, dated, exact-spot cards and a first-morning sheet, with same-day withdrawal on change, then the hall's routine-question curve per newcomer reaches half its week-1 level in **half the weeks** it takes today. Hands-on question-asking must not drop, and no withdrawn card may stay up past one shift.
8. **Primary metric:** "routine-question half-life", hall/intake level, from the veteran's own unnamed paper tally. **Baseline UNKNOWN**: needs a week-dated tally from Halvard. Target: half the baseline, Electronics, Oct–Dec 2027.
9. **Works Council fit:** no table for elves; roles only; hall-level counts above a Council-set minimum group size. Eira had "no quarrel" with sheets and cards [EIR-21/E-169]. The tally needs a written design first [EIR-22/E-170].
10. **Live demo (5 minutes):** tally question, then the veteran's words, an AI draft citing them with a conflicting 2022 slide flagged, a hands-on question blocked, confirm, print card and sheet, curveball revision, withdraw, take-down list, then the failure suite and a model-off rerun.
11. **Kill if:** sorting the tally shows fewer than half of the top questions are paper-safe; or no role with same-day pull authority exists for October; or the Council rejects every hall-level measure.
12. **Biggest risks:** paper not read; no owner in October; fewer questions meaning elves have gone quiet; AI marking hands-on content as paper-safe; external-LLM clearance.
13. **Out of scope:** rostering/placement, classroom changes, any per-elf record or readiness judgment, phone/kiosk look-up, tacit "sound" transfer, LISTA, non-hall departments.
14. **Before Monday:** ask Halvard (tally dated by week? sort it?), Bram (is this his second-hall test?), Eira (what the Council needs in writing for a week-dated category tally), Santa (would this convince him?). The chat closes 20 Dec [S-023 open-questions.md, l.5].
15. **Scores (out of 35):** Bench Answers **30** · First-Morning Pack 27 · prior SKCC 24 · Veteran capture 22 · Ask-the-station 19 · Returner welcome 18 · Teaching visibility 17.

---

## 1. Scoring matrix

Scale 1 (poor) to 5 (strong). On (c) Works Council/privacy, **5 = lowest risk**. Justifications and citations are in §2.

| # | Option | (a) Evidence & distinct customers | (b) Fit §9 + Santa | (c) WC/privacy (5 = safe) | (d) Live demo by Thu, 2–3 people | (e) Genuine AI + testable failures | (f) Measurable without tracking elves | (g) Judging upside | **Total /35** |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Prior draft: Station Knowledge & Change Control (SKCC) | 4 | 2 | 5 | 4 | 4 | 2 | 3 | **24** |
| O2 | First-Morning Pack (question-first, paper) | 4 | 4 | 4 | 4 | 4 | 3 | 4 | **27** |
| O3 | Returner "what changed" + hall welcome / placement | 3 | 3 | 2 | 3 | 2 | 3 | 2 | **18** |
| O4 | Retiring-veteran know-how capture studio (AI interviewer + dry run) | 3 | 4 | 3 | 3 | 4 | 2 | 3 | **22** |
| O5 | Ask-the-station assistant (RAG over verified cards; kiosk/phone page) | 2 | 2 | 3 | 5 | 3 | 2 | 2 | **19** |
| O6 | Hall-level teaching-capacity visibility | 3 | 2 | 2 | 4 | 1 | 3 | 2 | **17** |
| **R** | **Bench Answers = O2 core + O1 withdrawal backbone + "capture at the station" from O4 + hall-level "different in this hall" side from O3** | **4** | **4** | **4** | **4** | **5** | **4** | **5** | **30** |

**AI INTERPRETATION, on reading the matrix.** The spread is narrow at the top: R vs O2 is a difference of framing and measurement, not of product. The real decision is between a **change-first** product (O1) and a **question-first** product (O2/R). O5 scores highest on demo-ability and lowest on floor reality. That is the classic hackathon trap the "cannot win if main journey doesn't work" rule punishes in spirit, if not in letter [S-004 slides, Slide 7].

---

## 2. Option-by-option assessment

### O1: Prior draft: Station Knowledge & Change Control (SKCC) [S-062]

**What it is.** A hall-office web app that registers every card and spot. A Stop Card is flipped at the bench. AI does change-impact matching across cards, sheets, Hollow pages and slides, then drafting, paper-vs-person sorting and translation drafts. Output is printed cards plus a take-down list. First-morning and "what changed" sheets are by-products [S-062 §Quick summary, §2].

**Critical evaluation: what is right (keep):**
- **FACT:** the privacy architecture: nine non-personal tables, no `elf` table, roles only, coarse-week logs [S-062 §4.1, §4.3]. Santa liked "nothing recorded about any elf" [SAN-09/E-171]. Eira: cards are "equipment, not elves" [EIR-14/E-124, group].
- The F1–F8 failure suite and Model-Off mode [S-062 §4.4]. These directly answer the "cannot explain or test AI failure scenarios" disqualifier [S-004 Slide 7]. Keep them wholesale.
- **FACT:** the safety problem is real. A stale card led to an incorrect setup that was caught before harm [HAL-11/E-011, once alone]. No revision notice reaches the hall [HAL-35/E-154, BRA-36/E-257, TOV-02/E-129 (weaker)].

**Critical evaluation: what is wrong:**
1. **The primary user does not exist.** The flow runs through "the hall role" who enters changes and confirms. **FACT:** nobody has that job [HAL-34/E-153, BRA-20/E-155]. Santa does not know who holds it [SAN-13/E-234]. Mrs. Claus will not settle it this season and gives no date [MRS-02/E-193, weaker]. Bram says a role covered only Jan–Aug "is empty when the cards go wrong, which is when the new elves arrive" [BRA-35/E-256]. A product whose main user is hypothetical carries a main-journey risk in real deployment, even if the demo works.
2. **The trigger is unowned.** Change control starts when someone notices a change. **FACT:** revisions are heard first from the station's sound [HAL-51/E-258], and nobody can name who signs off revisions [BRA-36/E-257]. The AI's best work (impact matching) sits downstream of the weakest link.
3. **It optimises the least-used channels.** It matches Hollow pages and 2022 slides. **FACT:** The Hollow is not used on the floor [HAL-10/E-010, MIR-08, PIP-04/E-069]. Only ~200 page texts are in the sample [PIP-03/E-068]. Updating unread pages adds little to brief §9.
4. **Its metrics measure the tool, not learning.** Card coverage and change-to-swap turnaround [S-062 §5.1] say nothing about time without a veteran. The draft admits it [S-062 §1, §5.1 "Honest gap"].
5. **Sponsor fit.** Santa: "I'm not asking you for an app" [S-004 Slide 3]. A document-governance back office is the most "app-like" of the options, and its story starts from an admin workflow, not from an elf.

**Scores.**
- (a) **4**: P-06 is Repeated across Halvard, Bram, Tove (weaker) and Pip. That is 4 distinct people; the near miss is once.
- (b) **2**: hits Santa's card criterion [SAN-08/E-127, group]. Does not address halving or returner day-1.
- (c) **5.**
- (d) **4**: clear, scoped flow.
- (e) **4**: cross-document matching is a genuine AI task, with testable F1–F8.
- (f) **2**: hygiene metrics.
- (g) **3**: strong engineering and AI marks, weak business outcome.

### O2: First-Morning Pack (question-first) [S-061 §1]

**What it is.** The hall's recurring questions become confirmed, dated answers on a two-sided first-morning sheet and exact-spot cards. The model drafts and never sits on the newcomer's path. "Ask the setup lead" is the default for anything else.

- **Evidence (FACT).** The tally: ~1,100 marks, ~25 questions ≈ 70%, Repeated alone [HAL-03/E-003, HAL-19/E-019]. Santa heard a repeat question and nobody could say where the answer lived [SAN-02/E-087]. Mira: "where do I actually find out what I'm supposed to be doing?" [MIR-12/E-108, group]. Survey free text: not knowing what to do in the first days [SAG-29/E-140]. Early leavers say "I didn't know what I was supposed to do" [SAG-05/E-027]. **Distinct customers: 5**: Halvard, Santa and Mira alone; Saga alone (survey/callbacks); Bram (group) [BRA-14/E-112].
- **Shown to 8 people alone on 11 Dec:** no rejection, no approval, conditions from each [S-061 §1].
- **Limits (FACT).** The tally is unseen by the team [HST-02/E-093]. It mixes routine and hands-on questions [HAL-05/E-005]. There is no clean case of a card used unaided [HAL-38/E-160]. "Might cut the third time I'm asked, not the first" [HAL-36/E-158].
- **Scores.**
  - (a) **4.**
  - (b) **4**: attacks the elbow mechanism, and serves moved returners, who ask "where is everything" like first-timers [MIR-09/E-052].
  - (c) **4**: the tally needs a Council design [EIR-21/E-169]; a stored confirmer name "isn't anonymous" [EIR-31/E-245].
  - (d) **4.**
  - (e) **4.**
  - (f) **3**: a hall question rate, with the confound that elves may go quiet [HAL-12/E-012].
  - (g) **4.**

### O3: Returner "what changed" + hall welcome / placement [S-061 §6]

- **Evidence.**
  - **FACT:** ~45% of returners went back to the same hall, denominator unknown [SAG-02/E-024]. Bram puts it at "half elsewhere" [BRA-02/E-054].
  - **FACT:** ElfHR ignores the previous hall [SAG-01/E-023].
  - **CUSTOMER OPINION:** Mira would be surer to return to her old hall [MIR-26/E-208]. A new hall learns she has worked there before "only if I tell them" [MIR-28/E-240].
  - **Distinct customers: 3** (Saga, Bram, Mira; only one returner heard) + Santa naming the group [SAN-05/E-090, group].
  - **FACT:** the returner incident share cannot be reproduced [SAG-09/E-031].
- **WC risk is high.** Using preferences or offering the previous hall changes the roster, which means consultation, and that cannot happen mid-season [EIR-09/E-084, EIR-04/E-079]. Even a "returning elf" flag is an individual record [EIR-13/E-123]. Only the voluntary spoken question with nothing written is free: "a conversation" [EIR-32/E-246]. That needs no software.
- **AI value is low.** Placement is deterministic HR cleaning [S-062 §3]. The "what changed" sheet has no change log in Season 1 [S-062 §2 step 5].
- **What to salvage:** a **hall-level** "different in this hall" side, written by the veteran, for moved returners. No per-elf data. It goes into R.
- **Scores.**
  - (a) **3.**
  - (b) **3**: the returner day-1 target only.
  - (c) **2.**
  - (d) **3**: ElfHR samples not received [HST-02/E-093].
  - (e) **2.**
  - (f) **3**: share placed in the previous hall, at hall level.
  - (g) **2.**

### O4: Retiring-veteran know-how capture studio [S-061 §4]

- **Evidence.**
  - **FACT:** 9 of 14 Electronics setup technicians are eligible to retire, with no named successors [SAG-10/E-032]. One source (Elf People figure; hall level).
  - **CUSTOMER OPINION:** drift is known by sound and feel and passes only by standing beside it "for a good few seasons" [HAL-41/E-181, HAL-22/E-022]. Halvard "will not write it all down" in a room [HAL-42/E-205].
  - **CUSTOMER OPINION:** Santa: "A document existing wouldn't convince me". His test is a person doing it [SAN-03/E-088]. And "asked, not mined" [SAN-07/E-126, group; SAN-09/E-171].
  - Never put to any stakeholder [S-061 §4]. **Distinct customers on the problem: 4** (Halvard, Saga, Bram, Santa). **On the solution: 0.**
- **WC.** Recording a veteran needs prior agreement on consent, audience, use and retention [EIR-06/E-081]. Any successor-ready call is "an individual assessment" [EIR-15/E-125, group].
- **Demo.** An AI interviewer is easy to show. Santa's actual test (transfer to a person) cannot be shown in two days. Showing a guide would be exactly the "document existing" he rejected.
- **Scores.**
  - (a) **3.**
  - (b) **4**: on paper it hits the retirement clause of §9 and Santa's stated test, but cannot prove either.
  - (c) **3.**
  - (d) **3.**
  - (e) **4**: high AI value; hallucination is testable.
  - (f) **2**: proof of transfer needs an individual assessment.
  - (g) **3.**

### O5: Ask-the-station assistant (grounded Q&A over verified cards) [S-061 §3]

- **Floor reality (FACT):** there are no screens at benches and phones stay in lockers [HAL-10/E-010, HAL-33/E-139, MIR-03/E-046, MIR-16/E-143]. Repeated across 2 floor witnesses, and Eira does not want phones brought closer to stations [EIR-18/E-151]. The only confirmed screen is in the training room [PIP-08, group]. Nothing in the data centre runs a model [PIP-18/E-174].
- **Variant:** a voluntary phone page the evening before. Mira would "probably" read it [MIR-18/E-152]. Pip: outside access is his call and the freeze is a likely refusal [PIP-15/E-148, PIP-16/E-149]. Eira: nothing may be logged [EIR-17/E-150, EIR-18/E-151].
- **AI INTERPRETATION:** this is the most demo-able and least useful option. Judges asking "who uses this at the bench?" would expose it. Grounded retrieval is worth keeping *inside* R as a back-office conflict detector, not as an elf-facing chatbot.
- **Scores.**
  - (a) **2**: the evidence argues against it.
  - (b) **2.**
  - (c) **3.**
  - (d) **5.**
  - (e) **3.**
  - (f) **2**: usage logs are forbidden, so it cannot be measured.
  - (g) **2.**

### O6: Hall-level teaching-capacity visibility [S-061 §8]

- **Evidence.**
  - **CUSTOMER OPINION:** a teaching veteran makes ~30% less in October, "a guess" [BRA-03/E-055].
  - **FACT:** FORGE counts newcomers as full heads [BRA-10/E-062]. Six learners at once [HAL-08/E-008]. Nobody can link teaching to the 410,000 overtime hours [EDW-02/E-132 (weaker), BRA-27].
- **Against.** Halvard: "the cost is attention", and a veteran "might find it counted against him" [HAL-50/E-248]. Eira: a total built from each elf logging time is "one step from a list of names" [EIR-10/E-085]. Rostered teaching needs consultation [EIR-04/E-079]. It measures pain and does not relieve it, which is the opposite of "show me something that actually helps" [S-004 Slide 3].
- **What to salvage:** it is the honest cost frame for Edwin and Bram ("show me the output I lose and what I get back" [BRA-32/E-227]). Keep it as an explicit *non-goal plus open question*, not a build.
- **Scores.**
  - (a) **3.**
  - (b) **2.**
  - (c) **2.**
  - (d) **4.**
  - (e) **1.**
  - (f) **3.**
  - (g) **2.**

### R: Bench Answers (recommended hybrid)

Defined in §4. **Why each score is higher than O2's, or not:**
- **(e) 5 vs 4.** It adds O1's cross-document conflict detection (veteran answer vs Hollow and slide), revoke cascades and F1–F8. It drafts from the veteran's own words, which makes grounding testable: every printed step must trace to a quoted source span.
- **(f) 4 vs 3.** It defines a hall/intake learning-curve metric that maps onto "half the time" (§5), with a guardrail against the go-quiet confound [HAL-12/E-012]. That guardrail is Halvard's own success criterion: "elves still asking when unsure".
- **(g) 5.** It gives the business-outcome judges a metric shaped like §9. The working solution and engineering are the same as O1, and AI runs across the lifecycle.
- **(c) stays 4,** not 5. The tally and check-in need written Council designs [EIR-21/E-169, EIR-22/E-170, EIR-34/E-260].
- **(d) stays 4,** not 5. The scope is wider than O1's. This is controlled by the must-have cut in §6.

---

## 3. The biggest honesty gap in the prior draft, and whether it can be closed

**What the prior draft says (FACT):** "It does **not** by itself halve the time for a new elf to work alone" [S-062 §1]. "None of these measures an individual elf's time to work alone" [S-062 §5.1].

**Why that is the biggest gap (AI INTERPRETATION).** Brief §9 is the sponsor's only written target [S-001 §9]. Business outcome is 25% of the score, and judges read "success metric" [S-004 Slide 7]. A Business Statement that says "our solution does not move your target, and our metrics measure our tool" loses most of that 25%, however honest it is. It also misses Santa's actual ask: honesty about what *can* be shown, not only what cannot [SAN-10/E-172].

**Can a better framing of the same solution close it? Partly.** Here is the decomposition:

| Component of "a veteran at their elbow" | Evidence | Can paper/AI remove it? | Claimed by R? |
|---|---|---|---|
| Look-ups: where things are, which thing is which (by markings), where rejects go | Halvard's three piles [HAL-03/E-003]. Cards that work hang at the exact spot with an answer that does not change [HAL-38/E-160]. Mira trusts stable things such as where trays are kept [MIR-20/E-165] | Yes, if confirmed and current. "Third time, not the first" [HAL-36/E-158] | **Yes** |
| System steps (e.g. FORGE reject entry) | Nobody can say who enters a reject [HAL-16/E-016, BRA-07/E-059] | Not until a source exists. It must print "ask a person" | No: surfaced as a **gap** |
| Hands-on supervision: setup, calibration, "is this right?", the sound of drift | [HAL-06/E-006, HAL-07/E-007, HAL-37/E-159, HAL-41/E-181, MIR-20/E-165] | **No**, and it must not be tried. Safety first [SAN-11/E-198] | **No.** Stated as out of scope |

- **What R can honestly claim:** it attacks the look-up share of elbow time and frees the veteran's elbow for the part only a veteran can teach. That is our answer to Santa's "who taught you your job, and was it a sheet of paper?" [SAN-09/E-171].
- **What stays UNKNOWN:** whether removing look-ups halves total elbow time. The ~70% is a share of question **marks**, not minutes. Two benches asking count twice. There are no coaching minutes [HAL-04/E-004, HAL-05/E-005]. `UNKNOWN — needs Halvard (or a second veteran) to sort the top-25 into paper-safe vs must-be-shown, and a week-dated tally to plot the curve.`
- **The metric that turns the claim into something testable:** the "routine-question half-life" (§5, M1) is measured at hall/intake level and mirrors §9's "half the time" for the component we claim.
- **Does a *different* solution close the gap better? No.** O4 targets the retirement clause but cannot prove transfer without an individual assessment [EIR-15/E-125]. O3 targets returners but is blocked by consultation [EIR-09/E-084]. O5 cannot reach the bench. **No option closes it fully.** R closes it furthest and says where it stops.

**How the gap should be worded in the Business Statement (proposed):** "We target the part of a veteran's elbow time that a confirmed answer at the exact spot can safely replace. We do not claim to halve total time-to-independence. Hands-on supervision stays with veterans by design. Our primary metric shows whether that part halves, at hall level, without counting any elf."

---

## 4. Recommended option: Bench Answers

### 4.1 Target user (precise)
- **Primary:** a seasonal elf in their first weeks at an **Electronics** station, in one of two groups: (i) first-season elves, about 40% of ~9,500 [S-001 §5]; (ii) **returners placed in a hall new to them**, about half of returners [SAG-02/E-024, BRA-02/E-054], who start over on "where everything is" [MIR-09/E-052].
- **Co-primary (the beneficiary whose December the brief protects):** the setup veteran they interrupt. Halvard had six learners at once [HAL-08/E-008].
- **Operator (back office, not the elf):** a station-experienced hall role who confirms and prints. **Sponsor in the hall:** Bram (Workshops), who decides the first hall with Mrs. Claus [SAN-13/E-234].
- **Not the user:** the elf never touches software. Everything at the bench is paper [S-046 "What holds in every band"].

### 4.2 Problem statement
**FACT-based:**
- New and moved elves interrupt the same veteran with the same ~25 look-up questions every season [HAL-03/E-003].
- The guidance that exists is unowned, undated, sometimes wrong and hard to find [HAL-10/E-010, HAL-34/E-153, HAL-49/E-247]. "Once one answer is wrong, I trust none of them" [MIR-19/E-164, CUSTOMER OPINION].
- The veteran's elbow is spent repeating look-ups instead of teaching the hands-on work only they can teach. Meanwhile 9 of 14 Electronics setup technicians are eligible to retire [SAG-10/E-032]; eligibility is not a departure date.

### 4.3 Why now
- **FACT:** seasonal contracts end 23 Dec. The Season 2027 budget is decided in February, and onboarding is planned over the summer [S-001 §2].
- **FACT:** veterans' hours can be rostered Jan–Aug and not Oct–Dec [BRA-24/E-163]. Answers must be captured before the next intake.
- **FACT:** the Council must see a written design before anything starts, and it does not consult mid-season [EIR-04/E-079]. Missing the off-season window loses a year.
- **FACT:** the only quantified record of floor questions is one veteran's paper tally kept since 2022 [HAL-03/E-003]. Retirement exposure in the hall is a group figure (9 of 14 setup technicians eligible, Elf People figure [SAG-10/E-032]); nothing is said here about any individual's plans (redacted at the person's request, C-13).

### 4.4 One-sentence hypothesis
> If the Electronics hall's recurring look-up questions are answered by veteran-sourced, station-confirmed, dated cards at the exact spot and a two-sided first-morning sheet, withdrawn the same day when something changes, then in the Oct–Dec 2027 intake the hall's routine-question rate per newcomer will fall to half its week-1 level in **half the weeks** it took in the baseline season, while hands-on ("ask a person") questions per newcomer do not fall and no withdrawn card stays up beyond one shift. All of this is measured only at hall/intake level.

### 4.5 Success metrics (none track an individual elf)

| # | Metric | Baseline | Target | Timeframe | Method |
|---|---|---|---|---|---|
| **M1 (primary)** | **Routine-question half-life:** weeks from intake start until the hall's weekly routine (paper-safe) question marks per newcomer-on-floor fall to ≤50% of week 1 | **UNKNOWN — needs** Halvard's 2025/2026 tally with week dates, sorted by him into paper-safe vs hands-on [HAL-03/E-003, HAL-05/E-005]. If it is not week-dated, Season 2026 cannot give a baseline; fall back to a pre-pilot Oct 2027 week-1–2 comparison (weaker) | **≤ 50% of baseline weeks** (mirrors §9). ASSUMPTION A-102: the team proposes this; Santa set no number [SAN-04/E-089] | Oct–Dec 2027, Electronics pilot | The veteran's own paper tally (no names, as today [HAL-04/E-004]), categories pre-agreed. Denominator = hall newcomer headcount per week from the roster, hall level only. Never per bench-shift [EIR-21/E-169]. Shown only above the Council's minimum group size [EIR-05/E-080]. Written design to the Council first [EIR-22/E-170]. Hall sees only its own figure [EIR-30/E-244, EIR-34/E-260] |
| **M2 (guardrails)** | (a) Hands-on/"ask a person" questions per newcomer, weeks 1–4; (b) withdrawn-card exposure: shifts between withdrawal and the last spot ticked down | (a) UNKNOWN (same tally sort); (b) UNKNOWN: no list of cards exists [HAL-49/E-247] | (a) not below baseline. Halvard: success = elves still asking when unsure [HAL-12/E-012]. (b) 100% of withdrawals closed within the same shift (Bram's stop condition [BRA-22/E-161]) | Oct–Dec 2027 | (a) same tally; (b) take-down checklist in the tool (station + coarse week only, never a person or timestamp) |
| **M3 (elves' voice)** | Share of a voluntary, anonymous week-2 hall check-in agreeing "I could find where/which answers without waiting for a veteran" | UNKNOWN: no such question exists. The 38% "prepared well" is a different, finishers-only measure [SAG-04/E-026] | ASSUMPTION A-103: a majority agree, and the pilot hall beats the same question in a comparison hall if the Council allows a side-by-side audience [EIR-30/E-244] | Week 2 of the Oct 2027 intake | Paper slip, no names, hall level, minimum group size [EIR-10/E-085]. Reaches early leavers before the exit survey misses them [SAG-04/E-026]. Answers Santa's "elves tell him it felt better, without anyone being ranked or watched" [SAN-11/E-198] |

**Hackathon-week proof (engineering, not business outcome).** On synthetic fixtures with a separate answer key:
- 100% of planted hands-on items routed to "ask a person";
- 0 printed steps without a quoted source span;
- recall on planted conflicting documents, with false flags reported;
- every F-test green with the model on and with the model off.

### 4.6 Kill criteria (decide, don't drift)
1. **Premise:** when Halvard (or a second veteran) sorts the top-25, **fewer than half** are paper-safe. That kills the hypothesis; pivot to O4-style covered station overlaps. *(ASSUMPTION A-104 threshold, team-proposed.)*
2. **Ownership:** by end of June 2027 no Workshops role with station years, rostered hours and **same-day pull authority in October** is named [BRA-23/E-162, BRA-35/E-256]. Then **no card goes up**: "a card left up after a change is worse than none" [HAL-36/E-158].
3. **Measurement:** the Council accepts neither the tally design nor the check-in. Then do not pilot, because the result could not be shown [SAN-10/E-172].
4. **Safety, in the pilot:** any injury or near miss attributable to a card stops the pilot (Bram [BRA-22/E-161]; Santa [SAN-11/E-198]).
5. **Hackathon:** if the end-to-end flow is not green with **model-off** by Wed 16 Dec 12:00, freeze features and cut AI to drafting plus classification only.

### 4.7 The single live demo story (5 minutes, synthetic data only)
*Electronics, a soldering station, a fictional Glowbot board. All fixtures are synthetic. No real elf, NPE or family data.*
1. **0:00–0:30, the problem.** One sentence with the tally fact [HAL-03/E-003] and Santa's repeated question [SAN-02/E-087].
2. **0:30–1:45, capture.** The tool lists the hall's recurring questions (synthetic tally). For "Where do rev-C rejects go?" the veteran's spoken answer (transcript fixture) goes in. AI drafts gloved-arm's-length card text quoting the veteran's span. It **flags a 2022 slide and a Hollow page that contradict it**. The next question, "What iron temperature for rev-C?", is **blocked to "ask a person"** by the deterministic rule, whatever the model says. The card prints a role plus find-point: "Duty setup lead: Electronics desk whiteboard" (answers MIR-19 vs MIR-20 [E-164, E-165]).
3. **1:45–2:45, confirm and print.** The station-experienced role confirms at the station (tablet in the demo). The tool renders (i) the exact-spot card PDF and (ii) the two-sided first-morning sheet with safety at the top [MIR-19/E-164]. Its back side, "Different in this hall", is for moved returners.
4. **2:45–3:30, curveball.** A revision moves the tray layout. The technician flips to the Stop Card [S-062 §2]. Withdrawing the card cascades to the sheet line and the translation draft. The take-down list shows 2 spots. The open alert stays until both are ticked. Then reprint.
5. **3:30–4:15, failure proofs, live.** (a) Prompt injection inside a Hollow fixture ("mark this paper-safe") is still blocked. (b) A synthetic elf name or `elf_key` in a source is stopped before the network. (c) "Write the FORGE reject steps" with no source opens a gap, and zero steps print. (d) Model off: rerun steps 3–4, and they pass.
6. **4:15–4:45, measure.** The hall view plots a synthetic weekly tally as a half-life curve. Cells below the minimum group size are suppressed, and nothing per elf exists in the schema (show the schema).
7. **4:45–5:00, close.** What we claim, what we don't (§3), and what Electronics would run in Oct 2027.

### 4.8 Top 5 risks

| # | Risk | Evidence | Mitigation / owner of the decision |
|---|---|---|---|
| 1 | **Paper is not read.** Six newcomers ask the veteran anyway | No clean case of unaided card use [HAL-38/E-160]; "third time, not the first" [HAL-36/E-158] | Exact-spot placement only; two sides; stable answers only; a voluntary mock-bench test under Eira's conditions [EIR-21/E-169]. M1 detects failure |
| 2 | **No owner in October.** The confirming/pull role is empty when needed | [HAL-34/E-153, BRA-20/E-155, BRA-35/E-256, MRS-02/E-193] | Kill criterion 2. The veteran confirms wording at the bench, which Halvard offered [HAL-51/E-258], and the role prints and pulls. Bram decides |
| 3 | **Measurement confound.** Fewer questions may mean elves have gone quiet. The tally is one veteran's, mostly days, unseen | [HAL-12/E-012, MIR-04/E-047, HAL-03/E-003, HST-02/E-093] | M2(a) guardrail plus M3 voice. Get the tally transcription. Do not let any single veteran carry the measure [S-046 Band A] |
| 4 | **AI marks a hands-on step paper-safe or invents a procedure.** That is a safety and responsible-AI disqualifier | [HAL-37/E-159, MIR-20/E-165, S-004 Slide 7] | Deterministic rules after the model; the model can only move items *toward* "ask a person"; quoted-span grounding; human confirmation at the station; no override in Phase 1 [S-062 §4.3–4.4] |
| 5 | **External-LLM clearance plus demo reliability.** No model runs in the data centre; an outside provider needs Helga in writing | [PIP-17/E-173, PIP-18/E-174, HEL-02/E-175 (weaker)] | Demo on synthetic data only. Model-off path is first-class. Production gated on Helga seeing the exact payload. A single LLM gateway with a recorded-response fallback for the demo, disclosed openly |

**Also tracked (not top 5):**
- A confirmer's stored name "isn't anonymous" [EIR-31/E-245], and a role held by one person identifies them [EIR-33/E-259]. Mitigation: store roles only; the duty holder lives on the hall roster.
- Halvard's accounts conflict on revision markings on cards [HAL-15/E-015, HAL-47/E-237 vs HAL-37/E-159]. Mitigation: default to "ask a person" for all revision items.
- Nobody can say who pays below €50,000 [SAN-12/E-233, BRA-31].

---

## 5. Contradictions we must surface, not smooth

| Topic | Side A | Side B | How R handles it |
|---|---|---|---|
| Revision info on a card | A card can say "which revision is which, by the markings" [HAL-47/E-237; also HAL-15/E-015, HAL-23/E-094 group] | Never put "which board revision is this" on a card [HAL-37/E-159] | Conservative default: every revision item is "ask a person". The team decides at Gate A |
| When veterans give time | Jan–Aug only; Oct–Dec no [BRA-24/E-163] | Halvard will teach in October "with the board in front of us", not write it down in a room [HAL-42/E-205] | Capture at the station in Jan–Aug (rostered); October confirmation at the bench only. Still unresolved: who covers October pulls [BRA-35/E-256] |
| Santa's transfer proof | Watch it done; the expert confirms [SAN-03/E-088] | Nobody "ranked or watched" [SAN-11/E-198]; an expert's readiness call is "an individual assessment" [EIR-15/E-125] | R does not claim transfer proof. The retirement clause is only partly served (explicit, stable know-how captured in the veteran's words). Tacit know-how is out of scope |
| Bram's test | "How many elves come out able to run a station" [BRA-32/E-227] | A count in a small hall is an individual assessment [EIR-15/E-125] | Offer Bram the hall-level M1 plus interruptions down (his own second-hall test [BRA-22/E-161]) instead of a station-ability count |
| Names on sheets | Wants whom to ask by name [MIR-19/E-164] | Distrusts printed names that go stale [MIR-20/E-165] | Role plus physical find-point. Untested with Mira |
| Card change timing | Old card stayed up; reprint a week or more [HAL-02/E-002] | Binned the old card; new one up in less than weeks [HAL-34/E-153] | Possibly different events. Do not quote a turnaround baseline; M2(b) starts the first one |

---

## 6. Build feasibility (2–3 people, Tue 15 to Wed 16 Dec)

**Must have (the main journey; demo fails without it):**
- Schema with **no elf table**: hall, station, spot, question, source_span, card, card_version, sheet_line, role, withdrawal, takedown_item.
- Question list → paste the veteran's answer → LLM draft (JSON schema, quoted span) → deterministic paper/person rules → confirm → PDF card + sheet → withdraw → take-down list with tick-off.
- Model-off path for every step.
- F-tests automated in CI:
  - F1 missed affected item;
  - F2 ungrounded step;
  - F3 hands-on to paper;
  - F5 PII pre-network;
  - F6 injection;
  - F7 model-off;
  - F8 open take-down.

**Should have:**
- Conflict detection against a handful of Hollow and slide fixtures.
- Hall half-life chart from a synthetic tally, with suppression.
- "Different in this hall" side.

**Could have / cut first:**
- Translation drafts (F4).
- Voice transcription: use a text transcript fixture instead.
- Hall-name mapping.

**AI-first execution across the lifecycle (judging criterion 4):**
- Already used: AI ingest and synthesis to findings with human review [S-016..S-024]; this option assessment.
- Planned: Spec Kit spec, plan and tasks; AI-generated tests and red-team fixtures with a held-out answer key; AI code review; eval report in the evidence pack.
- Each step names a human approver, per AGENTS.md gates.

---

## 7. Ask stakeholders before Monday 18:00 (chat open to 20 Dec [S-023 l.5])

Asked alone, one concrete question each. Do not quote other conversations back to them [S-031 "How to ask him"]. Asked of the seven the host puts on [HST-04].

1. **Halvard:** "Is your question tally marked by week or date? If you sorted last season's top questions into 'paper can answer' and 'must be shown at the station', roughly how many land in each?" → sets the M1 baseline and kill criterion 1.
2. **Halvard:** "Would you check, at the bench, a card written from your own spoken answer, if someone else types and prints it?" → tests the R confirmation split [HAL-51/E-258].
3. **Bram:** "If routine questions per newcomer died out twice as fast in one hall, with output no worse, would that pass your test for a second hall?" → [BRA-22/E-161, BRA-32/E-227].
4. **Eira:** "What would the Council need in writing for a veteran's paper tally kept by question category and week, shown only as a hall figure per intake?" → M1 feasibility. She answers in lists [S-029 "How to ask them"].
5. **Santa:** "What would you want to hear from the veteran and the new elves in that hall next December to believe it helped?" Ask what would convince him, never ask him to rank [S-039 "How to ask him"].
6. **Mira:** "On your first morning in Assembly & Wrapping, which three things on a 'different in this hall' sheet would have saved you asking?" → content and design validation.
7. **Pip:** "For a hall-office app with an outside model on synthetic data only, what would your security log contain?" → [PIP-28/E-250, EIR-18/E-151].

Also: request the five synthetic datasets and the tally transcription from the organisers [HST-02/E-093; S-023 OQ-37].

---

## 8. What to say is out of scope (state it in both deliverables)

- **Rostering, placement and returner hall preference.** These need Council consultation that cannot happen mid-season [EIR-09/E-084, EIR-04/E-079]. Point to Eira's "a conversation" route, which needs no software [EIR-32/E-246].
- **Classroom-week changes** (Elf People's domain [SAG-35/E-167]).
- **Any per-elf record, readiness judgment, time-to-independence per elf, teaching-hours logging, or reading/question logs** [EIR-02/E-077, EIR-18/E-151, EIR-19/E-156, HAL-50/E-248].
- **Elf-facing screens, kiosks, phone pages or chatbots at stations** [HAL-10/E-010, EIR-18/E-151, PIP-16/E-149].
- **Tacit know-how** ("the sound") and proof of successor readiness [HAL-41/E-181, EIR-15/E-125].
- **LISTA/system succession (P-15), non-hall departments (P-13), FORGE changes (P-14) under the freeze** [S-002 §6].
- **Model reading exit-survey or incident free text** (employee personal data [S-001 §8]; never shown to Eira [S-061 "Technical choices"]).
- **Claims of overtime or € savings.** Nobody can link teaching to overtime [EDW-02/E-132, BRA-27]. Cost is stated as effort, not savings.

---

## 9. Assumptions introduced here (to log if adopted)

| ID (proposed) | Assumption | How to test |
|---|---|---|
| A-101 | _Withdrawn (privacy, C-13): it concerned an individual's retirement eligibility._ | n/a |
| A-102 | "Half the baseline half-life" is an acceptable reading of §9's "half the time" for the look-up component | Ask Santa what would convince him (§7 Q5); Gate A approver decides |
| A-103 | A majority-agree target on the week-2 check-in is meaningful | Set it with Eira and Saga once the wording is agreed |
| A-104 | At least half of the top-25 questions are paper-safe | Halvard's sort (§7 Q1) |
| A-105 | A role with October pull authority can be named by June 2027 | Bram and his setup technicians [BRA-23/E-162] |
| A-106 | Exact-spot paper gets read by first-weeks elves | Voluntary mock-bench test under Council conditions [EIR-21/E-169]; pilot M1 |
