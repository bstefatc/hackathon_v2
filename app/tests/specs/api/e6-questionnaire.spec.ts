import { test, expect } from '../../fixtures';
import type { QuestionnaireView } from '../../api/types';
import {
  ADDRESS,
  BAD_ADDRESSES,
  BAD_EMAILS,
  CONTACT_MISMATCH,
  ELF,
  EMAIL_INVALID,
  EXPERIENCE_STATION,
  FORBIDDEN_ROLE,
  HALLS_ADMINISTRATOR,
  INVALID_YEARS,
  POSTAL_ADDRESS_INVALID,
  SANTA,
  YEARS_INVALID,
  answer,
  postalAnswer,
  uniqueEmail,
} from '../../data/e6-questionnaire';
import { resolveStation } from '../../steps/questionnaire.steps';

// Oracle: docs/test-cases/E6-test-cases.md (TC-042, 043, 044, 045, 050); docs/requirements.md FR-QST-01, 03, 07,
// RULE-13, VAL-06 to 08, PERM-13.
// Read-only against the shared demo server: every answer below is refused before anything is written. The answers that
// are accepted are in e6-questionnaire-writes.spec.ts, for an isolated server.

test.describe('TC-042 a malformed email is refused', () => {
  for (const email of BAD_EMAILS) {
    test(`VAL-07: [TC-042] "${email}" is refused with 422 EMAIL_INVALID`, async ({ questionnaireApi }) => {
      const { stationId } = await resolveStation(questionnaireApi, EXPERIENCE_STATION);

      const response = await questionnaireApi.submit(answer(stationId, { email }));

      expect(response.status()).toBe(EMAIL_INVALID.status);
      expect(await response.json()).toMatchObject({ code: EMAIL_INVALID.code });
    });
  }
});

test.describe('TC-043 a postal address needs a number and two parts', () => {
  for (const postal_address of BAD_ADDRESSES) {
    test(`VAL-08: [TC-043] "${postal_address}" is refused with 422 POSTAL_ADDRESS_INVALID`, async ({
      questionnaireApi,
    }) => {
      const { stationId } = await resolveStation(questionnaireApi, EXPERIENCE_STATION);

      const response = await questionnaireApi.submit(postalAnswer(stationId, { postal_address }));

      expect(response.status()).toBe(POSTAL_ADDRESS_INVALID.status);
      expect(await response.json()).toMatchObject({ code: POSTAL_ADDRESS_INVALID.code });
    });
  }
});

test.describe('TC-044 only the field of the chosen way is sent', () => {
  test('FR-QST-03: [TC-044] an address sent with the email way is a validation error', async ({ questionnaireApi }) => {
    const { stationId } = await resolveStation(questionnaireApi, EXPERIENCE_STATION);

    const response = await questionnaireApi.submit(answer(stationId, { postal_address: ADDRESS }));

    expect(response.status()).toBe(CONTACT_MISMATCH.status);
    expect(await response.json()).toMatchObject({ code: CONTACT_MISMATCH.code, detail: CONTACT_MISMATCH.detail });
  });

  test('FR-QST-03: [TC-044] an email sent with the post way is a validation error', async ({ questionnaireApi }) => {
    const { stationId } = await resolveStation(questionnaireApi, EXPERIENCE_STATION);

    const response = await questionnaireApi.submit(postalAnswer(stationId, { email: uniqueEmail() }));

    expect(response.status()).toBe(CONTACT_MISMATCH.status);
    expect(await response.json()).toMatchObject({ code: CONTACT_MISMATCH.code, detail: CONTACT_MISMATCH.detail });
  });
});

test.describe('TC-045 years of experience are a whole number from 0 to 99', () => {
  for (const years of INVALID_YEARS) {
    test(`VAL-06: [TC-045] years "${years}" is refused with 422 YEARS_INVALID`, async ({ questionnaireApi }) => {
      const { stationId } = await resolveStation(questionnaireApi, EXPERIENCE_STATION);

      const response = await questionnaireApi.submit(answer(stationId, { years }));

      expect(response.status()).toBe(YEARS_INVALID.status);
      expect(await response.json()).toMatchObject({ code: YEARS_INVALID.code, detail: YEARS_INVALID.detail });
    });
  }
});

test.describe('TC-050 the count of answers is for Santa only', () => {
  test('FR-QST-07: [TC-050] Santa gets the count, the seasonal elf gets none and the halls administrator is refused', async ({
    questionnaireApiAs,
  }) => {
    const santa = await questionnaireApiAs(SANTA);
    const elf = await questionnaireApiAs(ELF);
    const administrator = await questionnaireApiAs(HALLS_ADMINISTRATOR);

    const santaView = await santa.form();
    expect(santaView.status()).toBe(200);
    expect(typeof ((await santaView.json()) as QuestionnaireView).answers, "Santa's count").toBe('number');
    const elfView = await elf.form();
    expect(elfView.status()).toBe(200);
    expect(((await elfView.json()) as QuestionnaireView).answers, "the elf's count").toBeNull();
    const refused = await administrator.form();
    expect(refused.status()).toBe(FORBIDDEN_ROLE.status);
    expect(await refused.json()).toMatchObject({ code: FORBIDDEN_ROLE.code });
  });
});
