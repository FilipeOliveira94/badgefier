"""The exam room in a browser: with the clock paused and moved by hand, every action must show the right question,
answers, marks, clock and counts, and leave exactly the expected saved data (exam state, history, review cards). What to
expect comes from `Room` below, a small model of the rules in CLAUDE.md, and from tests/expected.py.
Then the failure paths: no answer key before the end, one record per attempt whatever tab or Back does, a key that won't
load, blocked storage, keyboard focus and phone widths.

Usage: python3 build.py && (cd web && npm run build) && python3 tests/web_room.py   (needs requirements-dev.txt)
"""
import copy, datetime, json, os, re, sys
from concurrent.futures import ThreadPoolExecutor
from playwright.sync_api import sync_playwright
from expected import DUMP, ROOT, answered, core, data, diff, load, record
from pages_server import serve

TR = 'dp700'
T0 = datetime.datetime(2026, 12, 1, 9, 0, 0, tzinfo=datetime.timezone.utc)
srv, NEW = serve(os.path.join(ROOT, 'web', 'dist'))
CAT = next(t for t in data('catalog.json')['tracks'] if t['id'] == TR)
LIMIT = CAT.get('timeLimitMin', 100) * 60
EX = data(f'{TR}/exam1.json')
KINDS = {}
for i_, q_ in enumerate(EX['qs']):
    KINDS.setdefault(q_['kind'], i_)
CASE = next(i for i, q in enumerate(EX['qs']) if q.get('case'))
SCREEN = '''() => { const $ = s => document.querySelector(s), all = (s, f) => [...document.querySelectorAll(s)].map(f), t = s => $(s) ? $(s).innerText.replace(/\\s+/g, ' ').trim() : '';
  const on = $('#dlg.on'), press = e => (e.ariaPressed || e.ariaChecked) === 'true';
  return { at: t('#sheet .qn'), stem: $('#sheet .stem').textContent.replace(/\\s+/g, ' ').trim(), clock: t('#clock'), low: $('#clock').classList.contains('low'), prog: t('#prog'), pace: t('#pace'),
    cells: all('#grid .cell', c => [...c.classList].sort().join(' ')), flag: press($('[data-act=flag]')), paused: !$('#pauseov').hidden,
    conf: $('[data-conf]') ? all('[data-conf]', e => press(e) ? e.dataset.conf : '').join('') : null, changed: !!$('[data-chg]:not([hidden])'),
    given: all('#sheet .opt[data-o]', e => press(e) ? e.dataset.o : '').join('') || all('#sheet select[data-dd]', e => e.value || '-').join('') || all('#sheet [data-yn]', e => press(e) ? e.dataset.yn + e.dataset.v : '').join(''),
    dialog: on ? t('#dlgIn') : '', code: on ? $('#code').value : '' } }'''
WORDS = {'en': ('Question {} of {}', '{} of {} answered', 'answered questions have no Sure/Unsure mark', '{} unanswered ({}):', 'on pace', '{} ahead', '{} behind'),
         'pt': ('Questão {} de {}', '{} de {} respondidas', 'questões respondidas sem marcação de certeza', '{} sem resposta ({}):', 'no ritmo', '{} adiantado', '{} atrasado')}

# Opening a case study saves from its `toggle` event, which the browser sends a little later. Events come in order, so
# once a <details> opened now has sent its own, every earlier one has been handled.
SETTLE = "new Promise(r => { const d = document.createElement('details'); d.addEventListener('toggle', () => { d.remove(); r() }); document.body.append(d); d.open = true })"

# Text that ends to the right of its card or option (code blocks scroll on their own, so they don't count).
CUT = '''() => { const out = [], w = document.createTreeWalker(document.querySelector('#sheet'), NodeFilter.SHOW_TEXT), r = document.createRange();
  while (w.nextNode()) { const n = w.currentNode, e = n.parentElement; if (!n.data.trim() || e.closest('pre, select')) continue;
    r.selectNodeContents(n); if (r.getBoundingClientRect().right > (e.closest('.opt, .yn, .oitem, .case') || document.querySelector('#sheet')).getBoundingClientRect().right) out.push(n.data.slice(0, 60)) }
  return out.join(' | ') }'''


