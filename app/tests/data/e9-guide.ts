import type { LanguageRef } from '../api/types';
import { uniqueToken } from '../utils/unique';
import { POLISH } from './e5-languages';

/**
 * Facts of the seeded demo database and the texts the E9 cases send (docs/test-cases/E9-test-cases.md).
 * Only the Electronics hall has a guide, so its hall responsible is the only role that writes one. The cases that
 * record, answer, print, confirm or remove write for good (a counter is never lowered, a recorded question stays until it
 * is answered and removed), so they run only against a server on this machine; the refused texts write nothing and run
 * anywhere. Every writing case makes its own question from a unique text and removes it afterwards; the seeded questions
 * are read, never changed, except where a case says so.
 */

export const SANTA = 'santa';
export const HALLS_ADMINISTRATOR = 'halls_administrator';
export const HALL_RESPONSIBLE = 'hall_responsible';
export const ELECTRONICS_TECHNICIAN = 'electronics_technician';
export const SEASONAL_ELF = 'seasonal_elf';

/** The roles that may not keep a guide: Santa, the halls administrator, the technician and the seasonal elf. */
export const NON_WRITER_ROLES = [SANTA, HALLS_ADMINISTRATOR, ELECTRONICS_TECHNICIAN, SEASONAL_ELF];
/** The roles that read a guide and see no action on it. */
export const READ_ONLY_GUIDE_ROLES = [
  { id: SANTA, label: 'Santa', landsOnHalls: true },
  { id: HALLS_ADMINISTRATOR, label: 'Halls administrator', landsOnHalls: true },
];
/** The roles that may not even read a guide (PERM-11). */
export const NO_GUIDE_ROLES = [ELECTRONICS_TECHNICIAN, SEASONAL_ELF];
/** The hall responsible, as the role picker names it: it lands on its own hall. */
export const HALL_RESPONSIBLE_UI = { id: HALL_RESPONSIBLE, label: 'Electronics hall responsible', landsOnHalls: false };

export const HALL = 'Electronics';
/** Reads and refusals: Flashing holds printed, closed and open seeded questions. Nothing is written here. */
export const READ_STATION = { hall: HALL, station: 'Flashing' };
/** The writing cases make their questions here. Seeded: one printed sheet and one open question. */
export const WRITE_STATION = { hall: HALL, station: 'Testing' };
/** TC-070: the station that accepts a question another station already holds. */
export const OTHER_STATION = { hall: HALL, station: 'Final check' };
/** TC-074: the station that gets a Polish elf for a moment, so that its sheets have two blocks. */
export const LANGUAGE_STATION = OTHER_STATION;
/** TC-076: a station whose only seeded sheet the case removes, so that only an open question is left. */
export const OPEN_ONLY_STATION = { hall: HALL, station: 'Module assembly' };
/** TC-081: a station of another hall, where the Electronics hall responsible is a stranger. */
export const OTHER_HALL_STATION = { hall: 'Woodcraft', station: 'Lathe' };

export const TOPIC = 'How the work goes';
export const INVALID_TOPIC = 'Other';

/** Seeded questions of the Flashing guide, by their text (ids differ from server to server). */
export const SEEDED_PRINTED = 'Where are the spare programmer cables?';
export const SEEDED_CLOSED = 'Where does a board that failed to flash go?';
export const SEEDED_OPEN = 'Should the programmer be switched off during a break?';
/** The seeded sheet of the writing station that TC-077 confirms. */
export const SEEDED_PRINTED_AT_WRITE_STATION = 'How do I avoid a shock from the test lead?';

/** A question no other run or worker has recorded, so it can be found in the station's list. */
export const newQuestionText = (): string => `Where is the tray ref ${uniqueToken()} kept?`;
export const ANSWER_TEXT = 'On the left shelf.';
export const CORRECTED_ANSWER_TEXT = 'On the right shelf, second row.';
/** TC-072: the line the button "A veteran shows this" fills, verbatim from the case. */
export const VETERAN_SHOWS_THIS = 'A veteran shows this at the station. Call them.';
export const VETERAN_ROLE = 'setup_technician';
export const VETERAN_ROLE_LABEL = 'Setup technician';

/** TC-067: the keys of a question as a reader sees it, and of one question read on its own. */
export const QUESTION_KEYS = ['answer', 'checked_at', 'checked_by_role', 'id', 'question', 'state', 'station_id', 'topic'];
export const QUESTION_DETAIL_KEYS = [...QUESTION_KEYS, 'default_checked_by'].sort();
/** TC-067: words that name an asker, a time or a shift; no key of a guide may hold one. */
export const GUIDE_FORBIDDEN_KEY_WORDS = ['asker', 'author', 'user', 'worker', 'shift', 'bench', 'time'];

/** TC-068: the searches, and the seeded question each must find. All of them read the Flashing guide. */
export const SEARCH_WORDS = 'spare cable';
export const SEARCH_WORDS_UPPER = 'SPARE CABLE';
export const SEARCH_NO_MATCH = 'zzzquux';
export const BLANK_SEARCHES = [
  { name: 'an empty search', words: '' },
  { name: 'only spaces', words: '   ' },
];
export const NO_MATCH_NOTICE = 'Not in the binder. Write the new question down below.';

