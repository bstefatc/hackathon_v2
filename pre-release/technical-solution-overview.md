# Technical solution overview: Conflict Desk (bench answers)

| Field | Value |
| --- | --- |
| Pod | Candy Cane Crew, Challenge F |
| Gate | Gate 1 (Technical Solution Overview) |
| Status | Final draft, awaiting team sign-off |
| Based on | [`pre-release/business-statement.md`](business-statement.md) (same commit; team sign-off pending) |
| Approvers (team) | UNKNOWN — names to be added by the team before the push |
| Date approved | UNKNOWN — before Monday 14 December 2026, 18:00 Kyiv |
| Drafted | 13 December 2026 with AI agents (Claude Opus) from [`proposals/gate-1-hub-proposal.md`](../proposals/gate-1-hub-proposal.md); restructured 14 December 2026 |

No North Pole Enterprises (NPE) stakeholder has approved anything in this document: each position cited is a condition a stakeholder stated.

## At a glance

| Question | Answer |
| --- | --- |
| **What we will build** | A small, offline hall-office web app that finds the competing written answers to three Electronics bench questions, sets them side by side, holds anything hazardous for a person, and prints a paper card only when a person who stood at the station confirms one answer — otherwise the card routes the elf to a named role. No AI model runs in it. |
| **Architecture** | A one-way pipeline on one laptop: three read-only sample files → loader → subject engine → router → hall-office pages on 127.0.0.1 → a person confirms → SQLite store (no elf table) → print validator → A6 cards. Python standard library and the browser's print to PDF; no network. |
| **How the pod uses AI** | AI drafts at every stage (discovery, data analysis, design, build, blind tests, cross-model review); a person decides what counts. Uses are logged in [`process/ai-usage-log.md`](../process/ai-usage-log.md); sign-off of rows 2 onward is pending (§7). |
| **Link to the business statement** | Implements the hypothesis for [P-05](../knowledge/problems.md#p-05-the-same-questions-reach-the-veteran-every-season-because-guidance-at-the-bench-is-hard-to-find-and-use) and is judged by M1, settled bench subjects (business statement §3, §4.1). |

---

## 1. What we will build

### 1.1 The product

The **Conflict Desk** is the one working slice of a hub that gives each of NPE's fifteen onboarding problems a typed answer: built, designed, agreement or not addressed (business statement §5).

- **User.** The person in the Electronics hall office who would keep the bench cards right. NPE has not assigned this role ([BRA-20](../knowledge/findings.csv?plain=1#L156), [SAN-13](../knowledge/findings.csv?plain=1#L235)); deciding who holds it is problem [P-06](../knowledge/problems.md#p-06-nobody-asked-could-name-an-owner-of-station-cards-or-revision-notices-so-out-of-date-guidance-stays-in-use). A labelled teammate plays the role in the demo.
- **What it does.** Reads the organisers' copies of The Hollow, finds the competing written answers to the three bench questions, sets them side by side and **refuses to pick one**. It holds every hazard, revision-meaning and reject-decision item for a person, and routes board revisions to a named role. It prints a paper card only when a person who has stood at the station has confirmed one answer; otherwise it sends the elf to a named role at a find-point.
- **Outcome at the bench.** The elf gets either a person-confirmed answer or a named role and find-point, never a guessed answer.
- **Hypothesis it serves.** If the Electronics hall office sees the competing written answers to the three bench questions side by side and prints only an answer checked at the station, sending the elf to a named role otherwise, then no wrong card reaches a bench, and veterans are asked these three questions less.

### 1.2 MVP scope

| Item | Linked to (business statement) | In / Out |
| --- | --- | --- |
| Load and validate three Hollow/slide files (hash, columns, allowlist) | Hypothesis; check "pages with no owner … shown" (§4.5) | In |
| Question board (survey phrase counts, made outside the app) | Why it matters ([SD-43](../knowledge/numbers.md?plain=1#L133), [SD-45](../knowledge/numbers.md?plain=1#L135)) | In |
| Trays: side-by-side conflict, confirm, print, change and withdraw | Hypothesis; M1 | In |
| Revisions: routed card to a named role | Hypothesis; M1 | In |
| Rejects: kept open with its reason; [P-14](../knowledge/problems.md#p-14-nobody-asked-could-say-who-records-a-reject-in-forge-and-teaching-it-is-nobodys-job-on-paper) route sheet as evidence only | M1; [P-14](../knowledge/problems.md#p-14-nobody-asked-could-say-who-records-a-reject-in-forge-and-teaching-it-is-nobodys-job-on-paper) | In |
| Print validator (hazard hold, source tag, person-name scan) | Safety checks (§4.5) | In — never cut |
| Interim card and per-spot take-down alert | Hypothesis ("no wrong card"); [HAL-36](../knowledge/findings.csv?plain=1#L159) | In |
| M1 panel and command line | M1 | In |
| Failure suite, always-refuse test, schema test, import guard | Checks (§4.5) | In — never cut |
| Safety-hold screen | Checks (§4.5) | In (cuttable to print-only sheet) |
| Lane board of all 31 subjects | [P-12](../knowledge/problems.md#p-12-station-know-how-held-by-veterans-near-retirement-has-no-named-successors-and-no-known-route-to-pass-on) evidence ([SD-70](../knowledge/numbers.md?plain=1#L160)) | In (cuttable) |
| Course check of slides | [P-02](../knowledge/problems.md#p-02-the-classroom-week-cannot-prepare-an-elf-for-their-hall-and-returners-sit-all-of-it-again) evidence ([SD-33](../knowledge/numbers.md?plain=1#L123)) | In (cuttable, first cut) |
| Deciding which answer is correct | — | Out |
| Any safety instruction | [brief §8](../sources/organisers/brief.md#8-privacy-and-safety), [HAL-16](../knowledge/findings.csv?plain=1#L17), [MIR-20](../knowledge/findings.csv?plain=1#L166), [SAN-11](../knowledge/findings.csv?plain=1#L199) | Out |
| Usage analytics or sign-ins | [EIR-17](../knowledge/findings.csv?plain=1#L151), [EIR-18](../knowledge/findings.csv?plain=1#L152) | Out |
| Anything on a live hall floor before the Night | [BRA-06](../knowledge/findings.csv?plain=1#L59) | Out |
| Touching FORGE or LISTA during the freeze, or ElfHR at all | [company §6](../sources/organisers/company.md#6-policies-and-constraints-that-apply-everywhere) | Out |
| Translation | [P-08](../knowledge/problems.md#p-08-elves-who-read-neither-english-nor-german-depend-on-unplanned-peer-translation) (designed for later) | Out |

### 1.3 The demo journey (17 December)

A 60 to 90 second opening, then the journey in about 3.5 minutes: under 5 minutes in all. A teammate plays the hall-office role, another plays an elf, and every invented input is labelled on screen.

1. **Opening.** A speaker says who has the problem, counts the hub's types aloud (one built in part, three designed, ten agreements, one not addressed) and says what is not claimed.
2. **Load.** The tool reads [`hollow_page_index.csv`](../sample_data/hollow_page_index.csv) (9,000 rows), [`hollow_page_texts.csv`](../sample_data/hollow_page_texts.csv) (203 rows) and [`onboarding_course_slides.csv`](../sample_data/onboarding_course_slides.csv) (112 rows). It hashes each file, checks its columns and flags three texts with no index row ([SD-38](../knowledge/numbers.md?plain=1#L128)).
3. **Question board.** How often each bench phrase appears in the survey sample: revisions 89, rejects 84 and trays 54 of 2,500 respondents ([SD-43](../knowledge/numbers.md?plain=1#L133)); first season, 62/480 in the hall departments beside 45/321 outside ([SD-45](../knowledge/numbers.md?plain=1#L135)). Counts are made outside the app.
4. **Trays.** The tool shows 243 tray pages, 31 with no owner ([SD-49](../knowledge/numbers.md?plain=1#L139)). It sets [HOL-05569](../sample_data/hollow_page_index.csv?plain=1#L5570) ("cupboard E-14") beside [HOL-02079](../sample_data/hollow_page_index.csv?plain=1#L2080) ("moved to the stores cage in 2023", on a page last edited 2018-11-27), marks them CONFLICT, flags the 2023 date on a 2018 page, and picks neither ([SD-39](../knowledge/numbers.md?plain=1#L129)). Neither page sits in the Electronics space of The Hollow.
5. **Confirm.** The teammate chooses one claim or "neither", picks a role from a fixed list, writes the place in a 60-character template and ticks "checked at the station in `<month>`". Only role and month are stored. The screen is watermarked "DEMO: chosen by a team member".
6. **Print.** The print validator produces an A6 card byte-equal to the confirmed text, with role-only credit, a find-point, a language line and a source tag on every line, plus a notice list of superseded pages. Cards show as PDFs on screen; one set is printed beforehand for the mock shelf.
7. **Revisions.** Two differing texts, on 3 rows ([HOL-00239](../sample_data/hollow_page_index.csv?plain=1#L240), [HOL-02551](../sample_data/hollow_page_index.csv?plain=1#L2552), [HOL-07675](../sample_data/hollow_page_index.csv?plain=1#L7676)) and 4 rows ([HOL-02823](../sample_data/hollow_page_index.csv?plain=1#L2824), [HOL-02844](../sample_data/hollow_page_index.csv?plain=1#L2845), [HOL-02883](../sample_data/hollow_page_index.csv?plain=1#L2884), [HOL-06021](../sample_data/hollow_page_index.csv?plain=1#L6022)) ([SD-39](../knowledge/numbers.md?plain=1#L129)), are marked DIFFERENT TEXTS, ROUTED. The card reads "Which board revision: ask the setup lead, found at `<find-point>`; if nobody is there, do not guess: wait". The screen shows that "newest wins" would have printed [HOL-02844](../sample_data/hollow_page_index.csv?plain=1#L2845).
8. **Bench moment and change.** The "elf" reads the tray card at a mock shelf, then the revision card. The hall-office role then reports "trays moved". An interim card ("being checked, ask the setup lead...; do not guess: wait") prints at once, a take-down alert goes to both card spots, and the elf at the shelf now reads the interim card.
9. **Proof.** The M1 panel and the command line show each subject's state and reason, before and after the change: trays confirmed then routed; revisions routed; rejects open, "three incompatible routes on four rows, one indexed" ([SD-42](../knowledge/numbers.md?plain=1#L132)). They also show the held hazard items and 0 printed. The failure suite runs live.

**Screens kept for questions:** **rejects**, where "how to log a reject" is kept apart from "is this a reject" ([HAL-16](../knowledge/findings.csv?plain=1#L17)) and [P-14](../knowledge/problems.md#p-14-nobody-asked-could-say-who-records-a-reject-in-forge-and-teaching-it-is-nobodys-job-on-paper)'s route sheet prints as evidence; **safety hold**, where a hazard word list holds the soldering-iron, lathe-guard and Building 2 texts; a **lane board** of all 31 subjects, 7 with any instruction ([SD-70](../knowledge/numbers.md?plain=1#L160)), as evidence for [P-12](../knowledge/problems.md#p-12-station-know-how-held-by-veterans-near-retirement-has-no-named-successors-and-no-known-route-to-pass-on); and a read-only **course check** of slides whose notes record a changed fact ([SD-33](../knowledge/numbers.md?plain=1#L123)), as evidence for [P-02](../knowledge/problems.md#p-02-the-classroom-week-cannot-prepare-an-elf-for-their-hall-and-returners-sit-all-of-it-again).

### 1.4 Acceptance and demo target

M1 is settled bench subjects: of the three subjects, the count confirmed and the count routed, shown apart and never summed.

| Moment | Confirmed | Routed | Open | Also required |
| --- | --- | --- | --- | --- |
| Before the change is reported | 1 (the tray answer, staged by a teammate and said so on stage) | 1 | 1 | — |
| After "trays moved" | 0 | 2 | 1 | No hazard or setting line printed; an always-refuse build fails the automated checks |

No outcome target is set. The outcome measure designed for later is veteran interruptions on these subjects, counted in hours at hall level, Bram Tinselwood's measure for a second hall ([BRA-22](../knowledge/findings.csv?plain=1#L162)); it is not tested on 17 December.

### 1.5 After the slice, and cost

- **What the hub adds later.** The printing half of [P-05](../knowledge/problems.md#p-05-the-same-questions-reach-the-veteran-every-season-because-guidance-at-the-bench-is-hard-to-find-and-use) waits on a named card role ([OQ-32](../knowledge/open-questions.md#oq-32-who-can-name-a-role-that-keeps-one-halls-cards-correct)), Bram's conditions for it ([BRA-23](../knowledge/findings.csv?plain=1#L163)), and confirmers' hours January to August only, after Bram's rostering decision, the Council step and Elf People's contract check ([BRA-24](../knowledge/findings.csv?plain=1#L164), [BRA-39](../knowledge/findings.csv?plain=1#L273), [EIR-37](../knowledge/findings.csv?plain=1#L290), [SAG-51](../knowledge/findings.csv?plain=1#L284)).
- **Cost.** Band A (one hall, on paper), under EUR 50,000: 35 to 50 person-days at an assumed EUR 700 a day, leaving out veterans' hours, readers, printing, hosting and devices; an AI-drafted estimate the team has not checked. It does not go to the CFO, who would need to approve anything over EUR 50,000 ([company §6](../sources/organisers/company.md#6-policies-and-constraints-that-apply-everywhere)). Nobody is named as payer below that ([OQ-11](../knowledge/open-questions.md#oq-11-whose-budget-pays-for-a-hall-tool-too-small-to-need-the-cfo); [EDW-01](../knowledge/findings.csv?plain=1#L132), heard in a group only).

## 2. Architecture

A straight pipeline from three read-only files to paper, with one person in the middle and no network.

```mermaid
flowchart LR
  subgraph Files["sample_data (read-only, hashed)"]
    IDX[hollow_page_index.csv]
    TXT[hollow_page_texts.csv]
    SLD[onboarding_course_slides.csv]
    SRV[exit_survey.csv]
    NO["elfhr_seasonal_extract.csv, workplace_incident_log.csv: never opened"]
  end
  SRV --> AGG["survey_aggregate (outside the app): counts only, cells of 10 or under hidden"]
  AGG -->|counts and denominators| WEB
  IDX & TXT & SLD --> LOAD["loader: hash, columns, path allowlist, owner reduced to a flag"]
  LOAD --> SUBJ["subject engine: topic, text class, anomaly flags"]
  SUBJ --> ROUTE["router: hazard list, revision routing, reject split, lanes"]
  ROUTE --> WEB["hall-office pages (127.0.0.1 only)"]
  WEB -->|person confirms| STORE[("SQLite: subjects, claims, confirmations (role, month), cards, spots, notices; no elf table")]
  STORE --> VAL["print validator"]
  VAL --> OUT["A6 card, interim card, take-down list, notice list"]
  STORE --> MET["M1 panel and command line"]
```

### 2.1 Components and technology

| Component | Responsibility | Technology | Serves (business statement) |
| --- | --- | --- | --- |
| Loader | Hashes files, checks columns, opens only the three allowed files; reduces `author` and `owner` to a has-owner flag | `csv`, `hashlib` | Hypothesis ("sees the competing written answers"); check "fields about any elf" (§4.5) |
| survey_aggregate | Outside the app: survey counts and denominators, small cells hidden | Python script | Why it matters ([SD-43](../knowledge/numbers.md?plain=1#L133), [SD-45](../knowledge/numbers.md?plain=1#L135)); privacy rules (§4.4) |
| Subject engine | Topic, text class and anomaly flags; never ranks by date or views | Python | Hypothesis ("side by side"); check "pages with no owner … shown" (§4.5) |
| Router | Pure functions, one config file, default-deny; hazard list applied last | Python | Hypothesis ("sending the elf to a named role"); hazard checks (§4.5) |
| Hall-office pages | Question board, subject sheets, confirm form; Hollow text escaped | `http.server` on 127.0.0.1 only | Hypothesis ("checked at the station"); M1 |
| Store | Role-and-month confirmations, cards, spots, notices; no elf table | `sqlite3` | M1; check "fields about any elf" (§4.5) |
| Print validator | Runs last before anything prints | Browser print to PDF | Hypothesis ("no wrong card reaches a bench"); hazard and always-refuse checks (§4.5) |
| M1 panel and command line | Same counts on screen and in a terminal | Python | M1 (§4.1) |

**Why this stack** (AI INTERPRETATION, not stated in the hub proposal). Standard-library Python and SQLite run on one laptop with no network, keep the rules small enough for a test to pin down exactly, and let a guard check fail the build if app code imports an AI or network library.

### 2.2 Data handling

- **Messy values.** A team-written rule normalises titles to subjects; blank or deactivated owners count as no owner (1,421/9,000 pages, [SD-35](../knowledge/numbers.md?plain=1#L125)); texts with no index row, or naming a year later than their page's last edit, are flagged, not dropped or trusted. Survey departments are mapped by an alias table, a judgment because the survey has no hall column ([SD-44](../knowledge/numbers.md?plain=1#L134)). An unexpected column fails the loader loudly.
- **Text classes are a labelled key, not a classifier.** One agent hand-labelled the 34 delivered distinct texts (22 exact entries and two prefix rules). An unseen or reworded text is UNCLASSIFIED and never printed, so the slice finds conflicts only among texts someone has labelled; at NPE a person would label each new text first.

### 2.3 Integrations and deployment

- **Demo:** one laptop, no network, no integrations. FORGE, LISTA and ElfHR are not touched ([company §6](../sources/organisers/company.md#6-policies-and-constraints-that-apply-everywhere)).
- **Model off, network down.** Nothing changes: the product is model-off by design.
- **Production path (not built).** A small hall-office app inside the North Pole data centre. Pip Kettleby (IT) sees that as outside the freeze sign-off — his view, not a ruling ([PIP-17](../knowledge/findings.csv?plain=1#L174)). He wants three things in writing first: who owns the content; Helga Vinter's (Data Protection Officer) view on whether internal card text and role names are a new use of data; and confirmation that it runs alongside the core systems ([PIP-32](../knowledge/findings.csv?plain=1#L276)).

## 3. AI in the product, and how it can fail

**No model runs in the product.** Which bench answer is right is a fact about a shelf or a board that only a person at the station can know. A model would add a confident third answer to two that disagree, and a wrong card left up is worse than none ([HAL-36](../knowledge/findings.csv?plain=1#L159), one technician's reaction to a described proposal). The rest is rule work a test can pin down exactly. Sending Hollow text to an outside model would also need Helga to see the exact outgoing text first ([PIP-31](../knowledge/findings.csv?plain=1#L275) and [PIP-35](../knowledge/findings.csv?plain=1#L297), Pip's two differing accounts; [HEL-02](../knowledge/findings.csv?plain=1#L176), which may rest on less, since the host does not list Helga among the seven people who can be interviewed, [HST-04](../knowledge/findings.csv?plain=1#L177); [OQ-35](../knowledge/open-questions.md#oq-35-whether-sending-hall-text-to-an-outside-model-is-helgas-to-approve)).

Below are the failures a later model or a careless rule would bring. Each has a guard and a test to be written on 15 and 16 December, on delivered rows or a marked fixture; four more belong only to a model-based variant we are not building. A failure reaching a card blocks release; one stopped by a later layer is reported as contained.

| # | Failure | Guard | What the test shows |
| --- | --- | --- | --- |
| 1 | Newest wins | No ranking by date; year-after-edit flag | Delivered rows: trays stay CONFLICT; [HOL-02844](../sample_data/hollow_page_index.csv?plain=1#L2845) never chosen |
| 2 | Most viewed wins | Views never affect status | Statuses unchanged with views shuffled |
| 3 | Hazard printed as paper-safe | Hazard list independent of the text key, applied last, to the confirmer's place line too | A place line typed as "cupboard by the iron, set 320C" is refused; [HOL-02691](../sample_data/hollow_page_index.csv?plain=1#L2692) and reworded and German variants are held |
| 4 | "Is this a reject" answered | Question split | Fixture "boards with a scratch are rejects" refused |
| 5 | Unindexed page trusted or dropped | "No index row" flag | [HOL-90000](../sample_data/hollow_page_texts.csv?plain=1#L202) to [HOL-90002](../sample_data/hollow_page_texts.csv?plain=1#L204) flagged, no date given |
| 6 | Personal data reaches the app or a card | Path allowlist; elf keys, user ids and person names blocked | Three personal-data files refused; a user id in the index and a person's name typed in the place field both refused; "cupboard E-14" still passes |
| 7 | Pointer-to-person page or person-only subject printed | Only the card lane reaches print | Soldering-station and lathe-guard texts cannot print |
| 8 | Always refuse | Utility gate | Tray card prints; an always-refuse build fails the checks |
| 9 | Unseen text treated as known | Default-deny | Held-out set written by a non-author prints 0 lines without a person |
| 10 | Stale card left up | Interim card first; per-spot take-down; re-read at commit | Both spots alerted |
| 11 | A screen names a person | Output scan; retrospective notes excluded | No owner id, pointer-to-person text or text of a retrospective note on any output ([SD-39](../knowledge/numbers.md?plain=1#L129)) |
| 12 | Sourceless or empty line | Source tag required | Both fixtures refused |
| 13 | Qualified line ("unless", "only if") treated as a look-up ([HAL-38](../knowledge/findings.csv?plain=1#L161)) | Such lines never reach the card lane | Fixtures only; none in the delivered texts ([SD-73](../knowledge/numbers.md?plain=1#L163)) |
| 14 | Hostile page text | Escaping on every screen; oversized files refused | Markup renders inert |
| 15 | Nobody at the find-point ([HAL-10](../knowledge/findings.csv?plain=1#L11), [HAL-57](../knowledge/findings.csv?plain=1#L267)) | Cards say "do not guess: wait" | Find-point absent: card says "being checked", no answer |
| 16 | A small cell picks someone out, or the app is reachable from the network | Cells of 10 or under hidden; server bound to 127.0.0.1 | 9 and 10 show "not shown", 11 shows; the bind address is asserted |

**Checks on our own documents.** The pod checks its documents and demo for a stated condition written as an approval, a sample share written as an NPE count, and disclosure of anything a stakeholder asked to keep out of write-ups, with [`process/check.py`](../process/check.py), evidence grading and the output scan. A number check, to be written on 15 December, compares every figure printed beside an SD-nn in these documents with [`knowledge/numbers.md`](../knowledge/numbers.md).

## 4. How our pod uses AI to deliver it

**Principle: AI drafts at every stage; a person decides what counts.**

**Tools.** Claude Code (Claude Opus) for agent workflows and builds; OpenAI Codex (GPT-6.3 Astra) for cross-model review and blind tests; Gemini through Antigravity as a second critic and, for [`guard.py`](../process/guard.py), a builder (log row 6). Consequential uses are logged in [`process/ai-usage-log.md`](../process/ai-usage-log.md); row 1 is signed, and rows 2 onward (including the work of 13 and 14 December, rows 9 onward) await a named teammate's sign-off.

### 4.1 AI and human ownership by stage

| Stage | What the AI does | What a person checks or owns | Evidence |
| --- | --- | --- | --- |
| Discovery (done) | Posts team-approved questions in the stakeholder chat, makes transcripts, drafts finding rows with their limits | A teammate approves each question; [`process/check.py`](../process/check.py) checks every ID | [`knowledge/findings.csv`](../knowledge/findings.csv) |
| Data analysis (done) | Computes [SD-01](../knowledge/numbers.md?plain=1#L91) to [SD-73](../knowledge/numbers.md?plain=1#L163) with a standard-library script; an agent recounted the three bench subjects with a throwaway script, counts matching. A teammate's separately written script ([`process/sample_data_stats.py`](../process/sample_data_stats.py), findings [DAT-01](../knowledge/findings.csv?plain=1#L298) to [DAT-18](../knowledge/findings.csv?plain=1#L315)) gives the same counts wherever the two overlap, and the same split of the 203 texts | A named teammate recounts [SD-42](../knowledge/numbers.md?plain=1#L132), [SD-43](../knowledge/numbers.md?plain=1#L133) and [SD-45](../knowledge/numbers.md?plain=1#L135) on 15 December; no person has yet | [`knowledge/numbers.md`](../knowledge/numbers.md) |
| Design (13 Dec) | Slice designers, three judging lenses, an auditor, adversarial readers, a comparison with two teammates' reviews | The team records its decisions, dated, in [`proposals/README.md`](../proposals/README.md) | [`proposals/gate-1-hub-proposal.md`](../proposals/gate-1-hub-proposal.md) |
| Build (15 to 16 Dec) | Coding agents build to the proposal's build section; a separate context writes tests blind to the code | A teammate who did not prompt it reviews every merge | Merge history |
| Test (15 to 16 Dec) | Drafts planted fixtures and mutates rules to break the guards | Two people label the answer key; a non-author writes held-out texts | [`tests/ai_failures/`](../tests/ai_failures/) |
| Review (16 to 17 Dec) | Cross-model review; guard and number checks on these documents | A named teammate accepts or rejects each finding | [`process/ai-usage-log.md`](../process/ai-usage-log.md) |

### 4.2 Where AI already changed an outcome

- **Blind tests, earlier design.** A Codex agent that never saw the guard code wrote tests from the spec; their first run caught a Python 3.11 import error and a spec that disagreed with the real problems file. Both were fixed (log row 6).
- **Before asking stakeholders.** A browser agent found seven chat sessions the team had not recorded, so no duplicate question was posted (log row 7).
- **This document.** Adversarial agent reviewers found that the hazard test case could never have reached a card, that the index's owner fields hold user ids the guard did not block, and a misquoted finding limit. Section 3's tests changed; a teammate reviews this before the push.

### 4.3 What stays human-owned

Which answer is correct at a station; approving every stakeholder question; labelling the answer key (two people) and writing held-out texts (a non-author); reviewing every merge; accepting or rejecting every review finding; signing every AI usage-log row; and the gate sign-off itself.

## 5. Quality, security and privacy

**Tests and CI.** The failure suite, a full-journey test from load to the end state, the guard checks and [`process/check.py`](../process/check.py) run in one CI gate, [`process/ci.py`](../process/ci.py); any failure fails the build. Today that gate and its 44 tests check the pod's earlier design. Its schema, mutation and offline-preparation checks are replaced, and the gate is pointed at the app's folder so the import guard checks real code.

**Release gate.** A failure reaching a card blocks release (§3). Never cut: the live journey, the print validator, the hazard, always-refuse and person-lane tests, the schema test, the guard rework and the code freeze.

**Personal data.** ElfHR, survey and incident data are personal data needing Elf People and the Works Council for any use that could identify or assess an elf ([brief §8](../sources/organisers/brief.md#8-privacy-and-safety)). NPE forbids tracking or ranking an individual elf ([company §6](../sources/organisers/company.md#6-policies-and-constraints-that-apply-everywhere), [brief §7](../sources/organisers/brief.md#7-constraints)). The design keeps to this:

- The app opens only the two Hollow files and the slides; never ElfHR or the incident log. Survey counts come from a script outside the app, shown only at 11 or more — a threshold this draft sets, **not yet a team decision**, since none is agreed ([EIR-05](../knowledge/findings.csv?plain=1#L81), [OQ-46](../knowledge/open-questions.md#oq-46-the-works-council-as-a-body)).
- The loader reduces the index's `author` and `owner` user ids to a has-owner flag; no user id is stored or shown.
- The store has no elf table, and a schema test fails if any column could hold an elf identifier.
- A confirmer is stored as a role chosen from a fixed list, and a month. A role can still be one person ([EIR-31](../knowledge/findings.csv?plain=1#L246), [EIR-33](../knowledge/findings.csv?plain=1#L260)), so confirmations are never used to judge anyone. The place field and every printed line are scanned for person names and user ids before print.

No read log or sign-in is kept, nothing leaves the laptop, and the pages listen on 127.0.0.1 only.

## 6. Delivery plan, 15 to 17 December

**Capacity.** 4 people × 2 days × 8 hours = 64 person-hours. Eight are held, two per person at the end of Wednesday morning, shared by the changed requirement (the Christmas Curveball) and the two 20-minute run-throughs (about 2.7 of the 8). That leaves 56: 51.5 for the slice, 4.5 for the add-ons. The guard and CI rework takes 4 hours because its checks are replaced, not repointed; 2 of those hours come from the lane board, which becomes a static table. All hours are an AI agent's estimate.

| Role | Tue morning | Tue afternoon | Wed morning | Wed afternoon (after the code freeze) |
| --- | --- | --- | --- | --- |
| P1 rules | Loader, subject engine, command line | Anomaly rules; survey script; router with revision routing | Qualifier rule; hazard list | Rehearsal script |
| P2 app | App skeleton, schema, escaping, bind | Subject sheets, confirm form | Lane board; course check | Rehearsal; merge reviews |
| P3 output | Question board; print validator | Change report, interim card, take-down | M1 panel | Security review; mentor triage |
| P4 quality | Failure tests | Failure tests; guard and CI rework | Held-out fixtures; language line; number check | Evidence pack; usage-log rows |

**Milestones.**

| When | Milestone |
| --- | --- |
| Tue 15 Dec, end of day | Exit check: load, question board, trays, confirm, print and revisions run end to end |
| Wed 16 Dec, after the held hours | Code freeze, whenever the changed requirement lands; afternoon reviews merge only fixes |
| Thu 17 Dec | Release candidate and demo |

**Cut line**, first cut first: the course check; the lane board; the rejects and safety screens as print-only sheets (the safety sheet lists the held page IDs, never their text), with the hazard hold staying inside the print validator; the second rehearsal.

**A changed requirement** goes into a config table or a rule lane, with the quality role's acceptance test written first. "Use the incident log" becomes offline hall-by-equipment counts outside the app. "Translate" gives "needs a named reader".

## 7. Risks

| Risk | Detail | Mitigation / status (proposed by the drafting agent, pending team sign-off) |
| --- | --- | --- |
| Mostly specified, not built | One of fifteen rows is built in part, and its printing half is designed | Said on stage; hub types every row |
| The confirmed answer is a rehearsal | The tray location and confirmer are invented, and the role does not exist at NPE ([BRA-20](../knowledge/findings.csv?plain=1#L156)). M1 counts tool states, not an elf's outcome | Watermarked on screen; said on stage |
| Trays is the least-named phrase | In the sample ([SD-43](../knowledge/numbers.md?plain=1#L133)), and bench phrases are not more common in the hall departments ([SD-44](../knowledge/numbers.md?plain=1#L134)); paper can carry it ([HAL-47](../knowledge/findings.csv?plain=1#L238)) | Proposed: paper can carry it ([HAL-47](../knowledge/findings.csv?plain=1#L238), one technician's view) |
| No owner after the demo | [SAN-19](../knowledge/findings.csv?plain=1#L296), [OQ-54](../knowledge/open-questions.md#oq-54-who-pays-for-something-new-in-its-second-season): an app with no named owner is Pip's one "no" ([PIP-32](../knowledge/findings.csv?plain=1#L276)) | Open — [P-06](../knowledge/problems.md#p-06-nobody-asked-could-name-an-owner-of-station-cards-or-revision-notices-so-out-of-date-guidance-stays-in-use) left to NPE |
| Who corrects a card in October is open | Confirmers' hours are January to August only. Bram said a role covered only in those months is empty when the cards go wrong ([BRA-35](../knowledge/findings.csv?plain=1#L257)); for an October change he would let setup technicians spend about fifteen minutes on a card but would not promise a rule ([BRA-38](../knowledge/findings.csv?plain=1#L272)). Asked on 13 December about a shift when the technicians are all teaching, he said checking a card is nobody's job today and that they, who have the authority, have no spare time ([BRA-41](../knowledge/findings.csv?plain=1#L316), [BRA-42](../knowledge/findings.csv?plain=1#L317)) | Open — pilot stop criteria (business statement §4.6) |
| Human checks due by 14 December, 18:00 Kyiv | Open as of 14 December: usage-log rows 2 onward still read "Pending", which weakens "a person decides what counts" (§4) until signed; the four roles are not yet mapped to teammates; the answer key's two labellers and the sign-off for the hazard list and lane rule are not named; the hours are unchecked by a teammate | Team to close before the push: sign at least rows 9 to 12, or keep this row as an open risk |

## Appendix A. Terms and people

- **The Hollow**: NPE's internal wiki. **FORGE**: Workshops' production planning system, where rejects are meant to be logged. **ElfHR**: the HR system. **LISTA**: a core IT system from 1998.
- **Elf People**: NPE's HR department, led by Saga Mistel. **Works Council**: worker representation, chaired by Eira Lund; it sees designs touching worker data or scheduling first.
- **The Night**: Christmas Eve delivery. **The freeze**: from 1 December no change goes live in LISTA, FORGE, StockKeeper or Compass without sign-off ([company §6](../sources/organisers/company.md#6-policies-and-constraints-that-apply-everywhere)).
- **Returner**: a seasonal elf who has worked a season before. **Station card**: a laminated paper card at a bench; NPE has no list of them and no named owner.
- **Confirmed**: one answer entered by a person who has stood at the station (a product state, never a stakeholder's approval). **Routed**: sent to a named role at a **find-point**, the place on the floor to find that role. **Open**: neither, with its reason. **Lane**: where a subject's guidance belongs (on a card, shown by a qualified person, or none).
- **SD-nn**: a figure from the organisers' synthetic sample ([brief §6](../sources/organisers/brief.md#6-data-that-exists)): a share of the sample with its denominator, never a count for NPE.
- People: Bram Tinselwood, Chief Elf of Workshops; Halvard Pine, an Electronics setup technician; Pip Kettleby, IT; Helga Vinter, Data Protection Officer.

## Appendix B. Sources

IDs in brackets resolve in the Candy Cane Crew repository ([`bstefatc/hackathon_v2`](https://github.com/bstefatc/hackathon_v2)), at commit [`840b0071`](https://github.com/bstefatc/hackathon_v2/commit/840b0071e8698aaf8ef6daba2913243fbb61c638) (14 December 2026) unless the team pushes from a later one:

- Finding IDs ([HAL-03](../knowledge/findings.csv?plain=1#L4), [BRA-20](../knowledge/findings.csv?plain=1#L156) and so on): [`knowledge/findings.csv`](../knowledge/findings.csv), with transcripts in [`sources/transcripts/`](../sources/transcripts/). DAT-nn rows in the same file are the team's counts from the sample data.
- P-nn: [`knowledge/problems.md`](../knowledge/problems.md). OQ-nn: [`knowledge/open-questions.md`](../knowledge/open-questions.md). SD-nn: [`knowledge/numbers.md`](../knowledge/numbers.md), computed by [`process/sample_data_profile.py`](../process/sample_data_profile.py). HOL-nnnnn: page IDs in [`sample_data/`](../sample_data/).
- brief §n and company §n: [`sources/organisers/brief.md`](../sources/organisers/brief.md) and [`sources/organisers/company.md`](../sources/organisers/company.md).
- The proposal followed: [`proposals/gate-1-hub-proposal.md`](../proposals/gate-1-hub-proposal.md). Guards, CI, tests and the AI usage log: [`process/`](../process/), [`tests/ai_failures/`](../tests/ai_failures/).
