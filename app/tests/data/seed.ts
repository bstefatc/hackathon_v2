/** Facts of the seeded demo database that the E1 cases rely on (docs/test-cases/E1-test-cases.md). */
export const HALL_NAMES = [
  'Electronics',
  'Woodcraft',
  'Textiles',
  'Books & Games',
  'Assembly & Wrapping',
  'Repair & Refurbish',
] as const;

export const STATION_COUNTS = [9, 3, 3, 3, 3, 3];

/** Stations of the Electronics hall holding cards of board EL-03, in station order. */
export const EL03_STATIONS = [
  'Component fitting',
  'Soldering',
  'Flashing',
  'Module assembly',
  'Calibration',
  'Board repair',
];

export const FLASHING_ROLE = { id: 'setup_technician', label: 'Setup technician' };
