import { test, expect } from '../../fixtures';
import { HALL_NAMES } from '../../data/seed';
import { HallPage } from '../../pages/hall.page';
import { HallsPage } from '../../pages/halls.page';
import { openHallAsSanta, signInAsSanta } from '../../steps/session.steps';

// Oracle: docs/test-cases/E1-test-cases.md (TC-008, TC-009); docs/requirements.md FR-ORG-01..05, FR-VIS-04.

test.describe('TC-008 hall and station structure on screen', () => {
  test('FR-ORG-01: [TC-008] Santa sees the six halls with their station counts and Electronics lists nine unique stations', async ({
    page,
  }) => {
    const halls: HallsPage = await signInAsSanta(page);
    await expect(halls.hallNames).toHaveText(HALL_NAMES);
    await expect(halls.hallTile('Electronics')).toContainText('9 stations');
    await expect(halls.hallTile('Woodcraft')).toContainText('3 stations');

    await halls.openHall('Electronics');
    const hall = new HallPage(page);
    await expect(hall.stationNames).toHaveCount(9);
    const names = await hall.stationNames.allTextContents();
    expect(new Set(names).size, `station names on screen: ${names.join(', ')}`).toBe(names.length);
  });
});

test.describe('TC-009 station tiles on screen', () => {
  test('FR-VIS-04: [TC-009] a station without a role says so and shows no responsible; one with a role names it', async ({
    page,
  }) => {
    const woodcraft = await openHallAsSanta(page, 'Woodcraft');
    const lathe = woodcraft.station('Lathe').root;
    // Code-derived wording: the app shows "No responsible assigned"; FR-VIS-04 quotes "not assigned".
    await expect(lathe).toContainText('No responsible assigned');
    await expect(lathe).not.toContainText('Responsible:');

    await woodcraft.backToHalls();
    await new HallsPage(page).openHall('Electronics');
    const flashing = new HallPage(page).station('Flashing').root;
    await expect(flashing).toContainText('Responsible: setup technician');
    await expect(flashing).not.toContainText('No responsible assigned');
  });

  test('FR-ORG-05: [TC-009] the tile links to the station guide with its sheet and open-question counts', async ({
    page,
  }) => {
    const electronics = await openHallAsSanta(page, 'Electronics');
    const flashing = electronics.station('Flashing');
    await expect(flashing.guideLink).toHaveText('Station guide: 4 sheets · 1 open question');
    await expect(electronics.station('Board intake').guideLink).toHaveText('Station guide: 2 sheets');
    await flashing.guideLink.click();
    await expect(page).toHaveURL(/\/stations\/\d+\/guide$/);
  });

  // Setup (not the behaviour under test) seats two English elves through the API; the fixture frees them.
  test('FR-ORG-04: [TC-009] a station with 3 positions and 2 held reads "Positions: 2 of 3 filled"', async ({
    page,
    hallsApi,
    seatEnglishElves,
  }) => {
    // Soldering belongs to the API spec; take another 3-position station so parallel workers do not collide.
    const target = (await hallsApi.stationTiles('Electronics')).find(
      (s) => s.positions_total === 3 && s.name !== 'Soldering',
    );
    expect(target, 'an Electronics station other than Soldering with 3 positions').toBeDefined();
    await seatEnglishElves(target!.id, 2);

    const electronics = await openHallAsSanta(page, 'Electronics');
    const positions = electronics.station(target!.name).positionsLink;
    await expect(positions).toHaveText(`Positions: ${target!.positions_filled + 2} of 3 filled`);
    await positions.click();
    await expect(page).toHaveURL(new RegExp(`/stations/${target!.id}/positions$`));
  });
});
