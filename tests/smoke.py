"""Smoke test: loads every route at desktop and phone widths, fails on JS errors or horizontal overflow.

Usage:
  pip install playwright && playwright install chromium
  python3 build.py && python3 tests/smoke.py
"""
import http.server, json, os, socketserver, sys, threading
from functools import partial
from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, 'site')
cat = json.load(open(os.path.join(SITE, 'data', 'catalog.json')))
docs = json.load(open(os.path.join(SITE, 'data', 'docs.json')))

routes = ['home', 'docs', 'lessons', 'reviews'] + [f'doc-{d["id"]}' for d in docs] + [f'lesson-{l["id"]}' for l in cat.get('lessons', [])]
for t in cat['tracks']:
    routes.append(t['id'])
    if t['status'] == 'ready':
        routes += [f"{t['id']}-docs", f"{t['id']}-pack", f"{t['id']}-drill"] + [f"{t['id']}-exam-{e['n']}" for e in t['exams']]

class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


handler = partial(Quiet, directory=SITE)
srv = socketserver.TCPServer(('127.0.0.1', 0), handler)
threading.Thread(target=srv.serve_forever, daemon=True).start()
base = f'http://127.0.0.1:{srv.server_address[1]}/index.html'

errors = []
# short links: badgefier.com/<track> and /<track>/ redirect to an existing static page (Cloudflare Pages reads site/_redirects)
rules = [l.split() for l in open(os.path.join(SITE, '_redirects'), encoding='utf-8') if l.strip() and not l.startswith('#')]
srcs = [r[0] for r in rules]
if len(srcs) != len(set(srcs)):
    errors.append('_redirects: duplicate source paths')
for t in cat['tracks']:
    for s in (f"/{t['id']}", f"/{t['id']}/"):
        if [s, f"/p/{t['id']}", '301'] not in rules:
            errors.append(f'_redirects: no short link {s} -> /p/{t["id"]}')
    if not os.path.isfile(os.path.join(SITE, 'p', f"{t['id']}.html")):
        errors.append(f"short link target p/{t['id']}.html is missing")


# schema-1 fixture: dp700 exam 2 saved by display number; the expected ids come from the built exam
old = json.load(open(os.path.join(ROOT, 'tests', 'fixtures', 'schema1-dp700.json')))
idmap = {str(q['n']): q.get('id') or str(q['n']) for q in json.load(open(os.path.join(SITE, 'data', 'dp700', 'exam2.json')))['qs']}
remap = lambda o: {idmap[k]: v for k, v in o.items()}


def check_migrated(page, w, how):
    """Saved data after migration 2: exam state, history and review cards keyed by question id; review and track page open."""
    get = lambda k: page.evaluate(f"JSON.parse(localStorage.getItem('{k}'))")
    fail = lambda msg: errors.append(f'{w}px schema-1 {how}: {msg}')
    ks = {k: json.loads(v) for k, v in old['keys'].items()}
    if get('bf-schema') != 2:
        fail(f"bf-schema is {get('bf-schema')}")
    st, st0 = get('dp700-e2') or {}, ks['dp700-e2']
    for f in ('ans', 'flag', 'conf', 'qt'):
        if st.get(f) != remap(st0[f]):
            fail(f'exam state {f} = {st.get(f)}, want {remap(st0[f])}')
    if st.get('rv') != {k: 1 for k in remap(st0['ans'])}:
        fail(f"exam state rv = {st.get('rv')}")
    h, h0 = (get('dp700-hist') or [{}])[0], ks['dp700-hist'][0]
    if h.get('wrong') != [idmap[str(x)] for x in h0['wrong']] or h.get('qt') != remap(h0['qt']):
        fail(f"history wrong/qt = {h.get('wrong')} / {h.get('qt')}")
    if 'qr' in h:
        fail('history gained qr')
    want = {(f'dp700|2|{idmap[k.split("|")[2]]}' if not k.startswith('_') else k): v for k, v in ks['bf-srs'].items()}
    got = {k: v for k, v in (get('bf-srs') or {}).items() if k.startswith('dp700|') or k == '_seeded_dp700'}
    if got != want:
        fail(f'bf-srs = {got}, want {want}')
    # JS errors on these pages land in `errors` through the pageerror handler
    page.goto(f'{base}#dp700-review-2'); page.wait_for_timeout(600); page.keyboard.press('Escape')
    if not page.query_selector('.why'):
        fail('review shows no explanation')
    page.goto(f'{base}#dp700'); page.wait_for_timeout(500)
    if not page.query_selector('[data-act=newsim]'):
        fail('track page did not render')


