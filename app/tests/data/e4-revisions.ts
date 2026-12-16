import { K021, SOLDERING } from './e2-cards';
import type { BoardRef } from './e3-requests';

/**
 * Facts of the seeded demo database that the E4 cases rely on (docs/test-cases/E4-test-cases.md).
 * Stations that take writes are owned one per case group, so parallel workers never share a card:
 * E3 owns Module assembly, Calibration, Soldering (K-014, K-015) and the Lathe; E2 reads Soldering K-021.
 */

/** TC-032: three cards of this board, one per case (single save, two saves, print after save). */
export const COMPONENT_FITTING_EL03: BoardRef = { hall: 'Electronics', station: 'Component fitting', board: 'EL-03' };
export const SAVE_ONCE_CARD = 0;
export const SAVE_TWICE_CARD = 1;
export const PRINT_AFTER_SAVE_CARD = 2;

/** TC-033: three cards of this board, one per acting role. */
export const FLASHING_EL03: BoardRef = { hall: 'Electronics', station: 'Flashing', board: 'EL-03' };

/** TC-034: four cards of this board, one per confirm path (no tick, tick, no spare-copy field, second confirm). */
export const COMPONENT_FITTING_EL05: BoardRef = { hall: 'Electronics', station: 'Component fitting', board: 'EL-05' };
export const NO_TICK_CARD = 0;
export const TICK_CARD = 1;
export const NO_SPARE_FIELD_CARD = 2;
export const SECOND_CONFIRM_CARD = 3;

/** TC-031: the one seeded station with no responsible role (also E3 TC-027's, which flags its cards). */
export const LATHE = { hall: 'Woodcraft', station: 'Lathe' };

/** TC-034: a station nobody writes to, whose first card is seeded current. */
export const BOARD_INTAKE = { hall: 'Electronics', station: 'Board intake' };

/** The note a station with no responsible role shows under its card buttons. */
export const NOT_ASSIGNED_NOTE = 'No responsible is assigned to this station, so its cards cannot be updated.';

/** Steps of a new revision: English only, because no seeded station has a placed elf who reads another language. */
export const NEW_STEPS = { en: ['Check the EL-03 marking', 'Fit the part from the top', 'Call the responsible'] };
export const NEWER_STEPS = { en: ['Check the EL-03 marking twice', 'Fit the part from the top', 'Call the responsible'] };

/** PERM-03: the roles that write a revision, and the two that cannot. DQ-02: nobody logs in as the station role. */
export const ACTING_ROLES = [
  { id: 'santa', label: 'Santa', card: 0 },
  { id: 'halls_administrator', label: 'Halls administrator', card: 1 },
  { id: 'hall_responsible', label: 'Electronics hall responsible', card: 2 },
];
export const DENIED_ROLES = [
  { id: 'electronics_technician', label: 'Electronics technician' },
  { id: 'seasonal_elf', label: 'Seasonal elf' },
];

export const REFUSED = {
  forbiddenRole: 'FORBIDDEN_ROLE',
  notAssigned: {
    detail: 'No responsible is assigned to this station, so its cards cannot be updated.',
    code: 'STATION_NOT_ASSIGNED',
  },
  noTick: {
    detail: 'Tick that the STOP card is taken down at every position and the new card hangs.',
    code: 'STOP_CARD_REMOVAL_TICK_REQUIRED',
  },
  notUpdated: { detail: 'Update the digital card before confirming the paper replacement.', code: 'CARD_NOT_UPDATED' },
  notAwaitingPaper: { detail: 'This card is not waiting for new paper.', code: 'CARD_NOT_AWAITING_PAPER' },
};

/** Seeded cards that no case writes to: one waiting for an update (E2's K-021) and one current. */
export const NEEDS_UPDATE_AT = { ...SOLDERING, code: K021.code };
const CURRENT_AT = BOARD_INTAKE;

/** TC-034: confirm on a card that is not awaiting paper, with and without the tick: the state is judged before the tick. */
export const CONFIRM_STATE_REFUSALS = [
  { title: 'needs update, tick given', at: NEEDS_UPDATE_AT, status: 'needs_update', tick: true, refusal: REFUSED.notUpdated },
  { title: 'needs update, no tick', at: NEEDS_UPDATE_AT, status: 'needs_update', tick: false, refusal: REFUSED.notUpdated },
  { title: 'current, tick given', at: CURRENT_AT, status: 'current', tick: true, refusal: REFUSED.notAwaitingPaper },
  { title: 'current, no tick', at: CURRENT_AT, status: 'current', tick: false, refusal: REFUSED.notAwaitingPaper },
] as const;

/** FR-UPD-05: replacement waits for no spare copy, so no card or history field may speak of one. */
export const SPARE_COPY_FIELD = /spare|copies|copy/i;
