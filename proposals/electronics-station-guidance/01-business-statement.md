**FACT · Proposal status** · Written by Codex with the requester on 14 December 2026. Awaiting team review. Requester approvals apply to this proposal only.

# Business Statement · Give Electronics technicians time to teach

| Field | Value |
|---|---|
| Version | 0.1 · 14 December 2026 · Challenge F |
| Status | Gate A approved for solution design |
| Approver (GATE A) | Requester · PM and customer-facing reviewer |
| Date approved | 14 December 2026 |
| Decision | **FACT** · The requester approved Business Statement v0.1 in writing and confirmed both review roles. [Q10](../station-guidance-grilling.md#business-scope) Spending, a floor trial and rollout require separate decisions. |

**FACT** · [Grilling decisions Q1–Q38](../station-guidance-grilling.md#grilling-results) · [Public challenge sources](#source-key) · [Simulated stakeholders](../../AGENTS.md) · [Synthetic datasets](../../README.md#where-we-are)

## Target customer

**AI INTERPRETATION** · A seasonal worker at an unfamiliar Electronics station needs to find routine supplies, recognize when information may have changed and reach a qualified person when unsure. This includes first-season workers and returners. Setup technicians need time to teach the parts of the job that require practice. Give everyone access without classifying people by experience. [S-014: 12-december-team-round.md, §1 Q2–3 and §2 Q1 · S-015: 13-december-bench-guide-checks.md, §3 Q1]

**FACT** · Of 310 Electronics records in the synthetic HR sample, 128 are first-season workers. Of the 182 returners, 65 have a different previous assignment, 56 match Electronics and 61 lack history. The actual number unfamiliar with a station is **UNKNOWN — needs an approved aggregate assessment of local demand**. Previous hall alone cannot tell us who knows the station. [S-101: elfhr_seasonal_extract.csv, seasons_worked, hall_or_team and previous_hall_or_team, grouping Electronics, Electronics Hall, ELEC and Hall 3 - Electronics]

## Problem

**AI INTERPRETATION** · A question about spare trays and a request for expert judgment can take the same technician away from setup. Workers have good reasons to ask. Written guidance can disagree with what is happening at the bench, and nobody has assigned time to keep it current across shifts. The opportunity is to remove avoidable interruptions while making it easier to get help when it matters. [S-301: problems.md, P-05–07 · S-017: 13-december-evening-checks.md, §§1, 3]

## Customer evidence

**FACT** · One simulated organization, 13 stakeholder personas and 74 chat sessions. Direct accounts include one Electronics setup technician and one returner from other halls. No direct interviews with first-season workers, early leavers or night-shift leads. Repeated sessions add detail without adding customers. [S-302–303: findings.csv and sessions.csv, speaker and session fields · S-307: not-yet-heard.md]

| Evidence | AI INTERPRETATION · What it means |
|---|---|
| **FACT** · One technician reports about 1,100 marks last season. Roughly 25 questions account for about 70%. The tally is unavailable and has no breakdown by supervision need or time. [E-003 · S-014: §1 Q2] | The 70% is concentration. It cannot estimate a recoverable share. |
| **FACT** · Among first-season survey responses, 62/480 in Workshops and 45/321 outside it mention trays, revisions or reject logging. The comparison excludes 42 ambiguous Production records. Only 10/480 mention trays. [E-301 · S-102: exit_survey.csv, department, seasons_worked, what_was_missing] | The survey covers finishers and has no hall field. Electronics offers a concrete place to test the problem. Its relative prevalence is unknown. |
| **FACT** · Two wiki texts put trays in different places and belong to different spaces. Four FORGE texts describe three ways to log rejects. Three disappear if only indexed pages are retained. [E-302 · S-103–104: HOL-02079, HOL-05569, HOL-01534, HOL-90000–90002] | Preserve conflicting evidence for review. No sample establishes the current local answer. |
| **CUSTOMER OPINION** · A technician says “A lower number on my paper tells me nothing by itself.” A returner reports learning about a change after making a mistake. [S-006: before-round-1.md, lines 384–386 · S-017: §3] | Check that workers succeed and can reach a person. Silence can hide hesitation. |

## Current state

**FACT** · Training precedes placement. The technician describes no bench screens, phones in lockers, paper cards, whiteboard updates and verbal handovers. Accounts differ over whether the old card was removed promptly. Workshops says setup technicians have authority to check a correction but no assigned October checking role. [S-001: brief.md, §3 · S-301: P-05–06, HAL-02 and HAL-34 · S-015: §§1–2 · S-017: §1]

**AI INTERPRETATION** · The four branches below define the Electronics opportunity for H1. The business owner proposed in discovery is Workshops. Quality, Elf People, IT and the Works Council have supporting roles. No staffing commitment has been made. [S-301: P-05–07, P-11, P-14 · S-302: HAL-37, HAL-47, HAL-16 and BRA-41–43]

| Opportunity | What workers should be able to do | Boundary |
|---|---|---|
| O1 · Find routine information (P-05) | Locate a supply using verified directions. | Only locally checked, stable, low-risk answers qualify for independent use. |
| O2 · Recognize changes (P-06) | Find the current reference and someone qualified to confirm a board revision. | The technician gave conflicting views on written identification. Keep interpretation and setup with qualified people. |
| O3 · Resolve procedural uncertainty (P-05, P-14) | Learn the verified route for logging a reject or find the responsible operator. | Until the actual workflow is confirmed, give no procedural answer. The reject decision remains with qualified staff. |
| O4 · Get expert help (P-07, P-11) | Reach an experienced person for judgment or demonstration, including at a shift change. | Required supervision and escalation are protected work. Never count them as avoidable interruptions. |

## Business impact

**FACT** · Season 2027 budgeting happens in February. Workshops has no baseline for teaching time and Finance has not verified a link with December overtime. The sponsor wants faster safe independence, day-one readiness for returners and preserved expertise without extra December pressure. One hall would provide an initial signal. [E-011 · S-001: §§2, 9 · S-014: §5 Q1–2]

**AI INTERPRETATION** · The decision is whether routine support consumes more time than reliable guidance would cost to maintain. Hours saved, financial return, incident reduction and time to independence are **UNKNOWN — need timed comparisons, full costs and separate outcome evidence**. A local result cannot establish that workers become independent twice as fast. [E-003, E-006, E-011 · S-301: P-11]

## Hypothesis

**ASSUMPTION · H1** · If workers can resolve verified routine questions and reach qualified help for everything else, Electronics will cut routine interruption minutes per staffed observation hour by at least 50% in the first four weeks of the October 2027 intake. The change must return more staff time than it consumes and preserve correct work, access to help and December capacity. [A-025–029](#business-assumptions)

## Success metrics

**ASSUMPTION** · These are proposed trial criteria agreed in discovery. Each baseline is **UNKNOWN — needs the indicated usual-practice comparison**. The target concerns minutes. Question count and time to independence are separate measures. [A-025–029](#business-assumptions)

| Metric | Baseline | Target | Measurement method | Timeframe |
|---|---|---|---|---|
| **Primary** · Routine veteran interruption minutes per staffed observation hour | B under usual practice, B > 0 | At most 0.5 × B | Divide total eligible technician minutes by total staffed observation hours in each arm. Match workload, intake timing, coverage and demand. | First four weeks from Electronics intake in October 2027 |
| Net staff minutes recovered | Usual support effort at comparable demand | Greater than zero | Deduct all added preparation, review, translation, cover, peer help, withdrawal, handover and measurement time from gross time saved. Count each cost once. | Through 23 December 2027 |
| Correct routine completion | Correct attempts / all comparable attempts | No decrease | Use the same task criteria and include abandoned attempts. Compare aggregate results. | Rehearsal and each pilot week |
| Safe guidance and reachable help | Usual help availability and unmet requests | Zero unsafe guidance or failed escalations tolerated. No increase in unmet help. | Rehearse a moved item, a missing helper and an incoming shift. Check actual access and voluntary pooled feedback. | Rehearsal and throughout pilot |
| Production and overtime | Comparable hall plan and actuals adjusted for work mix | No attributable output loss, overtime increase or extra veteran burden | Workshops reviews aggregate output, overtime and teaching cover with Elf People. | December 2027 through 23 December |

## Validation plan

**AI INTERPRETATION** · The following tests concern one Electronics use case. No product or architecture had been selected at Gate A. See the [subsequent Gate B decision](02-technical-solution-overview.md). [S-014: §§1, 3, 5, 7 · S-015: §§1–3 · S-017: §§1–2 · A-025–029]

1. **Before February budgeting**, review the original tally with its keeper and Quality. If unavailable, seek an authorized prospective baseline. Agree which routine events qualify before observing them. Exclude training, safety checks, required referrals and uncertain cases. Record only pooled durations and exposure. Stop if eliminating every eligible interruption still would not cover upkeep.
2. **Before October**, compare current orientation, a walkthrough with simple labels, and any proposed alternative on equivalent off-floor tasks. Include late arrivals, returners, language needs and night coverage. Choose the least costly option that meets the criteria. Software must show additional value over the simpler option.
3. **Before a live trial**, Workshops must secure a designated owner, qualified reviewer, backup coverage, time in the plan and same-day withdrawal authority. Verify that corrections reach all shifts and spare copies. Obtain operational and worker-data clearance, including Council review of measurement and scheduling. Do not disrupt the current season. [S-001: §§7–8 · S-002: company.md, §6 · S-017: §§1–2]
4. **During October 2027**, compare the selected approach with ordinary practice in comparable staffed areas over the same four weeks. Keep normal teaching and safety support in both. Use an independent observer outside rostering and rehiring. No worker identifiers, performance ranking or identifiable small groups. Obtain agreement on voluntary participation, suppression, custody and disposal before collection.
5. **Decide by 23 December 2027.** Stop immediately for unsafe or stale guidance, failed escalation or a privacy breach. Restore verified human support. A credible pass requires the primary target, positive net time and every safeguard, with workers and veterans corroborating access to help. A clear miss ends that approach. Inadequate coverage, uncertain estimates or missing comparisons mean inconclusive. A pass supports testing elsewhere.

**ASSUMPTION · A-028** · Sample size is **UNKNOWN — needs variation in interruption minutes and enough independent matched areas**. Pair areas by work mix and randomly allocate within pairs where feasible. Before launch, estimate the number of pairs needed to detect a 50% reduction using observed variation and repeated shifts. If the required comparison cannot fit four weeks, report feasibility only. [Planning method](#business-assumptions)

## Confidence

**AI INTERPRETATION** · Confidence is strongest that workers encounter conflicting guidance. It is weaker that enough interruptions are avoidable to cover maintenance. The unresolved decisions are who can cover October corrections, what baseline observation is acceptable to the Council and whether a simple walkthrough already solves the problem. [S-017: §§1–3 · E-301–302 · A-025–029]

## Source key

**FACT** · Source IDs refer to the public [Challenge F snapshot](https://github.com/bstefatc/hackathon_v2/tree/942882f79243c02f43b909c521688a017a470bb9). The [organizers’ brief](../../sources/organisers/brief.md) describes the scenario. The [team instructions](../../AGENTS.md) identify the interviews as simulations. The [repository overview](../../README.md#where-we-are) describes the sample data as synthetic.

| References | Public sources and method |
|---|---|
| S-001, S-002, S-099 | [Brief](../../sources/organisers/brief.md), [company context](../../sources/organisers/company.md) and [event deck](https://github.com/bstefatc/hackathon_v2/blob/942882f79243c02f43b909c521688a017a470bb9/AI%20Hackathon%20vol%202%20%E2%80%94%20Santa%27s%20AI%20Pod%20Challenge.pdf) |
| S-006, S-014, S-015, S-017 | [Initial conversations](../../sources/transcripts/before-round-1.md), [team round](../../sources/transcripts/12-december-team-round.md), [bench guide checks](../../sources/transcripts/13-december-bench-guide-checks.md) and [evening checks](../../sources/transcripts/13-december-evening-checks.md) |
| S-101, S-102 | [Seasonal sample](../../sample_data/elfhr_seasonal_extract.csv) and [exit survey](../../sample_data/exit_survey.csv) |
| S-103, S-104 | [Page index](../../sample_data/hollow_page_index.csv) and [page texts](../../sample_data/hollow_page_texts.csv) |
| S-301, S-302, S-303, S-307 | [Problems](../../knowledge/problems.md), [findings](../../knowledge/findings.csv), [sessions](../../knowledge/sessions.csv) and [missing perspectives](../../knowledge/stakeholders/not-yet-heard.md) |
| E-003, E-006, E-011 | [Existing evidence register](../../astra-review-2/evidence/evidence-register.md) · technician tally, interpretation of silence and budget constraints |
| E-301 | In S-102, filter to one season. Group Workshops, Workshop and WS together. Exclude Production. Compare exact tray, revision and FORGE responses in the two groups. |
| E-302 | Match S-104 to S-103 by page ID while retaining unindexed texts. Compare the tray and FORGE records listed in [Customer evidence](#customer-evidence). |

## Business assumptions

| ID | ASSUMPTION · To verify |
|---|---|
| A-025 | Routine interruption minutes per staffed observation hour can fall by at least 50% over four weeks. |
| A-026 | Workers can distinguish routine answers from changes, procedures and judgments that require help. |
| A-027 | Workshops can resource an owner, qualified reviewer, backup and cross-shift withdrawal without shifting excessive work to peers. |
| A-028 | Comparable areas can support a sufficiently precise comparison without revealing identities. |
| A-029 | Net staff time can stay positive through 23 December without a deterioration in task success, help, output or overtime. |

**AI INTERPRETATION** · The [validation plan](#validation-plan) sets out the checks for each assumption. [Solution and implementation assumptions](02-technical-solution-overview.md#delivery-assumptions) follow in Gate B.

## Statement

**ASSUMPTION · H1** · We believe that seasonal workers unfamiliar with Electronics stations struggle to distinguish reliable answers from questions that require an expert, resulting in repeated interruptions to veteran work. By providing verified guidance and a reliable way to reach qualified help, we expect to reduce routine interruption minutes per staffed observation hour from B, to be measured under usual practice, to at most half of B within the first four weeks of the October 2027 intake. We will validate this through a matched Electronics pilot and check net time, task accuracy, access to help and December production. [A-025–029](#business-assumptions)