with sync_playwright() as p:
    browser = p.chromium.launch()
    for w, h in [(1280, 900), (390, 844)]:
        page = browser.new_page(viewport={'width': w, 'height': h})
        page.context.route('**/*linkedin.com/**', lambda r: r.fulfill(status=200, body='ok', content_type='text/html'))
        page.on('pageerror', lambda e: errors.append(f'{w}px {page.url}: {e}'))
        for r in routes:
            page.goto(f'{base}#{r}')
            page.wait_for_timeout(250)
            sw = page.evaluate('document.documentElement.scrollWidth')
            if sw > w:
                errors.append(f'{w}px #{r}: horizontal overflow ({sw}px)')
        # lessons: press every button, push every range to max and every select to its last option
        for l in cat.get('lessons', []):
            page.goto(f"{base}#lesson-{l['id']}"); page.wait_for_timeout(300)
            for sel in page.query_selector_all('#lpanel select'):
                opts = sel.eval_on_selector_all('option', 'os => os.map(o => o.value)')
                sel.select_option(opts[-1])
            for r in page.query_selector_all('#lpanel input[type=range]'):
                r.evaluate("e => { e.value = e.max; e.dispatchEvent(new Event('input', {bubbles: true})) }")
            for cb in page.query_selector_all('#lpanel input[type=checkbox]'):
                cb.click()
            for b in page.query_selector_all('#lpanel button'):
                if b.is_enabled(): b.click()
            page.wait_for_timeout(150)
            for c in l['challenges']:
                if not c.get('auto'):
                    page.fill(f'[data-in="{c["id"]}"]', c['answer'][0]); page.click(f'[data-chk="{c["id"]}"]')
            done = page.evaluate(f"JSON.parse(localStorage.getItem('bf-lesson-{l['id']}-done')||'[]')")
            miss = [c['id'] for c in l['challenges'] if not c.get('auto') and c['id'] not in done]
            if miss:
                errors.append(f"{w}px lesson {l['id']}: listed answers rejected for {miss}")
            if not page.inner_text('#lnote').strip():
                errors.append(f"{w}px lesson {l['id']}: empty explanation after interaction")
            sw = page.evaluate('document.documentElement.scrollWidth')
            if sw > w:
                errors.append(f"{w}px lesson {l['id']}: horizontal overflow after interaction ({sw}px)")
        # exam flow: answer one question, finish, mark complete, land on review
        t = next(t for t in cat['tracks'] if t['status'] == 'ready')
        page.goto(f"{base}#{t['id']}-exam-1")
        page.evaluate('localStorage.clear()')
        page.reload(); page.wait_for_timeout(400)
        page.click('.opt >> nth=0'); page.click('[data-act=finish]'); page.click('[data-act=complete]')
        page.wait_for_timeout(500)
        if not page.url.endswith(f"#{t['id']}-review-1"):
            errors.append(f'{w}px: complete did not open review ({page.url})')
        page.keyboard.press('Escape'); page.wait_for_timeout(100)
        # every question kind: answer each question of the newest exam, finish, check the review renders
        t = max((x for x in cat['tracks'] if x['status'] == 'ready'), key=lambda x: len(x['exams']))
        page.evaluate('localStorage.clear()')
        last = t['exams'][-1]['n']
        page.goto(f"{base}#{t['id']}-exam-{last}"); page.wait_for_timeout(400)
        for i in range(t['exams'][-1]['count']):
            page.click(f'[data-g="{i}"]'); page.wait_for_timeout(50)
            if page.query_selector('select.dd'):
                for j in range(page.locator('select.dd').count()): page.locator('select.dd').nth(j).select_option(index=1)
            elif page.query_selector('[data-act=keeporder]'): page.click('[data-act=keeporder]')
            elif page.query_selector('[data-yn]'):
                for j in range(page.locator('[data-v=Y]').count()): page.locator('[data-v=Y]').nth(j).click()
            else:
                for j in range(2): page.locator('.opt').nth(j).click()
            page.click('[data-conf=s]')
        page.click('[data-act=finish]')
        if 'unanswered' in page.inner_text('#dlgIn'):
            errors.append(f'{w}px: exam {last} not fully answerable')
        page.click('[data-act=complete]'); page.wait_for_timeout(500)
        if not page.query_selector('#dlg.on .rstat'):
            errors.append(f'{w}px: results popup did not open before review')
        page.keyboard.press('Escape'); page.wait_for_timeout(100)
        for i in range(t['exams'][-1]['count']):
            page.click(f'[data-g="{i}"]'); page.wait_for_timeout(30)
            if not page.query_selector('.why'):
                errors.append(f'{w}px: review {last} q{i+1} has no explanation')
        # simulation, weak-topic quiz and share card
        page.goto(f"{base}#{t['id']}"); page.wait_for_timeout(400)
        page.click('[data-act=newsim]'); page.wait_for_timeout(800)
        if '-exam-s' not in page.url:
            errors.append(f'{w}px: new simulation did not open ({page.url})')
        if page.locator('.cell').count() != t.get('simSize', 50):
            errors.append(f"{w}px: simulation has {page.locator('.cell').count()} questions")
        page.click('[data-act=pacing]'); page.wait_for_timeout(1100)
        page.goto(f"{base}#{t['id']}-weak"); page.wait_for_timeout(600)
        if not page.query_selector('#sheet'):
            errors.append(f'{w}px: weak-topic quiz did not start')
        page.goto(f"{base}#{t['id']}-review-{last}"); page.wait_for_timeout(400)
        page.click('[data-act=share]'); page.wait_for_timeout(300)
        if not page.query_selector('#dlgIn img'):
            errors.append(f'{w}px: share card did not render')
        # settings: theme and language
        page.goto(f"{base}#about"); page.wait_for_timeout(300)
        page.click('[data-act=settings]'); page.click('[data-theme-set=light]'); page.click('[data-lang=pt]'); page.wait_for_timeout(300)
        if page.evaluate("document.documentElement.dataset.bfTheme") != 'light' or page.evaluate("document.documentElement.lang") != 'pt-BR':
            errors.append(f'{w}px: settings menu did not switch theme/language')
        page.click('[data-theme-set=dark]'); page.click('[data-lang=en]'); page.keyboard.press('Escape')
        page.goto(f"{base}#{t['id']}-review-{last}"); page.wait_for_timeout(400)
        page.click('[data-act=share]'); page.wait_for_timeout(300)
        # LinkedIn button: opens the composer with the prefilled text (image goes to clipboard or a download)
        try:
            with page.context.expect_page(timeout=4000) as pop:
                page.click('[data-act=linkedin]')
            u = pop.value.url; pop.value.close()
            if 'linkedin.com' not in u or 'shareActive=true' not in u:
                errors.append(f'{w}px: LinkedIn button opened {u}')
        except Exception as ex:
            errors.append(f'{w}px: LinkedIn button did not open a page ({ex})')
        # schema-1 progress (number-keyed, no history qr): migrated on load and after importing it as a backup
        page.goto(f'{base}#about'); page.wait_for_timeout(300)
        page.evaluate('localStorage.clear()')
        page.evaluate('ks => { for (const [k, v] of Object.entries(ks)) localStorage.setItem(k, v) }', old['keys'])
        page.reload(); page.wait_for_timeout(1500)
        check_migrated(page, w, 'load')
        page.evaluate('localStorage.clear()')
        page.goto(f'{base}#home'); page.wait_for_timeout(400)
        page.click('[data-act=backup] >> nth=0'); page.wait_for_timeout(200)
        page.fill('#code', json.dumps(old)); page.click('[data-act=import]'); page.wait_for_timeout(2000)
        check_migrated(page, w, 'import')
    browser.close()
srv.shutdown()
print(f'{len(routes)} routes x 2 widths checked')
if errors:
    print('\n'.join(errors)); sys.exit(1)
print('OK')
