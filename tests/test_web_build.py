"""The site's build output (web/dist), as it is deployed to production: one page per route, themed, self-hosted; the
sitemap's pages are open to search engines and every other page is noindex.

Expected pages come from build.py's JSON (site/data/catalog.json and docs.json), so a track, doc or lesson
the new site forgets to generate, or a page it makes that no route expects, fails here.

Usage: python3 build.py && (cd web && npm run build) && python3 tests/test_web_build.py
"""
import json, os, re, sys
from html.parser import HTMLParser
from pages_server import headers, resolve, rules

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, 'site', 'data')
DIST = os.path.join(ROOT, 'web', 'dist')
fails = []
fail = fails.append

if not os.path.isfile(os.path.join(DIST, 'index.html')):
    sys.exit('web/dist/index.html is missing: run `npm run build` in web/ first')

cat = json.load(open(os.path.join(DATA, 'catalog.json'), encoding='utf-8'))
docs = json.load(open(os.path.join(DATA, 'docs.json'), encoding='utf-8'))
base = (cat.get('site') or {}).get('url', '').rstrip('/')
plat = {p['id']: p.get('theme', 'hub') for p in cat['platforms']}

# path -> expected data-brand
expected = {'/': 'hub', '/about/': 'hub', '/reviews/': 'hub', '/docs/': 'hub', '/lessons/': 'hub'}
for d in docs:
    expected[f"/docs/{d['id']}/"] = plat.get(d['platform'], 'hub')
for l in cat.get('lessons', []):
    expected[f"/lessons/{l['id']}/"] = plat.get(l.get('platform'), 'hub')
for t in cat['tracks']:
    th = t.get('theme') or 'hub'
    expected[f"/{t['id']}/"] = th
    expected[f"/{t['id']}/docs/"] = th
    if t.get('status') == 'ready':
        for v in ('pack', 'drill', 'weak'):
            expected[f"/{t['id']}/{v}/"] = th
        for e in t['exams']:
            expected[f"/{t['id']}/exam/{e['n']}/"] = th
            expected[f"/{t['id']}/review/{e['n']}/"] = th
            expected[f"/{t['id']}/pack/{e['n']}/"] = th
        for v in ('exam/sim', 'review/sim', 'pack/sim', 'attempt'):  # served for every s<k> and <i> by _redirects
            expected[f"/{t['id']}/{v}/"] = th

# every route type is covered by at least one ready track, one planned track, one doc and one lesson
ready = [t for t in cat['tracks'] if t.get('status') == 'ready']
planned = [t for t in cat['tracks'] if t.get('status') != 'ready']
if not (ready and planned and docs and cat.get('lessons')):
    fail('fixture: catalog needs a ready track, a planned track, a doc and a lesson')

built = set()
for dirpath, _, files in os.walk(DIST):
    rel = os.path.relpath(dirpath, DIST).replace(os.sep, '/')
    if rel.split('/')[0] in ('data', 'fonts', '_astro'):
        continue
    if 'index.html' in files:
        built.add('/' if rel == '.' else f'/{rel}/')
for p in sorted(set(expected) - built):
    fail(f'missing page {p}')
for p in sorted(built - set(expected)):
    fail(f'unexpected page {p}')


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.title, self.in_title, self.meta, self.links, self.body, self.html, self.scripts = '', False, {}, [], {}, {}, []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == 'title':
            self.in_title = True
        elif tag == 'meta' and (a.get('name') or a.get('property')):
            self.meta[a.get('name') or a['property']] = a.get('content', '')
        elif tag == 'link':
            self.links.append(a)
        elif tag == 'body':
            self.body = a
        elif tag == 'html':
            self.html = a
        elif tag == 'script' and a.get('src'):
            self.scripts.append(a['src'])

    def handle_endtag(self, tag):
        if tag == 'title':
            self.in_title = False

    def handle_data(self, data):
        if self.in_title:
            self.title += data


