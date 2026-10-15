# sorenford.com handoff

Everything a person or a model needs to work on this site without breaking it.
Read the whole file before making changes. Several of the rules below exist because
they were violated once already and the result had to be reverted.

---

## 1. What this is

A single-page portfolio for Soren Ford. Websites, web apps and WordPress plugins, plus the
operations, project management and design around them, based in Salt Lake City. The site doubles as a work sample: the visuals are hand-written
WebGL with zero third-party libraries, and the page says so, so introducing a library
would make the copy a lie.

- Live at `https://sorenford.com` (apex is canonical, `www` 308s to it)
- Hosted on Vercel, project `sorenford-site`, deployed from a GitHub repo on push
- Domain registered and DNS managed at Cloudflare, records set to DNS-only
- No build step on Vercel. It serves static files exactly as committed.

---

## 2. Files

```
/
├── index.html              generated, deployed
├── src/
│   ├── soren-ford.html     SOURCE OF TRUTH, edit this
│   ├── work.html           case study page frame
│   ├── cases.py            case study words and figures
│   ├── writing/<slug>.md   the essays, one Markdown file each
│   ├── build.py            generates ../index.html, 404.html and work/*/index.html
│   └── indexnow.py         submits sitemap URLs to IndexNow after a deploy
├── .github/workflows/indexnow.yml   runs indexnow.py after each push to main
├── <32 hex chars>.txt      IndexNow key, served from the site root, never rename
├── work/<slug>/index.html  generated case study pages
├── writing/                generated essays, the Writing index and feed.xml
├── media/work/             clips (mp4) and stills (webp) for the Work section and case studies
├── fonts/                  the four typefaces, self-hosted (latin woff2 subsets)
├── PRODUCT.md              product context for design work, never deployed
├── .vercelignore           keeps src/ and this file off the live site
├── HANDOFF.md              this file, never deployed
├── vercel.json
├── robots.txt
├── sitemap.xml
├── llms.txt
├── .well-known/security.txt
├── Soren_Ford_Resume.pdf
├── og.png
└── favicon.ico, icon-192.png, icon-512.png, apple-touch-icon.png
```

`src/` is committed on purpose. The source has to live with the code or the next person
has no way to make a change safely. It is not deployed: `.vercelignore` lists `src`,
`HANDOFF.md` and itself, so Vercel skips them on every deploy and `/src/soren-ford.html` and
`/HANDOFF.md` return 404 on the live site. Keep the GitHub repo private, since the repo is
the one place the readable source and this handoff are still visible.

| File | Purpose |
|---|---|
| `index.html` | The entire site. HTML, CSS, JS and both GLSL shaders inline. Generated. |
| `404.html` | Not-found page. Generated from `src/404.html`. |
| `src/soren-ford.html` | The source. Every edit starts here. |
| `src/build.py` | Wraps the source into `index.html`. |
| `.vercelignore` | Files kept in the repo but never deployed: `src`, `HANDOFF.md`, itself. |
| `vercel.json` | Response headers. Noindex on the resume PDF and on the `.vercel.app` host. |
| `robots.txt` | Allows everything except the resume PDF. Points at the sitemap. |
| `sitemap.xml` | The apex, `/work/` and the three case studies, each with a `lastmod`. Bump the dates when content changes. |
| `src/work.html`, `src/cases.py` | The case study frame and its content. `build.py` copies the colour worlds, palettes and aurora shader in from the home source, so the pages never drift from it. |
| `work/index.html`, `work/*/index.html` | Generated: the Work index at `/work/` and the case studies at `/work/eventide/`, `/work/content-insights/`, `/work/strata/`. Never edit. |
| `fonts/` | Bricolage Grotesque (variable, with the optical-size axis), Instrument Sans 400/500/600, Instrument Serif regular and italic, DM Mono 400/500. Latin subsets from Fontsource, the same files Google Fonts served, SIL OFL licences alongside. `build.py` writes the `@font-face` rules and two preloads into every page's head from its `FONTS` list; `vercel.json` caches them for a year. `LICENSE.md` in the folder has the OFL notices. |
| `media/work/` | The three project clips (`*-work.mp4` + poster `.webp`), the Eventide walkthrough and the case study stills. |
| `llms.txt` | Plain-text summary for AI crawlers. |
| `.well-known/security.txt` | RFC 9116 contact for security reports. `Expires` is 2027-10-10; bump it yearly or Cloudflare flags it again. |
| `Soren_Ford_Resume.pdf` | Linked from the contact block. Blocked from indexing. |
| `og.png` | Social share image, 1200x630. Rendered from the site's own aurora shader, particle type and fonts. The meta tags point at `og.png?v=2`; bump the number when the image changes so LinkedIn and others refetch it. |
| `favicon.ico`, `icon-192.png`, `icon-512.png`, `apple-touch-icon.png` | Icons. |

The page makes no external requests on load. Fonts are served from `/fonts`; the only third-party calls are the form submit and Vercel Analytics.

---

## 3. How the page is built

```
src/soren-ford.html   →   src/build.py   →   index.html
(source of truth)         (wrapper)          (deployed)
```

To rebuild, from the repo root:

```bash
python3 src/build.py          # writes index.html
```

`build.py` resolves its own paths, so it works from any working directory. Pass an
output path as the first argument if you want it written somewhere else.

`src/soren-ford.html` is the body: `<title>`, a one-line script, a Google Fonts link, the
`<style>` block, then the markup and the main `<script>`. It has no doctype, no
`<head>`, no `<body>`. That is deliberate, because it is also published directly as
a Claude artifact for preview, and the artifact host supplies the page skeleton.

`build.py` wraps it into a real document and injects everything that only matters in
production: the long `<title>`, meta description, canonical, Open Graph and Twitter
tags, `rel=me` links, the JSON-LD block, favicon links, and the two Vercel Analytics script
tags before `</body>`. It also swaps the source's Google Fonts link for the self-hosted
`@font-face` block and preloads (`FONT_HEAD`), which `src/work.html` and `src/404.html`
receive through a `<!--FONTS-->` placeholder. The Google link stays in the source only so
the artifact preview renders in the right faces.

**Edit `src/soren-ford.html`, then run `src/build.py`. Never edit `index.html` by hand.**
It is generated output and your changes will be overwritten on the next build. If you
find yourself editing `index.html`, stop and check whether `src/` is present first.

Anything that belongs in the `<head>` (meta tags, structured data, analytics, icons)
lives in `build.py`, not in the source file. That includes `dateModified`.

`build.py` also packs the output. CSS loses comments and whitespace. JS loses block
comments, indentation and blank lines but keeps its line breaks, so automatic semicolon
insertion behaves exactly as in the source. HTML loses indentation, blank lines and
comments but keeps line breaks, so spacing between inline elements is unchanged. It is a
deterrent to casual copying, not protection: anything a browser runs can be read. The
minifier assumes three things about the source, and breaks if they stop being true: no
`//` line comments (use `/* */`), no template literals (backticks), and no `/*` inside a
string. The source currently has none of the three. After a build, run `node --check` on
each inline script if you have changed JS.

