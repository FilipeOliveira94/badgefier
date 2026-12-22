"""Progress saved by the old app survives the move to the new site (#68): same origin, same localStorage keys.

Data: schema 1 (saved by display number, tests/fixtures/schema1-dp700.json), schema 2 (history without answers) and
schema 3 (a learner's months, the end of the golden `progress` scenario). Each is opened on the home page, on a new
address and through an old hash link, and imported as a backup file into an empty browser. Every key is compared with
its exact expected value, then the review, the attempts table and the review-card count must show it.

A home page that an old link is leaving must not touch the saved data: only the page it leads to migrates.

Usage: python3 build.py && (cd web && npm run build) && python3 tests/web_saved_data.py   (needs requirements-dev.txt)
"""
import json, os, sys
from playwright.sync_api import sync_playwright
from pages_server import serve

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
load = lambda *p: json.load(open(os.path.join(ROOT, *p), encoding='utf-8'))
exam2, key2 = load('web', 'dist', 'data', 'dp700', 'exam2.json')['qs'], load('web', 'dist', 'data', 'dp700', 'key2.json')
srv, base = serve(os.path.join(ROOT, 'web', 'dist'))
errors, checks = [], 0
NOW = 1766300000000


# ---------- datasets: saved strings, clock, expected values after migration (parsed; keys left out must not change) ----------
def schema1():
    keys = load('tests', 'fixtures', 'schema1-dp700.json')['keys']
    ids = {str(q['n']): q['id'] for q in exam2}
    by_id = lambda o: {ids[k]: v for k, v in o.items()}
    st, (h,), srs = (json.loads(keys[k]) for k in ('dp700-e2', 'dp700-hist', 'bf-srs'))
    fields = {k: by_id(st[k]) for k in ('ans', 'flag', 'conf', 'qt')}
    return keys, NOW, {
        'bf-schema': 3,
        # rev 1: the version every answer was given on, since revs did not exist yet
        'dp700-e2': {**st, **fields, 'rv': {k: 1 for k in fields['ans']}},
        'dp700-hist': [{**h, 'wrong': [ids[str(x)] for x in h['wrong']], 'qt': by_id(h['qt']),
                        'a': fields['ans'], 'cf': fields['conf'], 'fl': fields['flag']}],
        'bf-srs': {k if k.startswith('_') else f"dp700|2|{ids[k.split('|')[2]]}": v for k, v in srs.items()}}


def schema2():
    """Two finished attempts at dp700 exam 2: only the latest still has its answers, in the exam's state."""
    qr = [[q['id'], q.get('rev', 1), k['t'], 1 if i < 5 else 0] for i, (q, k) in enumerate(zip(exam2, key2))]
    rec = lambda date: dict(n=2, date=date, score=5, count=len(qr), secs=3000, topics={}, wrong=[x[0] for x in qr[5:]], sw={},
                            cal={'s': [0, 0], 'u': [0, 0]}, qr=qr, qt={})
    a, b = exam2[0]['id'], exam2[1]['id']
    st = dict(ans={q['id']: k['ans'] for q, k in list(zip(exam2, key2))[:5]}, flag={a: True, b: False}, conf={a: 's'}, left=0,
              done=True, recorded=True, seenSummary=True, rv={})
    keys = {'bf-schema': '2', 'dp700-bank': '3', 'dp700-hist': json.dumps([rec('2026-11-01'), rec('2026-12-01')]), 'dp700-e2': json.dumps(st)}
    return keys, NOW, {'bf-schema': 3, 'dp700-hist': [rec('2026-11-01'), {**rec('2026-12-01'), 'a': st['ans'], 'cf': st['conf'], 'fl': {a: True}}]}


def schema3():
    sc, keys = load('web', 'test', 'golden', 'progress.json'), {}
    now = sc['t0']
    for s in sc['steps']:
        now = s['op']['t'] if s['op']['op'] == 'clock' else now
        for k in s.get('del') or []:
            keys.pop(k, None)
        keys.update(s.get('set') or {})
    return keys, now, {}


DATA = {'schema 1': schema1(), 'schema 2': schema2(), 'schema 3': schema3()}


def parse(v):
    try:
        return json.loads(v)
    except (TypeError, ValueError):
        return v