/** TC-070: texts that must be refused, one per rule, and what the refusal says. */
export const NAMES_PERSON_TIME_OR_SHIFT = {
  status: 422,
  code: 'TEXT_NAMES_PERSON_TIME_OR_SHIFT',
  detail: 'Remove the name, shift or time: we record only the question itself.',
};
export const DUPLICATE_QUESTION = {
  status: 409,
  code: 'DUPLICATE_QUESTION',
  detail: 'This question is already in the binder. Find it with the search.',
};
export const REFUSED_QUESTIONS = [
  { name: 'a clock time', text: 'Nobody came at 14:30 to the bench', refusal: NAMES_PERSON_TIME_OR_SHIFT },
  { name: 'a named shift', text: 'The tray was missing on the night shift', refusal: NAMES_PERSON_TIME_OR_SHIFT },
  { name: 'a person', text: 'Elf Bob could not find the tray', refusal: NAMES_PERSON_TIME_OR_SHIFT },
  {
    name: 'a duplicate that differs only in case and spaces',
    text: `  ${SEEDED_PRINTED.toUpperCase()}  `,
    refusal: DUPLICATE_QUESTION,
  },
];
/** TC-070: the two refused texts the screen case types. */
export const REFUSED_QUESTIONS_ON_SCREEN = [REFUSED_QUESTIONS[2], REFUSED_QUESTIONS[3]];

/** TC-069: three refused texts, a refused topic: none of them is counted. Sent to the Flashing guide, where nothing is stored. */
export const REFUSED_FOR_COUNTING = [
  { name: 'a text that is too short', text: 'short', status: 422 },
  { name: 'a person', text: REFUSED_QUESTIONS[2].text, status: 422 },
  { name: 'a duplicate', text: REFUSED_QUESTIONS[3].text, status: 409 },
];
export const REFUSED_TOPIC = { topic: INVALID_TOPIC, status: 422, code: 'INVALID_TOPIC' };

/** TC-072: the refusal of an answer saved without the tick. */
export const READ_BACK_REQUIRED = {
  status: 422,
  code: 'READ_BACK_REQUIRED',
  detail: 'Tick that the answer was read back to the veteran and the veteran confirmed it.',
};
/** TC-072 on screen: the unconfirmed answer the form is asked to save. */
export const UNCONFIRMED_ANSWER = 'Switch it off only when the shift ends.';

/** TC-073: the answers of the two print refusals. */
export const NOT_CLOSED = { status: 409, code: 'QUESTION_NOT_CLOSED' };
export const NOT_PRINTED = { status: 409, code: 'QUESTION_NOT_PRINTED' };
export const PRINT_MESSAGE =
  "The sheet and the new contents page are printed. Put them in the station's binder in place of the old ones.";

/** TC-074: a question and answer that the print table holds, with the Polish text it prints. */
export const TABLE_QUESTION = {
  question: SEEDED_PRINTED,
  answer: 'In the grey drawer under the programmer table, left section.',
  polish: {
    question: 'Gdzie leżą zapasowe kable programatora?',
    answer: 'W szarej szufladzie pod stołem programatora, lewa przegroda.',
  },
};
export const TRANSLATION_TO_COME = 'Translation to come.';
export const POLISH_LANGUAGE: LanguageRef = POLISH;

/** TC-076: the answer of a whole-guide print when no sheet is closed or printed. */
export const GUIDE_EMPTY = { status: 409, code: 'GUIDE_EMPTY' };

/** TC-077: the answers of confirm and remove on an open question and on a question that is gone. */
export const QUESTION_OPEN = { status: 409, code: 'QUESTION_OPEN' };
export const QUESTION_NOT_FOUND = { status: 404, code: 'QUESTION_NOT_FOUND' };
export const confirmedMessageEnd = (date: string): string => `: confirmed, new check date ${date}.`;
export const removedMessage = (question: string): string =>
  `"${question}" is removed from the binder. It will not be in the next print.`;

/** TC-079: the talks that name a time, a person or a shift, and the answer to each. */
export const REFUSED_TALKS = [
  { name: 'a clock time', text: 'Seen at 14:30 on the bench.' },
  { name: 'a person', text: 'Elf Bob knew it.' },
  { name: 'a shift', text: 'On the night shift.' },
];
export const TALK_PRIVACY = {
  status: 422,
  code: 'TEXT_NAMES_PERSON_TIME_OR_SHIFT',
  detail: 'Remove names, shifts and times: we record only the station.',
};

/** TC-081: the answer to a role that may not write, and the screen's action names a read-only role must not see. */
export const FORBIDDEN_ROLE = { status: 403, code: 'FORBIDDEN_ROLE' };
export const WRITE_BODY = { topic: TOPIC, question: 'Where is the tray ref write-check kept?' };
/** TC-081: the text of the refused answer and of the refused talk. */
export const REFUSED_ANSWER_TEXT = 'Only when the shift ends.';
export const REFUSED_TALK_TEXT = 'A new programmer came in.';

/** TC-076: what the whole-guide print says. */
export const PRINT_GUIDE_MESSAGE = 'The whole binder is printed: the contents and every sheet. Replace the old binder.';

/** TC-072, TC-075, TC-077 on screen: what the badge, the notes and the contents page say. */
export const BADGE_OPEN = 'Open: no answer';
export const BADGE_CLOSED = 'Closed: answered';
export const BADGE_PRINTED = 'Printed: in the binder';
export const answerSavedMessage = (question: string): string =>
  `Answer saved. The question "${question}" is closed: print the sheet and the new contents page.`;
export const contentsHeading = (station: string): string => `Station guide: ${station}`;
