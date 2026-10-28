"""Wraps soren-ford.html into the deployed index.html.

    python3 build.py             # writes ../index.html (repo root)
    python3 build.py <outfile>   # writes somewhere else

Edit soren-ford.html. Never edit index.html; it is generated."""
import re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC  = HERE / 'soren-ford.html'
OUT  = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE.parent / 'index.html'

def minify(doc):
    """Conservative minify for the deployed file. The source stays readable; only index.html is packed.
    CSS: comments out, whitespace collapsed. JS: block comments, indentation and blank lines out, line
    breaks kept so automatic semicolon insertion still behaves. HTML: indentation, blank lines and
    comments out, line breaks kept so spacing between inline elements does not change."""
    def css(m):
        c = re.sub(r'/\*.*?\*/', '', m.group(2), flags=re.S)
        c = re.sub(r'\s+', ' ', c)
        c = re.sub(r'\s*([{};])\s*', r'\1', c).replace(';}', '}')
        return m.group(1) + c.strip() + m.group(3)
    def js(m):
        c = re.sub(r'/\*.*?\*/', '', m.group(2), flags=re.S)
        c = '\n'.join(l.strip() for l in c.split('\n') if l.strip())
        return m.group(1) + c + m.group(3)
    doc = re.sub(r'(<style>)(.*?)(</style>)', css, doc, flags=re.S)
    doc = re.sub(r'(<script>)(.*?)(</script>)', js, doc, flags=re.S)
    doc = re.sub(r'<!--.*?-->\n?', '', doc, flags=re.S)
    return '\n'.join(l.strip() for l in doc.split('\n') if l.strip()) + '\n'

s = SRC.read_text()
m=re.match(r'(<title>.*?</title>\n<script>.*?</script>\n<link[^>]+>\n<style>.*?</style>\n)(.*)',s,re.S)
head,body=m.group(1),m.group(2)
# the fonts are self-hosted from /fonts (latin subsets, same files Google served). The two the first paint needs are
# preloaded; the rest arrive with the @font-face rules below, and the Editorial and Engineered faces are warmed with
# document.fonts.load() when a pointer reaches a look switch. FONT_HEAD also goes into 404.html and the work pages.
FONTS = [  # family, file, weight, style
    ("Bricolage Grotesque", "bricolage-grotesque-latin-opsz-normal", "200 800", "normal"),
    ("Instrument Sans", "instrument-sans-latin-400-normal", "400", "normal"),
    ("Instrument Sans", "instrument-sans-latin-500-normal", "500", "normal"),
    ("Instrument Sans", "instrument-sans-latin-600-normal", "600", "normal"),
    ("Instrument Serif", "instrument-serif-latin-400-normal", "400", "normal"),
    ("Instrument Serif", "instrument-serif-latin-400-italic", "400", "italic"),
    ("DM Mono", "dm-mono-latin-400-normal", "400", "normal"),
    ("DM Mono", "dm-mono-latin-500-normal", "500", "normal"),
]
LATIN = "U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD"
PRELOAD = ["instrument-sans-latin-400-normal", "bricolage-grotesque-latin-opsz-normal"]
FONT_HEAD = ''.join(f'<link rel="preload" href="/fonts/{f}.woff2" as="font" type="font/woff2" crossorigin>\n' for f in PRELOAD) + '<style>\n' + ''.join(
    f'@font-face{{font-family:"{fam}";src:url("/fonts/{f}.woff2") format("woff2");font-weight:{w};font-style:{st};font-display:swap;unicode-range:{LATIN}}}\n'
    for fam, f, w, st in FONTS) + '</style>'
# Google Analytics 4. Loaded only on the production host so preview deployments (sorenford-site.vercel.app) and
# local files never count as visits. Goes into every generated page right after the fonts.
GA_ID = "G-0TXPWJR306"
GA_HEAD = ('<script>\n'
           'if (location.hostname === "sorenford.com") {\n'
           '  window.dataLayer = window.dataLayer || [];\n'
           '  function gtag(){ dataLayer.push(arguments); }\n'
           '  gtag("js", new Date());\n'
           f'  gtag("config", "{GA_ID}");\n'
           '  var ga = document.createElement("script"); ga.async = true;\n'
           f'  ga.src = "https://www.googletagmanager.com/gtag/js?id={GA_ID}";\n'
           '  document.head.appendChild(ga);\n'
           '}\n'
           '</script>')
