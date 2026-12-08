// Local-only capture (not committed). Demo person, as in the case study.
import fs from "node:fs";
import path from "node:path";
import { test, type Page, type BrowserContext } from "@playwright/test";
import { seedDetails } from "../helpers/e2e";

const ROOT = "/private/tmp/claude-501/s/979069854342/scratchpad/capture";
const STILLS = `${ROOT}/stills`;
fs.mkdirSync(STILLS, { recursive: true });
const drawn = (page: Page) => page.waitForFunction(() => document.querySelector(".editor__frame")?.getAttribute("data-drawn") === "true", undefined, { timeout: 60_000 });
const CLEAN = "nextjs-portal{display:none!important}";
test.use({ permissions: ["clipboard-read", "clipboard-write"] });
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
    addEventListener("pointermove", (e: PointerEvent) => { c.style.transform = `translate(${e.clientX - 3}px,${e.clientY - 2}px)`; }, true);
    addEventListener("pointerdown", () => { ring.style.transition = "none"; ring.style.opacity = "1"; ring.style.transform = "scale(.4)"; requestAnimationFrame(() => { ring.style.transition = "opacity .45s, transform .45s"; ring.style.opacity = "0"; ring.style.transform = "scale(1.3)"; }); }, true);
  };
  if (document.readyState === "loading") addEventListener("DOMContentLoaded", make); else make();
};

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
  await sel.scrollIntoViewIfNeeded({ timeout: 15_000 });
  const b = (await sel.boundingBox())!;
  const x = b.x + (opts.dx ?? b.width / 2), y = b.y + (opts.dy ?? b.height / 2);
  await page.mouse.move(x, y, { steps: opts.steps ?? 28 });
  await page.waitForTimeout(220);
  if (opts.click !== false) { await page.mouse.down(); await page.waitForTimeout(70); await page.mouse.up(); }
}


async function prep(page: Page) {
  await seedDetails(page, { name: "Alex Morgan" });
  await page.addInitScript(() => { try { localStorage.setItem("eos-hint-edit-on-post", "1"); } catch {} });
}

async function shot(page: Page, name: string) {
  await page.addStyleTag({ content: CLEAN });
  await page.waitForTimeout(900);
  await page.screenshot({ path: `${STILLS}/${name}.png` });
}

/** Scene markers (wall-clock seconds) so the narration can be timed to the recording. */
function marker(name: string) {
  const marks: [string, number][] = [];
  return { mark: (label: string) => marks.push([label, Date.now() / 1000]), save: () => fs.writeFileSync(`${ROOT}/marks-${name}.txt`, marks.map(([l, t]) => `${t} ${l}`).join("\n") + "\n") };
}

async function slowType(page: Page, text: string, delay = 45) { await page.keyboard.type(text, { delay }); }

/* ---------- Portfolio (sorenford.com) ---------- */

test("stills", async ({ page, context }) => {
  await prep(page);
  await page.goto("/"); await page.waitForTimeout(3500); await shot(page, "gallery");
  await page.goto("/t/vision-same-page"); await drawn(page); await shot(page, "edit");
  await page.goto("/t/book-data"); await drawn(page);
  await page.getByRole("tab", { name: "Design" }).click(); await shot(page, "styles");
  await page.goto("/t/vision-same-page"); await drawn(page);
  await page.getByRole("tab", { name: "Caption" }).click(); await page.waitForTimeout(1200); await shot(page, "share");
  await page.goto("/t/ids-carousel"); await drawn(page);
  await page.getByRole("tab", { name: "Design" }).click(); await shot(page, "carousel");
  const admin = await context.newPage();
  await prep(admin);
  await admin.goto("http://localhost:3001/admin"); await admin.waitForTimeout(5000); await shot(admin, "admin-list");
  await admin.goto("http://localhost:3001/admin/t/ids-carousel"); await admin.waitForTimeout(9000);
  await admin.getByRole("treeitem", { name: "Slide 1 headline" }).click(); await admin.mouse.move(0, 0); await shot(admin, "admin-editor");
});