The footer carries a copyright line (`&copy; 2026 Soren Ford. Salt Lake City, Utah.`). Update the year
when the content changes in a new year. Its selector is `.contact p.foot`: a plain `.foot` loses to
`.contact p` and the footer rendered at body size for a while without anyone noticing.

---

## 4. Deploying

Soren does this through the GitHub web UI, not the command line.

1. Upload the changed files to the repo root, replacing existing ones.
2. Commit to the default branch.
3. Vercel builds and deploys automatically, usually under a minute.

If content changed, also bump `<lastmod>` in `sitemap.xml` and `dateModified` in the
JSON-LD inside `build.py`. `dateModified` must be full ISO 8601 with a timezone offset
(`2026-09-20T10:00:00-06:00`). A bare date fails Google's Profile Page validation.
The JSON-LD is a `@graph` of `WebSite` and `ProfilePage`, with the `Person` embedded
inline as the page's `mainEntity`. Keep it inline: validators (Google's Rich Results
Test, Semrush) do not follow `@id` references inside a graph, so a `mainEntity` that only
points at `#person` reads as a Person with no name and fails as a critical error.
The four `/work/` pages get their own JSON-LD from `case_ld()` in `build.py`, filled from
`cases.py`: a `WebPage`, the work item (`CreativeWork` by default, or whatever a case's
`schema=` says; Strata is `SoftwareApplication`), and a `BreadcrumbList`. The author is a
short inline `Person` with the same `@id` as the homepage one. The work index gets a
`CollectionPage` listing the three. Nothing to maintain by hand; it rebuilds with the pages.

4. The IndexNow workflow runs on its own after the push: it waits for Vercel to serve the
   key file, then submits every URL in `sitemap.xml` to `api.indexnow.org`, which feeds
   Bing, DuckDuckGo, Yandex and the others. Check the Actions tab if a page is slow to
   update in Bing; a `200` or `202` in the log means it was accepted. To resubmit by
   hand, open the workflow in the Actions tab and use "Run workflow".

---

## 5. The design system

The whole visual language is CSS custom properties on `:root`, overridden by
`html[data-theme]`. There are three complete worlds and the page can switch between
them at runtime. Expressive is the default and is expressed on `:root` with no attribute.

### Token groups

**Colour.** `--night`, `--night-2`, `--text`, `--soft`, `--faint`, `--glow`,
`--on-glow`, `--sky`, `--violet`, `--scrim`, `--wash-a`, `--wash-b`.
`--glow` is the single accent. `--on-glow` is the text colour that sits on it.

**Type.** `--display`, `--body`, `--mono`, `--h-weight`, `--h-track`, `--h-scale`,
`--h-lead`, `--measure`, `--lead`.

**Form and rhythm.** `--radius` (panels), `--pill` (buttons), `--space` (a multiplier
on stack gaps), `--gutter`, `--base` (baseline grid used by the specimen overlay).

**Specimen ladder.** `--s1` through `--s5`, plus `--sw`, `--st`, `--sl`. These drive
the five-step type ladder in the Design section only.

### The three worlds

| | Expressive (default) | Editorial | Engineered |
|---|---|---|---|
| Ground | Midnight navy to indigo | Aubergine lifting to indigo | Warm black cooling to petrol |
| Light | Green, cyan, violet | Apricot, rose, periwinkle | Amber, vermilion, teal |
| Display face | Bricolage Grotesque | Instrument Serif | DM Mono |
| Body face | Instrument Sans | Instrument Sans | DM Mono |
| Heading scale | 1 | 1.1 | 0.62 |
| Measure | 46ch | 40ch | 58ch |
| Leading | 1.55 | 1.72 | 1.5 |
| Button radius | 999px | 5px | 3px |

Engineered's heading scale looks aggressive at 0.62. It is correct. DM Mono is a much
wider face, so matching optical size means a much smaller point size. If you raise it,
check the contact headline and the hero at 1280px wide before you ship.

Each world is a full scheme: a ground with its own gradient, three lights spread across the
wheel, and its own balance of curtain to horizon glow (the last two numbers in each `PALETTE`
row). An earlier version gave Editorial and Engineered one hue at three strengths, and they
read as a colour filter over Expressive. If you add or retune a world, give it a warm and a cool
light and check it beside Expressive. `--glow` stays the single UI accent in every world.
In `PALETTE` the lights are ordered so neighbours mix cleanly in the particles, which blend
first to second and second to third only.

### How switching works

The three controls live in the Design section (`#dirs`). Clicking one does four things:

1. Sets `data-dir` on `#design`, which triggers the section's blur-and-settle animation.
2. Sets `data-theme` on `<html>`, which swaps every token above.
3. Sets `state.theme`, which the render loop reads to cross-fade the shader colours.
4. Adds `.retype` to `<html>` for 500ms, giving the page a blur-and-settle of its own,
   because a typeface cannot tween the way a colour can.

Colour tokens are registered with `@property` so they interpolate. There is a
`transition` on `html` covering them at 0.7s. Without `@property` a custom property is
just a string and will not animate, so do not remove those declarations.

The switch is surfaced in three places, because it is the most impressive thing on the page
and the easiest to miss: the Design section (`#dirs`, with a single
underline sweep the first time it scrolls into view), the hero call to action row (`.looks`),
and the mobile menu (`.menu-looks`). All of them are drawn like `#dirs`: each name in its own
face, an underline on the active one. Every control is a `button[data-dir]`, and one delegated
click handler calls `setLook()`, which keeps every `aria-pressed` in step. To add another
control, add a `button[data-dir]` and nothing else.

Two placements were tried and rejected. Swatch circles in the nav read as clutter. A chip group
in the bottom right of the hero gave the hero three alignments (left copy, centred lights,
right switch). The hero keeps one left edge. The "Move through the lights" hint is parked with
`display:none` because the row cannot hold three things.

There is exactly one copy of this system. The Design section used to keep a duplicate
set of `--dir-*` tokens and it was a maintenance trap. Do not reintroduce one.

---

### Which side each section sits on

Hero left, Design right, Build left, Projects centre, Operate left, Product right, AI left,
Working together right, Contact left. (AI moved from centre to left so its lights sit beside the
make-a-shape demo; Working together flipped right to keep the alternation.) The hero and Design used to both sit left with lights
upper right, which made the first two screens the same composition. If you add or reorder a
section, keep neighbours on different sides. A section cannot be split across both sides,
because the lights are fixed in the window while copy scrolls, so they must own one side each.

