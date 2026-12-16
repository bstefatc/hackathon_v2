import type { QuestionnairePayload } from '../api/types';
import { uniqueToken } from '../utils/unique';
import { SOLDERING } from './e2-cards';

/**
 * Facts of the seeded demo database and the answers the E6 cases send (docs/test-cases/E6-test-cases.md).
 * Every accepted answer creates a free elf for good (there is no delete), so the cases that send one run only against a
 * server on this machine; the refusals write nothing and run anywhere.
 */

/** The station the elves of these cases have most experience with, and one they prefer. */
export const EXPERIENCE_STATION = SOLDERING;
export const PREFERRED_STATION = { hall: 'Electronics', station: 'Flashing' };
/** What the free list shows for the preferred station: "prefers Electronics › Flashing". */
export const PREFERRED_PLACE = 'Electronics › Flashing';
/** A station in another hall: its free list holds every answer as well. */
export const OTHER_HALL_STATION = { hall: 'Woodcraft', station: 'Lathe' };

export const experienceLabel = (ref: { hall: string; station: string }) =>
  `Most experience: ${ref.hall} › ${ref.station}`;

export const ADDRESS = '4 Main street, Elfvale 99';
/** The part of the address that must not appear anywhere after it was sent. */
export const ADDRESS_FRAGMENT = 'elfvale 99';

/** A new email nobody sent before: the check for a repeated email is on the whole address, lower-cased. */
export const uniqueEmail = (): string => `elf.${uniqueToken()}@npe.example`;

/** A complete answer by email; `over` replaces or, with undefined, drops a field. */
export function answer(stationId: number, over: Partial<QuestionnairePayload> = {}): QuestionnairePayload {
  return { experience_station_id: stationId, years: '4', language: 'pl', contact_by: 'email', email: uniqueEmail(), ...over };
}

/** A complete answer by post. */
export function postalAnswer(stationId: number, over: Partial<QuestionnairePayload> = {}): QuestionnairePayload {
  return answer(stationId, { contact_by: 'post', email: undefined, postal_address: ADDRESS, ...over });
}

/** TC-042 */
export const BAD_EMAILS = ['elf', 'elf@npe', '@npe.example', 'a b@npe.example'];
export const EMAIL_INVALID = { status: 422, code: 'EMAIL_INVALID' };
export const EMAIL_TAKEN = {
  status: 409,
  code: 'EMAIL_TAKEN',
  detail: 'This email has already filled in the questionnaire.',
};

/** TC-043: refused (no digit, one part only, too short). */
export const BAD_ADDRESSES = ['Main street', '12', 'Main street 4', 'Main street, Elfvale', '4 Main street'];
export const POSTAL_ADDRESS_INVALID = { status: 422, code: 'POSTAL_ADDRESS_INVALID' };
/** TC-043: the case's own accepted address, with a mixed-case street. */
export const SECOND_ADDRESS = '4 Main Street, Elfstadt';

/** TC-044: the field that does not belong to the way the elf chose. */
export const CONTACT_MISMATCH = { status: 422, code: 'VALIDATION_ERROR', detail: 'Send only the field for the way you chose.' };

/** TC-045: the edges of the years rule: 0 and 99 are valid, 100 is not; a negative, a fraction and a blank are not. */
export const VALID_YEARS = ['0', '99'];
export const INVALID_YEARS = ['100', '-1', '3.5', '', '  '];
export const YEARS_INVALID = {
  status: 422,
  code: 'YEARS_INVALID',
  detail: 'Years of experience is a whole number, from 0 to 99.',
};
/** TC-046: an answer that would sort first if years, language or preference sorted anything, and its opposite. */
export const FEW_YEARS = { years: '0', language: 'en' };
export const MANY_YEARS = { years: '99', language: 'fr' };

/** TC-049, TC-050: every role of the demo, by id. */
export const SANTA = 'santa';
export const HALLS_ADMINISTRATOR = 'halls_administrator';
export const ELF = 'seasonal_elf';
export const ALL_ROLES = [SANTA, HALLS_ADMINISTRATOR, 'hall_responsible', 'electronics_technician', ELF];
/** The keys that carry a contact: none appears in any response. */
export const CONTACT_KEYS = ['email', 'postal_address', 'contact_by'];
export const FORBIDDEN_ROLE = { status: 403, code: 'FORBIDDEN_ROLE' };
/** The seeded card whose read endpoints the sweep opens. */
export const SWEEP_CARD = 'K-014';

/** On screen (frontend/src/pages/Questionnaire.tsx). */
export const FORM_HEADING = 'Before the season';
export const ANSWERS_HEADING = 'Answers so far';
export const ANSWERS_LINE = /\d+ (elf has|elves have) filled in the questionnaire/;
export const CHOOSE_HALL_FIRST = 'choose a hall first';
export const THANK_YOU = (by: 'email' | 'post') =>
  new RegExp(`^Thank you\\. Your worker code is ELF-\\d+\\. You will receive your working details by ${by} `);
export const UI_ANSWER = { hall: 'Electronics', station: 'Soldering', years: '4', language: 'Polski' };