test("phone", async ({ browser }) => {
  const ctx = await browser.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, isMobile: true, hasTouch: true, colorScheme: "light" });
  const page = await ctx.newPage();
  await prep(page);
  await page.goto("http://localhost:3200/"); await page.waitForTimeout(3500); await shot(page, "phone-gallery");
  await page.goto("http://localhost:3200/t/vision-same-page"); await drawn(page); await shot(page, "phone-edit");
  await ctx.close();
});

/** Joins frame folders into one, each following the last with a short gap, for encode.swift. */
function join(name: string, parts: string[]) {
  const dir = `${ROOT}/frames-${name}`;
  fs.rmSync(dir, { recursive: true, force: true }); fs.mkdirSync(dir, { recursive: true });
  const out: string[] = []; let offset = 0; let n = 0; let lastT = 0;
  for (const part of parts) {
    const src = `${ROOT}/frames-${part}`;
    const lines = fs.readFileSync(`${src}/frames.txt`, "utf8").trim().split("\n").map((l) => l.split(" "));
    const first = Number(lines[0][1]);
    if (out.length) offset = lastT + 0.35 - first;
    for (const [f, t] of lines) {
      const file = `f${String(n++).padStart(5, "0")}.jpg`;
      fs.copyFileSync(`${src}/${f}`, `${dir}/${file}`);
      lastT = Number(t) + offset; out.push(`${file} ${lastT}`);
    }
  }
  fs.writeFileSync(`${dir}/frames.txt`, out.join("\n") + "\n");
}

const ADMIN = "http://localhost:3300";
const exactTab = (page: Page, name: string) => page.getByRole("tab", { name, exact: true });

/** Smooth pointer: eased moves timed by distance, a settle before each click. */
const ptr = { x: 1100, y: 420 };
async function ease(page: Page, x: number, y: number, minMs = 520) {
  const dist = Math.hypot(x - ptr.x, y - ptr.y);
  const ms = Math.min(1150, Math.max(minMs, 380 + dist * 0.95));
  const n = Math.max(12, Math.round(ms / 16));
  const sx = ptr.x, sy = ptr.y;
  for (let i = 1; i <= n; i++) {
    const t = i / n, e = t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2;
    await page.mouse.move(sx + (x - sx) * e, sy + (y - sy) * e);
    await page.waitForTimeout(16);
  }
  ptr.x = x; ptr.y = y;
}
async function tap(page: Page) { await page.waitForTimeout(260); await page.mouse.down(); await page.waitForTimeout(80); await page.mouse.up(); }
async function go(page: Page, sel: ReturnType<Page["locator"]>, opts: { click?: boolean; after?: number } = {}) {
  await sel.scrollIntoViewIfNeeded({ timeout: 15_000 });
  await page.waitForTimeout(150);
  const b = (await sel.boundingBox())!;
  await ease(page, b.x + b.width / 2, b.y + b.height / 2);
  if (opts.click !== false) await tap(page);
  await page.waitForTimeout(opts.after ?? 700);
}

/** ss-work: an admin redesigns the Traction promo in the builder (headline, a stat built from the element library, the
 * animated version, a test with a long-named sample Implementer, a new size), publishes, and the Implementer opens the
 * changed template from the gallery and makes it theirs. One server, one database. */
