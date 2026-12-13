---
artifact: adr
version: "2.0"
created: 2026-12-12
updated: 2026-12-12
status: proposed
---

# ADR-0004: Roles-only data model with no elf table; one hall figure per intake behind a minimum group size

## Status

**Proposed (v0.2, 2026-12-12).** The minimum group size is **UNKNOWN — set by the Works Council on a written design** [E-080 (EIR-05)]; the demo placeholder (10) is labelled "not agreed".

Supersedes v0.1 in these points (critique F-09, F-13, F-36; Business Statement v0.2 M1/M2b):
- The weekly `tally_week` table is replaced by **`intake_tally`: one row per hall, intake and category group** (M1 is one number per intake; no weekly curve, no shift-by-shift figures [E-082 (EIR-07)]).
- Take-down records carry `met_h1_rule` (the H1 withdrawal rule) instead of `closed_same_shift`, and it is **shown only as a hall aggregate**, never per role.
- **Server-side session binding** of `hall_id` + `role_id` replaces "pick a role from a list"; hall scoping never comes from the URL.
- Privacy claims tightened: "no person table; **pseudonymous by role** where a role is one person"; E-124's proviso quoted; schema **snapshot allowlist** test replaces the column-name pattern test; free-text columns scrubbed on write.
- `translation` table removed (translation out of scope).

**Date:** 2026-12-12
**Deciders:** Pod tech lead (PENDING).

## Context

- **Rule (FACT):** "Nothing may track or rank individual elves' productivity. Team-level and hall-level measures are fine" [S-002: company.md, §6].
- **CUSTOMER OPINION (Eira Lund's account, not a Council decision):**
  - Station cards are "equipment, not elves", **provided** anonymous near-miss notes cannot re-identify a worker via shift timing and single station, and the owner role never becomes one blamed individual [E-124 (EIR-14)].
  - A record of which station each elf worked is an individual record, "pseudonym or not" [E-177 (EIR-23)].
  - A confirmer's name kept behind the screen "isn't anonymous" [E-245 (EIR-31)]; "a role is often one person" [E-259 (EIR-33)].
  - Comparing successive shift totals could identify someone [E-082 (EIR-07)]; a count per bench-shift points at a person [E-169 (EIR-21), unverified].
  - Hall-level measures are fine if who sees them, and for what, is written down [E-260 (EIR-34)]; no group-size threshold exists [E-080 (EIR-05)].
- Halvard recalls six learners at his elbow [E-008 (HAL-08)]: a realistic small cohort is below any plausible threshold.
- Pip cannot say what IT's security log records by default or for how long [E-250 (PIP-28)].

## Decision

- **Tables (complete list):** `hall`, `station`, `spot`, `role`, `question`, `source_document`, `source_sentence`, `station_safety_block`, `card`, `card_version`, `card_line`, `sheet`, `sheet_line`, `gap`, `conflict_flag`, `change`, `withdrawal`, `takedown_item`, `intake_tally`, `llm_call_log`. Fields: TSO Appendix A.
- **No `elf`, `user`, `person` or `employee` table**, and no name, ID number, `elf_key` or e-mail column. A CI **schema snapshot test** compares every table and column with an approved list; any new column fails the build until a reviewer adds it.
- **Confirmations store the role, not the person** (`confirmed_by_role_id`, `confirmed_week`). The duty holder lives on the hall roster [E-255 (PIP-30)]. **Stated limit:** where a role is one person this is *pseudonymous*, not anonymous [E-259 (EIR-33)].
- **Time is coarse:** ISO season-week only; no timestamp, shift or bench on any operational record.
- **Take-down:** `closed_week` and `met_h1_rule` (ticked down before the next shift started, per H1). Shown only as "withdrawals meeting the H1 rule: n of N" for the hall and quarter; never by role or station in any view.
- **Hall figure (M1/M2a hook):** `intake_tally(hall_id, intake, category_group ∈ {paper_safe, hands_on}, marks_weeks_1_4, week1_headcount)` typed in as aggregates from the unnamed tally. The view shows marks ÷ week-1 headcount, one number per intake. If `week1_headcount < MIN_GROUP_SIZE` the cell is suppressed **and no total or neighbouring figure that would allow differencing is shown**. Own hall only; no cross-hall view [E-244 (EIR-30)]. M2c and M4 are not computed in the tool.
- **Free-text columns** (`question.text`, `source_document.text`, `change.description`, `conflict_flag.excerpt`) pass the R5/PII scrubber on write; a hit is stored redacted with a count.
- **Session:** a role picker in the hall office sets a signed session cookie with `hall_id` and `role_id`; every query is scoped by the session's hall; another hall's ID returns 403. This binds requests to a role; **it does not authenticate a person**. Production would take a role claim from NPE's normal login [E-190 (PIP-20)]; only the claim, never the identity, reaches the app (ASSUMPTION, needs Pip).
- **Logs:** path, status, latency, LLM call metadata (task, model, mode, stop reason, token counts, payload hash). No identity, no IP-to-person mapping, no reader analytics. 14 days in the demo build (ASSUMPTION; production with IT, Helga and the Council [E-250 (PIP-28)]).

## Consequences

### Positive
- The schema is the privacy argument, and the snapshot test keeps it that way.
- Nothing in the tool can feed contracts, rehiring or pay.

### Negative
- Pseudonymity by role remains; handled by written purpose and Council review, not code (TSO Risks).
- With a realistic small cohort the hall figure is suppressed; the demo shows that honestly (a cohort of 6 suppressed under the placeholder).
- `met_h1_rule` is a yes/no answered by the role; it is self-reported.

### Neutral
- Adding a column later is easy; removing a person column is not.

## Alternatives Considered
- **Store the confirmer's name.** Rejected [E-245 (EIR-31)].
- **Per-elf onboarding record.** Rejected [E-177 (EIR-23); E-125 (EIR-15)].
- **Weekly hall curve (v0.1).** Rejected: shift-to-shift and week-to-week comparisons are the Council's stated concern [E-082 (EIR-07)]; M1 is one number per intake.

## References
- `discovery/constraints-and-numbers.md` C-01, C-05..C-10; ADR-0007; TSO Appendix A
- Prior design: [S-062: gate-1-decision-proposal.md, §4.1, §4.3]
