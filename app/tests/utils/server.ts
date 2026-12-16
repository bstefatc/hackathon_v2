/** True when the tests run against a server on this machine, the only kind a test may write permanent data to. */
export function isLocalServer(baseURL: string | undefined): boolean {
  if (!baseURL) return false;
  return ['localhost', '127.0.0.1', '[::1]'].includes(new URL(baseURL).hostname);
}
