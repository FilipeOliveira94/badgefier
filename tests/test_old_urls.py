"""Every address the old site had, and the page it leads to now (#68). One list, checked against a server:

- paths (short links, /p/..., /docs-index, /index.html): the exact redirect, and that the chain ends on a 200 page;
- hash links (/#dp700-exam-3): the home page's own legacyPath() for every form and track, then one real visit of each
  form, by address and by a click on the open home page;
- the endless loop: a browser that opened /dp700/ on the old site keeps its 301 to /p/dp700; going back there must
  still end on /dp700/ with saved data intact, and again after a rollback to the old site.

Usage: python3 tests/test_old_urls.py                       web/dist on a local server (after the web build)
       python3 tests/test_old_urls.py --base <URL> [--wait]  a deploy; --wait: first until it serves this build
       --engines chromium,webkit                            browsers for the loop check (default chromium)
"""
import argparse, http.client, json, os, re, sys, tempfile, time
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import urljoin, urlsplit
from playwright.sync_api import sync_playwright
from pages_server import rules, serve

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIST = os.path.join(ROOT, 'web', 'dist')
load = lambda n: json.load(open(os.path.join(DIST, 'data', n), encoding='utf-8'))
cat, docs = load('catalog.json'), load('docs.json')
tracks, lessons = cat['tracks'], [l['id'] for l in cat['lessons']]
ready = {t['id']: len(t['exams']) for t in tracks if t.get('status') == 'ready'}
fails = []
fail = fails.append

# ---------- the list: old address -> (status, new address) ----------
PATHS = {'/docs-index': (301, '/docs/'), '/docs-index/': (301, '/docs/'), '/index.html': (308, '/'),
         '/p': (301, '/'), '/p/': (301, '/'), '/p/index': (301, '/'), '/p/index.html': (301, '/')}
for old, new in [(t['id'], f"/{t['id']}/") for t in tracks] + [(f"doc-{d['id']}", f"/docs/{d['id']}/") for d in docs] \
        + [(f'lesson-{l}', f'/lessons/{l}/') for l in lessons]:
    PATHS.update({f'/p/{old}{end}': (301, new) for end in ('', '.html', '/')})
PATHS.update({f"/{t['id']}": (308, f"/{t['id']}/") for t in tracks})  # /<track>/ was a short link and is now the page

HASHES = {'': None, 'home': None, 'nope': None, 'vends': None, '%': None, 'doc-': None, 'exam-': None,
          'about': '/about/', 'docs': '/docs/', 'lessons': '/lessons/', 'reviews': '/reviews/',
          'exam-1': '/dp700/exam/1/', 'exam-9': '/dp700/'}
for d in docs:
    HASHES[f"doc-{d['id']}"] = f"/docs/{d['id']}/"
    HASHES.update({f"doc-{d['id']}--{s['id']}": f"/docs/{d['id']}/#{s['id']}" for s in d['sections']})
HASHES.update({f'lesson-{l}': f'/lessons/{l}/' for l in lessons})
for t in tracks:
    i, b = t['id'], f"/{t['id']}/"
    HASHES.update({i: b, f'{i}-docs': b + 'docs/', f'{i}-other': b})
    if i not in ready:
        HASHES.update({f'{i}-{x}': b for x in ('exam-1', 'review-1', 'pack', 'drill', 'weak', 'attempt-1', 'exam-s1', 'notes')})
        continue
    n = ready[i]
    for v in ('exam', 'review', 'pack'):
        HASHES.update({f'{i}-{v}-{k}': f'{b}{v}/{k}/' for k in [*range(1, n + 1), 's1', 's250']})
        HASHES.update({f'{i}-{v}-0{n}': f'{b}{v}/{n}/', f'{i}-{v}-{n + 1}': b, f'{i}-{v}-0': b, f'{i}-{v}-s0': b})
    HASHES.update({f'{i}-{v}': f'{b}{v}/' for v in ('pack', 'drill', 'weak')})
    HASHES.update({f'{i}-attempt-1': b + 'attempt/1/', f'{i}-attempt-99': b + 'attempt/99/', f'{i}-attempt-0': b,
                   f'{i}-notes': b + 'docs/', f'{i}-notes-alm': b + 'docs/',
                   f'{i}-lab-windows': '/lessons/stream-windows/', f'{i}-lab-access': '/lessons/fabric-access/'})
