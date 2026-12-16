import { expect, type Locator, type Page } from '@playwright/test';
import {
  cardLink,
  cardTitle,
  editLink,
  notAssignedNote,
  printArea,
  printAreaLine,
  printAreaSteps,
  printAreaTitle,
  printBlockedMessage,
  printButton,
  statusBadge,
} from '../locators/station-cards.locators';

/** The cards of one station: the card list on the left, the selected card on the right. */
export class StationCardsPage {
  readonly printButton: Locator;
  readonly printBlockedMessage: Locator;
  readonly title: Locator;
  readonly editLink: Locator;
  readonly notAssignedNote: Locator;
  readonly printAreaTitle: Locator;
  readonly printAreaSteps: Locator;

  constructor(private readonly page: Page) {
    this.printButton = printButton(page);
    this.printBlockedMessage = printBlockedMessage(page);
    this.title = cardTitle(page);
    this.editLink = editLink(page);
    this.notAssignedNote = notAssignedNote(page);
    this.printAreaTitle = printAreaTitle(page);
    this.printAreaSteps = printAreaSteps(page);
  }

  async expectLoaded() {
    await expect(this.page).toHaveURL(/\/stations\/\d+\/cards/);
    await expect(this.title).toBeVisible();
  }

  async selectCard(code: string) {
    await cardLink(this.page, code).click();
    await expect(this.page).toHaveURL(new RegExp(`/cards/${code}$`));
  }

  statusBadge(label: string): Locator {
    return statusBadge(this.page, label);
  }

  /** Clicks Print card; the browser print dialog is not driven, the sheet it would print is read instead. */
  async print() {
    await this.printButton.click();
    await expect(printArea(this.page)).toBeAttached();
    await this.page.emulateMedia({ media: 'print' });
  }

  printLine(line: RegExp): Locator {
    return printAreaLine(this.page, line);
  }

  async openEdit() {
    await this.editLink.click();
    await expect(this.page).toHaveURL(/\/cards\/[^/]+\/edit$/);
  }
}
