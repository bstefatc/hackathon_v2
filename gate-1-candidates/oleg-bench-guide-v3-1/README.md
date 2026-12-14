> **Status.** Proposed by Oleg Kuts on 14 December 2026; v3.2 drafted by AI agent (Gemini Neon) from the author's decisions in a structured Q&A session. Not reviewed by the team. Not a team decision.

# Bench Guide v3.2 · Gate 1 package (Oleg's proposal)

**The solution contains no AI. AI is how the team builds it.**

Bench Guide v3.2 is a zero-AI, hall-office local app (Python + SQLite, loopback `127.0.0.1`, local PDF printing) for one Electronics hall. It solves wrong and stale bench cards (`P-06`) by letting setup technicians author and station-verify printed revision-coded cards (`ST-07 · Rev C`) with a fail-closed Stop Card for safety stations, while treating The Hollow as a read-only optional source with deterministic labels (no AI). It aims to reduce and measure repeat interruptions (`P-05`, `P-07`) subject to tally review, reduce starting over for moved returners via a universal First-Hour Walk and hall Change strip (`P-03`), and preserve retiring technicians' know-how in a role-only revision history (`P-12`), all with zero individual-elf tracking and full Works Council and data-protection gates.

| Document | What it answers |
| --- | --- |
| [Business statement](business-statement.md) | Who needs help, the four problems with honest promise levels, the one-solution hypothesis, metrics, conditions, and Year-2 money (`brief §10`). |
| [Technical solution overview](technical-solution-overview.md) | The 6-step demo journey, hall-office architecture, schema delta, deterministic source-label rules, roles/security (G2), and AI-first delivery with G3 testing. |
| [Appendices](appendices.md) | Where each figure comes from, the open questions that block the pilot, and every cited finding with the sentence it records. Shared by both documents. |

## Before submission (humans)

Items agents cannot complete or verify before the Monday 14 December 2026, 18:00 Kyiv deadline ([deliverables.md](../../process/deliverables.md)):

- [ ] Team review and adoption decision dated in [`proposals/README.md`](../../proposals/README.md); copy locked files into `gate-1/` and update their status lines.
- [ ] Teammate sign-off on rows 2–8 of [`process/ai-usage-log.md`](../../process/ai-usage-log.md).
- [ ] Point `process/ci.py` `--proposal` to the locked `gate-1/` documents (and decide whether to remove or leave unused draft-A `tools/offline_prep/` on build day) and re-run `python3 -B -m process.ci`.
- [ ] Record the pod's company GitLab repository URL in [`process/deliverables.md`](../../process/deliverables.md).
- [ ] Confirm at least two teammates have working company VPN and GitLab push access.
- [ ] Push both finalised files to the company GitLab repository well before 18:00 Kyiv and visually verify both render in the GitLab web UI.
