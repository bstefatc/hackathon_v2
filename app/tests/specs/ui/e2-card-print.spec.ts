import { test, expect } from '../../fixtures';
import {
  CONTENT_HINT,
  K014,
  K021,
  PRINT_BLOCKED_TEXT,
  PRINTABLE_CARDS,
  PRINTED_LINE,
  SOLDERING,
} from '../../data/e2-cards';
import { CardEditPage } from '../../pages/card-edit.page';
import { openCardAsSanta } from '../../steps/card.steps';

// Oracle: docs/test-cases/E2-test-cases.md (TC-013, TC-015); docs/requirements.md FR-CARD-04/05, RULE-16, FR-CARD-07/08.
// Read-only against the shared demo server. The browser print dialog is not driven: window.print() is a
// no-op in headless Chromium, so the sheet it would print is read with print media emulated.

test.describe('TC-013 print on screen', () => {
  test('FR-CARD-04: [TC-013] a needs-update card shows its status, a disabled Print card button and why', async ({
    page,
  }) => {
    const cards = await openCardAsSanta(page, SOLDERING.hall, SOLDERING.station, K021.code);

    await expect(cards.statusBadge(K021.statusLabel)).toBeVisible();
    await expect(cards.printButton).toBeDisabled();
    await expect(cards.printBlockedMessage).toHaveText(PRINT_BLOCKED_TEXT);
  });

  for (const seeded of PRINTABLE_CARDS) {
    test(`FR-CARD-05: [TC-013] ${seeded.code} (${seeded.status}) can be printed and the sheet carries code, revision and date`, async ({
      page,
    }) => {
      const cards = await openCardAsSanta(page, SOLDERING.hall, SOLDERING.station, seeded.code);
      await expect(cards.statusBadge(seeded.statusLabel)).toBeVisible();
      await expect(cards.printButton).toBeEnabled();
      await expect(cards.printBlockedMessage).toHaveCount(0);

      await cards.print();

      await expect(cards.printAreaTitle).toHaveText(seeded.title);
      await expect(cards.printAreaSteps).toHaveText(seeded.steps);
      await expect(
        cards.printLine(new RegExp(`${seeded.code} · ${seeded.boardCode} · ${SOLDERING.station} · Revision ${seeded.revision}`)),
      ).toBeVisible();
      await expect(cards.printLine(PRINTED_LINE)).toBeVisible();
    });
  }
});

test.describe('TC-015 edit form guidance', () => {
  test('FR-CARD-07: [TC-015] the edit form shows the content guidance (display only, enforcement is not tested)', async ({
    page,
  }) => {
    const cards = await openCardAsSanta(page, SOLDERING.hall, SOLDERING.station, K014.code);

    await cards.openEdit();

    const edit = new CardEditPage(page, K014.code);
    await edit.expectLoaded();
    await expect(edit.contentHint).toHaveText(CONTENT_HINT);
  });
});
