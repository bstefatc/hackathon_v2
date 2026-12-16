/**
 * Facts of the seeded demo database the E10 cases rely on (docs/test-cases/E10-test-cases.md).
 * The seed is relative to the day the server was seeded: its last three report months are the month before the one
 * before, the month before, and the current one, so the figures below are listed oldest first for those three months.
 * The report is only read here. Figures another case can raise on a server on this machine (a note or a guide question
 * counted in the current month) are asserted as "at least the seeded count" for the current month and exactly for the
 * two older months.
 */

export const SANTA = 'santa';
export const ELECTRONICS = 'Electronics';
export const WOODCRAFT = 'Woodcraft';

/** TC-084 (FR-RPT-02): how many stations of the hall have a responsible role, of how many. */
export const SEEDED_ROLE_SHARE = [
  { hall: ELECTRONICS, withRole: 9, total: 9 },
  { hall: WOODCRAFT, withRole: 2, total: 3 },
];

/** TC-084 (FR-RPT-03): every Electronics station has a role, so no request there can be waiting for one. */
export const NO_ROLELESS_STATIONS_HALL = ELECTRONICS;

/** The report lists the three seeded months last; the case figures below follow that order. */
export const SEEDED_MONTHS = 3;

/** TC-084 (FR-RPT-04): near-miss notes by hall, for the three seeded months. */
export const SEEDED_NOTES = [
  { hall: ELECTRONICS, byMonth: [0, 1, 1] },
  { hall: WOODCRAFT, byMonth: [1, 1, 0] },
];

/** TC-084 (FR-RPT-05): newcomers' questions put to the hall responsible, for the three seeded months. Electronics has the only guide. */
export const SEEDED_GUIDE_ASKS = {
  hall: ELECTRONICS,
  byMonth: [
    { new: 14, repeat: 5 },
    { new: 7, repeat: 16 },
    { new: 2, repeat: 9 },
  ],
};

/** TC-084: the halls the report shows, and the figures the screen puts beside them. */
export const SCREEN_HALLS = [ELECTRONICS, WOODCRAFT];

/** TC-085: Woodcraft has a closed request in the seed. */
export const HALL_WITH_CLOSED_REQUEST = WOODCRAFT;

/** TC-090 (FR-RPT-10): words no key of the report may hold; a returner measure, a questionnaire figure or an answer. */
export const RETURNER_WORDS = ['returner', 'slip', 'first_weeks', 'questionnaire', 'answer'];
