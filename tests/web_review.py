"""The new site's review and past-attempt pages against the current app's, in a browser: for the same saved data both
must show the same score, calibration, filters, domains, attempts and notes, and the same text, marks and links for
every question. Then what only the new pages have to get right: time saved by either app, reading an attempt writes
nothing, a retake keeps the finished attempt and never wipes one in progress, no HTML from an imported backup, links
that lead somewhere, the share card, keyboard focus and phone widths.

Intended differences: an attempt's answer code has its time (the current app writes "NaNm"), the attempts list doesn't
link a review to itself when its record has no questions, a search that finds nothing says "No question matches" in place of the question, and a
simulation's study pack link leads to the track's pack until simulations have their own (second part of #67).

Usage: python3 build.py && (cd web && npm run build) && python3 tests/web_review.py   (needs requirements-dev.txt)
"""
import collections, copy, datetime, json, os, re, sys
from concurrent.futures import ThreadPoolExecutor
from playwright.sync_api import sync_playwright
from pages_server import serve

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TR = 'dp700'
T0 = datetime.datetime(2026, 12, 1, 9, 0, 0)
old_srv, OLD = serve(os.path.join(ROOT, 'site'))
new_srv, NEW = serve(os.path.join(ROOT, 'web', 'dist'))
data = lambda f: json.load(open(os.path.join(ROOT, 'site', 'data', f), encoding='utf-8'))
CAT = next(t for t in data('catalog.json')['tracks'] if t['id'] == TR)
ARCHIVE = data(f'{TR}/archive.json')
DUMP = "Object.fromEntries(Object.keys(localStorage).map(k => [k, JSON.parse(localStorage.getItem(k))]))"
# Text that ends to the right of its card or option (code blocks scroll on their own, so they don't count).
CUT = '''() => { const out = [], w = document.createTreeWalker(document.querySelector('.room, .card').parentElement, NodeFilter.SHOW_TEXT), r = document.createRange();
  while (w.nextNode()) { const n = w.currentNode, e = n.parentElement; if (!n.data.trim() || e.closest('pre, select, .vh, [hidden]')) continue;
    r.selectNodeContents(n); if (r.getBoundingClientRect().right > (e.closest('.opt, .yn, .oitem, .case, .card, .why') || document.querySelector('.room, .card')).getBoundingClientRect().right + 1) out.push(n.data.slice(0, 60)) }
  return out.join(' | ') }'''
ago = lambda days: int((T0 - datetime.timedelta(days=days)).replace(tzinfo=datetime.timezone.utc).timestamp() * 1000)

# ---------- saved data ----------
exam = lambda n: list(zip(data(f'{TR}/exam{n}.json')['qs'], data(f'{TR}/key{n}.json')))
RETIRED = CAT['retired'][0]  # never shown in a published exam, so it has no archived copy: the test gives it one
GIVEN = {**ARCHIVE, f'{RETIRED}@1': {**copy.deepcopy(ARCHIVE['e5q%s@1' % next(k[3:-2] for k in ARCHIVE if re.fullmatch(r'e5q\d+@1', k))]), 'retired': True}}
GIVEN[f'{RETIRED}@1']['q']['id'] = RETIRED


def answer(i, q, k):
    """Right, wrong or partly right, left blank: (answer, score)."""
    a = k['ans']
    if i % 7 == 6:
        return '', 0
    if i % 3 != 1:
        return a, 1
    if q['kind'] == 's':
        return 'BCDA'['ABCD'.index(a)] if a in 'ABCD' else 'A', 0
    if q['kind'] in ('m2', 'm3'):
        return a[0], round(1 / len(a), 2)
    if q['kind'] == 'yn':
        return ('N' if a[0] == 'Y' else 'Y') + a[1:], round(1 - 1 / len(a), 2)
    if q['kind'] == 'order':
        return a[1] + a[0] + a[2:], round(1 - 2 / len(a), 2)
    return ('B' if a[0] == 'A' else 'A') + a[1:], round(1 - 1 / len(a), 2)


