Written by AI agents (three evaluators: Claude Opus, GPT-6.3 Astra, Gemini Neon; synthesis: GPT-6.2 Sol) on 13 December 2026 for Oleg Kuts. Not reviewed by the team. Not a decision. Historical snapshot: scores, gate ratings and stakeholder cells rate the pre-revision drafts as of commit `51bdf08` (drafts unchanged since `7aa68f7`); all three drafts were later revised in commit `5a2877b`, and A's 3.92 is not a rating of the current versions.

# Gate 1 option scoring · 13 December 2026

## Bottom line

- On the pre-revision drafts as of commit `51bdf08` (unchanged since `7aa68f7`), A has the highest mean (3.92/5). GPT ranks B > A > C. Claude ties A and C on points and puts A first on safeguards and readiness. Gemini ranks A > C > B. All three drafts were revised in commit `5a2877b`; A's 3.92 is historical and does not rate the current versions.
- B has the widest spread (1.25 points). GPT scores the narrow tabletop journey as the build. Claude and Gemini score a draft whose demo anchor is still open and whose software must earn its place.
- All three give A a G2 pass for its proposed design and B and C a risk. All three find the scored B's and C's headline self-assessment question conflicts with Eira's stated position (`EIR-35`). In commit `5a2877b`, B (§5) and C (§5.1) replaced it with a voluntary hall-condition check-in (*"Was experienced help available when needed?"*), so the "Breaks" rating applies to the scored versions; that does not mean B and C now pass — Eira spoke for herself, the Council has approved nothing, and her identification conditions (`EIR-42`–`EIR-48`) still apply to B, C and A's check-in alike. A still needs to demonstrate its log safeguards (`EIR-39`).
- All three hybrids keep human-checked paper, withdrawal and a model-off path. They differ on whether to build the trainer walk or the change-impact workflow, and how much AI to demonstrate.
- The biggest swing evidence is the tally sorted with Halvard, B's equal-time and manual-template comparisons, a cross-shift correction drill with plausible October cover, and a timed model run on the demo setup. No draft establishes a hall baseline for safe independence (brief §9, `P-11`).

## Scores

[A · Bench Guide v3](gate-1-bench-guide-zero-runtime-ai.md) · [B · Station Coach](gate-1-station-coach.md) · [C · Station Knowledge & Change Control](gate-1-decision-proposal.md)

Each cell gives **GPT / Claude / Gemini → mean (spread)**. Spread is max minus min. Each criterion carries 25%. Totals use unrounded values. Gates do not alter the arithmetic.

| Criterion | A | B | C |
| --- | --- | --- | --- |
| Business outcome | 4 / 3 / 4 → 3.67 (1) | 4 / 3 / 3 → 3.33 (1) | 3 / 4 / 3 → 3.33 (1) |
| Working solution | 3 / 4 / 4 → 3.67 (1) | 5 / 3 / 3 → 3.67 (2) | 3 / 3 / 4 → 3.33 (1) |
| Engineering quality | 4 / 4 / 4 → 4.00 (0) | 4 / 3 / 3 → 3.33 (1) | 3 / 4 / 4 → 3.67 (1) |
| AI-first execution | 5 / 4 / 4 → 4.33 (1) | 4 / 3 / 3 → 3.33 (1) | 3 / 4 / 4 → 3.67 (1) |
| **Weighted total / 5** | **4.00 / 3.75 / 4.00 → 3.92 (0.25)** | **4.25 / 3.00 / 3.00 → 3.42 (1.25)** | **3.00 / 3.75 / 3.75 → 3.50 (0.75)** |

## Gates and stakeholder conditions

G = GPT, Cℓ = Claude, N = Gemini. **Split** marks a difference in rating or qualification. Gate ratings forecast the slice. Stakeholder ratings assess fit to stated conditions and carry no sign-off.

