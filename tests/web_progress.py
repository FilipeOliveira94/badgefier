"""The new site's saved-progress views against the current app (#67): the same saved data and the same clock in
both, then every view must show the same thing and leave the same localStorage behind.

Datasets: no data, partial (exams in progress, one finished but not recorded, topics mastered on another track), a
learner's months on dp700 (the saved data at the end of the golden `progress` scenario) and the schema-1 fixture. Views: home, track pages, study packs, reviews, drill and weak-topic pages, in English and Portuguese.
Then the backup dialog (each site imports the other's backup), hostile and damaged data, and 390/360px.

The jobs don't depend on each other and run in up to 4 processes, each with its own servers and browser; arguments
pick jobs by a part of their name (`python3 tests/web_progress.py backup learner`).

Usage: python3 build.py && (cd web && npm run build) && python3 tests/web_progress.py [job...]   (needs requirements-dev.txt)
"""
import http.server, json, os, re, socketserver, sys, threading
from concurrent.futures import ProcessPoolExecutor
from functools import partial
from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
load = lambda *p: json.load(open(os.path.join(ROOT, *p), encoding='utf-8'))
cat = load('site', 'data', 'catalog.json')
ready = [t['id'] for t in cat['tracks'] if t.get('status') == 'ready']


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


def serve(*path):
    srv = socketserver.ThreadingTCPServer(('127.0.0.1', 0), partial(Quiet, directory=os.path.join(ROOT, *path)))
    srv.daemon_threads = True
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return f'http://127.0.0.1:{srv.server_address[1]}'


OLD = NEW = ''  # set in each worker
errors, checks = [], 0


# ---------- datasets: (localStorage, clock in ms) ----------
def golden(name):
    """The saved data and the clock at the end of a golden scenario."""
    sc, keys = load('web', 'test', 'golden', f'{name}.json'), {}
    now = sc['t0']
    for s in sc['steps']:
        if s['op']['op'] == 'clock':
            now = s['op']['t']
        for k in s.get('del') or []:
            keys.pop(k, None)
        keys.update(s.get('set') or {})
    return keys, now


NOW = 1766300000000
exam = lambda n: load('site', 'data', 'dp700', f'exam{n}.json')['qs']
key = lambda n: load('site', 'data', 'dp700', f'key{n}.json')


def state(n, count, right=True, **over):
    """Exam state with the first `count` questions answered (right, or left to a fixed wrong-ish letter)."""
    qs, ks = exam(n)[:count], key(n)
    ans = {q['id']: k['ans'] if right or i % 2 else 'A' * len(k['ans']) for i, (q, k) in enumerate(zip(qs, ks))}
    st = {'ans': ans, 'flag': {}, 'conf': {q['id']: 's' if i % 3 else 'u' for i, q in enumerate(qs)}, 'left': 1800, 'done': False,
          'rv': {q['id']: q.get('rev', 1) for q in qs}}
    return json.dumps({**st, **over})


def topics(tid, share):
    """One recorded exam with this share right on every topic of the track, and three missed questions to seed review cards from."""
    t = next(x for x in cat['tracks'] if x['id'] == tid)
    tp = {k: [10 * share, 10] for k in t['topicDomain']}
    wrong = [q['id'] for q in load('site', 'data', tid, 'exam1.json')['qs'][:3]]
    return json.dumps([{'n': 1, 'date': '2025-12-01', 'score': 10 * share * len(tp), 'count': 10 * len(tp), 'secs': 3000, 'topics': tp, 'wrong': wrong, 'sw': {}}])


partial_ = {'bf-schema': '3', 'dp700-bank': '3', 'dp700-e1': state(1, 12), 'dp700-e2': state(2, 40, right=False, done=True),
            'scs-c03-hist': topics('scs-c03', .9), 'clf-c02-hist': topics('clf-c02', .75), 'bf-last-backup': str(NOW - 10 * 864 * 10**5)}
learner, learner_now = golden('progress')
learner = {**learner, 'bf-last-backup': str(learner_now - 40 * 864 * 10**5)}
schema1 = load('tests', 'fixtures', 'schema1-dp700.json')['keys']
DATA = {'empty': ({}, NOW), 'partial': (partial_, NOW), 'learner': (learner, learner_now), 'schema1': (schema1, NOW)}


