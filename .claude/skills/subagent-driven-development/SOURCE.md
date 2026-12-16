# Source

Adapted from `skills/subagent-driven-development/SKILL.md` in
[obra/superpowers](https://github.com/obra/superpowers), commit
`8ca22dba9a94f28898bbce59f2537ff4d87c747d`, MIT License © 2025 Jesse Vincent (see `LICENSE`).

## What was changed for the harness

- **Kept:** fresh subagent per unit of work, built from files; rulings instead of stalls (as D-n
  decisions); a ledger that survives compaction (`output/log.md`); a one-time plan conflict scan;
  the dispatch brief contents and the no-pasted-history rule; the DONE / DONE_WITH_CONCERNS /
  BLOCKED status contract; never retrying unchanged; escalation to a fresh, stronger implementer;
  one fix dispatch for all findings; never pre-judging the reviewer; reporting every ruling;
  the rationalizations table.
- **Removed:** git worktrees, commits, BASE/HEAD SHAs and the review-package and workspace bash
  scripts (the harness makes no commits, and `app/` is gitignored); the per-task reviewer and
  scoped re-review seats (the harness gates with `harness/verify.py` and runs one review loop
  in step 5); the 5-round fix loop (the harness allows 2 attempts);
  `NEEDS_CONTEXT` and answering questions (subagents can't ask in an unattended run, so it
  folds into BLOCKED); TodoWrite; model selection (each agent's frontmatter fixes the model);
  waiting and polling (dispatches run in the foreground); the human partner and
  finishing-a-development-branch.
- The implementer, task-reviewer and re-review prompt templates were not copied. The harness's
  agents live in `.claude/agents/`.
