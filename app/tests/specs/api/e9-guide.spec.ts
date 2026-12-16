import { test, expect } from '../../fixtures';
import {
  BLANK_SEARCHES,
  FORBIDDEN_ROLE,
  GUIDE_FORBIDDEN_KEY_WORDS,
  HALL_RESPONSIBLE,
  HALLS_ADMINISTRATOR,
  NO_GUIDE_ROLES,
  NON_WRITER_ROLES,
  OTHER_HALL_STATION,
  QUESTION_DETAIL_KEYS,
  QUESTION_KEYS,
  REFUSED_ANSWER_TEXT,
  READ_STATION,
  REFUSED_QUESTIONS,
  REFUSED_TALK_TEXT,
  REFUSED_TALKS,
  SANTA,
  SEARCH_NO_MATCH,
  SEARCH_WORDS,
  SEARCH_WORDS_UPPER,
  SEEDED_CLOSED,
  SEEDED_OPEN,
  SEEDED_PRINTED,
  TALK_PRIVACY,
  TOPIC,
  WRITE_BODY,
} from '../../data/e9-guide';
import { stationIdAt } from '../../steps/card.steps';
import { guideAt, questionNamed, questionNow, talkAt } from '../../steps/guide.steps';
import { jsonKeys } from '../../utils/json';

// Oracle: docs/test-cases/E9-test-cases.md (TC-067, 068, 070, 079, 081); docs/requirements.md FR-SG-02 to 04, RULE-11,
// VAL-12, VAL-13, PERM-11. Read only against the shared demo server: every write here is a refusal, so nothing is
// stored. The cases that record, answer, print, confirm or remove are in e9-guide-writes.spec.ts.
// RULE-11 asks for case to be ignored; whether punctuation is too is open (G-73), so no punctuation is asserted, and
// which states a search covers is open too: the cases read the seeded printed question only.
// TC-079 asks that a second talk in a season be refused; the prototype replaces it (TC-078, blocked), so no second talk
// is sent. The season boundary needs the server's clock, which nothing over HTTP can set.
// TC-081: the seed has one hall responsible role, for Electronics. "Another hall's responsible" is that role acting at a
// Woodcraft station; "own hall responsible writes" is asserted by every case of e9-guide-writes.spec.ts.

test.describe('TC-067 what a question carries', () => {
  test('FR-SG-02: [TC-067] a question reads station, topic, question, answer, role and date only: no asker, time or shift', async ({
    hallsApi,
    guideApiAs,
  }) => {
    const stationId = await stationIdAt(hallsApi, READ_STATION);
    const reader = await guideApiAs(SANTA);

    const list = await guideAt(reader, stationId);

    expect(list.questions.length, 'the seeded guide has questions').toBeGreaterThan(0);
    for (const question of list.questions) {
      expect(Object.keys(question).sort(), `keys of question ${question.id}`).toEqual(QUESTION_KEYS);
    }
    const detail = await questionNow(reader, list.questions[0].id);
    expect(Object.keys(detail).sort(), 'keys of one question read on its own').toEqual(QUESTION_DETAIL_KEYS);
    const keys = [...jsonKeys(JSON.stringify(list)), ...jsonKeys(JSON.stringify(detail))];
    for (const word of GUIDE_FORBIDDEN_KEY_WORDS) {
      expect(
        keys.filter((key) => key.includes(word)),
        `a key naming "${word}"`,
      ).toEqual([]);
    }
  });
});

test.describe('TC-068 search the guide', () => {
  test('FR-SG-03: [TC-068] a search returns only the questions that hold every word, in the question or the answer', async ({
    hallsApi,
    guideApiAs,
  }) => {
    const stationId = await stationIdAt(hallsApi, READ_STATION);
    const reader = await guideApiAs(HALL_RESPONSIBLE);
    const all = await guideAt(reader, stationId);

    const found = await guideAt(reader, stationId, SEARCH_WORDS);

    expect(found.questions.map((q) => q.question), 'the seeded cable question is found').toContain(SEEDED_PRINTED);
    expect(found.questions.length, 'the search narrows the list').toBeLessThan(all.questions.length);
    for (const question of found.questions) {
      const text = `${question.question} ${question.answer ?? ''}`.toLowerCase();
      for (const word of SEARCH_WORDS.split(' ')) expect(text, `question ${question.id} holds "${word}"`).toContain(word);
    }
    expect(found.total, 'total still counts the whole guide').toBe(all.total);
  });

  test('RULE-11: [TC-068] the case of the search words is ignored', async ({ hallsApi, guideApiAs }) => {
    const stationId = await stationIdAt(hallsApi, READ_STATION);
    const reader = await guideApiAs(HALL_RESPONSIBLE);

    const lower = await guideAt(reader, stationId, SEARCH_WORDS);
    const upper = await guideAt(reader, stationId, SEARCH_WORDS_UPPER);

    expect(upper.questions.map((q) => q.id)).toEqual(lower.questions.map((q) => q.id));
    expect(upper.questions.length).toBeGreaterThan(0);
  });

  for (const { name, words } of BLANK_SEARCHES) {
    test(`FR-SG-03: [TC-068] ${name} lists every question of the guide`, async ({ hallsApi, guideApiAs }) => {
      const stationId = await stationIdAt(hallsApi, READ_STATION);
      const reader = await guideApiAs(HALL_RESPONSIBLE);

      const list = await guideAt(reader, stationId, words);

      expect(list.questions.length).toBe(list.total);
      expect(list.total).toBeGreaterThan(0);
    });
  }

  test('FR-SG-04: [TC-068] a search that matches nothing returns no question, so the screen can offer a new one', async ({
    hallsApi,
    guideApiAs,
  }) => {
    const stationId = await stationIdAt(hallsApi, READ_STATION);
    const reader = await guideApiAs(HALL_RESPONSIBLE);

    const list = await guideAt(reader, stationId, SEARCH_NO_MATCH);

    expect(list.questions).toEqual([]);
    expect(list.total, 'the guide itself is not empty').toBeGreaterThan(0);
    expect(list.can_write, 'the hall responsible may write the new question').toBe(true);
  });
});

