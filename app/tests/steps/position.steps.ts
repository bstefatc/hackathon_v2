import type { Page } from '@playwright/test';
import { HallPage } from '../pages/hall.page';
import { PositionsPage } from '../pages/positions.page';
import { RolePickerPage } from '../pages/role-picker.page';
import { signInAsSanta } from './session.steps';

/** Santa opens a station's positions from its tile on the hall page. */
export async function openPositionsAsSanta(page: Page, hallName: string, stationName: string): Promise<PositionsPage> {
  const halls = await signInAsSanta(page);
  await halls.openHall(hallName);
  await new HallPage(page).station(stationName).positionsLink.click();
  const positions = new PositionsPage(page);
  await positions.expectLoaded();
  return positions;
}

/** Santa picks a free elf who reads the language in a free position and opens the one-way select dialog. */
export async function askToSelectElf(positions: PositionsPage, positionNumber: number, languageName: string): Promise<void> {
  await positions.chooseElf(positionNumber, languageName);
  await positions.askToSelect(positionNumber);
}

/** A role that lands on a hall page picks itself and opens a station's positions from its tile. */
export async function openPositionsAsRole(page: Page, roleLabel: string, stationName: string): Promise<PositionsPage> {
  const picker = new RolePickerPage(page);
  await picker.goto();
  await picker.choose(roleLabel);
  await new HallPage(page).station(stationName).positionsLink.click();
  const positions = new PositionsPage(page);
  await positions.expectLoaded();
  return positions;
}
