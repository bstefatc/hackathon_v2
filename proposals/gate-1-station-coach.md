**Draft by Codex · 12 December 2026 · Unreviewed by the team.** Alternative for discussion on 13 December. No team adoption or stakeholder approval.

# Station Coach — the first hour at an Electronics bench

**Decision for Sunday.** Should we build a tool that helps a veteran teach the first shift? The [other proposal](gate-1-decision-proposal.md) starts when someone spots a wrong card. This one starts when a group arrives at a station. It keeps the ability to withdraw wrong guidance and gives us a different test of success.

Imagine a newcomer asking where the spare trays are. The trainer points out the trays and the reference beside them during the first walk. Later the newcomer finds them without waiting. A returner at the same bench sees that something has changed and asks for a demonstration before continuing. **Both made the right decision. Only one needed the trainer.**

That is the experience we would try to create. The example is illustrative. Whether it happens often enough to save teaching time is our biggest uncertainty.

## 1. Why start here?

The first users are the experienced technician leading the walk and the seasonal elves learning the station. A hall facilitator prepares the material in the office. The software never needs to know who attended.

| What the evidence supports | What it leaves open |
| --- | --- |
| Halvard describes giving newcomers the same first-hour walk. One October he had six learners at once. Teaching time goes unrecorded in Workshops (HAL-32, HAL-08, BRA-24, BRA-34, [P-07](../knowledge/problems.md#p-07-teaching-newcomers-falls-on-veterans-and-is-planned-and-counted-nowhere)). | One technician's walk may differ from others. A printed plan cannot create more supervisors. |
| Repeat questions cluster around a few topics in Halvard's own unseen tally. He has seen some references read where the answer is needed (HAL-03, HAL-05, HAL-38, P-05). | The share safe to answer on paper is unknown. Most newcomers walk past his cards. He doubts a sheet will save the first explanation (HAL-36). |
| Halvard and Mira describe learning by watching and trying with an experienced person nearby (HAL-06, HAL-07, MIR-02, P-05). Mira describes unexpected changes on returning to Woodcraft and starting over in a different hall (MIR-17, MIR-28). | Mira's experience is one returner's. Familiarity with the hall cannot establish readiness after a change (BRA-02). |

**Hypothesis.** If the trainer shows where to find routine answers during the walk, demonstrates what needs practice and makes the limits of independent action clear, learners will need fewer repeat explanations while still asking for help when it matters. A second trainer should be able to reuse the same preparation. If explaining the materials takes as much time as they save, the case for adopting them weakens.

The [brief, §§9–10](../sources/organisers/brief.md#9-target-outcome) asks for faster independence, day-one returners and protection of veteran time and knowledge. We would test one contributor to those goals. A written prompt can preserve **what needs demonstrating**. Passing on the ability to recognise equipment drift still takes time together at the station (HAL-07, HAL-22, P-12). We cannot promise half the learning time, day-one independence or a trained successor.

## 2. What the trainer would actually hold

Below is a sample of the proposed **one-page trainer walkthrough**. All details are fictional demo fixtures. The demo uses an inert tabletop station with trays, labels and printed examples.

| Moment | Trainer prompt | What the learner does |
| --- | --- | --- |
| Start together | Point out where to find the duty trainer and explain when to pause. Invite questions at any point. | Locate the help point. |
| Look it up | Show the spare-tray reference beside the rack. Later, ask the group to find another spare tray. | Use the reference or ask if the rack and reference disagree. |
| Show me | Demonstrate the difference between two sample labels, then let the group try with a fresh pair. Give feedback privately. | Practise with the trainer present. The reference contains no judgement rule. |
| Stop and ask | Show an unfamiliar revision marking. Point out the withdrawal notice where the old reference hung. | Pause and find the trainer. No revision interpretation appears on paper. |

The trainer keeps responsibility for supervision. There is no pass button, attendance list or record of who needed help.

From the same reviewed material we print **a small reference at the rack** and **a change strip for the first walk**. The strip might say “Spare trays have moved. Walk to the rack together. New label example — trainer demonstration required.” Each sheet carries a station, edition, review date and a physical place to find help. A role plus location still needs testing with learners (MIR-19, MIR-20).

Everyone can use both versions of the walk. Someone unfamiliar with the station, including a returner from elsewhere or a late starter, gets the full introduction. Someone familiar with it can start with verified changes. Both retain every required demonstration and safety step. If last season's edition is missing, use the full walk and label any separately verified changes as a partial list. Never infer “nothing changed” from missing history.

No HR lookup or change to the classroom course. Show the Council the proposed choices before use because different treatment can matter even if a conversation leaves no record (EIR-32, EIR-04).

## 3. How the session gets made and stays current

1. **Prepare in the office.** A facilitator selects a small set of station documents and recurring questions. AI groups related passages, quotes the sources side by side and suggests questions for the walk. An old slide and a newer card disagreeing creates an open question. The newer date alone settles nothing.
2. **Check at the station.** With protected time and consent, the facilitator brings only unresolved questions to an experienced technician. The technician shows what happens. The facilitator records the answer or leaves it open. No recording, attribution or October typing. Halvard offered to teach at the bench in October. His willingness to do a preparatory walk earlier is unknown (HAL-42, HAL-26).
3. **Publish one edition.** A hall role with station experience checks the wording on site. Only explicitly verified, low-risk location facts can become independent answers. Demonstrations print as trainer prompts. Missing, disputed or revision-related guidance defaults to asking a person (HAL-37, HAL-47, MIR-20). A missing mandatory demonstration blocks release.
4. **Teach and reuse.** The trainer uses the page during the usual walk, points out the reference and gives supervised practice. A second trainer tries the same prepared walk. Any ambiguity goes back to the facilitator for the next edition.
5. **Withdraw mistakes immediately.** A technician removes a suspect reference, exposes a permanent notice directing learners to the help point and hands a numbered station slip to the duty lead. The lead checks the other listed spots and briefs the incoming shift. The office withdraws the linked session and printouts until rechecked. Loose copies cannot be reliably recalled, so put changeable details only at controlled spots. Urgent concerns follow existing stop-work procedures (BRA-04).

The slip and handover are proposed experiments. Rehearse a night-shift change with the office closed. If the handoff fails, suspend affected material and revert to the supervised walk. A software tick cannot prove a physical copy came down (HAL-21, HAL-36, HAL-51, P-06).

## 4. What we would build for the hackathon

**One station, two editions, one working journey.** Use a TypeScript web app with a server-side SQLite database, browser print styles and a replaceable model adapter. Store station, source excerpt, learning item, edition, print location and withdrawal records. Link each item to its evidence and every edition using it. Keep the measurement exercise outside the app.

| Component | Responsibility |
| --- | --- |
| AI assistant | Suggest related passages even when phrased differently, flag contradictions, draft questions and propose a walkthrough order. Return source IDs and quoted text. |
| Application | Check quoted spans against the supplied sources, reject unknown IDs, enforce allowed print fields and block drafts from publication. On a change, list every registered item at the station plus linked copies. AI can add suggestions. |
| Human reviewer | Decide what is true at the station, approve each permitted fact and demonstration prompt, and inspect the print preview. Source matching cannot prove correctness. |

**Demo sequence.** Start at the mock bench with a learner waiting for help. In the office, show two sources using different names for the same rack and disagreeing about its location. Resolve the conflict against the physical rack. Print the walk and run it. Hand the learner a second routine task, then introduce the unfamiliar marking. Finish with the returner seeing the change strip. Withdraw the wrong edition with the model offline.

**Automated checks.** Plant known conflicts and distractors. Compare AI with keyword search on the same held-out examples and report misses and false alarms. Inject an instruction to bypass review, a fabricated citation and a stale edition. Check that none can publish. Test the missing-history fallback, withdrawal across two spots, reprinting a revoked edition and the complete manual workflow. Run the suite before the demo and show the results.

Use a real model on synthetic fixtures only. Use AI during delivery to propose test cases, generate adversarial fixtures and review code. Keep a short record of inputs, human checks, rejected suggestions and resulting changes alongside the tests. If AI adds no useful matches or saves no preparation time after review, simplify the product.

**Outside this build** are translations, HR integration, live wiki updates, learner accounts, scoring, succession planning and multi-hall reporting. The pilot needs a separate language-access decision before anyone relies on it (SAG-36, P-08).

## 5. How we would decide whether it works

### Before asking NPE to fund it

Run two comparisons with the team on the mock bench. These are proposed tests, with no results yet.

1. **Does the walk help?** Compare an ordinary spoken introduction plus the existing mock card with the guided walk and point-of-use reference. Keep teaching time and required demonstrations equal. Use equivalent tasks in reversed order with different groups. Count correct routine lookups completed without a repeat explanation, total routine attempts and appropriate escalations. Report raw totals for each condition. A missed mandatory escalation stops the trial for redesign. If independent lookups fail to improve, revisit the walk before building more features.
2. **Does the software earn its place?** Give facilitators equivalent source packs and the same blank walkthrough template. Prepare and revise one manually and one using Station Coach. Swap methods on a second pack. Compare total preparation and review minutes, unresolved contradictions and stale copies left in use. If the template works just as well with equal or less effort, keep the template and drop the software.

These small exercises test usability and effort. They cannot establish production savings. No employee participation or real equipment is needed.

### In Electronics, if cleared for October 2027

**Primary question.** Does the need for continuous help fall sooner? Propose voluntary, anonymous paper check-ins after the first shift and at the ends of weeks one and two. Ask “On this shift, how often did you need an experienced person beside you for routine work?” Offer “throughout”, “sometimes”, “never” and “didn't do this work”. Separately ask whether help was available whenever needed. Never treat required supervision as a failure.

Compare the share answering “throughout” among those doing routine work at each point, with response counts and missing answers visible. Use comparable same-hall intakes under usual teaching and the proposed walk only if feasible and agreed in advance. Keep safety material identical. No linked responses. These are group snapshots vulnerable to changing participation and workload. Without a credible comparison, report a baseline only. One station may be too small to measure or its effect invisible in hall totals (P-11, EIR-05, EIR-34).

**Decision to expand.** Look for less continuous support alongside fewer routine interruptions and lower hall shadowing hours for comparable workloads, with access to help, output, overtime and December teaching demand no worse (BRA-22, SAN-11). Include preparation and upkeep time. Agree comparison periods and meaningful thresholds with Workshops before collecting data. No live timekeeping during supervision (HAL-50). If safe hall totals cannot be obtained, leave savings unclaimed and defer expansion. Stop on wrong guidance or any compromise to supervision.

**Privacy conditions.** Submit the method to the Council and Elf People before starting. Propose a neutral collector outside rostering and rehiring, private refusal, a complaint route, locked paper storage and destruction after aggregation. Only the pilot hall and Elf People would receive permitted hall totals. Suppress small groups and quiet weeks under Council rules. No names, shift breakdowns, rankings or employment use. Eira's conditions are her stated position (EIR-21, EIR-22, EIR-34). See [constraints](../knowledge/constraints.md).

## 6. What could stop the pilot

| Decision needed | Proposed boundary |
| --- | --- |
| Who can spare time? | Ask Bram and the hall to cover a facilitator and a willing technician for preparation in January–August. Reuse existing teaching time in October. Bram declines extra peak-season release. If nobody can cover changes on every shift, keep the exercise off the floor (BRA-24, BRA-35, HAL-42). |
| Who supports it? | Workshops owns accuracy. IT would host the app internally with a funded support contact. Check whether roles, logs or timestamps could identify a reviewer. Set access and retention in writing before use (PIP-28, PIP-29, EIR-33). |
| Can AI run at NPE? | Default to manual review with external calls disabled. Pip knows of no ready internal model. Resolve external processing with IT and Helga in writing, including exact content and provider terms, before enabling it (PIP-17, PIP-18, HEL-02). |
| Who pays? | Size the build after the mock trial. Include staff cover, displaced production, printing, hosting, support and next season's updates. No rate or budget assumed. Even below €50,000 the signer is unknown (BRA-31, SAN-12, [budget tiers](budget-tiers.md)). |

The February 2027 budget decision comes before an October floor trial ([brief §2](../sources/organisers/brief.md#2-why-now)). Take mock results and a costed pilot request to that decision. Production benefits would remain estimates. No disruption this season and no assumption about Council timing (brief §7, EIR-04, EIR-29).

## 7. Decisions for the team on Sunday

1. **Which outcome should anchor our demo?** A learner handles a routine question and recognises when to ask for help, or a hall lead withdraws obsolete guidance across the station? Pick one as the main story.
2. **Can we run the tabletop comparison before committing to the full build?** Identify who can prepare the mock sources and who can try the walk without seeing the answers first.
3. **What would change our minds?** If the walk adds little but withdrawal prevents mistakes, favour the [change-control proposal](gate-1-decision-proposal.md). If the walk helps but a plain template performs equally well, reconsider how much software NPE needs.

The team can use these answers to choose what goes into the two [Gate 1 deliverables](../process/deliverables.md). This draft records no decision.
