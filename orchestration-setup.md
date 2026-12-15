> **Status.** Draft by AI agent (Gemini 4 Neon) for Candy Cane Crew, 14 December 2026; revised after two independent AI critic audits (Claude Code Reproducibility Critic + Judge & Build-Goal Auditor). Not reviewed by the team. Not a team decision.

# Single-Provider AI Delivery Setup (Claude Code, L3–L4 Emergent Flow)

This document specifies a proposed AI delivery setup for turning the clean Gate 1 repo cutoff (`cleanup/redundant-files`) into Thursday's verified Gate 2 release candidate and evidence pack, running on a **single provider (Claude Code)** outside T3 Code.

It addresses [build-goal.md](build-goal.md) without assuming runtime access to older Git history (`09446be`), unmerged branches (`origin/main`, `983e5ce`), or T3 Code.

---

## 1. Core Concept: Emergent, Reproducible L3–L4 Delivery

**Goal:** Given a clean checkout of the pushed Gate 1 cutoff plus the checked-in AI delivery setup in this repo, running the delivery flow on **Claude Code** reproducibly emerges the working application, tests, documentation, and Thursday evidence pack.

- **Clean baseline (cutoff-pure execution):** The starting point is the tracked file tree on `cleanup/redundant-files` (`AGENTS.md`, `CLAUDE.md`, `README.md`, `.gitignore`, `skills-lock.json`, `business-statement.md`, `technical-solution-overview.md`, `knowledge/`, `prototype/`, `review/`, `sample_data/`, `.claude/`, and `AI Hackathon vol 2 — Santa's AI Pod Challenge.pdf`). Nothing in the automated run ever calls `git show 09446be:...` or pulls from `origin/main`.
- **Honest baseline policy for artifacts absent from the cutoff:** `proposals/bench-guide-schema.sql`, `process/{check,guard,ci,ai-usage-log}.*`, `tests/ai_failures/`, and `sources/transcripts/` do not exist on `cleanup/redundant-files`. Notably, `AF-E2` (`HAL-43` SHA-256 trigram digests) cannot be generated from scratch because `HAL-43`'s text is excluded by [AGENTS.md](AGENTS.md) Rule 6. In `decisions.md`, the team chooses one of two explicit Tue AM baseline paths before locking the clean start commit:
  - **Baseline Path 1 (Cutoff-pure greenfield):** Author a minimal, self-contained SQLite schema, exact safety copy, and self-contained `AF-*` definitions inside `contracts/` + `standards.md` during Tue AM setup; drop unused `AF-E7`/`AF-R5` codes; for `AF-E2`, either check in a human-supplied opaque SHA-256 digest constant (zero verbatim text) or scope `AF-E2` explicitly to rule/canary scanning.
  - **Baseline Path 2 (Explicit seed commit):** In one human Tue AM setup commit, check in ONLY the required baseline guard/schema files (`process/check.py`, `process/guard.py` with opaque `AF-E2` digests, `process/ci.py`, `process/ai-usage-log.md`, and `bench-guide-schema.sql` if Option A). From that baseline commit onward, the emergent run is 100% self-contained with zero `git show` calls at runtime.
- **T3 Code vs. Claude Code split:** During Tue AM setup, the team may use T3 Code (or any editor) to author and tune the checked-in AI tools. Once checked in, the **reproducible build run executes purely on Claude Code** outside T3 Code.
- **Unified L3–L4 AI-nativeness (one enforcement engine, zero drift):**
  - **L4 (Human-on-the-Loop, headless reproducible runner):** `python -B -m orchestrator run` drives headless `claude -p` across isolated external worktrees, executes deterministic 3-tier CI and fresh-context adversarial reviews, self-heals within strict retry/turn caps, and stops only at policy gates, escalations, or final release sign-off.
  - **L3 (Human-in-the-Loop, interactive Claude Code):** `.claude/commands/deliver-*.md` act as thin interactive human-gated drivers that call the **exact same Python primitives** (`orchestrator step plan|spine|build|review|verify|rc`) instead of spawning unguarded native Agent-tool worktrees. Both modes share the exact same `.claude/agents/*.md` prompts, `contracts/`, `standards.md`, post-hoc fences, and `process/ci.py` gates.
- **Option-agnostic core + explicit Option Profile:** The delivery engine never hardcodes Option A or Option B. Product specifics live in `decisions.md` and `contracts/profile.json` (`option_a` vs. `option_b`; see §7).

---

## 2. Repo Layout Reflected in the Setup

All AI delivery tools live cleanly beside the cutoff without touching `knowledge/` or `sample_data/`:

