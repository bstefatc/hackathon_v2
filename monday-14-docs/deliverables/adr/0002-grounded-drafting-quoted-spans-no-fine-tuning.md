---
artifact: adr
version: "2.0"
created: 2026-12-12
updated: 2026-12-12
status: proposed
---

# ADR-0002: Extractive card lines from the veteran's own sentences; retrieval, not fine-tuning

## Status

**Proposed (v0.2, 2026-12-12).** Supersedes v0.1 ("grounded drafting from quoted spans"). What changed and why (critique F-02, F-21, F-32):
- **The printed line is the veteran's sentence**, not model prose. The model selects and orders whole sentences; it no longer writes the card text. v0.1 only proved that *a* quoted span existed; the printed words were free model output (a direction flip or a dropped "not" would pass).
- The role may **shorten by deleting tokens only**; negations, directions, colours, numbers and units cannot be deleted (ADR-0003 R1). Rewording means re-capturing the answer with the veteran.
- Paraphrase ("plain wording") is a Could item behind a deterministic containment gate, off by default.
- FTS5 dropped: retrieval is SQL joins plus Python keyword match.

**Date:** 2026-12-12
**Deciders:** Pod tech lead (PENDING); architect agent (draft).

## Context

- Bench Answers turns a veteran's spoken answer into an exact-spot card. The danger is a plausible step nobody said: nobody could say who keys a FORGE reject or where [E-016 (HAL-16)].
- **FACT:** an out-of-date card "looks exactly like one that's right" [E-010 (HAL-10)]. **AI INTERPRETATION:** a fluent but unfaithful card is the worst failure, because nobody can tell it is wrong by reading it.
- H1 in `deliverables/01-business-statement.md` requires cards to be "withdrawn by the end of the shift in which a change is reported". Knowledge in model weights cannot be withdrawn line by line.
- **FACT (unverified row):** nothing in the North Pole data centre is set up to run a language model [E-174 (PIP-18), team history only].
- The corpus per hall is small: answers to ~25 recurring questions [E-003 (HAL-03)] plus a few Hollow pages and slides.

## Decision

1. **No fine-tuning or training.** Every AI step prompts a general model with retrieved source text (ADR-0008).
2. **Sources are versioned records.** `source_document.kind ∈ {veteran_transcript, hollow_page, slide, revision_notice, revision_reference}`. Retrieval = SQL over documents linked to the question's station and spot, plus keyword match on station, spot and part names. No vector database.
3. **Extractive drafting (T3).** The model returns JSON (Pydantic schema): an ordered list of `{source_doc_id, sentence_ids[], proposed_class, reason}`. Sentence IDs come from a deterministic sentence splitter run on the normalised transcript (ADR-0003 R0). The **card line text is the concatenation of those sentences**, rendered from the stored source, never from model output. Any `text` field the model returns is ignored.
4. **Deterministic checks (ADR-0003 R1):** sentences exist, belong to a current-version veteran transcript linked to *this* question and station; the line is a token subsequence of the span; protected tokens were not deleted. A failure drops the line and opens a **gap**; the card prints "Ask the duty setup lead — Electronics desk whiteboard".
5. **Veteran first.** Only veteran transcripts can ground a printed line. Hollow pages and slides only raise **conflict flags** (keyword floor in the Must scope; semantic T4 is Should).
6. **Human confirmation.** Nothing prints until the confirming role has seen each line beside its highlighted source sentence and any conflict flags.
7. **Model-off (verbatim mode)** is the same thing done by hand: the role clicks sentences of the transcript. The same R1 checks run.
8. **Could: paraphrase mode** (`PARAPHRASE = off` by default). If switched on, a model-written line prints only if every content token of the line (after R0) occurs in its span, and the sets of negation, direction, colour, number and unit tokens are equal; otherwise the span prints instead.

## Consequences

### Positive
- The unfaithful-paraphrase failure class is removed by construction for the default path; failure test **F9** proves it with planted model responses (direction flip, dropped negation, colour swap, entity swap, a span cut that drops "never").
- "Printed lines are the veteran's words" becomes a gating metric checked independently from the rendered PDF text (TSO §Testing strategy).
- Withdrawal is a database update; a withdrawn source stops grounding new lines at once.

### Negative
- Cards read like speech ("you put them in the red tray, left of the station"). Accepted for the hackathon; the gloved read test [A-027] will show whether it matters.
- Model value is narrower: choosing, ordering and classifying sentences, not wording. **AI INTERPRETATION:** that is the right trade for a safety-relevant card.
- A whole sentence can still be the wrong sentence for the question. The human confirmation and the eval's held-out key ("expected sentence IDs") cover this; it is not a deterministic guarantee.
- Spans pin a `source_document.version`; editing a transcript invalidates its lines.

### Neutral
- Translation is out of the hackathon scope (was a could-have in v0.1).

## Alternatives Considered

- **Free paraphrase with a quoted span (v0.1).** Rejected as default: the span check does not prove the printed words.
- **Fine-tuning / LoRA.** Rejected: facts cannot be withdrawn one at a time, no GPU estate [E-174 (PIP-18), unverified], tiny data.
- **Chatbot answering elves directly.** Rejected: no screens at benches, phones in lockers in Electronics, no floor terminal or phone in Wrapping [E-010 (HAL-10); E-046 (MIR-03)].
- **Vector retrieval.** Not needed at tens of documents per hall; revisit above a few hundred.

## References
- ADR-0003 (R0, R1), ADR-0006 (gateway, verbatim mode), ADR-0008 (models)
- `deliverables/c4/03-component-ai-pipeline.md`
- Prior design: [S-062: gate-1-decision-proposal.md, §4.2]
