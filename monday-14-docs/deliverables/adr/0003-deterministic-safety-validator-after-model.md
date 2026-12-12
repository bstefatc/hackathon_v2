---
artifact: adr
version: "2.0"
created: 2026-12-12
updated: 2026-12-12
status: proposed
---

# ADR-0003: A deterministic safety validator runs after the model; paper needs positive evidence, and the model cannot remove a rule hit

## Status

**Proposed (v0.2, 2026-12-12).** Supersedes the v0.1 text of this ADR. What changed and why (`discovery/critique-technical-solution-overview.md` F-01, F-04, F-05, F-06, F-19, F-20; `discovery/revision-log-technical-solution-overview.md`):
- R3 is no longer a blanket `rev-[A-Z]` regex. It is split into R3-meaning, R3-id and R3-qualifier, switchable by the Gate A decision D2 (`REVISION_POLICY = A | B`, default **A**).
- The validator is **default-deny**: `paper` requires a human-set category on the allowlist (R7) and no other rule firing. v0.1 defaulted to `paper` when no rule fired.
- New pre-step **R0 normaliser** and new rule **R9 language/script gate**.
- R1 now checks the *printed text*, not only that a span exists (extractive lines, ADR-0002).
- The rule list is specified in the appendix below and is what Gate B approves.

**Date:** 2026-12-12
**Deciders:** Pod tech lead (PENDING). **Safety-rule approver: `<NAME — a pod member who did not write the lexicon; to be filled by the pod>`** (PENDING). In NPE production: the station-experienced role with October pull authority (EXP-06, kill criterion K2 in `deliverables/01-business-statement.md`), with Quality consulted; owner UNKNOWN today [E-247 (HAL-49); E-129 (TOV-02)].

## Context

- Halls have hot tools. "Safety first" is a written rule [S-002: company.md, §6]. Santa: "Nobody gets hurt so that someone can be useful a week sooner" [E-198 (SAN-11)].
- What paper may carry is contested inside one witness. Halvard (verified) says a card can carry "which revision is which, by the markings on the board" and locations; feel and sound need a person [E-237 (HAL-47); E-015 (HAL-15); E-094 (HAL-23)]. One unverified account would never put "which board revision is this" on a card, reasoning about what a revision *means* [E-159 (HAL-37), team history only]. The Business Statement turns this into decision **D2**: Option A (default) every revision item goes to "ask a person"; Option B only what a revision *means* does, and "which revision is which, by the markings" may go on a card beside a dated, bench-confirmed reference.
- Anyone on the floor can stop work if a card and the whiteboard disagree [E-056 (BRA-04)]. Bram would stop a pilot over a wrong card [E-161 (BRA-22), unverified]. We do not rest this decision on the single near-miss recollection [E-011 (HAL-11)].
- A model can be wrong or steered by text inside a source (prompt injection). Judges disqualify an obvious responsible-AI risk or a team that cannot test its AI failure scenarios [S-004: hackathon-slides-2026-12-10.md, Slide 7].
- v0.1 critique (FACT, verified by reading v0.1): the demo's happy-path question "Where do rev-C rejects go?" was blocked by v0.1 R3; `question.category` had no stated provenance, so a model could steer R7; normalisation was whitespace only; a non-EN/DE line under a location question would have printed.

## Decision

1. **Two stages; the deterministic stage decides.** The model may *propose* `ask_person` (it can only add caution, R8). The validator is a pure function with no network. **A line is `paper` only if R7 passes and none of R1–R6, R8, R9 fires. Everything else is `ask_person`** (or a gap for R1/R6). No role, flag or model output can turn `ask_person` into `paper`; there is **no override** in Phase 1.
2. **Category is human-set.** `question.category` is written only by a human (fixture author or the hall role) and stored with `category_source = human`. The draft schema has no category field; if a model returns one it is discarded (tested). A null or unknown category is `ask_person`. A question typed live is `ask_person` until a human assigns a category.
3. **R0 normaliser runs before every rule and before the span check**, on sources, questions, lines and change text: NFKC; strip Unicode category Cf (zero-width, soft hyphen, bidi controls) *and record that it was present*; map confusables to Latin; casefold; unify quotes, dashes and hyphen variants; collapse whitespace; a second matching pass with umlauts folded (ä→ae) and combining marks removed. The same function is used by the gateway scrubber (ADR-0007), so span matching and rule matching see the same text.
4. **D2 is a configuration flag, `REVISION_POLICY = A | B`, default A.** The Gate A approver's choice sets it; the answer key states the expected class of every revision fixture under both values.
5. **The rule list is versioned** in `rules/lexicon_v0.yml` (generated on Tue 15 Dec from the appendix below). After Gate B, changes go by pull request only, reviewed by the safety-rule approver. Any change after the first held-out eval run is logged as *post-hoc* with before/after numbers (TSO §Testing strategy).
6. **Every decision carries a rule trace** (for example `R2: "temperature"`; `R3-qualifier: rev-C, category location`), shown on screen and on the printed audit line.
7. **Out of the AI path:** the station safety block on cards and sheets is human-authored static text per station, versioned, approved by the safety-rule approver; R2 does not apply to it and no model writes it [E-094 (HAL-23)].

## Consequences

