import { render } from "@testing-library/react";
import { cn, usePageTitle } from "@/lib/utils";

describe("cn", () => {
  it("joins classes and drops falsy ones", () => {
    expect(cn("a", false && "b", undefined, null, "c")).toBe("a c");
  });

  it("lets a later Tailwind class win a conflict", () => {
    expect(cn("p-2 text-sm", "p-4")).toBe("text-sm p-4");
  });

  it("accepts object and array forms", () => {
    expect(cn({ on: true, off: false }, ["x", ["y"]])).toBe("on x y");
  });
});

describe("usePageTitle", () => {
  function Screen({ name }: { name: string }) {
    usePageTitle(name);
    return null;
  }

  it("sets and updates the document title", () => {
    const { rerender } = render(<Screen name="Halls" />);
    expect(document.title).toBe("Halls · Station cards · NPE");
    rerender(<Screen name="Report" />);
    expect(document.title).toBe("Report · Station cards · NPE");
  });
});
