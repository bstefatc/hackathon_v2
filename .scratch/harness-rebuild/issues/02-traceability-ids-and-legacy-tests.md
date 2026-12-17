# Traceability IDs and legacy R1/SG test coexistence

Type: grilling
Status: resolved

## Question

Decide the exact ID and gate contract for `harness/verify.py`, `harness/gates.py`, and `harness/req_plugin.py`:

1. Which IDs tag newly generated dev tests (pytest, Vitest, Playwright screen checks): `US-X.Y` only, `FR-*-nn`/`NFR-nn` only (matching QA tests in `app/tests/`), or both?
2. How does `output/traceability.md` bridge `docs/requirements.md` (`FR-*`) → `docs/stories/` (`US-*`) → implementation files → dev tests (and optionally QA `TC-*` tests)?
3. How do the existing ~510 legacy tests tagged `R1-*`/`SG-*` in `app/backend/tests/` and `app/frontend/src/` coexist in `verify.py` (regression pass without blocking `--ids` checks for newly requested stories)?
4. What exact checks stay in `gates.py` (`spec`, `plan`, `review`, `deliver`) once `req_diff.py` is removed and inputs come from `docs/stories/`?

## Answer

### 1. Canonical dev test IDs & `ID_RE`

- **Dev tests and `verify.py --ids` standardize on Story IDs (`US-X.Y`):** every newly generated dev test (`@pytest.mark.req("US-X.Y")`, Vitest test titles, dev Playwright test titles) is tagged with `US-X.Y`, keeping **Story ID (`US-X.Y`)** cleanly distinct from **Requirement ID (`FR-*`/`NFR-*`)** (avoids ambiguity for the 6 `FR`/`NFR` IDs that span 2 stories and for `US-7.9` which has no `FR`/`NFR` in `**References.**`).
- **Engine generality in `ID_RE`:** `harness/verify.py`, `harness/gates.py`, and `harness/req_plugin.py` share `ID_RE` matching `US-\d+\.\d+` as well as `FR-[A-Z]{2,5}-\d{2}` and `NFR-\d{2}`, so the generic engine still supports projects without user stories while `/entry` on this repo always tags and gates on `US-X.Y`.
- **Sorting (`id_key`):** sort `US-X.Y` first numerically by `(epic, story)`, then `FR-*` by `(area, num)`, then `NFR-*` by `num` (fixing the crash on `int("1.1")`).

### 2. Legacy `R1-*`/`SG-*` test coexistence & `output/test-report.md`

- **Mandatory regression without retagging:** all existing `R1-*`/`SG-*` tests in `app/backend/tests/` and `app/frontend/src/` continue running on every `verify.py` invocation (any failure fails the gate), with no bulk retagging required.
- **Consistent tag filtering:** `harness/req_plugin.py` filters `@pytest.mark.req(...)` arguments through `ID_RE` (matching Vitest and Playwright), preventing legacy `R1-*`/`SG-*` backend markers from leaking into `output/test-report.md`.
- **Active-only coverage table:** remove `docs/requirements.md` scanning from `verify.py`'s `known_ids()`. The `output/test-report.md` coverage table lists only active IDs (`required` from `--ids` ∪ tagged IDs found in test suites ∪ `## <ID>` headings in `output/spec/requirements.md`), and collapses legacy/untagged passing tests into a single summary count (e.g., `Legacy/untagged passing tests: N`).

### 3. `verify.py` boundary with QA & brownfield suite handling

- **Strict QA boundary:** `harness/verify.py` **never** runs the standalone QA Playwright suite in `app/tests/` (root `playwright.config.ts`); it runs only dev suites inside `app/backend/` and `app/frontend/`.
- **Practical brownfield strictness:**
  - `e2e Playwright` (`app/frontend/playwright.config.*`): `skipped` (with a clear note in `test-report.md`) when absent; runs automatically when configured.
  - `frontend ESLint`: `skipped` when `app/frontend/package.json` has no `lint` script.
  - `pins`: relaxed for brownfield repos to check lockfile presence and pinned versions without hardcoding `==3.12.*` or mandatory `@playwright/test` in `app/frontend`.

### 4. `output/traceability.md` schema & cumulative scope

