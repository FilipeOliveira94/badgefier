"""The new site's exam room against the current app's, in a browser: the same actions, with the clock paused and moved
by hand, must show the same text and leave the same saved data after every step (exam state, history, review cards).
Then what only the new room has to get right: no answer key before the end, one record per attempt whatever tab or
Back does, a key that won't load, blocked storage, keyboard focus and phone widths.

The one intended difference: seconds per question are saved by question id (the current app uses the display number,
which its review never finds), so `qt` is compared by question.

Usage: python3 build.py && (cd web && npm run build) && python3 tests/web_room.py   (needs requirements-dev.txt)
"""
import datetime, functools, json, os, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from playwright.sync_api import sync_playwright
from pages_server import serve

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TR = 'dp700'
T0 = datetime.datetime(2026, 12, 1, 9, 0, 0)
old_srv, OLD = serve(os.path.join(ROOT, 'site'))
new_srv, NEW = serve(os.path.join(ROOT, 'web', 'dist'))
data = lambda f: json.load(open(os.path.join(ROOT, 'site', 'data', f), encoding='utf-8'))
EX = data(f'{TR}/exam1.json')
KEY = {k['id']: k['ans'] for k in data(f'{TR}/key1.json')}
KINDS = {}
for i_, q_ in enumerate(EX['qs']):
    KINDS.setdefault(q_['kind'], i_)
CASE = next(i for i, q in enumerate(EX['qs']) if q.get('case'))
DUMP = "Object.fromEntries(Object.keys(localStorage).map(k => [k, JSON.parse(localStorage.getItem(k))]))"
TEXT = '''() => { const t = s => { const e = document.querySelector(s); return e ? e.innerText.replace(/\\s+/g, ' ').trim() : '' };
  const on = document.querySelector('#dlg.on');
  return {sheet: t('#sheet'), side: t('#side'), dialog: on ? t('#dlgIn') + ' | ' + document.querySelector('#code').value : '',
    cells: [...document.querySelectorAll('#grid .cell')].map(c => [...c.classList].sort().join(' ')), low: document.querySelector('#clock').classList.contains('low'),
    pressed: [...document.querySelectorAll('.room [aria-pressed], .room [aria-checked]')].map(b => b.innerText.trim() + (b.ariaPressed || b.ariaChecked)),
    pace: document.querySelector('#pace').innerHTML.replace(/\\s/g, '')} }'''

# Opening a case study saves from its `toggle` event, which the browser sends a little later. Events come in order, so
# once a <details> opened now has sent its own, every earlier one has been handled.
SETTLE = "new Promise(r => { const d = document.createElement('details'); d.addEventListener('toggle', () => { d.remove(); r() }); document.body.append(d); d.open = true })"

# Text that ends to the right of its card or option (code blocks scroll on their own, so they don't count).
CUT = '''() => { const out = [], w = document.createTreeWalker(document.querySelector('#sheet'), NodeFilter.SHOW_TEXT), r = document.createRange();
  while (w.nextNode()) { const n = w.currentNode, e = n.parentElement; if (!n.data.trim() || e.closest('pre, select')) continue;
    r.selectNodeContents(n); if (r.getBoundingClientRect().right > (e.closest('.opt, .yn, .oitem, .case') || document.querySelector('#sheet')).getBoundingClientRect().right) out.push(n.data.slice(0, 60)) }
  return out.join(' | ') }'''


@functools.cache
def ids(n):
    """Display number -> question id. A simulation's come from the core module, which the golden tests hold to the current app."""
    if not n.startswith('s'):
        return {str(q['n']): q['id'] for q in data(f'{TR}/exam{n}.json')['qs']}
    js = """import { readFileSync } from 'node:fs'; import { createCore, MemoryStorage, loadPublic } from './web/src/lib/core/index.ts';
      const f = p => JSON.parse(readFileSync('site/data/' + p)), tr = f('catalog.json').tracks.find(t => t.id === process.argv[1]);
      const loader = { exam: async (t, n) => f(`${t}/exam${n}.json`), key: async (t, n) => f(`${t}/key${n}.json`) };
      const ex = await loadPublic(createCore({ storage: new MemoryStorage(), tracks: [tr], loader }), tr, process.argv[2]);
      console.log(JSON.stringify(Object.fromEntries(ex.qs.map(q => [q.n, q.id]))))"""
    return json.loads(subprocess.run(['node', '--input-type=module', '-e', js, TR, n], cwd=ROOT, check=True, capture_output=True, text=True).stdout)


