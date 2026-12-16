import { uniqueToken } from '../utils/unique';
import { SOLDERING } from './e2-cards';

/**
 * Facts of the seeded demo database and the texts the E8 cases send (docs/test-cases/E8-test-cases.md).
 * A note that is accepted is kept for good (there is no delete), so the cases that leave one run only against a server
 * on this machine; the refused texts write nothing and run anywhere. The two groups use different stations, so a read
 * of "the notes did not change" is never disturbed by a note another case leaves.
 */

export const SANTA = 'santa';
export const HALL_RESPONSIBLE = 'hall_responsible';
export const HALLS_ADMINISTRATOR = 'halls_administrator';

/** TC-038: the card the refused notes are aimed at (an Electronics card, so the hall responsible may leave a note). */
export const REFUSAL_CARD = { ...SOLDERING, code: 'K-014' };
/** TC-037, TC-040: an Electronics station of its own, where accepted notes are left; its first card is used. */
export const WRITE_STATION = { hall: 'Electronics', station: 'Calibration' };
export const WRITE_HALL = 'Electronics';

/** TC-038: a note that names a time or a shift is refused with this answer. */
export const NOTE_NAMES_TIME_OR_SHIFT = {
  status: 422,
  code: 'NOTE_NAMES_TIME_OR_SHIFT',
  detail: 'Do not give a time or a shift: the note must be anonymous.',
};

/** TC-038: the two examples of VAL-05, verbatim from the case. */
export const TIME_EXAMPLE = 'Seen at 14:00';
export const SHIFT_EXAMPLE = 'on the night shift';

/** TC-038: the partitions of "a time or a shift", one text each (the first two are the case's own). */
export const REFUSED_NOTES = [
  { name: 'a clock time with a colon (case example)', text: TIME_EXAMPLE },
  { name: 'a named shift (case example)', text: SHIFT_EXAMPLE },
  { name: 'a clock time inside a sentence', text: 'It happened at 14:30 near the oven.' },
  { name: 'a clock time with a dot', text: 'Seen around 9.15 by the door ok' },
  { name: 'my shift', text: 'Happens on my shift all the time.' },
  { name: 'yesterday', text: 'This was seen yesterday at the bench.' },
  { name: 'tonight', text: 'Noticed tonight when cleaning up.' },
];

/** TC-038: the two texts the screen case types. */
export const REFUSED_NOTES_ON_SCREEN = REFUSED_NOTES.slice(0, 2);

/** TC-037: a note that no other run or worker has left, so it can be found in the station's list. */
export const anonymousNote = (): string => `The sponge on the card is not the one at the bench, ref ${uniqueToken()}.`;

/** TC-037: the receipt of a left note and the note as a reader sees it: no name, role, time or shift key anywhere. */
export const RECEIPT_KEYS = ['id', 'month'];
export const READ_NOTE_KEYS = ['card_code', 'card_title', 'handled', 'id', 'month', 'text'];

/** TC-040: the one note flag a station tile may carry. */
export const TILE_NOTE_FLAG = 'can_read_notes';
/** TC-040: roles that read the station tiles, one session each. */
export const TILE_READER_ROLES = [SANTA, HALLS_ADMINISTRATOR, HALL_RESPONSIBLE];
/** TC-040: words that name a station, a shift or a person; only these aggregate keys of the report may hold one. */
export const REPORT_FORBIDDEN_WORDS = ['station', 'shift', 'role', 'elf', 'person', 'user', 'author', 'worker'];
export const REPORT_ALLOWED_KEYS = ['stations_with_role', 'stations_total', 'open_requests_no_role'];