Design holds its copy and its specimen in the right column. Rows two and three of the ladder
are set at 84% and 86% of their tokens so the longest line fits half of a 1280px window in all
three faces, and under 1100px the ladder is allowed to wrap. The type note (`#dir-note`) is
the specimen's caption, not a paragraph in the copy. The "Try one" label was removed because
the hero already introduces the switch one screen earlier.

### Small details that are easy to undo by accident

- **Reading sizes.** Section body text is `clamp(1.06rem, 1.32vw, 1.25rem)`, about 19px
  at 1440. Proof text is about 17px. Mono labels (proof tags, the look label, toy labels)
  are 13.5px. `--soft` was lifted one step in all three worlds for contrast. Do not drop
  these back: at 17px in the old grey, paragraphs read as captions next to the headlines.
- **Toolbar colour.** `setLook()` also writes `<meta name="theme-color">` from
  `THEME_BAR`, so Safari's toolbar follows the look. Keep `THEME_BAR` in step with each
  world's `--night`.
- **Tap polish.** `-webkit-tap-highlight-color: transparent` on `html` and
  `touch-action: manipulation` on controls. Every control has its own `:active` state, so
  nothing is lost.
- **Skip link.** `.skip` is the first thing in `.page`, hidden above the window until it
  gets keyboard focus. It targets `main`, which has `tabindex="-1"` so focus actually moves.
- **Smallest phones.** Under 381px the look switch tightens its padding and type, because
  "Expressive" is the longest of the three names. Under 821px the track spans the column and
  the three options share it, so it can never run past the gutter.

### Motion added for the "wow"

- **Look-switch burst.** `setLook(d, from)` records the pressed control's centre in
  `state.burstAt/X/Y`. The render loop turns that into `burst`, a 140ms throw and a
  settle of about a second, and the particle shader throws every particle outward from
  that point with a little swirl and depth (`uBurst`, `uBurstO`). The aurora brightens
  with it and the existing ripple fires from the same point. The palette crossfade runs
  underneath, so the particles land in the new colours. Off under reduced motion. Any
  new control that switches the look should pass itself as `from`.
- **Desktop headline arrivals.** On desktop only, each `.skill h2` and the contact `h2`
  is split into word spans (`.hw`) inside an `aria-hidden` wrapper, with one clean
  `.sr` copy for screen readers. When the heading scrolls in, words are grouped into
  lines by `offsetTop` at that moment and rise line by line; the rest of the section
  (`.dv`) follows once the headline is mostly up. Phones keep their own `.rv` arrivals.
  Nothing is hidden without JS or under reduced motion. Headings must stay plain text
  (no nested markup) because the splitter rebuilds them from `textContent`.

### The launch-date demo (Projects)

It replaced the fast, cheap, good picker. The rule for its copy: every date gets a yes and a
plan, never a refusal and never a list of things that were cut. Deferred work is scheduled in
a "Phase two" lane after launch, not removed.

`plan(T)` holds six phases with dependencies. A dependency is either "fs" (waits for the
finish) or a number (starts that many weeks after the other starts, i.e. overlapped work).
As the date comes in the plan moves, in order: build overlaps design (6 weeks), content and
build slim down with animations and the blog moved to phase two, and integrations overlap
too (5 weeks). Under 5 weeks the full plan stays at 5 and a separate landing page launches
first, drawn as its own row with a second marker. A forward and backward pass finds the
critical path, drawn in `--glow`, and the dependency lines between critical phases carry
an animated dash (off under reduced motion). The launch marker drags directly on the chart;
the range input stays for keyboard and screen reader users and is the single source of
truth. Durations are relative weeks for illustration, not a quote, so they are exempt from
the "never invent numbers" rule; keep them relative and never attach a price or a client.
The copy for each state lives at the end of `draw()`.

### Added for the "cool" pass

