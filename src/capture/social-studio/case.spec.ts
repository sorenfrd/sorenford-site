// Local-only capture for the sorenford.com case study (not committed). Demo person, AI off, as production launched.
import fs from "node:fs";
import path from "node:path";
import { test, type Page, type BrowserContext } from "@playwright/test";
import { seedDetails } from "../helpers/e2e";

const ROOT = "/private/tmp/claude-501/-Users-eos0327-sford--claude-spares-spare-zYAd45/75d3b54d-fd8b-4f32-8b17-cd229b8711f9/scratchpad/capture";
const STILLS = `${ROOT}/stills`;
fs.mkdirSync(STILLS, { recursive: true });
const drawn = (page: Page) => page.waitForFunction(() => document.querySelector(".editor__frame")?.getAttribute("data-drawn") === "true");
const CLEAN = "nextjs-portal{display:none!important}";

/** A drawn cursor (an arrow with a click ring) that follows real pointer events, so the recording shows where it clicks. */
const CURSOR = () => {
  const make = () => {
    if (document.getElementById("cap-cursor")) return;
    const c = document.createElement("div");
    c.id = "cap-cursor";
    c.innerHTML = '<svg width="26" height="26" viewBox="0 0 26 26"><path d="M4 2 L4 21 L9 16.5 L12.5 24 L15.5 22.6 L12 15.2 L18.5 15.2 Z" fill="#0b2233" stroke="#fff" stroke-width="1.6" stroke-linejoin="round"/></svg><span></span>';
    Object.assign(c.style, { position: "fixed", left: "0", top: "0", zIndex: "2147483647", pointerEvents: "none", transform: "translate(-100px,-100px)", width: "26px", height: "26px" });
    const ring = c.querySelector("span") as HTMLSpanElement;
    Object.assign(ring.style, { position: "absolute", left: "-14px", top: "-14px", width: "32px", height: "32px", borderRadius: "50%", border: "3px solid rgba(240,78,35,.85)", opacity: "0", transform: "scale(.4)", transition: "opacity .35s, transform .35s" });
    document.documentElement.appendChild(c);
    const st = document.createElement("style");
    st.textContent = "nextjs-portal{display:none!important} *{cursor:none!important}";
    document.documentElement.appendChild(st);
    addEventListener("pointermove", (e) => { c.style.transform = `translate(${e.clientX - 3}px,${e.clientY - 2}px)`; }, true);
    addEventListener("pointerdown", () => { ring.style.transition = "none"; ring.style.opacity = "1"; ring.style.transform = "scale(.4)"; requestAnimationFrame(() => { ring.style.transition = "opacity .45s, transform .45s"; ring.style.opacity = "0"; ring.style.transform = "scale(1.3)"; }); }, true);
  };
  if (document.readyState === "loading") addEventListener("DOMContentLoaded", make); else make();
};

async function prep(page: Page) {
  await seedDetails(page, { name: "Alex Morgan" });
  await page.addInitScript(() => { try { localStorage.setItem("eos-hint-edit-on-post", "1"); } catch {} });
}

async function shot(page: Page, name: string) {
  await page.addStyleTag({ content: CLEAN });
  await page.waitForTimeout(700);
  await page.screenshot({ path: `${STILLS}/${name}.png` });
}

test("stills", async ({ page, context }) => {
  await prep(page);
  await page.goto("/"); await page.waitForTimeout(3000); await shot(page, "gallery");
  await page.goto("/t/vision-same-page"); await drawn(page); await shot(page, "edit");
  await page.goto("/t/book-data"); await drawn(page); await shot(page, "styles");
  await page.goto("/t/vision-same-page?tab=share"); await drawn(page);
  await page.waitForTimeout(1200); await shot(page, "share");
  await page.goto("/t/ids-carousel"); await drawn(page); await shot(page, "carousel");
  const admin = await context.newPage();
  await prep(admin);
  await admin.goto("http://localhost:3001/admin"); await admin.waitForTimeout(3500); await shot(admin, "admin-list");
  await admin.goto("http://localhost:3001/admin/t/ids-carousel"); await admin.waitForTimeout(6000); await shot(admin, "admin-editor");
});

test("phone", async ({ browser }) => {
  const ctx = await browser.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, isMobile: true, hasTouch: true });
  const page = await ctx.newPage();
  await prep(page);
  await page.goto("http://localhost:3000/"); await page.waitForTimeout(3000); await shot(page, "phone-gallery");
  await page.goto("http://localhost:3000/t/vision-same-page"); await drawn(page); await shot(page, "phone-edit");
  await ctx.close();
});

