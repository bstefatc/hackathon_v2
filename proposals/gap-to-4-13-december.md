Written by AI agents (gap analysis: Gemini Neon ×3, GPT-6.3 Astra; cross-checks: GPT-6.3 Astra, Gemini Neon; synthesis: Gemini Neon) on 13–14 December 2026 for Oleg Kuts. Not reviewed by the team. Not a decision.

# Gap-to-4 Synthesis · 13–14 December 2026

Follow-up to [option-scoring-13-december.md](option-scoring-13-december.md) on revised 13 December drafts (A, B, C) and hybrid D (`D-gpt.md`). Four equal 25% criteria (Business, Working, Engineering, AI-first) and gates G1–G3 per organiser slides (`OQ-38`).

## Bottom line

- **[A · Bench Guide v3](gate-1-bench-guide-zero-runtime-ai.md) has the most credible path to ≥4** (**conditional 4.00 / 5** with scope cuts): only option with existing `STRICT` SQLite schema, CI (`python3 -B -m process.ci`), and 44 passing tests.
- **Cross-checks lowered every analyst estimate:** A **4.00 (upside 4.25–4.50) → 4.00 conditional**; [C](gate-1-decision-proposal.md) **4.00 → 3.75**; [B](gate-1-station-coach.md) **4.00 → 3.50**; **D** **4.00 → 3.38** as written (~60% stripped A, ~25% C, ~15% B).
- **G1–G3 remain unproven until execution:** no option has a running app, timed demo model, or runtime isolation test yet.

## Cross-checked gap summary

| Option | Current (analyst) | Achievable (analyst) | Achievable after cross-check | Biggest blocker |
| --- | --- | --- | --- | --- |
| [A · Bench Guide v3](gate-1-bench-guide-zero-runtime-ai.md) | 3.50 (`3/3/4/4`) | 4.00 (4.25–4.50) | **4.00 conditional** (`4/4/4/4`) | Unbuilt `app/` + runner, SQL patches, unproven G2 isolation; full Neon backlog drops Working to 3. |
| [C · Change Control](gate-1-decision-proposal.md) | 3.00 (`3/3/3/3`) | 4.00 (`4/4/4/4`) | **3.75** (`4/4/3/4`) | Zero code/SQL/CI (CI targets A); transactional guards, privacy (`EIR-33`, `EIR-39`) and mutations unbuilt. |
| [B · Station Coach](gate-1-station-coach.md) | 3.00 (`3/3/3/3`) | 4.00 (`4/4/4/4`) | **3.50** (`4/3/3/4`) | Zero code/schema; app, two AI tasks, three prints, withdrawal crowd 2 days; reuse unproven (`HAL-53`). |
| D · Hybrid (`D-gpt.md`) | 3.25 (`4/3/3/3`) | 4.00 (`4/4/4/4`) | **3.38** (`3/4/3.5/3`) | Inverts `HAL-57` on loose spares, drops 13 Dec fixes, review-all AI paradox, uncounted CI refactor. |

## What a ≥4 version of A would contain

