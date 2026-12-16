import { test, expect } from '../../fixtures';
import {
  ELECTRONICS,
  HALL_WITH_CLOSED_REQUEST,
  NO_ROLELESS_STATIONS_HALL,
  RETURNER_WORDS,
  SANTA,
  SEEDED_GUIDE_ASKS,
  SEEDED_MONTHS,
  SEEDED_NOTES,
  SEEDED_ROLE_SHARE,
} from '../../data/e10-report';
import { readReport } from '../../steps/note.steps';
import { hallOf, lastMonths, reportAgainstStored } from '../../steps/report.steps';
import { jsonKeys } from '../../utils/json';

// Oracle: docs/test-cases/E10-test-cases.md (TC-084, TC-085, TC-090); docs/requirements.md FR-RPT-01 to 06, FR-RPT-10,
// RULE-08, RULE-09. The report is only read, so these cases run against the shared demo server. Each figure is compared
// with a count made from the station, note and request endpoints (the stored data), and, where the seed fixes it, with the
// seeded number. The current month of a note or guide count may be raised by a write case on a server on this machine, so
// it is asserted as "at least the seeded count"; the two older months are exact. The comparisons with the stored data are
// polled (a hall with a station that has no role has no reader of its notes, so Woodcraft's notes are checked against the
// seed only): a write by another worker between the two reads shows once and is gone on the next read.
// Not asserted here:
//  - TC-085 asks for a close at a UTC month edge. The server's clock is injected only inside the backend's own tests and
//    a request closes at the time of its last confirmation, so no edge can be set over HTTP; the grouping by the UTC month of
//    closing is asserted on the closes the server already holds (BE/test_report.py::test_report_groups_by_month_of_closing_in_utc_and_averages
//    holds the edge itself).
//  - TC-086 (the unit of the average): blocked by DQ-21, so no assertion on avg_days beyond "present exactly when a request closed".
//  - TC-084 "4 of 5 stations = 80%": the share is read from the seeded halls (9 of 9, 2 of 3); a hall cannot be built over HTTP.

test.describe('TC-084 the report counts what the data holds', () => {
  test('FR-RPT-02: [TC-084] the stations with a role are counted per hall: Electronics 9 of 9, Woodcraft 2 of 3', async ({
    reportApi,
    hallsApi,
    notesApiAs,
    requestsApi,
  }) => {
    const report = await readReport(reportApi);
    const sources = { hallsApi, notesApi: await notesApiAs(SANTA), requestsApi };

    for (const { hall, withRole, total } of SEEDED_ROLE_SHARE) {
      const row = hallOf(report, hall);
      expect([row.stations_with_role, row.stations_total], `${hall}: stations with a role, of all`).toEqual([withRole, total]);
    }
    await expect
      .poll(() => reportAgainstStored(reportApi, sources, 'stationsWithRole'), { message: 'stations with a role by hall' })
      .toEqual({});
    await expect
      .poll(() => reportAgainstStored(reportApi, sources, 'stationsTotal'), { message: 'stations by hall' })
      .toEqual({});
  });

  test('FR-RPT-03: [TC-084] the open requests at stations with no role are those of the requests list, and none in a hall where every station has a role', async ({
    reportApi,
    hallsApi,
    notesApiAs,
    requestsApi,
  }) => {
    const sources = { hallsApi, notesApi: await notesApiAs(SANTA), requestsApi };

    await expect
      .poll(() => reportAgainstStored(reportApi, sources, 'openRequestsNoRole'), { message: 'open requests with no role by hall' })
      .toEqual({});
    const report = await readReport(reportApi);
    expect(hallOf(report, NO_ROLELESS_STATIONS_HALL).open_requests_no_role, `${NO_ROLELESS_STATIONS_HALL} has a role at every station`).toBe(0);
  });

  test('FR-RPT-04: [TC-084] the notes of each hall and month are the notes its stations hold; the seeded months are 0, 1, 1 for Electronics and 1, 1, 0 for Woodcraft', async ({
    reportApi,
    hallsApi,
    notesApiAs,
    requestsApi,
  }) => {
    const report = await readReport(reportApi);
    const seeded = lastMonths(report, SEEDED_MONTHS);
    const sources = { hallsApi, notesApi: await notesApiAs(SANTA), requestsApi };

    for (const { hall, byMonth } of SEEDED_NOTES) {
      const [older, previous, current] = seeded.map((month) => hallOf(report, hall).months[month].notes);
      expect([older, previous], `${hall}: notes of the two older months`).toEqual(byMonth.slice(0, 2));
      expect(current, `${hall}: notes of the current month, raised only by a note left since`).toBeGreaterThanOrEqual(byMonth[2]);
    }
    await expect.poll(() => reportAgainstStored(reportApi, sources, 'notes'), { message: 'notes by hall and month' }).toEqual({});
  });

  test('FR-RPT-05: [TC-084] the newcomers\' questions are counted new and already there by month for Electronics, the only hall with a guide', async ({
    reportApi,
  }) => {
    const report = await readReport(reportApi);
    const seeded = lastMonths(report, SEEDED_MONTHS);

    const asks = seeded.map((month) => {
      const { guide_new, guide_repeat } = hallOf(report, SEEDED_GUIDE_ASKS.hall).months[month];
      return { new: guide_new, repeat: guide_repeat };
    });
    expect(asks.slice(0, 2), 'the two older months').toEqual(SEEDED_GUIDE_ASKS.byMonth.slice(0, 2));
    const current = SEEDED_GUIDE_ASKS.byMonth[2];
    expect(asks[2].new, 'new questions of the current month').toBeGreaterThanOrEqual(current.new);
    expect(asks[2].repeat, 'already-there questions of the current month').toBeGreaterThanOrEqual(current.repeat);
    for (const hall of report.halls.filter((h) => h.name !== SEEDED_GUIDE_ASKS.hall)) {
      for (const [month, figures] of Object.entries(hall.months)) {
        expect([figures.guide_new, figures.guide_repeat], `${hall.name} guide counts in ${month}`).toEqual([0, 0]);
      }
    }
  });

  test('FR-RPT-06: [TC-084] the sheets in the binders and the open questions of each hall are those its stations hold', async ({
    reportApi,
    hallsApi,
    notesApiAs,
    requestsApi,
  }) => {
    const sources = { hallsApi, notesApi: await notesApiAs(SANTA), requestsApi };

    await expect
      .poll(() => reportAgainstStored(reportApi, sources, 'printedSheets'), { message: 'printed sheets by hall' })
      .toEqual({});
    await expect
      .poll(() => reportAgainstStored(reportApi, sources, 'openQuestions'), { message: 'open questions by hall' })
      .toEqual({});
    const report = await readReport(reportApi);
    expect(hallOf(report, ELECTRONICS).printed_sheets, 'Electronics has a guide with printed sheets').toBeGreaterThan(0);
  });
});

