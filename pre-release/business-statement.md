# Business statement: Conflict Desk (bench answers)

| Field | Value |
| --- | --- |
| Pod | Candy Cane Crew, Challenge F |
| Gate | Gate 1 (Business Statement) |
| Status | Final draft, awaiting team sign-off |
| Approvers (team) | UNKNOWN — names to be added by the team before the push |
| Date approved | UNKNOWN — before Monday 14 December 2026, 18:00 Kyiv |
| Drafted | 13 December 2026 with AI agents (Claude Opus) from [`proposals/gate-1-hub-proposal.md`](../proposals/gate-1-hub-proposal.md); restructured 14 December 2026 |
| Companion | [`pre-release/technical-solution-overview.md`](technical-solution-overview.md) (what we build and how) |

No North Pole Enterprises (NPE) stakeholder has approved anything in this document: each position cited is a condition a stakeholder stated, not an approval.

## At a glance

| Question | Answer |
| --- | --- |
| **Who has the problem** | First-season elves at Electronics benches who keep asking the same three questions, and the setup technicians who answer them every season. The tool's user is the Electronics hall-office role that would keep bench cards right — a role NPE has not assigned ([P-06](../knowledge/problems.md#p-06-nobody-asked-could-name-an-owner-of-station-cards-or-revision-notices-so-out-of-date-guidance-stays-in-use)). |
| **Why it matters** | The written answers are missing, differ or contradict each other, so veterans' time goes on repeat questions and a newcomer can follow a wrong card. Only 38% of seasonal elves said onboarding prepared them well ([brief §1](../sources/organisers/brief.md#1-the-situation), [§5](../sources/organisers/brief.md#5-what-we-know-in-numbers)). |
| **Hypothesis** | Showing the competing written answers side by side and printing only a station-checked answer (otherwise routing the elf to a named role) means no wrong card reaches a bench and veterans are asked these three questions less. |
| **How we measure success** | Demo (17 Dec): M1, settled bench subjects, must end at 0 confirmed / 2 routed / 1 open with zero unsafe lines printed. Later pilot: veteran interruptions on the three questions, in hours at hall level ([BRA-22](../knowledge/findings.csv?plain=1#L162)), against a baseline still to be gathered. |

---

## 1. Who has the problem

### The people

| Role | How they are affected | Evidence |
| --- | --- | --- |
| **First-season elf at an Electronics bench** (who gains most) | Keeps asking three things: where the spare battery trays are, which board revision is which, and how to log a reject. Benches have no screens and phones stay in lockers, so the only source is a person. | [HAL-19](../knowledge/findings.csv?plain=1#L20) (one technician, in a group round); [HAL-10](../knowledge/findings.csv?plain=1#L11); [MIR-03](../knowledge/findings.csv?plain=1#L47) (same of Wrapping) |
| **Setup technician** (who carries the cost today) | Answers the same questions every season; when written guidance conflicts, passes them to the shift setup lead. | [HAL-15](../knowledge/findings.csv?plain=1#L16), [HAL-03](../knowledge/findings.csv?plain=1#L4) |
| **Hall-office card keeper** (the user of the slice) | Would keep bench cards right, but NPE has not given anyone that job. Bram Tinselwood, Chief Elf of Workshops, declined to name an owner ([BRA-20](../knowledge/findings.csv?plain=1#L156)); Santa did not know who holds it ([SAN-13](../knowledge/findings.csv?plain=1#L235)). In the demo a labelled teammate plays this role. | [BRA-20](../knowledge/findings.csv?plain=1#L156), [SAN-13](../knowledge/findings.csv?plain=1#L235), [P-06](../knowledge/problems.md#p-06-nobody-asked-could-name-an-owner-of-station-cards-or-revision-notices-so-out-of-date-guidance-stays-in-use) |

**Scale.** Every October about 4,000 elves arrive at NPE for the first time and about 5,500 return ([brief §1](../sources/organisers/brief.md#1-the-situation)); about 5,900 seasonal elves work in the six production halls ([brief §3](../sources/organisers/brief.md#3-how-onboarding-works-today)).

**Decision we leave to NPE.** Who owns the station cards is problem [P-06](../knowledge/problems.md#p-06-nobody-asked-could-name-an-owner-of-station-cards-or-revision-notices-so-out-of-date-guidance-stays-in-use). We do not answer it; the slice is what that person would use once named.

### What is wrong with the written answers

- **They disagree.** One Hollow tray page says cupboard E-14; another, last edited in 2018, says the trays moved to the stores cage in 2023 ([SD-39](../knowledge/numbers.md?plain=1#L129); pages [HOL-05569](../sample_data/hollow_page_index.csv?plain=1#L5570) and [HOL-02079](../sample_data/hollow_page_index.csv?plain=1#L2080)). Both sit outside the Electronics space and had 0 views last season ([`sample_data/hollow_page_index.csv`](../sample_data/hollow_page_index.csv)).
- **They are not what the elf reads.** Bench cards are not Hollow pages ([SD-49](../knowledge/numbers.md?plain=1#L139)): the texts show that the written record disagrees, not what is on the bench.
- **A wrong card is worse than none** ([HAL-36](../knowledge/findings.csv?plain=1#L159), one technician's reaction to a described proposal). The same technician caught one wrong setup that came from a stale card before anyone was hurt, and did not log it ([HAL-11](../knowledge/findings.csv?plain=1#L12), his account alone). One returner, in two other halls, said a laminated card is not always the latest version ([MIR-37](../knowledge/findings.csv?plain=1#L327)).
- **Missing evidence.** The sample incident log cannot show such a case: it has no cause field, and none of its 190 descriptions mentions a card ([DAT-12](../knowledge/findings.csv?plain=1#L309)).

## 2. Why it matters

### Cost today: veterans' time and the risk of a wrong answer

- One setup technician's paper tally recorded about **1,100 questions** last season, with about 25 questions making up roughly **70%** of the marks ([HAL-03](../knowledge/findings.csv?plain=1#L4): his benches, mostly day shifts, unseen by the team; he sorted the common questions into three kinds from memory and gave no count for any).
- **Limit:** the tally mixes routine questions with tasks that need supervision, so no share of avoidable questions or recoverable time follows from the 70% ([HAL-05](../knowledge/findings.csv?plain=1#L6)).

### The written answers do not help

| Finding | Figure | Source |
| --- | --- | --- |
| Hollow subjects with any instruction text | 7 of 31 (203 delivered text rows, 34 distinct texts); none of the 7 station-setup titles | [SD-70](../knowledge/numbers.md?plain=1#L160) |
| Battery trays | 2 instruction texts that disagree | [SD-39](../knowledge/numbers.md?plain=1#L129) |
| Board revisions | 2 differing texts | [SD-39](../knowledge/numbers.md?plain=1#L129) |
| Rejects | 3 incompatible routes on 4 rows, only 1 of them indexed | [SD-42](../knowledge/numbers.md?plain=1#L132) |

How the delivered texts were chosen is unknown ([PIP-03](../knowledge/findings.csv?plain=1#L69)).

### Onboarding outcome signals

- Santa's brief: only **38%** of seasonal elves said onboarding prepared them well ([brief §1](../sources/organisers/brief.md#1-the-situation), [§5](../sources/organisers/brief.md#5-what-we-know-in-numbers)). The survey goes only to elves who finished the season ([SAG-04](../knowledge/findings.csv?plain=1#L27)).
- Sample exit survey: **217 of 843** first-season respondents (25.7%) scored 4 or 5, against **652 of 1,551** returners (42.0%); reading 4 or 5 as "well" is our choice ([SD-16](../knowledge/numbers.md?plain=1#L106)).
- Saga Mistel (Elf People) said about **14%** of new seasonal elves left within their first three weeks — one Elf People review nobody else has checked. Elf People phones about a third of them (a sample Saga says she did not choose carefully); the reasons heard most are "I didn't know what I was supposed to do" and "I felt I was in the way" ([SAG-05](../knowledge/findings.csv?plain=1#L28)).
- **227 of 2,500** survey respondents (9.1%) name one of the three bench phrases: revisions 89, rejects 84, trays 54 ([SD-43](../knowledge/numbers.md?plain=1#L133)).
- **Contradicting evidence:** the phrases are not named more often in the hall departments. First-season: 62 of 480 (12.9%) inside against 45 of 321 (14.0%) outside, and the same holds over all seasons ([SD-44](../knowledge/numbers.md?plain=1#L134), [SD-45](../knowledge/numbers.md?plain=1#L135)). The need is not specific to the halls.

### Strategic fit and timing

- **Santa's target:** by next October a new seasonal elf works without a veteran at their elbow in half today's time, without taking more of the veterans' December ([brief §9](../sources/organisers/brief.md#9-target-outcome)). Nobody measures that time today ([brief §9](../sources/organisers/brief.md#9-target-outcome), [BRA-22](../knowledge/findings.csv?plain=1#L162)). Santa asked for honesty about what can be shown ([SAN-10](../knowledge/findings.csv?plain=1#L173)), so **we claim no effect on it**.
- **Safety comes first** ([SAN-11](../knowledge/findings.csv?plain=1#L199)).
- **Calendar:** contracts end 23 December; the 2027 budget is set in February; recruitment starts in May ([brief §2](../sources/organisers/brief.md#2-why-now)).

### What changes if the slice works

The setup technician stops being the only source for these three questions. At the bench the elf gets either a person-confirmed answer or a named role and find-point — never a guessed answer. At NPE, printing a checked answer waits on someone being named to own the cards ([P-06](../knowledge/problems.md#p-06-nobody-asked-could-name-an-owner-of-station-cards-or-revision-notices-so-out-of-date-guidance-stays-in-use)).

## 3. Our hypothesis

> **If** the Electronics hall office sees the competing written answers to the three bench questions side by side and prints only an answer checked at the station, sending the elf to a named role otherwise,
> **then** no wrong card reaches a bench, **and** veterans are asked these three questions less.

| Element | Content |
| --- | --- |
| Status | Untested. Testable only in a confirmation round after the decisions it waits on: [P-06](../knowledge/problems.md#p-06-nobody-asked-could-name-an-owner-of-station-cards-or-revision-notices-so-out-of-date-guidance-stays-in-use) and the three steps in §4.2. |
| Falsified if | In that round, a wrong or stale card is found at a bench, **or** veteran interruptions on these three questions, counted in hours at hall level, do not fall ([BRA-22](../knowledge/findings.csv?plain=1#L162), Bram's measure for a second hall, one reaction). |
| What the 17 December demo proves | Something narrower: on the delivered rows, **no answer reaches a bench card unconfirmed**. |
| Demo script for the proof | A teammate confirms the tray answer (staged, with an invented location, said so on stage), then reports that the trays moved. The end state must read **0 confirmed, 2 routed, 1 open**. It ends at 0 confirmed on purpose: the tool withdraws its own answer when the shelf moves instead of leaving a stale card up ([HAL-36](../knowledge/findings.csv?plain=1#L159)). |
| Guard against a trivial pass | A build that always refuses to print must fail our checks, so refusing everything cannot pass as safety. |

## 4. How we will measure success

### 4.1 Success metrics

| Metric | Definition | Baseline | Target | Timeframe | Method |
| --- | --- | --- | --- | --- | --- |
| **M1 — Settled bench subjects** (acceptance) | Of the three subjects, the count **confirmed** and the count **routed**, shown apart, never summed | 0 confirmed, 0 routed of 3 — by construction: no sample_data file has a confirmed or routed field ([brief §6](../sources/organisers/brief.md#6-data-that-exists)) | Demo end state: 0 confirmed, 2 routed, 1 open, after 1 confirmed before the change | 17 December 2026 demo | M1 panel and command line, from the tool's store |
| **M2 — Veteran interruptions on the three questions** (outcome) | Interruptions on trays, revisions and rejects, counted in **hours at hall level** ([BRA-22](../knowledge/findings.csv?plain=1#L162)) | UNKNOWN — needs an hours baseline gathered first; the only existing baseline is [HAL-03](../knowledge/findings.csv?plain=1#L4)'s tally (questions, not hours) | UNKNOWN — needs Bram's judgement under [BRA-32](../knowledge/findings.csv?plain=1#L228) once an hours baseline exists: whether minutes saved exceed minutes added; inputs unknown ([OQ-37](../knowledge/open-questions.md#oq-37-the-five-synthetic-datasets-and-the-tally-transcription)) | UNKNOWN — needs [P-06](../knowledge/problems.md#p-06-nobody-asked-could-name-an-owner-of-station-cards-or-revision-notices-so-out-of-date-guidance-stays-in-use) decided and the three steps below ([BRA-39](../knowledge/findings.csv?plain=1#L273), [EIR-37](../knowledge/findings.csv?plain=1#L290), [SAG-51](../knowledge/findings.csv?plain=1#L284)); then a pilot in one hall | Hall-level count, gathered by someone who is not the lead, with elves told ([EIR-21](../knowledge/findings.csv?plain=1#L170)) |
| **Guardrail — "going quiet" phrases** | Survey phrases suggesting elves stopped asking | 50 of 480 first-season hall-department respondents ([SD-48](../knowledge/numbers.md?plain=1#L138)) | Must not rise (read as counts, since one phrase per row makes shares compositional) | Later pilot | Survey counts made outside the app |

**Gate 1 success is M1.** M2 and the guardrail are defined but not yet measurable.

**Definitions.** *Confirmed* is a product term: one dated, current answer entered by a person who has stood at the station, with every other text on a notice list — never a stakeholder's confirmation. *Routed*: the card says "ask a person at the station" and names a role and find-point. *Open*: neither, with its reason shown. M1 counts the tool's states, not an elf's outcomes.

### 4.2 Conditions on the outcome measure (M2)

- **Bram's condition** also asks that shadowing time fall and that output and overtime in the first hall be no worse ([BRA-22](../knowledge/findings.csv?plain=1#L162)). Overtime by hall would be a new request to Elf People, which the Works Council should see, with small groups combined ([SAG-45](../knowledge/findings.csv?plain=1#L232)).
- **Baseline access:** the technician would show his tally if he stands by while it is read, it adds no October typing for him and it is used to help elves at the station ([HAL-26](../knowledge/findings.csv?plain=1#L98), in a group round). On his account only the veteran at the station could note teaching time, on paper, at a cost in attention ([HAL-50](../knowledge/findings.csv?plain=1#L249)).
- **Judging the trade-off:** "Show me the output I lose and what I get back" ([BRA-32](../knowledge/findings.csv?plain=1#L228)); what he gets back is how many elves can run a station, which Eira Lund treats as an assessment of individuals in a small hall ([EIR-15](../knowledge/findings.csv?plain=1#L126)).
- **Three steps before it runs** (off-season veteran time): Bram's rostering decision, the Works Council step, and Elf People's contract check ([BRA-39](../knowledge/findings.csv?plain=1#L273), [EIR-37](../knowledge/findings.csv?plain=1#L290), [SAG-51](../knowledge/findings.csv?plain=1#L284)).
- **Description only:** trays plus rejects phrases among first-season respondents — 35 of 480 in the hall departments beside 26 of 321 outside ([SD-45](../knowledge/numbers.md?plain=1#L135)).

### 4.3 Measuring Santa's "time to work alone" ([brief §9](../sources/organisers/brief.md#9-target-outcome))

Our answer is [P-11](../knowledge/problems.md#p-11-nobody-can-tell-whether-an-elf-works-alone-sooner)'s written hall-level design: an unsigned hall-condition question, Elf People's survey split, and a walk-through in several halls, behind the Works Council ([EIR-19](../knowledge/findings.csv?plain=1#L157), [EIR-21](../knowledge/findings.csv?plain=1#L170)). Shown a tea-break version on 13 December, Eira — for herself and from a description — listed what it must still close: the smallest group applied to every reported slice and answer, with no day or shift results to subtract; an unwatched place to tick; unmarked slips whose handwriting nobody can recognise; custody, counting and destruction in writing for the Council; a rule on what leads say about a dissenting answer; and freedom to decline ([EIR-42](../knowledge/findings.csv?plain=1#L319) to [EIR-48](../knowledge/findings.csv?plain=1#L325)). She set no threshold and said she has further conditions. **It is not run on 17 December.**

### 4.4 Privacy rules for every measure

- We measure without tracking or ranking any elf ([brief §7](../sources/organisers/brief.md#7-constraints)). The store has no table about elves; a test fails if any column could hold an elf's identifier.
- A confirmer is stored as role and month only. A role can still be one person on a shift ([EIR-31](../knowledge/findings.csv?plain=1#L246), [EIR-33](../knowledge/findings.csv?plain=1#L260)), so confirmations are never used to judge anyone.
- Survey counts are made outside the app and shown only at 11 or more — a threshold this draft sets, **not yet a team decision**, since none is agreed ([EIR-05](../knowledge/findings.csv?plain=1#L81)).
- Any later measure is at hall level, gathered by someone who is not the lead, with the elves told ([EIR-21](../knowledge/findings.csv?plain=1#L170)).

### 4.5 Pass/fail checks on 17 December

| Check | What counts as failure | Source |
| --- | --- | --- |
| Hazard or machine-setting line printed without a qualified person | Any. If one prints on 17 December we say so on stage and withdraw the safety claim | [brief §8](../sources/organisers/brief.md#8-privacy-and-safety), [SAN-11](../knowledge/findings.csv?plain=1#L199) |
| Hazard text on any printed paper; what a revision means, a reject decision or a station-only subject on a bench card (the revision card names only a role to ask and where to find them) | Any one | [HAL-16](../knowledge/findings.csv?plain=1#L17), [MIR-20](../knowledge/findings.csv?plain=1#L166) |
| A build that always refuses to print | It passes our checks, or the confirmed tray card does not print | our test |
| Fields about any elf in the store | More than zero | [brief §7](../sources/organisers/brief.md#7-constraints), [EIR-02](../knowledge/findings.csv?plain=1#L78) |
| Pages with no owner, subjects with no instruction | Hidden instead of shown | [SD-35](../knowledge/numbers.md?plain=1#L125), [SD-70](../knowledge/numbers.md?plain=1#L160) |

### 4.6 Stop and kill criteria for the later pilot

- No veteran hours rostered October to December ([BRA-24](../knowledge/findings.csv?plain=1#L164)).
- No card until a hall role has the same-day say to pull one ([BRA-23](../knowledge/findings.csv?plain=1#L163)). Who does that in October is open: Bram said a role covered only January to August is empty when the cards go wrong ([BRA-35](../knowledge/findings.csv?plain=1#L257)); for an October change he would let setup technicians spend about fifteen minutes on a card but would not promise a rule ([BRA-38](../knowledge/findings.csv?plain=1#L272)); asked about a shift when they are all teaching, he said checking a card is nobody's job today and they have no spare time ([BRA-41](../knowledge/findings.csv?plain=1#L316), [BRA-42](../knowledge/findings.csv?plain=1#L317)).
- **A wrong or out-of-date card at a bench stops the pilot** ([BRA-22](../knowledge/findings.csv?plain=1#L162)); by our own rule every pilot card in that hall comes down that shift.
- "Going quiet" phrases must not rise, because fewer questions can mean elves stopped asking ([HAL-12](../knowledge/findings.csv?plain=1#L13), [SD-48](../knowledge/numbers.md?plain=1#L138)).
- A result with missing decisions or data is reported as **inconclusive**.

## 5. Scope: the fifteen problems and our answer to each

The Conflict Desk is one working slice inside a hub that gives each of NPE's fifteen onboarding problems a typed answer. The hub is a map, not a product.

| Type | Count | Problems |
| --- | --- | --- |
| Built for the demo, in part | 1 | [P-05](../knowledge/problems.md#p-05-the-same-questions-reach-the-veteran-every-season-because-guidance-at-the-bench-is-hard-to-find-and-use) |
| Designed for later | 3 | [P-03](../knowledge/problems.md#p-03-returners-are-placed-without-regard-to-the-hall-they-know), [P-08](../knowledge/problems.md#p-08-elves-who-read-neither-english-nor-german-depend-on-unplanned-peer-translation), [P-11](../knowledge/problems.md#p-11-nobody-can-tell-whether-an-elf-works-alone-sooner) |
| An agreement we propose | 10 | [P-01](../knowledge/problems.md#p-01-halls-ask-for-headcount-late-so-about-900-elves-start-mid-october-with-a-one-day-course), [P-02](../knowledge/problems.md#p-02-the-classroom-week-cannot-prepare-an-elf-for-their-hall-and-returners-sit-all-of-it-again), [P-04](../knowledge/problems.md#p-04-on-the-first-shift-neither-the-lead-nor-the-elf-knows-what-to-expect), [P-07](../knowledge/problems.md#p-07-teaching-newcomers-falls-on-veterans-and-is-planned-and-counted-nowhere), [P-09](../knowledge/problems.md#p-09-elves-who-struggle-or-leave-early-are-not-heard-and-what-is-heard-has-no-formal-route-back), [P-10](../knowledge/problems.md#p-10-nobody-asked-could-point-to-a-review-of-incidents-or-a-record-of-near-misses), [P-12](../knowledge/problems.md#p-12-station-know-how-held-by-veterans-near-retirement-has-no-named-successors-and-no-known-route-to-pass-on), [P-13](../knowledge/problems.md#p-13-nobody-asked-could-name-an-owner-of-onboarding-outside-the-production-halls), [P-14](../knowledge/problems.md#p-14-nobody-asked-could-say-who-records-a-reject-in-forge-and-teaching-it-is-nobodys-job-on-paper), [P-15](../knowledge/problems.md#p-15-system-know-how-such-as-lista-sits-with-one-or-two-people-and-has-no-tested-handover) |
| Not addressed | 1 | [P-06](../knowledge/problems.md#p-06-nobody-asked-could-name-an-owner-of-station-cards-or-revision-notices-so-out-of-date-guidance-stays-in-use) |

Rows follow five groups: start of the season ([P-01](../knowledge/problems.md#p-01-halls-ask-for-headcount-late-so-about-900-elves-start-mid-october-with-a-one-day-course) to [P-04](../knowledge/problems.md#p-04-on-the-first-shift-neither-the-lead-nor-the-elf-knows-what-to-expect)), help at the station ([P-05](../knowledge/problems.md#p-05-the-same-questions-reach-the-veteran-every-season-because-guidance-at-the-bench-is-hard-to-find-and-use), [P-06](../knowledge/problems.md#p-06-nobody-asked-could-name-an-owner-of-station-cards-or-revision-notices-so-out-of-date-guidance-stays-in-use), [P-08](../knowledge/problems.md#p-08-elves-who-read-neither-english-nor-german-depend-on-unplanned-peer-translation)), veterans' time and handing skills on ([P-07](../knowledge/problems.md#p-07-teaching-newcomers-falls-on-veterans-and-is-planned-and-counted-nowhere), [P-12](../knowledge/problems.md#p-12-station-know-how-held-by-veterans-near-retirement-has-no-named-successors-and-no-known-route-to-pass-on)), who owns what ([P-13](../knowledge/problems.md#p-13-nobody-asked-could-name-an-owner-of-onboarding-outside-the-production-halls) to [P-15](../knowledge/problems.md#p-15-system-know-how-such-as-lista-sits-with-one-or-two-people-and-has-no-tested-handover)), and knowing whether it got better ([P-09](../knowledge/problems.md#p-09-elves-who-struggle-or-leave-early-are-not-heard-and-what-is-heard-has-no-formal-route-back) to [P-11](../knowledge/problems.md#p-11-nobody-can-tell-whether-an-elf-works-alone-sooner)).

| Problem | What the data shows | Our answer in one line | Type |
| --- | --- | --- | --- |
| [P-01](../knowledge/problems.md#p-01-halls-ask-for-headcount-late-so-about-900-elves-start-mid-october-with-a-one-day-course) About 900 elves start mid-October with a one-day course | 437 of 3,000 sample rows (14.6%) took the one-day course; not comparable with Saga's "about 900" ([SD-07](../knowledge/numbers.md?plain=1#L97)) | Halls send a provisional headcount May to August; September becomes a correction | Agreement, proposed to Bram, with Elf People |
| [P-02](../knowledge/problems.md#p-02-the-classroom-week-cannot-prepare-an-elf-for-their-hall-and-returners-sit-all-of-it-again) The classroom week cannot prepare an elf for the hall; returners sit all of it | 6 of 16 speaker notes, out of 112 synthetic slides, record a changed or doubted fact; 0 of 112 name a machine, control or station ([SD-33](../knowledge/numbers.md?plain=1#L123), [SD-34](../knowledge/numbers.md?plain=1#L124)) | Elf People checks the real deck for changed facts; an optional skip of non-safety, non-Charter sections for returners, which goes to the Works Council first ([SAG-26](../knowledge/findings.csv?plain=1#L106), [EIR-13](../knowledge/findings.csv?plain=1#L124)). The demo's course-check screen shows the check on the synthetic deck, as evidence only | Agreement, proposed to Saga |
| [P-03](../knowledge/problems.md#p-03-returners-are-placed-without-regard-to-the-hall-they-know) Returners are placed without regard to the hall they know | 626 of 1,763 returner rows (35.5%) have a blank previous hall ([SD-04](../knowledge/numbers.md?plain=1#L94)) | A default: a returner goes back to their previous hall when it has room, unless they asked otherwise | Designed for later; needs the Works Council and an owner of the ElfHR rule first |
| [P-04](../knowledge/problems.md#p-04-on-the-first-shift-neither-the-lead-nor-the-elf-knows-what-to-expect) On the first shift neither lead nor elf knows what to expect | 237 of 843 first-season respondents (28.1%) against 263 of 1,551 returners (17.0%) name an in-hall phrase; finishers only, one agent's phrase grouping, partly arithmetic ([SD-56](../knowledge/numbers.md?plain=1#L146)) | One paper first-morning sheet per hall, the same for every arrival | Agreement, proposed to Bram and the hall leads |
| [P-05](../knowledge/problems.md#p-05-the-same-questions-reach-the-veteran-every-season-because-guidance-at-the-bench-is-hard-to-find-and-use) The same questions reach the veteran every season | 227 of 2,500 name a bench phrase ([SD-43](../knowledge/numbers.md?plain=1#L133)); competing texts on all three subjects ([SD-39](../knowledge/numbers.md?plain=1#L129), [SD-42](../knowledge/numbers.md?plain=1#L132)) | The Conflict Desk sets competing answers side by side, holds hazard text and routes what paper cannot carry | Built for the demo, in part. Confirm-and-print runs in the demo; at NPE it is designed, behind a [P-06](../knowledge/problems.md#p-06-nobody-asked-could-name-an-owner-of-station-cards-or-revision-notices-so-out-of-date-guidance-stays-in-use) decider and a named card role ([BRA-20](../knowledge/findings.csv?plain=1#L156), [OQ-32](../knowledge/open-questions.md#oq-32-who-can-name-a-role-that-keeps-one-halls-cards-correct)), Bram's conditions for that role ([BRA-23](../knowledge/findings.csv?plain=1#L163)), and the three steps |
| [P-06](../knowledge/problems.md#p-06-nobody-asked-could-name-an-owner-of-station-cards-or-revision-notices-so-out-of-date-guidance-stays-in-use) Nobody asked could name an owner of station cards | 31 of 243, 40 of 273 and 37 of 244 Hollow pages on the three subjects have no owner on record ([SD-49](../knowledge/numbers.md?plain=1#L139); pages, not station cards); no owner named by anyone asked ([BRA-20](../knowledge/findings.csv?plain=1#L156), [SAN-13](../knowledge/findings.csv?plain=1#L235)); asked about an October shift on which the technicians were all teaching, Bram said checking a card is nobody's job today ([BRA-41](../knowledge/findings.csv?plain=1#L316)) | None: nobody reachable can name the role that owns a hall's card list ([OQ-32](../knowledge/open-questions.md#oq-32-who-can-name-a-role-that-keeps-one-halls-cards-correct)) | Not addressed |
| [P-08](../knowledge/problems.md#p-08-elves-who-read-neither-english-nor-german-depend-on-unplanned-peer-translation) Elves who read neither English nor German rely on peer translation | 393 of 1,237 first-season rows (31.8%, if "UK" is Ukrainian) prefer another language, a proxy for reading ([SD-14](../knowledge/numbers.md?plain=1#L104)); at one technician's stations whoever is nearby usually translates, and he knows of no check that a translated safety instruction matches the original ([HAL-58](../knowledge/findings.csv?plain=1#L328), [HAL-59](../knowledge/findings.csv?plain=1#L329)) | A language line on every card now; checked translation later, never of hazard text | Designed for later; needs a named reader first ([OQ-33](../knowledge/open-questions.md#oq-33-who-could-check-a-translated-safety-instruction)) |
| [P-07](../knowledge/problems.md#p-07-teaching-newcomers-falls-on-veterans-and-is-planned-and-counted-nowhere) Teaching newcomers is planned and counted nowhere | 33 of 112 first-season incident remarks (29.5%) fall during shadowing or while the veteran was busy, a lower bound ([SD-30](../knowledge/numbers.md?plain=1#L120)); Bram estimates that a veteran who teaches produces about 30% less in October ([BRA-03](../knowledge/findings.csv?plain=1#L56)) | A cap on first-week elves per station and a "teach" allowance in the hall's own October plan | Agreement, proposed to Bram, after Works Council consultation ([EIR-04](../knowledge/findings.csv?plain=1#L80)); his answer today is no ([BRA-24](../knowledge/findings.csv?plain=1#L164)) |
| [P-12](../knowledge/problems.md#p-12-station-know-how-held-by-veterans-near-retirement-has-no-named-successors-and-no-known-route-to-pass-on) Station know-how near retirement has no route to pass on | 9 of 14 Electronics setup technicians are eligible to retire; eligibility is not a departure date ([HAL-13](../knowledge/findings.csv?plain=1#L14)) | Covered off-season bench conversations for volunteers, January to August only; the demo's lane board (all 31 Hollow subjects, 7 with any instruction text, [SD-70](../knowledge/numbers.md?plain=1#L160)) shows the station-setup counts as evidence only | Agreement, proposed to Bram, after the Works Council |
| [P-13](../knowledge/problems.md#p-13-nobody-asked-could-name-an-owner-of-onboarding-outside-the-production-halls) Nobody asked could name an owner of onboarding outside the production halls | 1,124 of 3,000 sample rows sit in four non-hall units, with department-name variants mapped, some by guess ([SD-03](../knowledge/numbers.md?plain=1#L93)); 0 of 32 system-topic texts hold an instruction ([SD-71](../knowledge/numbers.md?plain=1#L161)) | Each non-hall unit writes down who owns a newcomer's first weeks | Agreement, proposed to Saga, then each unit head |
| [P-14](../knowledge/problems.md#p-14-nobody-asked-could-say-who-records-a-reject-in-forge-and-teaching-it-is-nobodys-job-on-paper) Nobody asked could say who records a reject in FORGE | 3 incompatible reject routes on 4 rows ([SD-42](../knowledge/numbers.md?plain=1#L132)) | The route is settled by seeing it done at the station. The demo prints the three routes on an evidence sheet for Bram, marked "not for the bench", not a card | Agreement, proposed to Bram |
| [P-15](../knowledge/problems.md#p-15-system-know-how-such-as-lista-sits-with-one-or-two-people-and-has-no-tested-handover) LISTA know-how sits with one or two people | Nothing in the sample; no handover plan ([PIP-06](../knowledge/findings.csv?plain=1#L72)); Pip said the freeze blocks a start now ([PIP-21](../knowledge/findings.csv?plain=1#L211), in a group round) | A tested handover after the freeze, with written failure scenarios | Agreement, proposed to Pip Kettleby, IT |
| [P-09](../knowledge/problems.md#p-09-elves-who-struggle-or-leave-early-are-not-heard-and-what-is-heard-has-no-formal-route-back) Struggling and early-leaving elves are not heard | 164 of 1,237 first-season contracts (13.3%) end before 23 December, by contract date, not leaving day ([SD-09](../knowledge/numbers.md?plain=1#L99)) | Fixed reason ticks in Elf People's callbacks; hearing elves between seasons is not addressed ([OQ-42](../knowledge/open-questions.md#oq-42-the-people-who-run-elfhr-or-its-vendor)) | Agreement, proposed to Saga, who would first check the notes' form and approval ([SAG-40](../knowledge/findings.csv?plain=1#L200)) |
| [P-10](../knowledge/problems.md#p-10-nobody-asked-could-point-to-a-review-of-incidents-or-a-record-of-near-misses) Nobody asked could point to a review of incidents or a record of near misses | 31 of 44 Electronics incidents (70.5%) are at soldering stations, counting hall-name variants; 27 of 36 on the plain name ([SD-52](../knowledge/numbers.md?plain=1#L142)) | A once-a-season, no-blame hall review from structured columns | Agreement, proposed to Saga, with the Works Council |
| [P-11](../knowledge/problems.md#p-11-nobody-can-tell-whether-an-elf-works-alone-sooner) Nobody can tell whether an elf works alone sooner | Nothing in the sample; nobody measures it ([brief §9](../sources/organisers/brief.md#9-target-outcome)) | A written hall-level measurement design; nothing follows an individual elf | Designed for later; needs the Works Council first |

Half of [P-09](../knowledge/problems.md#p-09-elves-who-struggle-or-leave-early-are-not-heard-and-what-is-heard-has-no-formal-route-back), hearing elves between seasons, is also left open. **None of the fifteen is claimed fixed.**

## 6. Limits, cost and confidence

**What we are not claiming.** The stakeholders are simulated and many findings rest on one person. We build one slice, for three bench subjects in one hall, on paper, with no model at run time. It decides no answer and claims no saving in hours or euros. The hub does not solve the other fourteen problems.

**Cost.** Band A (one hall, on paper), under EUR 50,000: 35 to 50 person-days at an assumed EUR 700 a day, leaving out veterans' hours, readers, printing, hosting and devices. This is an AI-drafted estimate the team has not checked. It does not go to the CFO, who would need to approve anything over EUR 50,000 ([company §6](../sources/organisers/company.md#6-policies-and-constraints-that-apply-everywhere)). Nobody is named as payer below that ([OQ-11](../knowledge/open-questions.md#oq-11-whose-budget-pays-for-a-hall-tool-too-small-to-need-the-cfo); [EDW-01](../knowledge/findings.csv?plain=1#L132), heard in a group only).

**Confidence.**

| We know (FACT, sourced) | Still uncertain |
| --- | --- |
| The written answers on all three subjects compete ([SD-39](../knowledge/numbers.md?plain=1#L129), [SD-42](../knowledge/numbers.md?plain=1#L132)) | Whether the delivered texts represent The Hollow ([PIP-03](../knowledge/findings.csv?plain=1#L69)) |
| Elves name the three bench phrases in the sample survey ([SD-43](../knowledge/numbers.md?plain=1#L133)) | Whether elves at the bench read the Hollow texts at all: bench cards are not Hollow pages ([SD-49](../knowledge/numbers.md?plain=1#L139)) |
| Bench phrases are not more frequent in the hall departments ([SD-44](../knowledge/numbers.md?plain=1#L134), [SD-45](../knowledge/numbers.md?plain=1#L135)) | — |
| No owner of station cards has been named ([BRA-20](../knowledge/findings.csv?plain=1#L156), [SAN-13](../knowledge/findings.csv?plain=1#L235)) | Who will own cards and correct them in October ([P-06](../knowledge/problems.md#p-06-nobody-asked-could-name-an-owner-of-station-cards-or-revision-notices-so-out-of-date-guidance-stays-in-use), [OQ-32](../knowledge/open-questions.md#oq-32-who-can-name-a-role-that-keeps-one-halls-cards-correct), [BRA-35](../knowledge/findings.csv?plain=1#L257)) |
| Nobody measures time to work alone ([brief §9](../sources/organisers/brief.md#9-target-outcome), [BRA-22](../knowledge/findings.csv?plain=1#L162)) | An hours baseline for M2, and whether the trade-off is positive ([OQ-37](../knowledge/open-questions.md#oq-37-the-five-synthetic-datasets-and-the-tally-transcription)) |
| — | Many findings rest on one person ([HAL-03](../knowledge/findings.csv?plain=1#L4), unseen by the team; [HAL-19](../knowledge/findings.csv?plain=1#L20) and [HAL-26](../knowledge/findings.csv?plain=1#L98), in a group round) |

## 7. Statement

We believe that **first-season elves at NPE's Electronics benches, and the setup technicians they turn to,** experience **missing, differing or contradictory written answers to three recurring bench questions (battery trays, board revisions, logging a reject)**, resulting in **repeat interruptions of veterans — about 1,100 questions of all kinds on one technician's tally last season, with no count for these three ([HAL-03](../knowledge/findings.csv?plain=1#L4), [HAL-05](../knowledge/findings.csv?plain=1#L6)) — and the risk of a newcomer following a wrong card**. By providing **a hall-office Conflict Desk that sets competing answers side by side, prints only a station-confirmed answer and otherwise routes the elf to a named role**, we expect to move **M1 (settled bench subjects) from 0 confirmed / 0 routed of 3 to a demonstrated 0 confirmed / 2 routed / 1 open with no unconfirmed answer printed, on 17 December 2026**, and, in a later one-hall pilot, to reduce **veteran interruptions on these questions, in hours at hall level (baseline and target UNKNOWN — needs an hours baseline and Bram's judgement, [BRA-22](../knowledge/findings.csv?plain=1#L162), [BRA-32](../knowledge/findings.csv?plain=1#L228))**. We will validate this through **the 17 December demo checks (§4.5) and, after [P-06](../knowledge/problems.md#p-06-nobody-asked-could-name-an-owner-of-station-cards-or-revision-notices-so-out-of-date-guidance-stays-in-use) and the three steps ([BRA-39](../knowledge/findings.csv?plain=1#L273), [EIR-37](../knowledge/findings.csv?plain=1#L290), [SAG-51](../knowledge/findings.csv?plain=1#L284)), a confirmation-round pilot in one hall with the stop criteria in §4.6**.

## Appendix A. Terms

- **Seasonal elf, returner:** a temporary worker hired for the October to December peak; a returner has worked a season before. **Setup technician:** a veteran who sets up stations.
- **Station card:** a laminated paper card at a bench. **The Hollow:** NPE's wiki. **FORGE:** the production system, where rejects are meant to be logged. **LISTA:** a core IT system from 1998. **ElfHR:** the HR system.
- **Elf People:** HR, led by Saga Mistel. **Works Council:** worker representation, chaired by Eira Lund; it must see changes to rostering or worker data first ([brief §7](../sources/organisers/brief.md#7-constraints)).
- **The Night:** the Christmas Eve delivery. **The freeze:** from 1 December no change goes live in LISTA, FORGE, StockKeeper or Compass without sign-off ([company §6](../sources/organisers/company.md#6-policies-and-constraints-that-apply-everywhere)); nothing new runs on a hall floor before the Night ([BRA-06](../knowledge/findings.csv?plain=1#L59)). **Find-point:** where on the floor to find a named role.
- **SD-nn:** a figure from the organisers' synthetic sample ([brief §6](../sources/organisers/brief.md#6-data-that-exists)): a share of the sample with its denominator, never a count for NPE.

## Appendix B. Sources

The IDs resolve in the pod's repository ([`bstefatc/hackathon_v2`](https://github.com/bstefatc/hackathon_v2)), at commit [`840b0071`](https://github.com/bstefatc/hackathon_v2/commit/840b0071e8698aaf8ef6daba2913243fbb61c638) (14 December 2026) unless the team pushes from a later one:

- Finding IDs such as [HAL-03](../knowledge/findings.csv?plain=1#L4) or [BRA-20](../knowledge/findings.csv?plain=1#L156): [`knowledge/findings.csv`](../knowledge/findings.csv), one row per claim, with its scope or limitation. DAT-nn rows in the same file are the team's counts from the organisers' synthetic sample.
- Problems [P-01](../knowledge/problems.md#p-01-halls-ask-for-headcount-late-so-about-900-elves-start-mid-october-with-a-one-day-course) to [P-15](../knowledge/problems.md#p-15-system-know-how-such-as-lista-sits-with-one-or-two-people-and-has-no-tested-handover) and their evidence grades: [`knowledge/problems.md`](../knowledge/problems.md).
- Open questions such as [OQ-32](../knowledge/open-questions.md#oq-32-who-can-name-a-role-that-keeps-one-halls-cards-correct): [`knowledge/open-questions.md`](../knowledge/open-questions.md).
- SD-nn figures: [`knowledge/numbers.md`](../knowledge/numbers.md), computed by [`process/sample_data_profile.py`](../process/sample_data_profile.py) from [`sample_data/`](../sample_data/). HOL-nnnnn are page IDs in [`sample_data/`](../sample_data/).
- "brief §n" and "company §n": [`sources/organisers/brief.md`](../sources/organisers/brief.md) and [`sources/organisers/company.md`](../sources/organisers/company.md).
- Each problem's typed answer, decider and hand-over: [`proposals/gate-1-hub-proposal.md`](../proposals/gate-1-hub-proposal.md).
- Stated conditions by person: [`knowledge/constraints.md`](../knowledge/constraints.md); verbatim interviews: [`sources/transcripts/`](../sources/transcripts/).
