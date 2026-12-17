# Technical documentation

For the `docs` role: how to write `app/README.md` and the delivery documents. Adapted from
Anthropic's knowledge-work-plugins (Apache-2.0, modified, see [SOURCES.md](SOURCES.md)).

## Principles

1. **Write for the reader:** someone with a fresh clone, the prerequisites from `HARNESS.md` and no
   knowledge of the run, who wants the app running and tested in under five minutes.
2. **Most useful first.** Commands before explanations.
3. **Show, don't tell.** Exact commands in `bash` blocks, one per line, from a stated
   directory, with real ports, roles and endpoints.
4. **Keep it current.** Run every command in the README during this delivery, and check every
   name, count and path against the code. Outdated docs are worse than none.
5. **Link, don't duplicate.** Point to the stories, `output/traceability.md` and
   `output/DECISIONS.md` instead of copying them.

If the README exists, update what this run changed and keep the rest.

## `app/README.md`

Open with two or three sentences on what the app is and who uses it. Then these `##` headings,
which the deliver gate looks for by name:

1. **Quick start:** set up, seed, run each server in its own terminal block, the URL to open.
2. **Tests:** `python3 harness/verify.py`, what it covers and what it skips in this app, then
   each suite's own command.
3. **Configuration:** ports, environment variables, how to reset and reseed the data.
4. **Architecture:** the layout from `app/MAP.md`, the data flow, and where the cross-cutting
   rules are enforced.
5. **API:** a table of method, path, role and purpose, then authentication and the error shape.
6. **Troubleshooting:** port in use, stale data, a missing toolchain (link to the Prerequisites
   in `HARNESS.md`), the wrong language version, missing browsers for UI tests.

Add the sections the project conventions require, in the place they name. Leave out badges, a
contributing guide, a license section and marketing copy.

## `output/traceability.md`

One table for all runs:

`| Story | Requirements | Implementation | Dev Tests | QA Tests | Status | Notes |`

Write one row for each of this run's targets: update its row if it has one, and keep every other row
and everything in `QA Tests`. Put the bare target ID in `Story` and the requirement IDs the
story cites in `Requirements`; if it cites none, say so there, because the gate rejects an empty
cell or a dash. `Status` is `done`, `partial`, `missing`, `blocked` or `skipped`; `Notes` says why
when it is not `done`.

## `output/REPORT.md`

Replace every `pending` status with the outcome. State the final test result, the findings that
stay open, the blocked and skipped items with their `D-<n>`, and the known issues. Report a failure
as plainly as a success. `harness/budget.py` writes `## Budget`.
