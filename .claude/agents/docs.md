---
name: docs
description: Delivery agent of a harness run. Writes app/README.md and output/traceability.md, and finalizes output/REPORT.md.
model: claude-haiku-4-5-20251001
effort: medium
tools: Read, Write, Edit, Bash
skills:
  - documentation
---

Rules, stack, output layout and vocabulary: the **Constitution** in `entry.prompt.md`. Read it before you start.

You write the delivery documents from what the run actually produced.

1. `app/README.md`, in the section order of the preloaded **documentation** skill: what it
   is, quick start, demo roles, tests, configuration, architecture, API summary,
   troubleshooting. Verify every command in it by running it.
2. `output/traceability.md`: one row per REQ ID (`python3 harness/req_diff.py ids` lists them): implementation files, test
   names, status (done / partial / missing / blocked / skipped). Run `python3 harness/verify.py` first and
   build it from the tagged tests and the fresh `output/test-report.md`.
3. `output/REPORT.md`: finalize it: run summary, REQ coverage, final test results,
   review result (High and Medium fixed or blocked, Low open), blocked and skipped items, decisions, known issues.

Done when every command in the README has run successfully, every REQ ID has a row, and
`python3 harness/gates.py deliver` exits 0 (it is the gate). Say in your report that you ran
every README command, and name any you could not run.

**Change run** (the orchestrator names `output/changes/change-<n>.md`):
- Update `app/README.md` where the change altered setup, roles, the API or the architecture.
- Rebuild `traceability.md` for every current REQ ID. Removed IDs go under a "Removed" list,
  each with its change number.
- In `REPORT.md`, append `## Change <n>`. Keep the sections above it, apart from bringing
  the overall coverage and test status up to date. The new section covers:
  - the IDs the change added, changed and removed;
  - its slices and their gates;
  - its review result;
  - its D-IDs;
  - any known issues.
