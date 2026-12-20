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
    if get('bf-schema') != 3:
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
    # migration 3: the finished exam's answers, Sure/Unsure and flags join its history record; nothing else changes
    if (h.get('a'), h.get('cf'), h.get('fl')) != (remap(st0['ans']), remap(st0['conf']), remap(st0['flag'])):
        fail(f"history a/cf/fl = {h.get('a')} / {h.get('cf')} / {h.get('fl')}")
    keep = ('n', 'date', 'score', 'count', 'secs', 'topics', 'sw', 'cal')
    if {k: h.get(k) for k in keep} != {k: h0.get(k) for k in keep}:
        fail('history score, topics or other fields changed')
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


# schema-2 fixture: two finished attempts at dp700 exam 2 recorded with qr, no answers in history yet
ex2 = json.load(open(os.path.join(SITE, 'data', 'dp700', 'exam2.json')))
key2 = json.load(open(os.path.join(SITE, 'data', 'dp700', 'key2.json')))
qr2 = [[q['id'], q.get('rev', 1), k['t'], 1 if i < 5 else 0] for i, (q, k) in enumerate(zip(ex2['qs'], key2))]
rec2 = lambda date: dict(n=2, date=date, score=5, count=len(qr2), secs=3000, topics={}, wrong=[r[0] for r in qr2[5:]], sw={},
                         cal={'s': [0, 0], 'u': [0, 0]}, qr=qr2, qt={})
st2 = dict(ans={q['id']: k['ans'] for q, k in list(zip(ex2['qs'], key2))[:5]}, flag={ex2['qs'][0]['id']: True, ex2['qs'][1]['id']: False},
           conf={ex2['qs'][0]['id']: 's'}, left=0, done=True, recorded=True, seenSummary=True, rv={})
schema2 = {'bf-schema': '2', 'dp700-bank': '3', 'dp700-hist': json.dumps([rec2('2026-11-01'), rec2('2026-12-01')]), 'dp700-e2': json.dumps(st2)}


def check_schema2(page, w, how):
    """Migration 2 -> 3: the latest record of a finished exam gets its answers; the older one keeps none and says so."""
    get = lambda k: page.evaluate(f"JSON.parse(localStorage.getItem('{k}'))")
    fail = lambda msg: errors.append(f'{w}px schema-2 {how}: {msg}')
    h = get('dp700-hist') or [{}, {}]
    want = dict(rec2('2026-12-01'), a=st2['ans'], cf=st2['conf'], fl={ex2['qs'][0]['id']: True})
    if get('bf-schema') != 3 or h[1] != want or h[0] != rec2('2026-11-01'):
        fail(f"schema {get('bf-schema')}, history {h}")
    page.goto(f'{base}#dp700-attempt-1'); page.wait_for_timeout(700)
    if 'answers were not saved' not in page.inner_text('#app'):
        fail('an attempt without saved answers does not say so')
    if page.inner_text('.side .big').strip() != f"{round(5 / len(qr2) * 100)}%":
        fail(f"the older attempt's score is {page.inner_text('.side .big')}")


