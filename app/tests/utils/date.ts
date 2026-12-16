/** The current UTC calendar month as YYYY-MM, the way the server stamps a month. */
export function currentUtcMonth(now: Date = new Date()): string {
  return now.toISOString().slice(0, 7);
}

/** The current UTC calendar date as YYYY-MM-DD, the way the server stamps a check date. */
export function currentUtcDate(now: Date = new Date()): string {
  return now.toISOString().slice(0, 10);
}