def taken(n, pairs, revs=None, date='2026-11-20'):
    """An exam's state and its history record, answered on the given revisions."""
    st = {'ans': {}, 'flag': {}, 'conf': {}, 'rv': {}, 'qt': {}, 'left': 1500, 'done': True, 'recorded': True}
    qr, topics, wrong = [], {}, []
    for i, (q, k) in enumerate(pairs):
        a, s = answer(i, q, k)
        rev = (revs or {}).get(q['id'], q.get('rev', 1))
        if a:
            st['ans'][q['id']], st['rv'][q['id']] = a, rev
            if i % 5:
                st['conf'][q['id']] = 's' if i % 2 else 'u'
        if i % 9 == 2:
            st['flag'][q['id']] = True
        st['qt'][q['id']] = 20 + i * 37 % 260
        t = topics.setdefault(k['t'], [0, 0])
        t[0], t[1] = round(t[0] + s, 2), t[1] + 1
        qr.append([q['id'], rev, k['t'], s])
        if s < 1:
            wrong.append(q['id'])
    rec = {'n': n, 'date': date, 'score': round(sum(x[3] for x in qr), 1), 'count': len(qr), 'secs': 4500, 'topics': topics, 'wrong': wrong, 'sw': {}, 'qr': qr,
           'cal': {'s': [0, 0], 'u': [0, 0]}, 'src': {}, 'qt': st['qt'], 'a': st['ans'], 'cf': st['conf'], 'fl': st['flag']}
    return st, rec


def old_version(n):
    """Exam n as first published where a copy exists, with a retired question and one whose version was not kept."""
    pairs, revs = [], {}
    for i, (q, k) in enumerate(exam(n)):
        v = ARCHIVE.get(f"{q['id']}@1")
        if v and q.get('rev', 1) > 1:
            q, k = v['q'], v['k']
            revs[q['id']] = 1
        elif i == 40:
            revs[q['id']] = 77
        pairs.append((q, k))
    pairs[12] = (GIVEN[f'{RETIRED}@1']['q'], GIVEN[f'{RETIRED}@1']['k'])
    revs[RETIRED] = 1
    return pairs, revs


without = lambda d, *ks: {k: v for k, v in d.items() if k not in ks}
BASE = {'bf-schema': 3, f'{TR}-bank': CAT.get('bank', 1), 'bf-srs': {f'_seeded_{TR}': 1}}
S1, R1 = taken(1, exam(1))
S6, R6 = taken(6, *old_version(6), date='2026-10-02')
S2, R2 = taken(2, exam(2), date='2026-09-09')
SEEN = {'seenSummary': True}
CHANGED = {**S2, 'rv': {**S2['rv'], 'e2q1': 9, 'e2q5': 9}}
FULL = {**BASE, f'{TR}-e1': {**S1, **SEEN}, f'{TR}-e6': {**S6, **SEEN},
        f'{TR}-hist': [without(R1, 'a', 'cf', 'fl', 'qt'), without(R2, 'qr', 'a', 'cf', 'fl', 'qt'), R6, {**R1, 'date': '2026-11-02', 'score': 31.5}, R1]}
AGAIN = {**FULL, f'{TR}-e6': {'ans': {}, 'flag': {}, 'conf': {}, 'left': 6000, 'done': False}}
SCHEMA1 = {k: json.loads(v) for k, v in json.load(open(os.path.join(ROOT, 'tests', 'fixtures', 'schema1-dp700.json'), encoding='utf-8'))['keys'].items()}

# name: (page, saved data, language)
PARITY = {
    'just finished, not recorded yet': ('review/1', {**BASE, f'{TR}-e1': without(S1, 'recorded')}, 'en'),
    'em português': ('review/1', {**BASE, 'bf-last-backup': ago(8), f'{TR}-e1': without(S1, 'recorded')}, 'pt'),
    'updated, retired and lost questions': ('review/6', {**FULL, 'bf-last-backup': ago(40)}, 'en'),
    'atualizadas, em português': ('review/6', {**FULL, 'bf-last-backup': ago(3)}, 'pt'),
    'earlier attempt': ('attempt/4', FULL, 'en'),
    'earlier attempt without its answers': ('attempt/1', FULL, 'en'),
    'earlier attempt without its questions': ('attempt/2', FULL, 'en'),
    'tentativa sem questões': ('attempt/2', FULL, 'pt'),
    'old version, exam started again': ('attempt/3', AGAIN, 'en'),
    'recorded without its questions, two changed': ('review/2', {**BASE, f'{TR}-e2': CHANGED, f'{TR}-hist': [without(R2, 'qr', 'a', 'cf', 'fl', 'qt')]}, 'en'),
    'saved by the first version': ('review/2', SCHEMA1, 'en'),
    'simulation': ('review/s1', None, 'en'),
}