# one real visit per form
r, d0 = next(iter(ready)) if 'dp700' not in ready else 'dp700', docs[0]
planned = next(t['id'] for t in tracks if t['id'] not in ready)
VISIT = ['about', 'docs', 'lessons', 'reviews', 'exam-1', f"doc-{d0['id']}", f"doc-{d0['id']}--{d0['sections'][-1]['id']}", f'lesson-{lessons[0]}',
         r, f'{r}-docs', f'{r}-exam-2', f'{r}-exam-s1', f'{r}-review-2', f'{r}-review-s1', f'{r}-pack', f'{r}-pack-2', f'{r}-pack-s1',
         f'{r}-attempt-1', f'{r}-drill', f'{r}-weak', f'{r}-notes-alm', f'{r}-lab-windows', f'{r}-lab-access', f'{r}-exam-{ready[r] + 1}',
         planned, f'{planned}-docs', f'{planned}-exam-1', 'home', 'nope']


# ---------- paths ----------
def get(base, path):
    """(status, Location as a path, headers, body) without following redirects."""
    u = urlsplit(base)
    c = (http.client.HTTPSConnection if u.scheme == 'https' else http.client.HTTPConnection)(u.netloc, timeout=30)
    c.request('GET', path, headers={'User-Agent': 'Mozilla/5.0 (compatible; badgefier-tests)'})
    res = c.getresponse()
    body, to = res.read(), res.getheader('Location')
    c.close()
    if to:
        full = urlsplit(urljoin(base + path, to))
        to = (full.path or '/') if full.netloc == u.netloc else to
    return res.status, to, res.headers, body


def check_path(base, old, want):
    for _ in range(3):  # a busy network must not read as a broken redirect
        try:
            status, to, h, _ = get(base, old)
            end = get(base, want[1])[0]
            break
        except OSError as e:
            status, to, h, end = str(e), None, {}, None
    if (status, to) != want:
        fail(f'{old}: got {status} {to}, want {want[0]} {want[1]}')
    elif end != 200:
        fail(f'{old}: its target {want[1]} answers {end}')
    if old.startswith('/p/') and (h.get('Clear-Site-Data') != '"cache"' or h.get('Cache-Control') != 'no-store'):
        fail(f"{old}: Clear-Site-Data {h.get('Clear-Site-Data')!r}, Cache-Control {h.get('Cache-Control')!r}")


# ---------- hash links ----------
def check_hashes(p, base):
    b = p.chromium.launch()
    page = b.new_page()
    page.goto(base + '/')
    got = page.evaluate("""([hs]) => { const src = [...document.scripts].map(s => s.textContent).find(s => s.includes('function legacyPath'));
        const tracks = JSON.parse(src.match(/\\}\\)\\((\\{.*\\})\\);/)[1]); return hs.map(h => legacyPath('#' + h, tracks)); }""", [list(HASHES)])
    for (h, want), g in zip(HASHES.items(), got):
        if g != want:
            fail(f'/#{h}: goes to {g}, want {want}')
    for h in VISIT:
        want = base + (HASHES[h] or f'/#{h}')
        for how in ('address', 'click'):
            page.goto('about:blank')
            if how == 'address':
                page.goto(f'{base}/#{h}')
            else:
                page.goto(base + '/')
                page.evaluate('h => { location.hash = h }', h)
            try:
                page.wait_for_url(want, timeout=10000)
                page.wait_for_selector('main', timeout=10000)
                if page.title().startswith('Page not found'):
                    fail(f'/#{h} by {how}: {page.url} is a 404 page')
            except Exception:
                fail(f'/#{h} by {how}: ended on {page.url}, want {want}')
    # /index.html#... was the app's full address
    page.goto(f'{base}/index.html#{r}-exam-1')
    try:
        page.wait_for_url(f'{base}/{r}/exam/1/', timeout=10000)
    except Exception:
        fail(f'/index.html#{r}-exam-1: ended on {page.url}')
    b.close()


