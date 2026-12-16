import { expect, type Locator, type Page } from '@playwright/test';
import {
  boardOption,
  boardSelect,
  cardCheckbox,
  fileButton,
  formAlert,
  hallSelect,
  reasonInput,
  requestRows,
  stationSelect,
  stopCardTick,
} from '../locators/requests.locators';

/** Board change requests: the filing form above the progress table. */
export class RequestsPage {
  readonly fileButton: Locator;
  readonly alert: Locator;
  readonly requestRows: Locator;

  constructor(private readonly page: Page) {
    this.fileButton = fileButton(page);
    this.alert = formAlert(page);
    this.requestRows = requestRows(page);
  }

  async expectLoaded() {
    await expect(this.page).toHaveURL(/\/requests$/);
    await expect(hallSelect(this.page)).toBeVisible();
    await expect(this.requestRows.first()).toBeVisible();
  }

  async chooseHall(name: string) {
    await hallSelect(this.page).selectOption({ label: name });
  }

  async chooseStation(name: string) {
    await stationSelect(this.page).selectOption({ label: name });
  }

  async chooseBoard(code: string) {
    const value = await boardOption(this.page, code).getAttribute('value');
    expect(value, `board ${code} offered by the form`).not.toBeNull();
    await boardSelect(this.page).selectOption(value!);
  }

  async chooseBoardAt(hall: string, station: string, board: string) {
    await this.chooseHall(hall);
    await this.chooseStation(station);
    await this.chooseBoard(board);
  }

  cardCheckbox(code: string): Locator {
    return cardCheckbox(this.page, code);
  }

  async tickCard(code: string) {
    await this.cardCheckbox(code).check();
  }

  async fillReason(text: string) {
    await reasonInput(this.page).fill(text);
  }

  get stopCardTick(): Locator {
    return stopCardTick(this.page);
  }

  async tickStopCard() {
    await this.stopCardTick.check();
  }

  async file() {
    await this.fileButton.click();
  }
}
