/** The keys at which two records differ, with both values; empty when they hold the same. Values are compared as JSON. */
export function differences<T>(
  actual: Record<string, T>,
  expected: Record<string, T>,
): Record<string, { actual: T | undefined; expected: T | undefined }> {
  const found: Record<string, { actual: T | undefined; expected: T | undefined }> = {};
  for (const key of new Set([...Object.keys(actual), ...Object.keys(expected)])) {
    if (JSON.stringify(actual[key]) !== JSON.stringify(expected[key])) {
      found[key] = { actual: actual[key], expected: expected[key] };
    }
  }
  return found;
}