| Gate | A | B | C |
| --- | --- | --- | --- |
| G1 · Main journey | **Split.** G risk: missing-spare logic is unbuilt (§5, `HAL-57`). Cℓ/N pass: deterministic path and existing schema, with N counting the planned patches. | **Split.** G pass: tabletop path and manual withdrawal (§4). Cℓ/N risk: story and software role open (§7). | **Split.** G/Cℓ risk: physical reconciliation and demo scope (§§2, 5.2, `HAL-57`). N pass: eight-table design and Model-Off. |
| G2 · Security, privacy and responsible AI | Pass. G/Cℓ/N credit the synthetic local slice and human review. IT logs, the internal data review and Eira's check-in identification conditions remain open (`EIR-39`, `EIR-42`–`EIR-48`, `PIP-32`). | Risk. All flag the competence question and underspecified IT controls (`EIR-35`, `PIP-32`, `PIP-33`). *Post-scoring (`5a2877b`):* B §5 replaced the self-assessment with the hall-condition check-in; this does not mean B now passes — Eira spoke for herself, the Council has approved nothing, and `EIR-42`–`EIR-48` still apply. | Risk. All flag the question, identifiable records or clearance for model use (`EIR-35`, `EIR-39`, `PIP-31`, `PIP-32`). *Post-scoring (`5a2877b`):* C §5.1 replaced the self-assessment with the hall-condition check-in; this does not mean C now passes — Eira spoke for herself, the Council has approved nothing, and `EIR-42`–`EIR-48` still apply. |
| G3 · AI failures | Pass. Existing engineering tests and planned prep cases (§6). | **Split.** G/Cℓ pass on designed conflict, citation, injection and manual-recovery tests (§4). N risk because no tests are built and sensitive-input/egress coverage is missing (`PIP-31`, `EIR-36`). | Pass on design. F1–F8 cover missed matches, invention, injection, blocked payloads and outage (§4.4). |

The rubric uses five as a suppression floor. Eira leaves the production threshold to the Council on a written design. Guard against inference across releases too (`EIR-05`, `EIR-07`, `EIR-34`). Use a non-core host (`PIP-18`). Pip requested Helga's written view even for internal card text and roles (`PIP-32`). Keep NPE data in the data centre pending written clearance for any proposed transfer. Pip's two readings differ, and Helga's response about seeing the exact payload has weaker interview standing (company §6, `PIP-31`, `PIP-35`, `HEL-02`, `HST-04`).

