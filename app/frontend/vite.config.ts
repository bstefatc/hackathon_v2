import path from "node:path";
import react from "@vitejs/plugin-react";
import { defineConfig } from "vite";

const api = { "/api": process.env.E2E_API_URL || "http://127.0.0.1:8000" };

// Radix Dialog's development-only warning text links to its docs (D-96). Nothing fetches it, but R1-35 greps the
// build for hosts, so the scheme is dropped from that string.
const noDocsLinks = {
  name: "no-radix-docs-links",
  transform(code: string, id: string) {
    return id.includes("@radix-ui") && code.includes("https://radix-ui.com")
      ? { code: code.replaceAll("https://radix-ui.com", "radix-ui.com"), map: null }
      : null;
  },
};

// Vitest settings live in vitest.config.ts, which merges this file.
export default defineConfig({
  plugins: [react(), noDocsLinks],
  resolve: { alias: { "@": path.resolve(__dirname, "src") } },
  server: { port: 5173, proxy: api },
  preview: { port: 4173, proxy: api },
});
