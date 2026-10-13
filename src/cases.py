"""The case study pages. build.py pours each entry into work.html and writes work/<slug>/index.html.

Rules from HANDOFF.md hold here too: no em dashes, typeset apostrophes, and no number that isn't in the project's
own repo or docs. Media live in /media/work/."""

def fig(src, w, h, alt, cap, cls='', light=False):
    c = f' class="{cls}"' if cls else ''
    lt = ' light' if light else ''
    return (f'<figure{c}><div class="frame{lt}"><img src="/media/work/{src}" width="{w}" height="{h}" alt="{alt}" loading="lazy" decoding="async"></div>'
            f'<figcaption>{cap}</figcaption></figure>')

def clip(src, poster, w, h, label, cap, cls='wide', light=False):
    lt = ' light' if light else ''
    return (f'<figure class="{cls}"><div class="frame{lt}"><video muted loop playsinline preload="none" width="{w}" height="{h}" poster="/media/work/{poster}" aria-label="{label}">'
            f'<source src="/media/work/{src}" type="video/mp4"></video><button class="play" type="button" hidden>Pause</button></div>'
            f'<figcaption>{cap}</figcaption></figure>')

def facts(*items):
    return '<ul class="facts">' + ''.join(f'<li><b>{b}</b> {t}</li>' for b, t in items) + '</ul>'