- **Cumulative ledger:** `output/traceability.md` accumulates rows only for stories touched by `/entry` across runs (no pre-seeding of all 87 stories or 118 `FR-*`s as `missing`; legacy `R1`/`SG` rows are not required and ignored if present).
- **Columns (7):**

```markdown
| Story | Requirements | Implementation | Dev Tests | QA Tests | Status | Notes |
```

  - `Story`: `US-X.Y` (primary key; exactly 1 row per target story, no duplicates).
  - `Requirements`: related `FR-*`/`NFR-*` from the story's `**References.**` / epic `## Coverage` table (plus `EC-*`/`RULE-*` and body `FR-*` where needed, e.g., `US-7.9`) — explicit bridge back to `docs/requirements.md`.
  - `Implementation`: backend/frontend files created or modified.
  - `Dev Tests`: pytest, Vitest, and dev Playwright test references.
  - `QA Tests`: optional bridge to Ticket 05 — `/entry deliver` writes `—` (or preserves existing `[TC-nnn]` entries on re-runs); standalone QA skill may populate it, and `gates.py deliver` never requires it to be non-empty.
  - `Status`: one of `done | partial | missing | blocked | skipped`.

### 5. Run target state (`output/targets.txt`) & `harness/gates.py` contract

- **Target passing:** at the start of `spec`, `/entry` expands the requested targets (e.g., `E3` → `US-3.1, US-3.2, ...`) and writes them to **`output/targets.txt`** (one ID per line). `gates.py spec|plan|deliver` accepts `--ids <csv>` and falls back to `output/targets.txt` when `--ids` is omitted (so standalone `/entry plan`, `build`, `review`, `deliver` inherit the active target scope automatically).
- **Removed globally:** `harness/req_diff.py` and the `--change N` flag across all `gates.py` subcommands.
- **`gates.py spec [--ids ...]`:**
  1. `output/spec/requirements.md` exists and contains `## <ID>` for every target ID in the current run.
  2. Every non-`skipped`/non-`removed` target section contains `"acceptance"` and `"edge case"` (case-insensitive).
  3. Every `Status: skipped` target section cites at least one `D-<n>` present in `output/DECISIONS.md`.
  4. `output/spec/domain.md` exists and is non-empty.
  5. `output/spec/ux.md` exists and is non-empty; backend/NFR-only runs may explicitly declare `No UI changes` (no `## Screen:` required unless UI changes exist); if `output/spec/tokens.json` exists, verify token keys in `## Tokens`.
- **`gates.py plan [--ids ...]`:**
  1. `output/plan.md` exists with at least one `### S<k>` slice (greenfield `"skeleton"` requirement on the first slice is **removed**).
  2. Every slice contains:
     - `**Stories:**` (parser tolerantly accepts `**(Stories|IDs|REQ IDs):**`; prompts teach `**Stories:**`),
     - a `**(New )?[Tt]ests` block,
     - `**Existing tests:**` (`None` or the explicit authorized test-modification list from Ticket 01).
  3. Every non-`skipped` target ID appears on at least one slice's `**Stories:**` line and inside that same slice's tests block.
  4. If `output/spec/ux.md` defines `## Screen: <name>` sections for the run, each matches a row in a `| Screen |` table in `plan.md`.
- **`gates.py review FILE`:** unchanged (`open: H=<n> M=<n> L=<n>`, unique `F-<k>` findings with `Basis`, counts match header, exit `1` if `H + M > 0`, exit `2` if malformed).
- **`gates.py deliver [--ids ...]`:**
  1. `app/README.md` exists and covers the 7 required `##` sections (`quick start`, `demo roles`, `tests`, `configuration`, `architecture`, `api`, `troubleshooting`).
  2. `output/traceability.md` exists; every target ID has exactly one row (no duplicates across the table), a valid `Status`, and a non-empty `Requirements` cell (any leftover legacy `R1`/`SG` rows are ignored).
  3. `output/REPORT.md` exists with no `pending` table rows.
  4. `output/test-report.md` contains `status: **green**` **and** every non-`skipped` target ID has ≥1 passing test in `output/test-report.md`'s coverage table (preventing stale green reports from passing).