test.describe('TC-070 refused questions are not stored', () => {
  for (const { name, text, refusal } of REFUSED_QUESTIONS) {
    test(`VAL-12: [TC-070] ${name} is refused with its reason and nothing is stored`, async ({
      hallsApi,
      guideApiAs,
    }) => {
      const stationId = await stationIdAt(hallsApi, READ_STATION);
      const writer = await guideApiAs(HALL_RESPONSIBLE);
      const before = await guideAt(writer, stationId);

      const response = await writer.record(stationId, TOPIC, text);

      expect(response.status()).toBe(refusal.status);
      expect(await response.json()).toEqual({ detail: refusal.detail, code: refusal.code });
      expect(await guideAt(writer, stationId), 'the guide is as it was').toEqual(before);
    });
  }
});

test.describe('TC-079 a talk that names a person, a time or a shift', () => {
  for (const { name, text } of REFUSED_TALKS) {
    test(`VAL-13: [TC-079] a talk that holds ${name} is refused with 422 and nothing is stored`, async ({
      hallsApi,
      guideApiAs,
    }) => {
      const stationId = await stationIdAt(hallsApi, READ_STATION);
      const writer = await guideApiAs(HALL_RESPONSIBLE);
      const before = await talkAt(writer, stationId);

      const response = await writer.saveTalk(stationId, { wrong: text });

      expect(response.status()).toBe(TALK_PRIVACY.status);
      expect(await response.json()).toEqual({ detail: TALK_PRIVACY.detail, code: TALK_PRIVACY.code });
      expect(await talkAt(writer, stationId), 'the talk of the season is as it was').toEqual(before);
    });
  }
});

test.describe('TC-081 who keeps the guide', () => {
  for (const role of NON_WRITER_ROLES) {
    test(`PERM-11: [TC-081] ${role} is refused on every write of the guide and nothing changes`, async ({
      hallsApi,
      guideApiAs,
    }) => {
      const stationId = await stationIdAt(hallsApi, READ_STATION);
      const reader = await guideApiAs(HALL_RESPONSIBLE);
      const printed = await questionNamed(reader, stationId, SEEDED_PRINTED);
      const closed = await questionNamed(reader, stationId, SEEDED_CLOSED);
      const open = await questionNamed(reader, stationId, SEEDED_OPEN);
      const before = await guideAt(reader, stationId);
      const refused = await guideApiAs(role);

      const attempts = {
        'record a question': await refused.record(stationId, WRITE_BODY.topic, WRITE_BODY.question),
        'answer a question': await refused.answer(open.id, {
          question: open.question,
          answer: REFUSED_ANSWER_TEXT,
          read_back_confirmed: true,
        }),
        'press already in the guide': await refused.shown(printed.id),
        'print a sheet': await refused.printQuestion(closed.id),
        'print the whole guide': await refused.printGuide(stationId),
        'confirm a sheet': await refused.confirm(printed.id),
        'remove a sheet': await refused.remove(closed.id),
        'save the talk': await refused.saveTalk(stationId, { changed: REFUSED_TALK_TEXT }),
      };

      for (const [action, response] of Object.entries(attempts)) {
        expect(response.status(), `${role}: ${action}`).toBe(FORBIDDEN_ROLE.status);
        expect((await response.json()).code, `${role}: ${action}`).toBe(FORBIDDEN_ROLE.code);
      }
      expect(await guideAt(reader, stationId), 'the guide is as it was').toEqual(before);
    });
  }

  test('PERM-11: [TC-081] the hall responsible of Electronics is refused at a station of another hall, on read and on write', async ({
    hallsApi,
    guideApiAs,
  }) => {
    const stationId = await stationIdAt(hallsApi, OTHER_HALL_STATION);
    const stranger = await guideApiAs(HALL_RESPONSIBLE);

    expect((await stranger.guide(stationId)).status(), 'read the guide').toBe(403);
    expect((await stranger.talk(stationId)).status(), 'read the talk').toBe(403);
    const writes = {
      'record a question': await stranger.record(stationId, WRITE_BODY.topic, WRITE_BODY.question),
      'print the whole guide': await stranger.printGuide(stationId),
      'save the talk': await stranger.saveTalk(stationId, { changed: REFUSED_TALK_TEXT }),
    };
    for (const [action, response] of Object.entries(writes)) {
      expect(response.status(), action).toBe(FORBIDDEN_ROLE.status);
      expect((await response.json()).code, action).toBe(FORBIDDEN_ROLE.code);
    }
  });

  test('PERM-11: [TC-081] Santa and the halls administrator read the guide but may not write; the technician and the seasonal elf may not read it', async ({
    hallsApi,
    guideApiAs,
  }) => {
    const stationId = await stationIdAt(hallsApi, READ_STATION);

    for (const role of [SANTA, HALLS_ADMINISTRATOR]) {
      const list = await guideAt(await guideApiAs(role), stationId);
      expect(list.can_write, `${role} can_write`).toBe(false);
    }
    expect((await guideAt(await guideApiAs(HALL_RESPONSIBLE), stationId)).can_write, 'own hall responsible').toBe(true);
    for (const role of NO_GUIDE_ROLES) {
      expect((await (await guideApiAs(role)).guide(stationId)).status(), `${role} reads the guide`).toBe(403);
    }
  });
});