def bank(n):
    """[(question, key)] of an exam or simulation."""
    if not str(n).startswith('s'):
        return list(zip(data(f'{TR}/exam{n}.json')['qs'], data(f'{TR}/key{n}.json')))
    x = core("const x = await C.loadExam(core, tr(args[0]), args[1]); return [x.ex.qs, x.key]", TR, n)
    return list(zip(*x))


class Room:
    """The exam room's rules: what is on screen (`st`, `cur`) and what is saved after each action."""
    def __init__(self, n, storage, st=None, lang='en'):
        self.n, self.pairs, self.lang, self.now = n, bank(n), lang, int(T0.timestamp() * 1000) + 60000
        self.qs = [q for q, _ in self.pairs]
        self.store = {**storage, 'bf-schema': 3, **BANK}
        self.k, self.dialog = f'{TR}-e{n}', False
        self.st = {'ans': {}, 'flag': {}, 'conf': {}, 'left': LIMIT, 'done': False, **copy.deepcopy(st or storage.get(self.k) or {})}
        self.hist, self.srs = [], {}
        rv, chg = self.st.setdefault('rv', {}), self.st.setdefault('chg', {})
        for q in self.qs:  # a question changed since it was answered is asked again
            i = q['id']
            if rv.get(i, q.get('rev', 1)) != q.get('rev', 1):
                chg[i] = 1
                for f in ('ans', 'conf', 'rv'):
                    self.st[f].pop(i, None)
        if chg:
            self.store[self.k] = copy.deepcopy(self.st)
        if str(n).startswith('s'):
            self.store[f'{TR}-sims'] = [int(n[1:])]
        self.cur = self.st.get('cur', 0)
        self.show()

    q = property(lambda self: self.qs[self.cur])
    id = property(lambda self: self.q['id'])

    def save(self):
        self.st['cur'] = self.cur
        for q in self.qs:
            if self.st['ans'].get(q['id']):
                self.st['rv'].setdefault(q['id'], q.get('rev', 1))
            else:
                self.st['rv'].pop(q['id'], None)
        self.store[self.k] = copy.deepcopy(self.st)

    def show(self):
        if self.q.get('case') and self.st.get('caseOpen', True):  # an open case study reports itself open
            self.st['caseOpen'] = True
            self.save()

    def go(self, i):
        self.cur = i
        self.save()
        self.show()

    def do(self, a, x=None):
        st, i = self.st, self.id
        if a == 'time':
            self.now += x * 1000
            for _ in range(0 if st.get('paused') else x):
                qt = st.setdefault('qt', {})
                qt[i] = qt.get(i, 0) + 1
                if st['left'] > 0:
                    st['left'] -= 1
                    if st['left'] % 10 == 0:
                        self.save()
        elif a == 'key':
            if x == 'Escape':
                self.dialog = False
            else:
                self.click('act', 'next' if x == 'ArrowRight' else 'prev', None)
        elif a == 'jump':
            self.dialog = False
            self.go([j for j, q in enumerate(self.qs) if answered(q, st['ans'].get(q['id'])) and not st['conf'].get(q['id'])][x])
        elif a == 'blank':
            v = list(st['ans'].get(i, '').ljust(len(self.q['opts']), '-'))
            v[x[0]] = x[1] or '-'
            st['ans'][i] = ''.join(v)
            self.save()
        elif a == 'lang':
            self.lang = x
            self.store['bf-lang'] = x
        elif a == 'leave':
            self.save()
        elif a == 'complete':
            self.save()
            st['done'] = st['recorded'] = True
            rec, self.srs = record(self.n, self.pairs, st, self.now, '2026-12-01', LIMIT)
            self.hist = [rec]
        elif a == 'click':
            self.click(*re.search(r'data-(act|g|conf|o|yn|mv|tab)="?([\w-]+)"?\](?:\[data-[vd]="?([\w-]+)"?\])?|details', x).groups())

    def click(self, what, v, w):
        st, i, q = self.st, self.id, self.q
        if what is None:
            st['caseOpen'] = not st.get('caseOpen', True)
            self.save()
        elif what == 'g':
            self.go(int(v))
        elif what == 'conf':
            st['conf'].pop(i) if st['conf'].get(i) == v else st['conf'].update({i: v})
            self.save()
        elif what in ('o', 'yn', 'mv'):
            was, n = st['ans'].get(i, ''), len(q['opts'])
            if what == 'yn':
                new = list(was.ljust(n, '-'))
                new[int(v)] = w
            elif what == 'mv':
                new, j = list(was or 'ABCDEFGH'[:n]), int(v)
                new[j], new[j + int(w)] = new[j + int(w)], new[j]
            elif q['kind'] == 's':
                new = v
            else:  # choose N: a second click takes a pick back, and one pick too many drops the first
                new = [c for c in was if c != v] if v in was else sorted([*was][-int(q['kind'][1]) + 1:] + [v])
            st['ans'][i] = ''.join(new)
            self.save()
        elif v == 'keeporder':
            st['ans'][i] = 'ABCDEFGH'[:len(q['opts'])]
            self.save()
        elif v == 'flag':
            st['flag'][i] = not st['flag'].get(i, False)
            self.save()
        elif v == 'next' and self.cur == len(self.qs) - 1:
            self.dialog = True
        elif v in ('next', 'prev'):
            self.go(max(0, self.cur + (1 if v == 'next' else -1)))
        elif v in ('pause', 'resume'):
            st['paused'] = v == 'pause'
            self.save()
        elif v in ('finish', 'close'):
            self.dialog = v == 'finish'
        elif v in ('pacing', 'conftog'):
            k, default = ('bf-pacing', False) if v == 'pacing' else ('bf-conf', True)
            self.store[k] = not self.store.get(k, default)

    def screen(self):
        st, i, w = self.st, self.id, WORDS[self.lang]
        rated, n = self.store.get('bf-conf', True), len(self.qs)
        ok = [answered(q, st['ans'].get(q['id'])) for q in self.qs]
        cell = lambda j, q: ' '.join(sorted(c for c, on in (('cell', 1), ('cur', j == self.cur), ('done', ok[j]), ('flag', st['flag'].get(q['id'])), ('noconf', ok[j] and rated and not st['conf'].get(q['id']))) if on))
        a, kind = st['ans'].get(i, ''), self.q['kind']
        given = ''.join(f'{j}{c}' for j, c in enumerate(a) if c != '-') if kind == 'yn' else a.ljust(len(self.q['opts']), '-') if kind == 'dd' else '' if kind == 'order' else ''.join(sorted(a))
        out = {'at': w[0].format(self.cur + 1, n), 'clock': f"{st['left'] // 60:02}:{st['left'] % 60:02}", 'low': st['left'] < 600, 'prog': w[1].format(sum(ok), n), 'pace': '',
               'cells': [cell(j, q) for j, q in enumerate(self.qs)], 'flag': bool(st['flag'].get(i)), 'paused': bool(st.get('paused')), 'conf': st['conf'].get(i, '') if rated else None,
               'changed': i in st['chg'] and not a, 'given': given, 'dialog': [], 'code': ''}
        if self.store.get('bf-pacing'):
            used = LIMIT - st['left']
            late = min(n, used * n // LIMIT + 1) - 1 - sum(ok)
            out['pace'] = w[4] if not late else w[6].format(late) if late > 0 else w[5].format(-late)
        if self.dialog:
            blank = [str(j + 1) for j, y in enumerate(ok) if not y]
            unrated = sum(y and rated and not st['conf'].get(q['id']) for y, q in zip(ok, self.qs))
            out['dialog'] = [w[3].format(len(blank), ', '.join(blank))] * bool(blank) + [f'{unrated} {w[2]}'] * bool(unrated)
            answer = lambda q: st['ans'].get(q['id'], '').ljust(len(q['opts']) if q['kind'] in ('yn', 'dd') else 1, '-')
            out['code'] = f"DP700-E{self.n} | time {(LIMIT - st['left']) // 60}m | " + ' '.join(f"{j + 1}:{answer(q)}{dict(s='!', u='?').get(st['conf'].get(q['id']), '')}" for j, q in enumerate(self.qs))
        return out


class Side:
    """The exam room in its own browser context."""
    def __init__(self, browser, storage):
        self.errors = []
        self.ctx = browser.new_context(viewport={'width': 1280, 'height': 900})
        self.page = p = self.ctx.new_page()
        p.on('pageerror', lambda e: self.errors.append(str(e)))
        p.goto(NEW + '/fonts/')
        p.evaluate('s => { for (const k in s) localStorage.setItem(k, JSON.stringify(s[k])) }', storage)
        p.clock.install(time=T0)
        p.clock.pause_at(T0 + datetime.timedelta(minutes=1))

    def open(self, n):
        self.page.goto(f'{NEW}/{TR}/exam/{n}/')
        self.page.wait_for_selector('#grid .cell')
        self.page.evaluate(SETTLE)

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
            p.keyboard.press('Escape')
        elif a == 'leave':
            p.click(f'{x} [data-act=exit]')
            p.wait_for_url(f'{NEW}/{TR}/')
        elif a == 'open':
            self.open(x)
        elif a == 'complete':
            p.click('[data-act=complete]')
            p.wait_for_url('**/review/*/')
            p.wait_for_selector('#dlg.on')  # the review has read the record and opened its results
        p.evaluate(SETTLE)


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
FINISH = [act('finish'), ('time', 2), ('click', '#dlg [data-act=close]'), act('finish'), ('jump', 0), g(49), act('next'), ('key', 'Escape'), act('finish'), ('complete',)]
BANK = {f'{TR}-bank': CAT.get('bank', 1)}  # without it, the bank reset clears the track
STARTED = {'bf-schema': 3, **BANK, f'{TR}-e1': {'ans': {'e1q1': 'A', 'e1q2': 'C', 'e1q3': 'B'}, 'flag': {'e1q2': True}, 'conf': {'e1q1': 's', 'e1q3': 'u'}, 'left': 1234, 'done': False,
                                       'cur': 6, 'qt': {'1': 40, '2': 7}, 'rv': {'e1q1': 1, 'e1q2': 99, 'e1q3': 98}}}
LATE = [('time', 640), ('time', 1240), act('next')]  # under ten minutes, then past zero
# saved by the first version of the app: keys by display number, no bf-schema; exam 3 is the fixture's exam 2, unfinished
SCHEMA1 = {k: json.loads(v) for k, v in load('tests', 'fixtures', 'schema1-dp700.json')['keys'].items()}
SCHEMA1[f'{TR}-e3'] = {**{k: v for k, v in SCHEMA1[f'{TR}-e2'].items() if k != 'recorded'}, 'done': False, 'left': 905}


def right(n):
    """Every question of exam n answered right, whatever its kind."""
    out = []
    for i, (q, k) in enumerate(bank(n)):
        a, seq = k['ans'], list('ABCDEFGH'[:len(q['opts'])])
        out.append(g(i))
        if q['kind'] == 'yn':
            out += [('click', f'[data-yn="{j}"][data-v={x}]') for j, x in enumerate(a)]
        elif q['kind'] == 'dd':
            out += [('blank', (j, x)) for j, x in enumerate(a)]
        elif q['kind'] == 'order':
            out += [('click', '[data-act=keeporder]')]
            for j, x in enumerate(a):
                for m in range(seq.index(x), j, -1):
                    out.append(('click', f'[data-mv="{m}"][data-d="-1"]'))
                    seq[m - 1], seq[m] = seq[m], seq[m - 1]
        else:
            out += [opt(x) for x in a]
        out.append(conf('s'))
    return out + [('time', 5), act('finish'), ('complete',)]


NEWEST = CAT['exams'][-1]['n']
RUNS = {
    'a whole exam': (1, {}, ANSWERS + CASES + PAUSE + FINISH),
    'em português': (1, {'bf-lang': 'pt'}, ANSWERS + CASES + PAUSE + FINISH),
    'resumed, with changed questions': (1, STARTED, [g(1), opt('A'), g(2), opt('B'), opt('C'), g(0), ('lang', 'pt'), act('next'), ('lang', 'en')] + LATE + FINISH[-2:]),
    'saved by the first version': (3, SCHEMA1, [act('prev'), ('time', 4), act('prev'), ('time', 20), act('finish'), ('complete',)]),
    'every question right': (NEWEST, {}, right(NEWEST)),
    'simulation': ('s1', {}, [opt('A'), conf('s'), ('time', 21), act('next'), g(30), act('flag'), ('time', 10), act('finish'), ('complete',)]),
}


def by_id(st, n):
    """An exam state saved by display number, as migration 2 leaves it."""
    ids = {str(q['n']): q['id'] for q, _ in bank(n)}
    st = {**st, **{f: {ids[k]: v for k, v in st[f].items()} for f in ('ans', 'flag', 'conf', 'qt') if f in st}}
    return {**st, 'rv': {k: 1 for k in st['ans']}}


def run(browser, name):
    n, storage, steps = RUNS[name]
    errs, s, old = [], Side(browser, storage), 'bf-schema' not in storage and bool(storage.get(f'{TR}-hist'))
    room = Room(n, storage, by_id(storage[f'{TR}-e{n}'], n) if old else None, storage.get('bf-lang', 'en'))
    s.open(n)
    first = s.page.evaluate(DUMP)  # history and review cards from before stay as they are (migrated, when the data is old)
    had, cards = first.get(f'{TR}-hist', []), first.get('bf-srs', {})
    if str(n).startswith('s') and len(room.qs) != CAT.get('simSize', 50):
        errs.append(f'{name}: {len(room.qs)} questions')
    if old and (len(had) != len(storage[f'{TR}-hist']) or len(cards) < len(storage['bf-srs'])):
        errs.append(f'{name}: opening the exam lost history or review cards')
    for i, step in enumerate([('start',)] + steps):
        if i:
            s.do(*step)
            room.do(*step)
        d = {k: v for k, v in s.page.evaluate(DUMP).items() if k == f'{TR}-hist' or v != []}  # migrating writes an empty history for every track
        keys = {k for k in d if not k.startswith('bf-lesson')} - {f'{TR}-hist', 'bf-srs', room.k, 'bf-theme'}
        want = {k: v for k, v in room.store.items() if k not in (f'{TR}-hist', 'bf-srs', room.k) and (not old or not re.search(r'-e\d', k))}
        bad = diff({k: d[k] for k in keys if k in want or not old}, want)
        st = copy.deepcopy(room.store.get(room.k, '(none)'))
        got = d.get(room.k, '(none)')
        if step[0] == 'complete':
            st = copy.deepcopy(room.st)
            for x in ('seenSummary', 'cur', 'caseOpen'):  # the review writes the first and the last
                st.pop(x, None), got.pop(x, None)
        bad += diff(got, st, '.state') + diff(d.get(f'{TR}-hist', []), had + room.hist, '.history')
        new = {k: v for k, v in d.get('bf-srs', {}).items() if k != f'_seeded_{TR}'}
        misses = {f'{TR}|{k}': v for k, v in room.srs.items()}
        bad += diff(new, {**{k: v for k, v in cards.items() if k != f'_seeded_{TR}'}, **misses}, '.cards')
        if step[0] not in ('complete', 'leave'):
            got, w = s.page.evaluate(SCREEN), room.screen()
            text, wants = got.pop('dialog'), w.pop('dialog')
            bad += [f'dialog: no {x!r} in {text[:300]!r}' for x in wants if x not in text] + ([f'dialog: open is {bool(text)}'] if bool(text) != room.dialog else [])
            pace, wants = got.pop('pace'), w.pop('pace')
            bad += [] if pace.startswith(wants) and bool(pace) == bool(wants) else [f'pace: {pace!r}, want {wants!r}']
            stem = got.pop('stem')
            plain = re.sub(r'[`*\s]', '', re.split(r'```|\{\{', room.q['stem'])[0])[:60]
            bad += [] if re.sub(r'[`*\s]', '', stem).startswith(plain) else [f'question: {stem[:80]!r}, want {plain!r}']
            bad += diff(got, w)
        if bad:
            errs += [f'{name}, step {i} {step}: {x}' for x in bad[:4]]
            break
    if storage is STARTED and not errs:
        rec = d[TR + '-hist'][0]
        if rec['secs'] != 6000 or rec['qt'].get('1') != 40 or rec['a'].get('e1q1') != 'A' or not rec['qt'].get('e1q2'):
            errs.append(f"{name}: earlier times were rewritten: {rec['qt']}")
    errs += [f'{name}: JS error: {e}' for e in s.errors]
    s.ctx.close()
    return len(steps), errs


def failures(browser):
    errs = []
    check = lambda ok, msg: ok or errs.append(msg)
    url = f'{NEW}/{TR}/exam/1/'
    hist = lambda p: len(p.evaluate(f"JSON.parse(localStorage.getItem('{TR}-hist')) || []"))

    left = {}  # per tab, how many times it set off for the review

    def tab(ctx, to=url, deaf=False):
        p = ctx.new_page()
        left[p] = 0
        p.on('request', lambda r: left.update({p: left[p] + (r.is_navigation_request() and r.url.endswith('/review/1/'))}))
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
    # the second tab's review waits for the first one's: only the first to load opens the results
    held = []
    two.route('**/review/1/', held.append)
    with two.expect_request('**/review/1/', timeout=5000):
        one.dblclick('[data-act=complete]')
    one.wait_for_url('**/review/1/')
    one.wait_for_selector('#dlg.on')  # the review has opened its results, and saved that it did
    held[0].continue_()
    two.wait_for_url('**/review/1/', timeout=5000)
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
    # one step, so no event comes between; the case study it drew reports that it is open once the page is leaving
    kept.evaluate('''s => { localStorage.setItem('dp700-e1', s); const d = document.querySelector('#sheet details.case');
      window.dispatchEvent(new PageTransitionEvent('pageshow', {persisted: true})); d.dispatchEvent(new Event('toggle')) }''', json.dumps(done[TR + '-e1']))
    kept.wait_for_url('**/review/1/')
    check(kept.evaluate("localStorage.getItem('dp700-e1')") == json.dumps(done[TR + '-e1']), 'a restored page wrote over a finished exam')
    check([left[p] for p in (two, three, kept)] == [1, 1, 1], f'tabs set off for the review more than once: {[left[p] for p in (two, three, kept)]}')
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
            return name, (failures(b) if name == 'failures' else run(b, name))
        except Exception as e:
            return name, (0, [f'{name}: {type(e).__name__}: {str(e)[:600]}'])
        finally:
            b.close()


errors, steps = [], 0
with ThreadPoolExecutor(3) as ex:
    for name, (k, e) in ex.map(job, [*RUNS, 'failures']):
        errors += e
        steps += k
srv.shutdown()
for e in errors:
    print('FAIL', e)
print(f'exam room: {len(RUNS)} runs ({steps - 1} actions), failures, focus and widths,', 'FAILED' if errors else 'ok')
sys.exit(1 if errors else 0)