| Stakeholder | A | B | C |
| --- | --- | --- | --- |
| Santa | **Split.** G meets on withdrawal, replication and continuity plans (`SAN-16`, `SAN-17`, `SAN-18`). Cℓ/N add risk: no demonstrated skill transfer (Cℓ, `SAN-03`), one-hall schema and no Year 2 decider (N, `SAN-16`, `SAN-19`). | **Split.** G meets on supervision (`SAN-11`). Cℓ meets with replication and cost risk (`SAN-16`, `SAN-15`, which addresses larger spend). N rates risk on replication, withdrawal and continuity (`SAN-16`–`SAN-19`). | **Split.** G risk on whole-year cost and succession (`SAN-18`). N adds replication and proportional withdrawal (`SAN-16`, `SAN-17`, `SAN-19`). Cℓ credits safety and zero elf records, flags Year 2 (`SAN-09`, `SAN-11`, `SAN-17`, `SAN-19`). |
| Saga Mistel | **Split.** G/N meet on reader gating (`SAG-36`). Cℓ adds risk on paid time and neutral collection (`SAG-35`, `SAG-52`). | **Split.** G/N risk on delivery, language or collection coverage (`SAG-35`, `SAG-36`, `SAG-52`). Cℓ credits explicit translation deferral and flags facilitator time (`SAG-35`). | **Split.** G risk on sheet delivery and paid time (`SAG-35`). Cℓ/N credit late starters and flag the untested slide-list handoff (Cℓ, `SAG-18`, group) or collection (N, `SAG-52`). |
| Bram Tinselwood | **Split.** G risk: K4 narrows his stop rule (`BRA-22`). Cℓ/N credit no extra peak release, with October cover (Cℓ, `BRA-35`) or hall-wide lock (N, A §5, `BRA-38`) still at risk. | **Split.** G meets on no extra release and an off-floor fallback (`BRA-24`, `BRA-35`). Cℓ/N risk on facilitator time or slip collection (`BRA-35`, `BRA-37`), plus presumed Workshops ownership (N, `BRA-20`). | Risk. All cite uncovered October duties (`BRA-35`). Cℓ/N also flag lead collection, N the presumed owner (`BRA-37`, `BRA-20`). |
| Halvard Pine | **Split.** G/N meet on peer notes, visible stop and verbal alert (`HAL-54`, `HAL-55`, `HAL-57`). Cℓ credits these and flags release wording that can delay the corrected card (`HAL-57`). | **Split.** G/Cℓ risk on the fixed walk and numbered slip. N calls the slip a break against Halvard's busy-shift reaction (`HAL-53`, `HAL-57`). | **Split.** G/N risk on spares and nights (`HAL-57`). Cℓ credits the Stop Card and in-person revision help, with handoff risk (`HAL-51`, `HAL-37`, `HAL-57`). |
| Mira Tallow | Meets on practical orientation and translated tea-break checkboxes (`MIR-32`, `MIR-33`, one returner reacting to descriptions). | Risk. All flag ambiguous wording or weak new-hall access (`MIR-32`, `MIR-33`). | **Split.** G/N risk on English-only guidance and orientation or slips (`MIR-32`, `MIR-33`, `MIR-21`). Cℓ credits the short practical guidance and limits on hands-on advice, with language and slip risk (`MIR-19`, `MIR-20`, `MIR-21`, `MIR-33`). |
| Pip Kettleby | **Split.** G meets on isolation and written prerequisites (`PIP-18`, `PIP-32`). Cℓ flags host funding. N flags the live duty-holder and incomplete account of egress (`PIP-18`, `PIP-30`, `PIP-35`). | **Split.** G/N risk on internal review and logins. Cℓ credits external calls off by default, with the same internal review and login risks (B §6, `PIP-32`, `PIP-33`). | **Split.** G/N risk on internal review, logins or egress (`PIP-31`–`PIP-33`, `PIP-35`). Cℓ credits the proposed split and duty-holder, with review, login and model-host risks (`PIP-29`, `PIP-30`, `PIP-32`, `PIP-33`, `PIP-18`). |
| Eira Lund | **Split.** G risk on untested separation. Cℓ meets with log risk. N meets on the safeguards and universal offer as designed (`EIR-35`, `EIR-39`, `EIR-40`). *Note:* Eira spoke for herself, the Council has approved nothing, and `EIR-42`–`EIR-48` also apply to A's check-in. | Breaks (scored version). All map the headline self-assessment to her earlier objection (`EIR-35`). *Post-scoring (`5a2877b`):* B §5 replaced it with the hall-condition check-in; this does not mean B now passes — Eira spoke for herself, the Council has approved nothing, and `EIR-42`–`EIR-48` still apply. | Breaks (scored version). Same self-assessment. Role and time records add inference risk (`EIR-35`, `EIR-33`, `EIR-39`). *Post-scoring (`5a2877b`):* C §5.1 replaced it with the hall-condition check-in; this does not mean C now passes — Eira spoke for herself, the Council has approved nothing, and `EIR-42`–`EIR-48` still apply. |

`HAL-57` and `EIR-35` are reactions to earlier descriptions, not trials of B or C. C's blanket claim about old cards leans on conflicting accounts (`HAL-02`, `HAL-34`, `HAL-35`; see `P-06`). The reported near miss is once, alone and unlogged (`HAL-11`). C's optional marking lookup also rests on conflicting evidence (`P-05`). All three default to human revision help. The withdrawn roster and blame claims and the unaccepted lead-rated milestone carry no score (`P-04`, `P-06`, `P-11`).

## Why B ranks first for GPT and last for Claude and Gemini

- **GPT** takes §4's learner-first demo as the build commitment. Three engineers split the office app, paper walk and tests. A second lookup and a correct escalation give the software a testable outcome. The manual comparator is an advantage, and the pilot metric is a fixable G2 risk.
- **Claude** treats §7's unresolved choice as a delivery risk. If ordinary teaching or a manual template wins, the app may be incidental. Halvard's walk is his own and varies, and he doubts paper saves the first explanation (`HAL-32`, `HAL-53`, `HAL-36`).
- **Gemini** also treats the anchor as open and discounts unbuilt tests, missing sensitive-input checks and the numbered handoff. The learner journey has merit, with governance and physical handoff still unresolved (`EIR-35`, `EIR-39`, `HAL-57`).

