# Deliverables

What the team must hand in, and when. This file covers rules and logistics only. Which problem to solve and what to build are decided from [`../knowledge/problems.md`](../knowledge/problems.md) and [`../proposals/`](../proposals/README.md).

## Where these facts come from

Only one rule here is in an organisers' document kept in Git: what Gate 1 must cover (brief §10). The rest comes from organiser slides shared on 10 December 2026 that are not in the repo: "The Monday deadline", "Start here: interview the North Pole" and the *AI Hackathon vol 2* slide "How we judge". The team's earlier notes recorded what those slides said; facts that rest on them are marked "(slides)". [`../sources/README.md`](../sources/README.md) lists them among what is missing from the repo. Anyone who still has the slides should check the facts below against them and add a copy to `sources/organisers/`.

## Gate 1 submission

- Deadline: Monday 14 December 2026, 18:00 Kyiv time. A missed deadline disqualifies the team. (slides)
- How: commit and push two finalised documents to the pod's assigned company GitLab repository, reached over the company VPN. (slides) This is not the team's own repo, and its address is not recorded in this repo.
- The business statement must say who has the problem, why it matters, the team's hypothesis, and how success will be measured (brief §10). The brief adds that nothing in it says which problem to solve first; choosing is part of the challenge.
- The technical solution overview must say what the team will build, the architecture, and how the team will use AI to deliver it. (slides)

The brief's target outcome and constraints bound what either document can promise: by next October a new seasonal elf works without a veteran at their elbow in half today's time, and a returner from their first day, without taking more of the veterans' December; and nothing may track or rank individual elves (brief §7, §9). Today nobody measures time to work alone, and deciding how to measure it within the Works Council agreement is part of the job (brief §9).

Neither document is written yet. They will be written in `gate-1/` from [`../proposals/`](../proposals/README.md) once the team settles a proposal. Two drafts that AI agents wrote for an earlier idea, the First-Morning Pack, were never reviewed by the team and were removed on 11 December 2026; they are in Git (`git show 1c5ad16:gate-1/business-statement.md`, `git show 1c5ad16:gate-1/technical-solution-overview.md`), and [`../proposals/earlier-options.md`](../proposals/earlier-options.md) digests them.

## Final demonstration and judging

The team runs a live end-to-end scenario: an elf starts with the chosen problem and reaches a useful outcome. The team explains the benefit, shows that the system works reliably, and shows how it used AI to deliver it. (slides)

| Criterion | Weight |
| --- | --- |
| Business outcome | 25% |
| Working solution | 25% |
| Engineering quality | 25% |
| AI-first execution | 25% |

A team cannot win if its main user journey fails, if the project creates an obvious security, privacy or responsible-AI risk, or if it cannot explain or test important AI failure scenarios. (slides)

The criteria name AI use across the project, so keep a record as the work goes: where the team used AI in discovery, design, build and testing, which outputs a person checked, and what the check changed. The interview records in [`../knowledge/`](../knowledge/README.md) and [`interviewing.md`](interviewing.md) are part of that record.

## Presentation logistics

Not known. The date of the final presentation, its length, and whether a deck or video is required are not stated in any source the team has kept. Ask the organisers and record the answer here with its source.

## Before the Gate 1 deadline

- [ ] Both documents describe the same user, problem and success measure.
- [ ] The business statement answers all four questions in brief §10.
- [ ] The technical overview covers what will be built, the architecture and the team's use of AI.
- [ ] Every claim about NPE in either document cites a finding ID or an organisers' document section, with its limitation where it matters.
- [ ] Nothing measures, ranks or identifies an individual elf (brief §7, §8).
- [ ] The address of the pod's company GitLab project is known and written down.
- [ ] At least two teammates have working VPN and GitLab access, so one absence does not stop the push.
- [ ] Both files are pushed well before 18:00 Kyiv on Monday 14 December, and someone has opened the commit in the company GitLab project and seen both files there.
