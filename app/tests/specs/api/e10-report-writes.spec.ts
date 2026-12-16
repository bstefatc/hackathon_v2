import { test, expect } from '../../fixtures';
import { RETURNER_WORDS } from '../../data/e10-report';
import { EXPERIENCE_STATION, answer } from '../../data/e6-questionnaire';
import { readReport } from '../../steps/note.steps';
import { resolveStation } from '../../steps/questionnaire.steps';
import { jsonKeys } from '../../utils/json';

// Oracle: docs/test-cases/E10-test-cases.md (TC-090); docs/requirements.md FR-RPT-10. The case sends a questionnaire
// answer, which creates a free elf for good: it runs only against a server on this machine (the
// isolatedQuestionnaireApi fixture skips it elsewhere). The report is compared by its keys, not by its values, because
// cases in other files write notes and guide counts at the same time.

test.describe('TC-090 an answered questionnaire adds nothing to the report', () => {
  test('FR-RPT-10: [TC-090] after an elf answers the questionnaire the report has the same keys and none names a returner or an answer', async ({
    reportApi,
    isolatedQuestionnaireApi,
  }) => {
    const { stationId } = await resolveStation(isolatedQuestionnaireApi, EXPERIENCE_STATION);
    const before = new Set(jsonKeys(JSON.stringify(await readReport(reportApi))));

    const sent = await isolatedQuestionnaireApi.submit(answer(stationId));
    expect(sent.status()).toBe(201);
    const after = new Set(jsonKeys(JSON.stringify(await readReport(reportApi))));

    expect([...after].sort(), 'keys of the report after an answer').toEqual([...before].sort());
    expect([...after].filter((key) => RETURNER_WORDS.some((word) => key.toLowerCase().includes(word)))).toEqual([]);
  });
});