- **AI demo (draw).** Visitors draw on a pad and the AI section's particles rebuild the
  drawing as a 3D solid. It replaced a registration-check table (read as one more
  panel-and-button) and then a type-a-word mode (letters made of particles, turning in 3D,
  were hard to read). The section is about building tools, not about AI: the headline is "If the team does it
  twice, I build the tool.", the nav calls it Automation, and coding agents get one plain
  mention. Earlier versions led with AI and read as if AI did the work. The demo is framed
  as a small hand-built tool, and the copy says outright "No AI in this one, just code" so nobody mistakes it for an AI claim.
  The UI lives before the WebGL code and calls `state.buildShape(kind, src, again)`, which the WebGL
  code installs; without WebGL the demo says so. It builds 900ms after the last stroke (a small ring
  fills in the pad's corner while it waits), so a drawing can have several strokes. Strokes stay until
  Clear, and any line added later rebuilds from all of them: `again` is true then, so there is no
  second full turn and only a light burst (`state.burstK` .35) while it reshapes in place. The first
  build of a drawing bursts from the pad toward the lights on desktop. Undo (button, or Cmd/Ctrl+Z
  while the demo is on screen) takes back the last line and rebuilds; undoing the last line puts the
  stars back. Undo and Clear only show once something is drawn. The pad has a faint dot grid and the
  ink is smoothed through midpoints; the builder always reads the raw points.
  Hidden test aid: Option/Alt-click Clear copies the raw strokes as JSON instead of clearing, so a
  drawing that reads wrong can be pasted back and reproduced.
  Flat drawings: `closedPaths()` chains strokes whose ends meet (within 9% of the drawing's size,
  nearest ends first) and marks a chain closed when it comes back to its start (14%). So half a heart
  now and the other half ten seconds later is one filled heart. Closed outlines fill with even-odd,
  so one drawn inside another is a hole (eyes in a face); lines lying on a filled face are carved
  into it rather than lost. Then `extrude()` puts particles on the front and back faces and along
  the edges through the depth. If a drawing only closes up once joined, it gets a second pass
  through `liftSketch()` (two halves of a circle become a ball).
- **Drawn solids.** Before extruding, `liftSketch()` checks whether the drawing is a solid drawn
  the way people draw them on paper, and if so gives it depth. Rule: every particle keeps exactly the
  left-right and up-down position it was drawn at; only how far back it sits is worked out. From
  the front it is the visitor's drawing, line for line. An earlier version rebuilt boxes from edge
  lengths and spun them a full turn, and it read as a shape forced on the visitor.
  Boxes: edges fall into three families of parallel lines; the receding family moves points back by
  its drawn length (up the page is further away), every other edge keeps one depth. Pyramids: three
  or more lines run downhill from one point near the top; base points higher on the page sit
  further back, the tip sits at the base's average depth. Balls: a single closed oval; the surface
  follows the drawn outline. Cans and cones: rims (closed ovals or open arcs) plus upright side
  lines; rims keep their drawn ovals with the top of each oval at the back, and the body is filled
  as a round surface through the drawn sides. Anything else returns null and is extruded as before.
  Ovals are detected by how closely every point fits the ellipse of the stroke's bounding box
  (mean deviation under 0.1; a square scores about 0.14). A new drawing makes one full turn over 2.4 seconds
  (`state.spinAt`, eased so it ends exactly on the sway), then sways about +/-30 degrees facing front.
  No spin under reduced motion. The demo label does not suggest shapes to draw.
  Depth is worked out as distance back from the page and flipped in `finish()`, because the shader
  counts +z toward the viewer (`pz=3/(3-z)`). Lines further back get up to half as many particles.
  Curves: an open stroke is an arc if its straight runs bow away from their chords (mean sag over
  1.8% of its length); polylines stay under about 1.6%. A curve drawn too flat to pass still counts
  when it runs between the feet of two side lines (a rim) or across a ball's outline (a band).
  Cans and cones also need straight side lines (a run of a curvy stroke that happens to be upright
  does not count: each side line must bow less than 2.5% of its length) and at least one flat rim
  (oval under 0.8 as tall as wide, or an arc) running from the end of one side line to the end of
  another. Without this, a heart drawn in two halves was read as a cone.
  Line directions group on doubled angles, and each of a box's three families needs at least two
  lines (so a house is not a box). Receding edges move back 1.8 times their drawn length.
  Stress set (scratch, not shipped): 44 kinds of sketch (including flat ones that must stay flat: hearts, sun, tree, fish, ice cream, lollipop, flower, letters, arrow, envelope, bolt, crown, window, and a real two-stroke heart from the live site) x 40 random versions with wobble, overshoot,
  gaps, shuffled order and reversed strokes, including perspective boxes, hidden-edge boxes and split
  hearts. All 44 read as intended.
- **Paper plane send-off.** Clicking the email while the contact section is
  on screen sets `state.flyAt`. The shader (`uFly`, `uFlyA`) throws the plane up and right
  with a trailing stagger, then a new sheet folds itself into a plane at home (about 3.1
  seconds in all; see "Paper plane send-off (rebuilt)" below). Off under reduced motion;
  rate-limited so repeated clicks don't stack.
- **404 page.** Source is `src/404.html`. `build.py` injects the site's own `BG_FS` aurora
  shader and writes a minified `404.html` to the root, which Vercel serves for unknown
  paths automatically. The "404" is a few thousand particles in a 2D canvas that spring
  into place and scatter from the cursor. It is `noindex`.
- **Console note.** A short styled hello in the dev tools console pointing at the X-ray
  button and the email. Keep the particle count in it honest ("up to 30,000").

### How many demos

Three sections have demos: Projects (launch date), Operate (break production) and AI (draw).
The look switch in the hero and Design section is the fourth interactive piece. There used to
be six panel demos, and by the fifth they read as a template, so the X-ray became a plain button
under the Build proof (`.xray-row`, no panel or "Try it" tag) and the Product tagline field was cut. Before adding a demo, cut one or
make sure it looks nothing like a panel with a button.

### Making the demos discoverable

Visitors missed that the page is interactive, so three cues were added. Keep them quiet;
arrows, "click me" badges and tooltips were considered and rejected as tutorial clutter.

- **"Try it" tag.** Every `.toy` starts with `<span class="try">Try it</span>` in the accent
  colour. It is set exactly like the "Recent work" label (13.5px mono, sentence case): it used to be 12px
  uppercase tracked, and the two labels stacked 40px apart read as two different systems. Any new demo gets the same tag, so the pattern stays learnable. The existing
  toy labels stay underneath as the joke.
- **One pulse.** The first time a demo is 90% in view and untouched, its first button or
  input gets `.nudge` (a ring in `--glow`, two beats, about 2 seconds). Never repeats, and
  skipped if the visitor has already pressed or focused anything in it. Off under reduced
  motion.
- **Lights hint.** `.lights-hint` is a fixed pill that appears once, 7 seconds after load on
  desktop (6 on touch), only if nobody has moved a mouse or tapped yet, and only while the
  hero is on screen. It leaves on first interaction, after 6.5 seconds, or when the hero
  scrolls away. Bottom centre on desktop; on phones it sits over the lights just under the
  nav, clear of the copy and the look switch. It replaced the old inline hint in the hero
  row, which was removed for clutter.

### The nav

When `#contact` is on screen the "Say hello" button points at where the visitor already is, so the section observer
adds `.at-end` to the nav and the button drops to 45% opacity. It stays clickable.


The nav is one flat layer or nothing. At the top of the page it has no background, so the
lights run to the edge of the window. Once the page moves, `.nav.stuck::before` fades in a
single pane: one tint, one blur, one hairline. It used to be a three-stop gradient under a
three-stop mask under a blur, and those stacked fades showed up as visible bands, plus a seam
along the top edge where the blur sampled past the window. Do not bring back a gradient or a
mask. The pane starts 200px above the window so the blur edge and rubber-band overscroll can
never show a seam.

State comes from two IntersectionObservers, not a scroll listener: `#nav-sentinel` at the top
of `.page` toggles `.stuck`, and the sections set `aria-current` on their nav link, which draws
the same underline the look switch uses. `.nav.sheet` hides the pane while the mobile menu is
open. On phones "Say hello" and "Menu" are the same size on purpose: 40px tall, same padding,
same type size.

## 6. The WebGL layer

A single fixed full-viewport `<canvas id="sky">` behind everything, `z-index: 0`.
Page content sits in `.page` at `z-index: 1`. WebGL2, `alpha: false`.

Two programs:

**Background.** A fullscreen triangle. Value-noise FBM drives three aurora curtains
plus a star field. Colours come from `uBg0`, `uBg1`, `uC1`, `uC2`, `uC3`.

**Particles.** 30,000 points (11,000 under 821px), additive blending
(`gl.blendFunc(gl.ONE, gl.ONE)`). Each particle morphs between two target shapes as
you scroll. Colours come from `uC1`, `uC2`, `uC3`.

### Shapes

`makers[]` builds nine `Float32Array` position buffers. Indices 0, 1, 2, 5, 6, 7 and 8
are drawn on a 2D canvas and sampled into points by `sample2D()`. Indices 3 and 4 are
generated directly in 3D and are flagged in `is3D[]` so they rotate on their own axis.

Section to shape mapping:

| Section | `data-shape` | Shape |
|---|---|---|
| hero | 0 | "Hi, I'm Soren." in type |
| design | 1 | circle, square, triangle |
| build | 2 | `</>` |
| projects | 7 | stacked bars |
| operate | 3 | orbit rings |
| product | 4 | wireframe cube |
| ai (nav: Automation) | 5 | three tiles, the third one outlined, or the visitor's drawing |
| how | 8 | three tracks converging into one |
| contact | 6 | paper plane |

Shapes 0 and 2 are rebuilt once webfonts load, because they sample real glyphs. Shape 0 (the greeting)
is also resampled on every look switch in that look's display face (`GREET` in the WebGL code: Bricolage 800,
Instrument Serif 400, DM Mono 500), so the lights restyle with the page. `setLook()` calls `state.regreet(d)`,
which waits for the face to load and then rebuilds; the burst already running covers the swap.