CASES = [
  dict(
    slug='eventide', more='Every room is a row across the day, so clashes and gaps show at a glance.', title='Eventide', mark='layers',
    deck='An event platform where the schedule is the dashboard.',
    desc='Eventide, an event platform by Soren Ford: sessions, speakers, attendees and tickets, with a room timeline that shows the whole day at a glance.',
    record=[('Role', 'Product direction and design, built with a coding agent'),
            ('Stack', 'Next.js 16, React 19, Supabase Auth and Postgres, Vercel'),
            ('Status', 'Live demo with four roles, reset every night')],
    cta=('Try the live demo', 'https://eventide-amber.vercel.app'),
    clip='eventide-work.mp4', poster='eventide-work.webp',
    cliplabel='Eventide in dark mode: the dashboard room timeline, a session opened for editing, the Agenda Builder restyling the public agenda and copying its embed code, then an attendee registering for a session.',
    clipcap='The room timeline, a session in the editor, the Agenda Builder restyling the public agenda and copying its embed code, then an attendee registering for a session. Recorded from the app with the demo data.',
    body=[
      '<p class="lead">I’ve run events with more than 30 parallel breakouts, and most event tools still show the day as a list. Eventide shows it as a timeline.</p>',
      '<p>It manages sessions, speakers, attendees, tickets and announcements, then publishes an agenda that any event site can embed. Organizers, editors, speakers and attendees each get their own view, and each client account runs its own events and team.</p>',
      '<h2>Where it started</h2>',
      '<p>Eventide started as a working prototype in a dark, neon look: stat cards with bright borders, spaced capital labels, sample data written into the page and every demo password printed on the sign-in screen. The redesign kept every feature, every screen and every piece of data, and changed how they read.</p>',
      '<div class="pair">' + fig('ev-before.webp', 1600, 1000, 'The original Eventide dashboard: neon stat cards and coloured badges.', 'Before: the original dashboard, showing the same live event.')
        + fig('ev-after.webp', 1600, 1000, 'The redesigned Eventide dashboard in dark mode, led by the room timeline.', 'After, also in dark mode: the room timeline leads, and colour only marks tracks and states.') + '</div>',
      facts(('Colour carries meaning.', 'The interface is neutral, so colour only marks tracks, session types and states such as “near capacity”.'),
            ('Calmer type.', 'One typeface in sentence case with tabular figures, instead of a display font and spaced capitals.'),
            ('No passwords on the sign-in screen.', 'An “Explore the demo” panel signs a visitor in as any of the four roles.')),
      '<h2>The room timeline</h2>',
      '<p>This is the one deliberate signature. Each room is a row across the day and every session is a block as wide as it is long, so overlaps and gaps show at a glance. It appears on the dashboard, as the timeline view of the sessions list, and as the “By room” layout of the public agenda.</p>',
      '<p>Because I’ve run days with dozens of rooms, I asked what happens at 30 or more. The timeline gained track filters, room search and natural ordering, so Room 2 comes before Room 10. Past ten rooms it switches to compact rows with a sticky time axis. It was tested against a mock 31-room day before I saw it.</p>',
      fig('ev-large.webp', 1600, 937, 'The room timeline with 31 parallel rooms, showing the first eight with track filters and room search.', 'The 31-room stress test: the first eight rooms, with track filters and room search. Mock data.', light=True),
      '<div class="pair phones">' + fig('ev-phone-before.webp', 780, 1688, 'The original attendee schedule on a phone.', 'Phone, before.')
        + fig('ev-phone-after.webp', 780, 1688, 'The redesigned attendee schedule on a phone.', 'Phone, after.', light=True) + '</div>',
      '<h2>Underneath</h2>',
      facts(('All data comes from the database.', 'Supabase Auth handles sign-in, and row-level security covers every table: anonymous requests read nothing, and each client account sees only its own data.'),
            ('Saves can’t overwrite each other.', 'An event saves as one transaction with a version number, so if two people edit at once, the later save is refused instead of quietly replacing the other person’s work.'),
            ('The demo looks after itself.', 'One-click role sign-in, and a nightly job that rebuilds the sample event, so visitors can edit freely.'),
            ('Checked on every push.', 'Lint and a production build run on every change.')),
      '<h2>Try it</h2>',
      '<p>The demo runs a two-day sample event, TechForward Summit 2026. Pick a role on the sign-in screen and change whatever you like; it all resets overnight. <a href="https://eventide-amber.vercel.app" target="_blank" rel="noopener">Open the live demo</a>.</p>',
      clip('eventide-demo.mp4', 'eventide-demo.webp', 960, 600, 'Eventide walkthrough: the dashboard room timeline switching days, a session opened for editing, the Agenda Builder switching colour presets, card style, corners and density, its feature toggles and live embed code, then signing in as an attendee, registering for a session and seeing it on the personal schedule.',
           'The walkthrough: the room timeline, the session editor, the Agenda Builder’s presets, layout and embed code, then an attendee registering for a session. Recorded from the app with the demo data.', light=True),
    ]),
  dict(
    slug='content-insights', more='It pulls the blog, YouTube and social numbers every night.', title='Content Insights', mark='bars',
    deck='A content dashboard that tells a marketing team what to make next.',
    desc='Content Insights, a dashboard by Soren Ford that pulls blog, YouTube and social numbers every night and turns them into a short list of what to make next.',
    record=[('Role', 'Design and build, end to end'),
            ('Stack', 'Next.js 16, Postgres, Vercel Cron, Google, Meta and LinkedIn APIs, optional Claude'),
            ('Shown with', 'Fieldline, a made-up company, so no real numbers appear')],
    cta=None,
    clip='ci-work.mp4', poster='ci-work.webp',
    cliplabel='Content Insights with its demo company, Fieldline: a blog idea marked done and replaced, the blog views chart read month by month, then the social overview filtered to Instagram and LinkedIn.',
    clipcap='A blog idea marked done and replaced by the next one, the monthly blog views chart, then social filtered by platform. Recorded from the app running with its demo company, Fieldline.',
    body=[
      '<p class="lead">Plenty of marketing teams still build their weekly content report by hand. Content Insights pulls the numbers every night and answers two questions for each channel: what’s working, and what should we make next?</p>',
      '<p>It reads the blog (WordPress, Google Analytics and Search Console), YouTube, and social (LinkedIn, Facebook and Instagram). Every number arrives on its own, so the meeting starts with decisions instead of copying figures into a spreadsheet.</p>',
      '<h2>Fair comparisons</h2>',
      '<p>Posts are ranked on views per month live, so a three-year-old post doesn’t win just for being old, and every “typical” is a stated median. Search Console queries roll up into topics sorted by missed clicks, each with a plain action: write, update, or leave it alone.</p>',
      fig('ci-search.webp', 1600, 801, 'Search demand on the Blog tab: four topics with their impressions, clicks, position and a Write or Update action.', 'Search demand: each topic with its search numbers and one action, write or update.', cls='wide'),
      '<h2>A list that learns</h2>',
      '<p>The blog keeps a running list of three things to write next. The team marks one done, or dismisses it with a reason, and a new idea takes its place. When a new post matches an open idea, the next sync closes it. Claude writes the ideas when there’s an API key; without one, rules do it.</p>',
      fig('ci-blog.webp', 1600, 1000, 'The Write next list on the Blog tab, with the evidence behind each idea.', 'Write next, with the evidence for each idea.', cls='wide'),
      '<h2>One codebase, many clients</h2>',
      '<p>Each client is a profile, not a fork: name, mark, accent, topics and house style. A deployment with a missing or unknown client stops the build, so one client’s settings can never run on another’s site. Every tab downloads as a PDF report or a spreadsheet.</p>',
      '<p class="note">Every number on this page belongs to Fieldline, the fictional company the app ships with for demos.</p>',
    ]),
  dict(
    slug='strata', schema='SoftwareApplication', more='One health score, and the next five things to fix.', title='Strata Site Audit', mark='strata',
    deck='A WordPress plugin for people who look after sites they didn’t build.',
    desc='Strata Site Audit, a WordPress plugin by Soren Ford that reads every layer of an inherited site and ranks what to fix first.',
    record=[('Role', 'Product, design and the product website, built with a coding agent'),
            ('Stack', 'PHP 7.4+, WordPress, Action Scheduler, PHP-Parser, WP-CLI and Freemius; static HTML for the site'),
            ('Runs on', 'WordPress 6.5 and up, on PHP 7.4 and up'),
            ('Ships as', 'A free edition and a Pro edition, version 1.1.0')],
    cta=('Visit stratasiteaudit.com', 'https://stratasiteaudit.com'),
    clip='strata-work.mp4', light=True, poster='strata-work.webp',
    cliplabel="Strata Site Audit: the Links score opened to its issues and a broken link opened in a panel, a function defined twice fixed with Disable snippet, then the media library's duplicates and one file's details.",
    clipcap='A broken link opened from the Links score, a duplicate function fixed in one click, then the media library. Recorded from the plugin running in WordPress.',
    body=[
      '<p class="lead">Inherited WordPress sites are archaeology: Elementor templates nobody uses, two snippets fighting over one filter, a tracking tag loaded twice, redirects that chain into a 404.</p>',
      '<p>Strata reads every layer (builder content, theme files, custom CSS, snippet plugins, four redirect plugins and the whole media library) and ranks what to fix first. You get one health score, a plain sentence about it, and the five things to do next.</p>',
      '<h2>Every finding says what to do</h2>',
      '<p>Down to which copy of a duplicated function to keep and which lines to delete. A finding names what’s wrong, why it matters, the fix, and every place it shows up.</p>',
      '<div class="pair">' + fig('st-issues.webp', 1280, 889, 'The Strata issues list, most important first.', 'The issues list, most important first, each with its fix.', light=True)
        + fig('st-drawer.webp', 599, 664, 'A Strata finding opened: a redirect that hops twice before it arrives.', 'One finding, opened: what’s wrong, what to do, and where.', light=True) + '</div>',
      '<h2>Reading code without running it</h2>',
      '<p>Strata never executes the code it audits. PHP from the theme, snippet plugins and page builders is parsed into a syntax tree with PHP-Parser, and the facts are read off the tree: which functions, classes, constants and shortcodes each source defines, which hooks it adds or removes, and which ones sit behind a <code>function_exists</code> guard.</p>',
      '<p>That’s what lets it say more than “duplicate found”. It knows the order WordPress loads things in (snippets first, then the child theme, then the parent), so it can tell a copy that will crash the site from one a guard makes harmless, and which copy to keep. The same pass finds filters that replace each other, a library loaded twice, two tags for the same tracking account, and CSS rules fighting over one element.</p>',
      facts(('Five snippet and code sources.', 'WPCode, Code Snippets, Simple Custom CSS and JS, Elementor Custom Code and Astra hooks, alongside theme files, Customizer CSS, and Elementor and block editor content.'),
            ('Four redirect plugins.', 'Redirection, Rank Math, Yoast Premium and Safe Redirect Manager, read side by side with Strata’s own redirects.'),
            ('Its libraries can’t collide.', 'The PHP and CSS parsers it ships are moved into Strata’s own namespace with php-scoper, so another plugin’s copy can never load in their place.')),
      '<h2>Built for cheap hosting</h2>',
      '<p>Shared hosting kills long requests, so a scan is a queue of short batches on Action Scheduler. Each batch works to a time budget (20 seconds by default) and a memory budget of 60 percent of PHP’s limit, then saves its place. Eleven modules run in a fixed order, each through discover, process and finalize, and every step can pick up where it stopped.</p>',
      '<p>Hosts still kill things. A one-minute watchdog requeues a scan that has stalled, work held by a killed batch is released, and the scan lock is taken the way WordPress core locks its own upgrades, so two runners can never scan at once. When a batch fails, it’s retried one item at a time, so one bad post doesn’t sink the rest.</p>',
      '<p>The link checker doesn’t follow redirects itself, so chains and loops are visible, and it backs off when the server says it’s busy. A busy or slow server is reported as “could not check”, never as a broken link.</p>',
      '<h2>A score that stays fair</h2>',
      '<p>Content, code, CSS, links and conflicts each get a score out of 100. Findings are weighted by severity, repeats of one rule are capped so a single noisy issue can’t sink a score, and the total is scaled to the size of the site, so a small site and a large one are judged on the same terms. An area that wasn’t scanned, or whose scan failed, gets no score at all instead of a reassuring 100.</p>',
      fig('st-wp.webp', 1440, 900, 'Strata inside the WordPress admin, with scores for content, code, CSS, links and conflicts.', 'Strata in the WordPress admin: a score for each layer, and the fixes first.', light=True),
      '<h2>Fixes you can take back</h2>',
      '<p>Every fix saves a snapshot of what it will replace before it changes anything, then logs itself on the Activity screen. Undo restores from that snapshot, but only in places nobody has edited since, so taking a fix back never overwrites someone’s later work. Strata never edits theme files; for those it shows the exact lines to delete. Media goes to the trash, never straight to deletion.</p>',
      '<h2>Tested like a product</h2>',
      '<p>It’s more than 63,000 lines of PHP, checked by PHPStan and the WordPress coding standards, and it runs on PHP 7.4 and up. The suite has 599 unit tests and 2,637 integration tests, 163 browser tests across the free and Pro versions, and scale tests that hold every REST route to a time budget on a large site. New work starts with a failing test.</p>',
      '<p>Every week a check on GitHub Actions installs the newest WordPress release and any beta, runs the suites against MySQL, then does a full scan with the current Elementor. A WordPress or Elementor release can’t break the plugin quietly.</p>',
      '<p>Free and Pro ship from one codebase. Pro lives in its own folders, the free download is built without them, and a check fails the build if any Pro code leaks into it. The free edition is submitted to the WordPress.org directory and Pro is sold through Freemius. Everything in the admin also runs from WP-CLI: scan, status, resume, cancel, findings, fix, undo and report.</p>',
      '<h2>The product site</h2>',
      '<p>I also built its product site: static pages with no build step, and a check script that fails on an em dash, a colour outside the tokens, a broken link or a missing alt text.</p>',
    ]),
]
