import "@testing-library/jest-dom/vitest";
import { cleanup } from "@testing-library/react";
import { afterEach, beforeEach, vi } from "vitest";

// Files with `@vitest-environment node` (the build test) have no window.
const hasWindow = typeof window !== "undefined";

// jsdom has no ResizeObserver; Radix's checkbox measures itself with one.
if (hasWindow && !("ResizeObserver" in window)) {
  class ResizeObserverStub {
    observe() {}
    unobserve() {}
    disconnect() {}
  }
  (window as unknown as { ResizeObserver: unknown }).ResizeObserver = ResizeObserverStub;
  (globalThis as unknown as { ResizeObserver: unknown }).ResizeObserver = ResizeObserverStub;
}

beforeEach(() => {
  if (!hasWindow) return;
  localStorage.clear();
  window.print = vi.fn();
});

afterEach(() => {
  if (hasWindow) cleanup();
  vi.unstubAllGlobals();
});
