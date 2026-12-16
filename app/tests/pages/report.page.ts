import { expect, type Locator, type Page } from '@playwright/test';
import { cellAt, columnHeaders, guideTable, hallRow, hallTable } from '../locators/report.locators';

/** The Report tab: figures by hall and month, in two tables. Cells are found by the header above them. */
export class ReportPage {
  constructor(private readonly page: Page) {}

  async expectLoaded() {
    await expect(this.page).toHaveURL(/\/report$/);
    await expect(hallTable(this.page)).toBeVisible();
    await expect(guideTable(this.page)).toBeVisible();
  }

  private async cell(table: Locator, hall: string, header: string): Promise<Locator> {
    const headers = (await columnHeaders(table).allTextContents()).map((text) => text.trim());
    const index = headers.indexOf(header);
    if (index < 0) throw new Error(`no column "${header}" in the report table; columns: ${headers.join(' | ')}`);
    return cellAt(hallRow(this.page, table, hall), index);
  }

  /** "9 of 9": the stations of the hall with a responsible role, of all its stations. */
  stationsWithRole(hall: string): Promise<Locator> {
    return this.cell(hallTable(this.page), hall, 'Stations with a role');
  }

  openRequestsWithNoRole(hall: string): Promise<Locator> {
    return this.cell(hallTable(this.page), hall, 'Open requests with no role');
  }

  notes(hall: string, month: string): Promise<Locator> {
    return this.cell(hallTable(this.page), hall, `Notes ${month}`);
  }

  newQuestions(hall: string, month: string): Promise<Locator> {
    return this.cell(guideTable(this.page), hall, `New ${month}`);
  }

  repeatQuestions(hall: string, month: string): Promise<Locator> {
    return this.cell(guideTable(this.page), hall, `Already there ${month}`);
  }

  sheetsInBinders(hall: string): Promise<Locator> {
    return this.cell(guideTable(this.page), hall, 'Sheets in binders');
  }

  openQuestions(hall: string): Promise<Locator> {
    return this.cell(guideTable(this.page), hall, 'Open questions');
  }
}
