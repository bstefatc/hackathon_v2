import { test, expect } from '../../fixtures';
import type { QuestionnaireReceipt, QuestionnaireView } from '../../api/types';
import {
  ADDRESS,
  ADDRESS_FRAGMENT,
  ALL_ROLES,
  CONTACT_KEYS,
  EMAIL_TAKEN,
  EXPERIENCE_STATION,
  FEW_YEARS,
  MANY_YEARS,
  OTHER_HALL_STATION,
  PREFERRED_PLACE,
  PREFERRED_STATION,
  SANTA,
  SECOND_ADDRESS,
  SWEEP_CARD,
  VALID_YEARS,
  answer,
  experienceLabel,
  postalAnswer,
  uniqueEmail,
} from '../../data/e6-questionnaire';
import { findFreeElf, resolveStation } from '../../steps/questionnaire.steps';
import { jsonKeys } from '../../utils/json';

// Oracle: docs/test-cases/E6-test-cases.md (TC-041, 042, 043, 045, 046, 049, 050); docs/requirements.md FR-QST-01, 02,
// 04, 07, RULE-13, ST-04, VAL-06 to 08, FR-POS-05, PERM-13, PERM-14, NFR-12.
// Each case sends an answer for good: it creates a free elf that is never deleted. They run only against a server on
// this machine, seeded fresh for the run (the isolatedQuestionnaireApi fixture skips them anywhere else). Emails are
// new for every case; counts and codes are asserted as "grows" and "differs", never as an exact number, because cases
// in other files answer too. The refusals are in e6-questionnaire.spec.ts. Not here: the logs of TC-049 (no HTTP
// surface; BE/test_questionnaire.py::test_questionnaire_logs_no_email_or_address) and "exactly one contact stored"
// of TC-044 (a database constraint; BE/test_questionnaire.py::test_exactly_one_contact_stored_check_constraint).

test.describe('TC-041 an answer creates one free elf', () => {
  test('FR-QST-04: [TC-041] a valid answer returns a new worker code, no name, and the elf is free with that code', async ({
    isolatedQuestionnaireApi,
    positionsApi,
  }) => {
    const { stationId } = await resolveStation(isolatedQuestionnaireApi, EXPERIENCE_STATION);
    const first = await isolatedQuestionnaireApi.submit(answer(stationId));
    const second = await isolatedQuestionnaireApi.submit(answer(stationId));

    expect(first.status()).toBe(201);
    expect(second.status()).toBe(201);
    const one = (await first.json()) as QuestionnaireReceipt;
    const two = (await second.json()) as QuestionnaireReceipt;
    expect(Object.keys(one).sort(), 'the receipt holds the code and the way only').toEqual(['code', 'contact_by']);
    expect(one).toMatchObject({ code: expect.stringMatching(/^ELF-\d+$/), contact_by: 'email' });
    expect(two.code, 'a second answer gets a new code').not.toBe(one.code);
    expect(Number(two.code.slice('ELF-'.length)), 'the next code follows the largest').toBeGreaterThan(
      Number(one.code.slice('ELF-'.length)),
    );
    const { elf } = await findFreeElf(positionsApi, stationId, one.code);
    expect(elf, `${one.code} is in the free list`).toBeDefined();
    expect(Object.keys(elf!), 'a free elf has a code and no name').not.toContain('name');
    expect(elf!.language.code).toBe('pl');
  });

  test('FR-QST-04: [TC-041] the new elf is in the free list of every station, under the station it has most experience with', async ({
    isolatedQuestionnaireApi,
    positionsApi,
  }) => {
    const { stationId } = await resolveStation(isolatedQuestionnaireApi, EXPERIENCE_STATION);
    const { stationId: otherStationId } = await resolveStation(isolatedQuestionnaireApi, OTHER_HALL_STATION);
    const response = await isolatedQuestionnaireApi.submit(answer(stationId));
    expect(response.status()).toBe(201);
    const { code } = (await response.json()) as QuestionnaireReceipt;

    for (const id of [stationId, otherStationId]) {
      const { group, elf } = await findFreeElf(positionsApi, id, code);
      expect(elf, `${code} in the free list of station ${id}`).toBeDefined();
      expect(group!.label).toBe(experienceLabel(EXPERIENCE_STATION));
    }
  });
});

test.describe('TC-042 a repeated email is refused', () => {
  test('RULE-13: [TC-042] the same email in other letters is refused with 409 EMAIL_TAKEN; a different one is accepted', async ({
    isolatedQuestionnaireApi,
  }) => {
    const { stationId } = await resolveStation(isolatedQuestionnaireApi, EXPERIENCE_STATION);
    const email = uniqueEmail();
    const mixedCase = email.replace('elf.', 'Elf.').replace('@npe', '@NPE');

    const first = await isolatedQuestionnaireApi.submit(answer(stationId, { email: mixedCase }));
    const repeat = await isolatedQuestionnaireApi.submit(answer(stationId, { email: email.toUpperCase() }));
    const other = await isolatedQuestionnaireApi.submit(answer(stationId));

    expect(first.status()).toBe(201);
    expect(repeat.status()).toBe(EMAIL_TAKEN.status);
    expect(await repeat.json()).toMatchObject({ code: EMAIL_TAKEN.code, detail: EMAIL_TAKEN.detail });
    expect(other.status(), 'a different email is accepted').toBe(201);
  });
});

