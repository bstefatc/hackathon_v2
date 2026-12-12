# Constraints, numbers, open questions and timeline (Challenge F, NPE)

- Status: DRAFT by AI agent, 2026-12-12 (Sat). Approver: PENDING (human to approve before use in Gate A / Gate B deliverables). Approver + date: ______
- Purpose: one place the Business Statement (due Mon 14 Dec 18:00 Kyiv) and Technical Solution Overview can lift hard constraints, quotable numbers, open questions and dates from.
- Source discipline (AGENTS.md rules 1-5): organiser documents (S-001 brief, S-002 company, S-003 welcome, S-004 slides) are primary. S-019 (constraints), S-022 (numbers), S-023 (open questions) are DERIVED team/AI syntheses of the interview transcripts. Each derived claim below carries the evidence-register row (E-###, imported 1:1 from the findings table, `KB:` ID shown in `evidence/finding-id-map.csv`). Quote the E-row's own "Limit" with it.
- Labels: **FACT** = in a source; **CUSTOMER OPINION** = a stakeholder's stated position (one person, not NPE); **AI INTERPRETATION**; **ASSUMPTION** (candidates are in `discovery/assumptions-candidates.md`); `UNKNOWN — needs <how>`.
- Standing caveat on the Works Council: every "Council position" in the sources is Eira Lund's own view; no finding records a decision by the Council as a body [S-019: constraints.md, intro; E-080]. The agreement's text has not been seen by the team [S-023: open-questions.md, OQ-47].
- Standing caveat on who can be asked: the host says seven people can be interviewed (Santa, Saga, Bram, Halvard, Mira, Pip, Eira); Mrs. Claus was refused three times and Edwin once; host statements conflict [S-019: constraints.md, intro; E-136, E-176, E-215, E-223, E-225].

---

## (a) HARD constraints any solution must respect

"Rule" = written in an organiser document (FACT). "Position" = one stakeholder's stated condition (CUSTOMER OPINION). "Refusal" = a stakeholder said no. A design that breaks a position should expect a no even though it is not a written rule [S-046: budget-tiers.md, "What holds in every band"].

### A1. Works Council, measurement and data about elves

| # | Constraint | Type | Source | Owner / who decides |
|---|---|---|---|---|
| C-01 | Nothing may track or rank individual elves' productivity. Team-level and hall-level measures are fine. | Rule (FACT) | [S-002: company.md, §6; S-001: brief.md, §7; S-019: constraints.md, "Rules from the organisers' documents"] | Elf Works Council (Chair: Eira Lund) |
| C-02 | Any change to how elves are rostered, scheduled or measured must be consulted on with the Works Council first, before it starts. Consultation cannot happen mid-season (Eira's account). No route or turnaround time is known: Eira and Saga each named the other. | Rule + position | [S-001: brief.md, §7; S-002: company.md, §4, §6; E-079 (EIR-04), E-224 (EIR-29), E-232 (SAG-46)] | Works Council as a body; day-to-day contact Saga Mistel (Elf People) |
| C-03 | ElfHR records, exit survey and incident log are employee personal data. Any use that could identify or assess an individual elf needs the Works Council AND Elf People. The anonymised extract is approved for team-level analysis on Saga's and Eira's account; nobody on the team has seen the approval text. | Rule + position | [S-001: brief.md, §8; E-199 (SAG-40), E-217 (EIR-27), E-230 (SAG-44)] | Saga Mistel (data owner) + Works Council |
| C-04 | Do NOT join the ElfHR extract to the incident log at elf level (Saga: "exactly the individual-level use the agreement doesn't allow"; Eira: "where I open with no"). Fresh incident counts: aggregate only, small cells suppressed, Council sees the request first. | Refusal (both alone) | [E-201 (SAG-42), E-213 (EIR-26)] | Saga; Eira / Council |
| C-05 | No named scores, linkable skill or query histories, individual timing, per-elf station history, or reuse for contracts, rehiring or pay. A veteran declaring a successor "ready" is "an individual assessment, whatever name you give it". A stored per-elf station-worked record: first answer no. | Refusal / position | [E-077 (EIR-02), E-125 (EIR-15), E-177 (EIR-23); E-178 (EIR-24) for the once-a-season "ok / at risk" variant that Eira said "falls away" the main objection] | Eira (position, not Council decision) |
| C-06 | Minimum group size for any aggregate: none set. The Council would set it on a concrete design. Nothing may be shown for one elf; small groups are combined. A count per bench-shift points at a person when a bench has one newcomer, so keep it at hall level. | Position / UNKNOWN | [E-080 (EIR-05), E-169 (EIR-21), E-170 (EIR-22), E-201 (SAG-42)] | Works Council (UNKNOWN threshold) |
| C-07 | Logs and analytics: a log that lets anyone count who read what, or when, is a record of elves and Eira would refuse it. A technical log is acceptable only if it holds nothing pointing to an elf, is kept briefly, security-only, written down. For a voluntary phone page: nothing logged, analytics included. IT's default log contents and retention are unknown. | Refusal + position; UNKNOWN | [E-151 (EIR-18), E-150 (EIR-17), E-149 (PIP-16: Pip wants logs), E-250 (PIP-28: Pip cannot say what is logged or for how long)] | Eira / Council; Pip (IT security); Helga (what may be kept) |
| C-08 | Who sees two halls' figures side by side is undecided. Hall-only visibility needs in writing: who sees the figures, what for, never broken down to a person or small team. A figure beside another hall's "becomes a target". | Position | [E-244 (EIR-30), E-260 (EIR-34), E-156 (EIR-19), E-157 (EIR-20), E-115 (BRA-17)] | Works Council; team must name the audience |
| C-09 | A mock bench or tally on volunteers needs, in writing, before the season: what is counted and at what level; who makes the marks (not the lead who rosters or rehires); what elves are told; where paper is kept and when destroyed; wording; results never reach roster, contract or rehiring; right to say no with a way to complain; veterans' work as hall hours, never a ranking of veterans. | Position (seven-item list) | [E-169 (EIR-21), E-170 (EIR-22)] | Works Council |
| C-10 | Keeping the name of the elf who confirms an answer "isn't anonymous"; a role is "often one person", so even role-only confirmations may identify someone. Needs purpose written, design seen first, nothing feeding contracts/rehiring/pay, right to say no. | Position | [E-245 (EIR-31), E-259 (EIR-33), E-124 (EIR-14: station cards are "equipment, not elves")] | Eira / Council |
| C-11 | Recording or filming a veteran teaching needs the Council's advance agreement on consent, audience, use and retention. | Position | [E-081 (EIR-06)] | Works Council |
| C-12 | Off-season contact with last season's elves: optional, no effect on rehiring, Council reviews wording and retention. Contracts end 23 Dec; Saga does not know what contact details ElfHR holds afterwards; no seasonal elf has ever been contacted between seasons (Mira). | Position; UNKNOWN | [E-105 (SAG-26), E-242 (MIR-30), E-101 (SAG-22)] | Saga + Council |
| C-13 | Do not state, guess at or hint at anything personal Halvard Pine said in confidence. Only hall-level facts he cleared may be used. | Position (binding on this team) | [S-019: constraints.md, "What the team may write"; E-206 (HAL-43)] | Pod (all authors) |

### A2. Money and approvals

| # | Constraint | Type | Source | Owner |
|---|---|---|---|---|
| C-14 | New spending over €50,000 needs Edwin Ledgerwood (CFO). Over €500,000 needs Santa. Edwin's conditions: total cost beyond first build, what it replaces or saves, who pays next year. He would not name a euro figure "from a number and a guess"; a link between teaching and December overtime is "a claim, not something Finance has checked". | Rule + position | [S-002: company.md, §6; S-001: brief.md, §7; E-131 (EDW-01), E-132 (EDW-02), E-194 (EDW-03)] | Edwin (€50k-€500k); Santa (>€500k) |
| C-15 | Under €50,000: NO approver and NO budget owner named. Edwin assumes "the owner of the budget it comes from"; Bram, Santa each alone could not say; Saga knows of no budget, Bram has no training pot, IT's is spoken for, the Council holds none. | UNKNOWN | [E-131, E-226 (BRA-31), E-233 (SAN-12), E-219 (SAG-43), E-220 (BRA-30), E-221 (PIP-25), E-218 (EIR-28)] | UNKNOWN — needs Edwin or Mrs. Claus; host will not put them on alone [E-225] |
| C-16 | Santa has set no budget number for this challenge. His asks for something he approves: cost in plain numbers, whose time it takes, "does the person who pays for it ever see the benefit?". Who carries cost after the first season: not answered. | Position | [E-089 (SAN-04), E-251 (SAN-15)] | Santa |
| C-17 | Whether already-rostered veteran hours count as "new spending" is unknown; nothing written says. Santa: "those hours aren't free". | UNKNOWN | [E-233 (SAN-12), E-225 (HST-07), E-227 (BRA-32)] | UNKNOWN — needs Finance |
| C-18 | Season 2027 budget is decided in February 2027; what a proposal must contain and by when is unknown (Santa referred to Edwin and Mrs. Claus). Second-season funding is decided by Finance in February; no rule for who pays. | Rule (date) + UNKNOWN (process) | [S-001: brief.md, §2; E-233 (SAN-12), E-239 (PIP-26)] | Finance / Edwin; Santa |

### A3. Season calendar, freeze and "do no harm to the Night"

| # | Constraint | Type | Source | Owner |
|---|---|---|---|---|
| C-19 | Nothing may disrupt production before the Night (24 Dec). No live stations, slower lines or pulling veterans for a demo. Therefore no pilot on the floor this season. | Rule + refusal | [S-001: brief.md, §7; S-002: company.md, §3; E-058 (BRA-06)] | Bram Tinselwood (halls); Mrs. Claus (season plan) |
| C-20 | Season freeze from 1 Dec: no change goes live in LISTA, FORGE, StockKeeper or Compass without Pip's AND Mrs. Claus's sign-off. Anything new must run alongside them, not replace them, until after the season. ElfHR and The Hollow are not on the list. | Rule | [S-002: company.md, §6; E-190 (PIP-20)] | Pip Kettleby + Mrs. Claus |
| C-21 | Pip's two readings of the freeze: for a page reachable from outside, likely refusal because of freeze and headcount, and Mrs. Claus's sign-off too; for a small app in a hall office touching no core system, no freeze sign-off needed but he wants hosting place, January support and owner named. | Position (designs differed) | [E-149 (PIP-16), E-173 (PIP-17)] | Pip |
| C-22 | Production freeze 15 Dec (halls stop starting new items); 18-22 Dec gifts move to hubs; 24 Dec the Night; 26 Dec-15 Jan complaints and returns. | Rule (FACT) | [S-002: company.md, §3] | Mrs. Claus |
| C-23 | Seasonal contracts end 23 Dec; exit survey runs the last week and reaches finishers only; seasonal elves have no standing contact with Elf People afterwards until the next hire. | Rule + position | [S-001: brief.md, §2, §3; E-026 (SAG-04); E-101 (SAG-22)] | Saga Mistel |
| C-24 | Veterans' time: asked, "not mined"; hours must be rostered and counted as that job. Bram: January-August possible, September not promised, October-December no; he will not plan hours "on a promise" and wants "the output I lose and what I get back". Halvard alone: would teach at the station in October, counted as his job, will not "sit in a room and write it all down". The two have not been put side by side. | Position (contested) | [E-171 (SAN-09), E-163 (BRA-24), E-227 (BRA-32), E-205 (HAL-42), E-238 (HAL-48)] | Bram (Workshops), with hall leads; Saga + Council for scheduling; Edwin above limit |
| C-25 | A card or answer that is out of date or wrong is worse than none. Bram would stop a pilot with a wrong or out-of-date card at a bench. Nobody owns station cards; Mrs. Claus will not take the question this season (after the Night/retrospective at earliest, no date, no promise). | Position + UNKNOWN owner | [E-161 (BRA-22), E-158 (HAL-36), E-193 (MRS-02), E-155 (BRA-20), E-153 (HAL-34)] | UNKNOWN owner — Mrs. Claus (COO) is where cross-department gaps land |
| C-26 | IT capacity: 38 staff (4 seasonal); January-September quieter; Pip will not estimate weeks, months or cost without a design; no documented LISTA handover (Henrik Dahl retires March). Pip knows of nothing in the data centre set up to run a language model. | FACT (headcount, March); position | [S-002: company.md, §2, §5; E-120 (PIP-14), E-174 (PIP-18), E-210 (PIP-21)] | Pip Kettleby |

### A4. IT hosting, external services, language models, privacy

| # | Constraint | Type | Source | Owner |
|---|---|---|---|---|
| C-27 | Children's Data Charter: collect only what is needed, with parental consent, keep max two seasons. ANY new use of family data, including sending it to an external service, needs Helga Vinter's written approval. Data stays in the North Pole data centre unless she approves otherwise. Behaviour Standing is the most sensitive field; small named group only. | Rule (FACT) | [S-002: company.md, §6] | Helga Vinter (DPO, reports to Santa) |
| C-28 | Whether text sent to an external LLM is Helga's to approve is disputed: Pip says anything sent to an external service needs her written approval and she would want to see exactly what goes out; Helga says her family-data approval is not triggered by the description she heard, but because data stays in the centre unless she approves she wants to see anything that leaves and will then say whether it is hers. She needs the exact content, a few real examples, provider identity, what the provider does with it and whether it keeps it. Pip cannot promise Hollow pages contain nothing sensitive. | Contradictory positions | [E-173 (PIP-17), E-175 (HEL-02), E-214 (PIP-24), E-133 (HEL-01), E-195 (HEL-03)] | Helga (final); Pip (reads her reach wider) |
| C-29 | Hosting: a new onboarding tool runs in the data centre unless Helga approves otherwise in writing ("hosting is her call as much as mine" - Pip in a group round). Pip: a small internal app is normal in principle; wants owner and support arrangement in writing, who builds/hosts/patches, who looks after it in January. A page reachable from outside needs Pip (security) and Mrs. Claus. | Position | [E-190 (PIP-20), E-174 (PIP-18), E-173 (PIP-17), E-148 (PIP-15), E-149 (PIP-16)] | Pip; Helga; Mrs. Claus |
| C-30 | Pip would NOT put a language model on the servers of the core systems. | Refusal | [E-174 (PIP-18)] | Pip |
| C-31 | Free text from exit survey or incident log read by a model: never shown to Eira or Saga; free text can identify someone. Do not rely on this path. | UNKNOWN / risk | [S-023: open-questions.md, OQ-26; E-082 (EIR-07), E-201 (SAG-42)] | Eira; Saga (owns both datasets) |
| C-32 | Customer/employee data confidentiality in the repo and chat: nothing personal typed into the interview chat; organisers read every conversation; no external uploads of customer data from this repo (AGENTS.md rule 7). | Rule (FACT) | [S-003: welcome.md, "Good to know"; AGENTS.md, Evidence rule 7] | Pod |

### A5. Safety, floor reality, language

| # | Constraint | Type | Source | Owner |
|---|---|---|---|---|
| C-33 | Safety first: no gift leaves the Depot without a Quality release; recalls override everything; halls have machines, hot tools, heavy loads. Santa: "Nobody gets hurt so that someone can be useful a week sooner"; he could not accept an elf hurt or wrong "because a card said something that stopped being true". | Rule + position | [S-002: company.md, §6; S-001: brief.md, §8; E-198 (SAN-11), E-171 (SAN-09), E-127 (SAN-08)] | Santa; Tove Ambersmith (Quality) |
| C-34 | What may go on paper: answers that do not change and cannot hurt (where things are; which board revision is which by its markings). NOT what a revision means for setup, NOT any "is this right?" (iron temperature, how a joint looks), NOT anything that changes during the season or names of who is in charge. Halvard has given four accounts; all four keep setup meaning off a card, and he could not say where the line sits. The line is the team's rule to write. | Position | [E-159 (HAL-37), E-160 (HAL-38), E-165 (MIR-20), E-237 (HAL-47), E-015 (HAL-15), E-094 (HAL-23)] | Halvard / Bram (station content); owner UNKNOWN |
| C-35 | Floor environment: Electronics (Halvard) and Wrapping (Mira) elves have no floor terminals; phones stay in lockers; the floor cannot open The Hollow. Whatever an elf uses at the bench is paper. Other halls: nobody could say; IT keeps no map of terminals or printers. Mira would read a page on her phone the evening before. | Observation (two halls) | [E-010 (HAL-10), E-046 (MIR-03), E-143 (MIR-16), E-152 (MIR-18), E-119 (PIP-13), E-113 (BRA-15)] | Bram / hall leads; Pip |
| C-36 | Language: classroom is in English or German; about 30% of new seasonal elves prefer another language (ElfHR proxy). Nothing is offered in other languages. Any translated instruction needs a reader who reads that language AND knows the station, the language named on the sheet, the hall's dated original kept beside it. No reader is identified for any language; Eira cannot sign off a translation and knows no rule on machine translation; Saga would not want Elf People to record which elf speaks which language. | Rule/position; reader UNKNOWN | [S-001: brief.md, §3 (via S-022); E-029 (SAG-07), E-183 (SAG-39), E-168 (SAG-36), E-078 (EIR-03)] | Nobody named (Eira referred to hall experts, Quality, Elf People) |
| C-37 | Eira: a page on an elf's own phone must be clearly optional; nobody's first morning may go worse for not reading it; the same text on paper at the bench; no elf expected to prepare unpaid. | Position | [E-150 (EIR-17)] | Eira |

### A6. Hackathon rules that bind the pod

| # | Constraint | Type | Source | Owner |
|---|---|---|---|---|
| C-38 | Gate 1: business statement + technical solution overview finalised and pushed to the pod's GitLab repo (VPN) by Mon 14 Dec 18:00 Kyiv; a pod that misses it is disqualified. The pod's GitLab project URL is not recorded in the repo. | Rule (FACT) | [S-004: hackathon-slides-2026-12-10.md, Slides 5-6] | Organisers; pod |
| C-39 | Judged equally (25% each) on business outcome, working solution (live end-to-end scenario), engineering quality, AI-first execution. A project cannot win if its main user journey does not work, it creates an obvious security/privacy/responsible-AI risk, or the team cannot explain or test its important AI failure scenarios. | Rule (FACT) | [S-004: hackathon-slides-2026-12-10.md, Slide 7] | Organisers |
| C-40 | Target outcome (brief §9): by next October a new seasonal elf works without a veteran at their elbow in half today's time, a returner from the first day, without taking more of veterans' December. Nobody measures this time today; "how to measure it, within the Works Council agreement, is part of your job". | Rule (FACT) | [S-001: brief.md, §9] | Santa (sponsor) |
| C-41 | Data samples promised in brief §6 (ElfHR extract ~3,000, course slides ~120, Hollow index ~9,000 rows + ~200 pages, exit survey ~2,500, incident log ~190) are synthetic and NOT yet received; the tally transcription also not received. Any figure computed from them is synthetic, not a finding about NPE. | FACT (status) | [S-001: brief.md, §6; S-023: open-questions.md, OQ-37; E-093 (HST-02)] | Organisers |

Gate count: S-019 lists sixteen approval gates; three have nobody named to decide: spending under €50,000, station-card content, translation. No finding records any approval at any gate for this work [S-019: constraints.md, line after the gates table].

---

## (b) QUOTABLE numbers

Rule of thumb used in the last column:
- **YES** = organiser-document figure, undisputed; quote with its label (and our wording of what it counts).
- **YES + limit** = quote only together with the stated limit.
- **NO** = do not quote as a fact. If used at all, attribute to the single named person and mark CUSTOMER OPINION / ASSUMPTION; or write UNKNOWN.

| # | Value | What it counts | Source | Who disputes / qualifies | Safe to quote? |
|---|---|---|---|---|---|
| N-01 | ~9,500 seasonal elves (Season 2025) | Seasonal headcount Oct-Dec 2025, ElfHR | [S-001 §3, §5; S-002 §2; S-022 row 1] | Nobody | YES (does not say how many worked the whole season) |
| N-02 | Halls ~5,900; Depot + 7 hubs ~1,400; Letters Office ~1,100; Family Relations ~800; other ~300 | Seasonal elves by place of work | [S-001 §3] | Nobody. Sums to 9,500. ~3,600 outside the halls is OUR arithmetic (AI INTERPRETATION) | YES; the 3,600 only labelled as our arithmetic |
| N-03 | ~14,000 permanent; ~23,500 elves in total | Permanent headcount; permanent + seasonal | [S-001 §5; S-002 §2; S-004 Slide 3] | Nobody | YES |
| N-04 | ~40% new / ~60% returning | Share of the 9,500 in first season at NPE | [S-001 §5; S-002 §2] | Qualified: returning is not familiar. ElfHR treats each returning contract as a new hire; about 45% of returners went back to the same hall (Saga alone), Bram "about half" in an unfamiliar hall (rough, not from a record) [E-023, E-024, E-054, E-204] | YES + limit ("returning" does not mean "same hall") |
| N-05 | ~4,000 first-timers / ~5,500 returners | Santa's rounded October walk-ins | [S-001 §1; S-022 row 12] | Consistent with 40/60 (42/58 by our arithmetic). Saga used "four thousand" without saying what it counts [E-035] | YES + limit (Santa's rounding) |
| N-06 | 3 days classroom, first week of October, English or German | The general course at the Training Hall | [S-001 §3, §5] | Saga wants five [E-035, E-200]. About 900 late starters got a one-day version [E-037, E-252] | YES + limit (late starters) |
| N-07 | 98% onboarding completion | Elves who attended all three days (attendance, not readiness) | [S-001 §5; E-025] | Saga: "measures attendance"; ElfHR has no readiness measure. AI INTERPRETATION (not raised by anyone at NPE): ~900 late starters got one day, so either they are outside the denominator or 98% cannot mean "all three days" for everyone [S-022 row 16] | YES + limit; never as "readiness". OQ-08 (denominator) never asked |
| N-08 | 38% said onboarding prepared them "well" | Exit-survey respondents among elves who FINISHED the season | [S-001 §1, §5; S-002 §8; S-003; S-004 Slide 1] | Saga: finishers only, early leavers excluded, response rate unknown, never split by first-season/returner or hall [E-026, E-141]. Santa recalled the retrospective reads onboarding through this score [E-091] | YES + limit (finishers only; respondent base unknown) |
| N-09 | ~9,000 pages in The Hollow | Wiki pages | [S-001 §3, §5; S-002 §5] | Not disputed. Pip: 61% not edited in 3 years, ~1,400 without an owner (his 2025 audit, once, alone) [E-066]. The brief's "Nobody looks" is qualified by Pip: floor cannot open the wiki [E-069, E-010] | 9,000: YES. 61% / 1,400: NO as fact, attribute to Pip's audit; audit measured age/ownership/views, not accuracy |
| N-10 | 410,000 overtime hours, halls, 1-15 Dec (Season 2025) | All overtime, all six halls, every cause | [S-001 §5; S-002 §8; E-231] | DISPUTED as a link to teaching. Bram: nothing splits coaching from other overtime; he "can't show a record that proves it" [E-202]. Edwin: link is "a claim" [E-132]. Saga: has never seen it split by hall or permanent/seasonal; a split would be a new Council request [E-231] | YES as a bare count. NO for "teaching causes overtime" |
| N-11 | ~190 workplace incidents in the halls | Incidents in Elf People incident log, last season | [S-001 §5] | Near misses are probably not logged (Halvard did not log his; no near-miss form) [E-011, E-095, E-113]. No exposure hours | YES + limit (reported incidents only) |
| N-12 | ~120 slides, last revised 2022 | Size of the (synthetic) course sample | [S-001 §6; E-040] | Nobody | YES |
| N-13 | LISTA: 2 people fully understand it; Henrik Dahl retires March | People | [S-001 §2; S-002 §5; E-071] | Nobody. Pip: no handover plan [E-210] | YES |
| N-14 | IT 38 staff, 4 seasonal; reporting team 3; weekly report ~2 people x ~2 days/week Oct-Dec | Headcounts / effort | [S-002 §2, §4, §5; E-120, E-134] | Nobody | YES |
| N-15 | €50,000 (CFO) / €500,000 (Santa) thresholds | Approval limits on NEW spending | [S-002 §6; S-001 §7; E-089, E-194] | Nobody. Whether hours of existing staff count: UNKNOWN [E-233] | YES |
| N-16 | 1.4 million gifts wrong, damaged or missing (2.1%) | Gifts on the Night, Season 2025 | [S-002 §1, §2, §8] | DISPUTED inside NPE: Family Relations says higher, Logistics lower; "not reconciled" | Outside Challenge F scope; avoid. If used, say "disputed, not reconciled" |
| N-17 | About 45% of returners back in the same hall/team | Returning seasonals in previous hall/team, from Saga's anonymised review | [E-024; S-022 row 30] | Saga alone (repeated unprompted once in a group); denominator and blank handling not reconstructible. Bram's "half" is a rough guess [E-054] | NO as fact. Attribute: "Elf People's own review, unverified" |
| N-18 | About 14% of new seasonal elves left in first three weeks | One Elf People review | [E-027] | Saga alone; early-leaving field can be empty; not by hall; no replacement/cost data [E-039, E-043] | NO (single source, unverified) |
| N-19 | About a third of early leavers reached by callbacks; top reasons "I didn't know what I was supposed to do", "I felt I was in the way" | Callbacks to early leavers | [E-027; S-022 row 32] | Saga: "a sample I didn't choose carefully, so I wouldn't lean on the reasons too hard" | NO as prevalence; reasons may be quoted as what a few leavers said, with that limit |
| N-20 | About 30% have a first language other than English or German | New seasonal elves, ElfHR preferred language as proxy | [E-029; S-022 row 33] | Saga alone (repeated by her in three sessions, so one person); no breakdown by language; not confirmed by Bram (never brought to him) [E-187] | YES + limit if labelled "Elf People's figure, preferred-language proxy"; otherwise NO. NOT the same as Bram's 30% |
| N-21 | About 58% of ~190 incidents involve an elf in first three weeks in the hall | Share of reported incidents | [E-030] | Saga alone; Bram had not checked it; Tove could neither confirm nor dispute [E-065, E-128]; no exposure hours; missing weeks_since_start | NO |
| N-22 | "Roughly two thirds" of returner incidents in a hall new to the elf | Share of returner incidents | [E-031] | Saga alone; she could not reproduce it from the extracts | NO |
| N-23 | About 1,900 permanent elves (~14%) eligible to retire within three seasons; 9 of 14 Electronics setup technicians eligible | Eligibility, not departure | [E-032, E-013] | 1,900: Saga once. 9 of 14: Saga / Elf People figure (hall level; individual attribution withheld, C-13). Eligibility is not departure date or knowledge loss | 9 of 14: YES + limit, sourced to Saga/ElfHR. 1,900: NO |
| N-24 | Halvard's tally: ~1,100 marks; ~25 questions carry ~70% (~770 of 1,100) | Questions put to him on his benches/shifts, paper since 2022 | [E-003, E-004] | Repeated by Halvard (one person). Team has not seen the transcription. Tally does not separate routine from supervised questions, or minutes or silent elves [E-005, E-012] | YES + limit ("one technician's own paper tally, his benches only, unseen by the team"); NOT as a share of avoidable questions |
| N-25 | Bram: veterans produce ~30% less in October when teaching | One teaching veteran's output, estimate | [E-055, E-163] | Bram: "a guess from walking the floor". Edwin: no Finance cost, a link is "a claim" [E-132] | NO as fact. Attribute as Bram's guess if used |
| N-26 | ~2 weeks shadowing first-timer; a few days same-bench returner; six learners at once | Time a new elf shadows | [E-009, E-008; Bram's "about two weeks" in group, S-022 row 41] | Two people, from memory; nobody measures time to work alone [S-001 §9] | NO (memory); UNKNOWN baseline — needs hall-level measurement next season |
| N-27 | ~900 late starters (signed after 1 Oct, started mid-month, one-day course) | New seasonal elves | [E-037, E-252] | Saga (repeated alone, twice); what the one day drops is unknown | YES + limit, attributed to Saga; no comparison with on-time starters exists |
| N-28 | Card reprint "a week or more" vs "wasn't weeks" | Halvard's last card change | [E-002 vs E-153, E-154] | Halvard conflicts with himself (may be two different changes); "nobody keeps a list of the cards" [E-247] | NO. UNKNOWN — needs a timed card change |
| N-29 | Band A 35-50 person-days; B 250-450; C >900; €700/day assumed (€50k = ~70 days) | OUR (AI) estimates from a prior unreviewed draft | [S-046: budget-tiers.md, "Build effort", "How the estimates were made"] | Nobody at NPE gave a rate or cost; veteran hours, readers, printing, hosting, devices excluded | NO as fact. ASSUMPTION; label "pod estimate" |
| N-30 | Time for a new elf to work alone: baseline | — | [S-001 §9; E-161 (BRA-22); S-022 "Figures that do not exist"] | Nobody measures it | UNKNOWN — needs a hall-level measurement design agreed with the Council |

### Disputed numbers explained (the brief says "find out who disagrees, and why")

1. **410,000 overtime hours (N-10).** The figure is not disputed as a count (ElfHR). What is disputed is the story hung on it. Workshops (Bram) believes October teaching shows up in December overtime but admits no record splits coaching from everything else; Finance (Edwin, group round) says the 30%-to-overtime link is "a claim, not something Finance has checked"; Elf People (Saga) has never seen the hours split by hall or by permanent/seasonal and says a split is a new Council request. Consequence: the Business Statement may say "410,000 overtime hours" but must NOT claim a causal saving from onboarding. [E-202, E-132, E-231]
2. **38% prepared "well" (N-08).** Disputed in meaning, not value. It is a finishers-only survey; early leavers (who may be the worst-prepared) never get it; response rate unknown; never split by returner vs new or by hall. It is evidence of a problem, not a baseline for success. AI INTERPRETATION. [E-026, E-141]
3. **98% completion (N-07).** Its owner says it measures attendance. Combined with ~900 one-day late starters the denominator is unclear (our observation, not raised at NPE). Never quote it as readiness. [E-025, E-037]
4. **"40% new" (N-04) vs "familiar".** The 60% returners are not all familiar with their hall: ~45% same hall (Saga, unverified) / "about half" in unfamiliar hall (Bram, rough). Two people, two rough figures that roughly agree but neither is from a record. [E-024, E-054]
5. **Two different "30%" figures.** Saga's 30% = first language not English/German; Bram's 30% = lost output while a veteran teaches. Do not conflate them in text. [S-022 rows 33 and 40]
6. **The "Nobody looks" claim (IT quote in brief §3).** Pip himself now qualifies it: low Hollow views read as "people don't look", but the floor cannot open the wiki (phones in lockers, no terminals). [E-069, E-010, E-046]
7. **Gifts wrong (1.4M).** Disputed in NPE's own text (Family Relations higher, Logistics lower). Outside Challenge F. [S-002 §2, §8]
8. **Halvard's own conflicts.** Card reprint time (a week or more vs not weeks) and whether a card may carry "which board revision is this" (three accounts yes by markings; one never). Not a dispute between people but within one; keep as UNKNOWN / team rule. [E-002, E-153, E-159, E-237]

---

## (c) Top 15 open questions that matter most for a Monday Gate-1 commitment

Chat facts: open until 20 Dec 23:59 Kyiv [S-003]; 2,000 characters per message; one question at a time; ~80 turns per conversation; every pod member sees every conversation; people do not remember earlier conversations [S-003: welcome.md, chat field guide]. On 11 Dec the team chose NOT to ask OQ-03, -04, -05, -07, -08, -21, -51, -52, expecting "I don't know" [S-023: open-questions.md, intro]. Gate 1 is Mon 14 Dec 18:00, so a chat answer is only useful if it lands by then or is flagged as post-Gate learning.

Channel key: **CHAT-NOW** = ask a named interviewee today/tomorrow; **CHAT-AFTER** = needs a prerequisite (written design, data) before it can be asked; **ORGANISERS** = outside the chat (pod event channel); **UNKNOWN** = already asked alone, nobody reachable can answer, record as `UNKNOWN — needs <who>` and state the assumption.

| Rank | OQ | Question | Whom | What it holds up for Gate 1 | Channel | What to write in Gate 1 if it stays unanswered |
|---|---|---|---|---|---|---|
| 1 | OQ-28 | How does a written design reach the Works Council and how long does an answer take? | Eira / Saga (each pointed to the other) | Every measurement or scheduling element; the whole timeline to Oct 2027 | UNKNOWN [E-224, E-232] | "Council route and length UNKNOWN — needs Eira/Saga after the season; plan the Council step first, in Jan; nothing that changes measurement or scheduling starts before it" |
| 2 | OQ-01 | What does the February Season-2027 budget round need, and by when? | Edwin / Mrs. Claus (host refuses them alone) | Which band to ask for; the pitch format | UNKNOWN [E-233, E-225] | "Only the date (February) is known; route and content are ASSUMPTIONS" |
| 3 | OQ-11 + OQ-29 + OQ-54 (cluster) | Who pays and who signs under €50,000; do veterans' rostered hours count as spending; who pays in season two? | Edwin, Mrs. Claus, Finance | Costing, the €50k line, Edwin's "who pays next year" condition | UNKNOWN [E-226, E-233, E-239, E-225] | "No named payer/approver below €50k; state our assumption openly (e.g. veterans' hours counted as cost, not as new spending) and label it" |
| 4 | OQ-32 | Who can name the role that keeps one hall's station cards correct? | Mrs. Claus, Bram, Tove (none will take it) | The core of any "answers/cards kept current" design; safety | UNKNOWN [E-193, E-155, E-234] | "NPE has not assigned the role; the proposal names the role it needs (hall-level, years at the stations, say to pull a card the same day) and asks the first hall's lead to nominate" |
| 5 | OQ-02 | What does Elf People need before releasing hall-level extracts? | Saga | Any data-based claim or measure; baseline for returners/early leaving | CHAT-NOW (asked twice; do NOT re-ask wording/date); ask effort once list of cuts exists [E-230] | "Extract approval text and release date UNKNOWN; no figure from the extract is used as a baseline" |
| 6 | OQ-37 | The five synthetic datasets and the tally transcription | Organisers | Data-driven analysis; OQ-15, OQ-03, OQ-04, OQ-36 | ORGANISERS (no route given in chat) [E-093] | "Samples not received; any figure computed from our own test data is synthetic" |
| 7 | OQ-38 | Gate 1 rules, document contents, judging weights, demo format | Organisers | The shape of both deliverables | PARTLY ANSWERED: S-004 now gives Gate 1 deadline (Mon 14 Dec 18:00 Kyiv), GitLab+VPN, weights, 5-min demo + 3-min Q&A, "cannot win if" rules. Still UNKNOWN: pod GitLab URL, required section contents, "Christmas Curveball" content [S-004 Slides 5-7] | Note S-023 predates S-004; mark OQ-38 partly closed |
| 8 | OQ-35 | Is sending hall text to an outside model Helga's to approve? | Helga (host weakens her availability) or Pip | Whether any AI feature may use an external model at all | CHAT-AFTER: needs the exact outgoing text, examples, provider [E-175, E-176] | "No real NPE text leaves the data centre; AI feature runs on synthetic data / inside NPE; approval path described, not assumed" |
| 9 | OQ-24 | What would IT need (staff time, money) to host and support a small app for a year? | Pip | Cost, owner after January, feasibility | CHAT-AFTER: needs a one-page written design (what it does, where it runs, who signs in, what data, what leaves). Pip will not estimate without it [E-120, E-174] | "IT cost UNKNOWN; hosting owner/support named as a precondition, not assumed" |
| 10 | OQ-26 | What would the Council want to know before free text from the exit survey/incident log is read by a model? | Eira (+ Saga as data owner) | Whether the model-reads-free-text path stays in scope | CHAT-AFTER: short written description first; never shown to anyone [E-082] | "Path excluded from the MVP; risk recorded" |
| 11 | OQ-58 / EIR-30 | Who may see two halls' figures side by side, and what is counted? | Eira | The success-metric audience; avoiding a "target between halls" | CHAT-AFTER: team must name the audience first. Hall-only conditions already on record [E-244, E-260] | "Each hall sees only its own figures; side-by-side visibility not proposed" |
| 12 | OQ-08 | How are ~900 late starters counted in the 98% completion figure? | Saga | Whether 98% may be quoted at all | CHAT-NOW (never asked; cheap) [E-025, E-037] | "98% = attendance; denominator UNKNOWN; not used as a baseline" |
| 13 | OQ-05 | How are "first weeks in the hall" counted for returners, and who produced the 58% / two-thirds splits? | Saga | Whether any incident share may be quoted | CHAT-NOW (never asked on definition) [E-030, E-031] | "58% and two-thirds NOT quoted; incident rate per hour exposed UNKNOWN" |
| 14 | OQ-22 / OQ-42 | How does a seasonal elf receive her roster and anything else before the first shift? | Saga (never asked how the PDF travels); if she names only her rostering team, that team is out of reach | Any "before the first morning" element; returners' day-one | CHAT-NOW once; fallback UNKNOWN [E-241 (MIR-29), E-146, E-147] | "No route to an elf before the first morning is confirmed; anything for a newcomer must reach them at the hall" |
| 15 | OQ-15 + OQ-21 | Which tally questions can a written answer carry; what do cards, whiteboard and hall spreadsheet show side by side? | Halvard (respect HAL-43) | The size of the addressable problem; stale-card prevalence | OQ-21: CHAT-NOW (Halvard suggested the comparison himself). OQ-15: CHAT-AFTER (needs the tally transcription, OQ-37) [E-216, E-247, E-005] | "Share of routine questions UNKNOWN; card accuracy never checked" |

Also tracked but ranked below 15: OQ-55 (Santa on cost after season one; expect a referral to Edwin), OQ-39 (who may be interviewed; host contradicts itself), OQ-36 (hall names across systems; Juno/Pip), OQ-07 (what an early leaver costs; ask Saga alone), OQ-20 and OQ-53 (card-change time, log contents: UNKNOWN), OQ-45 (Henrik/LISTA: out of scope) [S-023: open-questions.md].

AI INTERPRETATION on ranking: the ranking is ours, not the team's agreed ranking; S-023 itself says its "What blocks what" table "is a reading aid, not a ranking the team has agreed".

---

## (d) One-page timeline: now (Sat 12 Dec 2026) to the 17 Dec demo, and on to Season 2027

Hackathon dates are from the organiser slides [S-004 Slides 4-6]; NPE story dates from company §3 and brief §2. The two calendars line up: the Night is 24 Dec, "about ten days" after Gate 1 [S-002 §3]. Times are Kyiv for hackathon items.

```mermaid
timeline
    title Challenge F - from now to Season 2027
    section Hackathon week
        Sat 12 Dec (today) : Discovery docs, assumptions, chat open
        Mon 14 Dec 18:00 : GATE 1 - business statement and TSO in GitLab
        Tue 15 - Wed 16 Dec : Build and test, mentor feedback, Christmas Curveball
        Thu 17 Dec : GATE 2 - release candidate, evidence pack, 5 min demo, 3 min Q and A
    section Season 2026 closes
        15 Dec : Production freeze in halls
        18 - 22 Dec : Gifts to hubs, chat closes 20 Dec 23:59
        23 Dec : Seasonal contracts end, exit survey week
        24 Dec : The Night
    section Season 2027 lead-up
        Jan : Retrospective, Council consultation can start, veterans hours Jan to Aug
        Feb : Season 2027 budget decided
        Mar : Henrik Dahl retires
        May to Sep : Recruitment and onboarding planning
        Oct : 3-day classroom, three shifts, target by next October
```

| When | Event | Constraint it creates | Source |
|---|---|---|---|
| Sat 12 Dec (today) | Slides transcribed; discovery drafts; interview chat open until 20 Dec 23:59. Seven people can be interviewed. | Use chat for OQ-12/-05/-08/-21/-22 only if cheap; record the rest as UNKNOWN | [S-003; S-004 header; E-215] |
| Sun 13 Dec | Pod working day; no organiser event | Gate A (Business Statement) needs human approval in writing before Gate-1 push (AGENTS.md pipeline) | [AGENTS.md] |
| **Mon 14 Dec, 18:00 Kyiv** | **Gate 1: both documents pushed to the pod GitLab repo (VPN). Miss = disqualified.** | Hard deadline | [S-004 Slides 5-6] |
| Tue 15 Dec | Build and test day 1: end-to-end working slice; mentor feedback; Christmas Curveball (content unknown). NPE production freeze: halls stop starting new items | Demo must run on synthetic or test data; no live-floor pilot | [S-004 Slide 5; S-002 §3; E-058] |
| Wed 16 Dec | Build and test day 2: failure scenarios, security, human review | AI failure scenarios must be explainable and testable or the project "cannot win" | [S-004 Slides 5, 7] |
| **Thu 17 Dec** | **Gate 2: release candidate, evidence pack, 5-min demo, 3-min Q&A, retro and awards** | Judged 25/25/25/25 | [S-004 Slides 5, 7] |
| 18-22 Dec | Gifts move Depot to hubs. Chat closes 20 Dec 23:59 Kyiv (last chance to ask stakeholders) | Any post-demo question to NPE personas must be asked by 20 Dec | [S-002 §3; S-003] |
| Last week before 23 Dec | Exit survey runs; finishers only | 38% number for 2026 will exist in January; early leavers still excluded | [S-001 §2; E-026] |
| 23 Dec | Seasonal contracts end; no standing contact with seasonal elves afterwards until next hire | Anything to ask seasonal elves must happen before this (not feasible this week) | [S-001 §2, §3; E-101; S-019 Calendar] |
| 24 Dec | The Night | Nothing may disrupt production before it | [S-001 §7; S-002 §3] |
| 26 Dec - 15 Jan | Complaints, replacements, returns | Quiet period for halls is not yet; IT/Elf People stretched | [S-002 §3] |
| January | Season retrospective (seasonal elves absent); Council consultation can begin after the season, by an unknown route/length; Bram's window for rostered veteran hours opens Jan-Aug; IT quieter Jan-Sep | Earliest start of Council step; freeze lifts after season (date not stated in sources: UNKNOWN) | [S-001 §2; E-079; E-163; E-174; S-019 Calendar] |
| After the Night and retrospective | Mrs. Claus would have room to look at card/revision ownership; no date, no promised decision | Owner decision cannot be assumed before spring | [E-193] |
| **February 2027** | **Season 2027 budget decided.** No hall result can exist by then (nothing runs on a floor before the Night; first observable season is Oct 2027) | A band B/C ask in Feb 2027 is asked "without the saving Edwin wants"; "band A first, then B" argues B in Feb 2028 (AI INTERPRETATION from S-046) | [S-001 §2; S-046: budget-tiers.md, "Timing against the February budget"] |
| March 2027 | Henrik Dahl (LISTA) retires; no handover plan | Outside the halls; out of scope unless chosen | [S-001 §2; E-210] |
| Feb - Aug 2027 | Quieter in halls; Bram would not promise hours without asking leads; Halvard could give no hours; hours promised for quiet months get dropped in September unless named | Veteran time must be a named line on a roster | [S-019 Calendar; E-115, E-098, E-158] |
| May 2027 | Recruitment for Season 2027 starts (May-Sep) | Off-season contact with last season's elves needs Saga + Council wording | [S-001 §2, §3; E-105] |
| Summer 2027 | Onboarding for Season 2027 planned | Window for any change to the classroom week or rostering (all need prior consultation) | [S-001 §2, §7] |
| September 2027 | Halls send headcount requests; Bram does not promise veterans' time in September | Late headcount requests create late starters (Saga's view) | [E-163; E-252] |
| First week Oct 2027 | Three-day classroom; rostering after it; first observable pilot season (one hall) | Any pilot must be Council-seen, role-based, with paper at the bench | [S-001 §3, §7; S-046] |
| Oct - Dec 2027 | Three shifts; veterans' time is a "no" for Bram; Halvard's October teaching; Santa's target: new elf works without a veteran at their elbow in half today's time, returner from day one | Measurement design must be agreed with the Council before October | [S-001 §9; E-163; E-205] |
| UNKNOWN | Date the 1 Dec season freeze lifts; date any Council meeting can be scheduled; date seasonal-elf contact details are available | UNKNOWN — needs Pip/Mrs. Claus (freeze), Eira/Saga (Council), Saga (contacts) | [S-023 OQ-28, OQ-42; E-224] |

AI INTERPRETATION: given the freeze, Council timing and the 23 Dec contract end, nothing in this plan can touch real NPE floor operations, real elf data or live core systems before January. The Gate-2 demo is therefore a working slice on synthetic/test data, and the Business Statement should state this openly [AGENTS.md rule 5; S-004 Slide 7].
