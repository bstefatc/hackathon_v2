# Source

Adapted from `skills/systematic-debugging/SKILL.md` in
[obra/superpowers](https://github.com/obra/superpowers), commit
`8ca22dba9a94f28898bbce59f2537ff4d87c747d`, MIT License © 2025 Jesse Vincent (see `LICENSE`).

- **Kept:** the iron law (no fixes without root cause); the four phases (root cause, pattern,
  hypothesis, fix); reading errors completely; reproducing; finding the failing layer; tracing back
  to the source; one hypothesis and one change at a time; a failing test before the fix; the
  three-failed-fixes stop; condition-based waiting; the red flags.
- **Changed:** "check recent changes" reads attempt 1's changed files from the dispatch (the
  harness has no commits to diff); the layers are this stack's (route → dependency → domain →
  `serialized_write()` → SQLite); after three strikes the agent replies `BLOCKED` with the evidence
  instead of discussing with a human partner; a concurrency section targets NFR-001.
- **Removed:** the shell instrumentation example (it breaks the one-command Bash rule); the
  "your human partner's signals" section; the supporting technique files (`root-cause-tracing.md`,
  `defense-in-depth.md`, `condition-based-waiting.md`, `find-polluter.sh`) and the pressure tests.
