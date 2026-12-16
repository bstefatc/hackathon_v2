import { expect, test as base } from '@playwright/test';
import { CardsClient } from '../api/cards.client';
import { GuideClient } from '../api/guide.client';
import { HallsClient } from '../api/halls.client';
import { NotesClient } from '../api/notes.client';
import { PagesClient } from '../api/pages.client';
import { PositionsClient } from '../api/positions.client';
import { QuestionnaireClient } from '../api/questionnaire.client';
import { ReadsClient } from '../api/reads.client';
import { ReportClient } from '../api/report.client';
import { RequestsClient } from '../api/requests.client';
import { SessionClient, startSession, type AuthHeaders, type RequestHeaders } from '../api/session.client';
import type { GuideQuestionOut, GuideState, Placement, SelectResult } from '../api/types';
import { ANSWER_TEXT, TOPIC, VETERAN_ROLE, newQuestionText } from '../data/e9-guide';
import { isLocalServer } from '../utils/server';

/** An elf the test placed through the real API: where it sits and the answer to the select. */
export interface SeatedElf {
  positionId: number;
  elfId: number;
  result: SelectResult;
}

type Fixtures = {
  /**
   * Skips the case unless the server is on this machine: the cases that use it write for good (an answer to the
   * questionnaire creates an elf that is never deleted), so they run only against a freshly seeded local server.
   */
  isolatedServer: void;
  /** Questionnaire client of a fresh seasonal elf session: the role that fills it in. */
  questionnaireApi: QuestionnaireClient;
  /** Same client, for cases that send an answer for good; see isolatedServer. */
  isolatedQuestionnaireApi: QuestionnaireClient;
  /** Questionnaire client of a fresh session in any role, by role id. */
  questionnaireApiAs: (roleId: string) => Promise<QuestionnaireClient>;
  /** Read-everything client of a fresh session in any role, by role id. */
  readsApiAs: (roleId: string) => Promise<ReadsClient>;
  /** Session client: roles, start, read and end a session, with the raw answers. */
  sessionApi: SessionClient;
  /** Starts a session in any role, by role id, and returns its bearer header. */
  login: (roleId: string) => Promise<AuthHeaders>;
  /** Page-reading client of a fresh session in any role, by role id: one session each, to see which pages the role may read. */
  pagesApiAs: (roleId: string) => Promise<PagesClient>;
  /** Page-reading client that sends the given headers as they are: none, or a token the server does not know. */
  pagesApiWith: (headers: RequestHeaders) => PagesClient;
  /** Bearer header of a fresh Santa session. */
  santa: AuthHeaders;
  /** Bearer header of a fresh electronics technician session: the role that files board change requests. */
  technician: AuthHeaders;
  hallsApi: HallsClient;
  /** Halls client of a fresh session in any role, by role id: the roles that read the station tiles. */
  hallsApiAs: (roleId: string) => Promise<HallsClient>;
  /** Notes client of a fresh session in any role, by role id: leaving and reading near-miss notes. */
  notesApiAs: (roleId: string) => Promise<NotesClient>;
  /** Same client, for cases that leave a note for good: a note is never deleted, so they run only on a server on this machine; see isolatedServer. */
  isolatedNotesApiAs: (roleId: string) => Promise<NotesClient>;
  /** Guide client of a fresh session in any role, by role id: the roles of a permission table, one session each. */
  guideApiAs: (roleId: string) => Promise<GuideClient>;
  /**
   * Guide client of a fresh hall responsible session: the only role that writes a guide. The cases that use it record
   * questions, and a counter is never lowered, so they run only on a server on this machine; see isolatedServer.
   */
  isolatedGuideApi: GuideClient;
  /** After the test, pass or fail, the question is answered if still open and then removed, so the guide is left as it was found. */
  trackQuestion: (questionId: number) => void;
  /**
   * Makes a question at a station and brings it to `state` through the real API; it is removed after the test. The text
   * is unique unless `texts` gives the question and answer to use (a text the print table translates, for example).
   */
  questionAt: (
    stationId: number,
    state: GuideState,
    texts?: { question: string; answer: string },
  ) => Promise<GuideQuestionOut>;
  /** Report client of a fresh Santa session: the only role that reads the hall-and-month report. */
  reportApi: ReportClient;
  positionsApi: PositionsClient;
  /** Positions client of a fresh session in any role, by role id: the roles of a permission table, one session each. */
  positionsApiAs: (roleId: string) => Promise<PositionsClient>;
  /**
   * Remembers which positions of a station are free now; after the test, pass or fail, every one of them that holds an
   * elf is freed again. For cases whose own steps place elves (through the API as another role, or through the screen).
   */
  restoreStation: (stationId: number) => Promise<void>;
  cardsApi: CardsClient;
  /** Cards client of a fresh session in any role, by role id: the roles of a permission table, one session each. */
  cardsApiAs: (roleId: string) => Promise<CardsClient>;
  /** Files and reads requests as the technician. */
  requestsApi: RequestsClient;
  /**
   * Same client, for cases that file a request for good: a filing flags cards, adds history that is never
   * deleted and cannot be withdrawn, so the case runs only against a server on this machine, freshly seeded.
   */
  isolatedRequestsApi: RequestsClient;
  /**
   * Seats `count` English-speaking free elves at a station through the real API; they are freed again
   * after the test, pass or fail. English is always a known station language, so no card is sent to paper
   * replacement and the seeded data returns to its previous state. Returns where each elf sits.
   */
  seatEnglishElves: (stationId: number, count: number) => Promise<Placement[]>;
  /**
   * Places one free elf who reads `language` at the lowest free position of a station through the real select
   * endpoint and returns the answer. A language the station did not read moves its current cards to paper to
   * replace for good (history is append-only, there is no reset), so the case runs only against a server on this
   * machine, freshly seeded, and owns its station. The elf is freed again after the test, pass or fail; the cards
   * stay as the arrival left them.
   */
  seatElf: (stationId: number, language: string) => Promise<SeatedElf>;
};

