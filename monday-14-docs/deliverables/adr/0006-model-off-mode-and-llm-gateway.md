---
artifact: adr
version: "2.0"
created: 2026-12-12
updated: 2026-12-12
status: proposed
---

# ADR-0006: Model-off mode as a first-class path, and one LLM gateway with live / recorded / off modes

## Status

**Proposed (v0.2, 2026-12-12).** Supersedes v0.1 in these points (critique F-07, F-11, F-12, F-23, F-30):
- **Preview vs commit.** Change-impact *preview* may call the model (advisory, additive). *Commit* of withdrawal, take-down and print never calls the gateway. v0.1 said "never" but its sequence diagram called the model during withdrawal.
- **Live failure → replay, labelled.** A failing live step uses its cassette if one exists, shown with the recording date; otherwise it degrades to off. Never silently.
- The Haiku-tier second PII screen (T2) is **removed** (it sent possibly-PII text out in order to detect PII).
- `stop_reason` (`max_tokens`, `refusal`) is an explicit failure cause.
- Cassette template-drift CI check is cut to Could.

**Date:** 2026-12-12
**Deciders:** Pod tech lead (PENDING).

## Context

- "A project cannot win if its main user journey doesn't work" [S-004: hackathon-slides-2026-12-10.md, Slide 7]. Venue network, VPN, rate limits and provider incidents are outside our control. Whether the pod has an API key, model access and an egress path from the demo network is `UNKNOWN — needs the organisers' answer` (TSO Risks).
- In NPE production an external model may never be cleared. Helga wants the exact outgoing content and provider terms first [E-175 (HEL-02), unverified; E-214 (PIP-24)]. Nothing in the data centre runs a model [E-174 (PIP-18), unverified]. The safety job (withdraw, list take-downs, print) must work with no model at all.

## Decision

1. **Single egress.** Only `llm_gateway` imports the Anthropic SDK (CI import check). Order on every call: R0 normaliser → **PII scrubber** (ADR-0007) → **allowlist** (`synthetic: true` documents of an allowed kind only) → provider call with timeout → `stop_reason` check → **schema validation** (Pydantic). Any failure is a failed call.
2. **Three modes**, visible as a header badge (LIVE / RECORDED / OFF):
   - `live`: real call; the response is also written to a **cassette** keyed by `sha256(template_version, model_id, normalised_input)`.
   - `recorded`: replays a known key; an unknown key degrades that step to `off` with a visible notice.
   - `off`: no network; each AI step has a deterministic substitute.

| Step | Model-on | Model-off substitute | Scope |
|---|---|---|---|
| T3 select card sentences | Sonnet-tier, extractive (ADR-0002) | **Verbatim mode:** the role clicks the veteran's sentences | Must |
| Classify | Validator rules only (always) | same | Must |
| Conflict check | Keyword floor (+ T4 semantic, Should) | Keyword floor: every Hollow page or slide sharing station, spot or part keywords is listed | Must (floor) |
| Change-impact **preview** | Deterministic floor (+ T5 semantic matches, Should, additive) | Deterministic floor: every card and sheet line at the changed station, plus lines tagged with a named revision token | Must (floor) |
| T1 pre-classify | Haiku-tier batch, cached, advisory badge only | Not shown | Should |
| Translation | — | — | Out |

3. **Preview / commit split.** `impact_preview(change)` may call T5 and returns a plain list of card-version IDs. `commit_withdrawal(change, selected_ids)` is pure database work plus the renderer; it takes the preview list as data. The invariant test runs commit, take-down and print with a gateway stub that raises on any call.
4. **Failure handling.** Timeout, refusal, `max_tokens`, schema violation or scrubber block degrade **that step**, with a visible notice; never the journey.
5. **Demo disclosure protocol (live vs replay).** (a) Start in LIVE with the badge visible. (b) In the first minute say which steps are live (sentence selection) and which are deterministic or replayed. (c) If a live call fails on stage, the step switches to its cassette with a red "REPLAY — recorded <date>" label, or to OFF. (d) In Q&A, offer one judge-chosen question through the live path; if it degrades, show the notice as the F7 control working. (e) Keep the `llm_call_log` view (model, mode, tokens, latency) one click away. Replay output is never presented as live.
6. **Test proof.** F-suite and E2E run in `off` (default in `make ci`). The held-out eval's **first run is live** (if a key exists) and is recorded; reruns replay the same cassettes.

## Consequences

### Positive
- The safety backbone has zero AI dependency, matching the production-clearance risk.
- Cassettes make the eval reproducible and cheap.

### Negative
- A judge-invented question has no cassette; with the network down it shows OFF. We say so up front.
- Two code paths per AI step (model and substitute); the substitute is the simpler one and is what CI tests most.

### Neutral
- The same adapter seam would let NPE swap in a data-centre-hosted model later.

## Alternatives Considered
- **SDK calls from each feature.** Rejected: scattered egress, untestable PII guarantees.
- **Mock-only demo.** Rejected: AI-first execution is 25% of judging [S-004, Slide 7].

## References
- ADR-0002, ADR-0003, ADR-0007, ADR-0008; `deliverables/c4/03-component-ai-pipeline.md`
- Prior design: [S-062: gate-1-decision-proposal.md, §4.2, §4.4 F7]
