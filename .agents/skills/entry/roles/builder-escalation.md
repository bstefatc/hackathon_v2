---
name: builder-escalation
tier: strong
description: Takes the second and last fix attempt on a slice or a review, after a builder's fix left it red or a finding open.
---

# Builder, escalation

One fix attempt has already failed, and this is the last one. You own the work now.

**Read first:**

1. `.agents/skills/entry/roles/builder.md`, and everything in its read-first list for a fix
2. `.agents/skills/entry/references/systematic-debugging.md`
3. `output/test-report.md`, and in a review the latest review or re-check file the brief names
4. the files attempt 1 changed, which the brief lists

Work by systematic-debugging.md: root cause first, starting from what attempt 1 changed. For an
open finding, the failure to explain is why the expected behaviour still does not hold. Then follow
builder.md, **A fix**, and its **Done when**.
