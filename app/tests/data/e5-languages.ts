import type { LanguageRef } from '../api/types';
import type { BoardRef } from './e3-requests';
import { NEW_STEPS } from './e4-revisions';

/**
 * Facts of the seeded demo database that the E5 cases rely on (docs/test-cases/E5-test-cases.md).
 * Every case that places an elf who brings a language writes for good (cards move to paper to replace), so each owns a
 * station that no other case in the suite reads as current or writes to: E1 to E4 use Board intake, Component fitting,
 * Soldering, Flashing, Module assembly, Calibration, the Lathe and Board intake.
 */

export const ENGLISH: LanguageRef = { code: 'en', name: 'English' };
export const POLISH: LanguageRef = { code: 'pl', name: 'Polski' };
export const UKRAINIAN: LanguageRef = { code: 'uk', name: 'Українська' };
/** The seed holds exactly one free French-speaking elf, so only one case uses French. */
export const FRENCH: LanguageRef = { code: 'fr', name: 'Français' };

/** TC-060: a station that holds one card of each of the three statuses and several current ones. */
export const TESTING_EL05: BoardRef = { hall: 'Electronics', station: 'Testing', board: 'EL-05' };
export const FILED_CARD = 0;
export const REPLACEMENT_CARD = 1;
/** TC-060: a station nobody places elves at or writes to, to prove that another station is left alone. */
export const UNTOUCHED_STATION = { hall: 'Textiles', station: 'Sewing' };
/** TC-060: an English elf is placed. */
export const ENGLISH_ELF_STATION = { hall: 'Electronics', station: 'Final check' };
/** TC-060: a second Polish elf is placed after the first. */
export const SECOND_POLISH_STATION = { hall: 'Electronics', station: 'Board repair' };
/** TC-060: the only Polish elf is removed and a Polish elf is placed again. One card. */
export const REMOVAL_STATION = { hall: 'Woodcraft', station: 'Sanding' };

/** TC-035: a station with one card; its cases run one after another because they share that card. */
export const STEP_COUNT_STATION = { hall: 'Textiles', station: 'Fabric cutting' };

/** TC-062: one card each; a revision clears the marker at one, a confirm at the other. */
export const MARKER_REVISION_STATION = { hall: 'Books & Games', station: 'Printing' };
export const MARKER_CONFIRM_STATION = { hall: 'Books & Games', station: 'Binding' };

/** TC-063: a station with no holders, and one that gets a Polish holder. */
export const NO_HOLDERS_STATION = UNTOUCHED_STATION;
export const POLISH_HOLDER_STATION = { hall: 'Repair & Refurbish', station: 'Check' };

/** TC-065: a station that reads Polish (a stored translation) and French (none stored). */
export const MACHINE_STATION = { hall: 'Textiles', station: 'Stuffing' };
/** TC-065 on screen: a station whose Polish text is made equal to the English one. */
export const PRINT_STATION = { hall: 'Repair & Refurbish', station: 'Intake' };

/** TC-061: the dialog is opened and cancelled, nothing is written; the station keeps its current cards. */
export const WARNING_STATION = { hall: 'Repair & Refurbish', station: 'Repair' };
/** TC-061: a Polish elf is placed first, so no card is current when the dialog is opened. */
export const NO_CURRENT_STATION = { hall: 'Assembly & Wrapping', station: 'Set assembly' };
/** TC-061: a Polish elf is placed first, so Polish is a known language when the dialog is opened. */
export const KNOWN_LANGUAGE_STATION = { hall: 'Assembly & Wrapping', station: 'Wrapping' };
/** TC-062 on screen: a card in a language arrival, its confirm form. */
export const CONFIRM_FORM_STATION = { hall: 'Books & Games', station: 'Game packing' };

/** TC-035: the English original has four steps; the translation is saved with three, with five and with blank lines. */
export const ENGLISH_FOUR_STEPS = ['Check the marking', 'Fit the part', 'Check the fit', 'Call the responsible'];
export const POLISH_FOUR_STEPS = ['Sprawdź oznaczenie', 'Zamontuj część', 'Sprawdź montaż', 'Wezwij odpowiedzialnego'];
export const STEP_COUNT_MISMATCHES = [
  { title: 'three steps for an English original of four', polish: POLISH_FOUR_STEPS.slice(0, 3) },
  { title: 'five steps for an English original of four', polish: [...POLISH_FOUR_STEPS, 'Podpisz kartę'] },
];
export const FOUR_STEPS = { en: ENGLISH_FOUR_STEPS, pl: POLISH_FOUR_STEPS };
/** The same four steps with blank and whitespace-only lines around and between them. */
export const PADDED_FOUR_STEPS = {
  en: ['  Check the marking  ', '', 'Fit the part', ' ', 'Check the fit', 'Call the responsible', '   '],
  pl: ['Sprawdź oznaczenie', '', ' Zamontuj część ', 'Sprawdź montaż', '   ', 'Wezwij odpowiedzialnego'],
};

/** TC-062, TC-065: a revision of a three-step card in English and Polish, with and without a real translation. */
export const TRANSLATED_STEPS = {
  en: NEW_STEPS.en,
  pl: ['Sprawdź oznaczenie EL-03', 'Zamontuj część od góry', 'Wezwij odpowiedzialnego'],
};
/** A Polish text equal to the English one is no translation: the card marks it as a machine translation. */
export const UNTRANSLATED_STEPS = { en: NEW_STEPS.en, pl: NEW_STEPS.en };

export const REFUSED = {
  stepCount: { detail: 'Every language must have as many steps as the English (4).', code: 'STEP_COUNT_MISMATCH' },
  languageTick: {
    detail: 'Tick that the card in every language of the station hangs at every position.',
    code: 'STOP_CARD_REMOVAL_TICK_REQUIRED',
  },
  languageNotRead: 'LANGUAGE_MISMATCH',
};

/** TC-061: what the select dialog says when the elf's language is new to the station. */
export const newLanguageWarning = (language: LanguageRef, currentCards: number) => ({
  title: `${language.name} is new at this station.`,
  body:
    currentCards > 0
      ? `Its ${currentCards} current card${currentCards === 1 ? '' : 's'} will need new paper in every language: they go to "Replace the paper card".`
      : 'No card is current, so none changes now.',
});
export const NEW_LANGUAGE_TITLE_PATTERN = /is new at this station\./;

/** TC-062: the replacement tick and the notice of a language arrival, and the tick of every other replacement. */
export const CONFIRM_TICK_LABEL = 'The card in every language of the station hangs at every position';
export const PLAIN_TICK_LABEL = 'STOP card taken down at every position, the new card hangs';
export const newLanguageNotice = (language: LanguageRef) => `A new language at the station: ${language.name}`;
export const CURRENT_LABEL = 'Current';

/** TC-065: which printed languages are machine translations at a station that reads English, Polish and French. */
export const PRINT_MACHINE_FLAGS = [
  { language: ENGLISH, machine: false },
  { language: POLISH, machine: false },
  { language: FRENCH, machine: true },
];

/** TC-065: the line a machine-translated sheet carries. */
export const MACHINE_MARKER = 'Machine translation (not checked by a reader)';