test.describe('TC-085 a request is counted in the UTC month it closed', () => {
  test('FR-RPT-01: [TC-085] the closed requests of each hall are listed in the UTC month of their closing, and a close-only month is listed', async ({
    reportApi,
    hallsApi,
    notesApiAs,
    requestsApi,
  }) => {
    const sources = { hallsApi, notesApi: await notesApiAs(SANTA), requestsApi };

    await expect
      .poll(() => reportAgainstStored(reportApi, sources, 'closedRequests'), { message: 'closed requests by hall and UTC month of closing' })
      .toEqual({});
    const report = await readReport(reportApi);
    const closedMonths = Object.values(hallOf(report, HALL_WITH_CLOSED_REQUEST).months).filter((m) => m.closed_requests > 0);
    expect(closedMonths.length, `${HALL_WITH_CLOSED_REQUEST} has a seeded closed request`).toBeGreaterThan(0);
  });

  test('FR-RPT-01: [TC-085] a hall-month has an average of days exactly when a request closed in it', async ({ reportApi }) => {
    const report = await readReport(reportApi);

    for (const hall of report.halls) {
      for (const [month, figures] of Object.entries(hall.months)) {
        const label = `${hall.name} in ${month}`;
        if (figures.closed_requests === 0) expect(figures.avg_days, `${label}: no request closed`).toBeNull();
        else expect(figures.avg_days, `${label}: ${figures.closed_requests} closed`).toBeGreaterThanOrEqual(0);
      }
    }
  });
});

test.describe('TC-090 no returner count in the report', () => {
  test('FR-RPT-10: [TC-090] no key of the report names a returner, a slip, the first weeks, the questionnaire or an answer', async ({
    reportApi,
  }) => {
    const response = await reportApi.read();
    expect(response.status(), 'GET report').toBe(200);

    const keys = jsonKeys(await response.text()).map((key) => key.toLowerCase());
    expect(keys.length, 'keys read from the report').toBeGreaterThan(0);
    expect(keys.filter((key) => RETURNER_WORDS.some((word) => key.includes(word)))).toEqual([]);
  });
});