# ---------- both apps on one page ----------
READ = '''async () => {
  const t = e => e ? e.innerText.replace(/\\s+/g, ' ').trim() : '', $ = s => document.querySelector(s), all = (s, r = document) => [...r.querySelectorAll(s)];
  const wait = () => new Promise(r => { const c = new MessageChannel(); c.port1.onmessage = () => r(); c.port2.postMessage(0) });
  const links = r => all('a[href]', r).map(a => a.getAttribute('href'));
  const o = {crumb: t($('.crumb')), notes: all('.pnote').filter(e => !e.closest('#side, .exp')).map(t), badges: all('.verified').filter(e => e.offsetParent).map(t)};
  if ($('#dlg')?.classList.contains('on')) { o.popup = t($('#dlgIn')); o.widths = all('#dlgIn .bar i').map(e => e.className + e.style.width); $('#dlg [data-act=close]').click(); }
  if (!$('#grid .cell')) { o.page = t($('.card')); o.widths = all('.card .bar i').map(e => e.className + e.style.width); o.links = links($('.card')); return o; }
  const cells = () => all('#grid .cell').map(c => [...c.classList].sort().join(' '));
  o.side = t($('#side')); o.links = links($('#side')).concat(all('.pnote a').filter(a => !a.closest('#side, .exp')).map(a => a.getAttribute('href'))); o.cells = cells();
  o.questions = [];
  for (const c of all('#grid .cell').keys()) {
    all('#grid .cell')[c].click(); await wait();
    all('#sheet details').forEach(d => { d.open = true }); await wait();
    const s = $('#sheet');
    o.questions.push({text: t(s), links: links(s), marks: all('[class]', s).filter(e => e.offsetParent && !e.matches('.qans')).map(e => e.getAttribute('class').trim()).join('|'), off: all('.nav button', s).map(b => b.disabled)});
  }
  o.filters = {};
  for (const f of ['wrong', 'sw', 'uw', 'ur', 'flag', 'all']) {
    $(`[data-filter=${f}]`).click(); await wait();
    if (!cells().every(c => c.includes('off'))) o.filters[f] = {cells: cells(), at: t($('#sheet .qn')), n: t($('#prog')), on: all('[data-filter][aria-pressed=true]').map(t), nav: all('#sheet .nav button').map(b => b.disabled)};
    $('#sheet [data-act=next]')?.click(); await wait();
    o.filters[f + '>'] = cells().every(c => c.includes('off')) ? '' : t($('#sheet .qn'));
  }
  o.search = {};
  for (const q of ['lakehouse', 'WAREHOUSE  a ', 'delta table']) {
    $('#q').value = q; $('#q').dispatchEvent(new InputEvent('input', {bubbles: true})); await wait();
    o.search[q] = {cells: cells(), at: t($('#sheet .qn')), n: t($('#prog'))};
  }
  $('[data-act=code]').click(); o.code = $('#code').value; o.codeText = t($('#dlgIn')); $('#dlg [data-act=close]').click();
  $('[data-act=results]').click(); o.results = t($('#dlgIn')); $('#dlg [data-act=close]').click();
  $('[data-act=share]').click(); o.share = $('#dlgIn img, #dlgIn canvas') ? t($('#dlgIn h2')) : ''; $('#dlg [data-act=close]').click();
  return o;
}'''


