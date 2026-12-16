import { expect, type Page } from '@playwright/test';
import type { GuideClient } from '../api/guide.client';
import type { GuideList, GuideQuestionOut, ReportView, TalkOut } from '../api/types';
import { AnswerPage } from '../pages/answer.page';
import { GuidePage, type GuideItemComponent } from '../pages/guide.page';
import { HallPage } from '../pages/hall.page';
import { HallsPage } from '../pages/halls.page';
import { ReviewPage } from '../pages/review.page';
import { RolePickerPage } from '../pages/role-picker.page';

/** A station's guide, the whole list or the matches of a search; the read is expected to answer 200. */
export async function guideAt(guideApi: GuideClient, stationId: number, search?: string): Promise<GuideList> {
  const response = await guideApi.guide(stationId, search);
  expect(response.status(), `GET guide of station ${stationId}${search === undefined ? '' : ` for "${search}"`}`).toBe(200);
  return (await response.json()) as GuideList;
}

/** A seeded question found by its text in a station's guide. */
export async function questionNamed(guideApi: GuideClient, stationId: number, text: string): Promise<GuideQuestionOut> {
  const found = (await guideAt(guideApi, stationId)).questions.find((q) => q.question === text);
  expect(found, `question "${text}" in the guide of station ${stationId}`).toBeDefined();
  return found!;
}

/** One question read on its own; the read is expected to answer 200. */
export async function questionNow(guideApi: GuideClient, questionId: number): Promise<GuideQuestionOut> {
  const response = await guideApi.question(questionId);
  expect(response.status(), `GET question ${questionId}`).toBe(200);
  return (await response.json()) as GuideQuestionOut;
}

/** The talk of the season at a station; the read is expected to answer 200. */
export async function talkAt(guideApi: GuideClient, stationId: number): Promise<TalkOut> {
  const response = await guideApi.talk(stationId);
  expect(response.status(), `GET talk of station ${stationId}`).toBe(200);
  return (await response.json()) as TalkOut;
}

/** What the report counts for one hall in one month: questions recorded and "already in the guide" presses. */
export function guideCounts(report: ReportView, hallName: string, month: string): { recorded: number; repeated: number } {
  const hall = report.halls.find((h) => h.name === hallName);
  expect(hall, `hall ${hallName} in the report`).toBeDefined();
  const row = hall!.months[month];
  return { recorded: row?.guide_new ?? 0, repeated: row?.guide_repeat ?? 0 };
}

/** A role picks itself and opens a station's guide from the station tile. */
export async function openGuideAs(
  page: Page,
  role: { label: string; landsOnHalls: boolean },
  where: { hall: string; station: string },
): Promise<GuidePage> {
  const picker = new RolePickerPage(page);
  await picker.goto();
  await picker.choose(role.label);
  if (role.landsOnHalls) {
    const halls = new HallsPage(page);
    await halls.expectLoaded();
    await halls.openHall(where.hall);
  }
  await new HallPage(page).station(where.station).guideLink.click();
  const guide = new GuidePage(page);
  await guide.expectLoaded();
  return guide;
}

/** From the guide list, opens the answer form of one question. */
export async function openAnswerOf(page: Page, guide: GuidePage, item: GuideItemComponent): Promise<AnswerPage> {
  await guide.openAnswer(item);
  const answer = new AnswerPage(page);
  await answer.expectLoaded();
  return answer;
}

/** From the guide list, opens the January binder review. */
export async function openReview(page: Page, guide: GuidePage): Promise<ReviewPage> {
  await guide.openReview();
  const review = new ReviewPage(page);
  await review.expectLoaded();
  return review;
}
