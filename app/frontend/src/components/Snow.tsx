import { useEffect, useRef } from "react";

type Flake = { x: number; y: number; r: number; v: number; d: number; a: number };

/**
 * Falling snow behind the page, ported from the prototype's canvas script.
 * Off for people who ask the system to reduce motion; hidden when printing;
 * pauses in a hidden tab (requestAnimationFrame does not run there).
 */
export default function Snow() {
  const ref = useRef<HTMLCanvasElement>(null);

  useEffect(() => {
    const cv = ref.current;
    if (!cv) return;
    const reduce = window.matchMedia?.("(prefers-reduced-motion: reduce)").matches ?? false;
    let cx: CanvasRenderingContext2D | null = null;
    try {
      cx = reduce ? null : cv.getContext("2d");
    } catch {
      cx = null; // jsdom has no canvas
    }
    if (!cx) {
      cv.style.display = "none";
      return;
    }
    const ctx = cx;
    let W = 0;
    let H = 0;
    const flakes: Flake[] = [];
    const flake = (top: boolean): Flake => ({
      x: Math.random() * W,
      y: top ? -10 : Math.random() * H,
      r: Math.random() * 2.2 + 0.6,
      v: Math.random() * 0.7 + 0.35,
      d: Math.random() * Math.PI * 2,
      a: Math.random() * 0.5 + 0.4,
    });

    function size() {
      const dpr = window.devicePixelRatio || 1;
      W = window.innerWidth;
      H = window.innerHeight;
      cv!.width = W * dpr;
      cv!.height = H * dpr;
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      const n = Math.min(220, Math.round((W * H) / 9000));
      while (flakes.length < n) flakes.push(flake(false));
      flakes.length = n;
    }

    let t = 0;
    let frame = 0;
    function tick() {
      t += 0.01;
      ctx.clearRect(0, 0, W, H);
      for (const f of flakes) {
        f.y += f.v * (1 + f.r * 0.25);
        f.x += Math.sin(t + f.d) * 0.4;
        if (f.y > H + 5) Object.assign(f, flake(true));
        if (f.x > W + 5) f.x = -5;
        else if (f.x < -5) f.x = W + 5;
        ctx.beginPath();
        ctx.arc(f.x, f.y, f.r, 0, Math.PI * 2);
        ctx.fillStyle = `rgba(255,255,255,${f.a})`;
        ctx.fill();
      }
      frame = requestAnimationFrame(tick);
    }

    window.addEventListener("resize", size);
    size();
    frame = requestAnimationFrame(tick);
    return () => {
      window.removeEventListener("resize", size);
      cancelAnimationFrame(frame);
    };
  }, []);

  return (
    <canvas
      ref={ref}
      id="snow"
      aria-hidden="true"
      className="pointer-events-none fixed inset-0 -z-10 h-full w-full print:hidden"
    />
  );
}