EXTERNAL = re.compile(r'^(https?:)?//')
# the public, indexable pages (step 3, #64): each has its own title, description and preview, and is in sitemap.xml
indexable = {'/', '/about/', '/docs/', '/lessons/'} | {f"/docs/{d['id']}/" for d in docs} \
    | {f"/lessons/{l['id']}/" for l in cat.get('lessons', [])} | {p for t in cat['tracks'] for p in (f"/{t['id']}/", f"/{t['id']}/docs/")}
seen_title, seen_desc, pages = {}, {}, {}
for path in sorted(expected.keys() & built) + ['404']:
    f = os.path.join(DIST, '404.html') if path == '404' else os.path.join(DIST, path.strip('/'), 'index.html')
    if not os.path.isfile(f):
        fail(f'{path}: no file')
        continue
    text = open(f, encoding='utf-8').read()
    p = Page()
    p.feed(text)
    where = path
    if not p.title.strip():
        fail(f'{where}: empty <title>')
    if p.meta.get('robots') != (None if path in indexable else 'noindex'):
        fail(f"{where}: robots tag is {p.meta.get('robots')!r}, and the page is {'' if path in indexable else 'not '}in the sitemap")
    if p.html.get('lang') != 'en':
        fail(f'{where}: <html lang> is {p.html.get("lang")!r}, expected en (the static HTML renders English)')
    if path != '404':
        canon = [l.get('href') for l in p.links if l.get('rel') == 'canonical']
        if canon != [base + path]:
            fail(f'{where}: canonical {canon}, expected {[base + path]}')
        if p.body.get('data-brand') != expected[path]:
            fail(f'{where}: data-brand {p.body.get("data-brand")!r}, expected {expected[path]!r}')
    for src in p.scripts:
        if EXTERNAL.match(src):
            fail(f'{where}: external script {src}')
    for l in p.links:
        if l.get('rel') in ('stylesheet', 'preload', 'modulepreload') and EXTERNAL.match(l.get('href', '')):
            fail(f'{where}: external {l.get("rel")} {l.get("href")}')
    if 'data-i18n="foot"' not in text or 'Not affiliated' not in text:
        fail(f'{where}: footer disclaimer missing')
    if 'bf-theme' not in text:
        fail(f'{where}: no inline theme script (bf-theme) before first paint')
    if path in indexable:
        pages[path] = text
        desc = p.meta.get('description', '').strip()
        if not desc:
            fail(f'{where}: empty description')
        for seen, val, what in ((seen_title, p.title.strip(), 'title'), (seen_desc, desc, 'description')):
            if val in seen:
                fail(f'{where}: same {what} as {seen[val]}: {val!r}')
            seen.setdefault(val, path)
        if p.meta.get('og:url') != base + path:
            fail(f'{where}: og:url {p.meta.get("og:url")!r}')
        if p.meta.get('og:title') != p.title or p.meta.get('og:description') != desc:
            fail(f'{where}: og:title/og:description differ from <title>/description')
        img = p.meta.get('og:image', '')
        if not img.startswith(base + '/') or not os.path.isfile(os.path.join(DIST, img[len(base) + 1:])):
            fail(f'{where}: og:image {img!r} is not a file in web/dist')
        if p.meta.get('twitter:card') != 'summary_large_image' or p.meta.get('twitter:image') != img:
            fail(f'{where}: twitter card tags missing or different from og:image')

# sitemap.xml lists exactly the indexable pages; robots.txt points at it
sm = os.path.join(DIST, 'sitemap.xml')
locs = re.findall(r'<loc>([^<]+)</loc>', open(sm, encoding='utf-8').read()) if os.path.isfile(sm) else []
if not locs:
    fail('web/dist/sitemap.xml is missing or empty')
elif sorted(locs) != sorted(base + x for x in indexable):
    fail(f'sitemap.xml: missing {sorted({base + x for x in indexable} - set(locs))[:5]}, extra {sorted(set(locs) - {base + x for x in indexable})[:5]}')
