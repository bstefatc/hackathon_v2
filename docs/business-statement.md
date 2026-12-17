> **Status.** Proposed by Oleg Kuts on 14 December 2026; v3.2 drafted by AI agent (Gemini Neon) from the author's decisions in a structured Q&A session. Reviewed by the team. Adopted by the team on 17 December 2026 ([`decisions.md` D-02](decisions.md#d-02)).
> On 14 December 2026, at a teammate's request, an AI agent (Claude) added points from the unadopted 10 December pack (in Git at `09446be`, as `proposals/gate-1-pack.md`), each re-checked against current findings: root causes, the card lifecycle diagram, revision-seen re-verification, bench card sessions, tally-fed card steps, a spoken returner welcome, the card-ownership decision path, Santa's December check and Year 2 options. The same agent then rewrote the citations in the pack's style: each claim names its speaker and quotes their words from [`knowledge/findings.csv`](knowledge/findings.csv). Finding IDs were then moved out of the text into Appendix C of [appendices.md](appendices.md), where each sits beside the sentence it records. Not yet reviewed by Oleg or the team.

# Bench Guide v3.2 · Business statement

**The solution contains no AI. AI is how the team builds it.**

Bench Guide v3.2 serves one **Electronics** hall. On Tuesday and Wednesday we build a proof slice on synthetic data (brief §6): a hall-office app with no AI that keeps station cards verified, prints Stop Cards, and tracks withdrawals and handover strips. For February 2027 (brief §2) we propose a small internal trial on the hall's existing print stock. Bram says the hours exist from January to August, "but they aren't free".

