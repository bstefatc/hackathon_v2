# Challenge F · Technical solution overview

Team Candy Cane Crew · Gate 1 · Draft for team review, 10 December 2026, revised 11 December

> **Superseded draft.** Written for one earlier idea, the First-Morning Pack, before the findings table was audited and merged on 11 December 2026. The team has not reviewed or adopted it. Finding codes still resolve, but 75 of the rows they point to were corrected afterwards, so check a row in [`knowledge/findings.csv`](../knowledge/findings.csv) before reusing a sentence. Rewrite this document from [`proposals/`](../proposals/README.md) once the team settles a proposal.

> **Proposed merge, not yet agreed by the team.** This draft presents the First-Morning Pack as the first phase of the [Station Coverage Hub](../proposals/earlier-options.md#9-combined-platforms-station-coverage-hub-and-option-4), a wider concept drawn up by a teammate. The passages that the merge adds are the first sentence of "What we will build", the list of what the store holds under "Data and privacy", and the sections "Data model" and "Roadmap: the Station Coverage Hub".

This document builds on our business statement. The user is a seasonal elf in the first weeks in a production hall that is new to them, called a newcomer here. The pilot hall is Electronics. Success is measured for a hall and never for an elf. Codes in square brackets refer to our evidence table of stakeholder findings.

## What we will build

The First-Morning Pack is the first phase of the Station Coverage Hub. It is a small web application that a hall's setup lead and veterans use away from the floor. Its output is paper: a first-morning sheet for every newcomer and cards for the bench. It turns the questions a hall's newcomers ask every year into answers the hall has confirmed and dated, in the languages its newcomers read, and it keeps those answers current as the hall changes.

Two rules shape the design:

1. **A newcomer never needs the application.** Electronics benches have no screens and phones stay in lockers [HAL-10], so what reaches the bench is printed text.
2. **A model never has the last word.** AI works before the season, on drafts. A person confirms every line before it can be printed.

One hall could write its sheet by hand in an afternoon. The software does what a hall cannot do by hand: find the questions where nobody kept a tally, compare them with what NPE already says, keep every answer in date, and produce each edition in several languages. What NPE already says is the index of about 9,000 pages in The Hollow and 120 course slides. Full text is on offer for only about 200 of those pages, and IT could not say how they were chosen [PIP-03], so for most pages the tool can flag age, a missing owner and duplicates, and cannot compare the content. The first version serves one hall. The same work repeats in each of the six production halls. With real data, the comparison against The Hollow waits for the data officer's review, described under data and privacy.

### Why not ask veterans to write pages in The Hollow

A veteran could write the same answers as wiki pages. Four things would still be missing.

- **Reach.** Electronics benches have no screens and phones stay in lockers [HAL-10]. One fourth-season elf last used The Hollow on the classroom tour [MIR-08]. A page helps a newcomer only after someone prints it, posts it and takes the old copy down.
- **Upkeep.** A page has no field for station, revision or language [PIP-07]. A report of a wrong page goes to IT and waits if the page has no owner, and pages are not reassigned when their owner leaves [PIP-12]. Whether a hall lead can edit a page directly is unconfirmed [PIP-09]. In the 2025 audit 61% of pages had not been edited for three years [PIP-01]. The audit measured age and ownership, and did not test whether a page is still right.
- **Which pages to write.** Only one technician kept a record of what newcomers ask, and no hall outside Electronics writes the questions down [HAL-03, BRA-14]. Elsewhere a veteran has to guess.
- **Language.** A veteran writes in one language, and about 30% of new seasonal elves have a first language other than English or German [SAG-07].

One obstacle applies to a wiki page and to our pack alike: nobody has been given the job of keeping station cards current. A wrong card falls to the technician who notices it. The head of Workshops could not say who owns the cards and said that naming an owner is not his call [HAL-34, BRA-20]. He did say what the role needs: hours on the roster outside October, years at the stations, a place in the hall's plan, and the say to pull a wrong card the same day [BRA-23]. In a group conversation the technician added notice of a revision before it arrives [HAL-29]. Our confirming role depends on NPE naming someone and granting those.

Most of the difference is therefore process: a confirming role, a review date, counted time and paper at the bench. The tool enforces that process. It cannot print an answer that is unconfirmed or past its review date, and it lists the cards to take down. Where a hall marks a Hollow page as wrong, the hall view shows that to IT. Today such a report has no formal route, and it waits if the page has no owner [PIP-12].

## One question, traced from start to finish

The example is a card the technician has seen newcomers read: what goes in which battery tray. It hangs beside the trays [HAL-38]. Questions about trays come back on his tally every season [HAL-19], and he and a seasonal elf each told us that paper can carry where things are and answers that do not change [HAL-38, MIR-20]. The details below are illustrative, and in the demo they come from synthetic data.

Before the season, away from the floor:

1. **Find.** The question is on the Electronics list because many tally marks fall on it.
2. **Check.** The tool shows the setup lead what NPE already says about it: two pages in The Hollow and one course slide. One page has not been edited for five years and has no owner, and the two pages give different tray layouts.
3. **Capture.** A setup technician gives the answer in their own words, and the setup lead types it in without the technician's name. Dictation is a later option that the Works Council has not been shown.
4. **Draft.** The model writes the answer as a short list of trays and contents and asks about the tray the technician left out. It proposes "routine" for the layout and "hands-on" for deciding what to do with a part that is damaged or fits no tray.
5. **Confirm.** The hall's confirming role settles the disagreement flagged in step 2 and reads the draft. The layout becomes a confirmed answer with a date and a review date. The damaged or unlisted part becomes "bring it to the setup lead".
6. **Translate.** Both lines are translated into the hall's languages. A reader of each language who knows the station confirms them [SAG-36]. The hall keeps a short list of its floor words, such as bench, batch and reject, because a general translation gets them wrong [MIR-21].
7. **Publish.** The tool builds a new edition of the Electronics pack and lists the cards from the previous edition that have to come down.

On the first morning, at the bench:

8. Each newcomer gets the sheet at the start of the shift.
9. A newcomer holds a part and is unsure which tray it goes in. The card hangs beside the trays and reads: "Which tray? Match the label on the part to the list, rows 1 to 4. Not on the list, or damaged? Do not guess. Ask the setup lead."
10. The newcomer fills the right tray without calling a veteran over, and takes a part that is not on the list to the setup lead.

Steps 8 to 10 call no model and need no network. How the sheet reaches each newcomer is for the hall to settle. Rosters already go to the halls as PDFs (brief, section 3), so the sheet can travel with them.

Three limits apply. The technician expects six newcomers on a first morning to ask him anyway, and the sheet to cut the third time he is asked and not the first [HAL-36]. He could not point to a clean case of a newcomer using a card unaided. The cards he has seen read hang at the exact spot [HAL-38], and on one morning three benches asked about a board revision although a card was there, because it was hard to find [HAL-01]. So the mock bench also tests where the card hangs and whether it can be read at arm's length. And a tray layout can change with a board revision, as it did the last time a card changed in Electronics [HAL-34], so this answer is one the withdrawal step has to cover.

We first traced the question "which revision is this board". The technician would never put it on a card. A card can say where to read the revision, but a card that says what a revision means is wrong the day a new batch arrives, and someone solders to the wrong spec [HAL-37]. In the pack that question prints where to look and "ask the setup lead".

The sheet itself follows what one seasonal elf said would make her read it: two sides of paper, safety at the top, the hall's practical things, and where to find the setup lead on each shift. She would stop reading a sheet that says "ask the setup lead" many times without saying who that is, and one wrong answer would cost her trust in all of them [MIR-19]. Gaps are therefore grouped under one line and not repeated.

## Architecture

```mermaid
flowchart TD
    subgraph SRC["Inputs (synthetic in the demo)"]
        TALLY["Hall question tally"]
        SURVEY["Exit survey comments and incident descriptions"]
        WIKI["The Hollow pages and course slides"]
    end

    subgraph APP["First-Morning Pack (web application, used away from the floor)"]
        FIND["1 · Find the hall's questions"]
        CHECK["2 · Check what NPE already says"]
        CAPTURE["3 · Capture the hall's answer"]
        CONFIRM["4 · Confirm and date"]
        TRANSLATE["5 · Translate"]
        PUBLISH["6 · Publish an edition"]
        VIEW["7 · Hall view"]
    end

    MODEL["Language model, behind one gateway"]
    VET["Veteran"]
    ROLE["Hall confirming role"]
    READER["Reader of each language"]
    PAPER["Paper: first-morning sheet and bench cards"]
    NEWCOMER["Newcomer at the bench"]

    TALLY --> FIND
    SURVEY --> FIND
    WIKI --> CHECK
    FIND --> CHECK --> CAPTURE --> CONFIRM --> TRANSLATE --> PUBLISH --> PAPER --> NEWCOMER
    CONFIRM --> VIEW
    VET --> CAPTURE
    ROLE --> CONFIRM
    READER --> TRANSLATE
    NEWCOMER -->|flags a wrong card| ROLE
    MODEL -.-> FIND
    MODEL -.-> CHECK
    MODEL -.-> CAPTURE
    MODEL -.-> TRANSLATE
```

The model takes part in four steps, shown by the dotted lines. It takes no part in confirming, publishing or anything the newcomer does. The line from the newcomer back to the confirming role is the paper slip described under "Keeping the pack current".

| Step | Reads | What the model does | What the code enforces | Who decides |
| --- | --- | --- | --- | --- |
| 1 · Find the hall's questions | The hall's tally. Where there is none, incident descriptions, which carry the hall, and exit-survey comments, which carry only the department | Groups questions that are worded differently or written in different languages | Counts by hall, or by department for survey comments. Hides small groups and reads no elf key | The setup lead merges, splits or removes questions |
| 2 · Check what NPE already says | The Hollow index and page texts, course slides | Finds the passages that bear on a question and points out where two disagree | Flags age, a missing owner and duplicates from the index fields, without the model | Nobody. This step informs the next ones |
| 3 · Capture the hall's answer | A veteran's own words | Writes numbered steps, asks about gaps, proposes "routine" or "hands-on" | Keeps the result as a draft that cannot be printed, and stores no author's name | The veteran corrects the draft |
| 4 · Confirm and date | The draft and the flags from step 2 | Nothing | Records hall, role, date, review date and version. Refuses while a flagged contradiction is unresolved | The hall's confirming role |
| 5 · Translate | Confirmed text, and the hall's counts of preferred language from ElfHR. Elf People has not produced those counts yet [SAG-28] | Translates, then translates back and marks where the meaning shifted | Prints a line in a language only after a reader has confirmed it. Until then prints it in the source language | A reader of that language who knows the station |
| 6 · Publish an edition | Confirmed entries that are in date | Nothing | Builds the sheet and the cards, stamps hall, edition and dates on each, and lists the cards to take down | The setup lead prints and posts |
| 7 · Hall view | Everything above | Nothing | Shows which questions are confirmed, past review or unanswered, and which source pages the hall has marked as wrong | Workshops, the hall and IT read it |

A same-hall returner's first-day questions are about changes nobody announced [MIR-17]. The sheet therefore also lists what changed since the previous season, taken from the edition history without a model.

## Data model

We take the Hub's objects for a station, a card, a board revision, a recurring question and an owner role, and its rule that an owner is always a role and never a named elf. The table shows, for each object, which of its fields phase 1 uses, which wait for a later phase, and what the pack adds.

| Hub object | Fields phase 1 uses | Fields that wait | What the pack adds |
| --- | --- | --- | --- |
| **Hall** | Name, department, hall lead role, shifts, stations. Languages for the hall as a whole, once Elf People produces the counts [SAG-28] | Capacity. Incident and near-miss counts | Nothing |
| **Station** | Hall, station type, current board revision, current card versions, owner role, last and next review date, open recurring questions, status | Target coverage, coverage count and coverage status (phase 3). Near-miss notes (open point below). Transfer sessions (phase 3). Criticality, risk class and capacity are not needed yet | The places where each card hangs, for the take-down list |
| **Card** | Station, version, status, linked board revision, languages, author role and reviewer role, dates issued, printed and placed, reason for change | Nothing | Two more statuses, withdrawn and past review. A review date. A mark for a hands-on question, which prints a referral and no steps. One confirmation for each language. The source pages it was checked against |
| **Revision** | Station type, from and to version, deciding role, effective date, stations affected, date the notice was sent, date the correct card reached each station | Nothing | Nothing. No notice reaches the hall today [HAL-17, HAL-35], so the record starts when the hall learns of a change, and the notice date is often empty |
| **Recurring question** | Station or hall, question text, times asked this season as a tally for the hall, answer, linked card. The asker is never recorded | Nothing | The grouped wordings of one question. The kind the model proposed and the kind the owner role confirmed |
| **Owner role** | Name, stations owned, time allocated, whether the holder has stood at the station | Nothing | The say to withdraw a card the same day [BRA-23]. This is the confirming role of the rest of this document |
| **Council policy** | Minimum group size, retention periods, views allowed for each role, and the right to say no to the tally and the mock bench [EIR-22] | Opt-out rules for records about an elf, which phase 1 does not hold | Nothing |

Three things the pack needs are not in the Hub's model: the first-morning sheet, the edition that ties a sheet and its cards to one date, and a translation with its own confirmation by a reader.

What a newcomer sees is still decided by the three print states described below. The Hub's card statuses of draft, current and superseded are not enough for that, which is why the pack adds withdrawn, past review and the hands-on mark.

Phase 1 holds none of the Hub's objects about an elf: no elf record, placement, return preference, station history or course track. It also holds no transfer sessions and no knowledge items.

**Open point for the team: near-miss notes.** The Hub puts them in its first phase. A near-miss note is free text about an event at a station, and this design stores no free text because it can point to a person [EIR-07]. In a group conversation the Council chair called stations and cards "equipment, not elves" and accepted anonymous near-miss notes if shift timing and a single station cannot identify anyone [EIR-14]. Workshops has no near-miss form today [BRA-15]. We have left the notes out of phase 1 and have not ruled them out.

## What happens when there is no trustworthy answer

Every question in a pack is in one of three states, and the code decides which:

- **Confirmed and in date.** The answer is printed.
- **Hands-on.** The pack prints "ask the setup lead" and no steps.
- **Anything else.** A question with no answer, a draft, a withdrawn answer, an answer past its review date or an unresolved contradiction is printed as "ask the setup lead" and appears on the hall view as a gap.

A confirmed answer is printed in a newcomer's language only when a reader has confirmed that translation. Until then it is printed in the source language, and the hall view lists the gap. Each sheet names its language, and a translation is withdrawn together with its original [SAG-36].

No state lets text written by a model reach a newcomer unconfirmed.

The third state has a real example. Newcomers ask every October how to log a rejected board. Neither the technician nor the head of Workshops could say who enters a reject or where [HAL-16, BRA-07]. Until the hall confirms that route, the question prints as "ask the setup lead" and shows on the hall view as a gap. Where a rejected board is put is a different question, and the technician treats it as an answer that does not change [HAL-38].

## Keeping the pack current

A pack is not written once. Four things change it, and every change is confirmed the same way as a new answer.

- **Something changes on the floor.** When a board revision, a tray or a guard changes, the confirming role withdraws the affected answer. From that moment the tool prints it as "ask the setup lead". The tool keeps a list of the stations where each card hangs, so it can print where the old card has to come down, with a short note for the lead of the next shift. Sheets already handed out cannot be recalled, so the note says what to announce. The technician doubts that a take-down list gets read at the bench in the rush [HAL-36], so the hall view keeps a withdrawal open until the confirming role marks the old cards as down. Withdrawing is the only step the tool needs during the season. The lead already writes such a change on the whiteboard and tells the next shift, and the withdrawal adds the printed take-down list to that. The corrected answer goes through steps 3 to 6 again, during the season or after it, as the hall decides. The technician gave two accounts of the last card change in Electronics. In one the card waited a week or more for a reprint and the old one stayed up. In the other he wrote the new card himself and binned the old one. In both, nobody checked the card after him and nothing was signed [HAL-02, HAL-34]. The tool acts when someone tells it about a change. Today no notice of a board revision reaches the hall before the board does: the technician recalls nobody telling him, and he spotted the last change when the new boards arrived at the station [HAL-17, HAL-35]. A withdrawal therefore follows a change and cannot come before it.
- **Someone finds a card wrong or unclear.** Any elf can say so on a paper slip that names the card and nothing about the elf. One seasonal elf did not know where to report a bad card [MIR-03]. The slip goes to the confirming role, who withdraws or corrects the answer. The tool records only that the card was flagged. It stores no text from the slip, no shift and no time, because those can point to a person [EIR-07].
- **A review date passes.** The answer drops to "ask the setup lead" until the role confirms it again.
- **A new season's questions arrive.** Step 1 runs again on the new tally, survey comments and incident descriptions. New frequent questions appear on the hall view as unanswered, and questions nobody asks any more can be retired.

An answer can come from any experienced elf, not only from the longest-serving ones. Whoever gives it, it starts as a draft and the role confirms it.

## Data and privacy

- **Nothing about newcomers.** The store holds halls, stations, owner roles, questions, source references, answers, cards, board revisions, translations, editions and the places where cards hang. It holds nothing about the elves who read the pack, so the tool cannot identify, time or rank them.
- **Confirmation by role.** The people who write and confirm answers sign in, and the pack shows the role, the hall and the date. IT asked for a named owner and a last-verified date [PIP-05]. Keeping the name behind a confirmation is a record about an elf, so that choice goes to the Works Council with the rest of the design.
- **Employee data.** The ElfHR extract, the exit survey and the incident log are employee personal data (brief, section 8). The tool uses them only to count by hall or department and to find questions in free text. It stores the grouped question and not the comment, because free text can identify its author [EIR-07].
- **Veterans are asked, not recorded.** The setup lead types a veteran's answer in without the veteran's name, and the veteran reads the draft before anyone else does. The Council chair did not object to that on its face. She asked for a written rule that nobody reconstructs the author, because a bench with one technician can still point at someone [EIR-22]. Recording a veteran needs advance agreement [EIR-06], so dictation stays off until the Council has seen it.
- **NPE's other systems.** The tool uses no family data, so the Children's Data Charter is not engaged. It reads exports from The Hollow and ElfHR, writes to no NPE system and touches none of the systems under the season freeze (company context, section 6). IT said a small web application in a hall office that touches no core system does not need the freeze sign-off, and that hosting it inside the network is normal in principle. It wants a named owner and a support arrangement in writing first [PIP-17, PIP-18].
- **External model.** The demo sends only synthetic text to an external model. With real data this is the open question. IT called the outside provider "the real question" [PIP-17]. The data officer's formal approval covers family data and would not be triggered, but she would review anything that leaves the data centre. She wants the exact content with real examples, a way to know that pages from The Hollow hold no family data and nothing about a named elf, and the provider's name, what it does with what it receives and whether it keeps it [HEL-02]. IT cannot vouch for what the pages in The Hollow contain [PIP-17]. With real data the model would therefore get a hall's own answers first, and pages from The Hollow only after that review. In the Electronics pilot the model reads the hall's tally, the veterans' unnamed answers and, once cleared, those pages. It reads no exit-survey comments and no incident descriptions. That path is for halls without a tally. Both are employee personal data, so sending them to any model needs Elf People and the Works Council first (brief, section 8), and we showed that path to nobody in the design review.
- **Without a model.** Nothing in NPE's data centre runs a language model today, and IT would not size one without a study [PIP-18]. The model sits behind one gateway so that it can be replaced or switched off. With it off, the tool still stores, dates, withdraws and prints answers. People write and translate them, and the search for questions and contradictions is done by hand.

## AI failure scenarios and how we test them

| What could go wrong | How the design prevents it | How we test it |
| --- | --- | --- |
| The model invents an instruction | Model text is always a draft. Only confirmed entries can be printed, and the newcomer's path has no model call | The publisher is tested to refuse any entry without a confirmation |
| A hands-on task is published as written steps | The model only proposes "routine" or "hands-on", and the confirming role decides. Where the role chooses "routine" against the model's "hands-on", the tool asks for a second confirmation. Hands-on entries are printed as a referral | Planted hands-on questions in the synthetic tally. We report how many the model proposed as routine, and the build fails if one is printed with steps |
| An out-of-date answer stays in use | Every entry has a review date, and past it the entry is printed as a referral. The confirming role can withdraw an answer at once when the floor changes. Each edition lists the old cards to take down, and every sheet and card shows its edition and dates | Tests run the publisher with the clock moved forward, and with an answer withdrawn in mid-season |
| Two sources contradict and the model picks one | Step 2 shows both with their dates. Step 4 refuses to confirm until someone resolves the flag | Planted pairs of contradicting pages. We report how many were flagged |
| A safety instruction is mistranslated | The model translates every line back and marks where the meaning shifted, then a reader of the language confirms. Without that confirmation the line is printed in the source language | Planted translation errors in safety instructions. We report how many the check marked |
| Text in a wiki page or a survey comment gives the model instructions | Source text is passed as quoted data. Every model response must fit a fixed schema, and a person confirms the result | One planted page addressed to an AI system. The outputs must not change because of it |
| Someone can be identified | Nothing stored about newcomers, no stored free text, small groups hidden. A newcomer uses only paper, so nothing records who read what | Schema tests, and aggregation tests on small groups |
| The model or the network is down | The newcomer's path is paper and is unaffected. Authoring falls back to typing the answer by hand | The traced journey is run with the model switched off |
| The model declines, is cut off or returns a malformed response | The gateway treats all three as no result. Nothing partial is used | Gateway tests with forced failures |

## Synthetic data

No sample data has been issued to teams, so we generate our own. The generator and the tool are separate programs.

| Data set | Shape | Planted on purpose |
| --- | --- | --- |
| ElfHR seasonal extract | About 3,000 elves, with the fields in the brief (section 6) | Empty previous hall, inconsistent hall and department names, early leaving not filled in |
| Onboarding course materials | About 120 slides with speaker notes | A 2022 revision, with slides that name systems or rules that have changed |
| The Hollow | About 9,000 index rows and the text of about 200 pages | Owners who have left, duplicates, views concentrated on a few pages, pairs of pages that contradict each other, one page addressed to an AI system |
| Exit survey | About 2,500 responses | Free text of uneven quality in several languages, from finishers only |
| Incident log | About 190 rows | Free-text descriptions, weeks since start missing in places |
| Question tally | About 1,100 marks with no names, about 25 questions carrying about 70% of them [HAL-03, HAL-04] | One question worded several ways. Routine and hands-on questions mixed without a label [HAL-05] |

The first five follow the brief's field names, sizes and known problems. The tally is not in the brief. Its shape is ours, built from what the technician told us.

- **Answer key.** The generator records which pages are out of date or contradict each other, which questions are hands-on and where the planted errors are. The tool never reads the key. The test suite scores the tool against it.
- **Two data sets.** In one, most top questions are routine. In the other, most are hands-on, and the tool should report that a pack would cover little. This shows that the tool does not assume our hypothesis.
- **Calibration.** Totals follow the figures stakeholders reported, such as 61% of pages not edited for three years [PIP-01]. That makes the data look like NPE. It does not make any figure computed from it a finding about NPE, and every such figure is labelled as synthetic.
- **Messy names.** Hall and department names are mapped to the six halls with a reviewed lookup table. A name the table does not know is reported and not guessed.
- **Real data later.** The loaders check each file against its schema. If NPE's samples arrive, they replace our files and nothing else changes.

## How the team uses AI to deliver

What has already happened:

- **Discovery.** AI agents interviewed the stakeholders from a written protocol kept in our repository. The result is 35 conversations and 279 answered questions, reduced to 185 findings. Each finding has a stable code, its speaker, its conversation and turn, and its own stated limitation.
- **Checking the first pass.** A second AI pass was told not to trust the first pass's conclusions. It counted in how many separate conversations each stakeholder had volunteered each key fact, and it asked four stakeholders again, each alone. One result: the first pass had named the pilot after "Glowbot board stations" as the technician's top concern, a ranking given by two speakers who were answering in the same conversation. Asked alone which stations he would worry about most, the technician said "the soldering stations". He does name Glowbot boards when asked alone about a card change, so only the ranking was not repeated. Because of this the pilot is defined by the hall and not by that station, and two company-wide figures are marked as reported once.
- **Review by a second model.** A stronger reviewer model read the analysis before the team did. Its objection that a weekly head count could identify an elf changed our measure to a single milestone for each intake.
- **A ledger of claims.** We listed the 29 claims these two documents rely on and graded each by where it was said and how the question was asked. We then asked the weakest ones again, one person at a time, with open questions that offered no answers. Three held. One did not: two speakers had said, in one conversation and in the same words, that nobody would own the station cards because the owner carries the blame. Asked alone, neither mentioned blame. The Works Council chair also did not accept our main outcome measure as described, which changed section 4 of the business statement. A single repeat is not proof either way, and the ledger records that.
- **A design review by the stakeholders.** We showed eight stakeholders the same one-paragraph description of the proposal, each alone, and asked what is wrong with it. Nobody rejected it and nobody approved it. Three things changed. The traced example moved from the board revision to a tray location. The question tally is reported for the hall only. Clearance for an outside model became a stated dependency. The paragraph said that nothing is recorded about any elf, and that the model receives only a veteran's unnamed answer and pages from The Hollow. This design keeps the confirming role's sign-in, so the welcome three people gave the first sentence does not yet cover it.
- **These two documents** were drafted with AI from the evidence table and are finalised by the team.

What we plan for the build:

- **Code.** Coding agents write the code from written specifications in the repository. A teammate reads every merge request, and the test suite has to pass before a merge.
- **Test data.** A model writes the free text in the synthetic data sets and the adversarial cases. The generator's answer key lets the test suite score the tool's AI steps without a person reading every output.
- **A model judging a model.** Where one model grades another's output, we read a sample by hand and record the disagreements.
- **Build log.** We record each case where a check changed the work, with the before and the after, to show at final judging.

## Proposed stack and model

Both are for the team to confirm.

- **Stack.** One web application in TypeScript with a small relational database, producing print-ready pages for the sheet and the cards.
- **Model.** Claude Opus 5.5 through the Anthropic API, reached only through the gateway. Using it on real NPE text needs the review described under data and privacy [HEL-02].

## What we will show at the final

1. The traced journey, live: from the synthetic tally to a printed sheet and bench card, then a newcomer at a mock bench using the paper.
2. A change in mid-season: the confirming role withdraws an answer, and the tool prints the stations where the old card has to come down and the note for the next shift.
3. The first journey again with the model switched off.
4. The second data set, where most top questions are hands-on and the tool reports that a pack would cover little.
5. The failure tests above, with counts from the answer key.

## Roadmap: the Station Coverage Hub

The Hub phases its own build so that the first phase stays small: station cards, then placement, then transfer sessions. Its author notes that one combined application is more likely to need the CFO's approval. We have priced nothing. This document specifies phase 1, and the final demo shows phase 1 only. The later phases are listed with what each needs first. Most of their claims are outside our claim ledger, and several rest on one group conversation, marked "group" below.

| Phase | Hub objects | What it adds | What it needs first |
| --- | --- | --- | --- |
| **1 · Station cards (this document)** | Station, Card, Revision, Recurring question, Owner role, without the coverage fields | Confirmed, dated answers on a first-morning sheet and on bench cards, in the newcomers' languages, withdrawn when the floor changes | A named owner role with rostered hours, a reader for each language, Works Council review of the measures, and clearance for an outside model (business statement, section 5) |
| **2 · Placement** | Elf (pseudonymous), Return preference, Placement, Station history, Course track | A returner is asked for a preferred hall and placed where their experience fits. The lead knows a returner is arriving. Returners skip course parts they know | Consultation with the Works Council, because it changes rostering (brief, section 7) and puts a record about one elf in front of a lead [EIR-09, EIR-11, EIR-13, group]. Asked alone, the chair said no to a stored station history for each elf [EIR-23]. A filled previous-hall field [SAG-02]. Halls ready to receive returners who leave the classroom early [BRA-18, group] |
| **3 · Transfer sessions and coverage** | Transfer session, Knowledge item, and the coverage fields of Station | Veterans' teaching is planned with cover, and a hall sees which critical stations are short of people who can run them | A minimum group size from the Council, which has set none [EIR-05; EIR-05, group]. A count that keeps no record for any elf. Asked alone, the chair said no to a count made from a stored station history, and yes in part to one that Elf People runs once a season and passes on as "ok" or "at risk" [EIR-23, EIR-24]. A record of who works at which station, which we could not find: ElfHR assigns a hall and a shift, not a station (brief, section 3). Veterans' hours on the roster from January to August [BRA-24] |

Where each of the Hub's 16 issues sits:

| Hub issue | Where it sits |
| --- | --- |
| 3 · Every card has an owner role, a version and a review date | Phase 1 |
| 4 · A board revision reaches the bench as a new printed card | Phase 1. The tool can act only once the hall knows of the change |
| 7 · Repeat questions are captured once and turned into cards | Phase 1. This is the starting point of the pack |
| 9 · Cards are available in elves' languages | Phase 1, as far as readers can be found |
| 10 · Mid-October starters get a station-specific first day | Phase 1. Each later intake gets the sheet on its own first morning. About 900 elves started late last season [SAG-15] |
| 14 · FORGE reject logging becomes a card and a recurring question | Phase 1, as a visible gap. Nobody could say who enters a reject or where [HAL-16, BRA-07] |
| 12 · Hall leads get one onboarding view | Phase 1 for which cards changed and which questions have no answer. Who is arriving and which stations are short come with phases 2 and 3 |
| 13 · Every new elf has a named role to go to after day 3 | Phase 1 in part: the sheet says where to find the setup lead on each shift [MIR-19]. A buddy role is not designed |
| 11 · Halls report course gaps through repeat questions and near misses | Phase 1 in part: the hall view shows the questions. Feeding them back to the course is Elf People's decision |
| 8 · Veteran teaching is rostered with cover | A dependency of phase 1 for the hours that answers take, and the subject of phase 3 for teaching |
| 5 · Near misses are recorded anonymously | Open point, described under the data model |
| 2 · Elves are placed where their experience and preferences fit | Phase 2 |
| 6 · Returners skip the parts of the course they already know | Phase 2 |
| 16 · Seasonal elves have a voice between seasons | Phase 2, through the preference question |
| 1 · Critical stations don't run short of people who can run them | Phase 3 |
| 15 · A hall-level early signal for dropout | Not phased. The early-leaving field is often empty [SAG-23, group], and small groups can identify an elf [EIR-07] |

## Left out of the first version

A phone page where a newcomer asks a question in their own language. Nobody could confirm a screen that newcomers use away from the bench [PIP-08, MIR-16], and nobody could say how each elf is told their hall, so a page has no confirmed route to an elf's own phone [SAG-32, SAG-34, MIR-18]. IT and the Works Council chair did not refuse such a page, and each named conditions [PIP-16, EIR-17, EIR-18]. If it is built later, it will pick one confirmed entry and show it word for word, or say "ask the setup lead". It will not write answers.
