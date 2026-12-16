import { HallPage } from '../pages/hall.page';
import { HallsPage } from '../pages/halls.page';
import { RolePickerPage } from '../pages/role-picker.page';
import type { Page } from '@playwright/test';

/** Picks a role on the first screen and waits for the Halls overview (Santa and halls admin land there). */
export async function signInAsSanta(page: Page): Promise<HallsPage> {
  const picker = new RolePickerPage(page);
  await picker.goto();
  await picker.choose('Santa');
  const halls = new HallsPage(page);
  await halls.expectLoaded();
  return halls;
}

export async function openHallAsSanta(page: Page, hallName: string): Promise<HallPage> {
  const halls = await signInAsSanta(page);
  await halls.openHall(hallName);
  return new HallPage(page);
}

/** Picks a role by its picker label on the first screen; the page it lands on depends on the role. */
export async function signInAs(page: Page, roleLabel: string): Promise<void> {
  const picker = new RolePickerPage(page);
  await picker.goto();
  await picker.choose(roleLabel);
}