test("work", async ({ page, context }) => {
  test.setTimeout(500_000);
  await prep(page);
  await page.addInitScript(CURSOR);
  await page.goto("/admin/t/book-traction"); await page.waitForTimeout(10000);
  // Setting, before the take: edits apply to every style and size.
  await page.getByRole("button", { name: /^Apply edits to/ }).click(); await page.getByRole("menuitemradio", { name: /^Every version/ }).click();
  await page.waitForTimeout(800);
  await page.mouse.move(ptr.x, ptr.y);
  const canvas = () => page.getByRole("img", { name: /Traction book promo, page 1/ });
  const tool = (name: string) => page.getByRole("button", { name, exact: true });
  const mark = marker("work");
  await record(context, page, "work", async () => {
    await page.waitForTimeout(1500);
    const c = (await canvas().boundingBox())!;
    const at = (x: number, y: number) => ({ x: c.x + (x / 1080) * c.width, y: c.y + (y / 1350) * c.height });
    const dbl = async (x: number, y: number) => { const p = at(x, y); await ease(page, p.x, p.y); await page.waitForTimeout(220); await page.mouse.dblclick(p.x, p.y); await page.waitForTimeout(450); };
    const done = async () => { await page.keyboard.press("Escape"); await page.waitForTimeout(200); await page.keyboard.press("Escape"); await page.waitForTimeout(200); await page.keyboard.press("Escape"); };
    // 1. Rewrite the headline on the canvas.
    mark.mark("headline");
    await dbl(430, 330);
    await page.keyboard.press("Meta+A");
    await slowType(page, "Run on EOS. Get a grip on your business.", 60);
    await page.waitForTimeout(600); await done(); await page.waitForTimeout(1100);
    // 2. Build a stat from the element library: add, place, rewrite.
    mark.mark("stat");
    await go(page, page.getByRole("tab", { name: "Add", exact: true }), { after: 600 });
    await go(page, tool("Stat callout"), { after: 800 });
    const f = at(540, 690), t = at(310, 965);
    await ease(page, f.x, f.y); await page.waitForTimeout(250); await page.mouse.down(); await page.waitForTimeout(120);
    await ease(page, t.x, t.y, 900); await page.waitForTimeout(150); await page.mouse.up(); await page.waitForTimeout(600);
    await dbl(310, 930); await page.mouse.dblclick(ptr.x, ptr.y); await page.waitForTimeout(450);
    await page.keyboard.press("Meta+A"); await slowType(page, "2M+", 140); await page.waitForTimeout(500); await done(); await page.waitForTimeout(500);
    await dbl(310, 1045); await page.mouse.dblclick(ptr.x, ptr.y); await page.waitForTimeout(450);
    await page.keyboard.press("Meta+A"); await slowType(page, "copies sold", 70); await page.waitForTimeout(500); await done();
    await ease(page, at(1010, 760).x + 120, at(1010, 760).y); await page.waitForTimeout(1200);
    // 3. The animated version.
    mark.mark("motion");
    { const hp = at(430, 330); await ease(page, hp.x, hp.y); await tap(page); await page.waitForTimeout(400); }
    await go(page, page.getByRole("button", { name: /Preview page motion/ }), { after: 3600 });
    await go(page, page.getByRole("dialog").getByRole("button", { name: "Close" }).first(), { after: 500 });
    // 4. Test it as an Implementer with a long name.
    mark.mark("sandbox");
    await go(page, tool("Test"), { after: 1000 });
    await go(page, page.getByText("Dr. M. Vance-Kowalski"), { after: 2600 });
    await go(page, page.getByRole("button", { name: /Exit sandbox/ }), { after: 700 });
    // 5. Before and after, from version history.
    mark.mark("history");
    await go(page, tool("History"), { after: 2200 });
    await go(page, page.getByRole("dialog").getByText("Difference", { exact: true }), { after: 2400 });
    await go(page, page.getByRole("dialog").getByText("Side by side", { exact: true }), { after: 1200 });
    await page.keyboard.press("Escape"); await page.waitForTimeout(700);
    // 6. Publish.
    mark.mark("publish");
    await go(page, page.getByRole("button", { name: /^Publish/ }).first(), { after: 1300 });
    await go(page, page.getByRole("dialog").getByRole("button", { name: "Publish", exact: true }), { after: 1500 });
    // 7. The Implementer side.
    mark.mark("implementer");
    const note = page.getByRole("region", { name: /Notifications/ });
    await go(page, note.getByRole("button", { name: "Open gallery" }).or(note.getByRole("link", { name: "Open gallery" })).first(), { click: false, after: 200 });
    await page.mouse.down(); await page.waitForTimeout(80); await page.mouse.up();
    await page.goto("/"); await page.mouse.move(ptr.x, ptr.y); await page.waitForTimeout(1900);
    await go(page, page.getByRole("searchbox", { name: "Search templates" }), { after: 300 });
    await slowType(page, "traction book", 70); await page.waitForTimeout(1400);
    await go(page, page.getByRole("link", { name: /^Traction book promo/ }).first(), { after: 300 });
    await drawn(page); await page.waitForTimeout(1600);
    const sup = page.getByRole("tabpanel").getByRole("textbox", { name: /Supporting line/ });
    await go(page, sup, { after: 300 }); await page.keyboard.press("Meta+A");
    await slowType(page, "The book I hand every leadership team first.", 45); await page.waitForTimeout(1000);
    await go(page, page.getByRole("button", { name: "Download PNG" }), { after: 3200 });
  });
  mark.save();
});

