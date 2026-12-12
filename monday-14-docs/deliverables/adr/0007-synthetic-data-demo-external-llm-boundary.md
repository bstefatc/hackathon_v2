---
artifact: adr
version: "2.0"
created: 2026-12-12
updated: 2026-12-12
status: proposed
---

# ADR-0007: Synthetic data only in the demo; external-LLM use for NPE production gated on the DPO's written review

## Status

**Proposed (v0.2, 2026-12-12).** Supersedes v0.1 in these points (critique F-08, F-12, F-13):
- The Haiku-tier "second screen" is **removed**: by design it sent text that might contain personal data to the provider.
- The scrubber is tested with **held-out names that are not in its dictionary**, a Cyrillic-script name and a name with a diacritic (v0.1's test used a name already in the dictionary).
- A **fail-closed payload gate**: a capitalised token that is not in the hall vocabulary (stations, parts, roles, systems) blocks the call.
- The free-text columns are scrubbed on write (ADR-0004).
- LLM access for the hackathon is stated as UNKNOWN.

**Date:** 2026-12-12
**Deciders:** Pod tech lead (PENDING).

## Context

- **Rule (FACT):** any new use of family data, including sending it to an external service, needs Helga Vinter's written approval; data stays in the North Pole data centre unless she approves otherwise [S-002: company.md, §6].
- **Contradictory positions:** Helga says the Charter covers family data and employee records sit with Elf People and the Works Council [E-133 (HEL-01)]; on the team's description her approval is not triggered, but she wants to see anything that leaves: content, examples, provider, retention [E-175 (HEL-02), unverified]. Pip says wiki pages "aren't family data as far as I know" but would check [E-214 (PIP-24)]; he cannot promise Hollow pages contain nothing sensitive [E-173 (PIP-17), unverified].
- ElfHR records, exit survey and incident log are employee personal data [S-001: brief.md, §8].
- The organisers' synthetic datasets have not arrived [E-093 (HST-02)].
- No organiser document mentions an API key or model provisioning for pods (critique F-08; FACT by grep of `inputs/raw/organisers/`).

## Decision

1. **Demo and CI use synthetic fixtures only**, written by the pod (AI-generated, human-reviewed), each file marked `synthetic: true`; the gateway refuses anything else. ElfHR extracts, exit survey and incident log are never loaded.
2. **Pre-network scrubber on every payload**, after the R0 normaliser: `elf_key` patterns, e-mail, phone, a name dictionary, family terms EN/DE (child, household, Behaviour Standing, Nice List, wish, Kind, Familie …), and the fail-closed rule for capitalised non-vocabulary tokens. A hit **blocks** the call; the step degrades to off; the log holds a count, not the content (F5).
3. **Provider settings (demo):** Anthropic API. Key in an environment variable only; `.env.example` committed without a value; secret scan over code and cassettes. **Key, model access (`claude-sonnet-5-5`, `claude-haiku-5-5`), rate and spend limits, and egress from the demo network: `UNKNOWN — needs the organisers' pod channel today`.** Organisation retention terms: `UNKNOWN — needs the account settings`.
4. **NPE production boundary.** No real NPE text leaves the data centre until Helga has reviewed, in writing, payload samples, provider and retention. Until then production runs with the gateway `off`. **Stated consequence:** real veteran transcripts naturally contain names, so the fail-closed gate would block many calls; production would be largely model-off unless a data-centre model exists (none does [E-174 (PIP-18), unverified]). We claim no approval.

## Consequences

### Positive
- No privacy risk a judge could call "obvious" [S-004: hackathon-slides-2026-12-10.md, Slide 7].
- The payload samples Helga asked for come straight from the gateway's hashes and a redacted example set.

### Negative
- Over-blocking from the fail-closed gate (for example a capitalised part name missing from the vocabulary). Visible, and fixed by adding the term to the vocabulary file by PR.
- Self-written fixtures can flatter the model; mitigated by the held-out protocol (TSO §Testing strategy).

## Alternatives Considered
- **Real Hollow pages with a live model.** Rejected for now: not received, and sensitivity unconfirmed [E-173 (PIP-17), unverified].
- **Self-hosted open-weights model for the demo.** Rejected: infrastructure risk in two days, and no NPE host exists.
- **Model-based PII screen (v0.1 T2).** Rejected: egress to detect egress. A local classifier could replace it later.

## References
- `discovery/constraints-and-numbers.md` C-27..C-32; ADR-0004, ADR-0006, ADR-0008
- [S-062: gate-1-decision-proposal.md, §4.2 "Demo vs. NPE production boundary"]
