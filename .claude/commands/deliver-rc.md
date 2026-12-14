Prepare a verified local Release Candidate (never pushes to remote):

1. Verify `evidence/human-signoff.yaml` has zero `PENDING_HUMAN_SIGNOFF` entries.
2. Execute `python -B -m orchestrator step rc`.
3. Present `evidence/latest/RELEASE_INSTRUCTIONS.md` for the human to review, merge, and push over VPN.
