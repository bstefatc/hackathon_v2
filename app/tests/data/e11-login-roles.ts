import type { PageName } from '../api/types';
import { SOLDERING } from './e2-cards';
import { OTHER_HALL_STATION } from './e7-positions';

/**
 * Facts of the seeded demo database and the answers the E11 cases expect (docs/test-cases/E11-test-cases.md).
 * Nothing here is written for good: a session row is the only thing the cases create.
 */

export const SANTA = 'santa';
export const HALLS_ADMINISTRATOR = 'halls_administrator';
export const HALL_RESPONSIBLE = 'hall_responsible';
export const TECHNICIAN = 'electronics_technician';
export const SEASONAL_ELF = 'seasonal_elf';

/** The five login roles in picker order; `label` is the picker's button text, `landing` the start page. */
export const LOGIN_ROLES = [
  { id: SANTA, label: 'Santa', landing: '/halls' },
  { id: HALLS_ADMINISTRATOR, label: 'Halls administrator', landing: '/halls' },
  { id: HALL_RESPONSIBLE, label: 'Electronics hall responsible', landing: '/halls/1' },
  { id: TECHNICIAN, label: 'Electronics technician', landing: '/requests' },
  { id: SEASONAL_ELF, label: 'Seasonal elf', landing: '/questionnaire' },
];

/** The picker's button text of a login role, by role id. */
export const labelOf = (roleId: string): string => LOGIN_ROLES.find((role) => role.id === roleId)!.label;

/** The station whose pages are read as "the own hall" (Electronics) and "another hall" (Woodcraft, which has a role). */
export const OWN_HALL_STATION = SOLDERING;
export { OTHER_HALL_STATION };

const EVERYONE = LOGIN_ROLES.map((role) => role.id);
const ADMINS = [SANTA, HALLS_ADMINISTRATOR];
const READERS = [...ADMINS, HALL_RESPONSIBLE];

/**
 * Who gets 200 on the data of each page; every other role gets 403 FORBIDDEN_ROLE. Pages that depend on a hall are read
 * at an Electronics station, then at a Woodcraft one. The matrix is the prototype's (docs/domain.md, Roles), read
 * against section 8: the report is left out (E10 TC-091: PERM-12 and the prototype disagree); notes, guides and the
 * questionnaire follow the prototype where PERM-07, PERM-11 and PERM-08 leave Santa and the halls administrator open.
 */
const ANYONE_WITH_A_SESSION: Pick<Record<PageName, string[]>, 'session' | 'nav'> = { session: EVERYONE, nav: EVERYONE };
const PAGES_OF_NO_HALL: Pick<Record<PageName, string[]>, 'halls' | 'waiting' | 'requests' | 'requestOptions' | 'questionnaire'> = {
  halls: ADMINS,
  waiting: ADMINS,
  requests: [SANTA, TECHNICIAN],
  requestOptions: [SANTA, TECHNICIAN],
  questionnaire: [SANTA, SEASONAL_ELF],
};

export const ACCESS_AT_OWN_HALL: Record<PageName, string[]> = {
  ...ANYONE_WITH_A_SESSION,
  ...PAGES_OF_NO_HALL,
  hall: READERS,
  station: READERS,
  positions: READERS,
  card: READERS,
  notes: READERS,
  guide: READERS,
};

export const ACCESS_AT_OTHER_HALL: Record<PageName, string[]> = {
  ...ACCESS_AT_OWN_HALL,
  hall: ADMINS,
  station: ADMINS,
  positions: ADMINS,
  card: ADMINS,
  notes: ADMINS,
  guide: ADMINS,
};

/** TC-006: the pages that depend on the hall, which the hall responsible reads at its own hall and is refused at another. */
export const HALL_SCOPED_PAGES: PageName[] = ['hall', 'station', 'positions', 'card', 'notes', 'guide'];

export const FORBIDDEN_ROLE = { status: 403, code: 'FORBIDDEN_ROLE' };

/** TC-001: what the API answers without a session, and the three ways of sending none that counts. */
export const UNAUTHENTICATED = { status: 401, code: 'UNAUTHENTICATED', detail: 'Pick a role first.' };
export const NO_SESSION_HEADERS = [
  { name: 'no token', headers: {} },
  { name: 'a token the server does not know', headers: { Authorization: 'Bearer nope' } },
  { name: 'a header of another scheme', headers: { Authorization: 'Basic abc' } },
];

/** TC-001: app URLs that open without a role in no case; each one shows the role picker. */
export const PROTECTED_URLS = ['/halls', '/halls/1', '/requests', '/questionnaire', '/report'];
export const UNKNOWN_TOKEN = 'nope';

/** TC-004: the only keys of the answer to POST /api/session, and of the role in it: no name and no login time. */
export const SESSION_KEYS = ['role', 'token'];
export const SESSION_ROLE_KEYS = ['can', 'hall_id', 'hall_name', 'id', 'label', 'landing'];

/** TC-006: a note, a revision and a question that the hall responsible of Electronics sends to a Woodcraft station. */
export const CROSS_HALL_NOTE = 'The sponge on the card is not the one at the bench.';
