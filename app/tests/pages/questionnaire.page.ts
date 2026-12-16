import { expect, type Locator, type Page } from '@playwright/test';
import {
  addressInput,
  answersHeading,
  answersLine,
  contactRadio,
  emailInput,
  formHeading,
  hallSelect,
  languageSelect,
  pageBody,
  sendButton,
  stationOption,
  stationSelect,
  thankYou,
  yearsInput,
} from '../locators/questionnaire.locators';

/** The pre-season questionnaire: the form and, for Santa, the count of answers below it. */
export class QuestionnairePage {
  readonly hallSelect: Locator;
  readonly stationSelect: Locator;
  readonly emailInput: Locator;
  readonly addressInput: Locator;
  readonly thankYou: Locator;
  readonly answersHeading: Locator;
  readonly answersLine: Locator;
  readonly body: Locator;

  constructor(private readonly page: Page) {
    this.hallSelect = hallSelect(page);
    this.stationSelect = stationSelect(page);
    this.emailInput = emailInput(page);
    this.addressInput = addressInput(page);
    this.thankYou = thankYou(page);
    this.answersHeading = answersHeading(page);
    this.answersLine = answersLine(page);
    this.body = pageBody(page);
  }

  async expectLoaded() {
    await expect(this.page).toHaveURL(/\/questionnaire$/);
    await expect(formHeading(this.page)).toBeVisible();
  }

  stationOption(name: string): Locator {
    return stationOption(this.page, name);
  }

  contactRadio(way: 'email' | 'post'): Locator {
    return contactRadio(this.page, way);
  }

  async chooseHall(name: string) {
    await this.hallSelect.selectOption({ label: name });
  }

  async chooseStation(name: string) {
    await this.stationSelect.selectOption({ label: name });
  }

  async fillYears(years: string) {
    await yearsInput(this.page).fill(years);
  }

  async chooseLanguage(name: string) {
    await languageSelect(this.page).selectOption({ label: name });
  }

  async chooseContact(way: 'email' | 'post') {
    await this.contactRadio(way).check();
  }

  async fillEmail(email: string) {
    await this.emailInput.fill(email);
  }

  async fillAddress(address: string) {
    await this.addressInput.fill(address);
  }

  async send() {
    await sendButton(this.page).click();
  }
}
