"""The new site's saved-progress views against the current app (#67): the same saved data and the same clock in
both, then every view must show the same thing and leave the same localStorage behind.

Datasets: no data, partial (exams in progress, one finished but not recorded, topics mastered on another track), a
learner's months on dp700 (the saved data at the end of the golden `progress` scenario) and the schema-1 fixture. Views: home, track pages, study packs, reviews, drill and weak-topic pages, in English and Portuguese.
Whole review sessions and a weak-topic quiz are answered on both sites, comparing text and saved data at every step.
Then new simulations, retakes and the share card, the backup dialog (each site imports the other's backup), hostile
and damaged data, and 390/360px.

The jobs don't depend on each other and run in up to 4 processes, each with its own servers and browser; arguments
pick jobs by a part of their name (`python3 tests/web_progress.py backup learner`).

Usage: python3 build.py && (cd web && npm run build) && python3 tests/web_progress.py [job...]   (needs requirements-dev.txt)
"""
import json, os, re, sys
from concurrent.futures import ProcessPoolExecutor
from playwright.sync_api import sync_playwright
from pages_server import serve

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
load = lambda *p: json.load(open(os.path.join(ROOT, *p), encoding='utf-8'))
cat = load('site', 'data', 'catalog.json')
ready = [t['id'] for t in cat['tracks'] if t.get('status') == 'ready']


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
    if (m = s.match(/^(.+)-(exam|review|pack|attempt)-(s?\d+)$/)) return `/${m[1]}/${m[2]}/${m[3]}/`;
    if (m = s.match(/^(.+)-(docs|pack|drill|weak)$/)) return `/${m[1]}/${m[2]}/`;
    return `/${s}/` };
  // the new site's buttons also name their exam for screen readers, which the current app's do not
  document.querySelectorAll('.acts .vh').forEach(e => e.remove());
  const link = a => [txt(a), href(a)], H = (sel, i = 0) => document.querySelectorAll(sel)[i];
  const nav = txt([...document.querySelectorAll('nav .badge')].find(e => !e.hidden));
  if (view === 'home') return { nav,
    cards: all('.tcard.ready', c => ({ code: txt(c.querySelector('.code')), ring: c.querySelector('.ring') ? c.querySelector('.ring').title + '|' + txt(c.querySelector('.ring')) : '', st: txt(c.querySelector('.st')),
      segs: all('.seg', s => [s.className.trim(), s.title, txt(s), (s.querySelector('i') || { style: {} }).style.height || ''], c) })),
    due: txt(document.querySelectorAll('.tt .d')[2]), backup: [document.querySelector('[data-act=backup]').className.trim(), txt(document.querySelector('[data-act=backup]')), document.querySelector('[data-act=backup]').title] };
  if (view === 'track') { const prog = [...document.querySelectorAll('.readybox')][0]?.closest('.card') || null;
    return { nav,
      exams: all('.exgrp .ex', e => ({ done: e.classList.contains('done'), num: txt(e.querySelector('.num')), small: txt([...e.querySelector('.small').childNodes].find(x => x.nodeType === 3)), changed: all('[style*="--flag"]', txt, e), acts: all('.acts a', link, e).concat(all('.acts button', txt, e)) })),
      sims: all('.ex', e => [txt(e), all('a', href, e)], document).filter(x => /^S\d/.test(x[0])),
      tools: all('.tool', txt).slice(0, 4), ready: txt(document.querySelector('.readybox')),
      bars: prog ? all('.bar', b => [txt(b), b.querySelector('i').className, b.querySelector('i').style.width], prog) : [],
      share: txt(document.querySelector('[data-act=shareprog]')), attLinks: prog ? all('table.t a', link, prog) : [],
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
    views += [('pack', '/#dp700-pack', '/dp700/pack/'), ('pack', '/#dp700-pack-2', '/dp700/pack/2/'), ('pack', '/#dp700-pack-s1', '/dp700/pack/s1/')]
    for view, o, n in views:
        old.open(o), new.open(n)
        a, b = old.read(view), new.read(view)
        same(f'{tag} {n} ', a, b)
        same(f'{tag} {n} storage', old.storage(), new.storage())
        # the datasets must reach every part, or a match proves nothing
        need = {('learner', '/dp700/'): ['ready', 'bars', 'attempts', 'attLinks', 'share', 'sims', 'nav'], ('learner', '/dp700/pack/'): ['secs', 'chips'], ('learner', '/dp700/pack/s1/'): ['secs'], ('partial', '/scs-c03/'): ['carry', 'ready']}
        errors.extend(f'{tag} {n}: no {k} to compare' for k in need.get((name, n), []) if not b[k])
    # reviews, drill, weak: the first question, or why there is none
    for o, n in (('/#reviews', '/reviews/'), ('/#dp700-drill', '/dp700/drill/'), ('/#dp700-weak', '/dp700/weak/')):
        old.open(o), new.open(n)
        same(f'{tag} {n} ', old.page.evaluate(SESSION), new.page.evaluate(SESSION))
        same(f'{tag} {n} storage', old.storage(), new.storage())
    errors.extend(old.console + new.console)
    old.ctx.close(), new.ctx.close()


# ---------- answering: reviews, drill and the weak-topic quiz ----------
def due_cards():
    """The learner's data with 21 cards due: every kind of question, case studies, every box, some sure-but-wrong, and a second track."""
    picked, by = {}, {}
    for n in range(1, 9):
        for q in exam(n):
            by.setdefault(q['kind'] + ('c' if q.get('case') else ''), []).append(f"dp700|{n}|{q['id']}")
    for i, k in enumerate(x for kind in sorted(by) for x in by[kind][3:6]):
        picked[k] = {'box': i % 5 + 1, 'due': learner_now - i * 60000, 'sw': i % 4 == 0}
    first = load('site', 'data', 'dp600', 'exam1.json')['qs']
    picked.update({f"dp600|1|{q['id']}": {'box': 1, 'due': learner_now - 5, 'sw': False} for q in first[5:8]})
    return {**learner, 'bf-srs': json.dumps({'_seeded_dp700': True, '_seeded_dp600': True, **picked})}, set(by)


SESSION = r"""() => {
  const txt = el => el ? el.textContent.replace(/\s+/g, ' ').trim() : '', all = (sel, f) => [...document.querySelectorAll(sel)].map(f);
  const href = a => { const h = a.getAttribute('href') || '', m = h.match(/^#doc-(.+?)--(.+)$/), l = h.match(/^#lesson-(.+)$/), t = h.match(/^#([a-z0-9-]+?)(-weak)?$/);
    if (/\/issues\/new/.test(h)) return h.replace(/%0APage%3A.*?%0A/, ''); // the page's own address differs
    return m ? `/docs/${m[1]}/#${m[2]}` : l ? `/lessons/${l[1]}/` : h === '#home' ? '/' : t ? `/${t[1]}/${t[2] ? 'weak/' : ''}` : h };
  const nav = txt([...document.querySelectorAll('nav .badge')].find(e => !e.hidden)), brand = document.body.dataset.brand;
  if (!document.querySelector('#sheet')) { const c = document.querySelector('[data-slot=card], #app .card'); return { nav, end: [...c.querySelectorAll('h1, p, a')].map(txt), links: [...c.querySelectorAll('a')].map(href) } }
  const at = document.querySelector('[data-slot=at]') || document.querySelector('#app .small'), foot = document.querySelector('#sheet .nav');
  return { nav, brand, at: txt(at), case: all('#sheet details.case', d => [d.open, txt(d)]), stem: txt(document.querySelector('#sheet .stem')),
    body: all('#sheet .opt, #sheet .yn, #sheet .oitem, #sheet .hint, #sheet .olist + p', e => [e.className.trim(), txt(e), e.getAttribute('aria-checked')]),
    picks: all('#sheet select', s => s.value), marks: all('#sheet .ddv', e => [e.className, txt(e)]), pressed: all('#sheet [data-yn]', b => b.getAttribute('aria-pressed')),
    why: txt(document.querySelector('.why')), links: all('.why a', a => [txt(a), href(a)]),
    foot: [...foot.children].map(b => [txt(b), b.disabled === true, b.tagName === 'A' ? href(b) : '']) } }"""
ACT = {'check': '[data-act=dcheck], [data-act=check]', 'next': '[data-act=dnext], #sheet [data-act=next]'}


def give(p, want):
    """Answers the question on screen: `want` in the saved format, or the first choice of everything."""
    if p.query_selector('#sheet .oitem'):
        if not want:
            p.click('#sheet [data-act=keeporder]')
            return
        seq = list('ABCDEFGH'[:len(p.query_selector_all('#sheet .oitem'))])
        for i, l in enumerate(want):
            for j in range(seq.index(l), i, -1):
                p.click(f'#sheet [data-mv="{j}"][data-d="-1"]')
                seq[j - 1], seq[j] = seq[j], seq[j - 1]
        if p.query_selector('#sheet [data-act=keeporder]'):  # already in order
            p.click('#sheet [data-act=keeporder]')
    elif p.query_selector('#sheet select.dd'):
        for i in range(len(p.query_selector_all('#sheet select.dd'))):
            p.select_option(f'#sheet select[data-dd="{i}"]', want[i] if want else 'A')
    elif p.query_selector('#sheet [data-yn]'):
        for i in range(len(p.query_selector_all('#sheet .yn'))):
            p.click(f'#sheet [data-yn="{i}"][data-v={want[i] if want else "Y"}]')
    else:
        n = 1 if p.query_selector('#sheet [role=radio]') else 3 if re.search('three|três', p.text_content('#sheet .hint')) else 2
        for l in want or 'ABC'[:n]:
            p.click(f'#sheet [data-o={l}]')


def play(tag, old, new, o, n, answers):
    """One session on both sites, compared before and after every answer. Returns how many were right and wrong."""
    old.open(o), new.open(n)
    seen, ends = [0, 0], 0

    def both():
        a, b = old.page.evaluate(SESSION), new.page.evaluate(SESSION)
        if 'end' not in a:  # during a session the current app leaves the nav's count as it was; the new site keeps it current
            now = new.page.evaluate('Date.now()')
            left = sum(v['due'] <= now for k, v in json.loads(new.storage()['bf-srs']).items() if k[0] != '_')
            same(f'{tag} {n} step {i + 1} nav count ', str(left) if left else '', b['nav'])
            a['nav'] = b['nav']
        return a, b

    for i in range(60):
        a, b = both()
        same(f'{tag} {n} step {i + 1} ', a, b)
        if 'end' in a or 'end' in b:
            ends = 1
            break
        m = re.search(r'(?:exam|simulado) (\d+), (?:question|questão) (\d+)', a['at'])
        code = a['at'].split(' · ')[1].split(',')[0]
        tid = next(t['id'] for t in cat['tracks'] if t['code'] == code)
        want = answers(i) and m and load('site', 'data', tid, f'key{m[1]}.json')[int(m[2]) - 1]['ans']
        before = new.storage()
        for s in (old, new):
            give(s.page, want)
        same(f'{tag} {n} step {i + 1} answered ', *both())
        same(f'{tag} {n} step {i + 1} wrote before the check', before, new.storage())
        for s in (old, new):
            s.page.click(ACT['check'])
            s.page.wait_for_selector(ACT['next'])
        a, b = both()
        same(f'{tag} {n} step {i + 1} checked ', a, b)
        same(f'{tag} {n} step {i + 1} storage ', old.storage(), new.storage())
        seen[re.match(r'(Right|Certa) ', b['why']) is None] += 1
        for s in (old, new):
            s.page.click(ACT['next'])
            s.page.wait_for_function("t => (document.querySelector('[data-slot=quiz] [data-slot=at]') || document.querySelector('#app .small') || {}).textContent !== t && !document.querySelector('#sheet .why')", arg=a['at'])
    if not ends:
        errors.append(f'{tag} {n}: the session did not end')
    return seen


def answer(browser, lang):
    data, kinds = due_cards()
    if not {'s', 'm2', 'yn', 'order', 'dd'} <= kinds or not any(k.endswith('c') for k in kinds):
        errors.append(f'answer: kinds missing from the cards: {kinds}')
    ks = {**data, 'bf-lang': json.dumps(lang)}
    old, new = Site(browser, OLD, 'app', ks, learner_now), Site(browser, NEW, 'new', ks, learner_now)
    # every track, two of three right; four days later one track, with what is due again, all right; then nothing is due
    rounds = [(0, '/#reviews', '/reviews/', lambda i: i % 3), (4, '/#dp700-drill', '/dp700/drill/', lambda i: True), (4, '/#dp700-drill', '/dp700/drill/', lambda i: True),
              (4, '/#dp700-weak', '/dp700/weak/', lambda i: False)]
    for i, (days, o, n, f) in list(enumerate(rounds))[lang == 'pt':]:
        for s in (old, new):
            s.page.clock.set_fixed_time(learner_now / 1000 + days * 86400)
        right, wrong = play(f'answer/{lang}', old, new, o, n, f)
        if not [right and wrong, right, not right and not wrong, right and wrong][i]:
            errors.append(f'answer/{lang} {n}: {right} right and {wrong} wrong answers, not what this round is for')
    errors.extend(old.console + new.console)
    old.ctx.close(), new.ctx.close()


def session(browser):
    """What the current app doesn't do: focus, a language switch, a question that is gone, a failed download, reload."""
    data, _ = due_cards()
    cards = json.loads(data['bf-srs'])
    data['bf-srs'] = json.dumps({**cards, 'dp700|1|e1q4': {'box': 1, 'due': 1, 'sw': True}, 'dp700|99|e99q1': {'box': 1, 'due': 2, 'sw': True}, 'dp700|2|e2q999': {'box': 1, 'due': 3, 'sw': True}, 'gone|1|e1q1': {'box': 1, 'due': 4, 'sw': True}})
    s = Site(browser, NEW, 'session', data, learner_now)
    p, state = s.page, lambda: s.page.evaluate(SESSION)
    s.open('/reviews/')
    if not re.match(r'Review 1 of ', state()['at']) or p.query_selector('h1:visible').inner_text() != state()['at']:
        errors.append(f"session: starts with {state()['at']!r}")
    # keyboard only: answer, check, next; focus follows
    done = 0
    while p.query_selector('#sheet [role=radio]') is None:
        give(p, None), p.click(ACT['check']), p.click(ACT['next']), p.wait_for_selector(ACT['check'])
        done += 1
    p.focus('#sheet [data-o=B]')
    p.keyboard.press('Space')
    p.focus(ACT['check'].split(', ')[1])
    p.keyboard.press('Enter')
    if p.evaluate('document.activeElement.dataset.act') != 'next':
        errors.append('session: focus is not on Next after a check')
    # a second language keeps the question, the answer and the count
    en, box = state(), s.storage()['bf-srs']
    p.click('[data-act=settings]'), p.click('[data-lang=pt]')
    pt = state()
    if p.title() != 'Revisões · Badgefier' or pt['stem'] != en['stem'] or not pt['at'].startswith('Revisão') or [x[0] for x in pt['body']] != [x[0] for x in en['body']] or pt['foot'][1][0] != 'Próxima':
        errors.append(f'session: the switch lost the question: {en} / {pt}')
    p.click('[data-lang=en]')
    same('session switch back ', en, state())
    # the next question's exam can't load: a message, Next stays and works again
    at, n = state()['at'], 0
    p.route('**/data/*/*.json', lambda r: r.abort())
    while state()['at'].split(' of ')[0] and n < 40:  # cached exams still open; go on until one fails
        n += 1
        p.click(ACT['next'])
        p.wait_for_function("t => document.querySelector('[data-slot=err]')?.textContent || document.querySelector('[data-slot=at]')?.textContent !== t || document.querySelector('[data-slot=quiz]').hidden", arg=at)
        if p.query_selector('[data-slot=quiz][hidden]') or p.text_content('[data-slot=err]'):
            break
        at = state()['at']
        give(p, None), p.click(ACT['check'])
    if p.query_selector('[data-slot=quiz][hidden]') or "Couldn't load the next question" not in p.text_content('[data-slot=err]') or state()['at'] != at:
        errors.append('session: a question that does not load gives no message')
    else:
        kept = s.storage()
        p.unroute('**/data/*/*.json')
        p.click(ACT['next'])
        p.wait_for_selector(ACT['check'])
        if state()['at'] == at or p.text_content('[data-slot=err]'):
            errors.append('session: Next does not work after a failed download')
        same('session: a failed download wrote ', kept, s.storage())
        s.console.clear()  # the failed downloads
    # reload: what was answered is saved, the rest is still due; cards without a question stay as they were
    left = len([1 for k, v in json.loads(s.storage()['bf-srs']).items() if k[0] != '_' and v['due'] <= learner_now])
    s.open('/reviews/')
    if int(state()['nav']) != left:
        errors.append(f"session: {left} due, the badge says {state()['nav']}")
    for _ in range(80):
        if 'end' in state():
            break
        give(p, None), p.click(ACT['check']), p.click(ACT['next'])
        p.wait_for_function("document.querySelector('[data-act=check]') || document.querySelector('[data-slot=quiz]').hidden")
    if state().get('end', [''])[0] != 'All caught up' or p.evaluate('document.activeElement.tagName') != 'H1':
        errors.append(f'session: did not end with focus on the heading: {state()}')
    after = json.loads(s.storage()['bf-srs'])
    same('session: cards without a question ', *({k: x.get(k) for k in ('dp700|1|e1q4', 'dp700|99|e99q1', 'dp700|2|e2q999', 'gone|1|e1q1')} for x in (json.loads(data['bf-srs']), after)))
    errors.extend(s.console)
    s.ctx.close()


def actions(browser):
    """New simulation, "Take the current version" and the share card on the track page, against the current app."""
    st = {**json.loads(state(2, 50)), 'done': True, 'recorded': True}
    st['rv'][next(iter(st['rv']))] = 9
    rec = json.loads(learner['dp700-hist'])
    changed = {**learner, 'dp700-e2': json.dumps(st)}
    last = max(i for i, r in enumerate(rec) if r['n'] == 2)
    rec[last]['qr'] = [[q['id'], 9 if i < 3 else q.get('rev', 1), 'alm', 1] for i, q in enumerate(exam(2))]
    changed['dp700-hist'] = json.dumps(rec)
    sites = [Site(browser, OLD, 'app', changed, learner_now), Site(browser, NEW, 'new', changed, learner_now)]
    old, new = sites
    pics = []
    for s in sites:
        s.open('/#dp700' if s is old else '/dp700/')
        s.page.evaluate('document.fonts.ready')
        s.page.click('[data-act=shareprog]')
        pics.append([s.page.get_attribute('#dlgIn img', a) for a in ('alt', 'src')])
        s.page.click('#dlg [data-act=close]')
    same('share card ', *[x[0] for x in pics])
    if pics[0][1] != pics[1][1] or len(pics[0][1]) < 10000:
        errors.append('share card: the picture differs from the current app')
    a, b = (s.read('track')['exams'] for s in sites)
    same('changed exam ', a, b)
    if not any('Take the current version' in str(e['acts']) for e in b):
        errors.append('actions: no exam offers its current version, nothing to compare')
    for s in sites:
        before = s.storage()
        s.page.click('[data-act=retake]')
        same(f'{s.name}: the first click on "Take the current version" wrote ', before, s.storage())
        same(f'{s.name}: button ', 'Click again to start over', s.page.text_content('[data-act=retake]'))
        s.page.click('[data-act=retake]')
        s.page.wait_for_selector('#grid .cell')
    fresh = [json.loads(s.storage()['dp700-e2']) for s in sites]
    same('retake: answers ', *[(x['ans'], x['done']) for x in fresh])
    same('retake: history ', *[s.storage()['dp700-hist'] for s in sites])
    if not new.page.url.endswith('/dp700/exam/2/'):
        errors.append(f'retake opened {new.page.url}')
    for s in sites:
        s.open('/#dp700' if s is old else '/dp700/')
        s.page.click('[data-act=newsim]' if s is old else 'text="New simulation"')
        s.page.wait_for_selector('#grid .cell')
    same('new simulation: list ', *[s.storage()['dp700-sims'] for s in sites])
    if not new.page.url.endswith('/dp700/exam/s3/'):
        errors.append(f'new simulation opened {new.page.url}')
    new.page.go_back()
    new.page.wait_for_selector('text="S3"')
    if new.page.get_attribute('text="New simulation"', 'href') != '/dp700/exam/s4/':
        errors.append('new simulation: after Back, the next one is not s4')
    errors.extend(old.console + new.console)
    for s in sites:
        s.ctx.close()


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
                if view == 'pack' and s.page.title() != f"{pt['h1']} · DP-700 · Badgefier":
                    errors.append(f'switch {path}: the tab says {s.page.title()!r}')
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
        s.page.wait_for_function("document.querySelector('#impmsg')?.textContent || !document.querySelector('.dlg.on')")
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
        if s.page.query_selector('.dlg.on'):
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
        for path in ('/', '/dp700/', '/dp700/pack/', '/dp700/pack/2/', '/dp700/pack/s1/', '/reviews/', '/dp700/drill/', '/dp700/weak/'):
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
        s.page.wait_for_selector('.dlg.on')
        if s.page.evaluate("document.documentElement.scrollWidth > window.innerWidth || [...document.querySelectorAll('.dlg, .dlg .in')].some(e => e.scrollWidth > e.clientWidth)"):
            errors.append(f'{w}px backup dialog: horizontal overflow')
        errors.extend(s.console)
        s.ctx.close()


JOBS = {**{f'{n}/{l}': (compare, n, l) for n in DATA for l in ('en', 'pt')}, **{f'answer/{l}': (answer, l) for l in ('en', 'pt')}, 'session': (session,), 'actions': (actions,), 'switch': (switch,), 'backup': (backup,), 'damaged': (damaged,), 'phone': (phone,)}


def run(job):
    global OLD, NEW, checks
    errors.clear()
    checks = 0
    if not OLD:
        OLD, NEW = (serve(os.path.join(ROOT, *d))[1] for d in (('site',), ('web', 'dist')))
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
