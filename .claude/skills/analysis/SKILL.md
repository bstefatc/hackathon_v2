---
name: analysis
description: Critique a Gate 1 document or proposal (local file, git ref or GitHub link) against the evidence and the Gate rules, or rank the NPE problems and judge whether discovery is done. Use when asked to analyse, review or read a team document or teammate's proposal, or to pick the top problems.
---

# Analysis

Status: written 16 December 2026 by an AI agent (Claude Code) from the "Analysis session 1" and "Analysis session 2" conversations of 10 December. Not reviewed by the team.

Two branches:

- **Critique**: the user names a document (a Gate 1 draft, a teammate's proposal, a page on GitHub). Follow [CRITIQUE.md](CRITIQUE.md).
- **Rank**: the user asks which problems to lead with, or whether another interview round is needed. Follow [RANK.md](RANK.md).

Both branches produce analysis, which is a proposal, never evidence. It goes to the user in chat. Write it to a file only when asked, outside `docs/knowledge/`, with a status line (AGENTS.md rules 2 and 8).

## 1. Load

Read `AGENTS.md`, then `docs/knowledge/problems.md` (the problems and the strength grade of each claim), `docs/knowledge/constraints.md` and `docs/knowledge/numbers.md`. Open `docs/knowledge/findings.csv` rows as the document or the ranking cites them.

The Gate 1 rules and the four judging criteria (25% each) are on pages 8 and 11 of `docs/AI Hackathon vol 2 — Santa's AI Pod Challenge.pdf`; `OQ-38` in `docs/knowledge/open-questions.md` summarises them.

Done when: you can name, for each problem the work touches, its grade, the conditions in `constraints.md` that bind it, and who must agree.

## 2. Getting a document

- In this repo: read it whole. For an older version, use `git show <ref>:<path>`.
- On GitHub: `gh api "repos/<owner>/<repo>/contents/<path>?ref=<branch>" -H "Accept: application/vnd.github.raw"`. A branch with a slash works as `ref`. Decoding `--jq .content` through `base64 -d` fails on these files; use the raw header.

Count the lines (`wc -l`) and read to the last one. A summary of a document you read only partly is the failure the user corrected in session 2 ("read it better").
