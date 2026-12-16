import { test, expect } from '../../fixtures';
import { K021, SOLDERING } from '../../data/e2-cards';
import { LATHE, NOT_ASSIGNED_NOTE } from '../../data/e4-revisions';
import { openCardAsSanta, openStationCardsAsSanta } from '../../steps/card.steps';

// Oracle: docs/test-cases/E4-test-cases.md (TC-031); docs/requirements.md FR-VIS-05, EC-03, FR-UPD-01.
// Read-only against the shared demo server. FR-VIS-05 is Unresolved (DQ-01): the prototype hides the edit action
// and says why, which is what is asserted. The refused save itself is in specs/api/e4-new-revision.spec.ts.
// Whether the Lathe card is current or needs update depends on whether E3 TC-027 ran first; the edit action is
// hidden in both ("Edit" and "Update card" are one locator).

test.describe('TC-031 no edit action at a station with no responsible role', () => {
  test('FR-VIS-05: [TC-031] the cards of the Lathe offer no Edit or Update card button and say that no responsible is assigned', async ({
    page,
  }) => {
    const cards = await openStationCardsAsSanta(page, LATHE.hall, LATHE.station);

    await expect(cards.notAssignedNote).toHaveText(NOT_ASSIGNED_NOTE);
    await expect(cards.editLink).toHaveCount(0);
  });

  test('FR-UPD-01: [TC-031] contrast: a station with a role offers Santa the Update card button on a needs-update card', async ({
    page,
  }) => {
    const cards = await openCardAsSanta(page, SOLDERING.hall, SOLDERING.station, K021.code);

    await expect(cards.editLink).toBeVisible();
    await expect(cards.notAssignedNote).toHaveCount(0);
  });
});