def path(href):
    """A link of the current app as the new site writes it."""
    if href.startswith('https://github.com') and 'body=' in href:
        return 'report'
    if '/issues/new?' in href:
        return 'report'
    href = re.sub(rf'^#{TR}-pack-s\d+$', f'#{TR}-pack', href)
    for a, b in ((r'#doc-(.+?)--(.+)', r'/docs/\1/#\2'), (r'#doc-(.+)', r'/docs/\1/'), (r'#lesson-(.+)', r'/lessons/\1/'), (rf'#{TR}-(\w+)-(\w+)', rf'/{TR}/\1/\2/'),
                 (rf'#{TR}-(\w+)', rf'/{TR}/\1/'), (rf'#{TR}', f'/{TR}/')):
        if re.fullmatch(a, href):
            return re.sub('^' + a + '$', b, href)
    return href


def side(browser, new, page, storage, lang, w=1280):
    ctx = browser.new_context(viewport={'width': w, 'height': 900})
    ctx.route('**/archive.json', lambda r: r.fulfill(json=GIVEN))
    ctx.errors = []
    ctx.on('page', lambda p: p.on('pageerror', lambda e: ctx.errors.append(str(e))))
    p, base = ctx.new_page(), NEW if new else OLD
    p.goto(base + '/fonts/')
    p.evaluate('s => { for (const k in s) localStorage.setItem(k, JSON.stringify(s[k])) }', {**storage, 'bf-lang': lang})
    p.clock.set_fixed_time(T0)
    p.goto(f'{base}/{TR}/{page}/' if new else f"{base}/#{TR}-{page.replace('/', '-')}")
    p.wait_for_selector('#side .cell, #sheet .big, .card .big')
    return p


def diff(a, b, at=''):
    if isinstance(a, dict) and isinstance(b, dict):
        return [x for k in sorted(set(a) | set(b)) for x in diff(a.get(k, '(none)'), b.get(k, '(none)'), f'{at}.{k}')]
    if isinstance(a, list) and isinstance(b, list) and len(a) == len(b):
        return [x for i, (y, z) in enumerate(zip(a, b)) for x in diff(y, z, f'{at}[{i}]')]
    if a == b:
        return []
    a, b = str(a), str(b)
    i = next((i for i, (x, y) in enumerate(zip(a, b)) if x != y), min(len(a), len(b)))
    return [f'{at[1:]}: current …{a[max(0, i - 60):i + 160]!r}, new …{b[max(0, i - 60):i + 160]!r}']


def simulation(browser):
    """A simulation finished in the current app; both reviews then read the same data."""
    p = browser.new_context().new_page()
    p.goto(f'{OLD}/#{TR}')
    p.click('[data-act=newsim]')
    p.wait_for_selector('#grid .cell')
    for i in range(12):
        p.click(f'[data-g="{i}"]')
        o = p.locator('#sheet [data-o]')
        if o.count():
            o.nth(i % 3).click()
            p.click(f'[data-conf={"su"[i % 2]}]')
    p.click('.room [data-act=finish]')
    p.click('[data-act=complete]')
    p.wait_for_function(f"(JSON.parse(localStorage.getItem('{TR}-hist')) || []).length === 1")
    d = p.evaluate(DUMP)
    p.context.close()
    d[f'{TR}-es1'] = without(d[f'{TR}-es1'], 'seenSummary', 'qt')  # seconds by number, which that app's review misses
    d[f'{TR}-hist'][0].pop('qt')
    return d


def parity(browser, name):
    page, storage, lang = PARITY[name]
    storage = storage or simulation(browser)
    errs, out, saved = [], [], []
    for new in (False, True):
        p = side(browser, new, page, storage, lang)
        o = p.evaluate(READ)
        d = p.evaluate(DUMP)
        for k, v in d.items():
            if re.fullmatch(TR + r'-e\w+', k):  # the current app also saves the place, the case study and `rv` whenever a case study opens
                d[k] = without(v, 'cur', 'caseOpen')
        if not new:
            for q in [o, *o.get('questions', [])]:
                q['links'] = [path(x) for x in q['links']]
            if page.startswith('review') and not any('qr' in r for r in d[f'{TR}-hist']):
                o['links'].remove(f'/{TR}/attempt/1/')
            if 'code' in o:
                o['code'] = o['code'].replace('time NaNm', 'time 75m')
        else:  # the backup notice's button is a link here: the backup dialog is on the home page
            o['links'] = [x for x in o['links'] if x != '/']
            for q in o.get('questions', []):
                q['links'] = [path(x) for x in q['links']]
        out.append(o)
        saved.append(d)
        errs += [f"{name}: JS error in the {'new' if new else 'current'} app: {e}" for e in p.context.errors]
        p.context.close()
    a, b = out
    if len(a.get('questions', [0] * 45)) < 45:
        errs.append(f'{name}: only {len(a["questions"])} questions compared')
    d = diff(a, b) + diff(*saved, '.saved')
    return a, errs + [f'{name}: {x}' for x in d[:6]]


