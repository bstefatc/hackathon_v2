import type { Page } from '@playwright/test';

/** The app as a whole: an address typed into the browser, and the token the app keeps between page loads. */
export class AppPage {
  /** Where the app keeps the token of its session (frontend/src/lib/api.ts). */
  private static readonly TOKEN_KEY = 'station-cards-token';

  constructor(private readonly page: Page) {}

  /** Opens an app address as a person typing it in would: a full page load, with whatever token the app kept. */
  async open(path: string) {
    await this.page.goto(path);
  }

  /** Makes the app start with this token kept, as if an earlier visit had left it; call before the first `open`. */
  async startWithToken(token: string) {
    await this.page.addInitScript(
      ([key, value]) => localStorage.setItem(key, value),
      [AppPage.TOKEN_KEY, token],
    );
  }
}
