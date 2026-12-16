import { test, expect } from '../../fixtures';
import {
  HALL_RESPONSIBLE,
  NOTE_NAMES_TIME_OR_SHIFT,
  REFUSAL_CARD,
  REFUSED_NOTES,
  REPORT_ALLOWED_KEYS,
  REPORT_FORBIDDEN_WORDS,
  SANTA,
  TILE_NOTE_FLAG,
  TILE_READER_ROLES,
  WRITE_HALL,
} from '../../data/e8-notes';
import { cardAt } from '../../steps/card.steps';
import { notesAt, readReport, stationTilesOfEveryHall } from '../../steps/note.steps';
import { jsonKeys } from '../../utils/json';

// Oracle: docs/test-cases/E8-test-cases.md (TC-038, TC-040); docs/requirements.md FR-NM-01, FR-NM-02, FR-NM-04, RULE-12,
// VAL-05. Read only against the shared demo server: every note below is refused before anything is written, and the
// tiles and the report are only read. The notes that are accepted (TC-037, and the report count after one, TC-040) are
// in e8-notes-writes.spec.ts, for an isolated server. The person-name rule of VAL-05 has no oracle yet (G-71): no case.

test.describe('TC-038 a note that names a time or a shift is refused', () => {
  for (const { name, text } of REFUSED_NOTES) {
    test(`VAL-05: [TC-038] ${name} is refused with 422 NOTE_NAMES_TIME_OR_SHIFT and no note is stored`, async ({
      hallsApi,
      notesApiAs,
    }) => {
      const { stationId, card } = await cardAt(hallsApi, REFUSAL_CARD);
      const leaver = await notesApiAs(HALL_RESPONSIBLE);
      const reader = await notesApiAs(SANTA);
      const before = await notesAt(reader, stationId);

      const response = await leaver.leave(stationId, card.code, text);

      expect(response.status()).toBe(NOTE_NAMES_TIME_OR_SHIFT.status);
      expect(await response.json()).toMatchObject({
        code: NOTE_NAMES_TIME_OR_SHIFT.code,
        detail: NOTE_NAMES_TIME_OR_SHIFT.detail,
      });
      expect((await notesAt(reader, stationId)).notes, 'the station keeps the notes it had').toEqual(before.notes);
    });
  }
});

test.describe('TC-040 notes are counted by hall and month only', () => {
  for (const role of TILE_READER_ROLES) {
    test(`FR-NM-04: [TC-040] a station tile read as ${role} has no note count, only the reader flag`, async ({
      hallsApi,
      hallsApiAs,
    }) => {
      const hall = await hallsApi.hallByName(WRITE_HALL);
      const tiles = (await (await hallsApiAs(role)).hall(hall.id)).stations;

      expect(tiles.length, 'the hall has station tiles').toBeGreaterThan(0);
      for (const tile of tiles) {
        expect(
          Object.keys(tile).filter((key) => /note/i.test(key)),
          `note keys of the tile ${tile.name}`,
        ).toEqual([TILE_NOTE_FLAG]);
        expect(typeof tile.can_read_notes, `${TILE_NOTE_FLAG} of ${tile.name}`).toBe('boolean');
      }
    });
  }

  test('FR-NM-04: [TC-040] no station tile of any hall carries a note count', async ({ hallsApi }) => {
    const tiles = await stationTilesOfEveryHall(hallsApi);

    expect(tiles.length, 'station tiles read').toBeGreaterThan(0);
    const noteKeys = tiles.flatMap((tile) => Object.keys(tile)).filter((key) => /note/i.test(key));
    expect([...new Set(noteKeys)]).toEqual([TILE_NOTE_FLAG]);
  });

  test('FR-NM-04: [TC-040] the report gives every hall a note count for every month, and counts the notes a station holds', async ({
    hallsApi,
    notesApiAs,
    reportApi,
  }) => {
    const { stationId } = await cardAt(hallsApi, REFUSAL_CARD);
    const held = (await notesAt(await notesApiAs(SANTA), stationId)).notes;

    const report = await readReport(reportApi);

    expect(report.halls.length, 'halls in the report').toBeGreaterThan(0);
    for (const hall of report.halls) {
      expect(Object.keys(hall.months), `months of ${hall.name}`).toEqual(report.months);
      for (const [month, counts] of Object.entries(hall.months)) {
        expect(Number.isInteger(counts.notes), `notes of ${hall.name} in ${month}`).toBe(true);
        expect(counts.notes).toBeGreaterThanOrEqual(0);
      }
    }
    const electronics = report.halls.find((h) => h.name === WRITE_HALL)!;
    expect(held.length, 'the station holds seeded notes').toBeGreaterThan(0);
    for (const note of held) {
      const sameMonth = held.filter((n) => n.month === note.month).length;
      expect(report.months, `the month ${note.month} of a station note`).toContain(note.month);
      expect(electronics.months[note.month].notes, `${WRITE_HALL} notes in ${note.month}`).toBeGreaterThanOrEqual(sameMonth);
    }
  });

  test('FR-NM-04: [TC-040] the report has no station, shift or person key', async ({ reportApi }) => {
    const response = await reportApi.read();
    expect(response.status(), 'GET report').toBe(200);

    const offenders = jsonKeys(await response.text()).filter(
      (key) => REPORT_FORBIDDEN_WORDS.some((word) => key.includes(word)) && !REPORT_ALLOWED_KEYS.includes(key),
    );

    expect(offenders, 'report keys that name a station, a shift or a person').toEqual([]);
  });
});