# ---------- the new pages alone ----------
IMG = '<img src=x onerror="window.hacked=1">'
E1 = {**BASE, f'{TR}-e1': {**S1, **SEEN}, f'{TR}-hist': [R1]}
side_text = lambda p: re.sub(r'\s+', ' ', p.inner_text('#side'))
st = lambda p, k=f'{TR}-e1': p.evaluate(DUMP).get(k)


def own(browser, part):
    errs = []
    check = lambda ok, msg: ok or errs.append(msg)

    def tab(ctx, page, wait='#side .cell'):
        p = ctx.new_page()
        p.on('pageerror', lambda e: errs.append(f'JS error on {page}: {e}'))
        p.goto(f'{NEW}/{TR}/{page}')
        if wait:
            p.wait_for_selector(wait)
        return p

    def new(storage, **kw):
        ctx = browser.new_context(**{'viewport': {'width': 1280, 'height': 900}, **kw})
        ctx.set_default_timeout(8000)
        p = ctx.new_page()
        p.goto(NEW + '/fonts/')
        p.evaluate('s => { for (const k in s) localStorage.setItem(k, JSON.stringify(s[k])) }', storage)
        p.close()
        return ctx
    part(new, tab, check)
    return errs


def times(new, tab, check):
    # seconds per question, saved by the current app (display number), the new exam room (id) or both
    qt = {'1': 40, 'e1q2': 7, '2': 5, 'e1q3': 200}
    ctx = new({**BASE, f'{TR}-e1': {**S1, **SEEN, 'qt': qt}, f'{TR}-hist': [{**R1, 'qt': qt}]})
    p = tab(ctx, 'review/1/')
    check('Average 0:05 per question · 1 took over 3 min · Slowest: Q3 3:20, Q1 0:40, Q2 0:12' in side_text(p), f'time per question: {side_text(p)[300:700]}')
    p.click('#grid [data-g="1"]')
    check('0:12 on this question' in p.inner_text('#sheet'), 'the time on a question is missing')
    ctx.close()


def popup(new, tab, check):
    # the results popup opens once; closing gives focus back; reading leaves everything else as it was
    ctx = new({**BASE, f'{TR}-e1': without(S1, 'recorded')})
    p = tab(ctx, 'review/1/')
    check(p.is_visible('#dlg.on') and st(p)['seenSummary'] and len(st(p, TR + '-hist')) == 1, 'no results popup, or the exam was not recorded')
    p.keyboard.press('Escape')
    p.click('[data-act=results]')
    p.keyboard.press('Escape')
    check(p.evaluate("document.activeElement.dataset.act") == 'results', 'focus is lost after the results')
    before = p.evaluate(DUMP)
    p.reload()
    p.wait_for_selector('#side .cell')
    check(not p.locator('#dlg.on').count(), 'the results popup opens again')
    for b in ('[data-filter=wrong]', '[data-act=next]', '#grid [data-g="4"]', '[data-act=prev]'):
        p.click(b)
    check(p.evaluate(DUMP) == before, 'reading a review changed the saved data')
    p.click('#grid [data-g="0"]')
    if p.locator('details.case summary').count():
        p.click('details.case summary')
        p.wait_for_function(f"JSON.parse(localStorage.getItem('{TR}-e1')).caseOpen === false")
        check({**before, f'{TR}-e1': {**before[f'{TR}-e1'], 'caseOpen': False}} == p.evaluate(DUMP), 'closing the case study changed more than that')
        p.click('#grid [data-g="1"]')
        p.reload()
        p.wait_for_selector('#side .cell')
        check(not p.locator('details.case[open]').count(), 'the case study is open again')
    else:
        check(False, 'exam 1 question 1 has no case study')
    ctx.close()


