@AGENTS.md

## Delivery Setup Precedence
- Team product decisions live in `decisions.md` (when finalized).
- Machine-checked engineering, privacy, safety, and layer standards live in `standards.md` and `contracts/*.json`.
- Full single-provider Claude Code L3–L4 delivery architecture is documented in `orchestration-setup.md`.
- Do **not** invoke legacy `.claude/skills/bmad-*` skills, write to `_bmad-output/`, or run `git show 09446be:` during automated build runs.
- Never commit to `main`, never tag before human sign-off, and never push to the pod's GitLab from an agent session.
