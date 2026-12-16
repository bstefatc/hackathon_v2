import { test, expect } from '../../fixtures';
import type { RequestOut } from '../../api/types';
import { K014, K015, K021, SOLDERING } from '../../data/e2-cards';
import {
  FORM_REFUSED,
  LOCKED_CARD_NOTE,
  RED_BELL_NAME,
  REASON,
  SOLDERING_EL01,
  SOLDERING_EL02,
  SOLDERING_ROLE_LABEL,
  TOO_SHORT_REASON,
  WAITING_GROUPS,
} from '../../data/e3-requests';
import { openHallAsSanta, signInAsSanta } from '../../steps/session.steps';
import { openRequestsAsSanta, openWaitingAsSanta } from '../../steps/request.steps';

// Oracle: docs/test-cases/E3-test-cases.md (TC-017, 018, 019, 021, 028, 029); docs/requirements.md FR-CHG-01..03, 06,
// FR-VIS-01..03.
// Read-only against the shared demo server: every submit below is refused (by the form or by the server) before
// anything is written. The filings that succeed are in e3-board-change-writes.spec.ts, for an isolated server.

test.describe('TC-017 / TC-018 the filing form refuses an incomplete request', () => {
  test('FR-CHG-01: [TC-017][TC-018] the form names what is still missing, hall, station, board, then a ticked card, and files nothing', async ({
    page,
  }) => {
    const requests = await openRequestsAsSanta(page);
    const rowsBefore = await requests.requestRows.count();
    await requests.tickStopCard();

    await requests.file();
    await expect(requests.alert).toHaveText(FORM_REFUSED.noHall);
    await requests.chooseHall(SOLDERING_EL01.hall);
    await requests.file();
    await expect(requests.alert).toHaveText(FORM_REFUSED.noStation);
    await requests.chooseStation(SOLDERING_EL01.station);
    await requests.file();
    await expect(requests.alert).toHaveText(FORM_REFUSED.noBoard);
    await requests.chooseBoard(SOLDERING_EL01.board);
    await requests.file();
    await expect(requests.alert, 'zero ticked cards').toHaveText(FORM_REFUSED.noCards);

    await expect(requests.requestRows).toHaveCount(rowsBefore);
  });

  test('FR-CHG-01: [TC-017] a reason that is too short is refused with the server message and no row is added', async ({
    page,
  }) => {
    const requests = await openRequestsAsSanta(page);
    const rowsBefore = await requests.requestRows.count();
    await requests.chooseBoardAt(SOLDERING_EL01.hall, SOLDERING_EL01.station, SOLDERING_EL01.board);
    await requests.tickCard(K014.code);
    await requests.fillReason(TOO_SHORT_REASON);
    await requests.tickStopCard();

    await requests.file();

    await expect(requests.alert).toHaveText(FORM_REFUSED.reasonTooShort);
    await expect(requests.requestRows).toHaveCount(rowsBefore);
  });
});

test.describe('TC-019 a STOP card already hangs on a card', () => {
  test('FR-CHG-03: [TC-019] K-021 is shown disabled with "already under a STOP card" and cannot be ticked', async ({
    page,
  }) => {
    const requests = await openRequestsAsSanta(page);

    await requests.chooseBoardAt(SOLDERING_EL02.hall, SOLDERING_EL02.station, SOLDERING_EL02.board);

    const k021 = requests.cardCheckbox(K021.code);
    await expect(k021).toBeDisabled();
    await expect(k021).not.toBeChecked();
    await expect(k021).toHaveAccessibleName(new RegExp(LOCKED_CARD_NOTE.replace(/[()]/g, '\\$&')));
  });
});

test.describe('TC-021 the file button waits for the STOP tick', () => {
  test('FR-CHG-06: [TC-021] "Board replaced" is hidden until the STOP card is ticked, and hidden again when it is cleared', async ({
    page,
  }) => {
    const requests = await openRequestsAsSanta(page);
    await requests.chooseBoardAt(SOLDERING_EL01.hall, SOLDERING_EL01.station, SOLDERING_EL01.board);
    await requests.tickCard(K014.code);
    await requests.fillReason(REASON);
    await expect(requests.fileButton, 'cards and reason given, STOP tick not yet').toBeHidden();

    await requests.tickStopCard();
    await expect(requests.fileButton).toBeVisible();

    await requests.stopCardTick.uncheck();
    await expect(requests.fileButton).toBeHidden();
  });
});

test.describe('TC-028 bells on the halls and station tiles', () => {
  test('FR-VIS-01: [TC-028] a hall tile shows its open requests on the red bell and no bell when it has none', async ({
    page,
    requestsApi,
  }) => {
    const requests = (await (await requestsApi.list()).json()) as RequestOut[];
    const open = (hall: string) => requests.filter((r) => r.hall.name === hall && r.state === 'open').length;
    expect(open('Electronics'), 'Electronics has open requests').toBeGreaterThan(0);
    expect(open('Woodcraft'), 'Woodcraft has none open (its one request is closed)').toBe(0);

    const halls = await signInAsSanta(page);

    await expect(halls.redBell('Electronics')).toHaveAccessibleName(RED_BELL_NAME(open('Electronics')));
    await expect(halls.redBell('Woodcraft')).toHaveCount(0);
  });

  test('FR-VIS-02: [TC-028] a station tile shows the number of its cards that are not current', async ({
    page,
    hallsApi,
  }) => {
    const tile = await hallsApi.stationTile(SOLDERING.hall, SOLDERING.station);
    const detail = await hallsApi.station(tile.id);
    const notCurrent = detail.boards.flatMap((b) => b.cards).filter((c) => c.status !== 'current').length;
    expect(notCurrent, 'Soldering holds K-015 and K-021').toBeGreaterThan(0);

    const electronics = await openHallAsSanta(page, SOLDERING.hall);

    await expect(electronics.station(SOLDERING.station).redBell).toHaveAccessibleName(RED_BELL_NAME(notCurrent));
  });
});

test.describe('TC-029 the waiting list on screen', () => {
  test('FR-VIS-03: [TC-029] K-021 is listed under "Update the card" and K-015 under "Replace the paper", each with its station and role', async ({
    page,
  }) => {
    const waiting = await openWaitingAsSanta(page);
    const where = `${SOLDERING.hall} › ${SOLDERING.station}`;

    const update = waiting.row(WAITING_GROUPS.update.heading, K021.code);
    await expect(update).toContainText(where);
    await expect(update).toContainText(SOLDERING_ROLE_LABEL);
    const replace = waiting.row(WAITING_GROUPS.replace.heading, K015.code);
    await expect(replace).toContainText(where);
    await expect(replace).toContainText(SOLDERING_ROLE_LABEL);

    await expect(waiting.row(WAITING_GROUPS.replace.heading, K021.code), 'K-021 is not in the second group').toHaveCount(0);
    await expect(waiting.row(WAITING_GROUPS.update.heading, K015.code), 'K-015 is not in the first group').toHaveCount(0);
  });
});
