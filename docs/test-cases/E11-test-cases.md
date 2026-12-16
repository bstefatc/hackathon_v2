# E11 test cases: login, roles and go-live gates

> **Status:** draft by Claude Code (test-cases skill) for Maksym Dragomyrov, 16 December 2026. Not reviewed by the team. Conventions, evidence paths (`BE`, `FE`) and caveats: [README](README.md).

**Scope:** [E11 stories](../stories/E11-login-roles-and-go-live-gates.md), FR-AUTH-01 to 06, §8 permissions. The go-live gates and non-functional checks (NFR-01 to 15) are in [non-functional-test-cases.md](non-functional-test-cases.md); the Works Council gate for real answers is [E6](E6-test-cases.md) TC-051.

| ID | Source / risk | Pri | Technique | Layer | Preconditions / data | Action | Expected result | Disposition / evidence |
|---|---|---|---|---|---|---|---|---|
| TC-001 | FR-AUTH-01, FR-AUTH-03; open pages with no session | P0 | EP | api+ui | No token, an invalid token | Call any `/api` route; open any app URL | 401 `UNAUTHENTICATED`; the UI shows the role picker | covered: `BE/test_session.py::test_missing_token_401`, `::test_invalid_token_401`; `FE/pages/RolePicker.test.tsx` (route without a session) |
| TC-002 | FR-AUTH-02, PERM-01/08–13; wrong role sees data | P0 | DT | api | S, HA, HR, T, E × halls, cards, positions, guide, report, questionnaire, requests | GET each page as each role | Only the allowed cells in §8 return 200; the rest return 403 `FORBIDDEN_ROLE`. Report row: see [E10](E10-test-cases.md) TC-091 | covered: `BE/test_roles.py::test_role_matrix_reads`, `::test_technician_sees_only_requests`, `::test_seasonal_elf_refused_everywhere`; `FE/lib/roles.test.ts` |
| TC-003 | FR-AUTH-03; redirect | P1 | DT | ui | Logged in as T, then as E, then as HR | Open a hall page, or another hall's page | T lands on Requests, E on the questionnaire, HR back on own hall | covered: `FE/components/RequireRole.test.tsx` (3 tests) |
| TC-004 | FR-AUTH-04, NFR-04; a name or time kept behind the screen | P0 | Review | api | One login | Inspect the session row, and the response to `POST /api/session` | Only token and role id are stored; no name or login time | covered: `BE/test_session.py::test_session_row_holds_only_token_and_role`; `BE/test_privacy_schema.py::test_no_forbidden_columns` |
| TC-005 | FR-AUTH-05; shared PC left open | P1 | ST | api+ui | Logged in as HR | Press Log out; reuse the old token | Token gives 401; the picker shows; no role switcher in the header | covered: `BE/test_session.py::test_delete_session_invalidates_token`, `::test_logout_then_old_token_401`; `FE/components/Shell.test.tsx` (3 logout tests) |
| TC-006 | PERM-01/09/11, FR-AUTH-02; cross-hall access | P0 | EP | api | HR of Electronics; a station in another hall | Read a card, positions, guide or notes there; write a note, revision or guide answer there | 403 `FORBIDDEN_ROLE`; state unchanged | covered: `BE/test_halls.py::test_hall_responsible_only_own_hall`; `BE/test_cards_read.py::test_hall_responsible_cannot_read_other_hall_card`; `BE/test_notes.py::test_hall_responsible_note_other_hall_403`; `BE/test_revision.py::test_revision_hall_responsible_outside_electronics_403`; `BE/test_guide_read.py::test_guide_read_scope` |

## Questions / deferred risks

- G-04: no login role can leave a note as PERM-06 is written. Case in [E8](E8-test-cases.md) TC-007.
- G-79: start pages of four of the five roles, and session length, are not stated. TC-003 asserts the prototype's start pages only; no session-expiry case.
- US-11.1: failure and lockout behaviour is not stated (the demo has no password).
- DQ-24, FR-AUTH-06: how a role is proved and who grants it; a written decision, not behaviour. No case until decided.
- DQ-02, DQ-03, G-07: the permission matrix is not final for the station role, who may file, and the waiting list scope. See [E3](E3-test-cases.md) TC-024 and TC-030.