Shape 5 used to be three four-point stars. That glyph has become the universal "AI feature" icon, under a
headline whose copy says "No AI in this one", so it was replaced with three tiles: two solid, the third an
outline with three bars inside (the template that makes the next one). Do not bring the sparkle back.

### Placement

`place(sec)` returns `{x, y, s}` in clip space for each section. The frame loop finds
which two sections the viewport centre sits between, lerps between their placements,
and crossfades the particle targets.

Each section's anchor (`mids[]`) is its top plus half a screen, or its middle if it is
shorter than a screen. That is the scroll position the nav lands on, so the lights have
finished moving by the time you arrive. Anchoring a section taller than a screen at its
true middle left the hand-off unfinished on arrival; Design showed its shapes still
crossing the headline.

Placement is not symmetric. Left-hand copy ends well short of the centre line, but
right-hand copy starts just past it, so right-hand sections put their lights further out
(`x: -0.53 * aspect`) and smaller (Design 0.44, Product 0.47, against 0.55 on the left).
At the symmetric placement the Design shapes and the Product cube both ran under the copy.
`#projects` has its own placement, centred in the top third above its headline.

Centred sections' lights ride with the page. Everywhere else the lights hold still in the
window while copy scrolls past on the other side, but a centred section has no other
side: held still, its copy scrolled straight up into the shape. So for `data-side="center"`
the frame loop adds `offRide`, the section's scroll distance from its anchor, to the
shape's height. It is added after the easing, not through it, because eased it lagged
the scroll and the gap between shape and headline closed while scrolling down.

Centred sections (Projects, AI) start their copy 30vh down, not 50vh. At 50vh a visitor
arriving from the nav saw mostly empty sky with the paragraph below the fold.

When checking placement in headless Chromium, remember software GL runs this page at
3 to 5 frames a second, so the eased placement needs 8 to 10 seconds to settle. A
screenshot taken sooner shows lights mid-move and looks like an overlap bug.

### Small screens (under 821px)

Phones do not use `place()`. They use a different model, because a shape pinned in the
viewport ends up behind the copy as soon as the page scrolls.

- **Stages.** Every section opens with an empty band, `--stage` in the mobile CSS layer.
  `measureStages()` reads the band from the DOM (nav bottom to the top of the first piece
  of copy) and fits the shape to it using `ext[]`, the measured reach of each shape. The
  shape is anchored to the page, so it scrolls with its section and never crosses copy.
  If you change the mobile padding, nothing in the JS needs to change.
- **Loose field.** `uLoose` is 0 while a stage is on screen and eases to 1 as it leaves.
  At 1 the particles let go into a dim parallax field that drifts with scroll (`uDrift`),
  then gather into the next shape as the next stage arrives. `uLoose` is always 0 on
  desktop, so that shader path is a no-op there.
- **Quiet while reading.** When a shape lets go, only a fifth of the particles stay lit and
  the curtains drop to about 60% (`uGain`). A full-strength field behind body copy read as
  static. The sky lifts again as the next stage arrives.
- **Design section order.** On a phone `.skill-body` is `display:contents` and the section is
  ordered headline, switch, specimen, note, then the reading copy, so the control sits next
  to the thing it changes. `measureStages()` looks for the `h1` or `h2`, not `.skill-body`,
  because a `display:contents` element has no box.
- **Fewer boxes.** Toy panels lose their border and fill on a phone and sit under a hairline.
- **Eased scroll, never raw.** A phone scrolls on the compositor, often at 120Hz, while
  the render loop sees whole-pixel `scrollY` values at 60Hz or less. Locking the shape to
  those samples made it twitch against the text, worst at slow speeds where every step is a
  single pixel. The loop follows `sSm`, an eased copy of `scrollY`, for the anchor, the
  drift and the aurora. The lights float a touch behind the page and never step. Do not
  "fix" the small lag by reading `scrollY` directly.
- **Hand-off only while loose.** `cur` is the shape on screen and `act` is the one the
  scroll position wants. `cur` only changes once `loose` is above 0.93, so a fast flick
  dissolves one shape before the next gathers instead of popping between them.
- **Half-resolution aurora.** Under 821px the curtains render into a half-size framebuffer
  (`uPass` 1) and a full-size pass adds stars and grain on top (`uPass` 2). Desktop still
  draws in one pass (`uPass` 0). The curtains are soft, so it looks the same for a quarter
  of the cost.
- **Nothing per frame that touches layout.** `scrollHeight` and the `data-shape` ids are
  cached in `resize()`. Backdrop blurs on panels are off on phones, because a blur over a
  canvas that repaints every frame is re-blurred every frame.
- **Scroll speed is the input.** `vel` spins the shape, leans it, and smears particles
  along the direction of travel (`uVel`). 2D shapes spring back so type stays readable.
- **Touch is not a cursor.** `pointermove` ignores `pointerType === "touch"`. A tap
  (under 12px of travel, under 400ms, no scroll) fires the ripple and a short push at the
  tap point through `uTouch`, which then decays to zero. Do not route touch moves back into
  `mouse`: a scroll drag cuts a dent through the shape and the dent stays parked where the
  finger lifted, because touch never fires `pointerleave`. That was the original bug.
- **Stable canvas.** The canvas is `100lvh` and `H` is read from the canvas, not from
  `innerHeight`, so the URL bar sliding away does not rescale the lights. Section heights
  use `svh` and `lvh` for the same reason. Do not reintroduce `vh` or `dvh` on mobile.
- **Budget.** 16,000 particles on stronger phones, 11,000 otherwise. If frames run long
  after the intro, `dprCap` steps down. The loop stops while the tab is hidden.
- A `ResizeObserver` on `.page` re-measures after a theme switch, since a new typeface
  moves every section. This runs on desktop too and fixed stale `mids` there.

The mobile menu (`#menu`, `#menu-btn`) and the arriving-copy classes (`.rv`, `.in`) are
set up before the WebGL early return, so both work with no canvas. With no WebGL the page
gets `html.nogl`, which closes the stages up. `.rv` is only ever added by JS, only under
821px, and never under reduced motion.

**If copy becomes unreadable because the lights are behind it, move the lights.**
Change `place()`. See the list of things that do not work in section 8.

---

## 7. Content rules

**Voice.** Plain, concrete, slightly wry. Short sentences are fine. No marketing
language, no superlatives, no "passionate about."

**No em dashes anywhere.** Rewrite the sentence instead of substituting another dash.
This is a hard rule and it is the fastest way to make the copy read as machine-written.

**Typeset apostrophes.** Contractions in visible copy use ’, not a straight '. That
includes the toy messages in the script. Code keeps straight quotes.