```text
.
├── CLAUDE.md                        # Updated: @AGENTS.md + @standards.md + Delivery Precedence
├── decisions.md                     # Human-dated decisions (Decision 1, 2, Council Q1–Q6, ## To confirm)
├── standards.md                     # std.md [standard]: structured frontmatter STD-01..STD-14 + enforcers
├── contracts/                       # Pure JSON so orchestrator/ stays 100% Python 3.11+ stdlib
│   ├── profile.json                 # Active option (`option_a` | `option_b`) + baseline path
│   ├── requirements.json            # std.md [value]: REQ-01..N, status (active|deferred), priority, 4x25% scores
│   ├── entries.json                 # std.md [entry]: routes/actions, schemas, roles, frozen data-testids
│   └── layers.json                  # std.md [layer]: UI / service / domain / data / pdf / rules boundaries
├── requirements.txt                 # App runtime deps (Option A: stdlib + pure-Python fpdf2/reportlab)
├── requirements-dev.txt             # Dev/CI deps (pytest, playwright, pypdf, pypdfium2)
├── .claude/
│   ├── agents/                      # Canonical role prompts (NO hardcoded `model:` or `isolation: worktree`)
│   │   ├── planner.md               # Read-only DAG planner & Curveball delta-planner (with rule6_flag)
│   │   ├── spine-builder.md         # Serial schema, seed, requirements/router/conftest & frozen entries
│   │   ├── module-builder.md        # Scoped feature builder (worktree-fenced)
│   │   ├── blind-tester.md          # Blind test author (Phase 3 worktree strips app/ physically)
│   │   └── adversarial-critic.md    # Strict read-only fresh-context reviewer (2 parallel lenses, rule6_flag)
│   └── commands/                    # Thin L3 interactive drivers calling `orchestrator step ...`
│       ├── deliver-plan.md
│       ├── deliver-run.md
│       ├── deliver-curveball.md
│       └── deliver-rc.md
├── orchestrator/                    # Thin L4 headless runner (100% Python 3.11+ stdlib)
│   ├── __main__.py                  # CLI: run | step | verify | status
│   ├── runner.py                    # State machine, ThreadPoolExecutor, atomic run-state.json, caps
│   ├── claude_cli.py                # `claude -p` wrapper (strict MCP isolation, stdin, structured_output, 429)
│   ├── worktree.py                  # External worktrees, pushurl lock, git show-ref & path-fence checks
│   └── empty-mcp.json               # `{"mcpServers":{}}` blocking global MCP inheritance
├── process/                         # Single-command deterministic CI (zero LLM)
│   ├── ci.py                        # `python -B -m process.ci [--tier 1|2|3|all|--demo] [--scope worktree|integration]`
│   ├── check.py                     # Knowledge IDs, headings, links (with scoped frozen-knowledge allowlist)
│   ├── guard.py                     # AF-E1..AF-E7, AF-R2 copy integrity, HAL-43 zero-echo scan
│   ├── std_checks.py                # AST layer/private-symbol check, standards check, REQ/ENT test binding
│   ├── doc_truth.py                 # Tier 1 static doc/command/Rule-8 check + layer-vs-arch alignment
│   └── evidence.py                  # 5-artifact evidence pack + non-destructive merge of human-signoff.yaml
├── docs/architecture.md             # Concise architecture note checked against contracts/layers.json
├── app/                             # Emerged application code (never hand-edited during a run)
├── tests/                           # Emerged tests (ai_failures/, unit/, e2e/ Playwright)
├── run.ps1, run.cmd, run.sh         # One-command idempotent install + seed + start (`--no-install` flag)
├── reset.ps1, reset.sh              # One-command clean synthetic DB reset (App Goal 6)
└── evidence/
    ├── human-signoff.yaml           # Persistent human review notes & changes_made (never overwritten by CI)
    └── latest/                      # Tracked RC evidence pack (all other `evidence/<run-id>/` gitignored)
```

**Runtime state & `.gitignore`:**
- Gitignore `.orchestrator/`, `.venv/`, and `evidence/*` with exceptions `!evidence/latest/**` and `!evidence/human-signoff.yaml`.
- Store all run state and runtime JSON outputs under `.orchestrator/runs/<run-id>/` (`run-state.json`, `events.jsonl`, `work-plan.json`, `review-findings.json`, `logs/*.log`) — never in tracked `review/` or root `plan/`.
- External worktrees live outside the repo root at `<repo-drive>:\.wt\<short-id>\<wu>` on Windows (overridable via `ORCH_WT_ROOT`, never hardcoded to `D:`) and `/tmp/.hktn-wt/<short-id>/<wu>` on macOS, keeping nested `.git` out of repo scans and avoiding Windows' 260-character path limit.

---

## 3. Pre-Run Human Setup (Before First Emergent Run)

