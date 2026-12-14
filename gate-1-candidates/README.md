# Gate 1 candidates

Each teammate who wants to put forward a full Gate 1 package writes it in their own folder here. A package is a business statement and a technical solution overview, written as if they were the submission.

Nothing in this folder is a team decision. The team picks one package, records the choice and its date in [`../proposals/README.md`](../proposals/README.md), and only then copies the chosen documents to the place they will be submitted from (see [`../process/deliverables.md`](../process/deliverables.md)).

## Rules

- One folder per author and idea: `<author>-<idea>/`. Do not edit another author's folder; propose changes in a PR comment instead.
- Each folder has a `README.md` whose first line is a status line: author, date, which proposal in [`../proposals/`](../proposals/README.md) it builds on, reviewed by the team or not.
- The same rules as everywhere else apply (see [`../AGENTS.md`](../AGENTS.md)): cite finding IDs, keep limits with claims, no "approved", no individual-elf data, and `python3 -B process/check.py` must pass.

## Packages

| Folder | Author | Builds on | Status |
| --- | --- | --- | --- |
| [`oleg-bench-guide-v3-1/`](oleg-bench-guide-v3-1/README.md) | Oleg Kuts, with AI agents | [A · Bench Guide v3](../proposals/gate-1-bench-guide-zero-runtime-ai.md), scoped as v3.1 in [gap-to-4](../proposals/gap-to-4-13-december.md) | Draft, not reviewed by the team |
| [`maksym-bench-guide-hall-office/`](maksym-bench-guide-hall-office/README.md) | Maksym Dragomirov, with AI agents | [Bench Guide v3.2](oleg-bench-guide-v3-1/README.md): design docs, a clickable mock and static screens; no new proposal | Draft, not reviewed by the team |
