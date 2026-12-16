import type { Locator, Page } from '@playwright/test';
import { leaveNoteButton, noteRefusal, noteText, noteThanks } from '../locators/note-form.locators';

/** The anonymous near-miss form of a card. */
export class NoteFormPage {
  readonly text: Locator;
  readonly refusal: Locator;
  readonly thanks: Locator;

  constructor(private readonly page: Page) {
    this.text = noteText(page);
    this.refusal = noteRefusal(page);
    this.thanks = noteThanks(page);
  }

  /** Types the note and clicks Leave a note. */
  async leave(text: string) {
    await this.text.fill(text);
    await leaveNoteButton(this.page).click();
  }
}
