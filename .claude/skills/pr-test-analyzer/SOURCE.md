# Source

Adapted from `plugins/pr-review-toolkit/agents/pr-test-analyzer.md` in
[anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official), commit
`ce721c1f1d5da2c281588818e072ae01a05d2e73`, Apache License 2.0 (see `LICENSE`).

This file was modified (Apache-2.0 §4(b)); it was an agent definition and is repackaged as a skill:

- **Kept:** behavioural rather than line coverage; the gap list (untested error paths, boundary
  conditions, business-logic branches, negative validation, concurrency); test-quality checks
  (behaviour over implementation, would it catch a regression); being specific about what each
  missing test must verify; not flagging trivial code; checking that another test doesn't already
  cover it.
- **Changed:** the review covers the whole of `app/` against `output/spec/`, not a PR diff; the
  1–10 criticality rating is replaced by the harness's High / Medium / Low severity with a basis;
  the "would it still pass with the rule removed" test and the concrete harness checks (error codes,
  2^53−1, UTC month, admin routes, concurrency above the pool size, NFR-004 re-reads) were added.
- **Removed:** the agent frontmatter (model, color), the "when to invoke" PR scenarios, the
  CLAUDE.md reference, the free-form output format (the reviewer's review file format applies),
  and suggesting test code.
