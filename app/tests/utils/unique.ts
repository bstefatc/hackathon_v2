import { randomUUID } from 'node:crypto';

/** A short lower-case token, unique per call, so that records of parallel workers and repeated runs never collide. */
export function uniqueToken(): string {
  return randomUUID().replace(/-/g, '').slice(0, 12);
}