**Heading structure is deliberately varied.** The page previously had six headings that
were all the same shape (a setup followed by a reversal) and it read as one joke told
six times. The current set spreads across a fragment, a question, an imperative, two
turns and three flat declaratives, with lengths from two words to seventeen. If you
rewrite a heading, check what grammatical job the others are doing and pick a different
one. These two are pinned and must not change:

> "I build it by hand, and I build it to be handed over."
> "Things break at 4:52 on a Friday. I plan for that."

**Say each thing once.** "Websites, web apps and WordPress plugins" lives in the hero paragraph and nowhere
else; the hand-over idea lives in the Build headline and the "A build" line. A phrase that appears in
four sections reads as a template filling slots.

**Never invent numbers.** Every figure on the site is real and Soren can defend it in
an interview. For provenance:

- 2,000 seats at roughly $2,500 each is the conference registration system he built
  and designed. The event was run by a full conference team. He owned the site and
  registration, not the revenue, and the copy must keep that distinction.
- Six figures of recurring cost removed came from a platform usage audit.
- About 83% is the drop in tickets that had to be escalated outside customer support.
- Nearly a thousand microsites is roughly 970 live. Do not round it up to "over a
  thousand" on the page, even though more than a thousand have existed.

**The proof blocks.** Each section ends with a `.proof` block: a small mono label
reading "Recent work" above the outcome sentence, with an accent rule down the left (a short centred
rule above the label in centred sections, so Projects does not read as a pull quote). Every proof
names a concrete thing; a principle is not a proof.
The label exists because without it people could not tell what the block was and read
it as a pull quote. Do not remove the label.

---

## 8. Things that do not work

Each of these was tried and reverted. Do not repeat them.

**Dark scrims behind text.** Radial or linear gradients placed behind copy to raise
contrast over the aurora. They read as grey blobs floating on the page and looked
significantly worse than the problem they solved. The site is made of light. Do not put
shadows on it.

**Fading particles out behind text in the shader.** Passing the live text rectangle as
a uniform and dropping particle alpha inside it. Technically elegant, visually a hole
cut out of the sky. Rejected.

**Anything that erases or covers the lights.** The pattern behind both failures above.
If copy and lights collide, the fixes that are acceptable are: move the lights, move the
copy, or raise the text's own contrast and weight. Nothing else.

**Under-specified small text.** Labels and numbers set in `--faint` at 11 to 12px
disappear over a bright curtain. If an element is information someone is meant to read,
give it contrast that matches that job. `--soft` at 12.5px with medium weight works.

**Text pinned to the right edge of a section.** The particle shape sweeps the full width
during section transitions, so no placement can protect that zone. The specimen's size
values were moved to a left rail for exactly this reason, which also happens to be where
a real type specimen puts them.

**Editing `index.html` directly.** Covered above, repeating it because it is the single
easiest way to silently lose work. The source now ships in `src/`; earlier handoffs of
this project shipped only the built output, which made the instruction impossible to
follow. If `src/` is ever missing again, that is the bug.

---

## 9. Verifying changes

There is no test suite. The site is verified visually, and it must be, because most of
the failure modes are things you can only see.

Rendering happens in headless Chromium with software GL:

```bash
chromium --use-gl=angle --use-angle=swiftshader --enable-unsafe-swiftshader
```

Under Playwright, screenshots of this page are slow. Use `device_scale_factor=1`, give
`page.screenshot()` a timeout of 120 seconds, and wait 1.5 to 3.5 seconds after
navigating so the intro animation settles and the shapes have built.

What to check on any visual change:

1. All three colour worlds, not just the one you edited.
2. 1280x800, 1440x900 and 1920x1080 at minimum. The hero and the Design section are the
   two that break first.
3. Mobile at 390x844, 360x740 and 320x568, and assert `document.documentElement.scrollWidth <= innerWidth`.
   `html` has `overflow-x: clip`, which hides overflow from that assertion, so also check that no
   element's right edge passes `innerWidth`.
   Mono and the serif are both much wider than the default face and will overflow if
   a `max-width` was missed.
4. Scroll through the Design section at several offsets, not just at rest. The
   transitions are where the lights land on the copy.
5. `prefers-reduced-motion`. Every animation on the page has a reduced-motion branch
   and new ones need theirs.

The page must also work without WebGL. If context creation fails the canvas is hidden
and the site degrades to a static dark page, which is why all the copy lives in real
HTML rather than being drawn.

---

## 10. Open items

- **Case studies (2026-10-11, draft PR).** Not yet confirmed by Soren: who the main reader is
  (written for hiring managers and clients equally), whether Strata Site Audit may be public
  before it launches (its page is built but should be held until Soren says yes), and the
  Content Insights framing ("a product I built", never tied to the day job). Never add EOS
  work (EOS Content Insights, Wally, Organizational Checkup). The repos are private, so case
  studies link to live demos only.

- **No photo of Soren anywhere.** For contract work this is the cheapest remaining trust
  signal. The plan if one is supplied: bottom of the contact block only, around 110px,
  desaturated and tinted toward the ground colour so it belongs to the palette rather
  than sitting on top of it. A studio portrait on white will fight the page. Something
  shot against a dark or ambient background will absorb into it.
- **Bing indexing.** Bing's only crawl of the apex (27 Sept 2026) recorded a redirect to
  itself, most likely from the hour the Vercel domains were being set up, and it never
  recrawled on its own. The live URL test passes and curl with bingbot's user agent gets
  a `200`, so the site is fine; it needed a fresh crawl. IndexNow now runs on every deploy
  (section 4) so this cannot go stale again. Inbound links remain the lever for ranking:
  the LinkedIn profile website field and the GitHub profile are the two free ones.
- **Lighthouse and the sky.** Headless Chromium has no GPU, so WebGL runs on SwiftShader and
  every frame of the sky costs about 100ms; the first PageSpeed run scored 67 on desktop
  (TBT 4.9s) and timed out on mobile. The sky now checks `WEBGL_debug_renderer_info` and
  takes the `nogl` still-sky path on a software renderer, and as a backstop (the renderer
  string can be masked) the frame loop watches its own cost: frames averaging over 50ms
  once the page is 2.5s old also switch to the still sky, but only inside the first 12 seconds:
  a laptop waking from sleep ran slow frames for a moment and the check used to switch the
  lights off until a refresh. The canvas also listens for `webglcontextlost` and
  `webglcontextrestored` (a backgrounded tab can lose its GPU context) and rebuilds the programs
  and buffers through `buildPrograms()` and `buildBuffers()`. Local Lighthouse after the change:
  desktop 100, mobile 99, TBT 0ms. Nothing changes on a machine with a GPU. The type is
  self-hosted from `/fonts` (immutable for a year via `vercel.json`, so a changed file needs a new name):
  Instrument Sans 400 and Bricolage Grotesque preloaded, the Editorial and Engineered faces fetched with
  `document.fonts.load()` the moment a pointer reaches a look switch.
