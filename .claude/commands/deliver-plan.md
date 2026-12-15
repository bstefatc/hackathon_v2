Run Phase 0 preflight and Phase 1 planning through the deterministic orchestrator (L3 human-gated driver):

1. Execute `python -B -m orchestrator step preflight` and inspect any errors.
2. If preflight passes, execute `python -B -m orchestrator step plan`.
3. Present the validated work plan (`work-plan.json`), active `REQ-*` coverage, and value ordering to the human for approval before launching Phase 2.
