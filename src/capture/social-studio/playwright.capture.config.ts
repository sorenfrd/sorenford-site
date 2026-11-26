// Local-only capture for the sorenford.com case study (not committed).
import { defineConfig } from "@playwright/test";
export default defineConfig({
  testDir: "./tests/capture",
  outputDir: "/private/tmp/claude-501/-Users-eos0327-sford--claude-spares-spare-zYAd45/75d3b54d-fd8b-4f32-8b17-cd229b8711f9/scratchpad/capture/pw-out",
  timeout: 180_000,
  workers: 1,
  reporter: "line",
  use: { baseURL: "http://localhost:3000", viewport: { width: 1280, height: 800 }, deviceScaleFactor: 2, colorScheme: "light" },
  webServer: [
    { command: "pnpm dev --port 3000", url: "http://localhost:3000", reuseExistingServer: true,
      env: { E2E_AUTH_BYPASS: "1", TEMPLATE_SOURCE: "content", DATABASE_URL: "pglite:memory", AUTH_SECRET: "e2e-only-test-secret-signs-nothing-real" } },
    { command: "pnpm dev --port 3001", url: "http://localhost:3001", reuseExistingServer: true,
      env: { E2E_AUTH_BYPASS: "1", E2E_ADMIN: "1", DATABASE_URL: "pglite:memory", NEXT_DIST_DIR: ".next-admin" } },
  ],
});
