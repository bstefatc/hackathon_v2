import type { Locator, Page } from '@playwright/test';

export const cardList = (page: Page): Locator => page.getByRole('navigation', { name: 'Boards and cards' });

export const cardLink = (page: Page, code: string): Locator =>
  cardList(page).getByRole('link', { name: new RegExp(`^${code} ·`) });

/** The right-hand panel that shows the selected card. */
export const cardPanel = (page: Page): Locator => page.getByRole('region', { name: 'Card', exact: true });

export const cardTitle = (page: Page): Locator => cardPanel(page).getByRole('heading', { level: 2 });

export const statusBadge = (page: Page, label: string): Locator => cardPanel(page).getByText(label, { exact: true });

export const printButton = (page: Page): Locator => page.getByRole('button', { name: 'Print card' });

export const printBlockedMessage = (page: Page): Locator =>
  page.getByText('Printing is not available: first update the card for the new board.');

export const editLink = (page: Page): Locator => cardPanel(page).getByRole('link', { name: /^(Edit|Update card)$/ });

/** The sheet that only the print stylesheet shows (components/PrintArea.tsx). */
export const printArea = (page: Page): Locator => page.locator('#print-area');

export const printAreaTitle = (page: Page): Locator => printArea(page).getByRole('heading', { level: 1 });

export const printAreaSteps = (page: Page): Locator => printArea(page).getByRole('listitem');

export const printAreaLine = (page: Page, line: RegExp): Locator => printArea(page).getByText(line);

/** The note under the card buttons at a station that has no responsible role. */
export const notAssignedNote = (page: Page): Locator =>
  cardPanel(page).getByText('No responsible is assigned to this station, so its cards cannot be updated.');

/** The tick of the confirm form; its label differs for a language arrival and for every other replacement. */
export const confirmTick = (page: Page, label: string): Locator => cardPanel(page).getByLabel(label, { exact: true });

export const confirmButton = (page: Page): Locator => cardPanel(page).getByRole('button', { name: 'Confirm replacement' });

/** The amber note that names the language that arrived at the station. */
export const newLanguageNotice = (page: Page, text: string): Locator => cardPanel(page).getByText(text);

export const languageTab = (page: Page, languageName: string): Locator =>
  page.getByRole('tablist', { name: 'Language' }).getByRole('tab', { name: languageName, exact: true });

/** The line a machine-translated sheet carries (components/PrintArea.tsx). */
export const printMachineMarker = (page: Page, text: string): Locator => printArea(page).getByText(text);
