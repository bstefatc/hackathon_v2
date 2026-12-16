import { expect, type Locator, type Page } from '@playwright/test';
import {
  cancelButton,
  elfOptions,
  freeElfSelect,
  newLanguageWarning,
  positionsHeading,
  selectButton,
  selectDialog,
} from '../locators/positions.locators';

/** The positions of one station: a row per position, a dropdown of free elves in each free row. */
export class PositionsPage {
  readonly dialog: Locator;
  readonly warning: Locator;

  constructor(private readonly page: Page) {
    this.dialog = selectDialog(page);
    this.warning = newLanguageWarning(this.dialog);
  }

  async expectLoaded() {
    await expect(this.page).toHaveURL(/\/stations\/\d+\/positions$/);
    await expect(positionsHeading(this.page)).toBeVisible();
  }

  /** Picks a free elf who reads the language in a position's dropdown: any one will do, the first listed. */
  async chooseElf(positionNumber: number, languageName: string) {
    const select = freeElfSelect(this.page, positionNumber);
    const text = await elfOptions(select, languageName).first().textContent();
    await select.selectOption({ label: text! });
  }

  /** Clicks Select: the one-way dialog opens, nothing is written until "Yes, select". */
  async askToSelect(positionNumber: number) {
    await selectButton(this.page, positionNumber).click();
    await expect(this.dialog).toBeVisible();
  }

  async cancel() {
    await cancelButton(this.dialog).click();
    await expect(this.dialog).toBeHidden();
  }
}
