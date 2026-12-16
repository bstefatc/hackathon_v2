# QA workflow extension

## Install

Merge these files into the existing project's `.claude/` directory. The archive root matches the original upload (`agents/`, `commands/`, `skills/`, etc.). The minimal patch is for a clean original installation. If the earlier QA extension was already applied, overlay the complete revised ZIP to restore all original agents and skills. Only `commands/entry.md` changes from the original; no existing agents, skills, settings or permissions change.

## Run

| Command or request | Behaviour |
| --- | --- |
| `/entry` | Existing full build, then test design → Playwright API/UI gap coverage → verify → review → deliver. |
| `/entry change` | Existing incremental build, then QA for the Impact IDs and touched behaviours; preserve previous case IDs and unrelated tests. |
| `/entry build` | Original build-only behavior; use `/entry qa` for the extra QA phase. |
| `/entry qa` | Refresh QA on the existing built harness app, without cleaning/rebuilding it. Ends with the existing verify gate; product failures can be addressed via `/entry review`. |
| `/test-cases Design cases for docs/checkout.md and src/checkout` | Standalone design; no previous phases or harness required. |
| `/test-cases Review this ticket and git diff; save cases to qa/checkout.md` | Standalone design from text, files, diffs or existing code. |
| `/playwright-tests api Cover authorization gaps in src/routes/orders` | Standalone HTTP API automation based on code and available requirements. |
| `/playwright-tests ui Cover checkout using qa/checkout.md` | Standalone browser automation using a case file. |
| `/playwright-tests both refactor tests/api tests/ui` | Restructure selected existing specs without adding cases or changing their assertions. |
| `/playwright-tests both Cover this feature; generate only, do not run` | Generate without executing, explicitly mark not run. |
| `Use the test-designer agent to design cases from this ticket and the relevant code.` | Explicitly delegate to the agent in an isolated context. |
| `Use the playwright-generator agent to automate the API and UI gaps in qa/checkout.md.` | Explicitly delegate automation without starting `/entry`. |

Use natural language for scope and output preferences. The skill parameters are not a rigid CLI grammar. A catalog is optional for standalone automation; if supplied, keep its IDs. If no repository is available, design cases from the supplied data and report unverified assumptions; automation can return grounded drafts but must not invent missing endpoints or selectors.

## Why two agents, not three or four?

`test-designer` owns test design and traceability. `playwright-generator` owns both API and UI automation so one agent can choose the right layer, reuse fixtures and avoid duplicate end-to-end coverage. Each preloads one small skill; detailed guidance is in references read on demand. All six existing agent files and all existing skills, including `subagent-driven-development`, remain byte-for-byte unchanged. That original orchestration skill is loaded by `/entry` as before; neither QA skill depends on it when used standalone. The new agents use the `sonnet` model alias at medium effort; existing models are unchanged.

## Handoff

```text
spec → plan → build (existing test-first slices)
                    ↓
              test-designer
              output/qa/test-cases.md
                    ↓
              playwright-generator
              app/frontend/e2e/ + output/qa/automation.md
                    ↓
              harness/verify.py
                    ↓
              review → bounded existing fixes → deliver
```

The catalog distinguishes existing coverage, candidates, manual, deferred, blocked and retired cases. Automation maps cases and REQ IDs to actual specs and execution outcomes. Design counts never count as executed tests. No fixed test count is requested: for example, if pytest already proves a rule's input partitions, add a Playwright API test only for an additional real-HTTP risk, and a UI test only for a distinct user-visible workflow or integration risk.

## Mandatory Playwright architecture

The generator must explicitly read the architecture reference before editing and inspect changed specs/helpers before completion. UI specs use page objects backed by dedicated locator modules; API specs and UI HTTP setup use resource controllers; scenario data and payloads live in data modules. Steps, fixtures and utils are used when justified. Existing test root and discovery contracts take precedence over folder naming, not responsibility separation. The automation report includes architecture PASS/BLOCKED/NOT_APPLICABLE with paths and separate execution results; this is a required self-review, not a new automated linter. A green test run does not override an architecture blocker. For generated tests that already violate the structure, use the scoped `refactor` invocation above, then check titles, case IDs, assertions, discovery and execution before accepting changes.

## Integration check in the real project

The supplied archive is the Claude configuration only. It does not contain `entry.prompt.md`, `harness/verify.py`, `harness/gates.py`, `harness/budget.py`, the app, or externally linked `.agents/skills` targets. Existing relative symlinks are preserved. No full harness or Claude runtime execution was possible while preparing this update.

Before relying on the extension in CI or unattended runs:

1. Confirm the Constitution permits additional behavioural Playwright specs in `app/frontend/e2e/`. Keep its stack, server, reset and tagging conventions.
2. Run `/entry qa` on a disposable working copy of a built app. Inspect the catalog and mapping. Verify Playwright's actual invocation in `harness/verify.py` collects and executes new API/UI specs, preserves both viewport screen checks and includes their outcomes in the test report. If the harness filters out new specs, QA must report blocked; adapt the harness explicitly in the actual project rather than weakening verification.
3. Confirm `harness/budget.py` accepts the new agents and QA log phases, and `harness/gates.py deliver` accepts the separate QA report section. The existing phase-table shape and script interfaces are intentionally unchanged.
4. Check a scoped `/entry change` retires/updates affected cases, does not alter unrelated tests, and reruns the regression suite. Confirm a second `/entry qa` does not duplicate tests.
5. Try one standalone design request with only a ticket, and a standalone automation request with code but no catalog. Check no harness dependency, no invented behaviour, and accurate not-run/blocked reporting.

## References

- Claude Code: [skills](https://code.claude.com/docs/en/skills), [subagents](https://code.claude.com/docs/en/sub-agents).
- Test design: `skills/test-cases/references/` (ISTQB techniques, risk selection and catalog format).
- Playwright: `skills/playwright-tests/references/` (official docs links, lean architecture, good practices, antipatterns and API/UI patterns).