rb = os.path.join(DIST, 'robots.txt')
if not os.path.isfile(rb) or f'Sitemap: {base}/sitemap.xml' not in open(rb, encoding='utf-8').read():
    fail('robots.txt is missing or does not name the sitemap')


# content reads with JavaScript off: what each page is about is in its HTML, not added by a script
def has(path, needle, what):
    import html as H
    if path in pages and needle not in pages[path] and H.escape(needle, quote=False) not in pages[path]:
        fail(f'{path}: {what} {needle[:60]!r} not in the HTML')


for t in cat['tracks']:
    has('/', f'href="/{t["id"]}/"', 'link to track')
    has(f"/{t['id']}/", t['name'], 'track name')
    for x in t.get('facts') or []:
        has(f"/{t['id']}/", x, 'fact')
    for e in t.get('exams') or []:
        has(f"/{t['id']}/", f'href="/{t["id"]}/exam/{e["n"]}/"', 'exam link')
        has(f"/{t['id']}/", e['title'], 'exam title')
for d in docs:
    has('/docs/', f'href="/docs/{d["id"]}/"', 'link to doc')
    for s in d['sections']:
        has(f"/docs/{d['id']}/", f'id="{s["id"]}"', 'section anchor')
        has(f"/docs/{d['id']}/", s['title'], 'section title')
for l in cat.get('lessons', []):
    has('/lessons/', f'href="/lessons/{l["id"]}/"', 'link to lesson')
    page = f"/lessons/{l['id']}/"
    if not os.path.isfile(os.path.join(DIST, 'lessons', f"{l['id']}.js")):
        fail(f"{page}: lessons/{l['id']}.js is not in web/dist")
    elif open(os.path.join(DIST, 'lessons', f"{l['id']}.js"), 'rb').read() != open(os.path.join(ROOT, 'content', 'lessons', l['id'], 'lesson.js'), 'rb').read():
        fail(f"{page}: lessons/{l['id']}.js differs from content/lessons/{l['id']}/lesson.js")
    has(page, l['summary'], 'summary')
    for x in [c['text'] for c in l['challenges']] + l['takeaways']:
        x = re.sub(r'`([^`]+)`', r'<code>\1</code>', re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', x.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;').replace('"', '&quot;').replace("'", '&#39;')))
        has(page, x, 'objective or takeaway')
has('/about/', 'About Badgefier', 'about text')
has('/about/', 'Sobre o Badgefier', 'about text in Portuguese')
for path, text in pages.items():
    if re.search(r'<div class="toolbar" data-filters=[^>]*>', text) and not re.search(r'<div class="toolbar" data-filters="\w+" hidden', text):
        fail(f'{path}: filter toolbar not hidden for readers without JavaScript')

# fonts: every @font-face url resolves inside dist, and no CSS loads from another host
css = ''
for dirpath, _, files in os.walk(DIST):
    for n in files:
        if n.endswith('.css'):
            css += open(os.path.join(dirpath, n), encoding='utf-8').read()
font_urls = re.findall(r'url\(["\']?([^)"\']+\.woff2)', css + open(os.path.join(DIST, 'index.html'), encoding='utf-8').read())
if not font_urls:
    fail('no @font-face woff2 urls found')
for u in set(font_urls):
    if EXTERNAL.match(u):
        fail(f'font from another host: {u}')
    elif not os.path.isfile(os.path.join(DIST, u.lstrip('/'))):
        fail(f'font {u} is not in web/dist')
if re.search(r'@import\s+url\(["\']?https?:', css):
    fail('CSS imports from another host')

# Cloudflare headers
hdr = os.path.join(DIST, '_headers')
htext = open(hdr, encoding='utf-8').read() if os.path.isfile(hdr) else ''


def sent(path, text=htext):
    """The headers Cloudflare adds to a path (names in lower case); a later block wins."""
    return {k.lower(): v for rx, hs in headers(text) if rx.match(path) for k, v in hs.items()}


for path in ('/', '/dp700/', '/docs/', '/sitemap.xml'):
    if 'x-robots-tag' in sent(path):
        fail(f'_headers keeps {path} out of search engines')
    if sent(path).get('x-content-type-options') != 'nosniff' or 'cache-control' in sent(path):
        fail(f'_headers for {path}: {sent(path)}')
