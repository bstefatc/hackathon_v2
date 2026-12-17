# Playwright architecture — mandatory project contract

This contract applies to every new or edited behavioural API/UI spec, even a single test, in generation and refactor mode. Do not waive responsibility separation because a suite is small or an existing spec mixes responsibilities. This is our project convention, not a Playwright requirement. Preserve explicit user constraints and runner contracts; report a concrete conflict as blocked instead of silently bypassing the architecture.

## Layout

```text
<existing test root>/          # the testDir of the Playwright config
  specs/
    api/                      # HTTP scenarios only (*.spec.ts)
    ui/                       # browser scenarios only (*.spec.ts)
  controllers/                # thin typed API endpoint clients by resource
  locators/                   # feature-scoped locator factories
  pages/                      # page and component objects
  steps/                      # meaningful multi-action business workflows
  data/                       # scenario datasets, payload builders, seed inputs
  fixtures/                   # lifecycle, auth, role contexts, setup and cleanup
  utils/                      # domain-independent helpers
```

Keep the current test root, installed stack and runner. Prefer `specs/api/` and `specs/ui/` for new layout if discovery permits. Existing `api/` and `ui/` spec-only paths are valid equivalents if runner constraints or established discovery require them; likewise an existing dedicated API client/page/data layer with another name is valid if it satisfies the contract (here the controllers are the `*.client.ts` files of `api/`). Do not create a parallel layer merely to rename it. An explicit scoped migration may move specs after verifying discovery, title/tag preservation and references. Leave screen checks and other suites where they are. Never create empty folders or placeholder files: UI always requires locators and pages; API calls always require controllers; domain test data always belongs in data/builders; steps, fixtures and utils are added or reused when they have real responsibilities, not to pad the tree.

## Responsibilities (MUST)

| Layer | Owns | Must not own |
| --- | --- | --- |
| specs | scenario names, case/REQ IDs, arrange/act/assert, selected datasets and explicit business assertions | raw selectors, Page interactions, raw HTTP requests/routes, inline domain payloads or seed datasets, helper implementations |
| locators | named factories returning Playwright Locator objects, scoped by page/component | actions, workflows, assertions |
| pages | Page-backed page/component objects; navigation, user actions, observable locators/getters delegated to locator factories | inline selector construction, scenario-specific data, HTTP setup, hidden business assertions |
| controllers | resource-specific API classes or typed modules receiving APIRequestContext, endpoint paths, verbs, parameters and request serialization; return response/data for both success and failure | business assertions, implicit success checks, swallowed errors, browser interactions |
| steps | multi-action business flows using pages/controllers (when needed) | raw selectors, raw HTTP, hidden business oracles, one-line aliases for every page method |
| data | named synthetic scenario records, valid/invalid/boundary payloads, expected datasets and builders for isolated records | network/browser calls, production credentials or mutable shared state |
| fixtures | test.extend or existing lifecycle fixtures, context/auth isolation, setup/cleanup via controllers/builders, page/controller injection where useful | duplicated scenario assertions, hidden dependencies between tests |
| utils | small domain-independent functions | business workflows, endpoint routes, page selectors, generic framework engines |

- UI spec: call page/step methods and use `expect(pageObject.observableLocator)` with web-first assertions. `getByRole`, `getByText`, `getByTestId`, `locator`, XPath/CSS and locator chaining that identifies UI elements belong in locator modules, even for one use. Page objects consume factories; no raw clicks/fills/goto in specs. Native Playwright assertions on page URL or response are fine.
- API spec: call a controller method, assert exact status and meaningful body/state in spec. No `request.get/post/put/patch/delete/fetch`, endpoint strings or ad hoc HTTP wrappers in specs. UI API setup/cleanup also uses controllers. Controllers may accept request parameters and return raw APIResponse so negative tests remain observable. Context creation/disposal belongs to fixture/setup code, not controllers.
- Import domain payloads, scenario values, parameterized rows and expected datasets from data modules; no inline domain objects/arrays/seed literals in specs, pages, controllers or steps. Simple HTTP status codes, counts, boolean expectations and concise standalone assertion literals may remain in specs to keep the oracle readable. Runtime IDs from responses, small parameter binding and options objects are not hardcoded test datasets. Keep case-specific data selection explicit; don't hide expected results in the implementation under test.
- Specs -> fixtures/steps/pages/controllers/data; fixtures/steps -> pages/controllers/data; pages -> locators; lower layers -> utils/types as needed. No helpers importing specs, cyclic dependencies, giant base classes, generic command engines or speculative wrappers. A page object or controller with one meaningful action is sufficient.

## Mandatory architecture acceptance (before and after generation)

1. Before editing, read this entire contract, inspect target test root, config/scripts, relevant helpers and affected existing specs; identify exact destination files per applicable layer. If existing code violates the contract, reuse only compliant responsibilities or extract the affected helpers in scope; do not copy the antipattern.
2. After editing, reopen every new/changed spec and its direct helper files. Inspect for raw selectors/actions, raw HTTP/routes, inline domain data, missing required page/locator/controller/data layers, inverted dependencies and hidden assertions. Check that helpers actually are imported/used, not empty scaffolding. Inspect affected diff, not just file names.
3. Fix violations before completion. If a violation cannot be resolved within scope or explicit constraints, record its file/line, reason and needed follow-up; set architecture BLOCKED. Passing tests do not waive this check. For zero new tests, report NOT_APPLICABLE only if no specs were changed and no refactor was requested.
4. Report `Architecture: PASS | BLOCKED | NOT_APPLICABLE` separately from discovery and execution. For each applicable layer, list evidence paths and what was checked; mark optional/irrelevant layers N/A with reason. A self-review is not an automated lint gate; do not claim one was run unless it exists and ran.

## Runner contract

Reuse pinned Playwright, testDir/testMatch/project filters, package scripts, reporters, environment, startup/reset and REQ tags. No dependency upgrades, parallel config or runner changes by default. Keep API tests browser-independent; run once per relevant project where supported, preserve existing viewport screen checks and document unavoidable duplication. Prove discovery with `--list` and execute targeted, then regression tests unless generation-only was requested. Report a runner that does not collect the new specs as a blocker instead of changing it to force green. Isolate synthetic records and clean up scoped writes; follow established safe worker policy if isolation is unavailable.

In this repository (a root `package.json` with a `test:qa:local` script):

- **Discovery:** `npx playwright test --list <files>`. It sends nothing and ends with `Total: <n> tests in <m> files`.
- **Execution:** `npm run test:qa:local -- <files, or --grep TC-nnn>`, and without arguments the whole suite. It seeds a temporary database, starts the app on free ports and removes both, so the tests may write. It is the only way to run tests here: `npx playwright test` without `--list` goes to a deployed demo that other people use.
- **Exit code:** 0 passed; 1 a test failed or none was found; 2 the app did not start, so nothing ran: report `blocked` with the printed reason; above 128 the run was interrupted.
- **A spec that changes data for good** is named `*-writes.spec.ts`, which makes it run after the specs that expect the seeded data, and uses the `isolatedServer` fixture or one built on it. Data that the test restores itself needs neither.

Elsewhere, use the project's documented local or test command. If the only target is shared or production, report the execution as blocked.

References: [Page object models](https://playwright.dev/docs/pom), [Locators](https://playwright.dev/docs/locators), [API testing](https://playwright.dev/docs/api-testing), [Fixtures](https://playwright.dev/docs/test-fixtures), [Projects](https://playwright.dev/docs/test-projects), [Configuration](https://playwright.dev/docs/test-configuration).
