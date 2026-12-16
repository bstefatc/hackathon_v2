import { expect, type Locator, type Page } from '@playwright/test';
import {
  anyFreeElfSelect,
  cancelButton,
  chooseLine,
  confirmButton,
  elfCodeCell,
  elfGroups,
  elfOptionByCode,
  elfOptions,
  freeElfSelect,
  groupedElfOptions,
  newLanguageWarning,
  positionRow,
  positionsHeading,
  refusalAlert,
  removeButton,
  removeDialog,
  rowCells,
  selectButton,
  selectDialog,
} from '../locators/positions.locators';

/** The positions of one station: a row per position, a dropdown of free elves in each free row. */
export class PositionsPage {
  readonly dialog: Locator;
  readonly warning: Locator;
  readonly removeDialog: Locator;
  /** The red line above the table: "Choose a free elf from the list first." and the other refusals. */
  readonly alert: Locator;

  constructor(private readonly page: Page) {
    this.dialog = selectDialog(page);
    this.warning = newLanguageWarning(this.dialog);
    this.removeDialog = removeDialog(page);
    this.alert = refusalAlert(page);
  }

  row(positionNumber: number): Locator {
    return positionRow(this.page, positionNumber);
  }

  /** The cells of a row: the position, the elf's code, years and language, and the action. */
  cells(positionNumber: number): Locator {
    return rowCells(this.row(positionNumber));
  }

  /** The worker code of the elf in a filled row. */
  elfCode(positionNumber: number): Locator {
    return elfCodeCell(this.row(positionNumber));
  }

  /** The dropdown of free elves in a free position's row. */
  freeSelect(positionNumber: number): Locator {
    return freeElfSelect(this.page, positionNumber);
  }

  /** A dropdown of free elves: the page's first free row. */
  get anyFreeSelect(): Locator {
    return anyFreeElfSelect(this.page);
  }

  selectButton(positionNumber: number): Locator {
    return selectButton(this.page, positionNumber);
  }

  removeButton(positionNumber: number): Locator {
    return removeButton(this.page, positionNumber);
  }

  /** The options of a dropdown that name an elf: the "— choose —" line is not one. */
  elfOptions(select: Locator): Locator {
    return groupedElfOptions(select);
  }

  elfOption(select: Locator, code: string): Locator {
    return elfOptionByCode(select, code);
  }

  /** The labels of the groups of a dropdown, in the order shown. */
  groupLabels(select: Locator): Promise<string[]> {
    return elfGroups(select).evaluateAll((groups) => groups.map((g) => (g as HTMLOptGroupElement).label));
  }

  /** The number the "— choose a free elf (N) —" line announces. */
  async announcedFreeCount(select: Locator): Promise<number> {
    const text = await chooseLine(select).textContent();
    return Number(/\((\d+)\)/.exec(text ?? '')?.[1]);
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

  /** Clicks Select as it is: with no elf chosen the page answers with a red line and opens no dialog. */
  async clickSelect(positionNumber: number) {
    await selectButton(this.page, positionNumber).click();
  }

  /**
   * Esc closes the open dialog as Cancel does. The dialog's Escape listener can come a render after the dialog is on
   * screen (the Radix layer registers itself in an effect), so a key pressed in that gap is ignored: press again until
   * the dialog is gone. A dialog that never closes on Esc still fails here.
   */
  async pressEscape() {
    await expect(cancelButton(this.dialog)).toBeFocused();
    await expect(async () => {
      await this.page.keyboard.press('Escape');
      await expect(this.dialog).toBeHidden({ timeout: 1000 });
    }).toPass();
  }

  /** "Yes, select": the elf is placed and the dialog closes. */
  async confirmSelect() {
    await confirmButton(this.dialog, 'Yes, select').click();
    await expect(this.dialog).toBeHidden();
  }

  /** Clicks Remove: the dialog that names the elf, the position and the station opens; nothing is written yet. */
  async askToRemove(positionNumber: number) {
    await removeButton(this.page, positionNumber).click();
    await expect(this.removeDialog).toBeVisible();
  }

  async cancelRemove() {
    await cancelButton(this.removeDialog).click();
    await expect(this.removeDialog).toBeHidden();
  }

  /** "Yes, remove": the elf is freed and the dialog closes. */
  async confirmRemove() {
    await confirmButton(this.removeDialog, 'Yes, remove').click();
    await expect(this.removeDialog).toBeHidden();
  }
}