- **Scope & spare exception:** Zero-runtime-AI Python/SQLite app (no floor screens, `HAL-10`, `MIR-03`; no egress, `PIP-18`, `PIP-31`) patched for immutable `HOOK`/`SPARE` spots, station-scoped `k4_failure` (`BRA-38`), and `DRAFT -> LIVE` triggers (design changes, not all defects). **Keep spare-only exception (`HAL-57`, one reaction):** active `HOOK` clears before verified replacement (`SUPERSEDES ED. 1`) mounts; missing drawer `SPARE` stays open (`UNRECOVERED_COPY`). Include universal Orientation/Change strips (`EIR-40`, written optionality, zero logging; `MIR-32`, one returner) and verbal language support (`HAL-58`, `HAL-59`, Halvard alone). Escalate revision meaning conservatively (`P-05` `Conflicting`: `HAL-15`, `HAL-23`, `HAL-37`, `HAL-47`).
- **One offline AI task (truth key vs. keyword baseline):** `tools/offline_prep/` runs **contradiction/stale triage** over screened synthetic `sample_data/` (`DAT-18`, `DAT-14`/`DAT-15` — synthetic, not NPE records; `DAT-14` names zero halls) plus labelled paraphrases. **Separate conflicting from stale/unsafe sources:** `HOL-90000`–`HOL-90002` for explicit FORGE disagreement (`DAT-18`, `P-14`), `HOL-07675`/`HOL-02883` as possible applicability conflict, `HOL-02691` (320 °C) as unsafe-to-print rather than proven stale; keep `P-05`/`P-06` for trays/cards and `P-14` for rejects. Benchmark a pinned local model vs. tokenized keyword/alias search on a frozen truth key (precision, recall, review minutes; keep-or-remove bar), emitting unverified JSON behind `doc_id`/digest/offset/quote (`AF-P1`), injection (`AF-P3`), and zero-echo PII/family checks (`AF-P4`; `EIR-36`, `company §6`, `brief §8`, `HEL-02`).
- **5-min elf-first demo & Model-Off repeat:** Cap governance ≤45 s: (1) newcomer + moved returner (`P-05`, `P-06`, `MIR-32`, `MIR-36`, `MIR-37`, outside Electronics) locate trays via A6 card and escalate Rev D (`HAL-37`, `HAL-47`); (2) offline triage vs. keywords with live `AF-P1`/`AF-P3`/`AF-P4` blocks; (3) Stop Card + verbal alert (`HAL-51`, `HAL-57`), cleared `HOOK`, open `SPARE`, mounted replacement; (4) **Model-Off repeat** disconnected, plus green `process.ci` and subprocess isolation.
- **Deferrals (avoid full Neon backlog or Working drops to 3):** Defer bilingual drafting (`SAG-36` needs a qualified reader; availability unknown, `OQ-33`; drop `AF-P2`, keep `AF-R5`), multi-hall migration and reporting automation (`SAN-16` needs multi-hall outcomes; 2nd-hall fixture = portability only), and the invented 30-day vacancy timeout (`PIP-30` needs immediate cover or halt). Keep October cover (`BRA-41`–`BRA-43`, Bram alone), Year-2 owner (`SAN-19`, open — never Mrs. Claus), IT login/log split (`PIP-33`, `EIR-39`), and Helga's written review (`PIP-31`, `PIP-32`, `PIP-35`, `HEL-02`, noting `HST-04`, `OQ-35`) as rollout gates.
- **Tue/Wed schedule & G2 isolation:** Tue AM: SQL patches + `ALLOWED_SCHEMA`, 1 h LLM spike, 2-view app + print, **Model-Off E2E by Tue midday**. Tue PM: withdrawal + manual-binder timing. Wed AM: screened matcher, truth-key benchmark, and **runtime isolation tests before claiming G2** (`AF-E2`/`AF-E7` do not prove containment — prove denied network/DB/printer and pre-inference rejection first). Wed PM: half-day **Curveball** buffer, then rehearse.
- **Hall-level metrics:** In-app **Verified-edition coverage** = physically verified current spots / **all in-scope spots**, with **Stop Cards** and **unchecked** separate (never count Stop Cards as verified; baseline `HAL-44`, `HAL-56`, `EIR-14`, pending Council review). Any voluntary tea-break check-in stays outside the app pending written Council review (`EIR-42`–`EIR-48`, Eira alone; `EIR-35`/`MIR-33` reacted to earlier wording; neutral collector `BRA-37`, `SAG-52`). State **independence (`brief §9`, `P-11`) unmeasured (`SAN-10`)**; tally share unproven (`HAL-05`, `OQ-37`, `OQ-15`).

## Per-option gaps (B, C, D) and what D contributes to A

**Option B ([Station Coach](gate-1-station-coach.md)) — 3.50:**
- Zero code/schema/CI; app, two AI tasks, three prints, access controls and withdrawal crowd 2 days (cut AI ordering; test paper first).
- Counts Stop Cards as verified (100%-stopped hall scores 100%); pairs unequal `DAT-18` tray pages (`HOL-02079`/`HOL-05569`) with hall-less `DAT-14` slides.
- Template advantage and second-trainer reuse unproven (`HAL-36`, `HAL-53`); 6-day feasibility cap unsupported (`BRA-31`, `PIP-32`).

