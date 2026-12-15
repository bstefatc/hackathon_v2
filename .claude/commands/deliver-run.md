Run or resume the single-provider delivery pipeline via the deterministic Python orchestrator:

1. Execute `python -B -m orchestrator run --model-profile tiered --max-workers 2`.
2. Monitor progress via `python -B -m orchestrator status`.
3. Never commit to `main`, never tag before human sign-off, and never push to any remote.
