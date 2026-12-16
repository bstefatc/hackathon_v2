import { expect, type Page } from '@playwright/test';
import type { PositionsClient } from '../api/positions.client';
import type { QuestionnaireClient } from '../api/questionnaire.client';
import type { PositionsView, QuestionnaireView } from '../api/types';
import { UI_ANSWER } from '../data/e6-questionnaire';
import { MainNavPage } from '../pages/main-nav.page';
import { QuestionnairePage } from '../pages/questionnaire.page';
import { RolePickerPage } from '../pages/role-picker.page';
import { signInAsSanta } from './session.steps';

/** Resolves a hall and a station by name into the ids the questionnaire endpoint needs, through the form's own lists. */
export async function resolveStation(
  questionnaireApi: QuestionnaireClient,
  ref: { hall: string; station: string },
): Promise<{ hallId: number; stationId: number }> {
  const response = await questionnaireApi.form();
  expect(response.status(), 'questionnaire form').toBe(200);
  const { halls } = (await response.json()) as QuestionnaireView;
  const hall = halls.find((h) => h.name === ref.hall);
  const station = hall?.stations.find((s) => s.name === ref.station);
  expect(station, `station ${ref.hall} › ${ref.station}`).toBeDefined();
  return { hallId: hall!.id, stationId: station!.id };
}

/** Reads the free list of a station and finds one elf by worker code, with the label of the group it is listed in. */
export async function findFreeElf(positionsApi: PositionsClient, stationId: number, code: string) {
  const view: PositionsView = await positionsApi.view(stationId);
  const group = view.free_groups.find((g) => g.elves.some((e) => e.code === code));
  return { view, group, elf: group?.elves.find((e) => e.code === code) };
}

/** The seasonal elf picks their role and lands on the questionnaire. */
export async function openQuestionnaireAsElf(page: Page): Promise<QuestionnairePage> {
  const picker = new RolePickerPage(page);
  await picker.goto();
  await picker.choose('Seasonal elf');
  const questionnaire = new QuestionnairePage(page);
  await questionnaire.expectLoaded();
  return questionnaire;
}

/** Santa signs in and opens the Questionnaire tab. */
export async function openQuestionnaireAsSanta(page: Page): Promise<QuestionnairePage> {
  await signInAsSanta(page);
  await new MainNavPage(page).open('Questionnaire', /\/questionnaire$/);
  const questionnaire = new QuestionnairePage(page);
  await questionnaire.expectLoaded();
  return questionnaire;
}

/** Fills the questionnaire with the answer of the UI cases, up to the way the elf wants to be reached; sends nothing. */
export async function fillCommonAnswer(questionnaire: QuestionnairePage): Promise<void> {
  await questionnaire.chooseHall(UI_ANSWER.hall);
  await questionnaire.chooseStation(UI_ANSWER.station);
  await questionnaire.fillYears(UI_ANSWER.years);
  await questionnaire.chooseLanguage(UI_ANSWER.language);
}