# ---------- redirects the browser kept from the old site ----------
OLD_RULES = rules(f'/{r} /p/{r} 301\n/{r}/ /p/{r} 301\n/p/{r} /p/{r}.html 200')


def check_loop(p, engine):
    """Local only: the same origin serves the old site's redirects, then this build, then the old ones again (rollback)."""
    old_dir = tempfile.mkdtemp()
    os.mkdir(os.path.join(old_dir, 'p'))
    for name in ('index.html', os.path.join('p', r + '.html')):
        open(os.path.join(old_dir, name), 'w').write('<!DOCTYPE html><title>old</title><h1>old site</h1>')
    srv, base = serve(DIST)
    h = srv.RequestHandlerClass.func
    new = (h.rules, h.headers_for)
    here = [DIST]
    srv.RequestHandlerClass = lambda *a: h(*a, directory=here[0])

    def deploy(old):
        here[0] = old_dir if old else DIST
        h.rules, h.headers_for = (OLD_RULES, []) if old else new

    c = getattr(p, engine).launch_persistent_context(tempfile.mkdtemp())
    page = c.pages[0] if c.pages else c.new_page()

    def visit(path, end, when):
        try:
            page.goto('about:blank')
            page.goto(base + path, timeout=15000)
            if page.url != base + end:
                fail(f'{engine}, {when}: {path} ends on {page.url[len(base):]}, want {end}')
            if page.evaluate("localStorage.getItem('bf-probe')") != '[1]':
                fail(f'{engine}, {when}: {path} lost saved data')
        except Exception as e:
            fail(f'{engine}, {when}: {path}: {str(e).splitlines()[0]}')

    deploy(old=True)
    page.goto(f'{base}/{r}/')  # the 301 is now in the browser's cache
    if not page.url.endswith(f'/p/{r}'):
        fail(f'loop check, {engine}: the old site did not redirect ({page.url})')
    page.evaluate("localStorage.setItem('bf-probe', '[1]')")
    deploy(old=False)
    for path in (f'/{r}/', f'/{r}', f'/p/{r}', f'/{r}/'):
        visit(path, f'/{r}/', 'after the switch')
    deploy(old=True)
    for path in (f'/p/{r}', f'/{r}/'):
        visit(path, f'/p/{r}', 'after a rollback')
    c.close()
    srv.shutdown()


def wait_live(base):
    """Until `base` serves this build: the home page names the same hashed files as web/dist."""
    files = lambda text: sorted(set(re.findall(r'/_astro/[\w.-]+', text)))
    want, end = files(open(os.path.join(DIST, 'index.html'), encoding='utf-8').read()), time.time() + 300
    while time.time() < end:
        try:
            if files(get(base, '/')[3].decode()) == want:
                return
        except OSError:
            pass
        time.sleep(5)
    sys.exit(f'FAIL {base} does not serve this build after 5 minutes')


ap = argparse.ArgumentParser()
ap.add_argument('--base')
ap.add_argument('--wait', action='store_true')
ap.add_argument('--engines', default='chromium')
a = ap.parse_args()
base = (a.base or serve(DIST)[1]).rstrip('/')
if a.wait:
    wait_live(base)
if a.base:  # search engines: the production address is open, a preview is not (Cloudflare adds the header itself)
    robots, live = get(base, '/')[2].get('X-Robots-Tag'), base == cat['site']['url'].rstrip('/')
    if (robots is None) != live:
        fail(f"X-Robots-Tag on {base} is {robots!r}")
with ThreadPoolExecutor(12) as pool:
    list(pool.map(lambda kv: check_path(base, *kv), PATHS.items()))
with sync_playwright() as p:
    check_hashes(p, base)
    if not a.base:
        for engine in a.engines.split(','):
            check_loop(p, engine)
for f in fails[:60]:
    print('FAIL', f)
print(f'old addresses at {base}: {len(PATHS)} paths, {len(HASHES)} hash links ({len(VISIT)} visited),', f'{len(fails)} FAILED' if fails else 'ok')
sys.exit(1 if fails else 0)