# ---------- what each view shows ----------
# Both sites are read into the same plain structure; old hash links become the new paths.
READ = r"""(view) => {
  const txt = el => el ? el.textContent.replace(/\s+/g, ' ').trim() : '';
  const all = (sel, f, root = document) => [...root.querySelectorAll(sel)].filter(e => !e.hidden).map(f);
  const href = a => { const h = a.getAttribute('href') || ''; if (!h.startsWith('#')) return h.replace(/^\/docs\/([^/]+)\/#(.+)$/, '/docs/$1/');
    let m; const s = h.slice(1);
    if (m = s.match(/^doc-(.+?)(?:--.+)?$/)) return `/docs/${m[1]}/`;
    if (m = s.match(/^lesson-(.+)$/)) return `/lessons/${m[1]}/`;
    if (m = s.match(/^(.+)-(exam|review|pack)-(s?\d+)$/)) return `/${m[1]}/${m[2]}/${m[3]}/`;
    if (m = s.match(/^(.+)-(docs|pack|drill|weak)$/)) return `/${m[1]}/${m[2]}/`;
    return `/${s}/` };
  const link = a => [txt(a), href(a)], H = (sel, i = 0) => document.querySelectorAll(sel)[i];
  const nav = txt([...document.querySelectorAll('nav .badge')].find(e => !e.hidden));
  if (view === 'home') return { nav,
    cards: all('.tcard.ready', c => ({ code: txt(c.querySelector('.code')), ring: c.querySelector('.ring') ? c.querySelector('.ring').title + '|' + txt(c.querySelector('.ring')) : '', st: txt(c.querySelector('.st')),
      segs: all('.seg', s => [s.className.trim(), s.title, txt(s), (s.querySelector('i') || { style: {} }).style.height || ''], c) })),
    due: txt(document.querySelectorAll('.tt .d')[2]), backup: [document.querySelector('[data-act=backup]').className.trim(), txt(document.querySelector('[data-act=backup]')), document.querySelector('[data-act=backup]').title] };
  if (view === 'track') { const prog = [...document.querySelectorAll('.readybox')][0]?.closest('.card') || null;
    return { nav,
      exams: all('.exgrp .ex', e => ({ done: e.classList.contains('done'), num: txt(e.querySelector('.num')), small: txt([...e.querySelector('.small').childNodes].find(x => x.nodeType === 3)), changed: all('[style*="--flag"]', txt, e), acts: all('.acts a', link, e) })),
      sims: all('.ex', e => [txt(e), all('a', href, e)], document).filter(x => /^S\d/.test(x[0])),
      tools: all('.tool', txt).slice(0, 4), ready: txt(document.querySelector('.readybox')),
      bars: prog ? all('.bar', b => [txt(b), b.querySelector('i').className, b.querySelector('i').style.width], prog) : [],
      attempts: all('table.t', t => all('tr', r => all('th,td', txt, r), t)).filter(t => t[0] && t[0].length === 5),
      overlap: all('.ovl a', link), carry: all('.small', txt).filter(x => /^(From your results on other|Pelos seus resultados)/.test(x)) } }
  if (view === 'pack') return { nav, h1: txt(H('h1')), p: all('h1 ~ p, [data-slot=pack] > p', txt), chips: all('.lchip', link), none: all('.docw .card', txt).filter((x, i, a) => !document.querySelector('.lchip')),
    secs: all('section.doc', s => ({ h: txt(s.querySelector('h2')), from: all('.from', txt, s), refs: all('.packq a', a => [...link(a), a.title], s), doc: href(s.querySelector('.from a')), body: s.querySelector('details.full').innerHTML.length, tags: txt(s.querySelector('.tagrow')) })) };
}"""


class Site:
    def __init__(self, browser, base, name, keys, now, width=1280):
        self.base, self.name, self.where = base, name, ''
        self.ctx = browser.new_context(viewport={'width': width, 'height': 900}, locale='en-US', timezone_id='UTC')
        self.ctx.add_init_script('window.__xss = 0')
        self.page = self.ctx.new_page()
        self.page.clock.set_fixed_time(now / 1000)  # seconds
        self.console = []
        self.page.on('pageerror', lambda e: errors.append(f'{name} {self.where}: JS error {e}'))
        self.page.on('console', lambda m: m.type == 'error' and self.console.append(f'{name} {self.where}: {m.text}'))
        self.seed(keys)

    def seed(self, keys):
        self.page.goto(self.base + '/data/catalog.json')
        self.page.evaluate('k => { localStorage.clear(); for (const [a, b] of Object.entries(k)) localStorage.setItem(a, b) }', keys)

    def storage(self):
        return self.page.evaluate('Object.fromEntries(Object.entries(localStorage))')

    def open(self, path):
        self.where = path
        self.page.goto('about:blank')
        self.page.goto(self.base + path)
        self.page.wait_for_load_state('networkidle')

    def read(self, view):
        return self.page.evaluate(READ, view)


