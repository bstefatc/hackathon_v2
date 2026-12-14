> **Status.** Proposed by Oleg Kuts on 14 December 2026, revised 14 Dec 2026 by AI agent (Gemini Neon): product AI removed at the author's request. Not reviewed by the team. Not a team decision.

# Bench Guide v3.1 · Gate 1 package (Oleg's proposal)

**The solution contains no AI (not on the floor and not in the office). AI is how the team builds, tests and reviews it.**

| Document | What it answers |
| --- | --- |
| [Business statement](business-statement.md) | Who has the problem, why it matters, the hypothesis, how success is measured (brief §10). |
| [Technical solution overview](technical-solution-overview.md) | What will be built, the architecture, and how the team uses AI to deliver it. |

## Before submission (humans)

Items agents cannot complete or verify before the Monday 14 December 2026, 18:00 Kyiv deadline ([deliverables.md](../../process/deliverables.md)):

- [ ] Team review and adoption decision dated in [`proposals/README.md`](../../proposals/README.md); copy locked files into `gate-1/` and update their status lines.
- [ ] Teammate sign-off on rows 2–8 of [`process/ai-usage-log.md`](../../process/ai-usage-log.md).
- [ ] Point `process/ci.py` `--proposal` to the locked `gate-1/` documents (and decide whether to remove or leave unused draft-A `tools/offline_prep/` on build day) and re-run `python3 -B -m process.ci`.
- [ ] Record the pod's company GitLab repository URL in [`process/deliverables.md`](../../process/deliverables.md).
- [ ] Confirm at least two teammates have working company VPN and GitLab push access.
- [ ] Push both finalised files to the company GitLab repository well before 18:00 Kyiv and visually verify both render in the GitLab web UI.
