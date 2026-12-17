# Traceability IDs and legacy R1/SG test coexistence

Type: grilling
Status: open

## Question

Decide the exact ID and gate contract for `harness/verify.py`, `harness/gates.py`, and `harness/req_plugin.py`:

1. Which IDs tag newly generated dev tests (pytest, Vitest, Playwright screen checks): `US-X.Y` only, `FR-*-nn`/`NFR-nn` only (matching QA tests in `app/tests/`), or both?
2. How does `output/traceability.md` bridge `docs/requirements.md` (`FR-*`) → `docs/stories/` (`US-*`) → implementation files → dev tests (and optionally QA `TC-*` tests)?
3. How do the existing ~510 legacy tests tagged `R1-*`/`SG-*` in `app/backend/tests/` and `app/frontend/src/` coexist in `verify.py` (regression pass without blocking `--ids` checks for newly requested stories)?
4. What exact checks stay in `gates.py` (`spec`, `plan`, `review`, `deliver`) once `req_diff.py` is removed and inputs come from `docs/stories/`?