def check_archived(page, w):
    """A rev bump and a retirement after an attempt: review shows each question as it was taken, from the archive."""
    fail = lambda msg: errors.append(f'{w}px archived review: {msg}')
    ex1 = json.load(open(os.path.join(SITE, 'data', 'dp700', 'exam1.json')))
    key1 = json.load(open(os.path.join(SITE, 'data', 'dp700', 'key1.json')))
    i = next(j for j, q in enumerate(ex1['qs']) if q['kind'] == 's' and not q['case'])
    r = next(j for j, q in enumerate(ex1['qs']) if j > i and q['kind'] == 's' and not q['case'])
    q0, k0, qr0 = ex1['qs'][i], key1[i], ex1['qs'][r]
    wrong = next(c for c in 'ABCD' if c != k0['ans'])
    # the site after the change: q0 at rev 2 with a new stem and its options rotated, qr0 retired
    new_q = dict(q0, rev=2, stem='Rewritten stem for the archive test?', opts=q0['opts'][1:] + q0['opts'][:1])
    new_k = dict(k0, ans='ABCD'[('ABCD'.index(k0['ans']) - 1) % 4], why=(k0['why'][1:] + k0['why'][:1]) if k0.get('why') else None)
    ex_now = dict(ex1, qs=[new_q if j == i else q for j, q in enumerate(ex1['qs']) if j != r])
    key_now = [new_k if j == i else k for j, k in enumerate(key1) if j != r]
    arch = {f"{q0['id']}@1": dict(q=q0, k=k0, case='', caseName=''),
            f"{qr0['id']}@1": dict(q=qr0, k=key1[r], case='', caseName='', retired=True)}
    serve = {'exam1.json': ex_now, 'key1.json': key_now, 'archive.json': arch}
    page.route('**/data/dp700/*.json', lambda route: route.fulfill(json=serve[route.request.url.rsplit('/', 1)[1]])
               if route.request.url.rsplit('/', 1)[1] in serve else route.continue_())
    qr = [[q['id'], q.get('rev', 1), k['t'], 0 if j == i else 1] for j, (q, k) in enumerate(zip(ex1['qs'], key1))]
    rec = dict(n=1, date='2026-12-01', score=len(qr) - 1, count=len(qr), secs=3000, topics={}, wrong=[q0['id']], sw={},
               cal={'s': [0, 0], 'u': [0, 0]}, qr=qr, qt={}, a={q0['id']: wrong}, cf={}, fl={})
    st = dict(ans={q0['id']: wrong}, flag={}, conf={}, left=0, done=True, recorded=True, seenSummary=True, rv={q0['id']: 1})
    page.goto(f'{base}#about'); page.wait_for_timeout(300)
    page.evaluate('localStorage.clear()')
    page.evaluate('ks => { for (const [k, v] of Object.entries(ks)) localStorage.setItem(k, v) }',
                  {'bf-schema': '3', 'dp700-bank': '3', 'dp700-hist': json.dumps([rec]), 'dp700-e1': json.dumps(st)})
    page.goto(f'{base}#dp700-review-1'); page.wait_for_timeout(900)
    want = f"{round(rec['score'] / rec['count'] * 100)}%"
    if page.inner_text('.side .big').strip() != want:
        fail(f"review score {page.inner_text('.side .big')} differs from the recorded {want}")
    if 'questions changed since' not in page.inner_text('#app') or not page.query_selector('.pnote [data-act=retake]'):
        fail('review does not offer the current version')
    page.click(f'[data-g="{i}"]'); page.wait_for_timeout(200)
    sheet = page.inner_text('#sheet')
    if 'Updated after you took this exam' not in sheet or new_q['stem'] in page.inner_text('#sheet .stem'):
        fail('the updated question is not shown in its archived version')
    opts = [page.locator('#sheet .opts .opt').nth(j).inner_text() for j in range(4)]
    text = lambda o: [x.strip() for x in o.split('\n') if x.strip()][1]  # after the letter or the ✓/✗ mark
    if not all(text(o).startswith(q0['opts'][j].replace('`', '')[:20]) for j, o in enumerate(opts)):
        fail(f'archived options are not in their original order: {opts}')
    mine = page.locator('#sheet .opt.bad').inner_text() if page.query_selector('#sheet .opt.bad') else ''
    if q0['opts']['ABCD'.index(wrong)].replace('`', '')[:20] not in mine or 'Your answer' not in mine:
        fail(f'the pick is not shown on the option chosen: {mine!r}')
    if not page.query_selector('#sheet details summary') or 'Current version' not in sheet:
        fail('the current version is not offered next to the archived one')
    page.click(f'[data-g="{r}"]'); page.wait_for_timeout(200)
    if 'Retired question' not in page.inner_text('#sheet') or qr0['stem'][:30] not in page.inner_text('#sheet'):
        fail('a retired question is missing from the review')
    # the exam page offers the current version; retaking keeps the attempt, listed with its version and reviewable
    page.goto(f'{base}#dp700'); page.wait_for_timeout(700)
    if not page.query_selector('.exlist [data-act=retake][data-n="1"]'):
        fail('the exam card does not offer the current version')
    page.click('.exlist [data-act=retake][data-n="1"]'); page.click('.exlist [data-act=retake][data-n="1"]'); page.wait_for_timeout(600)
    if not page.url.endswith('#dp700-exam-1') or 'Rewritten stem' not in page.inner_text('#app') and page.query_selector('[data-g]') is None:
        fail(f'take the current version did not start the exam ({page.url})')
    page.goto(f'{base}#dp700'); page.wait_for_timeout(700)
    row = page.inner_text('table.t tbody tr')
    if '2026-12-01' not in row or 'Earlier' not in row or want not in row:
        fail(f'the attempt list row is {row!r}')
    page.click('table.t tbody tr a'); page.wait_for_timeout(800)
    if not page.url.endswith('#dp700-attempt-1') or page.inner_text('.side .big').strip() != want or 'shown as you took it' not in page.inner_text('#app'):
        fail(f'the earlier attempt does not open as taken ({page.url})')
    page.unroute('**/data/dp700/*.json')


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
        check_archived(page, w)
        # schema-2 progress (history without answers): migration 3 on load and after importing it as a backup
        page.goto(f'{base}#about'); page.wait_for_timeout(300)
        page.evaluate('localStorage.clear()')
        page.evaluate('ks => { for (const [k, v] of Object.entries(ks)) localStorage.setItem(k, v) }', schema2)
        page.reload(); page.wait_for_timeout(1200)
        check_schema2(page, w, 'load')
        page.evaluate('localStorage.clear()')
        page.goto(f'{base}#home'); page.wait_for_timeout(400)
        page.click('[data-act=backup] >> nth=0'); page.wait_for_timeout(200)
        page.fill('#code', json.dumps({'app': 'badgefier', 'version': 2, 'schema': 2, 'keys': schema2})); page.click('[data-act=import]'); page.wait_for_timeout(2000)
        check_schema2(page, w, 'import')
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