if not re.search(r'^https://badgefier\.pages\.dev/\*\n\s+X-Robots-Tag: noindex$', htext, re.M):
    fail('_headers: badgefier.pages.dev, the copy of badgefier.com, has no X-Robots-Tag: noindex')
for path, cache in (('/_astro/x.js', 'public, max-age=31536000, immutable'), ('/fonts/x.woff2', 'public, max-age=31536000, immutable'),
                    ('/data/catalog.json', 'public, max-age=300, must-revalidate'), ('/lessons/x.js', 'public, max-age=300, must-revalidate')):
    if sent(path).get('cache-control') != cache:
        fail(f"_headers: {path} is cached {sent(path).get('cache-control')!r}, want {cache!r}")
if 'cache-control' in sent('/lessons/scd-types/'):
    fail('_headers: lesson pages are cached like their scripts')
# old /p/ pages: clears the 301s the old site left in browsers. Any other value would delete saved progress.
if sent('/p/dp700').get('clear-site-data') != '"cache"' or sent('/p/dp700').get('cache-control') != 'no-store':
    fail(f"_headers for /p/*: {sent('/p/dp700')}")
if [v for _, hs in headers(htext) for k, v in hs.items() if k.lower() == 'clear-site-data' and v != '"cache"'] or 'clear-site-data' in sent('/dp700/'):
    fail('_headers: Clear-Site-Data may only be "cache", and only on /p/*')
# _redirects: simulations and attempts, any number, reach their track's page; rules win over files, so none may
# match a page that exists under its own address; Cloudflare Pages takes at most 100 rules with placeholders
rd = os.path.join(DIST, '_redirects')
rs = rules(open(rd, encoding='utf-8').read()) if os.path.isfile(rd) else []
if not 0 < len(rs) <= 100:
    fail(f'_redirects has {len(rs)} rules')
for t in ready:
    b = f"/{t['id']}"
    for ask, want in ((f'{b}/exam/s1/', f'{b}/exam/sim/'), (f'{b}/exam/s250/', f'{b}/exam/sim/'), (f'{b}/review/s3/', f'{b}/review/sim/'), (f'{b}/pack/s2/', f'{b}/pack/sim/'),
                      (f'{b}/attempt/1/', f'{b}/attempt/'), (f'{b}/attempt/99/', f'{b}/attempt/')):
        if resolve(rs, ask) != (want, 200) or want not in built:
            fail(f'{ask} is served {resolve(rs, ask)}, want {want} with status 200')
        if resolve(rs, ask.rstrip('/')) != (ask, 301):
            fail(f"{ask.rstrip('/')} does not redirect to {ask}")
for p in sorted(built):
    hit = resolve(rs, p)
    if hit and hit != (p, 200):
        fail(f'_redirects hides the page {p}: {hit}')

# study.json: Study and Try links for every question topic, each to a page that exists
for t in ready:
    f = os.path.join(DIST, t['id'], 'study.json')
    links = json.load(open(f, encoding='utf-8')) if os.path.isfile(f) else {}
    if set(links) != set(t.get('topics') or {}):
        fail(f"/{t['id']}/study.json is missing or its topics differ from the catalog's")
    for u, _ in [x for v in links.values() for x in v['s'] + v['l']]:
        if u.split('#')[0] not in built:
            fail(f"/{t['id']}/study.json links to {u}, which is not a page")

# runtime data is shipped beside the pages (later steps fetch exams and keys from /data/)
for rel in ('data/catalog.json', 'data/docs.json', f"data/{ready[0]['id']}/exam1.json"):
    if not os.path.isfile(os.path.join(DIST, rel)):
        fail(f'{rel} is not in web/dist')

for f in fails:
    print('FAIL', f)
print(f'web build: {len(built)} pages,', 'FAILED' if fails else 'ok')
sys.exit(1 if fails else 0)
