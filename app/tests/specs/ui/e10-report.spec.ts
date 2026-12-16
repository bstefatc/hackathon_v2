import { test, expect } from '../../fixtures';
import { ELECTRONICS, SCREEN_HALLS, SEEDED_ROLE_SHARE } from '../../data/e10-report';
import { readReport } from '../../steps/note.steps';
import { hallOf, openReportAsSanta } from '../../steps/report.steps';

// Oracle: docs/test-cases/E10-test-cases.md (TC-084); docs/requirements.md FR-RPT-02 to 06, RULE-08. Read only against
// the shared demo server. The screen is compared with the report the API serves at the same time, so a figure that is
// wrong or missing on the screen fails here whatever the month the server was seeded in; the share of stations with a
// role is also checked against the seed. The API cases compare the figures with the stored data (e10-report.spec.ts).

test.describe('TC-084 the Report tab shows the counts of the report', () => {
  test('FR-RPT-02: [TC-084] Santa sees the stations with a role of each hall as "9 of 9" and "2 of 3"', async ({ page }) => {
    const report = await openReportAsSanta(page);

    for (const { hall, withRole, total } of SEEDED_ROLE_SHARE) {
      await expect(await report.stationsWithRole(hall), `${hall}: stations with a role`).toHaveText(`${withRole} of ${total}`);
    }
  });

  test('FR-RPT-03: [TC-084] the open requests with no role, the notes and the guide counts on screen are the figures of the report', async ({
    page,
    reportApi,
  }) => {
    const figures = await readReport(reportApi);
    const report = await openReportAsSanta(page);

    for (const hall of SCREEN_HALLS) {
      const row = hallOf(figures, hall);
      await expect(await report.openRequestsWithNoRole(hall), `${hall}: open requests with no role`).toHaveText(
        String(row.open_requests_no_role),
      );
      for (const month of figures.months) {
        const { notes, guide_new, guide_repeat } = row.months[month];
        await expect(await report.notes(hall, month), `${hall}: notes ${month}`).toHaveText(String(notes));
        await expect(await report.newQuestions(hall, month), `${hall}: new questions ${month}`).toHaveText(String(guide_new));
        await expect(await report.repeatQuestions(hall, month), `${hall}: already-there questions ${month}`).toHaveText(
          String(guide_repeat),
        );
      }
    }
  });

  test('FR-RPT-06: [TC-084] the sheets in the binders and the open questions on screen are those of the report', async ({
    page,
    reportApi,
  }) => {
    const figures = await readReport(reportApi);
    const report = await openReportAsSanta(page);

    const electronics = hallOf(figures, ELECTRONICS);
    await expect(await report.sheetsInBinders(ELECTRONICS), 'Electronics: sheets in binders').toHaveText(
      String(electronics.printed_sheets),
    );
    await expect(await report.openQuestions(ELECTRONICS), 'Electronics: open questions').toHaveText(
      String(electronics.open_questions),
    );
  });
});
