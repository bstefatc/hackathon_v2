import type { CardStatus } from '../api/types';

/** Facts of the seeded Soldering station that the E2 cases rely on (docs/test-cases/E2-test-cases.md). */
export const SOLDERING = { hall: 'Electronics', station: 'Soldering' };

export const CARD_STATUSES: CardStatus[] = ['current', 'needs_update', 'needs_replacement'];

export interface SeededCard {
  code: string;
  status: CardStatus;
  revision: number;
  boardCode: string;
  title: string;
  steps: string[];
  /** Status label shown as the badge, and the history (newest first) as (revision, status, request). */
  statusLabel: string;
  history: { revision: number; status: CardStatus; request_code: string | null }[];
}

export const K014: SeededCard = {
  code: 'K-014',
  status: 'current',
  revision: 2,
  boardCode: 'EL-01',
  title: 'Solder the connector',
  steps: [
    'Check the board marking: rev D has two dots',
    'Check the connector orientation: key on the left',
    'Compare the result with the sample',
  ],
  statusLabel: 'Current',
  history: [
    { revision: 2, status: 'current', request_code: 'R-1' },
    { revision: 2, status: 'needs_replacement', request_code: 'R-1' },
    { revision: 1, status: 'needs_update', request_code: 'R-1' },
    { revision: 1, status: 'current', request_code: null },
  ],
};

export const K015: SeededCard = {
  code: 'K-015',
  status: 'needs_replacement',
  revision: 2,
  boardCode: 'EL-01',
  title: 'Inspect the joints',
  steps: [
    'Check the EL-01 (Controller) marking',
    'Inspect the joints: follow the sample',
    "Compare the result with the sample. If it differs, call the station's responsible",
  ],
  statusLabel: 'Replace the paper card',
  history: [
    { revision: 2, status: 'needs_replacement', request_code: 'R-1' },
    { revision: 1, status: 'needs_update', request_code: 'R-1' },
    { revision: 1, status: 'current', request_code: null },
  ],
};

export const K021: SeededCard = {
  code: 'K-021',
  status: 'needs_update',
  revision: 1,
  boardCode: 'EL-02',
  title: 'Fit the terminal',
  steps: [
    'Check the EL-02 (Power) marking',
    'Fit the terminal: follow the sample',
    "Compare the result with the sample. If it differs, call the station's responsible",
  ],
  statusLabel: 'Needs update',
  history: [
    { revision: 1, status: 'needs_update', request_code: 'R-2' },
    { revision: 1, status: 'current', request_code: null },
  ],
};

/** The three seeded cards, one per status: the partitions of TC-011 and TC-013. */
export const SEEDED_CARDS = [K014, K015, K021];

/** Cards that may be printed (FR-CARD-04: current, and RULE-16: paper to replace). */
export const PRINTABLE_CARDS = [K014, K015];

/** Keys of a history entry: revision, time, request and the language of an arrival, never a person. */
export const HISTORY_ROW_KEYS = ['at', 'language', 'request_code', 'revision', 'status'];

export const PRINT_REFUSED = {
  detail: 'Printing is not available: first update the card for the new board.',
  code: 'CARD_NEEDS_UPDATE',
};

export const CONFIRM_REFUSED = {
  detail: 'Update the digital card before confirming the paper replacement.',
  code: 'CARD_NOT_UPDATED',
};

/** Shape only: the print date is the clock of the server (G-95 leaves open whether it is stored). */
export const ISO_UTC = /^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z$/;
export const PRINTED_LINE = /Printed \d{4}-\d{2}-\d{2} \d{2}:\d{2}\./;

export const PRINT_BLOCKED_TEXT = 'Printing is not available: first update the card for the new board.';

/** FR-CARD-07/08 guidance shown on the edit form (display only: enforcement is blocked by DQ-12). */
export const CONTENT_HINT =
  'Say how to check the marking. Do not say what a revision means or call a board a reject. Anything that can hurt someone: point to a person, not to paper.';
