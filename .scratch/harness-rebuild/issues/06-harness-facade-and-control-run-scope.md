# HARNESS.md facade, README alignment, and isolated control run

Type: grilling
Status: open
Blocked by: 02, 04, 05, 07

## Question

Pin down the jury-facing documentation and proof-of-life verification criteria:

1. Structure and contents of root `HARNESS.md` (closing all 5 broken references in the repo, Mermaid architecture diagram, clean story-driven flow without legacy v1/v2 clutter, prerequisites, commands, and real metrics).
2. Minimal update to root `README.md` so judges immediately see the full pipeline (`interview → requirements → stories → /entry → QA → app`).
3. Which concrete `READY` story (or small pair of stories) to execute as the proof-of-life control run in an isolated worktree/branch, and the exact pass criteria proving the rebuilt harness works end-to-end.
