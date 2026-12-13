# Structured Grilling & Multi-Model Verification Workflow

Status: Team engineering workflow (13 Dec 2026). Used before Gate 1 freeze and before Thursday demo release.

## 1. Eight-Question Grilling Protocol (`/grill-me`)

Run this checklist against any candidate proposal or architecture change using an **independent-context reviewer** (different model family or clean session with zero access to the author's scratchpad):

1. **Simpler alternative test:** Where does a locked Word template + shared folder + paper binder tie or beat software? Keep software only where invariants fail manually.
2. **Privacy & re-identification test (`EIR-33`, `PIP-28`):** Even with zero `elf` table, where can a sole role holder, shift timestamp, printer log, or IT login still identify an individual?
3. **Floor exclusion & accessibility test (`P-08`, `SAG-36`):** Who gets left out (non-EN/DE readers, late starters, night shifts, unfamiliar returners)?
4. **Evidence & limitation fidelity (`AGENTS.md` Rules 3–5):** Does every cited finding keep its scope, limitation, and strength grade without upgrading conditions into approvals?
5. **Sprint-budget realism:** Can the confirmed team size actually build, test, and rehearse every promised invariant before the hard Wednesday 12:00 freeze?
6. **Curveball & failure-mode stress test:** What breaks first if untagged legacy files, a second hall, or an office-closed night shift hits the design?
7. **Measurement validity:** Can the proposed metric be gamed, confounded by coverage changes, or rejected by the Works Council as self-assessment?
8. **Cut test:** What 30% of prose or scope can be cut without weakening safety or demonstrability?

## 2. Independent-Context Test Authoring Protocol

1. Freeze the behavioral contract first ([`guard-spec.md`](guard-spec.md)) and schema ([`../proposals/bench-guide-schema.sql`](../proposals/bench-guide-schema.sql)).
2. Author adversarial tests (`tests/ai_failures/`) in a separate context **before** the implementation exists (or strictly blocked from reading implementation files).
3. Implement guardrails (`process/guard.py`) from the spec independently.
4. Run the blind test suite cold against the implementation, log first-run defects in [`ai-usage-log.md`](ai-usage-log.md), fix real bugs, and verify the `AF-E5` mutation harness kills every disabled control.

## 3. Deterministic Release Gate Command

```bash
python -m process.ci
```

Runs `process/check.py` (canonical IDs and links), `process/guard.py` (`AF-E1`..`AF-E4`, `AF-E6`), and `tests/ai_failures/` (including `AF-E5` mutation checks and SQLite trigger invariants). A commit is not ready unless `python -m process.ci` exits `0`.