test.describe('TC-043 a postal address may be sent again', () => {
  test('EC-10: [TC-043] a valid address is accepted and the same address again is accepted as a second elf', async ({
    isolatedQuestionnaireApi,
  }) => {
    const { stationId } = await resolveStation(isolatedQuestionnaireApi, EXPERIENCE_STATION);

    const first = await isolatedQuestionnaireApi.submit(postalAnswer(stationId, { postal_address: SECOND_ADDRESS }));
    const repeat = await isolatedQuestionnaireApi.submit(postalAnswer(stationId, { postal_address: SECOND_ADDRESS }));

    expect(first.status()).toBe(201);
    expect(repeat.status()).toBe(201);
    const one = (await first.json()) as QuestionnaireReceipt;
    const two = (await repeat.json()) as QuestionnaireReceipt;
    expect(one.contact_by).toBe('post');
    expect(two.contact_by).toBe('post');
    expect(two.code, 'the repeat is a new elf').not.toBe(one.code);
  });
});

test.describe('TC-045 the edges of the years rule are accepted', () => {
  for (const years of VALID_YEARS) {
    test(`VAL-06: [TC-045] years "${years}" is accepted`, async ({ isolatedQuestionnaireApi }) => {
      const { stationId } = await resolveStation(isolatedQuestionnaireApi, EXPERIENCE_STATION);

      const response = await isolatedQuestionnaireApi.submit(answer(stationId, { years }));

      expect(response.status()).toBe(201);
    });
  }
});

test.describe('TC-046 the preferred station is a label, not a sort key', () => {
  test('FR-QST-02: [TC-046] an answer without a preferred station is accepted; with one, the free list shows it as a label and the order stays by code', async ({
    isolatedQuestionnaireApi,
    positionsApi,
  }) => {
    const { stationId } = await resolveStation(isolatedQuestionnaireApi, EXPERIENCE_STATION);
    const { stationId: preferredId } = await resolveStation(isolatedQuestionnaireApi, PREFERRED_STATION);
    const plain = await isolatedQuestionnaireApi.submit(answer(stationId, FEW_YEARS));
    const eager = await isolatedQuestionnaireApi.submit(answer(stationId, { ...MANY_YEARS, preferred_station_id: preferredId }));
    expect(plain.status(), 'no preferred station').toBe(201);
    expect(eager.status()).toBe(201);
    const plainCode = ((await plain.json()) as QuestionnaireReceipt).code;
    const eagerCode = ((await eager.json()) as QuestionnaireReceipt).code;

    const { view, group, elf: plainElf } = await findFreeElf(positionsApi, stationId, plainCode);
    const eagerElf = group!.elves.find((e) => e.code === eagerCode);

    expect(plainElf!.prefers, 'no label without a preference').toBeNull();
    expect(eagerElf!.prefers).toBe(PREFERRED_PLACE);
    expect(group!.label, 'listed under the experience station, not the preferred one').toBe(experienceLabel(EXPERIENCE_STATION));
    const codes = group!.elves.map((e) => e.code);
    expect(codes, 'ordered by code').toEqual([...codes].sort());
    expect(codes.indexOf(plainCode), 'few years and English still come first by code').toBeLessThan(codes.indexOf(eagerCode));
    expect(view.free_groups[0].label, 'the group of the station being viewed comes first').toBe(experienceLabel(EXPERIENCE_STATION));
  });
});

test.describe('TC-049 neither the email nor the address appears in any response', () => {
  for (const role of ALL_ROLES) {
    test(`PERM-14: [TC-049] as ${role}, no read endpoint returns the email or the address of an answer, or a contact key`, async ({
      isolatedQuestionnaireApi,
      questionnaireApiAs,
      readsApiAs,
    }) => {
      const { hallId, stationId } = await resolveStation(isolatedQuestionnaireApi, EXPERIENCE_STATION);
      const email = uniqueEmail();
      const byEmail = await (await questionnaireApiAs(SANTA)).submit(answer(stationId, { email }));
      const byPost = await isolatedQuestionnaireApi.submit(postalAnswer(stationId, { postal_address: ADDRESS }));
      expect(byEmail.status()).toBe(201);
      expect(byPost.status()).toBe(201);
      expect(await byEmail.text(), 'the answer to the sender').not.toContain(email);
      expect(await byPost.text(), 'the answer to the sender').not.toContain(ADDRESS_FRAGMENT);
      expect(Object.keys(await byEmail.json())).not.toContain('email');

      const reads = await (await readsApiAs(role)).readEverything({ hallId, stationId, cardCode: SWEEP_CARD });

      expect(reads.filter((r) => r.status === 200).length, 'the role reads something').toBeGreaterThan(0);
      for (const read of reads) {
        expect(read.text.toLowerCase(), `${role} ${read.path}`).not.toContain(email);
        expect(read.text.toLowerCase(), `${role} ${read.path}`).not.toContain(ADDRESS_FRAGMENT);
        expect(jsonKeys(read.text).filter((key) => CONTACT_KEYS.includes(key)), `${role} ${read.path} contact keys`).toEqual([]);
      }
    });
  }
});

test.describe('TC-050 the count of answers grows with an answer', () => {
  test('FR-QST-07: [TC-050] Santa’s count grows after an answer and the elf still sees no count', async ({
    isolatedQuestionnaireApi,
    questionnaireApiAs,
  }) => {
    const santa = await questionnaireApiAs(SANTA);
    const { stationId } = await resolveStation(isolatedQuestionnaireApi, EXPERIENCE_STATION);
    const before = ((await (await santa.form()).json()) as QuestionnaireView).answers!;

    expect((await isolatedQuestionnaireApi.submit(answer(stationId))).status()).toBe(201);

    const after = ((await (await santa.form()).json()) as QuestionnaireView).answers!;
    expect(after, 'one more answer at least').toBeGreaterThanOrEqual(before + 1);
    expect(((await (await isolatedQuestionnaireApi.form()).json()) as QuestionnaireView).answers).toBeNull();
  });
});