Run the proposed equal-time spoken-versus-guided walk and the separate app-versus-blank-template comparison. Count correct lookups and mandatory escalations in the first, then preparation and review effort, unresolved contradictions and physical withdrawal in the second. Rehearse both in the five-minute story with model-off recovery. Halvard's tally sort sets how much useful demand either approach could address.

## Hybrid D proposals

| Evaluator | Proposed scope |
| --- | --- |
| GPT | B's walk and both comparisons, A's local prep and verbal handoff, C's F1 answer key and F7 outage rehearsal. One rack, two spots, one change. Defer translation generation and the spare exception. |
| Claude | A's deterministic core, safeguards and CI with C's elf-first demo and one office-time matching task benchmarked against keywords. Keep Model-Off and B's manual comparator. Defer translation and drafting. Track verified-edition coverage alongside a hall-condition pulse. |
| Gemini | C's multi-hall core and demo with A's guarded prep, universal orientation, spare handling and CI. Add C's F1–F8 suite, B's short walk and comparator, and a deputy and vacancy rule. Retain a broader offline task set and consider a synthetic-only API fallback. |

The common core is verified paper at the station, experienced help for hands-on work, visible withdrawal, a manual comparator and a model-off path. Open differences include single- versus multi-hall schema, one AI task versus several, scope for the spare exception, and whether verified-edition coverage or walk performance leads the demonstration. Claude's rough estimate and Gemini's preference for D are outside the common scored comparison.

## Curveball and pre-mortem

| Draft | Curveball resilience | How Thursday could go wrong |
| --- | --- | --- |
| A | Strong model-off fallback. New copy rules can touch schema, allowlist and tests. | Missing spare or local inference stalls the demo, and governance consumes the time needed to show what the learner gains. |
| B | Templates and adapter are easy to change. Software adds less leverage if the walk carries the result. | Manual template ties, or the demo leaves the app's contribution unclear. Check-in and slip objections surface in Q&A. |
| C | Model-Off and modular registry help. A new dependency touches matching, sheets and withdrawal. | Scope crowds out the physical closeout, an off-station reference is missed, or G2 objections undermine the pilot. |

## Outside research

These are external analogues. They provide no NPE effect sizes or findings.