def first_diff(a, b, at=''):
    if type(a) is not type(b):
        return f'{at}: app {a!r}, new {b!r}'
    if isinstance(a, dict):
        for k in list(a) + [k for k in b if k not in a]:
            if k not in a or k not in b:
                return f'{at}.{k}: only in the {"new site" if k not in a else "app"}'
            if a[k] != b[k]:
                return first_diff(a[k], b[k], f'{at}.{k}')
    if isinstance(a, list):
        if len(a) != len(b):
            return f'{at}: app has {len(a)}, new {len(b)}: {str(a)[:200]} / {str(b)[:200]}'
        for i, (x, y) in enumerate(zip(a, b)):
            if x != y:
                return first_diff(x, y, f'{at}[{i}]')
    return f'{at}: app {str(a)[:300]!r}, new {str(b)[:300]!r}'


def same(label, a, b):
    global checks
    checks += 1
    if a != b:
        errors.append(f'{label}{first_diff(a, b)}')


due_total = lambda s: int(re.search(r'(\d+) (?:of|de) (\d+)', s).group(2)) if re.search(r'(\d+) (?:of|de) (\d+)', s) else 0


# ---------- jobs ----------
def compare(browser, name, lang):
    """Every view of one dataset, in one language, on both sites."""
    keys, now = DATA[name]
    ks = {**keys, 'bf-lang': json.dumps(lang)}
    old, new = Site(browser, OLD, 'app', ks, now), Site(browser, NEW, 'new', ks, now)
    tag = f'{name}/{lang}'
    tracks = ['dp700', 'scs-c03', 'clf-c02', 'dp600'] if lang == 'en' else ['dp700']
    # one track page first: on a direct visit only that track is recorded and seeded
    views = [('track', f'/#{t}', f'/{t}/') for t in tracks[:1]] + [('home', '/#home', '/')] + [('track', f'/#{t}', f'/{t}/') for t in tracks]
    views += [('pack', '/#dp700-pack', '/dp700/pack/'), ('pack', '/#dp700-pack-2', '/dp700/pack/2/')]
    for view, o, n in views:
        old.open(o), new.open(n)
        a, b = old.read(view), new.read(view)
        same(f'{tag} {n} ', a, b)
        same(f'{tag} {n} storage', old.storage(), new.storage())
        # the datasets must reach every part, or a match proves nothing
        need = {('learner', '/dp700/'): ['ready', 'bars', 'attempts', 'sims', 'nav'], ('learner', '/dp700/pack/'): ['secs', 'chips'], ('partial', '/scs-c03/'): ['carry', 'ready']}
        errors.extend(f'{tag} {n}: no {k} to compare' for k in need.get((name, n), []) if not b[k])
    # reviews, drill, weak: the count of what is waiting
    for o, n in (('/#reviews', '/reviews/'), ('/#dp700-drill', '/dp700/drill/')):
        old.open(o), new.open(n)
        want = due_total(old.page.text_content('#app .small') or '')
        same(f'{tag} {n} due', want, int(new.page.get_attribute('[data-n]', 'data-n')))
        same(f'{tag} {n} storage', old.storage(), new.storage())
    old.open('/#dp700-weak'), new.open('/dp700/weak/')
    same(f'{tag} weak has questions', bool(old.page.query_selector('#sheet')), new.page.get_attribute('[data-n]', 'data-n') != '0')
    errors.extend(old.console + new.console)
    old.ctx.close(), new.ctx.close()


def switch(browser):
    """The language switch redraws everything and writes nothing but bf-lang."""
    s = Site(browser, NEW, 'switch', learner, learner_now)
    for path, view in (('/', 'home'), ('/dp700/', 'track'), ('/dp700/pack/', 'pack')):
        s.page.evaluate("localStorage.setItem('bf-lang', '\"en\"')")
        s.open(path)
        before, en = s.storage(), s.read(view)
        for l in ('pt', 'en'):
            s.page.click('[data-act=settings]')
            s.page.click(f'[data-lang={l}]')
            if l == 'pt':
                pt = s.read(view)
                s.open(path)
                same(f'switch {path} pt', s.read(view), pt)
        same(f'switch {path} back to en', en, s.read(view))
        same(f'switch {path} storage', before, s.storage())


