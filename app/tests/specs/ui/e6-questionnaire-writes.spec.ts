import { test, expect } from '../../fixtures';
import { ADDRESS, ADDRESS_FRAGMENT, THANK_YOU, uniqueEmail } from '../../data/e6-questionnaire';
import { fillCommonAnswer, openQuestionnaireAsElf } from '../../steps/questionnaire.steps';

// Oracle: docs/test-cases/E6-test-cases.md (TC-049); docs/requirements.md PERM-14, NFR-12.
// The answer is sent for good (it creates an elf that is never deleted): the case runs only against a server on this
// machine, seeded fresh for the run (the isolatedServer fixture skips it anywhere else).

test.describe('TC-049 the screen does not show the contact back', () => {
  test('PERM-14: [TC-049] after sending by email, the thank-you names the code and the way, and the email is nowhere on screen', async ({
    page,
    isolatedServer,
  }) => {
    void isolatedServer;
    const email = uniqueEmail();
    const questionnaire = await openQuestionnaireAsElf(page);
    await fillCommonAnswer(questionnaire);
    await questionnaire.chooseContact('email');
    await questionnaire.fillEmail(email);

    await questionnaire.send();

    await expect(questionnaire.thankYou).toHaveText(THANK_YOU('email'));
    await expect(questionnaire.body).not.toContainText(email);
    await expect(questionnaire.emailInput, 'the form is cleared').toHaveCount(0);
  });

  test('PERM-14: [TC-049] after sending by post, the thank-you names the code and the way, and the address is nowhere on screen', async ({
    page,
    isolatedServer,
  }) => {
    void isolatedServer;
    const questionnaire = await openQuestionnaireAsElf(page);
    await fillCommonAnswer(questionnaire);
    await questionnaire.chooseContact('post');
    await questionnaire.fillAddress(ADDRESS);

    await questionnaire.send();

    await expect(questionnaire.thankYou).toHaveText(THANK_YOU('post'));
    await expect(questionnaire.body).not.toContainText(ADDRESS_FRAGMENT, { ignoreCase: true });
    await expect(questionnaire.addressInput, 'the form is cleared').toHaveCount(0);
  });
});
