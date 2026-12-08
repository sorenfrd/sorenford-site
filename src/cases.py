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
    slug='organizational-checkup', more='It looked like 2019 and had no phone layout. Now it works on a phone, and every result is useful.', title='Organizational Checkup', mark='check',
    deck='A redesign of the free business assessment EOS Worldwide has run for years.',
    desc='The Organizational Checkup redesign by Soren Ford: a live 20-statement business assessment rebuilt for phones, with clearer results, consent-first tracking and a rebuilt set of emails.',
    record=[('Role', 'Redesign, front end, emails and rollout for EOS Worldwide'),
            ('Stack', 'PHP and MySQL on WP Engine, SendGrid, the HubSpot API; the landing page in React on Vercel'),
            ('Status', 'Live at <a href="https://organizationalcheckup.com" target="_blank" rel="noopener">organizational<wbr>checkup.com</a>')],
    cta=('Take the Checkup', 'https://organizationalcheckup.com'),
    clip='oc-work.mp4', light=True, poster='oc-work.webp',
    cliplabel='The redesigned Organizational Checkup results page: the total score, component bars and wheel, then the roadmap tabs for Process, People and Traction, then the 20 answers opened.',
    clipcap='The results page: score, bars and wheel, then the roadmap tabs and the 20 answers. Recorded from the live site with my own test results.',
    body=[
      '<p class="lead">The Organizational Checkup is a free assessment from EOS Worldwide. You rate your company on 20 statements, and it scores you across the six parts of a business EOS works on, then gives you a roadmap. Business owners take it alone, leadership teams run it with everyone in the company, and EOS Implementers send it to clients before their first session.</p>',
      '<p>It had been running since around 2018, and it looked it. There was no phone layout: a phone showed the desktop page shrunk to fit. Two copies were live on two domains, and the scheduled jobs that send reminders had no protection on their web addresses. I redesigned every screen, made one copy the real one, and kept everything that already worked.</p>',
      '<h2>Where it started</h2>',
      '<div class="pair">' + fig('oc-q-before.webp', 1280, 800, 'The original Organizational Checkup question screen: a gray header, an orange bar and a small 1 to 5 slider.', 'Before: a question in the original design.', light=True)
        + fig('oc-q-after.webp', 1280, 800, 'The redesigned question screen: a white card with a progress bar, the statement in large type and five large buttons.', 'After: the same question, with progress and five large buttons.', light=True) + '</div>',
      '<div class="pair phones">' + fig('oc-phone-before.webp', 780, 1687, 'The original question screen on a phone: the desktop page shrunk to fit, with tiny text.', 'Phone, before: the desktop page, shrunk.', light=True)
        + fig('oc-phone-after.webp', 780, 1687, 'The redesigned question screen on a phone, with large buttons and Back and Next at the bottom.', 'Phone, after.', light=True) + '</div>',
      facts(('Thumb-sized answers.', 'The 1 to 5 slider became five large buttons, and Next sits within reach of a thumb. On a keyboard, 1 to 5 answers and Enter moves on.'),
            ('Progress you can see.', '“Question 3 of 20” and a bar, so nobody wonders how long it takes.'),
            ('The brand it already had.', 'Navy, orange and Montserrat from the EOS brand guide, in place of the gray and brown of the original.')),
      '<h2>Results people can read</h2>',
      '<p>The old results page put a 3D pie chart next to a long table of answers. The new one leads with the score and what to do next: the total out of 100, a bar for each component, and the lowest component named, since that’s where to start. The wheel is drawn as a plain SVG, so it’s sharp on any screen and prints cleanly.</p>',
      '<div class="pair">' + fig('oc-results-before.webp', 1280, 800, 'The original results page: a small score, colored bars and a gray 3D pie chart next to a table of answers.', 'Before: the results page.', light=True)
        + fig('oc-results-after.webp', 1280, 800, 'The redesigned results page: the score out of 100, a bar per component and a flat wheel.', 'After: score, bars and wheel first.', light=True) + '</div>',
      '<p>The 20 answers are still there, folded away behind one button, because most people come back for the roadmap, not the table. The roadmap is a tab for each component with its percentage on the tab, and on a phone it becomes an accordion. There’s also a printable report laid out for paper.</p>',
      '<h2>The company dashboard</h2>',
      '<p>Leadership teams run the Checkup as a campaign: invite everyone, wait a week, read the combined results. The dashboard used to be a table with icons. Now the open campaign shows what someone running it wants to know: how many have answered, the score so far against the last campaign, the time left and when the next reminder goes out.</p>',
      '<div class="pair">' + fig('oc-dash-before.webp', 1280, 800, 'The original campaigns dashboard: a dark sidebar and a table of campaigns with icon buttons.', 'Before: the campaigns page.', light=True)
        + fig('oc-dash-after.webp', 1280, 800, 'The redesigned campaigns page: the open campaign with responses, score so far, time left and next reminder, above a list of campaigns.', 'After: the open campaign, at a glance. Sample company data.', light=True) + '</div>',
      '<h2>Tracking that asks first</h2>',
      '<p>EOS printed QR codes in books, and wanted to know who came from them. Each code carries a source and a campaign, the Checkup keeps them with the person’s answers, and they arrive in HubSpot as two contact fields, so a book reader can be followed from scan to sale. I tested it end to end by scanning a code myself and finding my own record in HubSpot a few seconds later.</p>',
      '<p>Analytics and advertising cookies stay off until someone accepts. The cookie banner went through legal review: “Decline all” and “Accept all” look exactly alike, a browser’s Global Privacy Control signal counts as declining, and the copyright and policy links stay at the very bottom of the page, with the banner above them.</p>',
      '<p>Testing the tracking turned up a bigger problem. Since January 2024 the Checkup had been sending HubSpot a field name that didn’t exist, and HubSpot rejects a whole update if one field is unknown. Nearly three years of results hadn’t reached the CRM. It now sends only fields HubSpot has, and logs it if HubSpot ever says no.</p>',
      '<h2>Nineteen emails, one layout</h2>',
      '<p>The Checkup sends 19 different emails, from invitations and reminders to results and password resets. They had grown apart over the years, and in some the logo didn’t show at all. I rebuilt all of them from one layout, written by a small script, so a change to the header or a button happens once and every email gets it.</p>',
      '<div class="pair phones">' + fig('oc-email-before.webp', 780, 1500, 'The original results email: a black header and plain paragraphs with a small link to the results.', 'The results email, before.', light=True)
        + fig('oc-email-after.webp', 780, 1500, 'The redesigned results email: a navy header, the score in a navy panel, a bar per component and an orange button.', 'After: the score up front, then each component.', light=True) + '</div>',
      '<p>One change came straight from an EOS Implementer. When a client enters their Implementer’s email, the Implementer gets a copy, and since an earlier update it had shown only a first name. Now it’s an email of its own, with the client’s full name, email, role and every score, and the client’s copy no longer tells them to go and find an Implementer.</p>',
      '<h2>Shipping it without breaking it</h2>',
      facts(('Nothing lost in the merge.', 'Two copies of the code had drifted apart. I merged them into one and kept every change from both.'),
            ('One home.', 'The second copy now redirects to organizationalcheckup.com, so links in old emails and books still work.'),
            ('Locked-down jobs.', 'The twelve scheduled jobs that send reminders and campaign updates now need a secret token, so a stranger can’t trigger them.'),
            ('Every step approved.', 'Each upload to the live site was a separate step with a backup first.')),
      '<h2>See it move</h2>',
      clip('oc-demo.mp4', 'oc-demo.webp', 1280, 800, 'Organizational Checkup walkthrough: starting the checkup and answering the first question on a computer, the results on a phone with the roadmap accordion, then the roadmap tabs and the 20 answers on a computer.',
           'Starting the Checkup and answering a question, the results on a phone, then the roadmap and answers. Recorded from the live site; the answers stop before anything is submitted.', light=True),
    ]),
  dict(
    slug='social-studio', more='Pick a template with your name already on it, change the words, download. Under ten minutes.', title='EOS Social Studio', mark='cards',
    deck='A web app where EOS Implementers make on-brand LinkedIn graphics in a few minutes.',
    desc='EOS Social Studio by Soren Ford: a web app where EOS Implementers make on-brand LinkedIn graphics from locked templates, and a pro editor for the people who design them.',
    record=[('Role', 'Product, design, build and launch for EOS Worldwide, from a brief by its designer'),
            ('Stack', 'Next.js 16 and React 19 on Vercel, Postgres on Neon with Drizzle, Vercel Blob, Auth.js with Google sign-in; one canvas renderer for the editor, the downloads and the server'),
            ('Status', 'Live for EOS Implementers since November 25, 2026, behind EOS Worldwide sign-in')],
    cta=None,
    clip='ss-work.mp4', light=True, poster='ss-work.webp',
    cliplabel='EOS Social Studio: in the pro builder, the Traction book promo headline is rewritten on the canvas, a stat callout is added from the element library, dragged into place and rewritten to 2M+ copies sold, the animated motion version plays, the layout is tested with a long-named sample Implementer, and version history shows the before and after with the difference marked. The template is published, then found in the Implementer gallery with the changes, its supporting line rewritten, and downloaded.',
    clipcap='A template redesigned in the pro builder, animated, tested and compared with its last version, then published to the Implementer gallery. Recorded from the app with its demo person, Alex Morgan.',
    body=[
      '<p class="lead">EOS Implementers coach leadership teams, and most of them find clients on LinkedIn. Social Studio gives them a gallery of graphics that already carry their name, title and photo. They pick one, change the words and the colors, and download a post that looks like EOS made it. The designers who draw the templates build and publish them in a pro editor in the same app.</p>',
      '<p>It started as a written brief from Maura, the designer at EOS, with a seven-template proof of concept behind it. Her bar was simple: someone who has never seen it finds a template, edits it and downloads it in under ten minutes. Two things changed from the brief. Sign-in is the company’s Google accounts instead of a shared password, and a template is layout data drawn on a canvas instead of a flat picture with text laid over it. That second one is what lets every word, color and size change while the design holds.</p>',
      '<h2>Find it, change it, post it</h2>',
      '<div class="pair">' + fig('ss-gallery.webp', 1280, 800, 'The Social Studio gallery: collection filters and a search box above template cards that already show the demo person, Alex Morgan.', 'The gallery. Every card already has your name on it.', light=True)
        + fig('ss-edit.webp', 1280, 800, 'The editor: a navy quote graphic with highlighted words in the middle, and the Text tab with the quote and your details on the right.', 'Make it yours: the words, a highlight and your details.', light=True) + '</div>',
      facts(('Three steps, named for what you do.', 'Make it yours, Say it, Post it. The caption is its own step, because the post is more than the picture.'),
            ('Edit where you look.', 'Type in the panel or click the words on the graphic. Bold and a size of Smaller, Default or Larger, all inside limits the template sets.'),
            ('Download and post.', 'One button saves the file, copies the caption and opens LinkedIn.')),
      '<h2>One template, many shapes</h2>',
      '<p>A book promo needs to work as a portrait post, a square and a Facebook cover, and in more than one look. Each template has three or four styles and three sizes, so one template is nine to twelve finished designs. The Implementer picks a style and a size; the words they wrote stay put.</p>',
      '<div class="pair">' + fig('ss-styles.webp', 1280, 800, 'A Data book promo in the editor’s Design tab with four style thumbnails, Light, Green, Bars and Authors, and photo looks for the background.', 'Styles for one book promo.', light=True)
        + fig('ss-carousel.webp', 1280, 800, 'A five-page IDS carousel in the editor, the pages down the left and the color scheme and photo options on the right.', 'A carousel: five pages, edited as one post.', light=True) + '</div>',
      '<h2>Locked where it matters</h2>',
      '<p>The templates are Maura’s design, so the Implementer side stays narrow on purpose: the words, a size within bounds, a color scheme, a background photo, a partner logo. Everything else is held. The brand rules are written into the code, not a style guide: text on orange is always white, every pair of text and background passes AA contrast, and every control is at least a 44 pixel target.</p>',
      '<h2>A pro editor for the people who draw them</h2>',
      '<p>The admin side is where templates are made: layers, pages, styles and sizes edited together, checks drawn on the canvas for low contrast, blue on orange, text too small for a phone, words that don’t fit and anything under a platform’s buttons, then history, comments and a review step before publishing. 38 templates were ready on day one: 10 for the EOS books, 21 from the EOS Toolbox and 7 from the first set.</p>',
      '<div class="pair">' + fig('ss-admin-list.webp', 1280, 800, 'The admin templates list: each template with its status, tags, sizes and last edit.', 'The template list in the studio.', light=True)
        + fig('ss-admin-editor.webp', 1280, 800, 'The admin editor: layers and pages on the left, the IDS carousel cover in the middle with live check badges, and the properties inspector on the right.', 'The pro editor, with layers, inspector and live checks on the canvas.', light=True) + '</div>',
      '<h2>Private by default</h2>',
      '<p>An Implementer’s name, title, contact details and photo stay in their own browser. The database holds templates and drafts the designers make, not the people using them. Sign-in only accepts EOS Worldwide accounts, and admin access is a short list.</p>',
      '<div class="pair phones">' + fig('ss-phone-gallery.webp', 780, 1687, 'The gallery on a phone: a search box, collection filters, template cards and a tab bar at the bottom.', 'The gallery on a phone.', light=True)
        + fig('ss-phone-edit.webp', 780, 1687, 'The editor on a phone: the graphic on top with a Tap any text to edit hint, and a sheet below with the Text, Caption and Design tabs.', 'Editing on a phone: tap the words, the sheet holds the rest.', light=True) + '</div>',
      '<h2>What you see is what downloads</h2>',
      '<p>The same canvas code draws the editor, the download and the images the server makes, so the file is the picture on screen. That is also what the tests lean on: about 6,900 unit tests, over 2,500 browser tests, 583 screenshots of the interface compared on every batch of changes, and a set of template renders that must match to the pixel and have never been allowed to move. Safari runs in a Linux container, one run at a time, after a few parallel runs on a Mac took the whole window server down with them.</p>',
      '<h2>Inside the pro builder</h2>',
      clip('ss-demo.mp4', 'ss-demo.webp', 1280, 800, 'The Social Studio pro template builder on the IDS carousel: a percent ring is found in the element library, added to the Identify slide and dragged beside the big 1, its value set from 70 to 33 so the ring redraws, its label rewritten to 1 of 3, then the stress test renders the slide in each color scheme with the longest allowed text, and the All pages view shows the whole carousel.',
           'Inside the pro template builder: a live data element added to a carousel slide, set and labeled, then stress-tested with the longest text. Recorded from the app.', light=True),
    ]),
  dict(
    slug='strata', schema='SoftwareApplication', more='One health score, and the next five things to fix.', title='Strata Site Audit', mark='strata',
    deck='A WordPress plugin for people who look after sites they didn’t build.',
    desc='Strata Site Audit, a WordPress plugin by Soren Ford that reads every layer of an inherited site and ranks what to fix first.',
    record=[('Role', 'Product, design and the product website'),
            ('Stack', 'PHP 7.4+, WordPress, Action Scheduler, PHP-Parser, WP-CLI and Freemius; static HTML for the site'),
            ('Runs on', 'WordPress 6.5 and up, on PHP 7.4 and up'),
            ('Ships as', 'A free edition and a Pro edition, version 1.3.0'),
            ('Status', 'Live at <a href="https://stratasiteaudit.com" target="_blank" rel="noopener">stratasiteaudit.com</a>')],
    cta=('Visit stratasiteaudit.com', 'https://stratasiteaudit.com'),
    clip='strata-work.mp4', light=True, poster='strata-work.webp',
    cliplabel="Strata Site Audit: the Links score opened to its issues and a broken link opened in a panel, a function defined twice fixed with Disable snippet, then the media library's duplicates and one file's details.",
    clipcap='A broken link opened from the Links score, a duplicate function fixed in one click, then the media library. Recorded from the plugin running in WordPress.',
    body=[
      '<p class="lead">Inherited WordPress sites are archaeology: Elementor templates nobody uses, two snippets fighting over one filter, a tracking tag loaded twice, redirects that chain into a 404.</p>',
      '<p>Strata reads every layer (builder content, theme files, custom CSS, snippet plugins, four redirect plugins and the whole media library) and ranks what to fix first. You get one health score, a plain sentence about it, and the five things to do next.</p>',
      '<h2>Every finding says what to do</h2>',
      '<p>Down to which copy of a duplicated function to keep and which lines to delete. A finding names what’s wrong, why it matters, the fix, and every place it shows up.</p>',
      '<div class="pair">' + fig('st-issues.webp', 1280, 927, 'The Strata issues list, most important first.', 'The issues list, most important first, each with its fix.', light=True)
        + fig('st-drawer.webp', 639, 713, 'A Strata finding opened: a redirect that hops twice before it arrives.', 'One finding, opened: what’s wrong, what to do, and where.', light=True) + '</div>',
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
      '<p>It’s more than 69,000 lines of PHP, checked by PHPStan and the WordPress coding standards, and it runs on PHP 7.4 and up. The suite has 648 unit tests and 2,796 integration tests, 203 browser tests across the free and Pro versions, and scale tests that hold every REST route to a time budget on a large site. New work starts with a failing test.</p>',
      '<p>Every week a check on GitHub Actions installs the newest WordPress release and any beta, runs the suites against MySQL, then does a full scan with the current Elementor. A WordPress or Elementor release can’t break the plugin quietly.</p>',
      '<p>Free and Pro ship from one codebase. Pro lives in its own folders, the free download is built without them, and a check fails the build if any Pro code leaks into it. The free edition is in the WordPress.org directory and Pro is sold through Freemius. Everything in the admin also runs from WP-CLI: scan, status, resume, cancel, findings, fix, undo and report.</p>',
      '<h2>The product site</h2>',
      '<p>I also built its product site: static pages with no build step, and a check script that fails on an em dash, a color outside the tokens, a broken link or a missing alt text.</p>',
    ]),
  dict(
    slug='eventide', more='Every room is a row across the day, so clashes and gaps show at a glance.', title='Eventide', mark='layers',
    deck='An event platform where the schedule is the dashboard.',
    desc='Eventide, an event platform by Soren Ford: sessions, speakers, attendees and tickets, with a room timeline that shows the whole day at a glance.',
    record=[('Role', 'Product direction and design'),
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
      '<div class="pair">' + fig('ev-before.webp', 1600, 1000, 'The original Eventide dashboard: neon stat cards and colored badges.', 'Before: the original dashboard, showing the same live event.')
        + fig('ev-after.webp', 1600, 1000, 'The redesigned Eventide dashboard in dark mode, led by the room timeline.', 'After, also in dark mode: the room timeline leads, and color only marks tracks and states.') + '</div>',
      facts(('Color carries meaning.', 'The interface is neutral, so color only marks tracks, session types and states such as “near capacity”.'),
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
      clip('eventide-demo.mp4', 'eventide-demo.webp', 960, 600, 'Eventide walkthrough: the dashboard room timeline switching days, a session opened for editing, the Agenda Builder switching color presets, card style, corners and density, its feature toggles and live embed code, then signing in as an attendee, registering for a session and seeing it on the personal schedule.',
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
]
