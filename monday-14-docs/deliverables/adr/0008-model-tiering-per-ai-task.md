---
artifact: adr
version: "2.0"
created: 2026-12-12
updated: 2026-12-12
status: proposed
---

# ADR-0008: Which Claude model for which AI task (product runtime)

## Status

**Proposed (v0.2, 2026-12-12).** Supersedes v0.1 in these points (critique F-12, F-23, F-30, F-39):
- T2 (Haiku-tier PII second screen) removed (ADR-0007). T6 translation removed (out of scope).
- T3 is **extractive sentence selection**, not free drafting (ADR-0002).
- Call settings corrected for the 5.5 models: no sampling parameters; never `thinking: {type: "disabled"}` on Sonnet 5.5; explicit effort; generous `max_tokens`; `stop_reason` checked.
- T1 runs as **one cached batch call**, not per list load; it is Should, advisory only.
- Price source cited.

**Date:** 2026-12-12
**Deciders:** Pod tech lead (PENDING).

## Context

| Task | Difficulty | Volume (one hall, ASSUMPTION) | Scope |
|---|---|---|---|
| T3 Select and order veteran sentences per question, propose class | Medium | One per question, rerun on new capture | **Must** |
| T1 Pre-classify the question list (advisory badge) | Low | One batch of ~25 questions [E-003 (HAL-03)], cached by text hash + template version | Should |
| T4 Semantic conflict check vs Hollow/slide text | Medium–high | One per draft | Should |
| T5 Semantic change-impact preview (additive to the floor) | Medium–high | One per change | Should |

Model facts (bundled `claude-api` skill model catalog, cached 2026-11-03, read 2026-12-12; FACT as documentation, not measured by us):
- Prices per million tokens in/out: `claude-haiku-5-5` $0.10 / $0.50 (prompts up to 100K tokens); `claude-sonnet-5-5` $2 / $10; `claude-opus-5-5` $4 / $20.
- Non-default `temperature` / `top_p` / `top_k` return HTTP 400 on Sonnet 5.5 and Haiku 5.5: outputs cannot be pinned by sampling.
- Sonnet 5.5: `thinking: {type: "disabled"}` returns 400; thinking-off is `{type: "between_tools"}` at effort `high` or below. Default effort `high`.
- Haiku 5.5: adaptive thinking on by default; default effort `medium`; thinking tokens count against `max_tokens`.
- Both can stop with `stop_reason: "refusal"`.

## Decision

| Task | Model | Settings |
|---|---|---|
| T3 | `claude-sonnet-5-5` | Structured output (`output_config.format`, JSON schema); adaptive thinking; effort `medium` (tune on the dev set only); `max_tokens` 4,000; prompt caching on the stable system prompt and hall glossary |
| T1, (T4/T5 if built: Sonnet) | `claude-haiku-5-5` for T1 | Structured output; effort `low`; `max_tokens` ≥ 1,500; one batch call for the list; cached in the DB |
| Offline only: red-team fixture drafts, eval critique, Opus-tier spot checks | `claude-opus-5-5` | Never in the request path; outputs reviewed by a human before entering the repo |

- Model IDs are configuration (`LLM_MODEL_DRAFT`, `LLM_MODEL_CLASSIFY`).
- The gateway treats `stop_reason ∈ {max_tokens, refusal}` as a failed call (logged by reason) and degrades the step (ADR-0006). We do not enable server-side refusal fallbacks in the demo: a refusal is shown as a degradation, which is honest and tested.
- Latency and token figures are **measured in the Sunday spike**; until then every timing in the TSO is an ASSUMPTION.

## Consequences

### Positive
- One quality-relevant model call in the Must scope (T3); its errors are bounded by ADR-0002 (printed text is the veteran's) and ADR-0003 (validator decides).
- **AI INTERPRETATION, back-of-envelope:** ~60 questions × a few runs × ~3k tokens in / ~0.5k out per season and hall → single-digit US dollars at Sonnet-tier prices. Our arithmetic on an assumed volume, not a measurement; people's hours, not API cost, drive the €50,000 line.

### Negative
- Unpinnable sampling means live runs can differ from rehearsal; replay cassettes and the disclosure protocol (ADR-0006) cover the demo.
- Adaptive thinking adds latency we have not measured.

### Model Choice

| Consequence | This decision |
|---|---|
| Build, buy, or prompt | Prompt general vendor models through one gateway; no training (ADR-0002) |
| Coupled to it | Prompt templates, JSON schemas, cassettes, eval thresholds, timeouts (20 s T3, 8 s T1; ASSUMPTION) |
| Operating cost accepted | As estimated above |
| Reversal cost | New model ID → rerun the held-out eval and re-record cassettes (about half a day, ASSUMPTION) |
| What would reopen this | Held-out first run: sentence-selection accuracy unacceptable to the QA owner; refusal rate > 5% on fixtures; Helga's review excluding the provider; a price change ×3 |

## Alternatives Considered
- **Sonnet-tier for everything.** Acceptable fallback if T1 is built and Haiku underperforms.
- **Opus-tier for T3.** Higher cost and latency for a short, extractive output; reconsider only if the held-out run fails.

## References
- `docs/ai-usage-log.md` (delivery model-tier policy); ADR-0002, ADR-0003, ADR-0006