def attempts(new, tab, check):
    # attempts are read-only, whatever is pressed
    ctx = new(AGAIN)
    p = tab(ctx, 'attempt/3/')
    p.wait_for_timeout(100)
    before = p.evaluate(DUMP)
    check(not p.locator('[data-act=retake]').count(), 'an earlier attempt offers a retake')
    for i in range(p.locator('#grid .cell').count()):
        p.click(f'#grid [data-g="{i}"]')
        for d in p.locator('#sheet summary').all():
            d.click()
        for o in p.locator('#sheet .opt').all()[:1]:
            o.click(force=True)
    p.wait_for_timeout(100)
    check(p.evaluate(DUMP) == before, 'an attempt page changed the saved data')
    # addresses that show something else
    for page, to in (('attempt/5/', 'review/1/'), ('attempt/9/', ''), ('attempt/', ''), ('review/sim/', ''), ('review/3/', 'exam/3/')):
        q = tab(ctx, page, None)
        try:
            q.wait_for_url(f'{NEW}/{TR}/{to}', timeout=5000)
        except Exception:
            check(False, f'{page} goes to {q.url}')
        q.close()
    # links lead to pages that exist
    links = set()
    for page in ('review/1/', 'attempt/3/', 'attempt/2/'):
        q = tab(ctx, page, '.big')
        for i in range(q.locator('#grid .cell').count()):
            q.click(f'#grid [data-g="{i}"]')
            links |= set(q.evaluate("[...document.querySelectorAll('main a[href]')].map(a => a.getAttribute('href')).filter(h => h.startsWith('/'))"))
        q.close()
    pages = {}
    for h in sorted(links):
        u, _, frag = h.partition('#')
        if u not in pages:
            r = ctx.request.get(NEW + u)
            pages[u] = r.text() if r.ok else ''
        check(pages[u] and (not frag or f'id="{frag}"' in pages[u]), f'broken link: {h}')
    check(len(links) > 30, f'only {len(links)} links checked')
    ctx.close()


def retakes(new, tab, check):
    # a retake asks twice, keeps the finished attempt, and an old review tab never wipes an exam in progress
    ctx = new(E1)
    p, old = tab(ctx, 'review/1/'), tab(ctx, 'review/1/')
    p.click('.racts [data-act=retake]')
    check(p.inner_text('.racts [data-act=retake]') == 'Click again to start over' and st(p)['done'], 'one click starts the exam over')
    p.click('.racts [data-act=retake]')
    p.wait_for_url('**/exam/1/')
    p.click('#sheet [data-o=B]')
    now = st(p)
    check(not now['done'] and list(now['ans'].values()) == ['B'] and st(p, TR + '-hist') == [R1], 'a retake did not start fresh or changed the history')
    old.click('.racts [data-act=retake]')
    old.click('.racts [data-act=retake]')
    old.wait_for_url('**/exam/1/')
    old.wait_for_selector('#grid .cell')
    check(st(old)['ans'] == now['ans'], 'an old review tab wiped the exam in progress')
    p.goto(f'{NEW}/{TR}/attempt/1/')
    p.wait_for_selector('#side .cell')
    check(R1['date'] in p.inner_text('.crumb'), 'the finished attempt is not kept')
    # storage is full: the page says so and stays
    full = new(E1)
    q = tab(full, 'review/1/')
    q.evaluate("Storage.prototype.setItem = () => { throw new DOMException('no', 'QuotaExceededError') }; 0")
    q.click('.racts [data-act=retake]')
    q.click('.racts [data-act=retake]')
    q.get_by_text("Couldn't start over").wait_for()
    check(st(q)['done'] and q.evaluate('document.documentElement.scrollWidth <= innerWidth'), 'a retake that was not saved is lost')
    full.close()
    # a review the browser kept for Back, after the exam was started again
    p.evaluate("window.dispatchEvent(new PageTransitionEvent('pageshow', {persisted: true}))")
    p.wait_for_load_state()
    ctx.close()
    ctx = new(E1)
    p = tab(ctx, 'review/1/')
    p.evaluate("s => localStorage.setItem('dp700-e1', s)", json.dumps(now))
    p.click('details.case summary') if p.locator('details.case summary').count() else None
    p.wait_for_timeout(100)
    check(st(p) == now, 'an old review tab wrote over an exam in progress')
    p.evaluate("window.dispatchEvent(new PageTransitionEvent('pageshow', {persisted: true}))")
    p.wait_for_url('**/exam/1/', timeout=5000)
    ctx.close()


