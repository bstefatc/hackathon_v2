import { test, expect } from '../../fixtures';
import {
  ACCESS_AT_OTHER_HALL,
  ACCESS_AT_OWN_HALL,
  CROSS_HALL_NOTE,
  FORBIDDEN_ROLE,
  HALL_RESPONSIBLE,
  HALL_SCOPED_PAGES,
  LOGIN_ROLES,
  NO_SESSION_HEADERS,
  OTHER_HALL_STATION,
  OWN_HALL_STATION,
  SANTA,
  SESSION_KEYS,
  SESSION_ROLE_KEYS,
  UNAUTHENTICATED,
} from '../../data/e11-login-roles';
import { WRITE_BODY } from '../../data/e9-guide';
import { NEW_STEPS } from '../../data/e4-revisions';
import { pageTargetAt, readsOf } from '../../steps/access.steps';
import { readCard } from '../../steps/card.steps';
import { guideAt } from '../../steps/guide.steps';
import { notesAt } from '../../steps/note.steps';

// Oracle: docs/test-cases/E11-test-cases.md (TC-001, TC-002, TC-004, TC-005, TC-006); docs/requirements.md FR-AUTH-01 to
// FR-AUTH-05, PERM-01, PERM-08 to PERM-13, EC-03. Every case here only starts and ends sessions, reads, or sends a write that is
// refused before anything is stored, so all of them are safe on the shared demo server. Screen halves of TC-001 and TC-005,
// and TC-003, are in specs/ui/e11-login-roles.spec.ts.
// Not asserted here:
//  - TC-004 asks to inspect the session row. The table is not reachable over HTTP: the two keys of the row are asserted by
//    BE/test_session.py::test_session_row_holds_only_token_and_role and BE/test_privacy_schema.py. This file asserts the part
//    a client sees: the answers to POST and GET /api/session hold the token and the role, no name and no login time.
//  - TC-002 leaves the report out (PERM-12 includes the halls administrator and the own hall responsible, the prototype is
//    Santa-only: E10 TC-091, an oracle conflict to decide). Notes, guides and the questionnaire follow the prototype where
//    PERM-07, PERM-11 and PERM-08 leave Santa and the halls administrator open (DQ-02, G-04).
//  - TC-006 "write a guide answer there": no question can exist at a station of another hall (only the hall responsible of
//    its own hall records one), so there is nothing to answer; recording a question is the guide write that is refused.

test.describe('TC-001 no session: every route refuses', () => {
  for (const { name, headers } of NO_SESSION_HEADERS) {
    test(`FR-AUTH-01: [TC-001] a request with ${name} to any page's data is refused with 401 UNAUTHENTICATED`, async ({
      hallsApi,
      pagesApiWith,
    }) => {
      const target = await pageTargetAt(hallsApi, OWN_HALL_STATION);

      const reads = await pagesApiWith(headers).readPages(target);

      expect(reads.map((read) => read.page).sort(), 'every page was read').toEqual(Object.keys(ACCESS_AT_OWN_HALL).sort());
      for (const read of reads) {
        expect(read.status, `${read.page} with ${name}`).toBe(UNAUTHENTICATED.status);
        expect(read.code, `${read.page} with ${name}`).toBe(UNAUTHENTICATED.code);
        expect(read.detail, `${read.page} with ${name}`).toBe(UNAUTHENTICATED.detail);
      }
    });
  }

  test('FR-AUTH-01: [TC-001] ending a session needs a session: DELETE /api/session without a token is refused with 401', async ({
    sessionApi,
  }) => {
    const response = await sessionApi.end({});

    expect(response.status()).toBe(UNAUTHENTICATED.status);
    expect((await response.json()).code).toBe(UNAUTHENTICATED.code);
  });

  test('FR-AUTH-03: [TC-001] the list of roles needs no session, so the picker can show it first: five roles in picker order', async ({
    sessionApi,
  }) => {
    const response = await sessionApi.roles();

    expect(response.status()).toBe(200);
    const roles = (await response.json()) as { id: string; label: string }[];
    expect(roles.map((role) => [role.id, role.label])).toEqual(LOGIN_ROLES.map((role) => [role.id, role.label]));
  });
});

test.describe('TC-002 each role reads only the pages of its set', () => {
  for (const role of LOGIN_ROLES) {
    test(`FR-AUTH-02: [TC-002] ${role.label} gets 200 on the pages of its set and 403 FORBIDDEN_ROLE on every other, at its own hall's station and at another's`, async ({
      hallsApi,
      pagesApiAs,
    }) => {
      const ownHall = await pageTargetAt(hallsApi, OWN_HALL_STATION);
      const otherHall = await pageTargetAt(hallsApi, OTHER_HALL_STATION);
      const pages = await pagesApiAs(role.id);

      for (const [where, target, access] of [
        ['Electronics', ownHall, ACCESS_AT_OWN_HALL],
        ['Woodcraft', otherHall, ACCESS_AT_OTHER_HALL],
      ] as const) {
        const reads = await pages.readPages(target);
        expect(reads.map((read) => read.page).sort(), `${where}: every page was read`).toEqual(Object.keys(access).sort());
        for (const read of reads) {
          const allowed = access[read.page].includes(role.id);
          expect(read.status, `${role.label} reads ${read.page} (${where})`).toBe(allowed ? 200 : FORBIDDEN_ROLE.status);
          if (!allowed) expect(read.code, `${role.label} reads ${read.page} (${where})`).toBe(FORBIDDEN_ROLE.code);
        }
      }
    });
  }
});