/** ss-demo: a data element built into a carousel slide in the builder: a percent ring added, placed, its value and label
 * set, then the stress test across every size and scheme, and the whole carousel in the All pages view. */
test("sizes", async ({ page, context }) => {
  test.setTimeout(400_000);
  await prep(page);
  await page.addInitScript(CURSOR);
  await page.goto("/admin/t/ids-carousel"); await page.waitForTimeout(10000);
  ptr.x = 1100; ptr.y = 420; await page.mouse.move(ptr.x, ptr.y);
  const tool = (name: string) => page.getByRole("button", { name, exact: true });
  const mark = marker("demo");
  await record(context, page, "demo", async () => {
    await page.waitForTimeout(1400);
    mark.mark("page2");
    await go(page, page.getByRole("button", { name: /^Page 2/ }), { after: 1300 });
    const c = (await page.getByRole("img", { name: /IDS in 3 steps, page 2/ }).boundingBox())!;
    const at = (x: number, y: number) => ({ x: c.x + (x / 1080) * c.width, y: c.y + (y / 1350) * c.height });
    mark.mark("ring");
    await go(page, page.getByRole("tab", { name: "Add", exact: true }), { after: 500 });
    await go(page, page.getByRole("searchbox", { name: "Search elements and icons" }), { after: 250 });
    await slowType(page, "ring", 110); await page.waitForTimeout(800);
    await go(page, page.getByRole("button", { name: /^Percent ring/ }).first(), { after: 900 });
    const f = at(540, 600), t = at(790, 300);
    await ease(page, f.x, f.y); await page.waitForTimeout(250); await page.mouse.down(); await page.waitForTimeout(120);
    await ease(page, t.x, t.y, 900); await page.waitForTimeout(150); await page.mouse.up(); await page.waitForTimeout(900);
    mark.mark("value");
    await go(page, page.getByRole("tab", { name: "Layers", exact: true }), { after: 400 });
    await go(page, page.getByRole("treeitem", { name: /^Meter/ }), { after: 600 });
    const val = page.getByRole("complementary", { name: "Properties" }).getByRole("textbox", { name: "Value" });
    await go(page, val, { after: 250 });
    await page.keyboard.press("Meta+A"); await slowType(page, "33", 220); await page.waitForTimeout(250); await page.keyboard.press("Enter");
    await page.waitForTimeout(1300);
    { const p = at(790, 345); await ease(page, p.x, p.y); await page.waitForTimeout(220); await page.mouse.dblclick(p.x, p.y); await page.waitForTimeout(450); await page.mouse.dblclick(p.x, p.y); await page.waitForTimeout(450); }
    await page.keyboard.press("Meta+A"); await slowType(page, "1 of 3", 110); await page.waitForTimeout(500);
    await page.keyboard.press("Escape"); await page.waitForTimeout(200); await page.keyboard.press("Escape"); await page.waitForTimeout(200); await page.keyboard.press("Escape");
    await ease(page, at(1080, 700).x + 90, at(1080, 700).y); await page.waitForTimeout(1500);
    mark.mark("stress");
    await go(page, tool("Stress test"), { after: 3600 });
    await go(page, page.getByRole("button", { name: /All sizes/ }), { after: 3400 });
    await go(page, tool("Stress test"), { after: 900 });
    mark.mark("allpages");
    await go(page, page.getByRole("button", { name: /All pag/ }), { after: 3800 });
  });
  mark.save();
});

