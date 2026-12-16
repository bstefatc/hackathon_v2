import type { CardStatus, RequestPayload } from '../api/types';
import { SOLDERING } from './e2-cards';

/** A board at a station, by the names the seeded demo database gives them (docs/test-cases/E3-test-cases.md). */
export interface BoardRef {
  hall: string;
  station: string;
  board: string;
}

export const SOLDERING_EL01: BoardRef = { ...SOLDERING, board: 'EL-01' };
export const SOLDERING_EL02: BoardRef = { ...SOLDERING, board: 'EL-02' };
/** TC-018: a board with three cards. */
export const MODULE_ASSEMBLY_EL03: BoardRef = { hall: 'Electronics', station: 'Module assembly', board: 'EL-03' };
/** TC-020: two cards. The case names Soldering; Soldering is taken by TC-025, whose confirms change its bell. */
export const CALIBRATION_EL03: BoardRef = { hall: 'Electronics', station: 'Calibration', board: 'EL-03' };
/** TC-027: the one seeded station with no responsible role. */
export const LATHE_WC02: BoardRef = { hall: 'Woodcraft', station: 'Lathe', board: 'WC-02' };

export const REASON = 'New controller revision: rev E.';
export const TOO_SHORT_REASON = 'abc';

export const REFUSED = {
  reasonTooShort: { detail: 'Describe what changed (a few words at least).', code: 'REASON_TOO_SHORT' },
  stopTickRequired: {
    detail: 'Tick that a STOP card hangs in place of each selected card at every position.',
    code: 'STOP_CARD_TICK_REQUIRED',
  },
  noCardsTicked: { detail: 'Tick the cards that changed: at least one.', code: 'NO_CARDS_TICKED' },
  boardMissing: { detail: 'Invalid input (board_id).', code: 'VALIDATION_ERROR' },
  alreadyUnderStopCard: {
    detail: 'A ticked card already has a STOP card: it cannot be ticked again.',
    code: 'CARD_ALREADY_UNDER_STOP_CARD',
  },
};

/** TC-017: each field of a complete request, left out or emptied in turn; the body says why it is refused. */
export const INCOMPLETE_REQUESTS: { omit: string; apply: (p: RequestPayload) => RequestPayload; refusal: object; tc: string }[] = [
  { omit: 'a long enough reason', apply: (p) => ({ ...p, reason: TOO_SHORT_REASON }), refusal: REFUSED.reasonTooShort, tc: '[TC-017]' },
  {
    omit: 'the STOP tick',
    apply: (p) => ({ ...p, stop_card_hung: false }),
    refusal: REFUSED.stopTickRequired,
    tc: '[TC-017][TC-021]',
  },
  { omit: 'any ticked card', apply: (p) => ({ ...p, card_ids: [] }), refusal: REFUSED.noCardsTicked, tc: '[TC-017][TC-018]' },
  {
    omit: 'a board',
    apply: ({ board_id: _board, ...rest }) => rest,
    refusal: REFUSED.boardMissing,
    tc: '[TC-017]',
  },
];

/** Complete body for a request on `target` ticking `cardIds`; the building block every refusal case then breaks. */
export function requestBody(target: { stationId: number; boardId: number }, cardIds: number[]): RequestPayload {
  return {
    station_id: target.stationId,
    board_id: target.boardId,
    card_ids: cardIds,
    reason: REASON,
    stop_card_hung: true,
  };
}

/** TC-018 / TC-020: which of a board's cards (by position) each filing ticks, so that parallel cases never collide. */
export const TICK_FIRST_ONLY = [0];
export const TICK_BOTH_OF_TWO = [0, 1];

export const NEEDS_UPDATE: CardStatus = 'needs_update';
export const CURRENT: CardStatus = 'current';
export const NEEDS_REPLACEMENT: CardStatus = 'needs_replacement';

/** The two groups of the waiting list, in screen order, with the heading and the card status each stands for. */
export const WAITING_GROUPS = {
  update: { heading: /^Update the card/, status: NEEDS_UPDATE },
  replace: { heading: /^Replace the paper/, status: NEEDS_REPLACEMENT },
};

/** Revision text for a card that was flagged: one English step list, as the edit form would send. */
export const REVISION_STEPS = { en: ['Check the marking', 'Call the responsible'] };

/** Soldering is a Setup technician station: the role the waiting list shows next to its cards. */
export const SOLDERING_ROLE_LABEL = 'Setup technician';

/** FR-CHG-03 on screen. */
export const LOCKED_CARD_NOTE = '(already under a STOP card)';

/** Messages the request form shows before anything is sent. */
export const FORM_REFUSED = {
  noHall: 'Choose a hall.',
  noStation: 'Choose a station.',
  noBoard: 'Choose a board.',
  noCards: 'Tick the cards that changed: at least one.',
  reasonTooShort: REFUSED.reasonTooShort.detail,
};

export const RED_BELL_NAME = (count: number) => `Cards need to be updated: ${count}`;