test.describe('TC-004 a login keeps the role and nothing about the person', () => {
  for (const role of LOGIN_ROLES) {
    test(`FR-AUTH-04: [TC-004] the answers to starting and reading a session as ${role.label} hold the token and the role, with no name and no login time`, async ({
      sessionApi,
    }) => {
      const started = await sessionApi.start(role.id);

      expect(started.status()).toBe(200);
      const body = await started.json();
      expect(Object.keys(body).sort(), 'keys of the answer to POST /api/session').toEqual(SESSION_KEYS);
      expect(Object.keys(body.role).sort(), 'keys of its role').toEqual(SESSION_ROLE_KEYS);
      expect(body.role.id).toBe(role.id);
      const read = await sessionApi.me({ Authorization: `Bearer ${body.token}` });
      expect(read.status()).toBe(200);
      expect(Object.keys(await read.json()).sort(), 'keys of the answer to GET /api/session').toEqual(SESSION_ROLE_KEYS);
    });
  }
});

test.describe('TC-005 logging out ends the session', () => {
  test('FR-AUTH-05: [TC-005] after DELETE /api/session the old token gives 401 on the session and on a second logout', async ({
    sessionApi,
    login,
  }) => {
    const headers = await login(HALL_RESPONSIBLE);
    expect((await sessionApi.me(headers)).status(), 'the token works before').toBe(200);

    const ended = await sessionApi.end(headers);

    expect(ended.status()).toBe(204);
    const reused = await sessionApi.me(headers);
    expect(reused.status(), 'the old token is refused').toBe(UNAUTHENTICATED.status);
    expect((await reused.json()).code).toBe(UNAUTHENTICATED.code);
    expect((await sessionApi.end(headers)).status(), 'a second logout with it is refused').toBe(UNAUTHENTICATED.status);
  });

  test('FR-AUTH-05: [TC-005] a token that was logged out opens none of the pages, and the other session of the same role stays open', async ({
    hallsApi,
    sessionApi,
    login,
    pagesApiWith,
  }) => {
    const target = await pageTargetAt(hallsApi, OWN_HALL_STATION);
    const ended = await login(HALL_RESPONSIBLE);
    const other = await login(HALL_RESPONSIBLE);
    await sessionApi.end(ended);

    for (const read of await pagesApiWith(ended).readPages(target)) {
      expect(read.status, `${read.page} with the ended token`).toBe(UNAUTHENTICATED.status);
    }
    expect((await sessionApi.me(other)).status(), 'the other session of the same role').toBe(200);
  });
});

test.describe('TC-006 the hall responsible of Electronics is refused at a station of another hall', () => {
  test('PERM-01: [TC-006] the pages of a Woodcraft station are refused with 403 FORBIDDEN_ROLE, and those of an Electronics station are not', async ({
    hallsApi,
    pagesApiAs,
  }) => {
    const ownHall = await pageTargetAt(hallsApi, OWN_HALL_STATION);
    const otherHall = await pageTargetAt(hallsApi, OTHER_HALL_STATION);
    const pages = await pagesApiAs(HALL_RESPONSIBLE);

    for (const read of readsOf(await pages.readPages(ownHall), HALL_SCOPED_PAGES)) {
      expect(read.status, `${read.page} at an Electronics station`).toBe(200);
    }
    const refused = readsOf(await pages.readPages(otherHall), HALL_SCOPED_PAGES);
    expect(refused.map((read) => read.page), 'every hall page was read').toEqual(HALL_SCOPED_PAGES);
    for (const read of refused) {
      expect(read.status, `${read.page} at a Woodcraft station`).toBe(FORBIDDEN_ROLE.status);
      expect(read.code, `${read.page} at a Woodcraft station`).toBe(FORBIDDEN_ROLE.code);
    }
  });

  test('PERM-01, PERM-09, PERM-11: [TC-006] a note, a revision and a guide question sent to a Woodcraft station are refused with 403 and the station is left as it was', async ({
    hallsApi,
    cardsApi,
    cardsApiAs,
    notesApiAs,
    guideApiAs,
  }) => {
    const { stationId, cardCode } = await pageTargetAt(hallsApi, OTHER_HALL_STATION);
    const santaNotes = await notesApiAs(SANTA);
    const santaGuide = await guideApiAs(SANTA);
    const before = {
      card: await readCard(cardsApi, stationId, cardCode),
      notes: await notesAt(santaNotes, stationId),
      guide: await guideAt(santaGuide, stationId),
    };

    const refused = {
      'leave a note': await (await notesApiAs(HALL_RESPONSIBLE)).leave(stationId, cardCode, CROSS_HALL_NOTE),
      'save a revision': await (await cardsApiAs(HALL_RESPONSIBLE)).revise(stationId, cardCode, NEW_STEPS),
      'record a guide question': await (await guideApiAs(HALL_RESPONSIBLE)).record(stationId, WRITE_BODY.topic, WRITE_BODY.question),
    };

    for (const [action, response] of Object.entries(refused)) {
      expect(response.status(), action).toBe(FORBIDDEN_ROLE.status);
      expect((await response.json()).code, action).toBe(FORBIDDEN_ROLE.code);
    }
    expect(await readCard(cardsApi, stationId, cardCode), 'card and its history').toEqual(before.card);
    expect(await notesAt(santaNotes, stationId), 'notes of the station').toEqual(before.notes);
    expect(await guideAt(santaGuide, stationId), 'guide of the station').toEqual(before.guide);
  });
});
