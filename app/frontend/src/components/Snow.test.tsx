import { render } from "@testing-library/react";
import Snow from "@/components/Snow";

afterEach(() => vi.restoreAllMocks());

const canvas = () => document.getElementById("snow") as HTMLCanvasElement;

it("is decorative and hidden from assistive technology", () => {
  vi.spyOn(HTMLCanvasElement.prototype, "getContext").mockReturnValue(null);
  render(<Snow />);
  expect(canvas()).toHaveAttribute("aria-hidden", "true");
});

it("hides itself when there is no 2D context", () => {
  vi.spyOn(HTMLCanvasElement.prototype, "getContext").mockReturnValue(null);
  render(<Snow />);
  expect(canvas().style.display).toBe("none");
});

it("stays off when the user asks for reduced motion", () => {
  const getContext = vi.spyOn(HTMLCanvasElement.prototype, "getContext");
  vi.stubGlobal("matchMedia", vi.fn(() => ({ matches: true })));
  render(<Snow />);
  expect(getContext).not.toHaveBeenCalled();
  expect(canvas().style.display).toBe("none");
});

it("animates with a context and stops on unmount", () => {
  const ctx = { setTransform: vi.fn(), clearRect: vi.fn(), beginPath: vi.fn(), arc: vi.fn(), fill: vi.fn(), fillStyle: "" };
  vi.spyOn(HTMLCanvasElement.prototype, "getContext").mockReturnValue(ctx as unknown as CanvasRenderingContext2D);
  const frames: FrameRequestCallback[] = [];
  vi.stubGlobal("requestAnimationFrame", vi.fn((cb: FrameRequestCallback) => frames.push(cb)));
  const cancel = vi.fn();
  vi.stubGlobal("cancelAnimationFrame", cancel);

  const { unmount } = render(<Snow />);
  expect(canvas().style.display).toBe("");
  expect(ctx.setTransform).toHaveBeenCalled();
  expect(frames).toHaveLength(1);

  frames[0](0);
  expect(ctx.clearRect).toHaveBeenCalled();
  expect(ctx.arc).toHaveBeenCalled();
  expect(frames).toHaveLength(2);

  unmount();
  expect(cancel).toHaveBeenCalledWith(2);
});