1. **Confirm Gate 1 submission ([build-goal.md](build-goal.md)):** Verify that [business-statement.md](business-statement.md) and [technical-solution-overview.md](technical-solution-overview.md) match what the pod pushed to GitLab at 18:00 Monday. Once the team decides, replace the status line of both documents per [AGENTS.md](AGENTS.md).
2. **Create dated `decisions.md` (Rule 7):** Record Decision 1 (Option A vs. B), Decision 2 (canonical requirement list), Baseline Path (1 vs. 2), Council Q1–Q6, and include a `## To confirm` heading so [prototype/README.md](prototype/README.md) links resolve cleanly.
3. **Baseline hygiene commit:**
   - **Broken link hygiene (unconditional, for both A and B):** Convert stale `../../` links to deleted historical files in [technical-solution-overview.md](technical-solution-overview.md) into backticked `git show 09446be:<path>` notes (matching [AGENTS.md](AGENTS.md)), and configure `process/check.py` with an explicit allowlist for pre-existing historical `../sources/`, `../proposals/`, and `../process/` links inside frozen `knowledge/`.
   - **Quarantine orphaned BMAD skills & archived Gate 1 workflows:** The cutoff tracks 42 `.claude/skills/bmad-*` directories whose `_bmad/` scripts were removed, plus 6 `.claude/workflows/gate1-*.js` scripts targeting an older JS workflow runtime. Exclude `.claude/workflows/` from `check.py`/`doc_truth.py`, disallow `Skill` in `claude -p`, and remove or quarantine the broken `.claude/skills/bmad-*` directories so interactive L3 sessions don't load stale instructions.
   - **Update `CLAUDE.md` & `.gitattributes`:** Add a Delivery Precedence block to `CLAUDE.md` (pointing to `decisions.md`, `standards.md`, and forbidding `git show 09446be` / `_bmad-output/`). Add `.gitattributes` LF normalization (`*.py`, `*.md`, `*.json`, `*.sql`, `*.sh`) and run a one-time `git add --renormalize .` in the setup commit so existing CRLF files never trigger false fence violations.

---

## 4. End-to-End Orchestration Pipeline (8 Phases)

