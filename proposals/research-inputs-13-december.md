# Research inputs of 13 December (for the team to weigh)

> **Status.** Written by Oleg Kuts with an AI agent (Claude) on 13 December 2026, carried over from his working notes outside this repo. **Not reviewed by the team.** These are inputs, not decisions: each item says where it fits or conflicts with the newest candidate, [Bench Guide v3](gate-1-bench-guide-zero-runtime-ai.md). The working notes used older `NEW-*` fact IDs; every ID below has been re-pointed to a row in [`../knowledge/findings.csv`](../knowledge/findings.csv). If this file and the knowledge base disagree, the knowledge base is right.

## 1. Measures to consider

- **Verified-edition coverage (leading).** Share of safety-relevant stations whose posted paper is the current confirmed edition or a Stop Card; "unchecked" when the monthly walk tick is overdue. It describes stations only, which fits "equipment, not elves" (`EIR-14`). Baseline: Halvard's three local records, compared after the season (`HAL-44`, `HAL-56`, `OQ-21`).
  - *Fit with Bench Guide:* compatible. Bench Guide already keeps stations, editions and take-down lists, so the tool could compute this with no elf input.
- **Superseded-card exposure (secondary).** Hours from a revision being entered to the last old copy being ticked down, summed per hall-month.
  - *Caution, from our own red team:* with one or two people doing take-downs, "change-to-pulled hours" clocks a technician or role, which is the `EIR-33` problem plus a productivity-style measure. Do not adopt without asking Eira whether it is an equipment record or a measure of someone's work. Bench Guide does not use it; keep it that way unless she says yes.
- **Tally as a lagging proxy.** *Conflicts with Bench Guide*, which retires M1 because the tally is one technician's, unseen and mixed (`HAL-03`, `HAL-04`, `HAL-05`, `HAL-12`). Listed only so the team knows the earlier idea was dropped on purpose.
- **Minimum cell size.** A default of 5 per published cell (applied to every filter and export) can be *proposed* to the Council as a design choice. It is not a legal standard and nobody at NPE has set one; the Council sets it when it reads a design (`EIR-05`, `OQ-46`, `EIR-39` safeguard 4).

## 2. Owner as a post, with a deputy and a vacancy rule

- The card owner is a **post** (a "Station Card Owner" plus a deputy), appointed in writing, not seasonal (`BRA-23`). The holder's name lives on the appointment letter IT keeps, not in the tool. This answers Pip's "person or role" plus a live holder behind it (`PIP-30`), and refuses shared or role sign-ins (`PIP-33`).
- Only the post-holders sign in, with individual IT logins at the door; the app receives the post only. IT's log stays security-only with written retention, which Pip could not yet give (`PIP-28`). Eira's conditions still apply: a kept name is still a name (`EIR-31`), a role is often one person (`EIR-33`), and her five safeguards come first (`EIR-39`).
- **Vacancy rule:** the deputy covers; if both posts are empty, a banner shows, IT is notified, and cards turn "unverified" after 30 days. Safety-relevant stations then stay pulled (`SAN-17`, `BRA-38`).
- *Fit with Bench Guide:* compatible with its individual-login / role-only split (section 5). Who appoints the post is **still unknown**: the working notes assumed Mrs. Claus owns season two, but on 13 December Santa said he does not know and named Mrs. Claus, Bram and Pip as people to ask (`SAN-18`, `SAN-19`, `OQ-11`, `OQ-54`). Do not write "Mrs. Claus owns it" in Gate 1.

## 3. A payload sheet for Helga

A one-page list of exactly what text, if any, leaves the building, where it goes, and what it never contains (no elf names, no family data). Hosting outside the data centre needs Helga's written approval (`PIP-20`), and Pip confirmed that any new use of family data, including sending it outside, needs her written approval (`PIP-35`). He did not say that text without family data needs none: for such text his earlier answer that anything sent outside needs her approval (`PIP-31`) stays unresolved, so ask Helga before anything is sent. With Bench Guide's zero runtime AI, the sheet may be short: it would cover the offline prep tool only.