export const test = base.extend<Fixtures>({
  isolatedServer: async ({ baseURL }, use, testInfo) => {
    testInfo.skip(
      !isLocalServer(baseURL),
      `sends an answer that creates an elf, or leaves a note, for good; baseURL ${baseURL} is not a local server (point a config at a freshly seeded one)`,
    );
    await use();
  },
  questionnaireApi: async ({ request }, use) => {
    await use(new QuestionnaireClient(request, await startSession(request, 'seasonal_elf')));
  },
  isolatedQuestionnaireApi: async ({ questionnaireApi, isolatedServer }, use) => {
    void isolatedServer;
    await use(questionnaireApi);
  },
  questionnaireApiAs: async ({ request }, use) => {
    await use(async (roleId) => new QuestionnaireClient(request, await startSession(request, roleId)));
  },
  readsApiAs: async ({ request }, use) => {
    await use(async (roleId) => new ReadsClient(request, await startSession(request, roleId)));
  },
  sessionApi: async ({ request }, use) => {
    await use(new SessionClient(request));
  },
  login: async ({ request }, use) => {
    await use((roleId) => startSession(request, roleId));
  },
  pagesApiAs: async ({ request }, use) => {
    await use(async (roleId) => new PagesClient(request, await startSession(request, roleId)));
  },
  pagesApiWith: async ({ request }, use) => {
    await use((headers) => new PagesClient(request, headers));
  },
  santa: async ({ request }, use) => {
    await use(await startSession(request, 'santa'));
  },
  technician: async ({ request }, use) => {
    await use(await startSession(request, 'electronics_technician'));
  },
  hallsApi: async ({ request, santa }, use) => {
    await use(new HallsClient(request, santa));
  },
  hallsApiAs: async ({ request }, use) => {
    await use(async (roleId) => new HallsClient(request, await startSession(request, roleId)));
  },
  notesApiAs: async ({ request }, use) => {
    await use(async (roleId) => new NotesClient(request, await startSession(request, roleId)));
  },
  isolatedNotesApiAs: async ({ notesApiAs, isolatedServer }, use) => {
    void isolatedServer;
    await use(notesApiAs);
  },
  guideApiAs: async ({ request }, use) => {
    await use(async (roleId) => new GuideClient(request, await startSession(request, roleId)));
  },
  isolatedGuideApi: async ({ request, isolatedServer }, use) => {
    void isolatedServer;
    await use(new GuideClient(request, await startSession(request, 'hall_responsible')));
  },
  trackQuestion: async ({ isolatedGuideApi }, use) => {
    const tracked: number[] = [];
    await use((questionId) => {
      tracked.push(questionId);
    });
    for (const id of tracked.reverse()) {
      const read = await isolatedGuideApi.question(id);
      if (read.status() === 404) continue; // the case removed it itself
      const { question, state } = (await read.json()) as GuideQuestionOut;
      if (state === 'open') {
        const closed = await isolatedGuideApi.answer(id, {
          question,
          answer: 'Cleaned up after the test.',
          checked_by_role: VETERAN_ROLE,
          read_back_confirmed: true,
        });
        expect(closed.status(), `close question ${id} before removing it`).toBe(200);
      }
      expect([200, 404], `remove question ${id}`).toContain((await isolatedGuideApi.remove(id)).status());
    }
  },
  questionAt: async ({ isolatedGuideApi, trackQuestion }, use) => {
    await use(async (stationId, state, texts) => {
      const text = texts?.question ?? newQuestionText();
      const recorded = await isolatedGuideApi.record(stationId, TOPIC, text);
      expect(recorded.status(), `record ${text}`).toBe(201);
      const { id } = ((await recorded.json()) as { question: GuideQuestionOut }).question;
      trackQuestion(id);
      if (state !== 'open') {
        const answered = await isolatedGuideApi.answer(id, {
          question: text,
          answer: texts?.answer ?? ANSWER_TEXT,
          checked_by_role: VETERAN_ROLE,
          read_back_confirmed: true,
        });
        expect(answered.status(), `answer ${text}`).toBe(200);
      }
      if (state === 'printed') expect((await isolatedGuideApi.printQuestion(id)).status(), `print ${text}`).toBe(200);
      const read = await isolatedGuideApi.question(id);
      expect(read.status(), `read ${text}`).toBe(200);
      return (await read.json()) as GuideQuestionOut;
    });
  },
  reportApi: async ({ request, santa }, use) => {
    await use(new ReportClient(request, santa));
  },
  positionsApi: async ({ request, santa }, use) => {
    await use(new PositionsClient(request, santa));
  },
  positionsApiAs: async ({ request }, use) => {
    await use(async (roleId) => new PositionsClient(request, await startSession(request, roleId)));
  },
  restoreStation: async ({ positionsApi }, use) => {
    const watched = new Map<number, Set<number>>();
    await use(async (stationId) => {
      const view = await positionsApi.view(stationId);
      watched.set(stationId, new Set(view.positions.filter((p) => p.elf === null).map((p) => p.id)));
    });
    for (const [stationId, freeBefore] of watched) {
      const view = await positionsApi.view(stationId);
      for (const position of view.positions) {
        if (freeBefore.has(position.id) && position.elf !== null) await positionsApi.remove(position.id);
      }
    }
  },
  cardsApi: async ({ request, santa }, use) => {
    await use(new CardsClient(request, santa));
  },
  cardsApiAs: async ({ request }, use) => {
    await use(async (roleId) => new CardsClient(request, await startSession(request, roleId)));
  },
  requestsApi: async ({ request, technician }, use) => {
    await use(new RequestsClient(request, technician));
  },
  isolatedRequestsApi: async ({ requestsApi, baseURL }, use, testInfo) => {
    testInfo.skip(
      !isLocalServer(baseURL),
      `files a request for good; baseURL ${baseURL} is not a local server (point a config at a freshly seeded one)`,
    );
    await use(requestsApi);
  },
  seatEnglishElves: async ({ positionsApi }, use) => {
    const seated: Placement[] = [];
    await use(async (stationId, count) => {
      const view = await positionsApi.view(stationId);
      const freePositions = view.positions.filter((p) => p.elf === null);
      const english = view.free_groups.flatMap((g) => g.elves).filter((e) => e.language.code === 'en');
      expect(freePositions.length, 'free positions at the station').toBeGreaterThanOrEqual(count);
      let next = 0;
      let placed = 0;
      for (const position of freePositions) {
        if (placed === count) break;
        while (next < english.length) {
          const elf = english[next++];
          const response = await positionsApi.select(position.id, elf.id);
          if (response.status() === 200) {
            seated.push({ positionId: position.id, elfId: elf.id });
            placed++;
            break;
          }
          // 409: another worker took this elf first; try the next one.
          expect(response.status(), `select ${elf.code}`).toBe(409);
        }
      }
      expect(placed, 'elves seated').toBe(count);
      return [...seated];
    });
    for (const { positionId } of seated) await positionsApi.remove(positionId);
  },
  seatElf: async ({ positionsApi, baseURL }, use, testInfo) => {
    testInfo.skip(
      !isLocalServer(baseURL),
      `placing an elf who brings a new language moves cards for good; baseURL ${baseURL} is not a local server (point a config at a freshly seeded one)`,
    );
    const seated: number[] = [];
    await use(async (stationId, language) => {
      const view = await positionsApi.view(stationId);
      const position = view.positions.find((p) => p.elf === null);
      expect(position, `a free position at station ${stationId}`).toBeDefined();
      const candidates = view.free_groups.flatMap((g) => g.elves).filter((e) => e.language.code === language);
      for (const elf of candidates) {
        const response = await positionsApi.select(position!.id, elf.id);
        if (response.status() === 200) {
          seated.push(position!.id);
          return { positionId: position!.id, elfId: elf.id, result: (await response.json()) as SelectResult };
        }
        // 409: another worker took this elf first; try the next one.
        expect(response.status(), `select ${elf.code}`).toBe(409);
      }
      throw new Error(`no free elf who reads ${language} is left for station ${stationId}`);
    });
    for (const positionId of seated) {
      // 409 POSITION_FREE: the case removed the elf itself.
      expect([200, 409], `free position ${positionId} again`).toContain((await positionsApi.remove(positionId)).status());
    }
  },
});

export { expect };