**How to read the citations.** Each claim names who said it, and quotes them where the finding records their own words. Every finding cited is listed, with its ID and the sentence it records, in [Appendix C](appendices.md#appendix-c-sources), grouped by speaker; the full answer and its limits are in [findings.csv](knowledge/findings.csv). "Alone" means the person answered in a one-to-one conversation. "Group round" means several people spoke in one conversation; Tove, Mrs. Claus, Edwin and Helga were heard only that way (interview host). "Sample data" (`DAT` rows) means the team's counts from the organisers' synthetic files, not NPE's records.

## Who needs help

Each October about 4,000 first-timers and 5,500 returners arrive, and hall leads take over after three classroom days (brief §1, §3, §5). Our pilot serves one Electronics intake: **first-timers, moved returners, late starters, setup technicians and hall leads**. Every figure's source and limit is in [Appendix A](appendices.md#appendix-a-where-each-figure-comes-from) and [numbers.md](knowledge/numbers.md).

| Group | Scale | What goes wrong |
| --- | --- | --- |
| First-timers | About 40% of ~9,500 seasonals; ~5,900 work in halls (brief §3, §5). The sample has 41.2% (sample data). | The classroom names no hall. The sample deck's notes say "Halls handle the rest" (sample data). Then the floor. |
| Moved returners | About 60% return (brief §5). Saga put same-hall returns at about 45% but could not say how blanks were counted (Saga; sample data). Bram: "Half my returning elves are in someone else's hall, and I don't get a say in how the roster lands." (Bram) | They start over in a hall that is new to them. |
| Late starters | About 900 signed after 1 October and got a one-day course. Saga would "like them to start with more than one day" (Saga). | One classroom day, then the floor. |
| Setup technicians and leads | 14 setup technicians in Electronics (Halvard). | Teaching nobody plans, and cards nobody owns. |

Saga put newcomers whose first language is neither English nor German at about 30% (Saga; sample 31.8%). Whoever happens to be nearby translates (Halvard, alone). The pilot prints in English only: Saga wants each translated line read by someone who knows the language and the station, and no such reader has been found (Saga; Halvard). The ~3,600 elves outside the halls are out of scope (brief §3).

## The problem: four problems and what we promise for each

### 1. Wrong or stale bench cards: we aim to SOLVE this

Nobody owns the cards at the stations or the news that a board revision has changed. New elves follow cards that may be out of date.

**Evidence**

- Nobody checks a card before it goes up: "Mostly nobody, if I'm honest." (Halvard). Bram could not say who owns the cards. There is no list and no sign-off, and he learns a card was wrong when an elf does something the wrong way round (Bram, alone). Tove has not been told the cards are Quality's (Tove, group round).
- Cards are made in the hall and fixed with a pen; Halvard has never seen one copied from a wiki page (Halvard, alone). The next shift hears of a pen fix only if someone says it aloud: "There's no mark or date on it that I'd trust." (Halvard, alone). Handover is spoken (Halvard), and what the night shift receives is unverified (Halvard; Bram).
- After a revision, a reprint could take a week or more, so the card and the whiteboard disagreed in the meantime. Halvard called it "no system": "It works because I'm standing there." (Halvard).
- Halvard caught one wrong setup caused by a stale card before anyone was hurt, and did not log it (Halvard, once, alone).
- The wiki is no backup. Its pages have no field for station or revision (Pip), and "Anyone with a login can edit most pages in the wiki" (Pip, alone). In the sample, 165 of 203 page texts are placeholders, and logging a reject in FORGE is described three different ways (sample data). A page's age does not show whether it is right (sample data).

**Impact.** Saga put about 58% of roughly 190 hall incidents in an elf's first three weeks in that hall (Saga, once; brief §5). The sample log has no cause field, so no incident can be tied to a card (sample data). Santa's test: no elf gets hurt or gets it wrong "because a card said something that stopped being true" (Santa).

**Root cause.** Cards fall between the halls, Workshops and Quality, and nobody was ever given the job (Halvard, alone; Mrs. Claus, group round). No known route tells the bench that a board revision changed. Bram: "Board revisions aren't something I decide from my desk." He could not say who signs a change off (Bram, alone). Halvard spotted the last one when the new boards turned up at the station (Halvard).

### 2. Repeat interruptions: we aim to REDUCE and MEASURE this only

Every October the same questions pull setup technicians away from their own work.

**Evidence**

- Halvard's paper tally counted about 1,100 questions last season, with about 25 of them making up roughly 70% of the marks, the same ones every year (Halvard). The tally covers his own benches, mostly days, and the team has not yet seen it. It mixes routine questions with tasks that need supervision and records no minutes (Halvard).
- Bram's ~30% October output loss for veterans who teach is his guess from walking the floor (Bram). He links it to December overtime but: "I know it's connected, but I can't show you a record that proves it." (Bram). Edwin: "a link between the two is a claim, not something Finance has checked." (Edwin, group round).

**Root cause.** Nobody plans October teaching: "In October it's different, because nobody plans the teaching hours at all. They just come out of the veterans' output." (Bram, alone). On Halvard's roster, "nothing on that PDF says 'teach' or 'write cards'" (Halvard, alone). A neighbour cannot help either: "in October the next station is usually another new elf, so they come to me." (Halvard, alone).

**What we promise.** Before rollout, Halvard's tally is sorted into routine and supervised questions, with him there while it is read (Halvard). If routine demand turns out small, we drop this claim.

### 3. Moved returners starting over: we aim to REDUCE this

A returner placed in a new hall is treated like a first-timer.

**Evidence**

- ElfHR treats each returning contract as a fresh hire (Saga). After three Woodcraft seasons Mira learned from a roster PDF that she was going to Assembly & Wrapping; in her fourth season ElfHR "still put me in a different hall" (Mira).
- In the new hall Mira needed help anew: where things are, whom to ask, and what to do when something went wrong (Mira, alone). Back in a hall she knew, she settled the changes in a day or two (Mira). She is the only seasonal elf the team interviewed.
- Only 38% of exit-survey respondents felt well prepared, and only elves who finished the season were asked (brief §5; Saga).

**Root cause.** ElfHR places elves by start date and availability. It has a previous-hall field, "But that field is often empty, and hall names aren't consistent between departments." (Saga). Nobody owns the placement rule: "I can't tell you which person on my team set up that assignment rule" (Saga, alone).

### 4. Retiring know-how: we aim to PRESERVE it

**Evidence**

- Nine of 14 Electronics setup technicians are eligible to retire within three seasons. Their dates are unknown and no successors are named (Halvard; Saga).
- Their know-how sits in their heads and in pen-fixed cards (Halvard, alone).

**Root cause.** Saga knows of no handover programme or successor list (Saga). Paper carries only part of it. A card can tell a newcomer "the plain things"; how a station sounds when it is wrong "comes from standing next to someone who's done it" (Halvard, alone). Words cannot carry the iron's sound or the feel of a bad joint (Halvard, alone).

## Hypothesis: one solution

One app with no AI runs on **one hall-office PC**, using the hall's existing printer and stock (Bram), and touches no core system (company §6; Pip). The floor has no screens and phones stay in lockers (Halvard), so technicians and leads use the app and newcomers get only paper.

How one station card moves through its life:

```mermaid
flowchart LR
    S["Bench card session<br/>technician + note-taker"] --> D["Draft"]
    D -->|"Technician runs the station"| L["LIVE card<br/>ST-07 · Rev C"]
    L -->|"Revision seen at the bench,<br/>or lead pulls a wrong card"| R["Needs re-verify<br/>old revision superseded"]
    R -->|"Safety station"| X["Stop Card on the hook"]
    R -->|"Plain station stays open"| V["Technician verifies<br/>the new revision"]
    X --> V
    V --> L
    L --> P["Printed: card, Change strip,<br/>First-Hour Walk"]
    L --> H["Revision history<br/>role only"]
```

- **Bench card sessions: planned, covered time.** Cards are written at the technician's own bench, January to August, in a 20–30 minute talk while a colleague takes pencil notes. The card stays the technician's to cross out and sign. Halvard: "I'd not mind that. Pencil, and the card being mine to cross out, that matters", but "In October, no" (Halvard, alone). A room is the wrong place: "I won't sit in a room and write it all down" (Halvard, alone). Halvard and Bram both want the work counted as the technician's job, with cover (Halvard; Bram; the February–August window was offered in the question). The two differ on teaching itself: Halvard would teach in October, "with the board in front of us" (Halvard), while Bram offers January to August (Bram). Order of stations: soldering, then calibration test, then Glowbot boards (Halvard, alone; in another answer Halvard put Glowbot first). Santa: "the old hands deserve to be asked, not mined" (Santa).
- **Technician-written, station-verified cards.** Technicians write the station steps: which revision is which, where the spare trays are, the checks before switching on the iron. Pay and the calendar stay in the classroom (Halvard, alone). A card counts as **current** only once a technician has run the station: "I run the station before I trust the card." (Halvard, alone). He has seen a card get "fixed" by someone who had never stood at that station (Halvard, alone). The wiki's edit date never makes a card current (sample data; Pip). The exact check is agreed with the technicians and Quality.
- **Read-only Hollow source.** The app never writes to The Hollow during the season (Pip, alone). A technician may link a page by hand (Pip). Fixed rules, not AI, flag pages that are placeholders, have no live owner, or have another version (sample data). After the season, outside the pilot, verified revisions could go back to the wiki with a named owner and a last-verified date, which is what Pip asks for (Pip).
- **Revision code on every card.** Each card prints a large code (`ST-07 · Rev C`), the last-verified date and the verifier's **role**. Halvard finds "Confirmed by a setup technician" plain and honest (Halvard, alone). Reports never show a name: "A name kept behind the screen is still a name kept." (Eira, alone). The card also carries the steps, pre-switch-on checks readable with gloves on (Halvard), exact safety wording, the role to call, and our blame-free line telling the elf to stop and call if it looks wrong. The printed code replaces pen fixes nobody can date (Halvard).
- **Revision seen → re-verify.** No upstream notice exists, and the technician at the bench hears first (Bram, alone; Halvard). So the trigger starts there. The technician marks "revision seen", the live card becomes *superseded*, and the card and the Change strip go on the lead's handover list until a re-verified revision is up. A safety station shows its Stop Card meanwhile (Santa). This closes the gap Halvard warned about: "between me flagging and that person walking over, a wrong card stays up. On a soldering station that's the time somebody gets hurt" (Halvard, alone). It also keeps printed pages honest: "a page that says 'revision so-and-so' is wrong the day the revision changes" (Halvard, alone). Reprints come from hall stock the same day, not after a week or more (Halvard).
- **Tally items feed card steps.** Once the tally is sorted, the routine questions a card can carry become card steps: "Which revision is which, by the markings on the board, and where the spare battery trays are." (Halvard, alone). Soldering stays at the bench, because "mostly right is how someone gets burned." (Halvard, alone), and no card ever says "joint should be shiny" (Halvard). The tally stays at hall level and must not become "one more number somebody holds against a hall." (Bram).
- **Stop Card.** Stations nobody has classified stay blocked until technicians and Quality classify them. Bram could not list them himself (Bram, alone; Santa). Newcomers will not pull a card on their own: "They won't pull a card on a station they've been told is right. They'll think they are the mistake." (Halvard, alone). So pulling a card uncovers a Stop Card printed with our wording: *"This station is not checked right now. Do not start it. Call the shift lead."*
- **Withdrawal and handover.**
  - **Who pulls today.** Pulling a card is the lead's call, with no written rule. Bram expects a setup technician to have a say at safety stations (Bram, alone). Whoever spots a suspect soldering card fetches Halvard, and whoever knows the station decides what goes back up (Halvard, alone).
  - **Team proposal: pulling and replacing.** The shift lead pulls. At safety stations only a technician puts a new revision up. If the hook is free, the new revision goes up at once, and spares still out are logged as *unrecovered*: "A station that's wrong is wrong now, not when the paperwork clears." (Halvard, alone).
  - **Team proposal: handover.** The lead checks the cards against the Change strip and swaps stale ones.
  - **When the pilot stops.** One stale card does not stop it: "You don't stop the whole floor for one, but you don't leave it hanging either." (Halvard, alone). Bram calls it "a floor problem, not a paperwork problem" (Bram, alone). A wrong card at a **safety** station does stop the pilot (Bram).
  - **October without a free verifier.** An unverified safety station stays stopped, because "a wrong card at a station that can hurt an elf is worse than a busy veteran" (Santa). Plain stations stay open. Bram's sticking point with "send them to a person" is that nobody is free in October (Bram, alone).
- **First-Hour Walk and Change strip.** Both are built from verified revisions. The Change strip lists what changed **in this hall** since last season, never anything about one elf. Every arrival gets both on paper, including the ~900 late starters (Saga). Using them is optional and nothing is logged. Eira: "I don't see a concern in that. Nothing is recorded about the elf, and nobody is sorted into a category." (Eira, alone). Mira wants plain orientation, never a page telling elves what they 'should already know' (Mira, alone).
  **Spoken returner welcome.** During the walk the lead may ask "Have you worked other seasons, here or in another hall?" The answer is voluntary, nothing is written down, and it never changes placement. Eira: "If it's truly voluntary, and truly nothing is written down, then it's a conversation, and we don't regulate conversations." She doubts it stays voluntary with the lead standing in front of the elf, and warned: "If it changes where she's placed or how she's treated, then it's no longer nothing" (Eira, alone). This is Santa's returner test: on day one, someone already knows she has been there before (Santa).
- **Revision history.** Every verified revision stays in the app, with roles only in reports, so the know-how outlives the people who wrote it (Halvard).

## How we measure success

Reports stay at **hall level**. Eira was shown hall counts of station cards with no names, roles, shifts or durations. She called them "a record about equipment and about the hall" and said "as you've described it, I wouldn't open with 'no'" (Eira, alone). That is her view, not Council approval.

- **Small groups.** We hide cells under 5. That floor is the team's proposal, because Eira would not set one (Eira). We also hide units with one technician or one shift, where an "unchecked" count is "as good as a name" (Eira, alone).
- **Use.** We publish weekly snapshots. Nobody may use the counts to judge a hall's people: "Once the question becomes 'whose station is this?', it is no longer about equipment." (Eira, alone).

| Problem | Metric | Method and limit |
| --- | --- | --- |
| (1) Wrong cards | **S2 · Verified-edition coverage (primary)** | A baseline, then weeks 1–4, over every spot, with verified current, Stop Card and unchecked counted apart. Halvard named the records to compare: cards, whiteboard and hall spreadsheet, "and in the end I trust my ears over any of them." (Halvard) |
| (1) Wrong cards | **Days from revision seen to verified card up** | From the app's own records, as a hall median only (Eira). No baseline: nobody records the dates today, and Halvard remembers only that the last change "wasn't weeks" (Halvard). |
| (2) Questions | **S1 · Questions per newcomer** | A neutral observer's hall tally, after Council review. Fewer questions could mean elves hesitate to ask (Halvard). The observer must not be the lead who rosters or rehires (Eira). |
| (3) Returners | **S3 · First weeks felt better** | Anonymous tea-break slips, after Council review. Eira warned that an unsigned self-rating is still "a self-assessment of competence" (Eira). Who collects them is open: Bram expects "the pile sits on a bench until January" (Bram; Saga). |
| (4) Know-how | **Verified history share** | Share of stations with a verified revision history, roles only. |
| (4) Know-how | **Bench card-session hours** | Hall total only, never per technician (Eira). It answers Bram: "I'd want to know whose hours it is before I say yes." (Bram), and Santa, who wants to know "whose time it takes" (Santa). |

**Santa's December check.** Santa would not set the tests. He said he would care that no elf gets hurt or gets it wrong "because a card said something that stopped being true", heard from the elf and the veteran, and that a returner walks in on day one and someone already knows she has been there before. He would check that by asking a few returners in December (Santa). For know-how he wants to see someone new at the bench working the way the old hand did, with the old hand not worried about leaving (Santa). We ask these questions in conversation at hall level and never store the answers as fields. Santa left the method to others (Santa).

**Outside the pilot (S4–S7).**

- **S4: incidents grouped by hall.** Only after Council review (Eira, group round). How Quality hears of a harmful instruction is open.
- **S5: output and overtime no worse.** The hall splits have never been seen: "I haven't seen it, and I won't give you figures I haven't checked." (Saga, alone; Bram).
- **S6: early leaving within three weeks.**
- **S7: the exit survey.** It reaches finishers only, and phone callbacks reach about a third of early leavers (Saga). The sample has no hall field (sample data).

Time to work alone is not measured (brief §9; Eira), and coverage cannot show saved minutes or skill handed on. Santa asked for honesty here, "rather than dressing one up as the other" (Santa), and said "A document existing wouldn't convince me." (Santa).

## Conditions for starting, stopping and expanding

- **Before real elves.**
  - **Council review.** The Council sees the written design first. Eira: "that is a condition, not a courtesy" (Eira). Nothing is approved yet.
  - **Logins.** Every user gets a personal IT login, never a shared account: "A shared account is the first thing I'd push back on." (Pip, alone). IT, the Council and Helga each have a say.
  - **IT logs.** The app stores roles only, and IT's logs are never joined to it, because "'never shown to hall leads' is a promise, not a safeguard" (Eira, alone, with five written safeguards). What IT logs by default is unknown: "I can't give you a default or a retention period off the top of my head, and I'm not going to guess." (Pip, alone).
  - **Data protection.** Before real data we seek Helga Vinter's written view on wiki text and role names, as Pip asked (Pip, alone). Without it we stay on synthetic data. Any export needs her written approval; Pip will not allow one "not on my say-so" (Pip, alone; Helga, group round; company §6). Pip's two accounts of the rule differ, and Helga could not reliably be asked alone (interview host).
  - **Core systems.** No core system changes (company §6; Pip).
- **Launch.** Five things must be in place:
  - a safety-station list (Santa; Bram, alone)
  - the station-run check (Halvard)
  - Halvard's tally sorted (Halvard)
  - an answer to Bram's "whose hours". Bram has no procedure for setting October time aside (Bram, alone), and October to December is no for extra veteran work (Bram).
  - the IT and hall split in writing: "I'd want that in writing before I touch anything." (Pip, alone)

  The pull, put-back and handover rules are **team proposals**.
- **Card ownership: evidence, not a pick.**
  - **Nobody has named an owner.** Santa: "I don't know who holds that today, and I won't guess." A one-hall trial is Bram's "call and Mrs. Claus's, not mine to promise" (Santa, alone). Bram and Tove each declined the card job (Bram; Tove, group round).
  - **What Mrs. Claus wants.** She would look at ownership after the Night. Before deciding she wants to know who writes the cards, who reads them and what went wrong when one was out of date, heard from the halls and from Quality, and what the owner would give up (Mrs. Claus, group round).
  - **What we bring.** The pilot's station records answer those questions at hall level. We bring them to her; we do not name the owner.
  - **What any owner needs.** Halvard: they must have stood at the station, hear when a revision changes, and have the time (Halvard). Pip's one "no" is an app with no named owner (Pip, alone).
- **Stop.** The pilot stops if:
  - a card at a **safety** station is wrong or out of date (Bram)
  - veterans are pulled off the floor in weeks Bram cannot spare them (Bram)
  - an elf is hurt, or a veteran is "treated as a source to be mined instead of asked" (Santa).
- **Expand.** Bram wants veterans interrupted less in October and shadowing time down, counted in hours and not in sheets handed out, with output and overtime no worse (Bram). Santa wants more than one hall first: "Six halls have six ways of working, and a good result in one could be down to one good lead." (Santa, alone).

## Money and Year 2

The budget is decided in February (brief §2). We ask for a few person-days of technician time in January and February, on existing stock, with a go/no-go rule set in advance (walk and card against spoken orientation; app against a binder). Bram has slack then, "so the hours exist, but they aren't free" (Bram). Santa: "those hours aren't free. Every veteran who teaches in October is a veteran not making toys, and Bram feels that." (Santa, alone). **"6 person-days"** is the team's draft assumption and has no budget behind it.

Nobody knows who pays for something under €50,000. Bram: "Budget and signing aren't in my files" (Bram, alone). Pip: "I can't give you a tidy rule on that." (Pip, alone). Edwin assumes whoever owns the budget it comes from decides (Edwin, group round). Who looks after the app in Year 2 is unknown. Santa named Mrs. Claus, Bram and Pip as people to ask, not as owners (Santa, alone). **Team assumption:** IT hosts the app and a hall role owns accuracy on the floor (Pip). Santa wants the whole-year cost, whose time it takes, who is named to look after it, "and what happens if that person leaves. We have enough things that only one person understands" (Santa, alone).

**Year 2 options for returners, not in the pilot.** The pilot gives moved returners only the walk, the Change strip and a spoken welcome. Three bigger steps would each need their own Council review first:

- **An optional summer message** in the elf's own language, giving her hall, start date and whom to find on day one. Mira would welcome it if replies are not required, opens are not tracked, and a one-tap opt-out says it does not count against her (Mira, alone). Eira asked what elves were told when they signed, and who reads the replies (Eira, alone). Saga does not know how long ElfHR keeps contact details (Saga).
- **Placing returners back in the hall they know.** Acting on a returner's answer turns a conversation into something the Council wants to see (Eira, alone). A written "returning elf" flag for the lead is an individual-level record (Eira). Nobody could name who owns the placement rule (Saga, alone).
- **A shorter classroom track for returners.** It changes where returners spend their working days, so Saga and Eira expect the Council to look. The hall must also be ready, since a returner sent where nobody has time is "not a benefit to the elf" (Saga; Eira).

**Left out of the 10 December pack on purpose.**

- **Anonymous near-miss notes for each station.** On a single station and shift they can identify a worker (Eira).
- **Counts of who can run a station, and readiness sign-offs.** Eira called a veteran's sign-off "an individual assessment, whatever name you give it" and said "A tool that counts who has worked which station is measuring individuals, even if the output is a group figure." (Eira).
- **Three separate apps.** We build one instead.
