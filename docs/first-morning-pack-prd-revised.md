# Product requirements document — First-Morning Pack (revised copy)

Status: reference copy, not agreed by the team

Candy Cane Crew · Challenge F — Elf onboarding and knowledge · 10 December 2026, revised 11 December

This is a revised copy of [a teammate's PRD](first-morning-pack-prd.md), which is unchanged. The revisions come from a review of the two Gate 1 drafts by three independent critics on 10 December. They are suggestions for the team and nothing here is decided.

This PRD specifies the hackathon build and proposes an October 2027 Electronics pilot. It uses the two Gate 1 drafts on this branch as the product baseline, pending team review. Earlier discovery proposed a Glowbot-specific platform with a kiosk and succession tooling. In the solo follow-up, Halvard repeated the tally figures and named soldering stations, while the ranking of Glowbot board stations as his top concern came from a single group conversation. He does name Glowbot boards alone (`HAL-35`). Electronics is the pilot hall. The setup lead will select the pilot benches after reviewing the tally. [Gate 1 technical draft](../gate-1/technical-solution-overview.md) · [Solo follow-up index](interviews/session-index.md#follow-up-checks) · [Earlier options](solution-options.md)

## What this copy changes

Each change is made in place in the text below. To see every changed line, run `git diff --no-index docs/first-morning-pack-prd.md docs/first-morning-pack-prd-revised.md`.

| Where | Change | Why |
| --- | --- | --- |
| Status line | "ready-for-agent" becomes "not agreed by the team" | The team has not chosen what to build. |
| Problem statement | A newcomer is in a hall that is new to them, not one they have "never worked in". Adds the unknown split for the production halls | Elf People compared each returner with the previous hall on record (`SAG-02`). |
| Hypothesis | Adds a reason to reconsider, and applies the halving target to a routine-task baseline in place of the two weeks | A card was already at the bench and was hard to find (`HAL-01`). The two weeks includes hands-on setup (`HAL-06`, `HAL-09`). |
| Demo journey and paper examples | The traced question is "what goes in which battery tray". The board revision prints where to look, and reject logging becomes the example of a gap | The senior technician would never put the board revision on a card (`HAL-37`). Nobody could say who logs a reject or where (`HAL-16`, `HAL-25`, `BRA-07`). |
| Deliverables, R5 | The lead writes "what changed since last season" in the first season | There is no earlier edition, and the changes a returner meets are not card edits (`MIR-17`). |
| Deliverables, first-shift table | Withdrawal starts when the hall learns of a change | No notice of a board revision reaches the hall today (`HAL-17`, `BRA-15`). |
| New section: What the model is for | Names the four jobs the model does and what happens without it | A judge will ask what the hall loses if the model is removed. |
| User story 20 | Workshops sees a hall's gaps only as the hall releases them | The head of Workshops warned against a number held against a hall (`BRA-17`). |
| R1, R2, R4, R7 | Tally needs a transcription in words. Only about 200 page texts exist. No language counts exist. Dictation stays off until the Council agrees. Hosting cites IT's rule | `HAL-26`, `PIP-03`, `SAG-23`, `SAG-28`, `EIR-11`, `EIR-06`, `PIP-14`, `HEL-01`. |
| Success measures | Records that the Council chair did not accept the independence milestone as described. Adds the incident baseline and the blank early-leaving field | `EIR-19`, `EIR-20`, `EIR-15`, `EIR-07`, `SAG-08`, `SAG-23`. |
| Testing and demo | Report false flags beside catches. Open the demo with two first actions | A tool that flags everything would otherwise score well. The rubric summary asks for a worker's first action. |
| Pilot decisions | Records who declined the confirming role, what an owner needs, and what happens without one | `HAL-34`, `BRA-20`, `HAL-29`, `BRA-16`, `TOV-02`, `MRS-01`, `EIR-14`. |
| Closing note | Lists three points where this copy and the Gate 1 drafts disagree | They need settling in the drafts before Monday. |

## Problem statement

A **newcomer** is a seasonal elf in their first weeks in a hall that is new to them: a first-season elf, or a returner rostered to a different hall or team from last season. Classroom onboarding happens before hall assignment. At an Electronics bench, phones stay in lockers, there are no terminals, and bench cards are in English. A newcomer relies on the veteran beside them to find a tray, identify a revision, or learn which decisions require the setup lead. The same veterans also teach hands-on work and give the first-hour safety walkthrough. [Challenge brief, §§3 and 5](../findings/docs/03-brief.md) · [Electronics interviews](interviews/electronics.md)

- NPE had about 9,500 seasonal elves in 2025, about 5,900 in production halls. Combining the brief’s 40% first-season share with Elf People’s estimate that about 55% of returners changed halls or teams gives roughly 73% across NPE. Missing prior-hall data makes that an estimate. Elf People’s figure compares each returner with the previous hall on record, so a returner counted here may have worked in the hall in an earlier season (`SAG-02`). If the same share held in the production halls, it would be about 4,300 of the 5,900. Nobody has that split, and the Electronics share is unknown. [Business draft, §1](../gate-1/business-statement.md#1-who-has-the-problem)
- Halvard reports about 1,100 tally marks, with about 25 recurring questions accounting for 70%. The tally covers his own benches, mostly on day shift, and mixes routine and supervised work. The transcription and a count of questions that a pack could safely answer are still missing (`HAL-03`, `HAL-05`, `HAL-30`). [Evidence register](../evidence/findings.csv)
- The 98% onboarding figure measures attendance. The 38% preparedness figure covers responding finishers. The reported roughly two weeks of shadowing and the 30% October output reduction for teaching veterans are estimates. Finance has no verified link between teaching and December overtime (`SAG-03`, `SAG-04`, `HAL-09`, `BRA-03`, `EDW-02`). [Business draft, §2](../gate-1/business-statement.md#2-why-it-matters)

**Hypothesis.** Current, readable answers to recurring routine questions will reduce interruptions and help newcomers do agreed routine tasks independently sooner while continuing to ask for help with uncertain or supervised work. Reconsider the pilot if the real tally contains mostly hands-on questions, newcomers keep asking the same routine questions with the sheet in hand, or fewer questions coincide with more mistakes or reluctance to ask. [Business draft, §§3–4](../gate-1/business-statement.md#3-our-hypothesis)

One more reason to reconsider comes from the Electronics interviews. On the morning three benches asked about a board revision, a card was already there and was hard for a newcomer to find (`HAL-01`). Nobody has tested whether a newcomer can find and use a card unaided (`HAL-10`). Reconsider the pilot if the mock-bench exercise shows they cannot.

The pack covers routine tasks only. The recalled two weeks of shadowing includes setup and calibration beside a veteran (`HAL-06`, `HAL-09`), and a card alone never makes the senior technician trust a newcomer alone (`HAL-23`). The halving target therefore applies to a baseline for the same routine tasks, which the hall has yet to set. It does not apply to the two weeks.

## Solution

The **First-Morning Pack** is a web app used off the floor by the setup lead, veterans, the hall’s confirming role, and language reviewers. It turns recurring questions into a dated paper sheet for a newcomer’s first morning and readable cards for the bench. A same-hall returner gets a summary of changes since the previous season. At the bench, valid routine guidance appears as approved text. Hands-on work and gaps direct the elf to the setup lead. The paper journey works offline and requires no account. [Gate 1 technical draft](../gate-1/technical-solution-overview.md)

### What will be delivered

| Deliverable | What it contains | What someone can do with it |
| --- | --- | --- |
| **Off-floor authoring app** | A prioritized question list, source excerpts with dates and owners, conflict flags, veteran drafts, hall confirmation, translation review, and edition history. The hall view shows unresolved questions, expiring answers, translation gaps and withdrawn cards. | The setup lead can take a recurring question from the tally to an approved answer, and see exactly why an entry cannot yet be published. IT and Workshops can find source material the hall has flagged. |
| **First-morning sheet** | A short, hall-specific handout organized around frequent first-shift questions. The sheet includes approved answers, clear referrals, the hall and edition, and the publication date. It points readers to the relevant bench card when they need the bench version. | A newcomer can find the current answer without a device and identify when to ask the setup lead. The hall can hand out the sheet once assignments are known, including to a later intake on its own first morning. |
| **Bench cards** | Print-ready, glove-readable references for the relevant benches. Each card identifies its hall, applicable bench or station, edition, and dates. Where an answer depends on a board revision, the card shows the revision it covers and refers uncertain matches to the setup lead. | A newcomer can identify the applicable card at the point of work. The setup lead can tell which card belongs where and spot an obsolete printout. |
| **What changed since last season** | A short section in the edition for same-hall returners. In the first season there is no earlier edition, so the setup lead writes it. From the second season the app proposes it from the edition history, and the lead adds floor changes that no card records, such as a moved machine or a new lead (`MIR-17`). | A returning elf can see what to check before resuming familiar work, including where a change requires help. |
| **Card removal and shift handover** | A print-ready list of affected cards and where they hang, plus a note describing what the incoming lead should announce. A simple paper slip lets anyone flag a card by its identifier. The app acts when someone tells it about a change. It does not detect one. | The confirming role can withdraw an answer immediately. The outgoing and incoming leads can remove the physical copies and tell workers who already received a sheet. |
| **Runnable demo and verification results** | Schema-matched synthetic inputs, a working mock-bench journey, a separate answer key, recorded test results, and two fixture mixes with different proportions of routine and hands-on questions. | The team can demonstrate print and referral behavior, show where the pack has little coverage, and reproduce the results with the model switched off. |

The **hackathon handoff** includes the runnable app, an Electronics example edition with reviewed fixture translations, the withdrawal and reprint example, and the verification results. A **pilot-ready handoff** adds a real shortlist classified by the hall, approved content and readers for the pilot languages, actual posting locations, and an agreed distribution and withdrawal routine across shifts. Workshops and the setup lead need to agree where a newcomer receives the sheet and who checks the physical copies. Elf People and the Works Council need to review the proposed measurements and data use before collection. [Gate 1 technical draft](../gate-1/technical-solution-overview.md) · [Gate 1 business draft](../gate-1/business-statement.md#5-what-the-proposal-depends-on)

### How the pack changes the first shift

| What gets in the way today | What changes for the newcomer | What would show the change is helping |
| --- | --- | --- |
| The classroom finishes before elves know their hall. | Each intake receives hall-specific guidance at the start of its first shift. | The sheet is available at intake, and anonymous feedback indicates that people can find answers to common first-hour questions. |
| Common questions interrupt the veteran who is teaching or setting up. | Newcomers use the sheet or card for approved routine questions. They still go to the setup lead for judgment and supervised work. | Marks for the same routine questions fall on comparable benches, and newcomers still seek help when unsure. |
| The wiki is unavailable on the floor, and current cards may be hard to read or available only in English. | The same approved answer is available on paper, with human-reviewed translations and a visible referral when it cannot safely answer the question. | Mock-bench tests show that the printed reference can be found, understood and used correctly. Language coverage shows where the hall still needs reader support. |
| Changes reach the whiteboard or the next lead before the old printed card comes down. | The hall can withdraw a specific answer, identify every posting location and tell the incoming shift what changed. This starts when the hall learns of the change, which today happens at the station with no notice beforehand (`HAL-17`, `BRA-15`). | Spot checks find the current edition in use, and withdrawal drills verify that the affected cards come down and the next shift gets the note. |

The expected result is earlier independence on **agreed routine tasks**. The brief wants every returning elf ready from the first day (section 9). The pack does not deliver that for a returner in a new hall, who gets the same sheet as a first-season elf. The first-hour walkthrough, hands-on demonstration and qualified judgment remain part of the hall’s onboarding. If newcomers receive and can use the pack but routine questions stay flat, check whether the shortlist reflects the work they actually do. If questions fall while mistakes increase or people stop asking for help, the pilot has failed its safety and help-seeking checks. [Electronics interviews](interviews/electronics.md) · [Business hypothesis and safeguards](../gate-1/business-statement.md#3-our-hypothesis)

### From the tally to the bench

```mermaid
flowchart TD
    subgraph Office[Before the season, off the floor]
        Sources[Hall tally, wiki and course materials] --> Author[Lead groups questions and checks sources]
        Author --> Draft[Veteran reviews the draft]
        Draft --> Review[Hall confirms the answer or referral]
        Review --> Language[Language reader checks the translation]
        Language --> Print[Setup lead prints and posts the edition]
    end
    subgraph Floor[First shift and daily work]
        Print --> Sheet[First-morning sheet and bench cards]
        Sheet --> Cue{What does the entry say?}
        Cue -->|Routine answer| Action[Newcomer uses the confirmed guidance]
        Cue -->|Referral or uncertainty| Help[Newcomer asks the setup lead]
    end
    Sheet -->|Wrong card or floor change| Withdraw[Hall withdraws or corrects the entry]
    Withdraw --> Handover[Removal list and next-shift note]
    Withdraw -->|Correction| Draft
```

**Demo journey.** Start with a card the senior technician has seen newcomers read: what goes in which battery tray (`HAL-38`). Questions about trays recur on his tally (`HAL-19`). The app groups differently worded versions of the question and shows two sources that give different tray layouts. A veteran gives the layout. The confirming role resolves the source conflict and approves the layout as the routine part. A part that is damaged or fits no tray goes to the setup lead. A language reader who knows the station approves the translation (`SAG-36`), and the lead prints the sheet and card. At the mock bench, the newcomer fills the right tray from the card and takes a part that is not on the list to the lead. The same question carries into the withdrawal example: a tray layout changed with a board revision the last time a card changed in Electronics (`HAL-34`). Three limits apply. The technician expects newcomers to ask him the first time anyway, and the sheet to cut repeat asks (`HAL-36`). He could not point to a clean case of a newcomer using a card unaided (`HAL-38`). And on one morning three benches asked about a board revision although a card was already at the bench, because it was hard to find (`HAL-01`), so the mock bench also tests where the card hangs. The example uses fixture instructions until the hall has checked the wording. [Evidence register](../evidence/findings.csv)

The teammate’s version traces reject logging. The Gate 1 technical draft traced it too until 11 December. It then traced the board revision, and since the design-review round it traces what goes in which battery tray, because the senior technician would never put the board revision on a card (`HAL-37`). This copy now does the same. This copy uses reject logging as the example of a gap. Neither the senior technician nor the head of Workshops could say who enters a reject or where, and rejects go to a FORGE terminal away from the bench (`HAL-16`, `HAL-25`, `BRA-07`, `BRA-15`). Until the hall confirms that route, “How do I log a reject?” prints “ask the setup lead” and appears on the hall view as unanswered. [Traced journey in the technical draft](../gate-1/technical-solution-overview.md#one-question-traced-from-start-to-finish)

### What can appear on paper

The app decides what to print for each question on every new edition or reprint. The same rule governs the sheet and bench card. The confirming role owns the decision about whether the question is routine and whether the answer is current. Translation review applies to the current source version.

```mermaid
flowchart TD
    Entry[Question in the selected edition] --> Eligible{Routine answer confirmed and in date?}
    Eligible -->|No| Refer[Print ask the setup lead with no steps]
    Eligible -->|Yes| Locale{Requested translation approved for this version?}
    Locale -->|Yes| Translated[Print the approved translation]
    Locale -->|No or source language requested| Original[Print the approved source-language line]
    Locale -.->|Translation missing or outdated| Gap[Show translation gap to the lead]
    Change[Answer withdrawn or review date passes] --> Future[Future prints show the referral]
    Change -->|Withdrawal| Swap[Take-down list and next-shift announcement]
```

At the mock bench, the paper should make three adjacent answers easy to distinguish. “Where are the spare trays?” can show a hall-confirmed location. “What goes in which tray?” shows the confirmed layout and sends a part that is not on the list to the setup lead. “Which revision is this board?” shows where to read the revision and sends what it means to the setup lead (`HAL-37`). “Is this board a reject?” and “How do I log a reject?” both route to the setup lead: the first is a judgment, and nobody has confirmed the route for the second. Verify the location, the wording and the steps with the hall before using them on the floor.

## What the model is for

One hall with a tally could write its sheet by hand, and the demo shows the whole journey with the model switched off. The model helps the people who write the pack. It is no part of what a newcomer uses. It does four jobs.

| Job | Without the model | Where the demo shows it |
| --- | --- | --- |
| Find a hall’s questions in free text where no tally exists | Someone reads the survey comments and incident descriptions and groups them by hand. No hall outside Electronics writes its questions down (`BRA-14`). | Question groups scored against the answer key |
| Check a question against existing wiki pages and slides | The confirming role searches The Hollow by hand, where older pages rank high (`PIP-02`). | Planted out-of-date and contradicting pages |
| Turn a veteran’s typed or spoken answer into numbered steps | The veteran writes the steps. | A draft the veteran corrects |
| Translate, then translate back to mark a shift in meaning | A reader translates every line. | Planted translation errors |

Report the misses and the false flags for each job, as well as the catches. If a job does not save its author time on the fixtures, leave it out of the build.

## User stories

1. As a newcomer, I want my hall’s sheet on my first morning so that I can find my bearings before starting routine work.
2. As a returner assigned to an unfamiliar hall, I want the same first-morning guidance so that I can learn local procedures and locations.
3. As a same-hall returner, I want to see what changed since last season so that I can notice a change to equipment or guidance before acting.
4. As a newcomer, I want a readable paper card in a language I understand so that I can use it at the bench while wearing gloves.
5. As a newcomer, I want the card to say when to ask the setup lead so that I can get help with an uncertain revision, an unconfirmed answer, or a supervised task.
6. As a newcomer, I want to flag a wrong or unclear card anonymously so that the hall can check it.
7. As a setup lead, I want to group variants of the same question and edit the shortlist so that it reflects what my newcomers actually ask.
8. As a setup lead without a tally, I want candidate questions from authorized sources with their hall or department scope visible so that I can choose what to investigate.
9. As a setup lead, I want to see how much of the tally is eligible for routine guidance so that I can judge whether a pack is worth the effort.
10. As a veteran, I want to give an answer in protected off-season time and review the draft myself so that I can correct it before it reaches reviewers.
11. As a veteran, I want to type my answer or volunteer to dictate it so that contributing is practical and any recording is discarded after transcription.
12. As the hall’s confirming role, I want to see source passages, dates, ownership and conflicts so that I can determine what applies at our benches.
13. As the hall’s confirming role, I want to record my classification and resolve conflicts before approval so that the pack directs supervised work to the setup lead.
14. As a language reader, I want to see the approved source line, translation, and flagged meaning shifts so that I can confirm that warnings and referrals retain their meaning.
15. As a setup lead, I want to know which lines still lack approved translations so that I can plan a usable first-morning handout.
16. As a setup lead, I want to print the sheet, cards and removal list together so that I can put up the right edition and take down superseded copies.
17. As the hall’s confirming role, I want to withdraw an answer immediately after a floor change or report so that new copies refer workers to the setup lead.
18. As an incoming shift lead, I want a list of cards and stations affected by a withdrawal so that I can remove old copies and announce the change to workers who already have a sheet.
19. As the hall’s confirming role, I want to see expired, flagged and unanswered questions so that I can renew useful entries and retire obsolete ones.
20. As an IT or Workshops reviewer, I want to see the sources a hall has marked wrong so that I can fix the underlying guidance. A hall’s open gaps reach Workshops only as the hall releases them, so that the list does not become a number held against a hall (`BRA-17`).
21. As an Elf People or Works Council reviewer, I want to inspect data flows and proposed hall-level reporting so that I can assess access, retention and re-identification risk.

## Implementation decisions and acceptance criteria

| ID | Requirement and observable acceptance |
| --- | --- |
| R1 | **Find questions.** Prefer the anonymous hall tally, imported as a transcription that gives each question in words. A raw mark does not identify its question without the technician’s walkthrough (`HAL-26`). For halls without one, use approved incident descriptions at hall level and survey comments at department level. Preserve the source scope in counts and provenance. Let leads merge, split or remove proposed groups. Validate import schemas, map names through a reviewed lookup, and report unknown names for review. The hall view shows limited coverage when the leading questions are mostly hands-on. |
| R2 | **Check sources and capture answers.** Surface relevant passages from The Hollow and course slides with the date, owner and source reference. The sample holds the text of about 200 of the 9,000 pages (`PIP-03`), so passages come from those pages and the rest are checked on index fields only. Flag age, missing owners and duplicates from metadata, and show possible disagreements for review. Keep a typed or voluntarily dictated answer as a draft until the veteran has reviewed it. Discard audio after transcription. Dictation is a recording, so it stays switched off for real veterans until the Council has agreed consent, audience, use and retention (`EIR-06`). |
| R3 | **Confirm or refer.** The authorized confirming role records the hall, role, confirmation date, review date and version. An unresolved contradiction blocks confirmation. Ask for a second confirmation when the role changes an AI proposal from hands-on to routine. Print steps only for a current, confirmed routine answer. Hands-on, draft, unanswered, expired, withdrawn and unresolved items print “ask the setup lead” without steps. Use that same rule in both paper formats. |
| R4 | **Review translations.** Use approved language counts to prioritize translations. No count by language exists yet, and the planned one merges small groups as “other” (`SAG-23`, `SAG-28`), so until it arrives the setup lead chooses the languages. Schedule a reader’s review as counted time, because regular unpaid translation by colleagues is a fairness concern for the Council (`EIR-11`). Back-translate and flag changes in meaning for a human reader. A localized line prints only with approval for that source version. Otherwise print the approved source-language line and surface the gap to the lead. A changed source line requires fresh approval of its translation. |
| R5 | **Publish and hand over.** Generate a first-morning sheet and glove-readable bench cards with hall, edition and dates. Take the same-hall change summary from the setup lead’s notes in the first season, and propose it from edition history after that. Record where each card hangs, and list superseded cards and stations for physical removal. Withdrawing an answer immediately changes future output to a referral and produces a note for the next shift covering removal and already-distributed sheets. A review date passing has the same effect on answer eligibility. A paper report records only that a card was flagged, without retaining its text, shift or time. |
| R6 | **Keep authoring and paper usable during failures.** Put all model calls behind one gateway. Treat source passages as data, enforce response schemas, and discard incomplete, refused or malformed outputs. Manual authoring, review, publication and withdrawal work with the model unavailable. A published sheet or card can be used without the app, model or network. |
| R7 | **Protect worker data.** Store halls, questions, source references, approvals, translations, editions and posting locations. Authenticate authors and reviewers, and show approval by role on paper. Keep worker identifiers out of the workflow, discard raw employee comments after processing, and suppress small groups according to the Council-approved threshold. Exclude individual readiness, reader activity and productivity records. Use read-only exports and send only synthetic text to an external model for the demo. Production hosting defaults to the North Pole data centre. The head of IT said any new tool runs there (`PIP-14`). The Data Protection Officer’s written approval covers family data, which the app does not hold (`HEL-01`), and the head of IT would not expect it to be the gate for a page without family data (`PIP-15`). IT security is his, so treat an external model as needing IT’s written clearance. The use of real employee text with any model requires Elf People and Council review, and IT must clear model use for real hall instructions. |

The branch proposes a TypeScript web app, a relational store, print-ready output and a replaceable model gateway. The stack and model choice are team decisions. The publication rules apply independently of the model. The reviewed data flow, permissions and retention rules are prerequisites for real data. [Architecture and data rules](../gate-1/technical-solution-overview.md#architecture) · [Company constraints](../findings/docs/02-company.md#6-policies-and-constraints-that-apply-everywhere)

## Success measures

The hackathon tests whether the product produces usable paper, handles conflicting or missing evidence, routes supervised work correctly and keeps obsolete answers out of new editions. The October 2027 pilot tests whether that workflow helps in a real hall. Report synthetic demo results with the number of cases tested and the number that met each criterion. Establish the pilot baseline from comparable benches, time windows and tally rules after Works Council review. [Business draft, §4](../gate-1/business-statement.md#4-how-we-will-measure-success) · [Council evidence](interviews/people-wiki-council.md#eira-lund)

### Pilot outcomes and safeguards

| Measure | How to collect and compare | Proposed interpretation |
| --- | --- | --- |
| **Repeated routine questions** | The hall classifies the original tally with the setup lead, freezes the agreed list for the comparison, and uses the same marking rules on the same benches and comparable shifts. Report marks and the number of bench-shifts observed where that exposure is available. | Aim for 50% fewer marks in comparable observation windows. Use the rate per observed bench-shift to check whether a drop in marks tracks a change in observation coverage. The reported 70% describes the concentration of all common questions, including supervised work. |
| **Time to routine independence** | The setup lead agrees a bounded set of routine tasks and what safe independent work looks like before the comparison. Record a single milestone in elapsed shifts or weeks for when at least half the intake can do those tasks without someone beside them. Include first-season elves and returners new to the hall. | Aim to halve the time against a baseline for the same routine tasks, which the hall has yet to set. The recalled two weeks is planning context. Keep any observations about an individual out of the system, and publish no sequence of headcounts for an intake. Put to the Council chair alone on 11 December, this measure was not accepted as described. She said the hall and intake level is right, but a lead deciding elf by elf who works alone is an assessment of individuals even when nothing is written down, and she wants that judgment removed from how the figure is reached (`EIR-19`, `EIR-20`). She had earlier called a veteran declaring a successor ready an individual assessment, and asked who decides when a person is counted in a count of who can run a station (`EIR-15`). She also warned against cohort counts compared shift after shift (`EIR-07`). If the milestone is refused, the mock-bench result and the question rate carry the claim. |
| **Early leaving** | Elf People reports the share of first-season starters leaving within three weeks using the same denominator and missing-data rules in the baseline and pilot. | Aim for a lower share than Electronics’ own prior-season baseline once the data is usable. The early-leaving field is often blank today (`SAG-23`). The reported 14% was NPE-wide. Interpret changes alongside other staffing and production conditions. |
| **Reported incidents and mistakes** | Elf People compares reported incidents in newcomers’ first three weeks in the hall, with the same incident definitions and a comparable intake and observation window. Document missing start-week data and changes in reporting coverage. Check separately for mistakes related to guidance at the pilot benches if Workshops has an approved measure. | Require no increase in reported incidents against the comparable baseline for the pilot’s safety check. Investigate mistakes or other adverse signals even if the hall incident total is stable. A small or incomplete comparison leaves safety unresolved. The only figure today is NPE-wide: about 58% of roughly 190 reported incidents, which is about 110. Neither Workshops nor Quality has checked it (`SAG-08`, `BRA-13`, `TOV-01`). |
| **Help-seeking when unsure** | Use a short voluntary anonymous check-in and the setup lead’s group-level account. Ask whether workers know whom to ask and whether they still ask when a card is unclear, missing or refers them. | Require both sources to support that newcomers still seek help. Treat fewer questions alongside reluctance to ask as a failed safeguard. |

### Optional measures that explain the outcome

Select the measures that answer a decision the hall needs to make. Agree definitions and reporting thresholds before the pilot. The table proposes measures for review and leaves numerical thresholds open until the hall has a baseline. Each can be collected through a paper exercise, approval records or existing approved aggregate data. A new measurement dashboard is outside the hackathon build.

| Question | Measure and source | What it helps decide |
| --- | --- | --- |
| Is there enough routine work for a pack to help? | **Addressable share.** Divide marks for questions classified as safely answerable on paper by all marks in the reviewed shortlist. The hall expert classifies against the original tally. Record unclassified marks separately. | Decide whether to proceed, narrow the content or redirect effort to hands-on practice. |
| How much of that work is actually covered? | **Published coverage.** Divide marks represented by current, confirmed routine entries by the marks classified as answerable on paper. Use the same frozen tally shortlist and the edition released for the pilot. | Prioritize high-frequency answers still blocked by missing sources or approval. |
| Did people receive usable paper? | **First-morning availability.** Count planned intakes where the current sheet was available at shift start, out of all pilot intakes. **Language coverage.** Count approved lines out of required lines for each pilot language using edition data, with referrals and warnings visible in the review. | Separate distribution problems from language gaps and identify where the hall needs a reader or another way to explain the content safely. |
| Can people use it at the bench? | **Find, understand and act.** In an opt-in mock-bench exercise, count routine scenarios completed with the correct reference and uncertain scenarios correctly referred. Record time to find the answer or handoff only across scenarios for document evaluation. Retain the issue with the sheet or card and aggregate scenario results. | Improve wording, layout or where a card is posted before interpreting repeat-question counts. |
| Did an obsolete card really come down? | **Physical freshness.** Count posting locations showing the current edition out of locations checked. For withdrawal drills, measure elapsed time from withdrawal to verified removal and next-shift handover. Record by card or location in the operational check, with no worker identifiers. | Find where the take-down process breaks. Fix the physical handover if digital withdrawal succeeds while old cards stay up. |
| Did veteran time move toward hands-on coaching? | **Coaching workload.** Compare rough hall totals for routine questions and hands-on coaching in equivalent windows if Workshops and the Council approve a group-level collection method. Separately record scheduled aggregate hours for capture, review and translation. | Check whether routine help fell, hands-on teaching still has time, and the hall can afford to maintain the pack each season. |

### How to read the pilot results

```mermaid
flowchart TD
    Ready[Check addressable share and published coverage] --> Reach[Check first-morning availability and languages]
    Reach --> Use[Check whether workers can use the sheet and cards]
    Use --> Outcomes[Compare routine question rate and group independence milestone]
    Outcomes --> Safety{Safety and help-seeking safeguards hold?}
    Safety -->|Yes| Decision[Review outcomes and maintenance effort before expanding]
    Safety -->|No or evidence incomplete| Investigate[Investigate before treating the drop in questions as success]
```

For example, **illustrative numbers only**, 120 marks in 60 observed bench-shifts is 2.0 marks per bench-shift. A pilot with 60 marks in 40 observed bench-shifts gives 1.5 per bench-shift. The raw marks fell by 50%, while the observed rate fell by 25%. A comparison like this still needs the lead to check whether the benches, shifts and intake are similar enough to interpret the difference.

Report base counts, denominators, missingness and the period for each usable result. Keep raw tally sheets in the hall and release only approved season totals. Suppress small groups and avoid sequential or overlapping releases that could expose someone. Use the same hall-level or approved bench-group design for comparison and feedback. If the pilot lacks a credible baseline, use the result to improve the pack and establish the next comparison. [Business draft, §4](../gate-1/business-statement.md#4-how-we-will-measure-success) · [Council discussion of successive counts](interviews/people-wiki-council.md#eira-lund)

## Testing decisions and demo release criteria

- Test the main journey through the authoring workflow to the actual print output. Verify the approved routine entry, safe handoff, readable layout and version stamps at a mock bench. Repeat the journey using manual authoring with the model switched off.
- At the publication boundary, exercise missing approval, unresolved conflict, hands-on classification, expired review date, withdrawn answer and pending or invalidated translation. Require zero printed hands-on steps or unconfirmed lines. Simulate a revision change and verify the removal list, shift note and updated printed referral. Test that dispositions remain consistent across the sheet and bench card.
- At the import and gateway boundaries, test inconsistent hall names, unknown mappings, department-only survey data, small groups, excluded worker identifiers, misleading instructions embedded in source text, and failed or partial model responses. Check that stored and exported data follow the approved shape.
- Generate schema-matched fixtures for the five organizer datasets and the anonymous tally. Keep the generator and answer key outside the application. Use one fixture with mostly routine leading questions and one with mostly hands-on leading questions. Report counts and denominators for planted stale and conflicting sources detected, hands-on items misclassified by the model, referrals printed correctly, and planted translation errors flagged. Report false flags beside each count, so that a tool that flags everything does not score well. Label every fixture result synthetic. The branch contains demo proposals and evidence tables to use as prior art for scenarios. [Synthetic data and failure scenarios](../gate-1/technical-solution-overview.md#ai-failure-scenarios-and-how-we-test-them)
- For judging, open with two first actions: the setup lead’s in the app and the newcomer’s at the bench. The repository’s summary of the rubric asks for a journey from the worker’s first action, and the newcomer never touches the software, so check the wording on the organisers’ slide. Show the live journey, an in-season withdrawal, the model-off path and the low-coverage fixture. Bring the pilot hypothesis, test evidence and concrete examples of AI-assisted delivery checked by teammates. Record where evidence, reviewer feedback or a test changed the work. [Final judging rubric](final-demo.md)

## Out of scope

- Floor devices, a worker-facing app or kiosk, and AI answers during a shift.
- Hands-on training replacement, succession certification, and worker readiness or performance records.
- Changes to ElfHR rostering, classroom duration, shifts, or core system integrations. A same-hall changes sheet requires no roster access in the app.
- A near-miss reporting platform, non-production departments, multi-hall rollout in v1, and euro or December overtime savings claims.

## Further notes and pilot decisions

| Decision | Who and when |
| --- | --- |
| Decide whether the pack covers enough meaningful routine questions, and select the pilot benches and comparable baseline | Workshops and Electronics setup lead. Obtain and classify Halvard’s tally with a hall expert before committing to the pilot. Confirm the real reject workflow, the upstream revision notice and how each shift removes obsolete cards. |
| Appoint the confirming role, agree the handover and allocate veteran time | Workshops and Quality, with Mrs. Claus resolving cross-department ownership after the January retrospective. Nobody has been given the job. Asked alone, the senior technician said a wrong card falls to him because he is the one who sees it, and the head of Workshops said that naming an owner is not his call and that giving the job to a hall lead takes hours out of a station (`HAL-34`, `BRA-20`). In an earlier group conversation both gave blame as the reason, and neither repeated it alone (`HAL-29`, `BRA-16`). Quality has not taken the cards on (`TOV-02`, `MRS-01`). The technician named what an owner needs: experience at the station, notice of a revision before it arrives, and protected time outside October (`HAL-29`). The Council asks that the role never becomes one blamed individual (`EIR-14`). Without the role, every line prints “ask the setup lead”. Allocate counted capture time during March–August evergreen production. Confirm how the hall distributes the sheet after rostering. |
| Approve measurement, data and language review | Bring the collection design, group threshold, access, retention, consent for dictation, and role audit trail to the Works Council and Elf People in January. Keep feedback voluntary and pilot measures out of employment decisions. Confirm release and permitted use of the 2025 Elf People extract and any preferred-language counts before relying on them. IT reviews hosting and model use. The hall and Elf People identify the pilot languages and qualified readers before print rollout. [Session 03, Q3, Q16 and Q23](../findings/session-03.md#2-transcript-verbatim) |
| Fund and schedule the pilot | Identify the budget owner for February planning. Spending under €50,000 has no named owner today (`EDW-01`). Cost the application, model usage and counted veteran time. New spending over €50,000 requires CFO approval. Prepare content over the summer for October 2027. |

Gate 1 requires the finalized business statement and technical solution overview in the assigned company GitLab repository over the VPN by **Monday, 14 December 2026, 18:00 Kyiv time**. This PRD supports those two deliverables and is not one of them. This copy disagrees with the Gate 1 drafts on three points that should be settled in the drafts. The business statement reports the tally as one rate for the hall, as the Works Council chair asked (`EIR-21`), while this document still uses a rate per observed bench-shift. The overview lets Workshops read the hall view, and this copy releases a hall’s gaps to Workshops only as the hall chooses. The overview takes “what changed” from edition history alone, and this copy has the lead write it in the first season. Three earlier differences were settled on 11 December: the drafts dropped “never worked in”, both documents now trace the battery tray card, and the overview says its first version serves one hall. [Gate 1 submission checklist](gate-1.md#before-the-deadline)

Evidence references use the current CSV register of 183 findings across 34 sessions. The workbook contains 95 of those findings from the Session 01 checkpoint. The four solo follow-ups are available in the branch as indexed findings, with exact wording held in the signed-in team history. [Evidence notes](../evidence/README.md)
