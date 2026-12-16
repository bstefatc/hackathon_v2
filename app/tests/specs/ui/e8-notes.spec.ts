import { test, expect } from '../../fixtures';
import { NOTE_NAMES_TIME_OR_SHIFT, REFUSAL_CARD, REFUSED_NOTES_ON_SCREEN } from '../../data/e8-notes';
import { openNoteFormAsSanta } from '../../steps/note.steps';

// Oracle: docs/test-cases/E8-test-cases.md (TC-038); docs/requirements.md VAL-05, RULE-12. Read only against the shared
// demo server: a note that names a time or a shift is refused, so nothing is written. The person-name rule has no
// oracle yet (G-71).

test.describe('TC-038 a note that names a time or a shift is refused on the card', () => {
  for (const { name, text } of REFUSED_NOTES_ON_SCREEN) {
    test(`VAL-05: [TC-038] ${name} shows the refusal and the text stays in the form`, async ({ page }) => {
      const form = await openNoteFormAsSanta(page, REFUSAL_CARD);

      await form.leave(text);

      await expect(form.refusal).toHaveText(NOTE_NAMES_TIME_OR_SHIFT.detail);
      await expect(form.text, 'the text is kept so it can be corrected').toHaveValue(text);
      await expect(form.thanks).toHaveCount(0);
    });
  }
});