/* ---------- Implementer test-group walkthrough ---------- */

test("implementer", async ({ page, context }) => {
  test.setTimeout(600_000);
  await prep(page);
  await page.addInitScript(CURSOR);
  const m = marker("implementer");
  await page.goto("/"); await page.waitForTimeout(4000);
  await page.mouse.move(640, 300);
  await record(context, page, "implementer", async () => {
    const hold = (ms: number) => page.waitForTimeout(ms);
    // 1. Home
    m.mark("01 Home: Templates gallery"); await hold(5000);
    await glide(page, page.getByRole("img", { name: "EOS Social Studio" }).first(), { click: false }); await hold(800);
    await page.mouse.move(640, 120, { steps: 30 }); await hold(4000);
    m.mark("02 Filters and search");
    await glide(page, page.getByRole("button", { name: /^Featured/ })); await hold(2500);
    await glide(page, page.getByRole("button", { name: /^Traction Library/ })); await hold(2500);
    await page.keyboard.press("Escape"); await hold(400);
    await glide(page, page.getByRole("button", { name: "All 38 templates" })); await hold(1500);
    await glide(page, page.getByRole("searchbox", { name: "Search templates" }));
    await slowType(page, "vision", 110); await hold(3000);
    // 2. Editor
    m.mark("03 Open a template");
    await glide(page, page.getByRole("link", { name: /^Same page/ }).first());
    await drawn(page); await hold(5000);
    m.mark("04 Text tab: change the words");
    const quote = page.getByRole("tabpanel").getByRole("textbox", { name: "Quote" });
    await glide(page, quote);
    await page.keyboard.press("Meta+A");
    await slowType(page, "Every leadership team thinks it agrees on the vision. Ask them to write it down.", 45);
    await hold(1500);
    m.mark("05 Highlight words");
    await page.keyboard.press("End");
    for (let i = 0; i < 16; i++) await page.keyboard.press("Shift+ArrowLeft");
    await hold(1200);
    await glide(page, page.getByRole("toolbar", { name: "Quote text tools" }).getByRole("button", { name: "Highlight" }));
    await hold(2500);
    m.mark("06 Your details");
    await glide(page, page.getByRole("tabpanel").getByRole("textbox", { name: "Title" }), { click: false }); await hold(5000);
    m.mark("07 Click the words on the graphic");
    await glide(page, page.getByRole("button", { name: "Edit Name" }), { click: false }); await hold(4000);
    // Caption
    m.mark("08 Caption tab");
    await glide(page, page.getByRole("tab", { name: "Caption" })); await hold(4000);
    await glide(page, page.getByRole("radio", { name: "Version 2" })); await hold(3000);
    await glide(page, page.getByRole("radio", { name: "Version 1" })); await hold(1500);
    m.mark("09 Caption checks and see-more line");
    await glide(page, page.getByRole("tabpanel").getByRole("textbox", { name: "LinkedIn caption" }), { click: false }); await hold(5500);
    // Design
    m.mark("10 Design tab: colors and photos");
    await glide(page, page.getByRole("tab", { name: "Design" })); await hold(2500);
    await glide(page, page.getByRole("radio", { name: "White" }).first()); await hold(2500);
    await glide(page, page.getByRole("radio", { name: "Navy" }).first()); await hold(2000);
    await glide(page, page.getByRole("region", { name: "Photos and logos" }), { click: false }); await hold(4500);
    m.mark("11 Size");
    await glide(page, page.getByRole("combobox", { name: "Size" })); await hold(1200);
    await glide(page, page.getByRole("option", { name: "Square" })); await hold(2500);
    await glide(page, page.getByRole("combobox", { name: "Size" })); await hold(900);
    await glide(page, page.getByRole("option", { name: "Portrait (feed)" })); await hold(1800);
    // Download
    m.mark("12 Download PNG");
    await glide(page, page.getByRole("button", { name: "Download PNG" })); await hold(5000);
    await glide(page, page.getByRole("region", { name: /Notifications/ }).getByRole("button", { name: "Open LinkedIn" }), { click: false }); await hold(2500);
    await glide(page, page.getByRole("region", { name: /Notifications/ }).getByRole("button", { name: "Dismiss" })); await hold(1000);
    // Carousel
    m.mark("13 Carousels");
    await glide(page, page.getByRole("link", { name: "Templates" }).first()); await hold(2500);
    await page.getByRole("searchbox", { name: "Search templates" }).fill("");
    await hold(800);
    await glide(page, page.getByRole("link", { name: /^IDS in 3 steps/ }).first());
    await drawn(page); await hold(2500);
    const next = page.getByRole("button", { name: "Next page", exact: true });
    await glide(page, next); await hold(2500);
    await glide(page, next); await hold(2500);
    await page.mouse.move(700, 400, { steps: 25 }); await hold(800);
    // Text post
    m.mark("14 Text post");
    await glide(page, page.getByRole("link", { name: "Templates" }).first()); await hold(2200);
    await glide(page, page.getByRole("navigation", { name: "Studio" }).getByRole("link", { name: "Text post" })); await hold(3500);
    await glide(page, page.getByRole("button", { name: "Session room takeaway" })); await hold(4000);
    m.mark("15 First comment and see-more preview");
    await glide(page, page.getByRole("button", { name: "Insert my 90 Minute Meeting link" })); await hold(3500);
    await page.mouse.wheel(0, 500); await hold(4500);
    await page.mouse.wheel(0, -500); await hold(1000);
    await glide(page, page.getByRole("button", { name: /^Saved/ }), { click: false }); await hold(2500);
    // Write from a story
    m.mark("16 Write from a story");
    await glide(page, page.getByRole("navigation", { name: "Studio" }).getByRole("link", { name: "Write from a story" })); await hold(3000);
    await glide(page, page.getByRole("textbox", { name: "Your story" }));
    await slowType(page, "In our Quarterly today the leadership team finally said the real issue out loud. Ten minutes of IDS and they had a plan.", 30);
    await hold(3000);
    await glide(page, page.getByRole("complementary", { name: "What gets sent" }), { click: false }); await hold(5000);
    // My posts
    m.mark("17 My posts");
    await glide(page, page.getByRole("navigation", { name: "Studio" }).getByRole("link", { name: "My posts" })); await hold(6000);
    // More menu
    m.mark("18 More menu: Calendar, Covers, Inspo, Guide");
    await glide(page, page.getByRole("button", { name: "More" })); await hold(3500);
    await glide(page, page.getByRole("menuitem", { name: "Content Calendar", exact: true })); await hold(6000);
    m.mark("19 Covers");
    await glide(page, page.getByRole("button", { name: "More" })); await hold(1200);
    await glide(page, page.getByRole("menuitem", { name: "Covers", exact: true })); await hold(5500);
    m.mark("20 Inspo");
    await glide(page, page.getByRole("button", { name: "More" })); await hold(1200);
    await glide(page, page.getByRole("menuitem", { name: "Inspo", exact: true })); await hold(5500);
    // Account menu and help
    m.mark("21 Account menu: details, theme, Help");
    await glide(page, page.getByRole("button", { name: "Account, AM" })); await hold(6000);
    await page.keyboard.press("Escape"); await hold(600);
    m.mark("22 Wrap up"); await page.mouse.move(640, 400, { steps: 30 }); await hold(6000);
  });
  m.save();
});