class Side:
    """One of the two apps, open in its own browser context."""
    def __init__(self, browser, new, storage=None, w=1280):
        self.new, self.base, self.errors = new, NEW if new else OLD, []
        self.ctx = browser.new_context(viewport={'width': w, 'height': 900})
        self.page = p = self.ctx.new_page()
        p.on('pageerror', lambda e: self.errors.append(str(e)))
        p.goto(self.base + '/fonts/')
        p.evaluate('s => { for (const k in s) localStorage.setItem(k, JSON.stringify(s[k])) }', storage or {})
        p.clock.install(time=T0)
        p.clock.pause_at(T0 + datetime.timedelta(minutes=1))

    def open(self, n=1):
        p = self.page
        if self.new:
            p.goto(f'{self.base}/{TR}/exam/{n}/')
        elif str(n).startswith('s'):  # "New simulation" lists it, then opens it; the new site's button is a link
            p.goto(f'{self.base}/#{TR}')
            p.click('[data-act=newsim]')
        else:
            p.goto('about:blank')
            p.goto(f'{self.base}/#{TR}-exam-{n}')
        p.wait_for_selector('#grid .cell')
        p.evaluate(SETTLE)

    def do(self, a, x=None):
        p = self.page
        if a == 'click':
            p.click(x)
        elif a == 'key':
            p.keyboard.press(x)
        elif a == 'blank':
            p.select_option(f'select[data-dd="{x[0]}"]', x[1])
        elif a == 'time':
            p.clock.run_for(x * 1000)
        elif a == 'jump':  # a question listed as unrated in the finish dialog
            p.click(f'#dlg .lnk >> nth={x}')
        elif a == 'lang':
            p.click('[data-act=settings]')
            p.click(f'[data-lang={x}]')
            p.wait_for_timeout(0)
            p.keyboard.press('Escape')
            p.wait_for_selector('#grid .cell')
        elif a == 'leave':
            p.click(f'{x} [data-act=exit]')
            p.wait_for_url(lambda u: 'exam' not in u)
        elif a == 'open':
            self.open(x)
        elif a == 'complete':
            p.click('[data-act=complete]')
            p.wait_for_url(re.compile('review'))
            p.wait_for_function(f"(JSON.parse(localStorage.getItem('{TR}-hist')) || []).length === {x}")
        p.evaluate(SETTLE)
        # with pacing on, the current app shows an action in the pace line only at the next second
        if a not in ('time', 'complete', 'leave') and p.evaluate("localStorage.getItem('bf-pacing')") == 'true':
            p.clock.run_for(1000)
        p.evaluate(SETTLE)

    def saved(self):
        d = self.page.evaluate(DUMP)

        def by_id(st, key):
            qt = {}
            for k, v in (st.get('qt') or {}).items():
                i = ids(key).get(k, k)
                qt[i] = qt.get(i, 0) + v
            return {**st, **({'qt': qt} if qt else {})}
        for k in list(d):
            m = re.fullmatch(TR + r'-e(s?\d+)', k)
            if m:
                d[k] = by_id(d[k], m[1])
                if d[k].get('done'):  # the current app's review writes these three
                    for x in ('seenSummary', 'cur', 'caseOpen'):
                        d[k].pop(x, None)
            elif k == TR + '-hist':
                d[k] = [by_id(r, str(r['n'])) for r in d[k]]
        srs = {k: v for k, v in d.pop('bf-srs', {}).items() if k != f'_seeded_{TR}'}  # the track page's marker (#67)
        if srs:
            d['bf-srs'] = srs
        return d


def diff(a, b, path=''):
    if isinstance(a, dict) and isinstance(b, dict):
        return [x for k in sorted(set(a) | set(b)) for x in diff(a.get(k, '(none)'), b.get(k, '(none)'), f'{path}.{k}')]
    if isinstance(a, list) and isinstance(b, list) and len(a) == len(b):
        return [x for i, (y, z) in enumerate(zip(a, b)) for x in diff(y, z, f'{path}[{i}]')]
    return [] if a == b else [f'{path[1:]}: current {str(a)[:300]!r}, new {str(b)[:300]!r}']