/** Records the page with CDP screencast frames (2560x1600 JPEG) plus their timestamps, for encode.swift. */
async function record(context: BrowserContext, page: Page, name: string, run: () => Promise<void>) {
  const dir = `${ROOT}/frames-${name}`;
  fs.rmSync(dir, { recursive: true, force: true });
  fs.mkdirSync(dir, { recursive: true });
  const cdp = await context.newCDPSession(page);
  const list: string[] = [];
  let n = 0;
  cdp.on("Page.screencastFrame", async (f) => {
    const file = `f${String(n++).padStart(5, "0")}.jpg`;
    fs.writeFileSync(path.join(dir, file), Buffer.from(f.data, "base64"));
    list.push(`${file} ${f.metadata.timestamp}`);
    await cdp.send("Page.screencastFrameAck", { sessionId: f.sessionId }).catch(() => {});
  });
  await cdp.send("Page.startScreencast", { format: "jpeg", quality: 92, maxWidth: 2560, maxHeight: 1600, everyNthFrame: 1 });
  await run();
  await page.waitForTimeout(400);
  await cdp.send("Page.stopScreencast");
  fs.writeFileSync(path.join(dir, "frames.txt"), list.join("\n") + "\n");
}

/** Moves the drawn cursor smoothly to an element's centre (or an offset in it) and clicks. */
async function glide(page: Page, sel: ReturnType<Page["locator"]>, opts: { click?: boolean; dx?: number; dy?: number; steps?: number } = {}) {
  await sel.scrollIntoViewIfNeeded();
  const b = (await sel.boundingBox())!;
  const x = b.x + (opts.dx ?? b.width / 2), y = b.y + (opts.dy ?? b.height / 2);
  await page.mouse.move(x, y, { steps: opts.steps ?? 28 });
  await page.waitForTimeout(220);
  if (opts.click !== false) { await page.mouse.down(); await page.waitForTimeout(70); await page.mouse.up(); }
}

test("walkthrough", async ({ page, context }) => {
  await prep(page);
  await page.addInitScript(CURSOR);
  await page.goto("/"); await page.waitForTimeout(3500);
  await page.mouse.move(900, 300);
  await record(context, page, "work", async () => {
    await page.waitForTimeout(900);
    // Find: the Vision theme, then the Same page template.
    await glide(page, page.getByRole("radio", { name: "Vision", exact: true }).first());
    await page.waitForTimeout(1300);
    const card = page.getByRole("link", { name: /^Same page,/ }).first();
    await glide(page, card);
    await drawn(page);
    await page.waitForTimeout(1400);
    // Edit: new words in the Quote field.
    const quote = page.getByRole("tabpanel").getByRole("textbox", { name: "Quote" });
    await glide(page, quote);
    await page.keyboard.press("Meta+A");
    await page.keyboard.type("Every leadership team thinks it agrees on the vision. Ask them to write it down.", { delay: 38 });
    await page.waitForTimeout(700);
    // Highlight the last words: select them, then Highlight.
    await page.keyboard.press("End");
    for (let i = 0; i < 16; i++) await page.keyboard.press("Shift+ArrowLeft");
    await page.waitForTimeout(300);
    await glide(page, page.getByRole("tabpanel").getByRole("button", { name: /^Highlight/ }).first());
    await page.waitForTimeout(1200);
    // A colour scheme.
    await glide(page, page.getByRole("radio", { name: "White" }).first());
    await page.waitForTimeout(1500);
    await glide(page, page.getByRole("radio", { name: "Navy" }).first());
    await page.waitForTimeout(1200);
    // Post it: the LinkedIn preview.
    await glide(page, page.getByRole("tab", { name: "Post it" }));
    await page.waitForTimeout(1200);
    await glide(page, page.getByRole("button", { name: /Download and post/ }).first(), { click: false });
    await page.waitForTimeout(2600);
  });
});

test("sizes", async ({ page, context }) => {
  await prep(page);
  await page.addInitScript(CURSOR);
  await page.goto("/t/book-data"); await drawn(page); await page.waitForTimeout(1500);
  await page.mouse.move(900, 400);
  await record(context, page, "demo", async () => {
    await page.waitForTimeout(800);
    for (const s of ["Green", "Bars", "Authors"]) { await glide(page, page.getByRole("radio", { name: s, exact: true }).first()); await page.waitForTimeout(1300); }
    for (const s of [/^Square/, /^Facebook cover/, /^Portrait/]) { await glide(page, page.getByRole("radio", { name: s }).first()); await page.waitForTimeout(1500); }
    await glide(page, page.getByRole("radio", { name: "Light", exact: true }).first());
    await page.waitForTimeout(1600);
  });
});