## 4. Failure scenarios worth adding to the test list

From the working notes' F1–F11; these five are not obviously in Bench Guide's suite (section 6):

| # | Failure | Guardrail | Test |
| --- | --- | --- | --- |
| F3 | A sound or feel cue becomes a written step | Sensory content goes to "stand beside it", never onto the card | "You hear it go off" never appears as a step |
| F6 | A personal remark about a colleague leaks | Dropped; raw notes destroyed after signing | Seeded fictional remarks absent downstream |
| F9 | Nobody confirms a card in October | Safety-relevant stations fail closed; a station counts as verified only once the old card's take-down is ticked | (a) No new paper is printed. (b) The old card is already posted and nobody confirms it: until the take-down is ticked, the station never shows as verified and counts against coverage |
| F10 | Owner post vacant | Banner, IT notice, "unverified" at 30 days | Vacancy fixture |
| F11 | A small cell re-identifies someone | Suppress below the Council's minimum | A two-station hall shows "not shown" |

F3 and F6 apply to Bench Guide's offline prep tool, not the floor app. F9 to F11 are deterministic and fit the floor app as is.

## 5. Returner orientation lines

For an elf moved to a new hall: three short lines (who the lead is, who to ask, what the hall makes), translated and plain, never teaching a station or safety and never saying what they "should already know" (`MIR-32`, `MIR-28`). *Fit with Bench Guide:* an addition to the start sheet; costs one print field per hall.

## 6. Outside analogues (direction only)

Use these as precedents, not as NPE baselines. Weak sources are flagged.

- **Early-tenure injury.** Workers under one year of tenure were 22.2% of the US workforce but 33% of days-away cases in 2023–2024 ([NSC Injury Facts](https://injuryfacts.nsc.org/work/industry-incidence-rates/work-injuries-and-illnesses-by-length-of-service/), BLS data). UK HSE found roughly three times the injury rate for under-six-month workers versus five years or more ([HSE](https://www.hse.gov.uk/STATISTICS/adhoc-analysis/workplace-injury-rates.htm), 2005–2008 data; quote the ratio, not the dated rates).
- **Retiree knowledge capture.** APQC's 2025 survey: 8% of organisations consistently capture knowledge from departing retirees; the top barrier is lack of time (52%) ([APQC](https://www.apqc.org/resource-library/resource/navigating-great-retirement-km-ai/html); co-run with a vendor, so secondary). Supports scheduling capture into off-season work rather than adding it to December.
- **LLMs on procedures.** SOP-Bench: the best configuration reached 72.4% task success on industrial SOP tasks, and completion is not correctness ([arXiv 2506.08119](https://arxiv.org/html/2506.08119v2), preprint). Supports testing correctness against a gold set, as Bench Guide's CI does.
- **Lockout/tagout tiers.** OSHA trains authorised, affected and other employees to different depths ([OSHA](https://osha.gov/etools/lockout-tagout/tutorial/employee-training-communication)). A precedent for the Stop Card and "who must know what".
- **Monitoring and co-determination.** BAG 1 ABR 16/23 (16 July 2024): a system that lets supervisors listen in is a monitoring device even without recording ([BAG](https://www.bundesarbeitsgericht.de/en/?p=1944193)). Supports treating any station-activity log as a Council matter.
- **Weak:** the minimum-group-size default of 5 comes from a survey vendor ([CultureMonkey](https://www.culturemonkey.io/employee-engagement/anonymity-thresholds-in-employee-surveys/)); the "eight months to full productivity" figure is second-hand via a vendor blog. Do not quote either as evidence.

## 7. Questions these inputs raise

1. **Eira:** is "hours a superseded card stays posted, summed per hall-month, no name or role" an equipment record (`EIR-14`) or a measure of someone's work (`EIR-33`)?
2. **Pip:** do two appointed post-holders with individual IT logins, the tool storing only the post, meet his owner and "who got in" conditions, and what retention would IT set (`PIP-28`, `PIP-33`)?
3. **Bram, pending Tove:** which Electronics stations are safety-relevant, so that an unconfirmed card stays down (`SAN-17`)?
