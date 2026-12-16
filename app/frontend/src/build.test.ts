// @vitest-environment node
import { mkdtempSync, readFileSync, readdirSync, rmSync, statSync } from "node:fs";
import { tmpdir } from "node:os";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { build } from "vite";

const FRONTEND = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
// localhost and the XML namespace are not requests. reactjs.org and reactrouter.com appear only as
// documentation links inside React's and React Router's own error strings (D-44); nothing fetches them.
const ALLOWED_HOSTS = new Set(["localhost", "127.0.0.1", "www.w3.org", "reactjs.org", "reactrouter.com"]);

function walk(dir: string): string[] {
  return readdirSync(dir).flatMap((name) => {
    const full = path.join(dir, name);
    return statSync(full).isDirectory() ? walk(full) : [full];
  });
}

function externalHosts(text: string): string[] {
  const hosts = [...text.matchAll(/https?:\/\/([a-z0-9.-]+)/gi)].map((m) => m[1].toLowerCase());
  return hosts.filter((host) => !ALLOWED_HOSTS.has(host));
}

it("R1-35: the production build references no external host", async () => {
  const out = mkdtempSync(path.join(tmpdir(), "station-cards-build-"));
  const previous = process.env.NODE_ENV;
  process.env.NODE_ENV = "production";
  try {
    await build({ root: FRONTEND, logLevel: "silent", build: { outDir: out, emptyOutDir: true } });
    const files = walk(out);
    expect(files.some((f) => f.endsWith("index.html"))).toBe(true);
    const found: Record<string, string[]> = {};
    for (const file of files) {
      const hosts = externalHosts(readFileSync(file, "utf8"));
      if (hosts.length) found[path.relative(out, file)] = [...new Set(hosts)];
    }
    expect(found).toEqual({});
  } finally {
    if (previous === undefined) delete process.env.NODE_ENV;
    else process.env.NODE_ENV = previous;
    rmSync(out, { recursive: true, force: true });
  }
}, 120_000);

it("R1-35: index.html and src reference no CDN font or script", () => {
  const sources = [path.join(FRONTEND, "index.html"), ...walk(path.join(FRONTEND, "src"))].filter(
    (f) => !/\.test\.tsx?$/.test(f),
  );
  for (const file of sources) {
    const text = readFileSync(file, "utf8");
    expect({ file: path.relative(FRONTEND, file), hosts: externalHosts(text) }).toEqual({
      file: path.relative(FRONTEND, file),
      hosts: [],
    });
    expect(text).not.toMatch(/(fonts\.googleapis|fonts\.gstatic|cdn\.|unpkg\.com|cdnjs|jsdelivr)/i);
    expect(text).not.toMatch(/@import\s+url\(/i);
  }
});
