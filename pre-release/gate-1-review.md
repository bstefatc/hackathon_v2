# Gate-1 review: business statement and technical solution overview

| Field | Value |
| --- | --- |
| Reviewed | [`pre-release/business-statement.md`](business-statement.md), [`pre-release/technical-solution-overview.md`](technical-solution-overview.md) |
| Against | Originals in [`gate-1/`](../gate-1/) at commit [`840b0071`](https://github.com/bstefatc/hackathon_v2/commit/840b0071e8698aaf8ef6daba2913243fbb61c638) (14 December 2026) |
| Reviewer | AI review agent (Claude Opus), read-only, two rounds on 14 December 2026 |
| Human acceptance of findings | UNKNOWN — a named teammate accepts or rejects each finding |

## What the restructure changed

- **Business statement:** an at-a-glance table, then the four gate questions in order (who has the problem, why it matters, hypothesis, how we measure success). A single metrics table gives definition, baseline, target, timeframe and method; then a scope table of the fifteen problems, limits and confidence, and the template's closing "We believe that…" statement. Terms and sources moved to appendices.
- **Technical solution overview:** an at-a-glance table for what we build, the architecture and how the pod uses AI. It adds an MVP scope table (in/out, linked to the business statement), a before/after M1 table, a "Serves" column linking each component to the hypothesis or a check, milestones, a "what stays human-owned" list, and a risks table.

## Evidence check (round 1, originals)

- Every finding ID cited exists in [`knowledge/findings.csv`](../knowledge/findings.csv) (HAL, BRA, SAN, EIR, SAG, PIP, MIR, DAT, EDW, HEL, HST series), and every SD-nn, OQ-nn and P-nn exists.
- Figures match [`knowledge/numbers.md`](../knowledge/numbers.md): [SD-16](../knowledge/numbers.md?plain=1#L106) (217/843 = 25.7%, 652/1,551 = 42.0%); [SD-39](../knowledge/numbers.md?plain=1#L129) and [SD-42](../knowledge/numbers.md?plain=1#L132) (two tray texts, two revision texts, three reject routes on four rows, one indexed); [SD-43](../knowledge/numbers.md?plain=1#L133) (227/2,500; 89/84/54); [SD-44](../knowledge/numbers.md?plain=1#L134) (8.4% against 10.2%); [SD-45](../knowledge/numbers.md?plain=1#L135) (62/480 against 45/321; 35/480 against 26/321); [SD-49](../knowledge/numbers.md?plain=1#L139) (243/31, 273/40, 244/37); [SD-70](../knowledge/numbers.md?plain=1#L160) (7 of 31). Also [SD-03](../knowledge/numbers.md?plain=1#L93), 04, 07, 09, 14, 30, 33, 34, 35, 38, 48, 52, 56, 71 and 73.
- Sample pages: [HOL-05569](../sample_data/hollow_page_index.csv?plain=1#L5570) and [HOL-02079](../sample_data/hollow_page_index.csv?plain=1#L2080) have the quoted texts, sit in the IT and Woodcraft spaces, have 0 views, and [HOL-02079](../sample_data/hollow_page_index.csv?plain=1#L2080) was last edited 2018-11-27. Revision rows (3 and 4) match; [HOL-02844](../sample_data/hollow_page_index.csv?plain=1#L2845) is the newest page (2025-06-17).
- [HAL-03](../knowledge/findings.csv?plain=1#L4)'s wording and limits are reflected faithfully; [BRA-22](../knowledge/findings.csv?plain=1#L162) is correctly one reaction; [BRA-39](../knowledge/findings.csv?plain=1#L273), [EIR-37](../knowledge/findings.csv?plain=1#L290) and [SAG-51](../knowledge/findings.csv?plain=1#L284) support the "three steps" ([`proposals/gate-1-hub-proposal.md`](../proposals/gate-1-hub-proposal.md), [line 300](../proposals/gate-1-hub-proposal.md?plain=1#L300)).
- Organisers' documents: [brief §1](../sources/organisers/brief.md#1-the-situation) (4,000 / 5,500), [§3](../sources/organisers/brief.md#3-how-onboarding-works-today) (5,900), [§1](../sources/organisers/brief.md#1-the-situation)/[§5](../sources/organisers/brief.md#5-what-we-know-in-numbers) (38%), [§2](../sources/organisers/brief.md#2-why-now), [§7](../sources/organisers/brief.md#7-constraints), [§9](../sources/organisers/brief.md#9-target-outcome) and [company §6](../sources/organisers/company.md#6-policies-and-constraints-that-apply-everywhere) (freeze, EUR 50,000) match.
- AI usage log rows 6 and 7 match the claims; 44 test functions exist.
- Arithmetic: problem types 1 / 3 / 10 / 1 = 15, checked row by row; capacity 64 − 8 = 56 = 51.5 + 4.5.

## Restructure check (round 2, at the pre-release versions)

- No ID or figure was lost from either document. The only new ID is [SAN-11](../knowledge/findings.csv?plain=1#L199) on the MVP "Any safety instruction: Out" row; the only new numbers are section numbers, the commit pin, and "about 2.7 of the 8" held hours (from the hub proposal, [line 223](../proposals/gate-1-hub-proposal.md?plain=1#L223).
- The before-change M1 state (1 confirmed, 1 routed, 1 open) is supported by the original demo step 9: "trays confirmed then routed; revisions routed; rejects open".
- Against the gate criteria, both documents now answer each required question clearly, and every MVP item links to the business statement, as [`AGENTS.md`](../AGENTS.md) requires.

## Findings and status

| # | Severity | Document | Finding | Status |
| --- | --- | --- | --- | --- |
| 1 | P0 | Both | Approver names and approval date are empty; [`AGENTS.md`](../AGENTS.md) requires them at each gate | **Open — team to fill in before the push** |
| 2 | P1 | Business statement §7 | "About 1,100 questions" read as if on the three bench questions; the tally covers all kinds, mixed with supervised tasks ([HAL-03](../knowledge/findings.csv?plain=1#L4), [HAL-05](../knowledge/findings.csv?plain=1#L6)) | Fixed: "of all kinds… with no count for these three" |
| 3 | P1 | Business statement §4.1 | Outcome measure M2 had "None set" as target and "Later pilot" as timeframe | Fixed: both `UNKNOWN — needs…`; added "Gate 1 success is M1" |
| 4 | P1 | Business statement, sources | Sources pointed at "the commit that carries this document" | Fixed: pinned to [`840b0071`](https://github.com/bstefatc/hackathon_v2/commit/840b0071e8698aaf8ef6daba2913243fbb61c638) |
| 5 | P1 | Technical overview §4, §7 | Usage-log sign-off risk dated 13 December; rows 2 onward still "Pending" | Fixed: restated as open on 14 December. **Team action: sign at least rows 9–12** |
| 6 | P1 | Technical overview | No link from build items to the hypothesis | Fixed: "Serves" column and MVP scope table |
| 7 | P2 | Technical overview §6 | Held 8 hours read as for the changed requirement alone | Fixed: shared with the run-throughs (about 2.7 h) |
| 8 | P2 | Business statement | "Contradictory" overstated the revision texts, which differ ([SD-39](../knowledge/numbers.md?plain=1#L129)) | Fixed: "missing, differing or contradictory" |
| 9 | P2 | Business statement [P-05](../knowledge/problems.md#p-05-the-same-questions-reach-the-veteran-every-season-because-guidance-at-the-bench-is-hard-to-find-and-use) | "Confirm-and-print is designed" clashed with demo steps 5–6 | Fixed: "runs in the demo; at NPE it is designed" |
| 10 | P2 | Business statement, confidence | A fact (not hall-specific, [SD-44](../knowledge/numbers.md?plain=1#L134), [SD-45](../knowledge/numbers.md?plain=1#L135)) sat under "uncertain" | Fixed: moved to "We know" |
| 11 | P2 | Business statement §1 | "0 views, outside Electronics" cited [SD-49](../knowledge/numbers.md?plain=1#L139), which doesn't say it | Fixed: cites [`sample_data/hollow_page_index.csv`](../sample_data/hollow_page_index.csv) |
| 12 | P3 | Business statement §1 | [DAT-12](../knowledge/findings.csv?plain=1#L309) bullet labelled "Contradicting" | Fixed: "Missing evidence" |
| 13 | P3 | Technical overview §5 | Brief §8 applies to uses that could identify or assess an elf | Fixed |
| 14 | P3 | Technical overview §4 | "Like every other row": row 1 is already signed | Fixed |
| 15 | P3 | Technical overview §4 | Gemini wrote [`guard.py`](../process/guard.py) (log row 6), not only a critic | Fixed |
| 16 | P3 | Business statement [P-08](../knowledge/problems.md#p-08-elves-who-read-neither-english-nor-german-depend-on-unplanned-peer-translation) | [SD-14](../knowledge/numbers.md?plain=1#L104)'s 31.8% assumes "UK" means Ukrainian | Fixed: caveat added |
| 17 | P1 | Technical overview, at a glance | Claimed a named person signs off at each stage | Fixed: "a person decides what counts; sign-off of rows 2 onward pending" |
| 18 | P2 | Technical overview §7 | Risk row both said rows 2 onward pending and "no row signed" | Fixed: contradiction removed |
| 19 | P2 | Technical overview §7 | Mitigation column read as team decisions ("Accepted…") | Fixed: column marked as proposed by the drafting agent, pending team sign-off |
| 20 | P3 | Technical overview | "Standard library only", but printing uses the browser | Fixed |
| 21 | P3 | Technical overview §2.1 | "Why this stack" rationale is new | Fixed: labelled AI INTERPRETATION; "no install" cut |
| 22 | P3 | Technical overview §5 | Duplicate [brief §8](../sources/organisers/brief.md#8-privacy-and-safety) clause | Fixed |
| 23 | P3 | Technical overview §1.2 | Safety-instruction exclusion cited only [SAN-11](../knowledge/findings.csv?plain=1#L199) | Fixed: [brief §8](../sources/organisers/brief.md#8-privacy-and-safety), [HAL-16](../knowledge/findings.csv?plain=1#L17), [MIR-20](../knowledge/findings.csv?plain=1#L166), [SAN-11](../knowledge/findings.csv?plain=1#L199) |

## Before the push (team)

1. Fill in approver names and the approval date in both documents.
2. Sign usage-log rows 9 to 12 (or more), or keep the §7 risk row as an open risk.
3. Accept or reject each finding above and record the reviewer's name in this file's header.