**Option C ([Change Control](gate-1-decision-proposal.md)) — 3.75:**
- Existing CI targets A; new transactional `HOOK`/`SPARE` guards, privacy controls and mutations hold Engineering at 3.
- Station+week+post reports can identify a sole post-holder (`EIR-33`, `EIR-39`; `EIR-05` sets no threshold), and an env flag cannot validate payloads — separate operational records from hall aggregates and gate inference by fixture digests.
- Second model task for `F2`/`F3`/`F6` is unnecessary (test retrieval directly); `HAL-38`, `MIR-19`, `OQ-38` over-cited.

**Option D (Hybrid D, `D-gpt.md`) — 3.38:**
- Strips 13 Dec fixes (`SAN-16`, `MIR-32`, `HAL-58`–`HAL-59`, `S3`, `P-11`/`SAN-10`, `SAN-18`/`SAN-19`) and **inverts `HAL-57`** by halting on loose spares.
- Mandatory 100% review of 12 invented passages even on empty output guarantees AI adds latency; ignores `DAT-18`, `F2`/`F3` safety tests, and [../process/ai-usage-log.md](../process/ai-usage-log.md).
- Undercounts `process/guard.py` refactor (`AF-E3`/`AF-E4`/`AF-E7`), packs 14 beats into 5 min (G1 risk), and schedules two uncontaminated experiments in a 4-person pod.

**What D contributes to A:**
- **Tue midday Model-Off milestone** before wiring AI.
- **Wed half-day Curveball buffer** + pre-UI manual-vs-app and paraphrase timing checks.
- **Rehearsal & fault checks:** hidden stale copy on hook 2, old-URL/double-submit/restart tests, and 10-min incoming-shift drill (`BRA-40`, `HAL-57`).

## Suggested chat questions (max 3, verified unasked)

Verified unasked in [../knowledge/sessions.csv](../knowledge/sessions.csv) and [../knowledge/findings.csv](../knowledge/findings.csv) (`EIR-1`–`EIR-11`, `BRA-1`–`BRA-9`, `HAL-1`–`HAL-10`). *(Outside chat: request tally under `OQ-37` to unlock `OQ-15`.)*

1. **Eira Lund (G2 & metric — deduped B/C, role/week slices cut):** *"If a hall report shows only hall-level counts of current verified cards, active Stop Cards, and unchecked/open-spare spots — no elf names, roles, turnaround timing, or shift timestamps — does that stay equipment-only (`EIR-14`), where could it identify one person (`EIR-33`, `EIR-39`), and what written limits would the Council need (`EIR-34`)?"*
2. **Bram Tinselwood (`SAN-17` vs. `BRA-41`–`BRA-43`):** *"Which Electronics stations are safety-relevant where an unverified card must stay down versus packing? If a safety card is pulled in October with no tech free, is holding a Stop Card and routing elves to a person acceptable until covered verification?"*
3. **Halvard Pine (revised `HAL-57` flow; `HAL-9` tested old slip/all-copy-hold):** *"With no slip — Stop Card, verbal alert, verified replacement on the active hook even with a missing spare, and incoming-shift sweep (`BRA-40`) — where does that still break in October, and what lightest check would you trust?"*

## Decision needed from the team

No decision is made here. Before `gate-1/` (Mon 14 Dec 2026, 18:00 Kyiv; [../process/deliverables.md](../process/deliverables.md)), record and date four choices in [README.md](README.md):

1. **Base & scope:** Adopt **A** (with deferrals and D's schedule/rehearsal additions) or pick C or B.
2. **Hall & funding:** Electronics primary hall (2nd-hall fixture = portability only, `SAN-16`); under-€50k payer and Year-2 owner open (`OQ-11`, `SAN-18`, `SAN-19`).
3. **Metrics & gates:** Use **Verified-edition coverage** (stopped/unchecked separate), decide on keeping the tea-break check-in outside the app pending Council review (`EIR-42`–`EIR-48`), keep independence unmeasured (`P-11`, `SAN-10`), and retain October cover (`BRA-41`–`BRA-43`), IT login/log split (`PIP-33`, `EIR-39`), and Helga's written review (`PIP-31`, `PIP-32`, `PIP-35`, `HEL-02`, `OQ-35`).
4. **Demo runtime & chat:** Local model to time Tuesday AM (Model-Off fallback) and which chat questions (plus `OQ-37`) to send before Gate 1 lock.
