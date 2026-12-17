# Multi-run output/ layout and DECISIONS.md sprawl

Type: grilling
Status: open
Blocked by: 01, 02

## Question

Define how `output/` behaves across sequential `/entry US-*` runs and how to keep `output/DECISIONS.md` bounded:

1. How do `output/spec/` (`requirements.md`, `domain.md`, `ux.md`), `output/plan.md`, `output/log.md`, `output/REPORT.md`, `output/review-*.md`, and `output/targets.txt` accumulate or reset across sequential `/entry US-*` runs (cumulative files vs per-run overwrites/sections)?
2. What happens to the existing legacy `R1`/`SG` artifacts currently sitting in `output/` (`71` `R1`/`SG` rows, `97` `D-n` decisions, `S0..S10`/`C1.1..C1.7` plan) on this repo when `app/` is kept intact (not wiped via `/archive`)?
3. How do we prevent `output/DECISIONS.md` from growing to 90+ chained `D-n` overrides across runs (e.g., strict criteria for logging a `D-n`, per-story scoping, or an optional human checkpoint after `spec`/`plan`)?
