# Non-functional test cases

> **Status:** draft by Claude Code (test-cases skill) for Maksym Dragomyrov, 16 December 2026. Not reviewed by the team. Conventions, evidence paths (`BE`, `FE`) and caveats: [README](README.md).

**Scope:** `docs/requirements.md` §11, NFR-01 to 15, and the atomicity of every write. These cases cut across epics, so they are kept apart from E1 to E11. Printing on paper (NFR-09) is [E2](E2-test-cases.md) TC-014.

| ID | Source / risk | Pri | Technique | Layer | Preconditions / data | Action | Expected result | Disposition / evidence |
|---|---|---|---|---|---|---|---|---|
| TC-092 | NFR-02/03; outside calls | P0 | Error guessing | integration | Run every operation | Watch outbound traffic; scan the build | No outbound call; no HTTP client import; the build has no external host; no core-system config | covered: `BE/test_infra.py::test_no_outbound_network_during_operations`, `::test_server_imports_no_http_client`, `::test_no_core_system_config_keys`; `FE/build.test.ts` |
| TC-093 | NFR-04, NFR-05; tracking and log contents | P0 | Review | integration | A failing request | Read schema and logs | No per-elf, bench or shift field; no access log; logs hold no token or body | covered: `BE/test_privacy_schema.py::test_no_forbidden_columns`; `BE/test_infra.py::test_access_log_disabled`, `::test_unhandled_error_logs_no_token_or_body` |
| TC-094 | Atomicity across confirm, revision, filing | P0 | EG | integration | A fault after status change | Confirm; save; file | Card, history and request all unchanged | covered: `BE/test_atomicity.py` (4 tests); `BE/test_select.py::test_select_is_one_write` |
| TC-095 | NFR-08; too many clicks | P2 | Scenario | ui | Confirm, select, record | Count the clicks | At most 2 per action. Whether choosing the elf counts toward Select's total is unclear (3 steps today) | candidate: Confirmed requirement; ambiguous count |
| TC-096 | NFR-14; browser and printer | P1 | Scenario | manual | The hall-office browser and printer | Run [TC-014](E2-test-cases.md) on them | None is named, so nothing to test | blocked: NFR-14 |

## Questions / deferred risks

- NFR-08: does choosing the elf from the dropdown count as a click? Decide before automating TC-095.
- NFR-05, G-80: no technical log specification and no retention period, so only TC-093's absence checks are possible.
- NFR-01, NFR-03, US-11.6, G-01: "no station-side screen or phone flow" and "reachable only inside NPE's network" have no behaviour to test beyond TC-092; reachability is IT's call.
- NFR-06, NFR-07, NFR-12, NFR-13, NFR-15, FR-AUTH-06: written decisions (cost, hosting, support, ownership, retention, role holder, IT and hall split), not behaviour. DQ-32, DQ-28, DQ-24.
- NFR-11, DQ-33: pilot scope and months. A plan, not a test.
- NFR-10, FR-QST-09: the Council gate is [E6](E6-test-cases.md) TC-051.