- **Meta descriptions** must stay between 25 and 160 characters. Bing's live test flags
  anything longer as an error, and Semrush wants 100 to 130 so nothing is cut off on
  mobile; the homepage one is 121.

---

## 11. Quick reference

```
Domain        sorenford.com (apex canonical, www redirects 308)
Host          Vercel, project sorenford-site, auto-deploy on push
DNS           Cloudflare, DNS-only
Analytics     Vercel Web Analytics, script tags before </body>
Email         sorenfrd@gmail.com
LinkedIn      linkedin.com/in/soren-w-ford
GitHub        github.com/sorenfrd
Source        src/soren-ford.html  (edit this)
Build         python3 src/build.py  (writes index.html)
IndexNow      python3 src/indexnow.py  (auto after push; key file at repo root)
Sections      hero, design, build, projects, operate, product, ai, how, contact
Themes        expressive (default), editorial, engineered
```

## Contact note (form)
The contact section has a short form: a topic (new build, rescue, ongoing care, a role), name, email and a few lines.
There is no backend of our own. The script posts JSON to FormSubmit (https://formsubmit.co/ajax/sorenfrd@gmail.com),
which emails each note to the inbox with the sender as reply-to and the subject "sorenford.com: <topic> from <name>".
The very first submission makes FormSubmit send a one-time confirmation email to the inbox; nothing arrives until
that link is clicked. After confirming, FormSubmit also offers a random alias for the address that can replace the
email in the URL. Validation is inline (no browser popups), a hidden _honey field catches bots, and a successful send
flies the paper plane. If the request fails the note says so and points to the email address.

Update: FormSubmit started answering with server errors (500, no CORS header), so the form now prefers Web3Forms.
Put the Web3Forms access key in the form's data-key attribute (in src/soren-ford.html, or directly in index.html:
search for data-key=""). With a key it posts to https://api.web3forms.com/submit; with an empty key it falls back
to FormSubmit. The key is meant to be public; Web3Forms only ever emails the address it was created for.

## Paper plane send-off (rebuilt)
Triggered by clicking the email and a successful form send ("Copy email" was cut: the address is a link and the
row had three ways to email) (the form forces it even if the contact
section is not the shape on screen). Timeline, driven by uFly (0..1 over 1.45s) and uFlyA (0..1 over 1.6s after):
a short pull back, then a launch on an arc up and to the right that banks, rolls and recedes in depth so the plane
shrinks into the distance. The tail leaves a moment after the nose, and about 16% of particles lag as a contrail and
fade. Then the return, a fold: loose particles gather into a flat sheet of paper, the sheet folds in half along the
crease, the corners tuck in toward the nose so the folded strip tapers into a dart, and the wing opens out into the
plane. All in the particle vertex shader; no motion under reduced motion. Rate limit is 3.3s between throws.

The fold stays coherent because each particle has a fixed spot on both the sheet and the plane. The `aS` attribute
(vec4, built once in JS from `shapes[6]`) holds sheet coords in xy and plane coords in zw, both measured along and
across the crease line (nose to the inner corner of the wing cut, constants c0/cd in the shader and cx/cy/dx/dy in
JS). Each wing becomes one half of the sheet, laid out on its own: its particles are spaced evenly along the crease in
order, then in each slice across it they are spaced evenly from the crease out to the paper's edge (.72 either side).
Doing it per wing and by rank matters. An earlier version stretched each row in proportion, which kept the plane's cut
line as a blank strip down the middle of the paper, and spaced both wings together, which left a notch where the lower
wing is shorter than the upper one (it has no tail). If the plane drawing (maker 6) ever changes, update those crease constants in both places.

## Look switch (made obvious)
The three looks in the hero and the phone menu used to be three words with an underline, which read as
labels, not controls. They are now a segmented control: `.look-track` holds the three `.look` buttons,
the active one is filled with `--text` and set in `--night`, and the track takes each look's own
`--pill` radius, so it goes from a pill to a square as the look changes. The label says what it does:
"Or restyle this whole site" (hero), "Restyle this whole site" (menu). In the Design section the
`.dirs` options are bordered cards (name in its own face, typeface under it) and the active card takes
the accent edge; the one-time sweep cue on first view still runs along each card's bottom edge.
Clicks are still handled by the one delegated listener on `button[data-dir]`.
Each card name is pinned to its own face by name, never through `--display` or `--body`: those tokens
follow the active look, so "Expressive" set in `var(--display)` turned into DM Mono under Engineered and
ran past the edge of its card.

## Drawn solids: sturdier reading of hand drawings
Clean mouse drawings always worked, but real hand drawings often fell through to the flat extrude
(which looks like a slab or blob). Tested with a generator that adds hand error (corners off by a few
percent, ends that overshoot or stop short, bowed edges, rounded corners): about half of cubes and
pyramids failed. Causes and fixes in `liftSketch()`:
- A square drawn in one stroke with rounded corners passed the "closed oval" test (mean ellipse
  deviation under .1), so the front face of a cube became a ball rim. Real ovals sit under .06 even
  drawn loosely and squares sit around .09 to .12, so the cut is now .065.
- Corner joining used first-come snapping at .07. Line ends are now joined nearest pair first
  (union-find), within a reach of about 28% of the median edge length (clamped .07 to .13), never
  joining both ends of one line. Short scraps from rounded corners (under 30% of the median edge)
  are dropped before joining.
- Edge families: tolerance widened (doubled-angle cos .6), and the "85% of edges belong to three
  families" test now counts by length, not by count, so a rounded-corner scrap can't sink it.
- A stroke with a bend (the U along the bottom of a cube drawn corner on) read as a curve and its
  edges were thrown away. Curvy strokes still count as rims for cans, but if no can fits, their edges
  come back for the box and pyramid reading. A can read only from open arcs is now a fallback: the
  box reading goes first, and an arc only counts as a rim if it's wide, shallow and level at the ends.
- Pyramids: a line whose top end lands near the tip (within 1.8x the reach) counts toward the tip
  and is joined to it.
- Cans: side lines may bow a little more (.035), rims may land a little further from them (.16),
  and cylinder vs cone is named from the averaged width near each end.
- Isometric boxes (no level edges) now get depth on both slanted edge families, so they turn like a
  box instead of flattening edge-on.
With the same hand error: cubes 99 to 100%, pyramids 93 to 100%, cans 98%, cones and balls 100%.
Every non-solid drawing in the test set (hearts, stars, letters, house, envelope, face, flower, etc.)
still extrudes flat.

## Work page and case studies (2026-10-11)

Soren tried a Work section on the home page with the project clips in it and turned it down: the
captures threw the page off. So the home page stays as it was, and the work lives on its own pages.

Home page changes (kept small on purpose):

