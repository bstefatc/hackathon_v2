import type { LanguageRef } from '../api/types';
import { ENGLISH, POLISH } from './e5-languages';

/**
 * Facts of the seeded demo database and the words the E7 cases rely on (docs/test-cases/E7-test-cases.md).
 * Placing an English elf changes no card, and a test frees it again, so these cases may share the demo server; but two
 * cases that place elves at the same station would take the same position, so each case that writes owns a station that
 * no other spec places elves at. E1 places at Soldering and Module assembly; E5 at the stations of data/e5-languages.ts.
 */

export { ENGLISH, POLISH };

/** TC-052: the API case seats one elf here. */
export const SHAPE_API_STATION = { hall: 'Electronics', station: 'Board intake' };
/** TC-052: the screen case seats one elf here. */
export const SHAPE_UI_STATION = { hall: 'Assembly & Wrapping', station: 'Ribbons and bows' };

/** TC-053: the two stations whose dropdowns the case opens. Read only. */
export const DROPDOWN_STATIONS = [
  { hall: 'Electronics', station: 'Soldering' },
  { hall: 'Electronics', station: 'Flashing' },
];

/** TC-054: a station where Select is clicked and nothing is written: no elf chosen, Cancel, Esc. */
export const NO_WRITE_STATION = { hall: 'Electronics', station: 'Flashing' };
/** TC-054: "Yes, select" is clicked here, through the screen. Shared with TC-052's and TC-057's screen cases. */
export const SELECT_UI_STATION = SHAPE_UI_STATION;

/** TC-055: one station for the double-placement cases, which run one after another. */
export const DOUBLE_PLACEMENT_STATION = { hall: 'Woodcraft', station: 'Lathe' };

/** TC-056: Electronics stations, where the Electronics hall responsible may place; the select and remove cases. */
export const ROLE_SELECT_STATION = { hall: 'Electronics', station: 'Component fitting' };
export const ROLE_REMOVE_STATION = ROLE_SELECT_STATION;
/** TC-056: a station of another hall: the Electronics hall responsible is a stranger there. */
export const OTHER_HALL_STATION = { hall: 'Woodcraft', station: 'Cutting' };
/** TC-056: the screen case, an Electronics station of its own. */
export const HALL_RESPONSIBLE_UI_STATION = { hall: 'Electronics', station: 'Calibration' };

/** TC-057: a station that reads English only, where a Polish elf is placed and removed. Owned by this case. */
export const REMOVAL_STATION = OTHER_HALL_STATION;

export const ROLES = {
  santa: 'santa',
  administrator: 'halls_administrator',
  hallResponsible: 'hall_responsible',
  technician: 'electronics_technician',
  seasonalElf: 'seasonal_elf',
};
/** The sign-in buttons of the roles the screen cases use. */
export const ROLE_LABELS = { hallResponsible: 'Electronics hall responsible' };

/** TC-052: the keys of an elf in a filled position, and the keys that must never appear in a position row. */
export const FILLED_ELF_KEYS = ['code', 'id', 'language', 'years'];
export const CONTACT_KEYS = ['email', 'postal_address', 'contact_by', 'preferred_station_id', 'prefers'];

/** `plural("year", n)` of the screen: "1 year", "12 years". */
export const yearsText = (years: number) => `${years} year${years === 1 ? '' : 's'}`;
/** TC-052: the cells of a filled row for Santa: the position, the elf's code, years and language, and the Remove button. */
export const filledRowCells = (number: number, elf: { code: string; years: number; language: LanguageRef }) => [
  `Position ${number}`,
  elf.code,
  yearsText(elf.years),
  elf.language.name,
  'Remove',
];

/** TC-053: "Most experience: Electronics › Soldering". */
export const experienceGroupLabel = (ref: { hall: string; station: string }) =>
  `Most experience: ${ref.hall} › ${ref.station}`;

/** TC-054 */
export const ELF_REQUIRED = {
  status: 422,
  code: 'ELF_REQUIRED',
  detail: 'Choose a free elf from the list first.',
};
export const SELECT_DIALOG_TITLE = 'Select this elf?';

/** TC-055 */
export const ELF_NOT_FREE = { status: 409, code: 'ELF_NOT_FREE', detail: 'That elf is no longer free.' };
export const POSITION_TAKEN = { status: 409, code: 'POSITION_TAKEN', detail: 'This position is already filled.' };

/** TC-056, TC-057 */
export const FORBIDDEN_ROLE = { status: 403, code: 'FORBIDDEN_ROLE' };
export const REMOVE_DIALOG_TITLE = 'Remove this elf from the station?';
export const REMOVE_DIALOG_TEXT = "The elf becomes free again, and any station's responsible can select them.";
