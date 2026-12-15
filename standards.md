> **Status.** Draft by AI agent (Gemini 4 Neon) for Candy Cane Crew, 14 December 2026. Not reviewed by the team. Not a team decision.

# Project Standards (`std.md`)

Machine-checked engineering, privacy, safety, and delivery standards enforced by `python -B -m process.ci`.

| ID | Version | Level | Rule | Enforcer |
| --- | --- | --- | --- | --- |
| STD-01 | 1.0 | REQUIRED | Every cited finding ID exists in `knowledge/findings.csv` and is not absorbed; every `P-nn`/`OQ-nn` has a heading; every non-historical link resolves (`AGENTS.md` Rule 9). | `process.check` |
| STD-02 | 1.0 | REQUIRED | Zero retired IDs in new documents (`AGENTS.md`). | `process.guard:AF-E1` |
| STD-03 | 1.0 | REQUIRED | Zero echo of `HAL-43` confidential material anywhere outside verbatim transcripts (`AGENTS.md` Rule 6). | `process.guard:AF-E2` |
| STD-04 | 1.0 | REQUIRED | No unbacked stakeholder approval claims (`AGENTS.md` Rule 5). | `process.guard:AF-E6` |
| STD-05 | 1.0 | REQUIRED | Positive SQLite table and column allowlist with zero `elf`, personal-name, shift, or bench-tracking columns (`company §6`, `brief §8`). | `process.guard:AF-E3` |
| STD-06 | 1.0 | REQUIRED | Zero product AI SDKs, zero outbound network calls, and loopback-only (`127.0.0.1`) server/browser execution when `option_a` is active. | `process.guard:AF-E4` + Tier 2/3 G2 isolation |
| STD-07 | 1.0 | REQUIRED | Cards and operational actions store role only (never personal names); hall reports omit role fields and suppress `< 5`, complementary, and single-tech/shift units (`EIR-05`, `EIR-33`, `EIR-49`, `EIR-50`, `EIR-51`). | Tier 2 Works Council suite |
| STD-08 | 1.0 | REQUIRED | Floor safety behaviour enforced in code: `UNCLASSIFIED`/unverified blocks Bench Card and shows Stop Card (`option_a`, `BRA-44`, `BRA-45`) or hazardous station shows interim card (`option_b`, `HAL-51`). | Tier 2 safety suite + `AF-R2` |
| STD-09 | 1.0 | REQUIRED | Every code change is reviewed by a different model (`reviewer_model != builder_model`) with read-only context isolation unless an explicit waiver is logged. | `orchestrator.schemas:evaluate_review_verdict` |
| STD-10 | 1.0 | REQUIRED | Strict unidirectional layer boundaries and zero cross-layer `_private` imports matching `contracts/layers.json` and `docs/architecture.md`. | `process.std_checks:check_layer_boundaries` |
| STD-11 | 1.0 | REQUIRED | 100% of `status: active` requirements in `contracts/requirements.json` and declared entries in `contracts/entries.json` have automated passing tests. | `process.ci` + `process.std_checks` |
| STD-12 | 1.0 | REQUIRED | Main demo journey passes 3× consecutively on a clean seeded database in under 5 minutes; docs and `run`/`reset` instructions stay true. | `process.ci --release-check` + `process.doc_truth` |
| STD-13 | 1.0 | RECOMMENDED | Visual PNG render check of generated PDF outputs for gloved arm's-length legibility (`HAL-23`). | `evidence/latest/sample-pdfs/` + human sign-off |
| STD-14 | 1.0 | OPTIONAL | Manual 10-minute cross-vendor RC diff audit before Thursday tagging, logged in `evidence/human-signoff.yaml`. | Human Phase 8 checklist |
