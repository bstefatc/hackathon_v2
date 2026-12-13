# Claude Code skills

This repo includes a set of Claude Code skills, so every teammate's agent can analyse the inputs and draft documents the same way. Author: Maksym Dragomirov, 13 December 2026. Not yet reviewed by the team.

## What is installed

| Path | Holds |
| --- | --- |
| `.claude/skills/` | 42 skills. Claude Code loads them when it starts in this folder. |
| `_bmad/` | Settings and helper scripts for the BMAD skills (`bmad-*`, `bmod-*`). `_bmad/config.toml` sets the project name and the output folder. |
| `skills-lock.json` | The upstream repository and commit each skill came from. |
| `CLAUDE.md` | Makes Claude Code read [`AGENTS.md`](../AGENTS.md) at the start of every session. |

The skills come from three upstream repositories, pinned in `skills-lock.json`: `bmad-code-org/BMAD-METHOD`, `phuryn/pm-skills` and `product-on-purpose/pm-skills`. Spec Kit is not included.

The skills are generic. The rules in [`AGENTS.md`](../AGENTS.md) still apply and take precedence over anything a skill's template asks for: cite finding IDs, keep evidence in `knowledge/` and ideas in `proposals/`, keep confidences out, and run `python process/check.py` before a commit. When a skill offers to write a new register or evidence file, put the content into the existing file that holds that kind of thing instead.

## How to use them

Open Claude Code in the repo root. Ask for the task in plain words ("synthesise the interviews with the hall leads") and Claude picks the matching skill, or name it: `/summarize-interview`, `/bmad-agent-analyst`. Type `/bmad` for help choosing a BMAD skill.

The BMAD skills write their drafts to `_bmad-output/`, which is not in Git. Move what the team keeps into `knowledge/` or `proposals/` by hand.

## Which skill for which task

| You want to | Skill |
| --- | --- |
| Turn a raw transcript, thread or long document into a cited note | `bmad-ingest` |
| Summarise one interview: jobs to be done, satisfaction, actions | `summarize-interview` |
| Find themes across several interviews | `discover-interview-synthesis` |
| Map an outcome to opportunities and candidate solutions | `opportunity-solution-tree`, `define-opportunity-tree` |
| Describe a stakeholder's job in depth | `define-jtbd-canvas` |
| List and rank risky assumptions | `identify-assumptions-existing`, `identify-assumptions-new`, `prioritize-assumptions` |
| Frame the problem for the business statement | `define-problem-statement` |
| Write a testable hypothesis, then the experiment to test it | `define-hypothesis`, then `measure-experiment-design` |
| Research a market, a domain or a technology | `bmad-deep-recon`, `bmad-agent-analyst` |
| Write a one-page solution brief or a PRD | `develop-solution-brief`, `deliver-prd`, `bmad-agent-pm` |
| Write acceptance criteria | `deliver-acceptance-criteria` |
| Design the architecture or record a decision | `bmad-agent-architect`, `develop-adr` |
| Design screens or the user experience | `bmad-agent-ux-designer` |
| Stress-test an idea or a draft | `bmad-forge-idea`, `bmad-advanced-elicitation`, `bmad-party-mode`, `utility-pm-critic` |
| Review a document or a diff | `bmad-review`, `bmad-code-review` |
| Break work into tickets | `bmad-agent-po` |
| Build, test and walk through code | `bmad-agent-dev`, `bmad-build`, `bmad-qa-generate-e2e-tests`, `bmad-walkthrough` |

## Changing the skills

To update a skill, reinstall it from its upstream repository and commit the new `skills-lock.json` with it. Do not edit a file under `.claude/skills/` by hand: the next update would overwrite the change. To adapt a BMAD skill to this repo, use `bmad-customize`, which writes overrides under `_bmad/custom/`.

`process/check.py` skips `.claude/` and `_bmad/`, because the skills' own markdown links point into their upstream repositories.
