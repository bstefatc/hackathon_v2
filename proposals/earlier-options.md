# Earlier solution ideas (unreviewed)

AI agents drafted these ideas between 9 and 11 December 2026. The team never reviewed or adopted any of them. Where a draft ranked or recommended something, the entry names the draft. Full texts: `git show 1c5ad16:<old path>`, with the old paths given in each entry. The two Gate 1 drafts written for idea 1 were removed from the repo on 11 December 2026 and are at the same commit: `gate-1/business-statement.md` and `gate-1/technical-solution-overview.md`.

Finding IDs are rows in [knowledge/findings.csv](../knowledge/findings.csv); read their limits. Problems are in [knowledge/problems.md](../knowledge/problems.md). "(group)" marks a `ROUND-1` to `ROUND-3` finding, said with several people in one conversation. Rows from Tove, Edwin, Mrs. Claus, Helga, Juno and Greta are weaker again (`HST-04`). A reaction to a described design is not an approval, and Eira's are not Council decisions. Quoted grades ("Withdrawn", "Conflicting", "Not accepted", "Group only") are from the old claim ledger. Old numbers `C1` to `C17` only help find an idea in the old files.

## Summary table

| Idea | What it does | Problems | What stakeholders said when shown it | Weakest assumption |
| --- | --- | --- | --- | --- |
| [1. First-Morning Pack](#1-first-morning-pack) | Recurring questions become confirmed, dated answers on a first-morning sheet and bench cards | P-05, P-06, P-08, P-14, P-01, P-04 | Eight people, one conversation each, 11 December: no rejection, no approval, conditions from each | Top questions fit on paper and cards get used (`HAL-05`, `HAL-38`) |
| [2. Station instruction register](#2-station-instruction-register) | Per station: card, owner role, review date, revision, near-miss notes | P-06, P-05, P-10 | Eira (group): "equipment, not elves", with conditions (`EIR-14`); no owner named | A revision produces a notice (`HAL-35`, `BRA-15`) |
| [3. Off-floor lookup](#3-off-floor-lookup-of-confirmed-cards) | Kiosk over confirmed cards, or a hall page on an elf's phone | P-05, P-08, P-06 | Kiosk: nobody. Phone page: conditions (`PIP-16`, `EIR-17`) | A screen or phone route exists (`PIP-08`, `SAG-32`) |
| [4. Veteran capture and dry run](#4-off-season-veteran-capture-and-document-only-dry-run) | AI interview makes a guide; a dry run logs bugs against it | P-12, P-15 | Not put to anyone | The sound of drift can be written down (`HAL-41`) |
| [5. Coverage count and transfer sessions](#5-station-coverage-count-and-transfer-sessions) | Count of people per critical station; covered transfer sessions | P-12, P-07, P-11 | Stored history: first answer no (`EIR-23`); sign-off: "an individual assessment" (`EIR-15`); no-record variant: "the main objection falls away", under conditions (`EIR-24`) | A station-level record exists (`BRA-19`) |
| [6. Returner placement and welcome](#6-returner-placement-and-welcome) | Summer preference, placement, a lead flag, shorter course | P-03, P-02, P-04, P-09 | Eira (group): flag is an individual record, changes go to the Council (`EIR-13`); Mira would answer (`MIR-15`) | Previous hall and summer contacts usable (`SAG-23`, `SAG-26`) |
| [7. Hall feedback and reporting](#7-hall-feedback-and-reporting) | Pulse, incident review, scorecard, first-week modules | P-09, P-10, P-11, P-02, P-13 | Eira (group) would discuss check-in and incident review (`EIR-10`, `EIR-12`) | Systems join per hall (`PIP-11`) |
| [8. Capacity and headcount planning](#8-capacity-and-headcount-planning) | Spring forecasts by skill; ramp-up and coaching load | P-01, P-07, P-11 | Nobody | Spring forecasts by skill (`BRA-09`) |
| [9. Combined platforms](#9-combined-platforms-station-coverage-hub-and-option-4) | Hub (16 objects, three phases); Option 4 (ideas 2 to 4) | Hub: P-01 to P-15. Option 4: P-05, P-06, P-08, P-10, P-12, P-15 | Only the Hub's coverage count | Per-elf objects (`EIR-23`) |

## 1. First-Morning Pack

**Where it came from.** docs/first-morning-pack-prd.md and docs/first-morning-pack-prd-revised.md (later); the two Gate 1 drafts, which call it phase 1 of the Hub ("proposed merge, not yet agreed"); the demo docs/gate-1.md recommended and docs/final-demo.md; precursors `C5` ("Floor FAQ builder") and `C17` (reject job aids).

**What it is.** A web app that a hall's setup lead, veterans, a confirming role and language readers use off the floor before the season. It groups the hall's recurring questions (Halvard's tally; elsewhere survey comments and incident descriptions) and shows what The Hollow and course slides say, flagging age, missing owners and conflicts. A veteran's unnamed answer becomes a model draft, which the confirming role dates and confirms or turns into "ask the setup lead", and a reader confirms each translation. The app prints an edition: a two-sided sheet per newcomer, bench cards, and a list of old cards to take down. The newcomer uses only paper; the drafts propose an Electronics pilot in October 2027.

**Problems it aims at.** P-05, P-06, P-08, P-14, P-01 (late starters get the sheet on their own first morning), P-04.

**What stakeholders said about it.** Eight people saw [the description kept here](../sources/transcripts/design-review-description.md), each alone on 11 December, in conversations of one to three answers. The milestone (`EIR-19`) was put separately, in `EIR-3`.

- Halvard: four failure modes; it "might cut the third time I'm asked, not the first" (`HAL-36`); no revision meanings or "is this right?" on cards (`HAL-37`); no case of a card used unaided (`HAL-38`). Asked again alone the same day: a card can say which revision is which by the board markings, not what it means for setup (`HAL-47`); he could not say how long settling the answers would take (`HAL-48`).
- Bram: stops it if veterans are pulled or a card is wrong; judges by hours (`BRA-22`); role needs (`BRA-23`); hours January to August, September not promised (`BRA-24`). Alone later: "Show me the output I lose and what I get back" (`BRA-32`).
- Mira: what makes a sheet worth reading, and "Once one answer is wrong, I trust none of them" (`MIR-19`); what she would not trust from paper (`MIR-20`); "floor words" (`MIR-21`).
- Saga: who pays for veterans' time; one owner per hall; late starters (`SAG-35`); translation conditions (`SAG-36`).
- Eira: "no quarrel" with sheet and cards, conditions on tally and mock bench (`EIR-21`); seven items in writing (`EIR-22`); on the milestone, concerns without a refusal or an approval (`EIR-19`). Alone later: a tool that keeps the confirmer's name "isn't anonymous" (`EIR-31`).
- Santa: liked that nothing is recorded about any elf; "who taught you your job, and was it a sheet of paper?" (`SAN-09`); honesty about what cannot be shown (`SAN-10`). Alone later: he has set no bar for evidence and would take an unmeasured result "on trust" (`SAN-14`).
- Pip: no freeze sign-off for a small app touching no core system; the outside model is "the real question" (`PIP-17`); nothing in the data centre runs a model (`PIP-18`).
- Helga (weaker): would look at anything that leaves the data centre (`HEL-02`).

**Assumptions the evidence does not support.**

- Lead-judged independence milestone: "Not accepted" (`EIR-19`, `EIR-20`).
- Top questions are routine: narrowed to locations and fixed answers (`HAL-03`, `HAL-37`, `MIR-20`); tally unlabelled and unseen (`HAL-05`, `HST-02`).
- Newcomers find and use a card: untested (`HAL-10`, `HAL-01`, `HAL-38`).
- A confirming role exists: neither Halvard nor Bram could name anyone with the job (`HAL-34`, `BRA-20`), and Santa does not know who holds it and calls it Bram's to say (`SAN-13`); the blame reason is "Withdrawn" (`HAL-29`, `BRA-16`, group).
- Old cards come down and cards name revisions: both "Conflicting" (`HAL-02`, `HAL-34`, `HAL-49`; `HAL-23`, `HAL-37`, `HAL-47`); "Nobody keeps a list of the cards" (`HAL-49`); no revision notice reaches the hall (`HAL-35`).
- Model needed for halls without a tally: "Group only", and Bram does not know whether other halls write questions down (`BRA-14`).
- Someone pays for a pilot under €50,000: Bram and Santa, each asked alone, could not say whose budget or who signs (`BRA-31`, `SAN-12`).
- Veterans' hours, language readers, model clearance: nobody committed (`BRA-24`, `SAG-35`); the hours would have to be "a line on someone's roster" and have no estimate (`HAL-48`); no reader or language list (`SAG-36`, `SAG-23`); Pip and Helga describe her role differently (`PIP-17`, `HEL-02`).
- Sheet reaches each elf: route unknown (`SAG-32`, `MIR-29`); reject-logging route unknown (`HAL-16`, `BRA-07`).

**Reusable parts.**

- Objects: Edition; First-morning sheet; Card (plus withdrawn, past review, hands-on mark); Recurring question (grouped wordings, no asker); Source reference; Translation (per source version, own approval); Posting location; Owner role; Flag; floor-word list.
- Print rule: steps only for a confirmed, routine, in-date answer, else "ask the setup lead"; contradiction blocks confirmation; overriding the model's "hands-on" needs a second confirmation; unapproved translations print in the source language; withdrawal stays open until old cards are down.
- Model rules: drafts only, never on the newcomer's path, quoted source text, fixed schema, works with the model off.
- Measures: hall rate on routine questions; mock-bench find-and-act; early leaving; first-three-week incidents; help-seeking safeguard; addressable share; published coverage; language coverage; physical freshness.
- Tests and demo: the overview's nine failure cases with false flags reported; synthetic data with a separate answer key and a mostly hands-on fixture; battery-tray journey, mid-season withdrawal, model-off rerun.

**Cost or effort mentioned.** Not priced ("We have not priced the pilot"). The drafts' own guesses: sorting the tally "takes an afternoon"; one hall "could write its sheet by hand in an afternoon".

## 2. Station instruction register

**Where it came from.** `C4` and `C13` in findings/session-01.md and session-02.md; findings/gate-1-pack.md Priority 1 (ranked first there); docs/solution-options.md Option 1; docs/station-coverage-hub.md phase 1.

**What it is.** One record per station holds the current card, an owner role (never a named elf), a reviewer, a review date and the board revision covered. A revision change raises a notice to the hall lead and prints a new card; the old one is flagged superseded. The options paper adds "routine" or "stop and call the setup lead" tags per step and a day-to-night swap-out confirmation. Anyone can leave an anonymous near-miss note, read only by the owner role and used only to fix the station. Idea 1 is keyed on questions; this on stations.

**Problems it aims at.** P-06, P-05, P-10.

**What stakeholders said about it.**

- Eira (group), shown this design: "equipment, not elves", provided near-miss notes cannot identify anyone by shift and station and the owner role never becomes one blamed person (`EIR-14`).
- Bram and Halvard (group) declined to name an owner, citing blame (`BRA-16`, `HAL-29`); alone neither mentioned blame (`BRA-20`, `HAL-34`).
- Tove (weaker): has not been told cards are Quality's; cannot name who decides revisions (`TOV-02`).
- Mrs. Claus (weaker): has no rule for settling it and will not decide with details missing (`MRS-01`); would look at it after the Night, no date promised (`MRS-02`).
- Santa alone: does not know who holds card upkeep; it is Bram's to say, and Tove's on the Quality side (`SAN-13`). Pip alone: a note about a Hollow page whose owner has left "sits there" (`PIP-27`).
- Halvard (group): a soldering card needs pre-switch-on checks and what to do when something smells wrong, readable with gloves (`HAL-23`).

**Assumptions the evidence does not support.**

- A revision produces a notice: nobody can name the route (`HAL-17`, `HAL-35`, `BRA-15`); Tove had not heard revisions arrive unannounced (`TOV-03`).
- Glowbot stations first: said in one group conversation (`HAL-27`, `BRA-16`); alone Halvard named soldering stations (`HAL-31`).
- Elves would leave near-miss notes: never asked; Bram has seen no form (`BRA-15`), nobody handed Halvard one (`HAL-24`).
- A handover screen (options paper): handover is spoken and there is no floor screen (`HAL-33`).
- QR-linked cards: phones stay in lockers (`HAL-10`).

**Reusable parts.**

- Revision: versions, deciding role, stations affected, notice date, date the right card arrived.
- Card state machine `DRAFT -> VERIFIED -> REVOKED`; step tag "routine" or "stop and call".
- Near-miss note: station, text, coarse season week, action and card change, read by owner role only.
- Measures: days from revision to correct card; share of cards with owner role and review date; near-miss notes turned into card changes; small-cell suppression.

**Cost or effort mentioned.** None. Gate-1-pack and the options paper said "keep under €50,000".

## 3. Off-floor lookup of confirmed cards

**Where it came from.** Kiosk ("MerryChristmasGPT"): docs/solution-options.md section 2 and Options 1 and 4. Phone page: the old technical overview (`gate-1/technical-solution-overview.md`, "Left out of the first version"), tested in four conversations on 11 December.

**What it is.** The kiosk is a shared no-login terminal in a break room or at a planning desk. A deterministic filter passes only `ACTIVE` cards matching hall, station and revision to a retrieval model; code returns "STOP — call the duty Setup Lead" for supervised steps, unreadable stamps or conflicts, and adds to an anonymous hall question count. The phone page is a voluntary hall page on an elf's own phone, with no sign-in or logging, showing one confirmed entry word for word or the referral.

**Problems it aims at.** P-05, P-08, P-06.

**What stakeholders said about it.** Kiosk: not put to anyone. Phone page, each alone:

- Pip: reachability from outside is his call; wants owner, builder, host, patching and logs; freeze and headcount are his likely reasons to refuse (`PIP-15`, `PIP-16`).
- Eira: no tracking if nothing is logged; must be optional, with the same text on paper (`EIR-17`); refuses any log that counts who read what (`EIR-18`).
- Mira would probably read it the evening before (`MIR-18`).

**Assumptions the evidence does not support.**

- Break-room screens: none known (`PIP-08`, group).
- Model hosted inside NPE: nothing there runs one (`PIP-18`).
- Elves use breaks for lookups: never asked; breaks are spent at the tables, talking (`HAL-33`, `MIR-16`).
- A route to an elf's phone: unconfirmed (`SAG-32`, `SAG-34`).
- What a log of the lookup would record about an elf, and for how long: Pip could not say (`PIP-28`).

**Reusable parts.** Pre-filter on confirmed, in-date entries for exact hall, station and revision; refusals in code; one entry shown verbatim; hall count with suppression, never held against a hall (`BRA-17`); Eira's phone-page conditions; red-team tests of raw against confirmed retrieval.

**Cost or effort mentioned.** None.

## 4. Off-season veteran capture and document-only dry run

**Where it came from.** docs/solution-options.md Option 2 and Option 4; docs/plain-enterprise-brief.md; docs/gate-1.md, "Hands-on transfer demo"; the Hub's Knowledge item.

**What it is.** From February to August an AI interviewer walks a retiring expert (Glowbot setup technicians; the LISTA engineer) through failure cues and asks follow-ups. A compiler produces a guide, a diagnostic tree and "stop and call" limits owned by the station role. A trainee who never worked beside the veteran runs simulated faults with only the guide, and each hesitation is logged as a bug against the guide. Nothing is stored about anyone's readiness. A demo variant tests a ribbon-fold card through a three-person teaching chain.

**Problems it aims at.** P-12, P-15.

**What stakeholders said about it.** Not put to anyone. Nearby positions:

- Santa: "the old hands deserve to be asked, not mined" (`SAN-07`, group; `SAN-09`); his test is a person doing the task (`SAN-03`).
- Eira: recording a veteran needs prior agreement (`EIR-06`); a volunteer answering questions is tested whatever is written (`EIR-21`).
- Halvard knows no way to hand on the sound except standing someone beside it for seasons (`HAL-41`, `HAL-22`).

**Assumptions the evidence does not support.**

- Cues taught by sound and feel can be written: he "never tried very hard" (`HAL-41`).
- A passing guide meets Santa's test: his test is a person (`SAN-03`).
- Veterans would talk to an AI interviewer or be recorded: never asked (`EIR-06`).
- Off-season hours: nobody committed (`BRA-24`, `HAL-36`).
- The ribbon demo: no fold standard (`BRA-08`), no later check (`MIR-06`).

**Reusable parts.** Knowledge item (tip, failure sign, setup step, "sounds different when…"; source with no elf named; converted to a card or not); documentation bug against a guide, never a person; rule that readiness stays spoken, the successor knows and can decline, nothing reaches contracts, rehiring, pay or promotion (`EIR-15`); measures: guides passing a dry run, stop-conditions captured before retirement, December feedback (`SAN-07`).

**Cost or effort mentioned.** None.

## 5. Station coverage count and transfer sessions

**Where it came from.** findings/session-01.md `C8`; findings/gate-1-pack.md Priority 3 ("most constrained"); docs/station-coverage-hub.md; Gate 1 roadmap phase 3.

**What it is.** Each critical station gets a target number of people who can run it, a count shown only above a Council group size, and a status of ok, at risk or critical. Transfer sessions are rostered February to August with cover, and hours held are recorded. The first version had a veteran sign-off, later dropped; the Hub counts from a stored station history per elf.

**Problems it aims at.** P-12, P-07, P-11.

**What stakeholders said about it.**

- Eira (group), on the veteran sign-off: "an individual assessment, whatever name you give it"; a "two or more" count "moves in the right direction" but encodes the judgment if the veteran decides who counts (`EIR-15`).
- Halvard (group): not comfortable being the one asked if it is written where the hall reads it (`HAL-28`).
- Eira alone, on the Hub's stored history: no, "pseudonym or not" (`EIR-23`); on a no-record variant where Elf People computes ok or at risk once a season: "the main objection falls away", with conditions (`EIR-24`).
- Bram alone: hours January to August, any count by hall or station, never by elf (`BRA-24`). Later he asked to be shown how many elves come out able to run a station (`BRA-32`), while Santa asked how the team would tell "without counting the elves" (`SAN-14`).
- Halvard alone: only the veteran at the station could note teaching time; "The cost is attention" (`HAL-50`).

**Assumptions the evidence does not support.**

- A station-level record: ElfHR assigns hall and shift (brief §3); leads match names to stations from memory, on their own spreadsheet or whiteboard as far as Bram knows (`BRA-19`, `BRA-33`).
- Roster placement means ability: it does not (`EIR-24`).
- A minimum group size: none set (`EIR-05`).
- December overtime can be costed: no rate yet (`EDW-02`).

**Reusable parts.** Coverage fields (criticality, target, count above group size, status); Transfer session (hours planned and held, cover, outcome; no score or sign-off); Eira's once-a-season procedure (`EIR-24`); measure: transfer hours per critical station.

**Cost or effort mentioned.** None.

## 6. Returner placement and welcome

**Where it came from.** findings/session-01.md `C1`, `C10`; findings/session-02.md `C11`, `C12`; findings/gate-1-pack.md Priority 2; docs/solution-options.md Option 3 (deferred there); docs/station-coverage-hub.md; Gate 1 roadmap phase 2.

**What it is.** In summer Elf People asks last season's elves one optional question: which hall would you return to. Elf People places returners by hand with the answers beside the roster. The lead sees only "returning elf, asked for this hall" and a planned first morning. A returner course keeps safety, the Charter and payroll and drops history and the Hollow tour. Variants show leads previous hall and language (`C10`) or add an anonymous end-of-season reflection (`C12`).

**Problems it aims at.** P-03, P-02, P-04, P-09; Option 3 adds P-01.

**What stakeholders said about it.**

- Eira (group): asking is fine, changing rosters needs consultation (`EIR-09`); even the bare flag is an individual record, and a shorter course goes to the Council (`EIR-13`); recognising prior seasons is not objectionable in itself (`EIR-25`).
- Saga (group): wants the Council to see the summer wording; does not know what contact data ElfHR keeps after 23 December (`SAG-26`).
- Bram (group): nobody in the halls is assigned to receive early returners (`BRA-18`).
- Mira (group): the lead most needed to know she had done three seasons (`MIR-14`); would answer if optional and not pinned on her (`MIR-15`). Alone later: a new hall learns she has worked before only if she says so, and then "nothing official changed" (`MIR-28`).
- Eira alone: a voluntary spoken question with nothing written down "is a conversation"; the Council would want to see it if the answer changes placement or treatment (`EIR-32`).

**Assumptions the evidence does not support.**

- Previous-hall field usable: often empty, no known owner (`SAG-23`, `SAG-02`); carry-over unknown (`PIP-19`).
- Elves reachable in summer: unknown (`SAG-26`, `SAG-34`); Mira thinks her phone and email would still reach her, and nobody has contacted her between seasons (`MIR-30`).
- Someone can change the rostering rule: unnamed (`SAG-16`, group; `SAG-48`, alone).
- The team can use Saga's extract: team-level only, plan to the Council (`SAG-27`).

**Reusable parts.** Return preference (never for rehiring); Placement (one flag, planned first morning); Course track (safety, Charter, payroll kept); Elf (refused in stored form, `EIR-23`); measures by hall: share placed in previous or preferred hall, returner early leaving and incidents, classroom hours.

**Cost or effort mentioned.** None for the solution. Gate-1-pack put the problem at up to three classroom days for about 5,500 returners, as an upper bound.

## 7. Hall feedback and reporting

**Where it came from.** findings/session-01.md `C6`, `C7`; findings/session-02.md `C14`, `C15`, `C16`. Never developed further.

**What it is.** An anonymous week-two pulse with hall results; a seasonal review of incidents and near misses by hall and weeks-in-hall band; a scorecard joining ElfHR, incidents, survey and FORGE per hall; per-hall first-week modules and department checklists.

**Problems it aims at.** P-09, P-10, P-11, P-02, P-13.

**What stakeholders said about it.** Eira (group) would discuss a hall check-in if nobody can work out who answered (`EIR-10`) and allows grouped incident review with suppression (`EIR-12`). Juno (weaker) has no in-season capacity (`JUN-01`). Modules and checklists: not put to anyone.

**Assumptions the evidence does not support.**

- Systems join per hall: no shared identifier; hall names likely differ (`PIP-11`, `JUN-02`); Saga could not say how ElfHR's key lines up with other systems (`SAG-40`).
- Halls' figures can be shown side by side: the Council has not decided who may see that, and Eira wants the team to name the audience (`EIR-30`).
- Data complete: previous hall and early-leaving often blank (`SAG-23`); weeks since start sometimes missing (`SAG-24`).
- Hall leads would own modules: no hall lead was interviewed (`HST-04`).

**Reusable parts.** Reviewed hall-name mapping table; weeks-in-hall band; measures: early leaving by hall, week-two "I know what to do", incidents reviewed with an action, near misses per hall, departments with a named onboarding owner.

**Cost or effort mentioned.** None.

## 8. Capacity and headcount planning

**Where it came from.** findings/session-01.md `C2`, `C3`. Never developed further.

**What it is.** Halls forecast headcount by station skill in spring and Elf People hires against it. A planner adds a ramp-up curve and coaching load, estimated per hall, to capacity beside FORGE.

**Problems it aims at.** P-01, P-07, P-11.

**What stakeholders said about it.** Not put to anyone. Eira (group) would discuss hall-level teaching hours not built from individual logs (`EIR-10`); Bram alone: count by hall or station, never by elf (`BRA-24`); "nobody plans the teaching hours at all", and nothing in the weekly records shows who was teaching (`BRA-32`, `BRA-34`). Halvard alone on what keeping such a count costs the veteran (`HAL-50`).

**Assumptions the evidence does not support.**

- Spring forecasts by skill: halls send them in September (`BRA-09`, `SAG-15`); Saga knew of no skill field in ElfHR (`SAG-01`).
- A ramp-up curve: nothing measures it (`BRA-14`, `BRA-22`).
- Planned teaching without consultation: not possible (`EIR-04`).

**Reusable parts.** Measures: starts after 1 October (`SAG-15`); planned against actual October output; coaching hours per hall. The gap: FORGE counts a first-week elf as a full head (`BRA-10`).

**Cost or effort mentioned.** None.

## 9. Combined platforms: Station Coverage Hub and Option 4

**Where it came from.** docs/station-coverage-hub.md, a teammate's project, now kept in full as [`station-coverage-hub.md`](station-coverage-hub.md), which the Gate 1 drafts adopted as a roadmap ("proposed merge, not yet agreed"); docs/solution-options.md Option 4, which that paper recommended for four developers.

**What it is.** The Hub is one web app beside ElfHR, FORGE and LISTA, aiming that "every station has current knowledge, enough people who can run it, and the right elves arriving at it". It phases the build: station cards, then placement, then transfer sessions; the Gate 1 drafts redefine phase 1 as idea 1. Option 4 joins ideas 2, 3 and 4: a wiki scanner and capture studio feed revision-locked cards, which feed print, a swap checklist, a near-miss queue and the kiosk.

**Problems it aims at.** Hub: P-01 to P-15. Option 4: P-05, P-06, P-08, P-10, P-12, P-15.

**What stakeholders said about it.** Neither was shown as a whole; only the Hub's coverage count (`EIR-23`, `EIR-24`).

**Assumptions the evidence does not support.** Those of ideas 1 to 6, plus Option 4's on-premises model (`PIP-18`).

**Reusable parts.** The Hub's 16 objects: Hall and Station (with hall-level counts and coverage fields), Season, Council policy, plus those listed under ideas 1, 2, 4, 5 and 6. The old technical overview's roadmap (`gate-1/technical-solution-overview.md`, "Roadmap: the Station Coverage Hub") places each Hub issue in a phase. Option 4's split for four developers: conflict radar, capture, card publisher, kiosk.

**Cost or effort mentioned.** The Hub's author guessed one combined app "is more likely to cross the €50,000 threshold" and phased it. The options paper said "under €50k" without costing. Edwin (weaker) wants total cost beyond the first build, what it replaces and who pays next year (`EDW-01`).

## Parts that recur across ideas

| Building block | Ideas | Strongest objection or condition |
| --- | --- | --- |
| Answer confirmed by a hall role before print | 1, 2, 3, 4 | A confirmer who never stood at the station confirms a wrong answer (`HAL-36`); the role needs rostered hours, station years and same-day say (`BRA-23`); nobody has the job (`HAL-34`, `BRA-20`) |
| Owner by role, with a review or expiry date | 1, 2, 3, 9 | Never one blamed individual (`EIR-14`, group); IT wants a named owner (`PIP-05`); "more than most Hollow pages have" (`PIP-16`) |
| Fixed referral "ask the setup lead" | 1, 2, 3 | Without saying who that is, it loses the reader "by question five" (`MIR-19`) |
| Rule for what paper may carry | 1, 2 | Never what a revision means or "is this right?" (`HAL-37`); nothing that hurts, depends on the machine or changes in season (`MIR-20`) |
| Withdrawal with take-down list and next-shift note | 1, 2, 9 | Works only if read in the rush; a card left up is worse than none (`HAL-36`) |
| Revision record and notice | 1, 2, 9 | Nobody can name who decides or announces revisions (`HAL-35`, `BRA-15`, `TOV-02`) |
| Question tally at hall level | 1, 3, 5 | Not "one more number somebody holds against a hall" (`BRA-17`, group); hall level only, marker not a rostering lead, elves told (`EIR-21`); Halvard stands by while it is read (`HAL-26`, group) |
| Translation with a human reader | 1, 2, 3 | Reader knows language and station, original kept beside it, no per-elf language record (`SAG-36`); falling on the same few is a fairness issue (`EIR-11`, group) |
| Anonymous near-miss note | 2, 7, 9 | No identification by shift and station (`EIR-14`, group); free text can identify (`EIR-07`) |
| Off-season capture sessions with veterans, as counted work | 1, 4, 5 | Hours get dropped in September unless named (`HAL-36`); January to August (`BRA-24`); "asked, not mined" (`SAN-09`); recording needs agreement (`EIR-06`) |
| Returner preference question | 6, 9 | Using it for rosters needs consultation (`EIR-09`, group); the bare flag is an individual record (`EIR-13`, group) |
| Coverage count per station | 5, 9 | From stored history: "measuring individuals" (`EIR-23`); no-record seasonal status acceptable in part (`EIR-24`) |
| Retrieval over wiki pages and slides | 1, 2, 3, 9 | Only about 200 page texts (`PIP-03`); content cannot be vouched for (`PIP-17`); Helga wants to see what leaves (`HEL-02`) |
| Model behind one gateway, with a model-off path | 1, 3 | Nothing in the data centre runs a model; outside provider is "the real question" (`PIP-17`, `PIP-18`) |
| Small-group suppression | 1, 2, 3, 5, 7 | No minimum group size; the Council sets it for a design (`EIR-05`) |
| Mock-bench usability check | 1 | The volunteer is tested whatever is written; declining must go unnoticed (`EIR-21`) |
| Paper slip to flag a card | 1 | Card ID only, no text, shift or time (`EIR-07`); Mira did not know where to report a bad card (`MIR-03`) |
| Reviewed hall-name mapping table | 1, 7, 9 | No shared identifier; hall codes not compared (`PIP-11`, `JUN-02`) |
| Synthetic fixtures with a separate answer key | 1, 3 | Organisers' samples never arrived (`HST-02`) |

## What the two PRD copies disagreed on

The revised copy lists its changes; a word diff shows two more, marked "unlisted".

- Status became "not agreed by the team"; a newcomer is in a hall "new to them", not one they "never worked in" (`SAG-02`).
- Unlisted: the opening says the Glowbot ranking came from one group conversation, and that he names Glowbot boards alone (`HAL-35`).
- Unlisted: the pack does not meet the brief's day-one target for a returner in a new hall (brief §9).
- The halving target applies to a routine-task baseline, not the recalled two weeks (`HAL-09`); new reason to reconsider (`HAL-01`).
- Traced example moved from reject logging to the battery tray (`HAL-38`); revision prints where to look (`HAL-37`); reject logging became the gap example (`HAL-16`, `BRA-07`).
- "What changed" is written by the lead in the first season (`MIR-17`); withdrawal starts when the hall learns of a change (`HAL-17`); Workshops sees gaps only as the hall releases them (`BRA-17`); new section "What the model is for".
- Tally needs a transcription in words (`HAL-26`); only about 200 page texts (`PIP-03`); no language counts (`SAG-28`); dictation off until the Council agrees (`EIR-06`).
- Milestone not accepted (`EIR-19`); false flags reported; who declined the confirming role; no budget owner under €50,000 (`EDW-01`).

Left unchanged and now inconsistent: the bench card still "shows the revision it covers"; user story 5 still says "an uncertain revision"; the tally measure still uses a bench-shift rate (against `EIR-21`); the results flowchart still uses the milestone. The revised copy also lists three points where it disagreed with the Gate 1 drafts: hall rate against bench-shift rate; Workshops' access to the hall view; source of "what changed".

## Technical choices the drafts made

These are the drafts' choices, none confirmed by the team.

| Drafts' choice | Where | What Pip, Helga or Eira said |
| --- | --- | --- |
| Off-floor web app, paper output; TypeScript, small relational database | Overview, PRDs | No freeze sign-off for a small app touching no core system; wants host, January support and owner (`PIP-17`, `PIP-18`) |
| Reads exports from The Hollow and ElfHR, writes to no NPE system | Overview, PRDs | Export easy, sign-off is the hard part (`PIP-11`, group). Integration with ElfHR, FORGE or The Hollow was not what Pip or Eira answered |
| Hosted in the North Pole data centre | PRDs, gate-1-pack, options paper | Data stays in the data centre (`PIP-14`, group); unless Helga approves in writing (`PIP-20`, group) |
| Claude Opus 5.5 via the Anthropic API, behind one gateway; demo sends synthetic text only | Overview | Pip: needs Helga's written approval (`PIP-17`); Helga: not her family-data approval, but she would look at what leaves (`HEL-02`, weaker) |
| On-premises model, "zero PII sent to external LLMs" | Options paper | Nothing in the data centre runs a model (`PIP-18`) |
| Model reads survey comments and incident descriptions | Overview, PRDs | Shown to nobody (scope of `EIR-22`); employee personal data (brief §8) |
| Authors sign in; no author name on answers | Overview, PRDs | Unnamed answer acceptable if not reconstructed (`EIR-22`); sign-in not in the description shown |
