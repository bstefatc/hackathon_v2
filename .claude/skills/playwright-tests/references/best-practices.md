# Playwright quality rules and antipatterns

| Prefer | Avoid |
| --- | --- |
| `getByRole`, `getByLabel`, scoped user-visible locators; explicit test IDs for stable contracts | XPath, DOM chains, fragile CSS/classes, arbitrary `.nth()` or `.first()` to mask ambiguity |
| `await expect(locator).toHaveText(...)`, `toBeVisible()`, `toHaveURL()`; locator auto-wait | Fixed sleeps (`waitForTimeout`), immediate boolean assertions on changing DOM, arbitrary timeout increases |
| Independent tests and deterministic fixtures, unique data, clean role/session boundaries | Shared mutable singleton pages, ordered tests, using one test's output as another's prerequisite |
| Exact status/error codes and meaningful response fields; read-back and unchanged state on rejected writes | `expect(response.ok()).toBeTruthy()` as the only oracle, snapshots of whole volatile payloads, assertions against input mocks |
| Real app/backend for the risk under test; controlled third-party boundaries when necessary | Mocking the behaviour being tested, testing private implementation, relying on live external services |
| Existing config and small composable helpers; parameterize equivalent inputs with readable names | New framework for each feature, copy-pasted flows, mega-tests and exhaustive UI permutations |
| Trace/screenshots on failure via existing config, actionable failure messages | Log-only checks, swallowed errors, `.skip`/`.only`, forced clicks or retries used to hide product defects |

## Review before reporting
- The architecture acceptance in [architecture.md](architecture.md) is mandatory, including for one new or refactored spec. Verify actual imports and helper responsibilities, not directory names alone. No raw selectors/browser actions, HTTP endpoint calls/paths or inline domain datasets in specs; keep business assertions visible in specs.
- Each spec traces to a requirement, case, or labeled code-derived risk, has a meaningful name, and a business assertion that would fail on regression.
- Locators and endpoints are backed by source or a running test environment. Test real observable behaviour, not CSS implementation or HTTP status alone.
- Auth state and secrets are not committed; synthetic test records only. Use test/local environments, clean up scoped records even on failure, and never run destructive requests against production.
- UI flows are small, API handles contract/error matrices and data setup, lower-layer tests handle pure rules. Existing reliable coverage is reused, not duplicated without a distinct integration risk.
- Report actual execution outcomes, including setup failure, flaky, skipped or not run. Do not rewrite an oracle to match a bug.

References: [Best practices](https://playwright.dev/docs/best-practices), [Locators](https://playwright.dev/docs/locators), [Isolation](https://playwright.dev/docs/browser-contexts), [API testing](https://playwright.dev/docs/api-testing), [Writing tests](https://playwright.dev/docs/writing-tests).