```text
[Phase 0: Bootstrap & 5-Point Preflight]  (Python, 0 LLM)
       │  1. Validate decisions.md + contracts/*.json + standards.md + git core.longpaths
       │  2. Bootstrap shared root .venv + Playwright Chromium (`PLAYWRIGHT_BROWSERS_PATH`)
       │  3. Prune stale external worktrees (`git worktree prune`) & test external add/remove
       │  4. Run baseline `python -B -m process.ci --tier 1 --scope worktree` (must be green)
       │  5. Run 1-turn `claude -p` smoke with production flags (`--strict-mcp-config`,
       │     `--disable-slash-commands`, `--json-schema`, stdin) & detect API-key vs OAuth auth
       ▼
[Phase 1: Plan]                           (Opus — .claude/agents/planner.md, read-only)
       │  Produces .orchestrator/runs/<run-id>/work-plan.json (4–5 App WUs + 1–2 Blind Test WUs)
       │  Deterministic validator: 100% `status: active` REQ-* coverage, acyclic DAG, disjoint
       │  owned_paths, sorted by `priority: must` then descending std.md `value` score
       │  (L3 gate / optional L4 `--pause-after-plan`)
       ▼
[Phase 2: Serial Spine]                   (Sonnet — .claude/agents/spine-builder.md)
       │  Builds schema + ALLOWED_SCHEMA + DB helper (`PRAGMA foreign_keys=ON`) + synthetic seed
       │  Pins pure-Python PDF library (`fpdf2`/`reportlab`, zero GTK/WeasyPrint Windows failure)
       │  Freezes shared wiring: `requirements.txt`, `app/main.py` router map, `tests/conftest.py`,
       │  and `contracts/entries.json` (exact HTTP routes, form/JSON fields & `data-testid`s)
       │  Gate: post-hoc git ref & fence check + Tier 1 (`--scope worktree`) -> merge to integration
       ▼
[Phase 3: Parallel Build + Blind Tests]   (ThreadPoolExecutor, default max_workers=2 [max 3], 429 backoff)
       │  App WUs (Sonnet, isolated external worktrees, disjoint owned_paths):
       │    e.g. Option A split (5 balanced WUs so no single WU hits turn caps):
       │      WU-1: Read-only Hollow CSV import + deterministic source-label rules (AF-R9)
       │      WU-2: Domain services (author/verify/withdraw/Stop Card/vacancy/suppressed report)
       │      WU-3: Pure-Python PDF renderer (4 prints + exact safety/Stop Card copy)
       │      WU-4: Loopback web UI (`app/ui/**` implementing frozen `entries.json` & `data-testid`s)
       │      WU-5: Cross-platform `run.*`/`reset.*` scripts + `README.md` + `docs/architecture.md`
       │  Blind Test WUs (Sonnet, SEPARATE fresh process, owned_paths = tests/**):
       │    Worktree physically strips `app/` before launch (sees ONLY contracts/, standards.md, schema)
       │    Writes `@pytest.mark.req` & `@pytest.mark.ent` Tier 2 rule/DB/PDF tests + Tier 3 Playwright
       │  Per-worktree gate: post-hoc git ref & fence check + Tier 1 (`--scope worktree`)
       ▼
[Phase 4: Integration Merge & Baseline CI]  (Python, 0 LLM)
       │  Deterministic merge (by wave, then wu_id; abort loudly on conflict) onto integration branch
       │  Run Tier 1 (`--scope integration`) + Tier 2 + Tier 3 to collect exact failure list
       ▼
[Phase 5: Fresh-Context Adversarial Review] (2 parallel read-only Opus lenses, 25 turns each)
       │  Lens 1 (Security, Privacy & Floor Safety): Works Council suppression, zero elf/name/role leaks,
       │          Stop Card/interim card safety blocks, AF-E/AF-R guards, DB PRAGMA/triggers, rule6_flag
       │  Lens 2 (Contracts, Tests & Demo Quality): REQ/ENT coverage, blind-test integrity, PDF legibility,
       │          UI/UX error handling, `run`/`reset` scripts, doc truth
       │  Blind to builder rationale; sees git diff + standards.md + contracts/ + CI results
       │  Python merges both structured JSON arrays into `.orchestrator/runs/<run-id>/review-findings.json`
       │  Auto-FAIL in Python on any BLOCKER/MAJOR or `rule6_flag: true`
       ▼
[Phase 6: Bounded Self-Healing Fix]       (Max 2 cycles; Sonnet fixers)
       │  Routes `APP_BUG` -> module-builder worktree fenced to affected `app/` files
       │  Routes `TEST_BUG` -> contract-checked test-fixer worktree fenced to `tests/**`
       │          (explicitly non-blind; Opus verifies the fix did not weaken any requirement)
       │  Merges both fenced worktrees onto integration branch -> re-runs CI + fresh Opus review
       │  Unresolved after 2 cycles -> HALT: `ESCALATED_HUMAN` + intervention log
       ▼
[Phase 7: Release Verification & Evidence]  (Python + Playwright, 0 LLM)
       │  `python -B -m process.ci --tier all --release-check --emit-evidence`
       │  Runs 3× consecutive clean-seed Playwright journeys (< 240 s each) + AF-E5 mutations + PDF PNG render
       │  Joins pytest JSON output with contracts/standards (100% active REQ/ENT/STD pass check)
       │  Merges persistent `evidence/human-signoff.yaml` non-destructively into `evidence/latest/`
       ▼
[Phase 8: Human Sign-Off, Local RC Tag & Push]  (Human + Python)
          1. Human inspects diff, visual PDF PNGs, and fills `evidence/human-signoff.yaml`
          2. `orchestrator step rc` verifies ZERO `PENDING_HUMAN_SIGNOFF` entries, commits `evidence/latest/`
             on integration branch, creates local annotated tag `rc-<run-id>` (NEVER pushes)
          3. Writes `evidence/latest/RELEASE_INSTRUCTIONS.md`; human merges to main, pushes to VPN GitLab & verifies
```

---

## 5. Single-Provider Execution, Review & Anti-Rubber-Stamp Design

- **Proposed default profile (`tiered` — Goal 4 compliant):**
  - **Builders & Blind Test Author (Phases 2, 3, 6):** `claude-sonnet-4-6` (locked to Sonnet across **100% of code-writing phases**, including Phase 2 Spine).
  - **Planner & Dual Adversarial Reviewers (Phases 1, 5):** `claude-opus-4-6` (strict read-only).
  - Python enforces `reviewer_model != builder_model` on every code change, satisfying [build-goal.md](build-goal.md) Delivery Goal 4 on a single provider.
- **Emergency fallback (`--allow-same-model-review` / `opus-only`):** Not a default profile. If invoked, the runner writes an explicit **Goal 4 same-model waiver banner** into `ai-usage-log.md` and requires a human cross-vendor Phase 8 diff check before RC tagging.
- **Four structural independence barriers inside one provider:**
  1. **Zero-history processes:** Every call runs `claude -p --no-session-persistence`. Reviewers never see builder prompts or self-justification.
  2. **Mechanical read-only review:** Planner and Critic run with `--tools "Read,Glob,Grep"`, `--permission-mode dontAsk`, `--disallowedTools "Bash,Edit,Write,NotebookEdit,WebFetch,WebSearch,Skill"`, and `--json-schema` parsed from `envelope["structured_output"]`.
  3. **Physical blind-test isolation (Phase 3):** `worktree.py` strips `app/` from `blind-tester`'s Phase 3 worktree before launch and merges only `tests/**` back.
  4. **Deterministic mutation & invariant proofs:** `AF-E5` breaks guards/triggers and fails CI if tests pass; unit tests check classic LLM blind spots (`PRAGMA foreign_keys=ON`, complementary `< 5` cell suppression, `pypdf` extracted PDF text, and `pypdfium2`/Playwright PNG visual renders for gloved arm's-length legibility, `HAL-23`).
- **Honest handling of Gate 1 §4 cross-vendor statement:** Record in `decisions.md` and `ai-usage-log.md` that Gate 1 drafts used cross-vendor blind reviews while the automated Tue–Wed delivery loop uses single-provider tiered Claude so any teammate can run it outside T3 Code. Optionally (outside the orchestrator), a teammate with Codex or Antigravity runs one 10-minute manual RC diff audit at Phase 8 and logs it in `evidence/human-signoff.yaml`.

---

## 6. Isolation, Post-Hoc Fencing, CLI Hardening & Governance

1. **Mandatory `claude -p` isolation flags (`orchestrator/claude_cli.py`):**
   - **Every call:** `--output-format json --no-session-persistence --strict-mcp-config --mcp-config orchestrator/empty-mcp.json --disable-slash-commands --disallowedTools "WebFetch,WebSearch,Skill"`. This blocks global `~/.claude.json` browser/chat MCP inheritance and quarantines the 42 orphaned BMAD skills.
   - **Builder calls:** `--permission-mode bypassPermissions` (or `--permission-mode dontAsk` + `--allowedTools "Read,Edit,Write,Glob,Grep,Bash"`), piped prompt via `stdin`.
   - **Read-only calls (Planner / Critic):** `--permission-mode dontAsk --tools "Read,Glob,Grep" --json-schema <schema>`, parsing `envelope["structured_output"]` (with explicit fallback handling if `max_turns` is exhausted).
   - **Windows `.cmd` safety:** Detect native `claude.exe` vs. npm `claude.cmd`; when `.cmd` is present, resolve the underlying `node.exe` + `cli.js` directly to bypass `cmd.exe` quote/`%` corruption on `--json-schema`.
2. **Post-hoc git & ref enforcement (never trust prompt rules alone):**
   - Inside every worktree, enable `extensions.worktreeConfig` and set `git config --worktree remote.<name>.pushurl DISABLED_FOR_AGENTS`, `GIT_TERMINAL_PROMPT=0`, and a local `pre-push` hook returning exit `1` (isolated strictly to the linked worktree's `config.worktree`, never touching the main repo's remote config).
   - Snapshot full `git show-ref` (every branch and tag) + `HEAD` before worker launch.
   - After exit, Python verifies: (a) `git show-ref` and `HEAD` are byte-for-byte identical (blocks hidden commits, tags, or branch pushes); (b) every path in `git status --porcelain=v1 -uall -z` matches `wu.owned_paths` and none touch hard-denied paths (`sample_data/**`, `knowledge/**`, `decisions.md`, `AGENTS.md`, challenge PDF); (c) `(wt / ".orchestrator").exists()` is `False`. Any breach discards the worktree (`FENCE_VIOLATION`), retries once, then escalates to `ESCALATED_HUMAN`.
3. **Cross-platform safety (Windows PowerShell + macOS):**
   - Pass root `.venv`'s `sys.executable` and `PLAYWRIGHT_BROWSERS_PATH` into every external worktree.
   - `run.sh`/`reset.sh` probe `.venv/bin/python` → `python3` → `python`; `run.ps1`/`reset.ps1` probe `.venv\Scripts\python.exe` → `py -3` → `python` (plus a thin `run.cmd` wrapper avoiding PowerShell `ExecutionPolicy` blocks). Both support `--no-install` and skip `pip install` when `.venv` already satisfies `requirements.txt`.
   - Kill server/Playwright subprocess trees in `try/finally` (`taskkill /T /F /PID` on Windows, `os.killpg` on macOS) before deleting temp SQLite files; retry `git worktree remove --force` 3× with 250 ms backoff.
4. **Hard Out-of-Scope governance ([build-goal.md](build-goal.md#out-of-scope)):**
   - **No real NPE data and no export of data** outside loopback (Helga Vinter gate, `company §6`).
   - **Evidence base is closed:** no new research or stakeholder interviews unless a mentor or the Curveball reopens it.
   - **Zero stakeholder chat posts** (enforced mechanically via `--strict-mcp-config` empty MCP + `WebFetch`/`WebSearch` ban).
   - **Zero GitLab pushes by agents** (`pushurl` lock + `git show-ref` check + human-only Phase 8 push).
   - **Zero `HAL-43` echo ([AGENTS.md](AGENTS.md) Rule 6):** agents never read historical transcripts; `rule6_flag` in planner/critic schemas; `AF-E2` scans repo docs, `app/`, `tests/`, `evidence/`, `.orchestrator/`, Playwright DOM text, and extracted PDF text.

---

## 7. `std.md` Contracts & Option A / Option B Profile Split

### Four Machine-Checked `std.md` Contracts ([build-goal.md](build-goal.md#standards-from-stdmd))
| `std.md` Concept | File | Contents & Format | Automated Check |
| :--- | :--- | :--- | :--- |
| **standard** | `standards.md` | Machine-parseable structured table (`ID`, `Version`, `Level: REQUIRED\|RECOMMENDED\|OPTIONAL`, `Rule`, `Enforcer`) covering [AGENTS.md](AGENTS.md) rules 1–9, App Goals 1–6, and active profile invariants. | `std_checks.py` verifies every `REQUIRED` standard has a registered enforcer and passed in the latest CI JSON report. |
| **entry** | `contracts/entries.json` | Every UI route, form/CSV import, print/export action, and `run`/`reset` entrypoint with typed inputs, allowed roles, and frozen `data-testid`s. | `std_checks.py` checks `pytest --collect-only` (`@pytest.mark.ent`) in Tier 1 integration and passing status in Tier 2/3. |
| **layer** | `contracts/layers.json` | Bounded layers (`ui`, `service`, `domain`, `data`, plus profile layers) with allowed/forbidden imports. | AST checker fails if `ui` imports `sqlite3`/`data`, `data` imports `ui`/`service`, any cross-layer import touches `_private` symbols, or `docs/architecture.md` omits any declared layer. |
| **value** | `contracts/requirements.json` | Numbered `REQ-01`–`REQ-N` with `status: active\|deferred`, `priority: must\|stretch`, acceptance criteria, and 4×25% rubric scores. | Planner orders by `must` then descending `value`. Deferred `stretch` items are marked `status: deferred` and listed in `test-report.md`; 100% of `status: active` REQs require passing `@pytest.mark.req` tests. |

### Option Profile Split (`contracts/profile.json` — Decision 1)
Core invariants (App Goals 1–3, 6; `AGENTS.md` Rules 1–9; `AF-E2`; zero personal names; Works Council `< 5` + complementary + single-tech/shift suppression; no per-person/per-bench/per-shift views; `std.md` 4 files; 3-tier CI; 5-artifact evidence pack) hold for **both** options. Profile-specific rules swap cleanly via `contracts/profile.json`:

| Dimension | `option_a` (Bench Guide v3.2) | `option_b` (Station Cards Prototype) |
| :--- | :--- | :--- |
| **Requirements source** | Overview §1 (6-step journey), §3 (schema delta), §5 (failure table) | `R1-01`–`R1-36` from [business_requirements.md](prototype/priority_1/business_requirements.md) + `< 5` suppression delta |
| **Schema** | Bench Guide SQLite `STRICT` schema (Baseline Path 1 or 2) | [prototype/domain-schema.sql](prototype/domain-schema.sql) + `STRICT` / `ALLOWED_SCHEMA` guards |
| **Safety rule (App Goal 5)** | `UNCLASSIFIED` or unverified safety station blocks Bench Card print and renders Stop Card (`BRA-44`, `BRA-45`, `HAL-61`, `HAL-62`) | Hazardous station renders interim card (`HAL-51`) |
| **Zero-AI / no-network (App Goal 4)** | Mandatory (`AF-E4` + G2 runtime isolation) | Default enabled unless `decisions.md` records otherwise |
| **Outputs & demo journey** | 4 pure-Python PDF prints (Bench Card, Stop Card, First-Hour Walk, Change strip), read-only Hollow CSV + `AF-R9` labels, 6-step journey, 2nd-hall DB fixture (`SAN-16`, alone reacting to a described single-hall proof) | 6 halls, 3 languages (`uk`/`en`/`pl`) step-parity check, interim cards, bells/review dates, near-miss PII/shift rejection (`R1-32`), PDF/print outputs, plus explicit Thursday Gate 1 departure disclosure |

*Clarification recorded in `standards.md` on App Goal 2 vs. Works Council (`EIR-33`, `EIR-49`):* Cards and internal operational actions record **role only** (never personal names); **hall-level reports** omit even role fields, showing hall-level counts only with `< 5`, complementary, and single-tech/shift suppression.

---

## 8. Single-Command 3-Tier CI & 5-Artifact Evidence Pack

One command runs verification on Windows and macOS:

```text
python -B -m process.ci [--tier 1|2|3|all|--demo] [--scope worktree|integration] [--release-check] [--emit-evidence]
```

| Mode / Tier | Target Time | Checks Enforced |
| :--- | :--- | :--- |
| **Tier 1 (`--scope worktree`, Phases 2–3 gate)** | `< 5 s` | `check.py` (IDs, headings, links + frozen-knowledge allowlist); `AF-E1` (no retired IDs); `AF-E2` (`HAL-43` zero-echo); `AF-E6` (Rule 5 stakeholder-approval claim linter, distinguishing technical `"JSON schema validated"` wording); `AF-E7` (confirms `tools/offline_prep/` absent or isolated); `std_checks.py --ast-only` (layer & `_private` import boundaries). |
| **Tier 1 (`--scope integration`, Phases 4 & 7)** | `< 8 s` | All worktree checks + `doc_truth.py` (static file-path existence, command syntax/flag check without launching blocking servers, `docs/architecture.md` layer alignment, Rule 8 status headers) + `pytest --collect-only` confirming every active `REQ-*`/`ENT-*` has a registered test marker. |
| **Tier 2 (Unit, DB, Safety, PDF & G2 Isolation)** | `< 30 s` | `AF-E3` positive SQLite **table AND column** allowlist (rejects `elf`/`name`/`shift`/`bench` columns); `AF-E4` explicit AST allowlist (`http.server`, `http.HTTPStatus`, `urllib.parse`, `wsgiref`) & ban (`urllib.request`, `http.client`, `requests`, `httpx`, `aiohttp`, `subprocess`, `os.system`, AI SDKs, external URLs outside W3C/loopback); `AF-E5` mutation harness; profile safety & suppression rules (`AF-R1`–`AF-R9` or Option B rules, incl. `pypdf` PDF text assertions & complementary `< 5` suppression); in-process **G2 runtime socket hook** (whitelisting `127.0.0.1`/`::1` for Windows `socketpair()` while failing any external `connect`/`sendto`/`getaddrinfo` and asserting `127.0.0.1` bind). |
| **Tier 3 (Playwright E2E & Demo Soak)** | `< 90 s` (`3×` on `--release-check`) | Exercises every `ENT-*` and full demo journey against freshly reset/seeded synthetic DB (`http://127.0.0.1:<port>`, `< 240 s`), attaches Playwright **`page.route("**/*", ...)` failing on any non-`127.0.0.1` browser request** (catches CDN/font/script egress) + asserts `Content-Security-Policy: default-src 'self'`, verifies native `run`/`reset` script execution + opposite-OS syntax check, and on `--release-check` runs teardown → clean seed → fresh server → Playwright (`--retries=0`) **3 consecutive times** with zero flakes. |
| **Stage Demo Mode (`--demo`, Step 6)** | `< 15 s` | Fast live-stage proof for Thursday's ~45 s Demo Step 6: runs Tier 1 (`integration`) + Tier 2 + one non-destructive live catch (`check.py` rejecting a synthetic bad ID or `AF-E5` killing a mutant). |