def hostile(new, tab, check):
    # HTML in an imported backup shows as text
    ids = [q['id'] for q, _ in exam(1)]
    bad = {**BASE, 'bf-last-backup': IMG, f'{TR}-e1': {**S1, 'ans': {i: IMG for i in ids}, 'conf': {i: IMG for i in ids}, 'flag': {i: IMG for i in ids}, 'qt': {i: IMG for i in ids}, 'left': IMG},
           f'{TR}-hist': [{'n': 1, 'date': IMG, 'score': IMG, 'count': IMG, 'topics': {IMG: [IMG, IMG]}},
                          {**R1, 'date': IMG, 'score': IMG, 'count': IMG, 'secs': IMG, 'topics': {IMG: [IMG, IMG]}, 'a': {i: IMG for i in ids}, 'cf': {i: IMG for i in ids}, 'fl': {i: IMG for i in ids},
                           'qr': [[i, 1, IMG, IMG] for i in ids]}, {**R1, 'date': IMG}]}
    bad[f'{TR}-hist'].append(bad[f'{TR}-hist'][1])
    ctx = new(bad)
    for page in ('review/1/', 'attempt/1/', 'attempt/2/', 'attempt/3/'):
        p = tab(ctx, page, '.big')
        for b in ('[data-act=close]', '#grid [data-g="3"]', '[data-act=results]', '#dlg [data-act=close]', '[data-act=code]', '#dlg [data-act=close]', '[data-act=share]'):
            if p.locator(b).count():
                p.click(b)
        p.wait_for_timeout(50)
        check(not p.evaluate("window.hacked || document.querySelectorAll('img[src=x]').length"), f'{page}: HTML from a backup became part of the page')
        check(IMG in p.inner_text('.crumb') or page.startswith('review'), f'{page}: the date is not shown as saved')
        p.close()
    ctx.close()


def share(new, tab, check):
    # the key can't be loaded
    ctx = new(E1)
    ctx.route('**/key1.json', lambda r: r.abort())
    p = tab(ctx, 'review/1/', None)
    p.get_by_text("Couldn't load this page").wait_for(timeout=5000)
    ctx.close()

    # share card
    ctx = new(E1, permissions=['clipboard-read', 'clipboard-write'], accept_downloads=True)
    p = tab(ctx, 'review/1/')
    p.click('[data-act=share]')
    check(p.evaluate("document.querySelector('#dlgIn img').naturalWidth") == 1200, 'the share card does not render')
    p.click('[data-share=copy]')
    p.wait_for_function("document.querySelector('[data-share-msg]').textContent")
    check(p.evaluate("navigator.clipboard.read().then(x => x[0].types.join())") == 'image/png', 'the share card is not copied')
    with p.expect_download() as d:
        p.click('#dlgIn a[download]')
    check(open(d.value.path(), 'rb').read(8) == b'\x89PNG\r\n\x1a\n', 'the share card does not download')
    p.keyboard.press('Escape')
    p.click('[data-act=code]')
    p.click('[data-act=copy]')
    p.wait_for_function("document.querySelector('[data-copied]').textContent")
    check(p.evaluate('navigator.clipboard.readText()') == p.input_value('#code'), 'the answer code is not copied')
    ctx.close()