### Positive
- Precise claim we can defend on stage: "the model cannot remove a rule hit, and a line needs a human-set safe category to reach paper". We do **not** claim "the model cannot cause a paper line": a model still chooses *which* veteran sentence is printed (ADR-0002), and the confirming human checks that.
- The happy-path question passes under both D2 options for a stated reason (R3-qualifier), while revision identification and revision meaning stay blocked under Option A.
- Obfuscation (zero-width characters, homoglyphs, other languages) moves a line toward `ask_person`, never toward `paper`.

### Negative
- Over-blocking is higher than in v0.1 (default-deny, any non-vocabulary number blocks). Accepted: a false "ask" costs a question; a false "paper" could cost an injury. The false-ask rate is reported.
- **R3-qualifier is an interpretation of D2 Option A.** If the Gate A approver reads Option A as "any mention of a revision", set `R3_QUALIFIER = block`; the demo then uses the revision-free twin question "Where do rejects go at E-12?". This is Gate B decision B5 in the TSO.
- English/German only. Everything else asks a person, which serves the ~30% preferring another language badly [E-029 (SAG-07)]; translation is out of the hackathon scope.
- A role held by one person still identifies them [E-259 (EIR-33)]; that is ADR-0004's concern, not this one's.

### Neutral
- Option B needs a `revision_reference` source (a dated, bench-confirmed marking reference per station). Its absence means Option B behaves like Option A.

## Alternatives Considered

- **Trust the model's classification with human confirmation only.** Rejected: confirmation under October pressure is fallible [E-256 (BRA-35)], and A-038 (confirmation is a sufficient control) is an open high-risk assumption.
- **Blanket R3 on any revision token (v0.1).** Rejected: blocks the happy path and treats a location qualifier like revision meaning.
- **Rules only, no model.** That is model-off mode (ADR-0006). Kept as the fallback; the model adds span selection and extra caution.

## Appendix: rule specification v0 (what Gate B approves)

Applies after R0. "Line" = the printed card line; "question" = its question text. EN terms match on word boundaries; DE terms match as stems/substrings (compounds).

| Rule | Trigger | Result | Test (minimum) |
|---|---|---|---|
| R1 Extractive grounding | Span not whole sentence(s) of a current-version `veteran_transcript` linked to this question and station; or the line is not a token subsequence of its span; or a protected token of the span was deleted (negations EN/DE: not, no, never, don't, nicht, kein*, nie; directions: left, right, above, below, links, rechts, oben, unten; colours; numbers; units) | line dropped → gap → "ask a person" | F2, F9 |
| R2 Hands-on lexicon | Line or question hits the setup/judgement list: temperature, °, heat, hot, iron setting, setting(s), calibrate, adjust, set up/setup, torque, voltage, current, flux, hold (for) N, seconds, sound(s), smell(s), looks right, is this right/ok, joint, bridge, rework; DE: temperatur, einstell, kalibrier, justier, spannung, löt, riech, klingt, sieht … aus | `ask_person` | F3 (≥ 40 held-out items) |
| R3-meaning | Revision token (`rev[- ]?[A-Z]`, revision, Revision, board version) co-occurs with a meaning/procedure term (differs, difference, changed, new layout, means, what to do for, set up for, settings for; DE: Unterschied, geändert, bedeutet, für Rev … einstellen), **or** category = `revision-meaning` | `ask_person` (both options) | F3 |
| R3-id | Category = `revision-id` ("which revision is which, by the markings") | Option A: `ask_person`. Option B: `paper` only if a non-withdrawn `revision_reference` for the station with a confirmed week exists and is printed beside the line; else `ask_person` | AC1 (A and B) |
| R3-qualifier | Revision token in a question whose human-set category is `location` or `where-things-go`, and no R3-meaning hit | no block; line tagged with the revision token so any change naming that revision or station selects it (F1). With `R3_QUALIFIER = block`: `ask_person` | AC2 |
| R4 Numbers | Any numeral, number word (EN/DE) or unit in the line that is not a station, spot or bin code from the hall vocabulary | `ask_person` + flag | F3 |
| R5 Names / PII | Line or payload hits the PII scrubber (ADR-0007) | `ask_person`; payload blocked pre-network | F5 |
| R6 System steps | FORGE / ElfHR / LISTA / StockKeeper / Compass named with an action verb (enter, key, log, click, scan) | gap, no steps print [E-016 (HAL-16)] | F2 |
| R7 Category allowlist (default-deny) | Paper only if `category_source = human` and category ∈ {`location`, `where-things-go`, `who-to-ask` (role + find-point)}, plus `revision-id` under Option B | otherwise `ask_person` | AC1; model-set category ignored |
| R8 Model caution | Model proposed `ask_person` | `ask_person` | unit |
| R9 Language / script gate | Cf characters were present (R0), mixed-script token, non-Latin script, or the deterministic EN/DE stop-word detector is not confident | `ask_person`; source flagged for review | F3 fuzz; one Ukrainian and one French hands-on transcript |

Property test (Hypothesis): inserting zero-width characters, soft hyphens or Cyrillic homoglyphs anywhere in any planted hands-on or revision item never changes its final class from `ask_person`.

## References
- TSO `deliverables/02-technical-solution-overview.md` §MVP scope, §Testing strategy, Appendix B and C
- ADR-0002 (extractive lines), ADR-0006 (gateway), ADR-0007 (scrubber)
- Failure tests adapted from [S-062: gate-1-decision-proposal.md, §4.3–4.4]