**Auto-Generated Evidence Pack (`evidence/<run-id>/`, promoted & committed to `evidence/latest/` on green RC):**
1. **`test-report.md` & `test-report.json`** — Tier 1–3 counts, 3× clean soak results, `REQ-*` (`active` vs. `deferred`) traceability matrix, and `G2` server + browser isolation proof.
2. **`failure-scenario-matrix.md`** — Failure-scenario table populated live with passing test node IDs and `AF-E5` mutant-kill ratio.
3. **`ai-usage-log.md`** — 9-column engineering log merging automated run telemetry with persistent `evidence/human-signoff.yaml` (`human_check_notes`, `changes_made`, sign-off name/date) plus an **honest "First-Try" summary header** separating planned gates (Decision 1, Curveball edit, RC merge) from unplanned rescue interventions (detected mechanically via git dirty-tree/commit diff between resume checkpoints).
4. **`screenshots/` & `sample-pdfs/`** — Numbered Playwright journey PNGs from Run 3, the actual generated PDF prints, and **PNG renders of every PDF page** (`pypdfium2`/Playwright) for human visual legibility check (`HAL-23`).
5. **`curveball-diff.md`** — Auto-emitted on `--curveball` runs.

---

## 9. Curveball Delta Protocol, Resumability & Resource Caps

