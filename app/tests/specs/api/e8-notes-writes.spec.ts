import { test, expect } from '../../fixtures';
import {
  HALL_RESPONSIBLE,
  READ_NOTE_KEYS,
  RECEIPT_KEYS,
  SANTA,
  WRITE_HALL,
  WRITE_STATION,
  anonymousNote,
} from '../../data/e8-notes';
import { cardAt } from '../../steps/card.steps';
import { notesAt, notesCount, readReport } from '../../steps/note.steps';
import { currentUtcMonth } from '../../utils/date';

// Oracle: docs/test-cases/E8-test-cases.md (TC-037, TC-040); docs/requirements.md FR-NM-01, FR-NM-02, FR-NM-04, RULE-12.
// These cases leave a note, and a note is never deleted: they run only against a server on this machine, freshly seeded
// (the isolatedNotesApiAs fixture skips them elsewhere). They share one station and one report count, so they run one
// after another.
// TC-037 asks for the 31 December 23:59Z and 1 January 00:00Z boundary of the month. The server's clock is injected only
// inside the backend's own tests; nothing over HTTP can set it, so the boundary is not asserted here. What is asserted is
// that the stored month is the current UTC month.

test.describe('Notes left at one Electronics station', () => {
  test.describe.configure({ mode: 'serial' });

  test('FR-NM-01: [TC-037] a left note keeps the card, the month and the text only: no name, role or time', async ({
    hallsApi,
    isolatedNotesApiAs,
  }) => {
    const { stationId, card } = await cardAt(hallsApi, WRITE_STATION);
    const leaver = await isolatedNotesApiAs(HALL_RESPONSIBLE);
    const reader = await isolatedNotesApiAs(SANTA);
    const text = anonymousNote();
    const monthBefore = currentUtcMonth();

    const response = await leaver.leave(stationId, card.code, text);
    const monthAfter = currentUtcMonth();

    expect(response.status()).toBe(201);
    const receipt = await response.json();
    expect(Object.keys(receipt).sort(), 'the receipt gives the id and the month and nothing else').toEqual(RECEIPT_KEYS);
    expect([monthBefore, monthAfter], 'the month stored is the current UTC month').toContain(receipt.month);
    const stored = (await notesAt(reader, stationId)).notes.find((n) => n.id === receipt.id);
    expect(stored, 'the note is in the station list').toBeDefined();
    expect(Object.keys(stored!).sort(), 'the note names no author, role, time or shift').toEqual(READ_NOTE_KEYS);
    expect(stored).toMatchObject({ card_code: card.code, month: receipt.month, text, handled: false });
  });

  test('FR-NM-04: [TC-040] a new note adds one to its own hall and month in the report, and to no other hall or month', async ({
    hallsApi,
    isolatedNotesApiAs,
    reportApi,
  }) => {
    const { stationId, card } = await cardAt(hallsApi, WRITE_STATION);
    const leaver = await isolatedNotesApiAs(HALL_RESPONSIBLE);
    const before = await readReport(reportApi);

    const response = await leaver.leave(stationId, card.code, anonymousNote());
    expect(response.status()).toBe(201);
    const { month } = await response.json();
    const after = await readReport(reportApi);

    expect(after.months, 'the month of the note is listed').toContain(month);
    expect(notesCount(after, WRITE_HALL, month)).toBe(notesCount(before, WRITE_HALL, month) + 1);
    for (const hall of after.halls.filter((h) => h.name !== WRITE_HALL)) {
      for (const m of after.months) {
        expect(notesCount(after, hall.name, m), `${hall.name} notes in ${m}`).toBe(notesCount(before, hall.name, m));
      }
    }
  });
});