- Nav, restructured because Work read as just another anchor: two controls only.
  **Work** (with an arrow, full-strength type) is a link to the `/work/` page; **What I do** is a
  click-to-open disclosure (`#more-btn`, `#more`) listing the seven sections with a line each. It
  closes on Escape, an outside click, focus leaving it, or a pick. The section you are in is marked
  in the list. The phone menu leads with a large Work link, then the sections under a "What I do"
  label. **Projects** is renamed **Planning**.
- Hero button: **See the work**, linking to `/work/` (a link, no screenshots on the home page).
- Proof blocks link to the matching case: Build to Eventide, Product to Content Insights,
  Automation to Strata. Text links only, no screenshots. They read "Related case study: …" so a
  reader doesn’t take Eventide for the conference system in the proof line above it.
- The chosen look is kept for the visit in `sessionStorage` (`sf-look`), so the work pages open in
  the same look and the home page keeps it when you come back. Wrapped in try/catch.
- 320px: the two contact buttons stack, so LinkedIn is no longer clipped.

The work pages (`src/work.html` frame, `src/cases.py` words, written by `build.py`):

- `/work/`: the index. "Work" and one line, short enough that Eventide shows on the first screen,
  then Eventide full width and Content Insights and Strata side by side. Each row: clip in a dark
  frame (the frame links to the case), name, two lines, the full three-part record, a link.
- `/work/eventide/`, `/work/content-insights/`, `/work/strata/`: the case studies. Same night
  ground and aurora at reading strength (gain .7 falling to .42 as you scroll), the project's mark
  in 2D particles (Eventide: wavy rock layers; Content Insights: bars; Strata: its logo, the three
  staggered bars from the plugin icon, drawn in greys so the dimmer lower bars stay dimmer) that
  lets go and fades as reading starts, a framed hero
  clip, a 68ch reading column with wide and paired figures, and the next case as the closing link.
- The look switch is on every work page too: a compact track in the nav from 1080px, and a
  "Restyle this whole site" track above the footer on every width. It swaps the tokens, the
  aurora palette and the particle colours in place (the particles scatter and re-form), and
  writes `sf-look` like the home page does.
- Strata's case study goes into the engineering (parsing PHP without running it, batching on
  shared hosting, the score, undo, testing). Every fact comes from the Strata repo's code and
  docs/HANDOFF.md; keep its pricing, host names and repo name out. Soren approved publishing it
  before launch (2026-10-11); no launch, status or test-site wording appears anywhere on the site.
- Clips play only on screen and each has a Pause button. Under reduced motion they wait on the
  poster with a Play button (no native controls). Light screens get `.light` (brightness .74,
  contrast 1.04) and stay at reading width so they don’t out-shout the night ground.
- Body content, index rows and the next-case link fade in on scroll (desktop, motion allowed),
  added by JS so nothing is hidden without it.
- Design review (impeccable, design-taste, ui-ux-pro-max) on 2026-10-11 drove the above. Left on
  purpose: the engineered look stays all-mono on case pages too.
- Accessibility pass (ui-ux-pro-max): picking a section in What I do or the phone menu moves focus
  to that section; the Pause button is always visible (opacity .8) and uses `data-held` with a
  changing label instead of `aria-pressed`; 44px targets for the back link, Play and Read links;
  record labels and notes use `--soft`; the phone menu scrolls when it is taller than the screen
  (320x568). Left: the Next case study label stays off (impeccable flagged it as an eyebrow).

How the clips were made: every clip is recorded from the real app in use, never panned stills.
Content Insights and Strata (2026-10-11) were captured one screenshot per frame with Playwright
at 1280x800, device scale 2: Content Insights from the repo running locally with the Fieldline
demo data (marking an idea done, the blog views chart, social platform filters), Strata from the
plugin running in WordPress (Links score to a broken link, Disable snippet on a duplicate
function, then undone off camera, media duplicates and a file panel). Both go through the same
compositor as Eventide below. Eventide (2026-10-13) is recorded by `scripts/walkthrough/` in the
eventide repo: the app runs locally against a browser-side fake Supabase filled from the demo
rows, Playwright at 2560x1600 (the page at CSS zoom 2, so the camera can push in without blur),
frames from the CDP screencast, then composited in Python with a drawn cursor (sharp, with a
click ring; motion blur read as a vibrating cursor and was dropped), push-ins that move only
while the cursor travels and keep every click target in frame, short dissolves on UI state
changes and crossfades between shots, the last one wrapping into the first for a clean loop.
Six shots: dashboard day switch, a session opened in the editor, Agenda Builder colour presets
(Midnight, Eventide, Night), its layout (Glass, Sharp, Compact, Spacious), the feature toggles
and the live embed code copied, then the attendee signing in, registering for a session and
seeing it on their schedule. eventide-demo.mp4 is the same cut scaled to 960x600. Encoded h264
CRF 27, 30fps, faststart; the poster is a frame from the Agenda Builder layout shot.

Still unverified: real devices (only Chromium with SwiftShader was used), Safari's handling of
the autoplaying clips, and how the pages look on the live domain with Vercel analytics loaded.

## Writing (2026-10-15)

A small set of long essays, not a blog: a few substantial pieces for readers, search and AI answers. They live at
`/writing/`, with one page per essay at `/writing/<slug>/` and an RSS feed at `/writing/feed.xml`.

**Adding an essay.** Write `src/writing/<slug>.md`, run `python3 src/build.py`, commit. The slug is the URL. The file
starts with a short header, then plain Markdown:

```
---
title: Capability scales. Accountability doesn't.
deck: One sentence under the title. Also the line on the Writing index.
description: The meta description, 100 to 130 characters.
date: 2026-10-15
mark: table
---

The first paragraph becomes the large opening line, so keep it short.

## A section heading

Body text. *Italic*, **bold** and [links](/work/strata/) work. Nothing else is parsed.
```

- Straight quotes and apostrophes are typeset by the build, so the source can be typed anywhere. The build refuses any
  em or en dash.
- `mark` picks the particle shape at the top of the page (from `MARKS` in `src/work.html`). `table` is the
  accountability table with one empty cell; `lines` is a page of text and the default. A new essay can get its own mark.
- Optional `updated: YYYY-MM-DD` sets `dateModified` in the structured data when an essay is revised.
- Reading time is the word count over 230, rounded. It is computed, never typed.
- Add the essay to `sitemap.xml` and `llms.txt` by hand, like the case studies.

**How the pages are made.** `build.py` reuses the case study frame (`src/work.html`): same tokens, aurora, looks, nav
and footer. It swaps the main element and the head tags: canonical and Open Graph URLs under `/writing/`, the site's
`og.png` as the share image, `article:published_time`, and a feed link. Each essay gets `Article` and `BreadcrumbList`
JSON-LD with the inline author `Person`; the index gets a `CollectionPage`. The essay column is 64ch, a step larger and
brighter than case study text, since the words are the whole page. The close links the next essay, or Work while there
is only one.

**Nav.** Writing is a page link beside Work on the home page (desktop) and the second large link in the phone menu.