### Curveball Handling (Delivery Goal 6 — target ≤ half day)
1. Human commits updated `contracts/*.json` (or `standards.md`) on the base/working branch.
2. Run `python -B -m orchestrator run --curveball --base-run <prev-run-id>` (or `/deliver-curveball` in L3).
3. Orchestrator forks `orc/<new-run-id>/integration` from `orc/<prev-run-id>/integration`, applies the committed contract delta, computes `git diff <last_green_contract_sha>..HEAD -- contracts/ standards.md` (aborting loudly if empty), and saves pre-Curveball REQ/test lists.
4. `planner.md` (Opus) produces a **scoped Delta-Plan**: marks `spine_impacted: true` if schema/entries changed (re-running Spine serially first), marks only impacted WUs `PENDING`, and carries untouched WUs forward as `INHERITED_GREEN` (preserving their merged code).
5. Runs only `PENDING` WUs + updated blind tests, merges, runs dual-lens Opus review on the delta diff, **always runs full Tier 1–3 verification** (zero skipped regressions), and emits `evidence/<run-id>/curveball-diff.md`.

### Resumability, Live Visibility & Circuit Breakers (Delivery Goal 7 & Council Q3)
- `.orchestrator/runs/<run-id>/run-state.json` is written atomically (`tmp` + `os.replace`) on every transition. Resuming runs `git worktree prune`, cleans orphaned worktrees, checks for manual repo edits since last checkpoint (requiring `--intervention-reason` if dirty), skips `GREEN` nodes, and resumes from the failed node.
- `python -B -m orchestrator status` prints phase progress, active worker PIDs, elapsed time, live log file paths (`.orchestrator/runs/<run-id>/logs/<wu>.log`), token counts, API-equivalent USD, and intervention counts.
- **Auth-aware circuit breakers:** Phase 0 detects `ANTHROPIC_API_KEY` vs. OAuth subscription seat.
  - Always enforced: per-WU turn/wall-clock caps (**25 turns / 10 min** for standard WUs; **40 turns / 15 min** for UI and Blind-Test WUs; **25 turns** per Phase 5 Opus lens), max **2 fix cycles** before `ESCALATED_HUMAN`, and 429 exponential backoff.
  - On API keys: hard `--max-budget-usd` (**$50 build + $15 Curveball = $65 total**, soft warn 70%, per-WU $4.00). On OAuth seats: USD logged as advisory *"API list-price eq."* while turn/time/429 caps act as primary breakers (overridable via `--budget-usd`).
  - One named **Run Owner** in `decisions.md` holds override/stop authority (every override is logged).