- **Onboarding.** A meta-analysis of 83 field and quasi-experiments found higher retention odds (OR 1.46). A low-certainty systematic review, mainly of nurses, favours structured on-the-job training. Gemini's historical TWI study concerns a firm-level training programme and productivity. Claude found no controlled estimate for Job Instruction alone. None estimates three-week seasonal retention. [Retention meta-analysis](https://pubmed.ncbi.nlm.nih.gov/38376909/), [onboarding review](https://doi.org/10.1371/journal.pone.0281823), [TWI study](https://doi.org/10.1086/719277)
- **Job aids and tacit knowledge.** ISO guidance supports point-of-use availability and change control. Specific ownership and recall practices are design choices, and adoption benefits remain unquantified here. Two aerospace inspection cases elicited cues through task analysis. Nuclear-sector guidance supplies methods for capture and review, with no seasonal effect estimate. [ISO guidance](https://www.iso.org/files/live/sites/isoorg/files/standards/docs/en/iso_9001_2015_guidance_documented_information.pdf), [inspection cases](https://doi.org/10.1016/j.apergo.2018.07.016), [IAEA guidance](https://www-pub.iaea.org/MTCD/Publications/PDF/17-35661_PUB1734_web.pdf)
- **AI.** The published rollout found 15% more issues resolved hourly across 5,172 support agents. The earlier working-paper estimate was 14%. Text support transfers poorly to physical safety. GPT also found a small controlled rail troubleshooting study. Gemini extrapolates trust loss from forecasting experiments. Claude cites qualitative evidence for context-dependent trust. No note establishes a universal one-error threshold or a shop-floor safety benefit. [Published rollout](https://doi.org/10.1093/qje/qjae044), [working paper](https://www.nber.org/papers/w31161), [rail study](https://doi.org/10.1080/00207543.2025.2527368), [forecasting experiments](https://pubmed.ncbi.nlm.nih.gov/25401381/), [qualitative study](https://arxiv.org/pdf/2512.09088)
- **Anonymity.** GPT cites public-sector examples of 10 answers per question and suppression of counts 1–4 plus inferable cells. Claude cites vendor defaults of about 5, or 7–10 for sensitive results. Gemini asserts a German 5/10 convention without a direct source for it. German co-determination and EU identifiability rules give legal context without setting a universal cell size. [UK survey notice](https://www.gov.uk/government/publications/people-survey-privacy-information-notice/privacy-notice-civil-service-people-survey), [ACT policy](https://www.act.gov.au/__data/assets/pdf_file/0009/2423709/Statistical-Disclosure-Control-Policy-and-Procedure.pdf#page=9), [vendor guidance](https://www.culturemonkey.io/employee-engagement/anonymity-thresholds-in-employee-surveys/), [German statute](https://www.gesetze-im-internet.de/betrvg/__87.html), [GDPR](https://eur-lex.europa.eu/eli/reg/2016/679/oj)
- **Language.** Regulator guidance pairs accessible material with demonstration and checks for understanding. A small farmworker study found wide variation in pictogram comprehension. These support testing comprehension locally. They give no estimate for bilingual aids at seasonal assembly benches. [WorkSafe Victoria code](https://content-v2.api.worksafe.vic.gov.au/sites/default/files/2022-07/ISBN-Compliance-code-communicating-OHS-across-languages-2022-07.pdf#page=25), [pictogram field study](https://doi.org/10.3390/ijerph16214180)

## Evidence added after scoring (13 Dec evening)

Scores above refer to the pre-revision drafts; all three drafts were revised on 13 December to apply accepted review edits. Five later turns bear on the drafts without changing the scores:

- **All three (A, B, C).** One returner in Assembly & Wrapping and Woodcraft (not Electronics) said changes can surface only after a mistake and laminated cards are not always current (`MIR-36`, `MIR-37`), supporting visible stop/change notices for incoming workers. For any hall-level measure, Eira (speaking for herself on a tea-break description) flagged slice minimums and subtraction, watched boxes, handwriting or shift marks, small per-category counts, written custody/destruction terms for the Council, leads commenting on dissent, and voluntary participation (`EIR-42`–`EIR-48`). Saga could not state the method behind her 45% same-hall or two-thirds incident figures (`SAG-55`, `SAG-56`); any draft quoting them must carry that limit.
- **Draft A.** Bram alone (on October) said checking a corrected card is nobody's assigned job, technicians have authority but no spare time while teaching, and hall leads run the shift plan off the bench (`BRA-41`–`BRA-43`), sharpening A's correction and withdrawal gap. Halvard alone reported no accuracy check on translated safety instructions at his stations and ad-hoc nearby translation (`HAL-58`, `HAL-59`), raising verification stakes for A's bilingual drafting.
- **Draft B.** `BRA-41`–`BRA-43` leave B's October withdrawal cover unstaffed. `HAL-58`–`HAL-59` support B's translation deferral.
- **Draft C.** `BRA-41`–`BRA-43` press directly on C's correction and withdrawal flow. `HAL-58`–`HAL-59` likewise support C's translation deferral.

## What would change the ranking

| Missing result | How to settle it |
| --- | --- |
| Which frequent questions are safely answerable on paper | Obtain the tally from organisers (`OQ-37`), then sort it with Halvard (`OQ-15`). The reported mix is from one technician, mostly days (`HAL-03`, `HAL-05`). More supervised work raises the value of teaching and lowers claims for independent lookups. |
| Whether B adds value beyond ordinary teaching and a blank template | Run both §5 comparisons with identical safety constraints. Team experiment. `OQ-15` informs task selection. |
| Funded October authority, relief and safe cross-shift correction | Bram said checking a corrected card is still nobody's assigned job (`BRA-41`); `OQ-32` and `OQ-41` remain out of chat reach for a formal assignment and verified night coverage. Rehearse a missing spare and receiving shift to test the design (`BRA-35`, `HAL-57`). |
| Demo model availability and measured fallback | Time local inference and Model-Off, and verify any synthetic-only API access. Claude favours A if neither model route works. Gemini sees C gaining if A's local run alone fails. Team test. `OQ-24` concerns NPE production support. |
| Viable data route and hall measure after revisions | `OQ-35` for the exact outgoing payload and Helga's written view, `OQ-46` for a concrete hall-only design. `OQ-58` applies if figures will be shown side by side. This bears most directly on C's runtime plan and B's and C's headline measure. |
