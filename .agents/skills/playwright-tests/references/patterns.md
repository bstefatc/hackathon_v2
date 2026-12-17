# API and UI patterns

These are patterns, not ready-to-run tests. Substitute only routes, selectors, role setup and expected outcomes supported by the target repository/requirements.

## API
- Put endpoint routes and HTTP calls in a resource-specific controller receiving `APIRequestContext`. Import named scenario payloads from data modules. Specs call the controller and assert response/status/body and any read-back. A generic `support/api.ts` transport alone is not a resource controller; reuse it underneath controllers if useful.
- Use `test` and `expect` from the existing fixture entry point (or `@playwright/test`), `request` or an isolated `APIRequestContext`. Set `baseURL` from config; reuse auth helpers. Separate contexts for anonymous/allowed/denied roles; don't accidentally inherit an authorized cookie jar. Dispose manually created contexts.
- Arrange unique records using supported fixtures/API; act using the endpoint under test; assert exact documented status and relevant response/error fields. For mutations, read back state; for denied/invalid writes, verify no side effects. Include schema assertions only as strong as the real contract (reuse an existing validator if available).
- Parameterize input partitions or role cases with descriptive titles and IDs. Test only feasible combinations; don't duplicate every business-rule branch covered by trustworthy integration tests.
- Clean up using supported test-only helpers or scoped API calls; don't introduce a reset endpoint in production code. If data cannot be isolated safely, report the limitation.

## UI
- Put locator factories in dedicated feature locator modules, even for one spec. Page objects consume these factories, expose actions and observable Locators. Specs call page/step actions and assert observations; import domain datasets from data. No inline `page.getByRole`, `page.locator`, direct page clicks/fills or raw HTTP setup in specs.
- Arrange data via existing fixtures or API when setup is not the behaviour being tested. Exercise the critical action through the browser; assert visible outcome, navigation, error/feedback and persisted state when the risk calls for it. Never bypass the UI for the very action under test.
- Page object actions use real `Page` and `Locator` instances; business assertions remain visible in the spec. Use accessible roles/names and confirmed test IDs. Scope repeated controls to the correct region or row.
- Use web-first assertions and condition-based waiting; register response/download listeners before the action when they are genuinely needed. Avoid arbitrary network-idle waits.
- Keep existing viewport/screen checks separate from behavioural journeys. Test a mobile-specific interaction only when there is a distinct risk, not to multiply coverage counts.

## Traceability and execution
- Title a new test for a story `US-X.Y FR-<AREA>-nn: [TC-nnn] <behaviour>`, with the `FR-*` or `NFR-*` ID the case proves, or `US-X.Y: [TC-nnn] <behaviour>` when the case proves none. Without a story, follow the suite's own convention (here `<requirement ID>: [TC-nnn] <behaviour>`). Code-derived cases get no requirement ID.
- Existing titles stay as they are, whatever their format.
- Discovery (`--list`) proves collection, not execution. A successful targeted run proves only the selected tests.
- Mapping example: `TC-001 | REQ-actual | api/foo.spec.ts :: <title> | passed | <command / report>`; use real IDs and paths. Keep outcomes distinct: passed, failed, flaky, not run, blocked, or already covered (with existing evidence). Manual/deferred cases remain visible in the catalog.

References: [API testing](https://playwright.dev/docs/api-testing), [APIRequestContext](https://playwright.dev/docs/api/class-apirequestcontext), [Locators](https://playwright.dev/docs/locators), [Fixtures](https://playwright.dev/docs/test-fixtures).