---

## 10. Council Question Defaults & Realistic Tue AM Bootstrap Plan

| Council Question ([build-goal.md](build-goal.md#questions-for-the-council)) | Proposed Default (draft, pending `decisions.md`) |
| :--- | :--- |
| **Q1. T3 Code & existing workflow reuse** | Zero T3 Code at execution time (use T3 Code optionally only while tuning setup). From existing `.claude/workflows/gate1-*.js`: **keep** structured JSON schemas, `rule6_flag`, read-only critique lenses, bounded repair, and deterministic table generation in code; **drop** the custom JS workflow runtime globals (`agent`/`parallel`/`phase`) in favor of portable Python stdlib + `claude -p`. |
| **Q2. Model roles** | Single-provider Claude `tiered` (`Sonnet 4.6` for Spine, App WUs, Blind Tests, Fixers; `Opus 4.6` for Planner and dual Read-Only Reviewers). Optional manual 10-min cross-vendor RC diff check at Phase 8, logged in `evidence/human-signoff.yaml`. |
| **Q3. Budget & stopper** | Auth-aware caps ($50 build + $15 Curveball on API key; turn/wall-clock/429 caps on OAuth); automated circuit breaker + named Run Owner in `decisions.md`. |
| **Q4. Extra evidence pack** | Ask a mentor Tue AM whether organisers expect a specific template or GitLab artifact path; our 5-artifact pack is extensible. |
| **Q5. VPN + GitLab pushers** | Name two teammates in `decisions.md` and run a **Tuesday dry-run VPN GitLab push/read check** (plus one Windows + one macOS clean-directory `run`/`reset` check before Thursday). |
| **Q6. `std.md` scope** | Confirm Monday night with the teammate who requested `std.md` that the 4 machine-checked files in §7 cover what they want. |

**Realistic Tuesday Morning Bootstrap Plan (~3.5–4.5 person-hours; ~2.5 h clock time with 2 devs in parallel; hard Tue 12:00 checkpoint to start Phase 2 Spine):**
- **Parallel Track A (Dev 1, ~2.0–2.5 h):** `decisions.md` + `standards.md` + `contracts/*.json` + baseline link/`.gitattributes`/BMAD-quarantine commit + `process/` CI checkers (reusing `09446be:process/*` under Baseline Path 2 cuts ~1.5 h).
- **Parallel Track B (Dev 2, ~2.0–2.5 h):** `orchestrator/` (~400 LOC stdlib: `claude_cli.py`, `worktree.py`, `runner.py`, `__main__.py`, `empty-mcp.json`) + 5 `.claude/agents/*.md` + 4 `.claude/commands/*.md` + Phase 0 5-point smoke test.
- **Fallback stop-clock:** If Track B slips past Tuesday 12:00, start Phase 1–2 immediately in L3 interactive Claude Code backed by Track A's `process/ci.py` gates, and finish L4 automation in parallel for Wednesday's Curveball & RC soak.

---

## 11. Critic Audit Log (What Independent Critics Caught & Fixed in This Draft)

Two fresh-context, read-only critic subagents audited v1 of this document before revision:

| Critic | Key Defects Caught in v1 | Fixed in v2 Above |
| :--- | :--- | :--- |
| **Claude Code Reproducibility Critic** | (1) `AF-E2` digests & Option A 25-table schema absent from cutoff (`cleanup/redundant-files`); (2) `claude -p` missing `--permission-mode`, `--strict-mcp-config`, `--disable-slash-commands`, and `Skill` ban against 42 orphaned BMAD skills; (3) Tier 1 deadlocked Phases 2–3 (`std_checks` needing passing tests + `doc_truth` running blocking `run.*`); (4) L3 `.claude/worktrees/` collided with L4 external worktrees; (5) `PyYAML` broke stdlib claim & `.venv`/Playwright bootstrap missing; (6) `blind-tester` saw `app/` on disk; (7) OAuth `total_cost_usd` vs. quota caps; (8) Windows CRLF/`.cmd`/`D:` hardcode & single 15-turn Opus review bottleneck. | Added explicit Baseline Path 1 vs. 2 (§1); locked mandatory `claude -p` isolation flags + `empty-mcp.json` (§6); split Tier 1 `worktree` vs. `integration` (§8); unified L3 commands on Python primitives (§1, §2); switched `contracts/` to pure JSON + Phase 0 `.venv`/Playwright preflight (§2, §4); physical `app/` strip in Phase 3 blind-test worktree (§4, §5); auth-aware caps (§9); `.gitattributes` renormalize + dynamic worktree root + 2 parallel 25-turn Opus lenses (§4, §6). |
| **Judge & Build-Goal Auditor** | (1) Unrealistic 2 h Tue AM estimate; (2) Option A hardcoded in 14 places despite claiming option-agnostic; (3) `opus-only` & Opus-in-Spine broke Goal 4; (4) `knowledge/` + `prototype/` (`decisions.md#to-confirm`) broke Day-0 links; (5) in-process socket hook missed browser CDN/font egress; (6) `AGENTS.md` Rule 5 (`Recommended`) & Rule 9 (`#L96-L106` anchors) slips inside this doc; (7) `HEAD`-only check missed `git push`/`git tag`; (8) Curveball `git diff` empty after commit & missed Spine impact; (9) RC tagged before human sign-off; (10) Demo Step 6 needed `< 15 s` `--demo` mode + visual PDF PNG check + WU-4 split. | Updated to realistic 3.5–4.5 person-hours + Tue 12:00 fallback (§10); added explicit `option_a` vs. `option_b` profile split (§7); locked Spine to Sonnet & demoted `opus-only` to waived fallback (§5); defined Day-0 link policy + `## To confirm` (§3); added Playwright `page.route` + CSP egress check (§8); fixed Rule 5/9 wording & anchors + `SAN-16` Rule 3 limit; added `pushurl` lock + full `git show-ref` check (§6); fixed Curveball `--base-run` diff + `spine_impacted` (§9); moved RC tag after `human-signoff.yaml` check (§4, §8); added `--demo`, PDF PNG renders, and WU-4/WU-5 split (§4, §8). |
