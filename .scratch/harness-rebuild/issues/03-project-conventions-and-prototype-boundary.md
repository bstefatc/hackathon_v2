# Project conventions split and optional prototype contract

Type: grilling
Status: open

## Question

Define the exact 3-layer boundary between the generic harness engine, `docs/project-conventions.md`, and `docs/prototype/`:

1. Which rules from `entry.prompt.md` belong in the domain-agnostic engine (`.agents/skills/entry/constitution.md`) vs `docs/project-conventions.md` (stack, run contract, NPE privacy/auth/UTC/serialized_write invariants, out-of-scope rules)?
2. Which feature-specific business rules currently duplicated in `entry.prompt.md` and `.claude/agents/reviewer.md` should be deleted because they already live in `docs/stories/`?
3. How does optional `docs/prototype/` work in three modes: fresh bootstrap (empty `app/` after `/archive`: tokens + seed + schema reference), incremental story run (only touched screens in `ux.md` and `reviewer`), and a project with no prototype at all (graceful skip in `design_tokens.py` / `verify.py`)?
4. What happens to the root `entry.prompt.md` file (delete, or keep as a short pointer to `.agents/skills/entry/constitution.md` + `docs/project-conventions.md`)?
