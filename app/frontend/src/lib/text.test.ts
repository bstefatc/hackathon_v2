import { eventLabel, plural, stamp, statusLabel } from "@/lib/text";

describe("plural", () => {
  it("keeps the noun singular for exactly one", () => {
    expect(plural("station", 1)).toBe("1 station");
  });

  it.each([0, 2, 17])("adds an s for %i", (n) => {
    expect(plural("station", n)).toBe(`${n} stations`);
  });
});

describe("statusLabel", () => {
  it("labels each card status", () => {
    expect(statusLabel("current")).toBe("Current");
    expect(statusLabel("needs_update")).toBe("Needs update");
    expect(statusLabel("needs_replacement")).toBe("Replace the paper card");
  });
});

describe("eventLabel", () => {
  it("labels each status without a new language", () => {
    expect(eventLabel("current")).toBe("Current (paper in place)");
    expect(eventLabel("needs_update")).toBe("Board changed, STOP card hangs");
    expect(eventLabel("needs_replacement")).toBe("New revision, paper waiting to be replaced");
  });

  it("names the new language when the paper waits for replacement", () => {
    expect(eventLabel("needs_replacement", { name: "Polski" })).toBe(
      "New language at the station (Polski), paper waiting to be replaced",
    );
  });

  it("ignores the language for other statuses", () => {
    expect(eventLabel("current", { name: "Polski" })).toBe("Current (paper in place)");
    expect(eventLabel("needs_update", { name: "Polski" })).toBe("Board changed, STOP card hangs");
  });

  it("treats a null language as none", () => {
    expect(eventLabel("needs_replacement", null)).toBe("New revision, paper waiting to be replaced");
  });
});

describe("stamp", () => {
  it("turns an ISO time into date and minutes", () => {
    expect(stamp("2026-12-14T09:00:00Z")).toBe("2026-12-14 09:00");
    expect(stamp("2026-01-02T23:59:59.123456+00:00")).toBe("2026-01-02 23:59");
  });
});