def backup(browser):
    """Export on each site, import on the other; what moves the reminder; files that are not a backup."""
    old, new = Site(browser, OLD, 'app backup', learner, learner_now), Site(browser, NEW, 'new backup', learner, learner_now)
    old.open('/#home'), new.open('/')
    got = {}
    for s in (old, new):
        before = s.storage()
        s.page.click('[data-act=backup]')
        s.page.wait_for_selector('.dlg textarea')
        if s.storage() != before:
            errors.append(f'{s.name}: opening the dialog wrote to storage')
        with s.page.expect_download() as d:
            s.page.click('.dlg .btn.pri')
        got[s.name] = open(d.value.path(), encoding='utf-8').read()
        got[s.name + ' file'] = d.value.suggested_filename
        if s.storage().get('bf-last-backup') != str(learner_now):
            errors.append(f'{s.name}: bf-last-backup not set after the download')
    same('backup file', json.loads(got['app backup']), json.loads(got['new backup']))
    same('backup file text', got['app backup'], got['new backup'])
    same('backup file name', got['app backup file'], got['new backup file'])
    if 'bk-ok' not in (new.page.get_attribute('.tt[data-act=backup]', 'class') or ''):
        errors.append('new backup: the tile did not turn green after the download')
    for base, name, text in ((OLD, 'app import', got['new backup']), (NEW, 'new import', got['app backup'])):
        s = Site(browser, base, name, {}, learner_now)
        s.open('/#home' if base == OLD else '/')
        s.page.click('[data-act=backup]')
        s.page.fill('.dlg textarea', text)
        s.page.click('.dlg [data-act=import], .dlg [data-b=import]')
        s.page.wait_for_function("document.querySelector('#impmsg')?.textContent || !document.querySelector('.dlg.on, dialog[open]')")
        s.page.wait_for_timeout(1500)
        s.page.wait_for_load_state('networkidle')
        want, have = json.loads(text)['keys'], s.storage()
        same(f'{name} ', want, {k: have.get(k) for k in want})
        s.ctx.close()

    # a copy that works moves the reminder; a blocked one does not
    for allow in (True, False):
        s = Site(browser, NEW, 'copy', partial_, NOW)
        s.open('/')
        s.page.evaluate("ok => { navigator.clipboard.writeText = () => ok ? Promise.resolve() : Promise.reject(new Error('blocked')) }", allow)
        s.page.click('[data-act=backup]')
        s.page.click('[data-b=copy]')
        s.page.wait_for_function("document.querySelector('#copied').textContent")
        if (s.storage()['bf-last-backup'] == str(NOW)) != allow:
            errors.append(f'copy {"allowed" if allow else "blocked"}: bf-last-backup is {s.storage()["bf-last-backup"]}')
        s.page.keyboard.press('Escape')
        if s.page.query_selector('dialog[open]'):
            errors.append('Esc does not close the backup dialog')
        s.ctx.close()

    # files that are not a backup: the error shows and nothing is written
    s = Site(browser, NEW, 'bad import', partial_, NOW)
    s.open('/')
    before = s.storage()
    s.page.click('[data-act=backup]')
    for bad in ('', '{', '{"app":"other","keys":{"dp700-hist":"[]"}}', '{"app":"badgefier"}'):
        s.page.fill('.dlg textarea', bad)
        s.page.click('[data-b=import]')
        s.page.wait_for_function("document.querySelector('#impmsg').textContent.startsWith('Import failed')")
        same(f'bad import {bad!r} ', before, s.storage())
        s.page.evaluate("document.querySelector('#impmsg').textContent = ''")
    s.ctx.close()


