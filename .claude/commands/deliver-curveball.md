Run a scoped Curveball delta rebuild after human contract edits are committed:

1. Confirm the contract edits in `contracts/` or `standards.md` are committed.
2. Execute `python -B -m orchestrator run --curveball --base-run <PREV_RUN_ID>`.
3. Present the impacted work units, preserved green units, and full Tier 1–3 CI results to the human.
