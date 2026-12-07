// Local-only capture (not committed).
import { defineConfig } from "@playwright/test";
export default defineConfig({
  testDir: "./tests/capture",
  outputDir: "/private/tmp/claude-501/s/979069854342/scratchpad/capture/pw-out",
  timeout: 300_000,
  workers: 1,
  reporter: "line",
  use: { baseURL: "http://localhost:3200", viewport: { width: 1280, height: 800 }, deviceScaleFactor: 2, colorScheme: "light" },
  webServer: [
    { command: "pnpm dev --port 3200", url: "http://localhost:3200", reuseExistingServer: true, timeout: 240_000,
      env: { E2E_AUTH_BYPASS: "1", AI_FAKE: "1", TEMPLATE_SOURCE: "content", DATABASE_URL: "pglite:memory" } },
    { command: "pnpm dev --port 3001", url: "http://localhost:3001", reuseExistingServer: true, timeout: 240_000,
      env: { E2E_AUTH_BYPASS: "1", E2E_ADMIN: "1", TEMPLATE_SOURCE: "content", DATABASE_URL: "pglite:memory", NEXT_DIST_DIR: ".next-admin" } },
  ],
});