g = lambda i: ('click', f'[data-g="{i}"]')
opt = lambda o: ('click', f'#sheet [data-o={o}]')
conf = lambda c: ('click', f'[data-conf={c}]')
act = lambda a: ('click', f'.room [data-act={a}]')
ANSWERS = [
    ('time', 3), opt('B'), conf('s'), act('next'), opt('A'), ('time', 9), act('flag'), act('next'), act('prev'), act('flag'), act('flag'),
    ('key', 'ArrowRight'), ('key', 'ArrowRight'), ('key', 'ArrowLeft'), ('time', 61),
    g(KINDS['m2']), opt('A'), opt('C'), opt('D'), opt('C'), conf('u'), conf('u'), conf('s'), ('time', 12),
    g(KINDS['yn']), ('click', '[data-yn="0"][data-v=Y]'), ('click', '[data-yn="2"][data-v=N]'), ('click', '[data-yn="1"][data-v=Y]'), conf('u'),
    g(KINDS['order']), ('click', '[data-act=keeporder]'), ('click', '[data-mv="0"][data-d="1"]'), ('time', 200),
    g(KINDS['dd']), ('blank', (0, 'B')), ('blank', (0, '')), ('blank', (0, 'A')),
    act('pacing'), ('time', 700), act('conftog'), act('next'), act('conftog'),
]
CASES = [g(CASE), ('click', '[data-tab="1"]'), ('time', 1), ('click', 'details.case summary'), act('next'), ('click', 'details.case summary'), g(CASE)]
PAUSE = [act('pause'), ('time', 30), ('click', '#pauseov [data-act=resume]'), ('time', 5), act('pause'), ('leave', '#pauseov'), ('open', 1), ('time', 5),
         ('click', '#pauseov [data-act=resume]'), ('time', 11)]
FINISH = [act('finish'), ('time', 2), ('click', '#dlg [data-act=close]'), act('finish'), ('jump', 0), g(49), act('next'), ('key', 'Escape'), act('finish'), ('complete', 1)]
BANK = {f'{TR}-bank': next(t for t in data('catalog.json')['tracks'] if t['id'] == TR).get('bank', 1)}  # without it, the bank reset clears the track
STARTED = {'bf-schema': 3, **BANK, f'{TR}-e1': {'ans': {'e1q1': 'A', 'e1q2': 'C', 'e1q3': 'B'}, 'flag': {'e1q2': True}, 'conf': {'e1q1': 's', 'e1q3': 'u'}, 'left': 1234, 'done': False,
                                       'cur': 6, 'qt': {'1': 40, '2': 7}, 'rv': {'e1q1': 1, 'e1q2': 99, 'e1q3': 98}}}
LATE = [('time', 640), ('time', 1240), act('next')]  # under ten minutes, then past zero
# saved by the first version of the app: keys by display number, no bf-schema; exam 3 is the fixture's exam 2, unfinished
SCHEMA1 = {k: json.loads(v) for k, v in json.load(open(os.path.join(ROOT, 'tests', 'fixtures', 'schema1-dp700.json'), encoding='utf-8'))['keys'].items()}
SCHEMA1[f'{TR}-e3'] = {**{k: v for k, v in SCHEMA1[f'{TR}-e2'].items() if k != 'recorded'}, 'done': False, 'left': 905}

PARITY = {
    'a whole exam': (1, {}, ANSWERS + CASES + PAUSE + FINISH),
    'em português': (1, {'bf-lang': 'pt'}, ANSWERS + CASES + PAUSE + FINISH),
    'resumed, with changed questions': (1, STARTED, [g(1), opt('A'), g(2), opt('B'), opt('C'), g(0), ('lang', 'pt'), act('next'), ('lang', 'en')] + LATE + FINISH[-2:]),
    'saved by the first version': (3, SCHEMA1, [act('prev'), ('time', 4), act('prev'), ('time', 20), act('finish'), ('complete', 1 + len(SCHEMA1[f'{TR}-hist']))]),
    'simulation': ('s1', {}, [opt('A'), conf('s'), ('time', 21), act('next'), g(30), act('flag'), ('time', 10), act('finish'), ('complete', 1)]),
}


def parity(browser, name):
    n, storage, steps = PARITY[name]
    errs, sides = [], [Side(browser, new, storage) for new in (False, True)]
    for s in sides:
        s.open(n)
    for i, step in enumerate([('start',)] + steps):
        if i:
            for s in sides:
                s.do(*step)
        a, b = [s.saved() for s in sides]
        if step[0] != 'complete' and step[0] != 'leave':
            a['screen'], b['screen'] = [s.page.evaluate(TEXT) for s in sides]
        for k in ('bf-theme',):
            a.pop(k, None), b.pop(k, None)
        d = diff(a, b)
        if d:
            errs += [f'{name}, step {i} {step}: {x}' for x in d[:4]]
            break
    if storage is STARTED and not errs:
        rec = sides[1].page.evaluate(DUMP)[TR + '-hist'][0]
        if rec['secs'] != 6000 or rec['qt'].get('1') != 40 or rec['a'].get('e1q1') != 'A' or not rec['qt'].get('e1q2'):
            errs.append(f"{name}: earlier times were rewritten: {rec['qt']}")
    for s in sides:
        errs += [f"{name}: JS error in the {'new' if s.new else 'current'} app: {e}" for e in s.errors]
        s.ctx.close()
    return len(steps), errs


