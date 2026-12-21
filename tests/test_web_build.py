"""The new site's build output (web/dist): one page per route, each noindex, themed, self-hosted.

Expected pages come from build.py's JSON (site/data/catalog.json and docs.json), so a track, doc or lesson
the new site forgets to generate, or a page it makes that no route expects, fails here.

Usage: python3 build.py && (cd web && npm run build) && python3 tests/test_web_build.py
"""
import json, os, re, sys
from html.parser import HTMLParser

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
        expected[f"/{t['id']}/exam/s1/"] = th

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
        elif tag == 'meta' and a.get('name'):
            self.meta[a['name']] = a.get('content', '')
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
    if p.meta.get('robots') != 'noindex':
        fail(f'{where}: no <meta name="robots" content="noindex">')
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

# Cloudflare headers: the whole preview is noindex
hdr = os.path.join(DIST, '_headers')
if not os.path.isfile(hdr):
    fail('web/dist/_headers is missing')
else:
    h = open(hdr, encoding='utf-8').read()
    if not re.search(r'^/\*\s*\n(?:[ \t]+.*\n)*?[ \t]+X-Robots-Tag:\s*noindex', h, re.M):
        fail('_headers has no X-Robots-Tag: noindex under /*')
if os.path.exists(os.path.join(DIST, '_redirects')):
    fail('web/dist/_redirects exists: the new site has no redirects until the cutover (#68)')

# runtime data is shipped beside the pages (later steps fetch exams and keys from /data/)
for rel in ('data/catalog.json', 'data/docs.json', f"data/{ready[0]['id']}/exam1.json"):
    if not os.path.isfile(os.path.join(DIST, rel)):
        fail(f'{rel} is not in web/dist')

for f in fails:
    print('FAIL', f)
print(f'web build: {len(built)} pages,', 'FAILED' if fails else 'ok')
sys.exit(1 if fails else 0)