def widths(w):
    def run(new, tab, check):
        # search, language, keyboard; nothing cut off
        ctx = new(FULL, viewport={'width': w, 'height': 800})
        p = tab(ctx, 'review/6/')
        on = lambda s: p.evaluate('s => document.activeElement.matches(s)', s)
        for s, want in (('[data-act=next]', '[data-act=next]'), ('[data-act=prev]', '[data-act=next]'), ('[data-filter=wrong]', '[data-filter=wrong]'), ('#grid [data-g="4"]', '[data-g="4"]')):
            p.focus(s)
            p.keyboard.press('Enter')
            check(on(want), f'{w}px: focus is lost after {s}')
        p.click('[data-filter=all]')
        p.focus('#q')
        p.keyboard.type('zzzz')
        check(on('#q') and p.inner_text('#sheet').strip() == 'No question matches.' and p.inner_text('#prog') == '0 questions match', f"{w}px: an empty search shows {p.inner_text('#sheet')[:80]!r}")
        for _ in 'zzzz':
            p.keyboard.press('Backspace')
        p.keyboard.type('spark')
        at = p.inner_text('#sheet .qn')
        p.keyboard.press('ArrowRight')
        check(on('#q') and p.inner_text('#sheet .qn') == at, f'{w}px: an arrow key in the search box changed the question')
        n = re.search(r'\d+', p.inner_text('#prog'))[0]
        p.click('[data-act=settings]')
        p.click('[data-lang=pt]')
        p.keyboard.press('Escape')
        check(p.input_value('#q') == 'spark' and p.inner_text('#prog') == f'{n} questões encontradas' and 'Pontuação' not in side_text(p) and 'Nota' in side_text(p) and 'Revisar' in p.inner_text('.crumb'),
              f'{w}px: switching language lost the search or left English')
        check(p.title() == 'Simulado 6 · Revisar · DP-700 · Badgefier' and 'Simulado 6 · Revisar' in p.text_content('h1'), f'{w}px: the title is not in Portuguese: {p.title()}')
        p.fill('#q', '')
        fits = '''() => { const q = document.querySelector('#q'), s = getComputedStyle(q), c = document.createElement('canvas').getContext('2d'); c.font = s.font;
          return c.measureText(q.placeholder).width <= q.clientWidth - parseFloat(s.paddingLeft) - parseFloat(s.paddingRight) - 20 }'''
        check(p.evaluate(fits), f'{w}px: the search box cuts its hint off')
        for page in ('review/6/', 'review/1/', 'attempt/2/'):
            p.goto(f'{NEW}/{TR}/{page}')
            p.wait_for_selector('.big')
            for i in range(max(1, p.locator('#grid .cell').count())):
                if p.locator('#grid .cell').count():
                    p.click(f'#grid [data-g="{i}"]')
                    for d in p.locator('#sheet details:not([open]) summary').all():
                        d.click()
                cut = p.evaluate(CUT)
                check(not cut and p.evaluate('document.documentElement.scrollWidth <= innerWidth'), f'{w}px: {page} question {i + 1} runs out of its box: {cut}')
            if p.locator('[data-act=results]').count():
                p.click('[data-act=results]')
                check(p.evaluate("[...document.querySelectorAll('#dlgIn, #dlgIn .bar, #dlgIn .rstat, #dlgIn .rstat div')].every(e => e.scrollWidth <= e.clientWidth)"), f'{w}px: the results cut text off')
        ctx.close()
    return run


OWN = {'times': times, 'popup': popup, 'attempts': attempts, 'retakes': retakes, 'hostile': hostile, 'share': share, **{f'{w}px': widths(w) for w in (1280, 390, 360)}}


def job(name):
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        try:
            return own(b, OWN[name]) if name in OWN else parity(b, name)[1]
        except Exception as e:
            return [f'{name}: {type(e).__name__}: {str(e)[:600]}']
        finally:
            b.close()


if __name__ == '__main__':
    names = [n for n in [*OWN, *PARITY] if len(sys.argv) < 2 or sys.argv[1] in n]
    with ThreadPoolExecutor(6) as ex:
        errors = [e for r in ex.map(job, names) for e in r]
    for e in errors:
        print('FAIL', e)
    print('review:', len(names), 'runs', 'FAILED' if errors else 'ok')
    old_srv.shutdown(), new_srv.shutdown()
    sys.exit(1 if errors else 0)