def damaged(browser):
    """Hostile and damaged saved data."""
    # hostile backup: HTML in every saved field that reaches a page stays text
    X = '<img src=x onerror="window.__xss=1">'
    rec = {'n': 1, 'date': X, 'score': X, 'count': X, 'secs': X, 'topics': {X: [0, X], 'alm': [0, 5]}, 'wrong': [X], 'sw': {X: 2, 'alm': X}, 'qr': [[X, X, X, X]]}
    evil = {'bf-schema': '3', 'dp700-bank': '3', 'dp700-hist': json.dumps([rec, {**rec, 'n': X}, {**rec, 'n': 's1'}]), 'dp700-sims': json.dumps([X, 1]),
            'dp700-e1': json.dumps({'ans': {X: X}, 'flag': {}, 'conf': {}, 'left': 1, 'done': True, 'recorded': True}), 'bf-last-backup': json.dumps(X),
            'bf-srs': json.dumps({f'dp700|{X}|{X}': {'box': X, 'due': 0, 'sw': X}})}
    s = Site(browser, NEW, 'hostile', evil, NOW)
    for path in ('/', '/dp700/', '/dp700/pack/', '/dp700/pack/1/', '/reviews/', '/dp700/drill/', '/dp700/weak/'):
        s.open(path)
        if s.page.evaluate('window.__xss') or s.page.query_selector('img[src=x]'):
            errors.append(f'hostile {path}: saved data became markup')
        if path == '/dp700/' and '<img src=x' not in s.page.text_content('[data-attempts]'):
            errors.append('hostile /dp700/: the saved text never reached the page, the check proves nothing')
    s.ctx.close()

    # damaged data: the static page stays readable, other tracks still fill in
    s = Site(browser, NEW, 'damaged', {**partial_, 'dp700-hist': '{"a":1}', 'dp600-hist': '[null]'}, NOW)
    s.open('/dp700/')
    if 'Start' not in s.page.text_content('.ex .acts') or not s.page.is_visible('h1'):
        errors.append('damaged /dp700/: static content is gone')
    s.open('/')
    if not s.page.query_selector('.tcard[data-t="scs-c03"] .ring b'):
        errors.append('damaged /: one damaged track blanked the others')
    s.open('/dp700/pack/')
    if 'Reload to try again' not in s.page.text_content('[data-slot=pack]'):
        errors.append('damaged pack: no message')
    if not s.console:
        errors.append('damaged: nothing was logged, the failure path never ran')
    s.ctx.close()


def phone(browser):
    """Phone widths with the fullest data."""
    for w in (390, 360):
        s = Site(browser, NEW, f'{w}px', learner, learner_now, w)
        s.open('/')
        off = s.page.evaluate("(() => { const r = document.querySelector('.ring'), a = r.getBoundingClientRect(), b = r.querySelector('svg').getBoundingClientRect(); return Math.abs(a.top - b.top) + Math.abs(a.height - b.height) })()")
        if off > 1:
            errors.append(f'{w}px /: the readiness ring and its number are {off}px apart')
        for path in ('/', '/dp700/', '/dp700/pack/', '/dp700/pack/2/', '/reviews/', '/dp700/drill/', '/dp700/weak/'):
            s.open(path)
            if s.page.evaluate('document.documentElement.scrollWidth > window.innerWidth'):
                errors.append(f'{w}px {path}: horizontal overflow')
        for l in ('en', 'pt'):
            s.page.evaluate("l => localStorage.setItem('bf-lang', JSON.stringify(l))", l)
            s.open('/dp700/')
            cut = s.page.evaluate("(() => { const b = document.querySelector('[data-attempts]').parentElement; return b.scrollWidth - b.clientWidth })()")
            if cut > 0:
                errors.append(f'{w}px /dp700/ {l}: the attempts table is {cut}px wider than its card')
        s.open('/')
        s.page.click('[data-act=backup]')
        if s.page.evaluate("document.documentElement.scrollWidth > window.innerWidth || document.querySelector('.dlg').scrollWidth > document.querySelector('.dlg').clientWidth"):
            errors.append(f'{w}px backup dialog: horizontal overflow')
        errors.extend(s.console)
        s.ctx.close()


JOBS = {**{f'{n}/{l}': (compare, n, l) for n in DATA for l in ('en', 'pt')}, 'switch': (switch,), 'backup': (backup,), 'damaged': (damaged,), 'phone': (phone,)}


def run(job):
    global OLD, NEW, checks
    errors.clear()
    checks = 0
    if not OLD:
        OLD, NEW = serve('site'), serve('web', 'dist')
    with sync_playwright() as p:
        browser = p.chromium.launch()
        try:
            JOBS[job][0](browser, *JOBS[job][1:])
        except Exception as e:  # a job that stops is a failure, and the others still report
            errors.append(f'{job}: stopped: {e}')
        browser.close()
    return errors[:], checks


if __name__ == '__main__':
    names = [j for j in JOBS if not sys.argv[1:] or any(a in j for a in sys.argv[1:])]
    if not names:
        sys.exit(f'no such job; jobs: {", ".join(JOBS)}')
    with ProcessPoolExecutor(max_workers=min(4, os.cpu_count() or 1)) as pool:
        res = list(pool.map(run, names))
    bad = [e for es, _ in res for e in es]
    print('\n'.join(bad[:40]) if bad else f'web progress: {len(names)} jobs, {sum(c for _, c in res)} comparisons with the app, ok')
    sys.exit(1 if bad else 0)