HEAD_EXTRA = FONT_HEAD + '\n' + GA_HEAD
fontm=re.search(r'<link rel="stylesheet" href="https://fonts\.googleapis\.com/[^"]+">', head); FONT=fontm.group(0)
head=head.replace(FONT, HEAD_EXTRA).replace("<title>Soren Ford Portfolio</title>","<title>Soren Ford | Web, Operations and Project Management</title>")
html=f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="description" content="Soren Ford, web operations lead in Salt Lake City. Builds websites, web apps, WordPress plugins and custom software and runs the projects.">
<meta name="author" content="Soren Ford">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta name="theme-color" content="#060A18">
<meta property="og:title" content="Soren Ford | Web, Operations and Project Management">
<meta property="og:site_name" content="Soren Ford">
<meta property="og:description" content="I build websites and software, then run the operations around them.">
<meta property="og:type" content="website">
<meta property="og:url" content="https://sorenford.com/">
<meta property="og:image" content="https://sorenford.com/og.png?v=3">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="https://sorenford.com/og.png?v=3">
<link rel="canonical" href="https://sorenford.com/">
<link rel="me" href="https://www.linkedin.com/in/soren-w-ford/">
<link rel="me" href="https://github.com/sorenfrd">
<script type="application/ld+json">
{{"@context":"https://schema.org","@graph":[
{{"@type":"WebSite","@id":"https://sorenford.com/#website","url":"https://sorenford.com/","name":"Soren Ford","inLanguage":"en-US","publisher":{{"@id":"https://sorenford.com/#person"}}}},
{{"@type":"ProfilePage","@id":"https://sorenford.com/#page","url":"https://sorenford.com/","name":"Soren Ford | Web, Operations and Project Management","isPartOf":{{"@id":"https://sorenford.com/#website"}},"mainEntity":{{"@type":"Person","@id":"https://sorenford.com/#person","name":"Soren Ford","url":"https://sorenford.com/","image":"https://sorenford.com/og.png","email":"mailto:sorenfrd@gmail.com","jobTitle":"Web Operations Lead","description":"Web operations lead who designs and builds websites, web apps, WordPress plugins and custom software and runs the projects, processes and platforms around them.","address":{{"@type":"PostalAddress","addressLocality":"Salt Lake City","addressRegion":"UT","addressCountry":"US"}},"knowsAbout":["Web operations","Project management","Web design","Front-end development","Web application development","Custom software development","WordPress","WordPress plugin development","React","Product management","Process design","Vendor management","Event operations","AI-assisted development"],"sameAs":["https://www.linkedin.com/in/soren-w-ford/","https://github.com/sorenfrd"]}},"dateCreated":"2026-09-19T10:00:00-06:00","dateModified":"2026-10-15T10:00:00-06:00"}}
]}}
</script>
<link rel="icon" href="/favicon.ico?v=2" sizes="32x32">
<link rel="icon" type="image/png" href="/icon-192.png?v=2" sizes="192x192">
<link rel="apple-touch-icon" href="/apple-touch-icon.png?v=2">
{head}</head>
<body>
{body}
<!-- Vercel Web Analytics -->
<script>window.va=window.va||function(){{(window.vaq=window.vaq||[]).push(arguments);}};</script>
<script defer src="/_vercel/insights/script.js"></script>
</body>
</html>
'''
OUT.write_text(minify(html))

# the 404 page: standalone, but it borrows the site's aurora shader so the two never drift apart
bg=re.search(r'var BG_FS = (\[.*?\]\.join\("\\n"\));', s, re.S)
if bg:
    page=(HERE/'404.html').read_text().replace('/*BG_FS*/', bg.group(1)).replace('<!--FONTS-->', HEAD_EXTRA)
    (OUT.parent/'404.html').write_text(minify(page))
    print('wrote', OUT.parent/'404.html')

# the case study pages: work.html is the frame, cases.py the words. Same tokens, palettes and shader as the home page.
from cases import CASES
tok=re.search(r'(@property --night\{.*?)\nhtml\{transition', s, re.S)
pal=re.search(r'var PALETTE = (\{.*?\n  \});', s, re.S)
if bg and tok and pal:
    tpl=(HERE/'work.html').read_text().replace('<!--FONTS-->', HEAD_EXTRA).replace('/*TOKENS*/', tok.group(1)).replace('/*BG_FS*/', bg.group(1)).replace('/*PALETTE*/', pal.group(1))
    # the look switch at the foot of every work page (the nav one lives in work.html)
    LOOKS=('    <div class="looks foot-looks wrap" role="group" aria-labelledby="looks-label"><span class="looks-label" id="looks-label">Restyle this whole site</span>'
           '<div class="look-track"><button class="look" type="button" data-dir="expressive" aria-pressed="true">Expressive</button>'
           '<button class="look" type="button" data-dir="editorial" aria-pressed="false">Editorial</button>'
           '<button class="look" type="button" data-dir="engineered" aria-pressed="false">Engineered</button></div></div>')
    tpl=tpl.replace('%%LOOKS%%', LOOKS)
    import json
    PERSON={"@type":"Person","@id":"https://sorenford.com/#person","name":"Soren Ford","url":"https://sorenford.com/"}
    def crumbs(*items):
        return {"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":u} for i,(n,u) in enumerate(items)]}
    def jsonld(graph):
        return '<script type="application/ld+json">'+json.dumps({"@context":"https://schema.org","@graph":graph},ensure_ascii=False,separators=(',',':'))+'</script>'
    def case_ld(c):
        url=f'https://sorenford.com/work/{c["slug"]}/'
        rec=dict(c['record'])
        item={"@type":c.get('schema','CreativeWork'),"@id":url+'#work',"name":c['title'],"url":url,"description":c['desc'],
              "image":f'https://sorenford.com/media/work/{c["poster"]}',"author":PERSON,"creator":PERSON,"inLanguage":"en-US"}
        if item["@type"]=="SoftwareApplication":
            item.update({"applicationCategory":"DeveloperApplication","operatingSystem":rec.get('Runs on',''),"softwareRequirements":rec.get('Runs on','')})
        if c['cta']: item["sameAs"]=c['cta'][1]
        page={"@type":"WebPage","@id":url,"url":url,"name":f'{c["title"]} | Soren Ford',"description":c['desc'],"isPartOf":{"@id":"https://sorenford.com/#website"},"mainEntity":{"@id":url+'#work'}}
        return jsonld([page,item,crumbs(('Home','https://sorenford.com/'),('Work','https://sorenford.com/work/'),(c['title'],url))])
    for i,c in enumerate(CASES):
        nx=CASES[(i+1)%len(CASES)]
        rec=''.join(f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k,v in c['record'])
        cta=(f'\n      <div class="case-cta"><a class="btn btn-glow" href="{c["cta"][1]}" target="_blank" rel="noopener">{c["cta"][0]}'
             '<svg class="arr" viewBox="0 0 16 16" aria-hidden="true"><path d="M3 8h9.5M8.5 3.5 13 8l-4.5 4.5"/></svg></a></div>') if c['cta'] else ''
        page=tpl
        for k,v in dict(TITLE=c['title'],DESC=c['desc'],SLUG=c['slug'],JSONLD=case_ld(c),POSTER=c['poster'],MARK=c['mark'],DECK=c['deck'],RECORD=rec,CTA=cta,
                        CLIP=c['clip'],HEROLIGHT=' light' if c.get('light') else '',CLIPLABEL=c['cliplabel'],CLIPCAPTION=c['clipcap'],BODY='\n'.join('      '+b for b in c['body']),
                        NEXTSLUG=nx['slug'],NEXTTITLE=nx['title'],NEXTDECK=nx['deck']).items():
            page=page.replace('%%'+k+'%%', v)
        assert '%%' not in page, c['slug']
        d=OUT.parent/'work'/c['slug']; d.mkdir(parents=True, exist_ok=True)
        (d/'index.html').write_text(minify(page))
        print('wrote', d/'index.html')
    # the work index: the same frame, with one row per case in place of a case body
    ARR='<svg class="arr" viewBox="0 0 16 16" aria-hidden="true"><path d="M3 8h9.5M8.5 3.5 13 8l-4.5 4.5"/></svg>'
    rows=''
    for i,c in enumerate(CASES):
        lt=' light' if c.get('light') else ''
        rec=''.join(f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k,v in c['record'])
        # the first case is a full-width row; so is the last when the pairs below would leave it on its own
        wide=' wide' if i==0 or (i==len(CASES)-1 and len(CASES)%2==0) else ''
        rows+=(f'\n      <li class="work-item{wide}"><div class="frame{lt}"><video muted loop playsinline preload="none" poster="/media/work/{c["poster"]}" aria-label="{c["cliplabel"]}">'
               f'<source src="/media/work/{c["clip"]}" type="video/mp4"></video><a class="frame-link" href="/work/{c["slug"]}/" aria-hidden="true" tabindex="-1"></a>'
               f'<button class="play" type="button" hidden>Pause</button></div>'
               f'<div class="work-copy"><div><h2><a href="/work/{c["slug"]}/">{c["title"]}</a></h2><p>{c["deck"]} {c["more"]}</p></div>'
               f'<div><dl class="rec">{rec}</dl><a class="work-go" href="/work/{c["slug"]}/">Read the case study<span class="sr">: {c["title"]}</span>{ARR}</a></div></div></li>')
    main=('<main id="top" tabindex="-1" data-mark="screens">\n    <section class="case-top work-top wrap">\n      <h1>Work</h1>\n'
          '      <p class="deck">An event platform, a content dashboard, a WordPress plugin, and the redesign of a live business assessment. Every case study says what I decided and why.</p>\n'
          '    </section>\n    <ol class="work-list wrap">'+rows+'\n    </ol>\n'
          '%%LOOKS%%\n    <footer class="foot wrap">\n      <span>&copy; 2026 Soren Ford. Salt Lake City, Utah.</span>\n'
          '      <span><a href="/">Home</a> &middot; <a href="/#contact">Say hello</a> &middot; <a href="mailto:sorenfrd@gmail.com">sorenfrd@gmail.com</a> &middot; <a href="/privacy/">Privacy</a></span>\n    </footer>\n  </main>')
    idx=re.sub(r'<main id="top".*?</main>', lambda m: main, tpl, flags=re.S)
    idx=idx.replace('%%LOOKS%%', LOOKS)
    idx=idx.replace('<a class="nav-back" href="/work/">','<a class="nav-back" href="/">').replace('<span>Work</span>','<span>Home</span>',1)
    for k,v in dict(TITLE='Work',DESC='Case studies by Soren Ford: Eventide, an event platform; the Organizational Checkup redesign; Content Insights, a content dashboard; and Strata Site Audit, a WordPress plugin.',
                    SLUG='',POSTER=CASES[0]['poster'],
                    JSONLD=jsonld([{"@type":"CollectionPage","@id":"https://sorenford.com/work/","url":"https://sorenford.com/work/","name":"Work | Soren Ford",
                                    "isPartOf":{"@id":"https://sorenford.com/#website"},"author":PERSON,
                                    "hasPart":[{"@id":f'https://sorenford.com/work/{c["slug"]}/#work'} for c in CASES]},
                                   crumbs(('Home','https://sorenford.com/'),('Work','https://sorenford.com/work/'))])).items():
        idx=idx.replace('%%'+k+'%%', v)
    idx=idx.replace('<meta property="og:title" content="Work, a case study by Soren Ford">','<meta property="og:title" content="Work by Soren Ford">')
    idx=idx.replace('https://sorenford.com/work//','https://sorenford.com/work/')
    assert '%%' not in idx
    (OUT.parent/'work'/'index.html').write_text(minify(idx))
    print('wrote', OUT.parent/'work'/'index.html')

    # the essays: src/writing/<slug>.md, a short header and then plain Markdown (## headings, *italic*, **bold**,
    # [links](url)). Straight quotes are typeset here, so the source can be typed anywhere. Same frame as the case studies.
    import html as H, datetime as DT
    def typeset(t):
        t = re.sub(r'(^|[\s(\[])"', r'\1“', t).replace('"', '”')
        t = re.sub(r"(^|[\s(\[])'", r'\1‘', t).replace("'", '’')
        return t
    def inline(t):
        t = typeset(H.escape(t, quote=False))
        t = re.sub(r'\[([^\]]+)\]\(([^)\s]+)\)', lambda m: f'<a href="{m.group(2)}">{m.group(1)}</a>', t)
        t = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', t)
        return re.sub(r'\*(.+?)\*', r'<em>\1</em>', t)
    ESSAYS = []
    for f in sorted((HERE/'writing').glob('*.md')):
        raw = f.read_text()
        assert '—' not in raw and '–' not in raw, f'{f.name}: no em or en dashes (HANDOFF.md, content rules)'
        fm, body = re.match(r'---\n(.*?)\n---\n(.*)', raw, re.S).groups()
        e = dict(l.split(': ', 1) for l in fm.strip().split('\n'))
        blocks = [b.strip() for b in re.split(r'\n\s*\n', body) if b.strip()]
        out = []
        for b in blocks:
            if b.startswith('## '): out.append(f'<h2>{inline(b[3:])}</h2>')
            else: out.append(('<p class="lead">' if not out else '<p>') + inline(' '.join(b.split())) + '</p>')
        words = len(re.sub(r'[#*\[\]()]', ' ', body).split())
        d = DT.date.fromisoformat(e['date'])
        e.update(slug=f.stem, html=out, words=words, mins=max(1, round(words/230)), when=f'{d:%B} {d.day}, {d.year}',
                 title=typeset(e['title']), deck=typeset(e['deck']), description=typeset(e['description']))
        ESSAYS.append(e)
    ESSAYS.sort(key=lambda e: e['date'], reverse=True)
    WEB_PERSON = {"@id":"https://sorenford.com/#website"}
    def byline(e, who=True):
        return (f'<p class="byline">{"<b>Soren Ford</b>" if who else ""}<time datetime="{e["date"]}">{e["when"]}</time><span>{e["mins"]} minute read</span></p>')
    def essay_frame(page, url, title, ogtitle, desc, ogtype='article'):
        """turns the case study frame into a writing page: its own URLs, the site's share image, the feed, and Writing as the way back"""
        page = page.replace('<meta property="og:title" content="%%TITLE%%, a case study by Soren Ford">', f'<meta property="og:title" content="{H.escape(ogtitle)}">')
        page = page.replace('<meta property="og:type" content="article">', f'<meta property="og:type" content="{ogtype}">')
        page = page.replace('https://sorenford.com/work/%%SLUG%%/', url)
        page = page.replace('<meta property="og:image" content="https://sorenford.com/media/work/%%POSTER%%">',
                            '<meta property="og:image" content="https://sorenford.com/og.png?v=3">\n<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">\n'
                            '<link rel="alternate" type="application/rss+xml" title="Writing by Soren Ford" href="https://sorenford.com/writing/feed.xml">')
        page = page.replace('<a class="nav-back" href="/work/">', '<a class="nav-back" href="/writing/">').replace('<span>Work</span>', '<span>Writing</span>', 1)
        page = page.replace('<a href="/work/">All work</a>', '<a href="/writing/">All writing</a> &middot; <a href="/work/">Work</a>')
        return page.replace('%%TITLE%%', title).replace('%%DESC%%', desc)
    for i, e in enumerate(ESSAYS):
        url = f'https://sorenford.com/writing/{e["slug"]}/'
        # the close: the next essay when there is one, otherwise the work
        nx = ESSAYS[(i+1) % len(ESSAYS)] if len(ESSAYS) > 1 else None
        nxt = (f'/writing/{nx["slug"]}/', nx['title'], nx['deck']) if nx else ('/work/', 'Work', 'An event platform, a content dashboard, a WordPress plugin, and the redesign of a live business assessment.')
        art = {"@type":"Article","@id":url+'#article',"headline":H.unescape(e['title']),"description":e['description'],"url":url,"mainEntityOfPage":url,
               "datePublished":e['date']+'T09:00:00-06:00',"dateModified":e.get('updated', e['date'])+'T09:00:00-06:00',"author":PERSON,"publisher":PERSON,
               "image":"https://sorenford.com/og.png","wordCount":e['words'],"inLanguage":"en-US","isPartOf":WEB_PERSON}
        ld = jsonld([art, crumbs(('Home','https://sorenford.com/'),('Writing','https://sorenford.com/writing/'),(H.unescape(e['title']),url))])
        main = (f'<main id="top" tabindex="-1" data-mark="{e.get("mark","lines")}">\n    <section class="case-top essay-top wrap">\n      <h1>{e["title"]}</h1>\n'
                f'      <p class="deck">{e["deck"]}</p>\n      {byline(e)}\n    </section>\n\n    <article class="case-body essay-body wrap">\n'
                + '\n'.join('      '+b for b in e['html']) + '\n    </article>\n\n'
                f'    <nav class="case-next wrap" aria-label="Read next">\n      <a href="{nxt[0]}">{nxt[1]}{ARR}</a>\n      <p>{nxt[2]}</p>\n    </nav>\n'
                '%%LOOKS%%\n    <footer class="foot wrap">\n      <span>&copy; 2026 Soren Ford. Salt Lake City, Utah.</span>\n'
                '      <span><a href="/writing/">All writing</a> &middot; <a href="/work/">Work</a> &middot; <a href="mailto:sorenfrd@gmail.com">sorenfrd@gmail.com</a> &middot; <a href="/privacy/">Privacy</a></span>\n    </footer>\n  </main>')
        page = re.sub(r'<main id="top".*?</main>', lambda m: main, essay_frame(tpl, url, e['title'], H.unescape(e['title']), e['description']), flags=re.S)
        page = page.replace('%%LOOKS%%', LOOKS).replace('%%JSONLD%%', ld).replace('<meta property="og:type" content="article">',
               f'<meta property="og:type" content="article">\n<meta property="article:published_time" content="{e["date"]}T09:00:00-06:00">\n<meta property="article:author" content="https://sorenford.com/">')
        page = page.replace('%%SLUG%%', e['slug'])
        assert '%%' not in page, e['slug']
        d = OUT.parent/'writing'/e['slug']; d.mkdir(parents=True, exist_ok=True)
        (d/'index.html').write_text(minify(page))
        print('wrote', d/'index.html')
    if ESSAYS:
        rows = ''.join(f'\n      <li class="essay-item"><a href="/writing/{e["slug"]}/"><div><h2>{e["title"]}</h2><p>{e["deck"]}</p></div>{byline(e, False)}</a></li>' for e in ESSAYS)
        main = ('<main id="top" tabindex="-1" data-mark="lines">\n    <section class="case-top work-top wrap">\n      <h1>Writing</h1>\n'
                '      <p class="deck">Long essays on software, operations and the people who answer for both.</p>\n'
                '    </section>\n    <ol class="essay-list wrap" reversed>' + rows + '\n    </ol>\n'
                '%%LOOKS%%\n    <footer class="foot wrap">\n      <span>&copy; 2026 Soren Ford. Salt Lake City, Utah.</span>\n'
                '      <span><a href="/">Home</a> &middot; <a href="/work/">Work</a> &middot; <a href="/#contact">Say hello</a> &middot; <a href="mailto:sorenfrd@gmail.com">sorenfrd@gmail.com</a> &middot; <a href="/privacy/">Privacy</a></span>\n    </footer>\n  </main>')
        url = 'https://sorenford.com/writing/'
        ld = jsonld([{"@type":"CollectionPage","@id":url,"url":url,"name":"Writing | Soren Ford","isPartOf":WEB_PERSON,"author":PERSON,
                      "hasPart":[{"@id":f'{url}{e["slug"]}/#article'} for e in ESSAYS]},
                     crumbs(('Home','https://sorenford.com/'),('Writing',url))])
        page = re.sub(r'<main id="top".*?</main>', lambda m: main, essay_frame(tpl, url, 'Writing', 'Writing by Soren Ford',
                      'Essays by Soren Ford on building software, AI agents and running the operations around them.', 'website'), flags=re.S)
        page = page.replace('<a class="nav-back" href="/writing/">', '<a class="nav-back" href="/">').replace('<span>Writing</span>', '<span>Home</span>', 1)
        page = page.replace('%%LOOKS%%', LOOKS).replace('%%JSONLD%%', ld)
        assert '%%' not in page
        (OUT.parent/'writing'/'index.html').write_text(minify(page))
        print('wrote', OUT.parent/'writing'/'index.html')
        # the feed, for readers and for anything that indexes writing
        items = ''.join(f'\n<item><title>{H.escape(H.unescape(e["title"]))}</title><link>https://sorenford.com/writing/{e["slug"]}/</link>'
                        f'<guid>https://sorenford.com/writing/{e["slug"]}/</guid><pubDate>{DT.datetime.fromisoformat(e["date"]+"T09:00:00-06:00"):%a, %d %b %Y %H:%M:%S %z}</pubDate>'
                        f'<description>{H.escape(e["description"])}</description></item>' for e in ESSAYS)
        (OUT.parent/'writing'/'feed.xml').write_text('<?xml version="1.0" encoding="utf-8"?>\n<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom"><channel>'
            '<title>Writing by Soren Ford</title><link>https://sorenford.com/writing/</link><description>Long essays on software, operations and the people who answer for both.</description>'
            '<language>en-us</language><atom:link href="https://sorenford.com/writing/feed.xml" rel="self" type="application/rss+xml"/>' + items + '\n</channel></rss>\n')
        print('wrote', OUT.parent/'writing'/'feed.xml')

    # the privacy page: src/privacy.md, same header and Markdown as an essay, set in the essay frame
    raw = (HERE/'privacy.md').read_text()
    assert '—' not in raw and '–' not in raw, 'privacy.md: no em or en dashes (HANDOFF.md, content rules)'
    fm, body = re.match(r'---\n(.*?)\n---\n(.*)', raw, re.S).groups()
    p = dict(l.split(': ', 1) for l in fm.strip().split('\n'))
    blocks = [b.strip() for b in re.split(r'\n\s*\n', body) if b.strip()]
    out = [f'<h2>{inline(b[3:])}</h2>' if b.startswith('## ') else ('<p class="lead">' if i == 0 else '<p>') + inline(' '.join(b.split())) + '</p>'
           for i, b in enumerate(blocks)]
    d = DT.date.fromisoformat(p['updated'])
    url = 'https://sorenford.com/privacy/'
    ld = jsonld([{"@type":"WebPage","@id":url,"url":url,"name":"Privacy | Soren Ford","description":p['description'],
                  "dateModified":p['updated']+'T09:00:00-06:00',"isPartOf":WEB_PERSON,"about":PERSON},
                 crumbs(('Home','https://sorenford.com/'),('Privacy',url))])
    main = ('<main id="top" tabindex="-1" data-mark="lines">\n    <section class="case-top essay-top wrap">\n      <h1>Privacy</h1>\n'
            f'      <p class="byline"><span>Last updated <time datetime="{p["updated"]}">{d:%B} {d.day}, {d.year}</time></span></p>\n    </section>\n\n'
            '    <article class="case-body essay-body wrap">\n' + '\n'.join('      '+b for b in out) + '\n    </article>\n'
            '%%LOOKS%%\n    <footer class="foot wrap">\n      <span>&copy; 2026 Soren Ford. Salt Lake City, Utah.</span>\n'
            '      <span><a href="/">Home</a> &middot; <a href="/work/">Work</a> &middot; <a href="/writing/">Writing</a> &middot; <a href="mailto:sorenfrd@gmail.com">sorenfrd@gmail.com</a></span>\n    </footer>\n  </main>')
    page = re.sub(r'<main id="top".*?</main>', lambda m: main,
                  essay_frame(tpl, url, 'Privacy', 'Privacy | Soren Ford', p['description'], ogtype='website'), flags=re.S)
    page = page.replace('<a class="nav-back" href="/writing/">', '<a class="nav-back" href="/">').replace('<span>Writing</span>', '<span>Home</span>', 1)
    page = page.replace('%%LOOKS%%', LOOKS).replace('%%JSONLD%%', ld).replace('%%SLUG%%', 'privacy')
    assert '%%' not in page, 'privacy'
    (OUT.parent/'privacy').mkdir(exist_ok=True)
    (OUT.parent/'privacy'/'index.html').write_text(minify(page))
    print('wrote', OUT.parent/'privacy'/'index.html')
print('wrote', OUT)