def check(page, keys, now, want, how):
    """Every key holds its expected value, and the pages show it."""
    global checks
    checks += 1
    have = {k: parse(v) for k, v in page.evaluate('({...localStorage})').items()}
    want = {**{k: parse(v) for k, v in keys.items()}, **want}
    # what a visit may add: review cards seeded from recorded mistakes, and "results seen" on a review
    may_add = lambda k, x: k == 'bf-srs' or x == 'seenSummary'
    seen = lambda k, v: {x: y for x, y in v.items() if x in want[k] or not may_add(k, x)} if isinstance(v, dict) else v
    for k, v in want.items():
        if k not in have:
            errors.append(f'{how}: {k} is gone')
        elif seen(k, have[k]) != v:
            errors.append(f'{how}: {k} is {str(have[k])[:300]}, want {str(v)[:300]}')
    if 'bf-schema' not in have:
        errors.append(f'{how}: no bf-schema')

    hist = want['dp700-hist']
    page.goto(base + '/dp700/')
    page.wait_for_selector('table[data-attempts]')
    rows = page.locator('table[data-attempts] tbody tr').count()
    if rows != len(hist):
        errors.append(f'{how}: the track page lists {rows} attempts, want {len(hist)}')
    srs = page.evaluate("JSON.parse(localStorage.getItem('bf-srs') || '{}')")
    if {k: srs.get(k) for k in want.get('bf-srs', {})} != want.get('bf-srs', {}):
        errors.append(f'{how}: the track page changed saved review cards')
    due = sum(1 for k, c in srs.items() if not k.startswith('_') and c['due'] <= now)
    badge = page.locator('[data-slot=navdue]')
    if (int(badge.text_content()) if badge.is_visible() else 0) != due:
        errors.append(f'{how}: the review badge says {badge.text_content()!r}, want {due}')
    last = [h for h in hist if h['n'] == 2][-1]
    page.goto(base + '/dp700/review/2/')
    page.wait_for_selector('.side .big')
    page.keyboard.press('Escape')
    score = page.inner_text('.side .big').strip()
    if 'qr' in last and score != f"{int(last['score'] / last['count'] * 100 + .5)}%":
        errors.append(f"{how}: the review scores {score}, the record says {last['score']} of {last['count']}")
    if not page.query_selector('.why'):
        errors.append(f'{how}: the review shows no explanation')


def opened(browser, name, how, now):
    ctx = browser.new_context(viewport={'width': 1280, 'height': 900})
    ctx.clock.set_fixed_time(now / 1000)  # seconds
    page = ctx.new_page()
    page.on('pageerror', lambda e: errors.append(f'{name}, {how}: JS error {e}'))
    return ctx, page


def seeded(page, keys):
    page.goto(base + '/robots.txt')  # the origin, without a page that would migrate
    page.evaluate('ks => { localStorage.clear(); for (const [k, v] of Object.entries(ks)) localStorage.setItem(k, v) }', keys)


with sync_playwright() as p:
    browser = p.chromium.launch()
    for name, (keys, now, want) in DATA.items():
        for how, end in (('/', '/'), ('/dp700/', '/dp700/'), ('/#dp700-review-2', '/dp700/review/2/'), ('/#dp700', '/dp700/'), ('/p/dp700', '/dp700/')):
            ctx, page = opened(browser, name, how, now)
            seeded(page, keys)
            page.goto(base + how)
            page.wait_for_url(base + end)
            page.wait_for_function("localStorage.getItem('bf-schema') === '3'")
            page.wait_for_load_state('networkidle')
            check(page, keys, now, want, f'{name}, opened at {how}')
            ctx.close()
        # a home page that an old link is leaving, held there: Chromium drops its scripts, other browsers need not
        ctx, page = opened(browser, name, 'home page on its way out', now)
        seeded(page, keys)
        page.route(base + '/', lambda r: r.fulfill(body=open(os.path.join(ROOT, 'web', 'dist', 'index.html'), encoding='utf-8').read()
                                                   .replace('<html lang="en"', '<html lang="en" data-leaving', 1), content_type='text/html'))
        page.goto(base + '/')
        page.wait_for_load_state('networkidle')
        page.wait_for_timeout(300)
        if page.evaluate('({...localStorage})') != keys:
            errors.append(f'{name}: the home page changed saved data while an old link was leaving it')
        ctx.close()
        # the same data as a backup file: version 1 files carry no schema, later ones do
        version = {'version': 1} if 'bf-schema' not in keys else {'version': 2, 'schema': int(keys['bf-schema'])}
        ctx, page = opened(browser, name, 'import', now)
        page.goto(base + '/')
        page.click('[data-act=backup]')
        page.set_input_files('#impf', {'name': 'backup.json', 'mimeType': 'application/json',
                                       'buffer': json.dumps({'app': 'badgefier', **version, 'exported': '2026-10-01T12:00:00.000Z', 'keys': keys}).encode()})
        page.wait_for_function("document.querySelector('.dlg #code').value")
        page.click('[data-b=import]')
        page.wait_for_function("localStorage.getItem('bf-schema') === '3' && localStorage.getItem('dp700-hist')")
        page.wait_for_timeout(1200)
        page.wait_for_load_state('networkidle')
        check(page, keys, now, want, f'{name}, imported')
        ctx.close()
    browser.close()

srv.shutdown()
for e in errors:
    print('FAIL', e)
print(f'saved data: {checks} datasets opened or imported,', 'FAILED' if errors else 'ok')
sys.exit(1 if errors else 0)
