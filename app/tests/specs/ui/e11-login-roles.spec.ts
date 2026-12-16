import { test, expect } from '../../fixtures';
import {
  HALL_RESPONSIBLE,
  labelOf,
  OTHER_HALL_STATION,
  OWN_HALL_STATION,
  PROTECTED_URLS,
  TECHNICIAN,
  SEASONAL_ELF,
  UNKNOWN_TOKEN,
} from '../../data/e11-login-roles';
import { AppPage } from '../../pages/app.page';
import { HallPage } from '../../pages/hall.page';
import { QuestionnairePage } from '../../pages/questionnaire.page';
import { RequestsPage } from '../../pages/requests.page';
import { RolePickerPage } from '../../pages/role-picker.page';
import { ShellPage } from '../../pages/shell.page';
import { signInAs } from '../../steps/session.steps';

// Oracle: docs/test-cases/E11-test-cases.md (TC-001, TC-003, TC-005); docs/requirements.md FR-AUTH-01, FR-AUTH-03,
// FR-AUTH-05. Read only: the cases sign in and out, which writes a session row and nothing else, so they are safe on
// the shared demo server. The refusals of the API behind each screen are in specs/api/e11-login-roles.spec.ts.
// FR-AUTH-03 asserts the prototype's start pages only (G-79): a hall page sends the technician to Requests, the seasonal
// elf to the questionnaire, and the hall responsible of Electronics back to its own hall when it opens another's.

test.describe('TC-001 no session: any address shows the role picker', () => {
  for (const url of PROTECTED_URLS) {
    test(`FR-AUTH-01: [TC-001] opening ${url} with no session shows the role picker and not the page`, async ({ page }) => {
      await new AppPage(page).open(url);

      await new RolePickerPage(page).expectShown();
    });
  }

  test('FR-AUTH-01: [TC-001] opening a page with a token the server does not know shows the role picker', async ({
    page,
  }) => {
    const app = new AppPage(page);
    await app.startWithToken(UNKNOWN_TOKEN);

    await app.open(PROTECTED_URLS[0]);

    await new RolePickerPage(page).expectShown();
  });
});

test.describe('TC-003 a page outside the role\'s set sends it to its start page', () => {
  test('FR-AUTH-03: [TC-003] the technician opening a hall page lands on Requests', async ({ page, hallsApi }) => {
    const electronics = await hallsApi.hallByName(OWN_HALL_STATION.hall);
    await signInAs(page, labelOf(TECHNICIAN));
    const requests = new RequestsPage(page);
    await requests.expectLoaded();

    await new AppPage(page).open(`/halls/${electronics.id}`);

    await requests.expectLoaded();
    await expect(new HallPage(page).stationNames, 'no hall page on screen').toHaveCount(0);
  });

  test('FR-AUTH-03: [TC-003] the seasonal elf opening a hall page lands on the questionnaire', async ({ page, hallsApi }) => {
    const electronics = await hallsApi.hallByName(OWN_HALL_STATION.hall);
    await signInAs(page, labelOf(SEASONAL_ELF));
    const questionnaire = new QuestionnairePage(page);
    await questionnaire.expectLoaded();

    await new AppPage(page).open(`/halls/${electronics.id}`);

    await questionnaire.expectLoaded();
    await expect(new HallPage(page).stationNames, 'no hall page on screen').toHaveCount(0);
  });

  test("FR-AUTH-03: [TC-003] the hall responsible of Electronics opening another hall's page is back on its own hall", async ({
    page,
    hallsApi,
  }) => {
    const electronics = await hallsApi.hallByName(OWN_HALL_STATION.hall);
    const woodcraft = await hallsApi.hallByName(OTHER_HALL_STATION.hall);
    await signInAs(page, labelOf(HALL_RESPONSIBLE));
    const hall = new HallPage(page);
    await expect(page).toHaveURL(new RegExp(`/halls/${electronics.id}$`));
    await expect(hall.station(OWN_HALL_STATION.station).root).toBeVisible();

    await new AppPage(page).open(`/halls/${woodcraft.id}`);

    await expect(page).toHaveURL(new RegExp(`/halls/${electronics.id}$`));
    await expect(hall.station(OWN_HALL_STATION.station).root).toBeVisible();
    await expect(hall.station(OTHER_HALL_STATION.station).root, 'no Woodcraft station on screen').toHaveCount(0);
  });
});

test.describe('TC-005 the Log out button ends the session', () => {
  test('FR-AUTH-05: [TC-005] the header names the role and has Log out as its only control; Log out shows the role picker, and a page opened after it shows the picker too', async ({
    page,
  }) => {
    await signInAs(page, labelOf(HALL_RESPONSIBLE));
    const shell = new ShellPage(page);
    await expect(shell.workingAs).toContainText(labelOf(HALL_RESPONSIBLE));
    await expect(shell.headerButtons, 'the header has one button').toHaveCount(1);
    await expect(shell.headerButtons).toHaveText('Log out');
    await expect(shell.headerDropdowns, 'no role switcher').toHaveCount(0);

    await shell.logout();

    const picker = new RolePickerPage(page);
    await picker.expectShown();
    await new AppPage(page).open(PROTECTED_URLS[1]);
    await picker.expectShown();
  });
});