def failures(browser):
    errs = []
    check = lambda ok, msg: ok or errs.append(msg)
    url = f'{NEW}/{TR}/exam/1/'
    hist = lambda p: len(p.evaluate(f"JSON.parse(localStorage.getItem('{TR}-hist')) || []"))

    def tab(ctx, to=url, deaf=False):
        p = ctx.new_page()
        if deaf:  # never hears of other tabs' saves; its clock is stopped, so only the test's click saves
            p.add_init_script("window.addEventListener('storage', e => e.stopImmediatePropagation())")
            p.clock.install(time=T0)
            p.clock.pause_at(T0 + datetime.timedelta(minutes=1))
        p.on('pageerror', lambda e: errs.append(f'JS error: {e}'))
        p.goto(to)
        return p

    def complete(p):
        p.click('.room [data-act=finish]')
        p.click('[data-act=complete]')

    # the key stays away until the end, Back after finishing, two tabs, a page restored by the browser
    ctx = browser.new_context()
    keys = []
    ctx.on('request', lambda r: '/key' in r.url and keys.append(r.url))
    one = tab(ctx, f'{NEW}/{TR}/')
    one.click(f'.ex[data-exam="1"] a[href="/{TR}/exam/1/"]')
    one.click('#sheet [data-o=A]')
    two, three = tab(ctx), tab(ctx, deaf=True)
    check(two.get_attribute('#sheet [data-o=A]', 'aria-checked') == 'true', 'a second tab does not show the saved answer')
    one.click('[data-act=next]')
    one.click('.room [data-act=finish]')
    check(not keys, f'the answer key was downloaded during the exam: {keys}')
    one.dblclick('[data-act=complete]')
    one.wait_for_url('**/review/1/')
    two.wait_for_url('**/review/1/', timeout=5000)
    one.wait_for_selector('#dlg.on')  # the review has opened its results, and saved that it did
    done = one.evaluate(DUMP)
    check(len(done[TR + '-hist']) == 1 and done[TR + '-e1']['done'], f"finishing recorded {len(done[TR + '-hist'])} attempts")
    three.click('#sheet [data-o=B]')  # this tab missed the event: its next save finds the exam finished
    three.wait_for_url('**/review/1/', timeout=5000)
    check(one.evaluate(DUMP) == done, 'a tab left open wrote over a finished exam')
    one.go_back()
    check(one.url == f'{NEW}/{TR}/', f'Back after finishing goes to {one.url}')
    one.goto(url)
    one.wait_for_url('**/review/1/')
    # an exam page as the browser keeps it for Back: answered further in another tab, then finished
    ctx2 = browser.new_context()
    kept = tab(ctx2)
    kept.click('#sheet [data-o=B]')
    kept.evaluate("s => { localStorage.setItem('dp700-e1', s) }", json.dumps({**done[TR + '-e1'], 'done': False, 'recorded': False, 'cur': 1, 'ans': {'e1q1': 'A', 'e1q2': 'D'}}))
    kept.evaluate("window.dispatchEvent(new PageTransitionEvent('pageshow', {persisted: true}))")
    check(kept.get_attribute('#sheet [data-o=D]', 'aria-checked') == 'true' and 'Question 2 ' in kept.inner_text('#sheet'), 'a restored page shows an old state')
    kept.evaluate("s => { localStorage.setItem('dp700-e1', s) }", json.dumps(done[TR + '-e1']))
    kept.evaluate("window.dispatchEvent(new PageTransitionEvent('pageshow', {persisted: true}))")
    kept.wait_for_url('**/review/1/')
    check(kept.evaluate("localStorage.getItem('dp700-e1')") == json.dumps(done[TR + '-e1']), 'a restored page wrote over a finished exam')
    ctx2.close()
    ctx.close()

    # the answer key can't be loaded: the exam stays open, and trying again records it once
    ctx = browser.new_context()
    p = tab(ctx)
    p.click('#sheet [data-o=C]')
    held = []
    ctx.route('**/key1.json', held.append)
    complete(p)
    p.wait_for_function("document.querySelector('#dlgIn').inert")
    held[0].abort()
    p.wait_for_function("document.querySelector('[data-err]').textContent")
    check("Couldn't load the answer key" in p.inner_text('[data-err]'), 'no message when the answer key fails to load')
    check(hist(p) == 0 and not p.evaluate("JSON.parse(localStorage.getItem('dp700-e1')).done"), 'a failed key download finished the exam')
    ctx.unroute('**/key1.json')
    p.click('[data-act=complete]')
    p.wait_for_url('**/review/1/')
    check(hist(p) == 1, f'{hist(p)} records after the second try')
    ctx.close()

    # storage blocked, and full
    for how, js in (('blocked', "Object.defineProperty(window, 'localStorage', {get() { throw new DOMException('no', 'SecurityError') }})"),
                    ('full', "Storage.prototype.setItem = () => { throw new DOMException('no', 'QuotaExceededError') }")):
        ctx = browser.new_context()
        ctx.add_init_script(js)
        p = tab(ctx)
        p.click('#sheet [data-o=D]')
        check(p.is_visible('[data-slot=unsaved]'), f'storage {how}: no notice')
        p.click('[data-act=next]')
        check('Question 2' in p.inner_text('#sheet'), f'storage {how}: the exam does not go on')
        complete(p)
        p.wait_for_function("document.querySelector('[data-err]').textContent")
        check(p.url == url and '1:D' in p.input_value('#code'), f'storage {how}: the answers were lost')
        ctx.close()

    # questions can't be loaded
    ctx = browser.new_context()
    ctx.route('**/exam1.json', lambda r: r.abort())
    p = tab(ctx)
    p.get_by_text("Couldn't load this page").wait_for(timeout=5000)
    ctx.close()

    # keyboard focus stays on the control used; paused, nothing behind the notice can be reached; phone widths
    for w in (1280, 390, 360):
        ctx = browser.new_context(viewport={'width': w, 'height': 800})
        p = tab(ctx)
        p.wait_for_selector('#grid .cell')
        on = lambda s: p.evaluate('s => document.activeElement.matches(s)', s)
        for s, want in (('#sheet [data-o=B]', '[data-o=B]'), ('[data-conf=u]', '[data-conf=u]'), ('[data-act=flag]', '[data-act=flag]'), ('[data-act=next]', '[data-act=next]'),
                        ('[data-act=prev]', '[data-act=next]'), ('[data-act=pacing]', '[data-act=pacing]'), ('[data-g="4"]', '[data-g="4"]'), ('[data-act=pause]', '[data-act=resume]')):
            p.focus(s)
            p.keyboard.press('Enter')
            check(on(want), f'{w}px: focus is lost after {s}')
        p.click('[data-act=resume]')
        p.click('#sheet [data-o]')  # answered but not rated: the dialog has its note
        p.click('.room [data-act=finish]')
        check(p.locator('#dlg [data-jump]').count() == 1 and p.evaluate("[...document.querySelectorAll('#dlgIn, #dlgIn .pnote')].every(e => e.scrollWidth <= e.clientWidth)"), f'{w}px: the finish dialog cuts text off')
        p.keyboard.press('Escape')
        check(on('[data-act=finish]'), f'{w}px: focus is lost after the finish dialog')
        p.click('[data-act=pause]')
        for _ in range(60):
            p.keyboard.press('Tab')
            if p.evaluate("!!document.activeElement.closest('.room') && !document.activeElement.closest('#pauseov')"):
                errs.append(f'{w}px: Tab reaches the paused exam')
                break
        p.keyboard.press('ArrowRight')
        p.click('[data-act=resume]')
        check('Question 5 ' in p.inner_text('#sheet'), f'{w}px: an arrow key moved a paused exam')
        check(on('[data-act=pause]'), f'{w}px: focus is lost after Resume')
        for i in range(len(EX['qs'])):
            p.click(f'[data-g="{i}"]')
            cut = p.evaluate(CUT)
            check(not cut and p.evaluate('document.documentElement.scrollWidth <= innerWidth'), f'{w}px: question {i + 1} runs out of its box: {cut}')
        ctx.close()
    return 1, errs


def job(name):
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        try:
            return name, (failures(b) if name == 'failures' else parity(b, name))
        except Exception as e:
            return name, (0, [f'{name}: {type(e).__name__}: {str(e)[:600]}'])
        finally:
            b.close()


errors, steps = [], 0
with ThreadPoolExecutor(3) as ex:
    for name, (k, e) in ex.map(job, [*PARITY, 'failures']):
        errors += e
        steps += k
old_srv.shutdown()
new_srv.shutdown()
for e in errors:
    print('FAIL', e)
print(f'exam room: {len(PARITY)} runs ({steps - 1} actions) against the current app, failures, focus and widths,', 'FAILED' if errors else 'ok')
sys.exit(1 if errors else 0)
