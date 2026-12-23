"""The saved-progress views in a browser: with the same saved data and clock, every view must show what that data means
and leave the right localStorage behind. What it means comes from the core modules, run in Node on the same data
(`facts()`; the golden tests hold them), and from the rules in CLAUDE.md; wording comes from the site's own strings.

Datasets: no data, partial (exams in progress, one finished but not recorded, topics mastered on another track), a
learner's months on dp700 (the saved data at the end of the golden `progress` scenario) and the schema-1 fixture.
Views: home, track pages, study packs, reviews, drill and weak-topic pages, in English and Portuguese.
Whole review sessions and a weak-topic quiz are answered, checking text and saved data at every step. Then new
simulations, retakes and the share card, the backup dialog, hostile and damaged data, and 390/360px.

The jobs don't depend on each other and run in up to 4 processes, each with its own server and browser; arguments
pick jobs by a part of their name (`python3 tests/web_progress.py backup learner`).

Usage: python3 build.py && (cd web && npm run build) && python3 tests/web_progress.py [job...]   (needs requirements-dev.txt)
"""
import datetime, json, os, re, sys
from concurrent.futures import ProcessPoolExecutor
from playwright.sync_api import sync_playwright
from expected import ROOT, core, diff, load, pct, r1, score
from pages_server import serve

cat = load('site', 'data', 'catalog.json')
NEW = ''  # set in each worker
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


# ---------- what the saved data means ----------
FACTS = """
  const day = args[0], out = { words: (await import('./web/src/lib/i18n.ts')).STR, tracks: {}, packs: {} }, docs = file('docs.json'), dump = () => storage.dump();
  await C.startup(core);
  await C.ensureRecorded(core, tr(day)); out.first = dump();
  for (const t of tracks) if (t.status === 'ready') await C.ensureRecorded(core, t);
  out.all = dump();
  for (const t of tracks) if (t.status === 'ready') {
    const h = C.hist(core.s, t.id), cur = h.length ? C.curById(await C.allBank(core, t)) : {}, m = C.mastery(core, t.id), lat = C.latest(core, t.id), o = args.includes(t.id) ? C.overlap(core, t, docs) : null;
    const states = Object.fromEntries([...t.exams.map(e => e.n), ...C.sims(core.s, t.id).map(k => 's' + k)].map(n => { const st = C.getSt(core.s, t, n); return [n, { done: !!st.done, a: Object.keys(st.ans).length, changed: st.done ? C.verDiff(C.lastRec(core, t.id, n)[0], cur)?.n || 0 : 0 }]; }));
    out.tracks[t.id] = { m, r: C.readiness(t, m), sw: C.swTotal(lat), latest: Object.fromEntries(Object.entries(lat).map(([n, x]) => [n, [x.score, x.count]])), states, sims: C.sims(core.s, t.id), due: C.srsDue(core, t.id).length,
      hist: h.map(x => ({ n: x.n, date: x.date, score: x.score, count: x.count, secs: x.secs, changed: C.verDiff(x, cur)?.n ?? null })), good: o?.good || 0, total: o?.total || 0 };
  }
  for (const n of [null, 2, 's1']) { const t = tr(day), P = C.packWeights(core, t, docs, n), mq = await C.missedByTopic(core, t, n);
    out.packs[n || ''] = { recs: P.recs.length, lessons: C.lessonsFor(file('catalog.json').lessons, Object.keys(P.tagW)).map(l => l.id),
      secs: P.secs.map(x => ({ id: x.d.id + '/#' + x.s.id, title: x.s.title, topics: x.ts.map(k => [t.topics[k] || k, C.r1(P.miss[k]), (mq[k] || []).map(({ e, q }) => [e, q.n])]) })) }; }
  out.due = C.srsDue(core).map(x => [x.tid, x.n, x.q, x.box, x.sw]); out.weak = Object.keys(C.mastery(core, day)).length ? await C.weakItems(core, tr(day)) : [];
  const b = C.backupAge(core); out.backup = [b.days, b.cls];
  return out;"""


def facts(keys, now, *tracks):
    return core(FACTS, *(tracks or ['dp700']), {'storage': keys, 'now': now})


def level(p):
    return 'ok' if p >= .8 else 'flag' if p >= .7 else 'bad'


def expected(view, f, lang, tid=None, n=''):
    """What READ gives for a view, from the facts of its saved data."""
    w = lambda k, /, **v: re.sub(r'\{(\w+)\}', lambda m: str(v.get(m[1], m[0])), f['words'][lang][k])
    num = lambda x: f'{x:g}'
    label = lambda n: w('simN', n=str(n)[1:]) if str(n)[0] == 's' else f"{w('exam')} {n}"
    ready = lambda p: w({'ok': 'likely', 'flag': 'border', 'bad': 'notyet'}[level(p)])
    nav = str(len(f['due'])) if f['due'] else ''
    if view == 'home':
        cards = []
        for t in (t for t in cat['tracks'] if t['status'] == 'ready'):
            x, segs = f['tracks'][t['id']], []
            for e in t['exams']:
                st, got, name = x['states'][str(e['n'])], x['latest'].get(str(e['n'])), f"{w('exam')} {e['n']}"
                if st['done'] and got:
                    v = pct(*got)
                    segs.append([f'seg {level(got[0] / got[1])}', f'{name}: {v}%', str(v), f'{max(8, v)}%'])
                elif st['a']:
                    segs.append(['seg prog', f"{name}: {st['a']}/{e['count']}", f"{st['a']}/{e['count']}", f"{max(8, pct(st['a'], e['count']))}%"])
                else:
                    segs.append(['seg', name, str(e['n']), ''])
            v = x['r'] and pct(x['r']['p'], 1)
            done = sum(s[0] in ('seg ok', 'seg flag', 'seg bad') for s in segs)
            cards.append({'track': t['id'], 'ring': f"{w('readiness')}: {v}% ± {num(x['r']['m95'])}|{v}" if x['r'] else '', 'segs': segs,
                          'st': ' · '.join([w('completed', n=f"{done}/{len(t['exams'])}")] + ([ready(x['r']['p'])] if x['r'] else []) + ([w('ttReviews', n=x['due'])] if x['due'] else []))})
        days, cls = f['backup']
        age = w('neverBackup') if days is None else w('lastBackup', d=w('today') if days < 1 else w('daysAgo', n=days))
        return {'nav': nav, 'cards': cards, 'due': w('ttReviews', n=nav) if nav else w('ttReviews0'), 'backup': [f'tt {cls}'.strip(), age if cls else w('ttBackupD'), age]}
    if view == 'track':
        t, x, exams = next(t for t in cat['tracks'] if t['id'] == tid), f['tracks'][tid], []
        status = lambda st, got, c: w('statusDone', p=pct(*got), s=num(got[0]), c=got[1]) if st['done'] and got else w('statusProg', a=st['a'], c=c)
        for e in sorted(t['exams'], key=lambda e: e['level'] == 'hard'):
            st, at = x['states'][str(e['n'])], f"/{tid}/%s/{e['n']}/"
            new = w('statusNew', c=e['count'], k=e['caseName']) if e['caseName'] else w('statusNew0', c=e['count'])
            acts = [[w('review'), at % 'review'], [w('pack'), at % 'pack']] + [w('takeCur')] * (st['changed'] > 0) if st['done'] else [[w('cont' if st['a'] else 'start'), at % 'exam']]
            exams.append({'num': str(e['n']), 'done': st['done'], 'status': status(st, x['latest'].get(str(e['n'])), e['count']) if st['done'] or st['a'] else new,
                          'changed': [w('chgNote', n=st['changed'])] if st['changed'] else [], 'acts': acts})
        sims = []
        for k in x['sims']:
            st = x['states'][f's{k}']
            sims.append([label(f's{k}'), status(st, x['latest'].get(f's{k}'), t.get('simSize', 50)), f"/{tid}/{'review' if st['done'] else 'exam'}/s{k}/"])
        bars, ready_ = [], []
        if x['r']:
            dom = {}
            for k, (s, c) in x['m'].items():
                d = dom.setdefault(str(t['topicDomain'][k]), [0, 0])
                d[0], d[1] = d[0] + s, d[1] + c
            rows = [[t['domains'].get(d, d), *dom[d]] for d in sorted(dom)] + sorted(([t['topics'].get(k, k), s, c] for k, (s, c) in x['m'].items()), key=lambda r: r[1] / r[2])
            bars = [[f'{l} {num(r1(s))}/{num(c)}', f'{pct(s, c)}%', 'low' if pct(s, c) < 60 else 'mid' if pct(s, c) < 80 else ''] for l, s, c in rows]
            ready_ = [f"{pct(x['r']['p'], 1)}%", f"{w('readiness')}: {ready(x['r']['p'])}", w('readyNote', m=num(x['r']['m95']), sw=x['sw'])]
        ver = lambda c: '—' if c is None else w('verOld' if c else 'verCur')
        att = [[label(h['n']), h['date'], f"{pct(h['score'], h['count'])}%", f"{pct(h['secs'] / 60, 100)}m", ver(h['changed']), f'/{tid}/attempt/{i}/'] for i, h in reversed([*enumerate(x['hist'], 1)])]
        return {'nav': nav, 'exams': exams, 'sims': sims, 'ready': ready_, 'bars': bars, 'attempts': att, 'carry': [w('carry', a=x['good'], b=x['total'])] if x['good'] else []}
    P = f['packs'][n]
    secs = []
    for x in P['secs']:
        refs = [r for _, _, l in x['topics'] for r in l[:4]]
        secs.append({'h': x['title'], 'doc': f"/docs/{x['id']}", 'topics': [f"{k} ({w('missed', n=num(m))})" for k, m, _ in x['topics']], 'refs': [f'/dp700/review/{e}/ Q{q}' for e, q in refs],
                     'more': [f'+{len(l) - 4}' for _, _, l in x['topics'] if len(l) > 4]})
    note = w('packP', x='' if n else w('packAcross', n=P['recs'])) if P['recs'] else w('packNone')
    return {'nav': nav, 'h1': w('packHn', n=label(n)) if n else w('packH'), 'note': note, 'lessons': [f'/lessons/{l}/' for l in P['lessons']], 'secs': secs, 'top': min(12, len(secs))}


READ = r"""(view) => {
  const txt = el => el ? el.textContent.replace(/\s+/g, ' ').trim() : '', all = (sel, f, root = document) => [...root.querySelectorAll(sel)].filter(e => !e.hidden).map(f);
  document.querySelectorAll('.acts .vh').forEach(e => e.remove()); // the exam's name, for screen readers
  const href = a => a ? a.getAttribute('href') : '', nav = txt([...document.querySelectorAll('nav .badge')].find(e => !e.hidden));
  if (view === 'home') { const b = document.querySelector('[data-act=backup]'); return { nav,
    cards: all('.tcard.ready', c => ({ track: c.dataset.t, ring: c.querySelector('.ring') ? c.querySelector('.ring').title + '|' + txt(c.querySelector('.ring')) : '', st: txt(c.querySelector('.st')),
      segs: all('.seg', s => [s.className.trim(), s.title, txt(s), (s.querySelector('i') || { style: {} }).style.height || ''], c) })),
    due: txt(document.querySelector('[data-slot=due]')), backup: [b.className.trim(), txt(document.querySelector('[data-slot=backupAge]')), b.title] } }
  if (view === 'track') { const prog = document.querySelector('[data-slot=progress]'), box = document.querySelector('.readybox'); return { nav,
    exams: all('.exgrp .ex', e => ({ num: txt(e.querySelector('.num')), done: e.classList.contains('done'), status: txt(e.querySelector('[data-slot=status]').firstChild), changed: all('[data-slot=status] div', txt, e),
      acts: all('.acts a', a => [txt(a), href(a)], e).concat(all('.acts button', txt, e)) })),
    sims: all('[data-slot=sims] .ex', e => [txt(e.querySelector('b')), txt(e.querySelector('.small')), href(e.querySelector('a'))]),
    ready: box ? [txt(box.querySelector('.big')), txt(box.querySelector('b')), txt(box.querySelector('.small'))] : [],
    bars: all('.bar', b => [txt(b.querySelector('span')), txt(b.querySelector('b')), b.querySelector('i').className], prog),
    attempts: all('[data-attempts] tbody tr', r => [...all('td', txt, r), href(r.querySelector('a'))]), carry: all('[data-slot=carry]', txt).filter(Boolean) } }
  const secs = all('section.doc', s => ({ h: txt(s.querySelector('h2')), doc: href(s.querySelector('.from a')), topics: all('.from:nth-of-type(2) > b', b => txt(b) + b.nextSibling.textContent.replace(/\s+$/, ''), s),
    refs: all('.packq a', a => href(a) + ' ' + txt(a).match(/Q\d+/)[0], s), more: all('.packq', q => (txt(q).match(/ · (\+\d+)$/) || [])[1], s).filter(Boolean) }));
  return { nav, h1: txt(document.querySelector('h1')), note: txt(document.querySelector('[data-slot=pack] > p')), lessons: all('.lchip', href), secs, top: all('[data-slot=pack] > section.doc', x => 1).length };
}"""


class Site:
    def __init__(self, browser, name, keys, now, width=1280):
        self.base, self.name, self.where = NEW, name, ''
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


def same(label, got, want):
    global checks
    checks += 1
    errors.extend(f'{label}{x}' for x in diff(got, want)[:3])


# ---------- jobs ----------
def shows(browser, name, lang):
    """Every view of one dataset, in one language."""
    keys, now = DATA[name]
    ks = {**keys, 'bf-lang': json.dumps(lang)}
    s, tag = Site(browser, name, ks, now), f'{name}/{lang}'
    tracks = ['dp700', 'scs-c03', 'clf-c02', 'dp600'] if lang == 'en' else ['dp700']
    f = facts(ks, now, *tracks)
    # one track page first: on a direct visit only that track is recorded and its review cards seeded
    s.open('/dp700/')
    same(f'{tag} first visit, storage', s.storage(), f['first'])
    views = [('home', '/', None, '')] + [('track', f'/{t}/', t, '') for t in tracks] + [('pack', f'/dp700/pack/{n and n + "/"}', None, n) for n in ('', '2', 's1')]
    for view, path, tid, n in views:
        s.open(path)
        got = s.page.evaluate(READ, view)
        same(f'{tag} {path} ', got, expected(view, f, lang, tid, n))
        same(f'{tag} {path} storage', s.storage(), f['all'])
        # the datasets must reach every part, or a match proves nothing
        need = {('learner', '/dp700/'): ['ready', 'bars', 'attempts', 'sims', 'nav'], ('learner', '/dp700/pack/'): ['secs', 'lessons'], ('learner', '/dp700/pack/s1/'): ['secs'], ('partial', '/scs-c03/'): ['carry', 'ready']}
        errors.extend(f'{tag} {path}: no {k} to check' for k in need.get((name, path), []) if not got[k])
    # reviews, drill, weak: the first question, or why there is none
    mine = [x for x in f['due'] if x[0] == 'dp700']
    for path, n, none in (('/reviews/', len(f['due']), 'revNone'), ('/dp700/drill/', len(mine), 'revNone'), ('/dp700/weak/', len(f['weak']), 'weakH')):
        s.open(path)
        got = s.page.evaluate(SESSION)
        if n and (not re.match(rf'\w+ 1 \w+ {n} · ', got.get('at', '')) or not got['stem']) or not n and got.get('end', [''])[0] != f['words'][lang][none]:
            errors.append(f'{tag} {path}: {n} questions, the page shows {got}')
        same(f'{tag} {path} storage', s.storage(), f['all'])
    errors.extend(s.console)
    s.ctx.close()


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
  const nav = txt([...document.querySelectorAll('nav .badge')].find(e => !e.hidden)), brand = document.body.dataset.brand;
  if (!document.querySelector('#sheet')) { const c = document.querySelector('[data-slot=card]'); return { nav, end: [...c.querySelectorAll('h1, p, a')].map(txt), links: [...c.querySelectorAll('a')].map(a => a.getAttribute('href')) } }
  const mark = e => ['ok', 'bad', 'fix'].filter(x => e.classList.contains(x)).join('');
  return { nav, brand, at: txt(document.querySelector('[data-slot=at]')), cases: all('#sheet details.case', d => d.open), stem: txt(document.querySelector('#sheet .stem')),
    body: all('#sheet .opt, #sheet .yn, #sheet .oitem', e => [mark(e), txt(e), e.getAttribute('aria-checked')]), marks: all('#sheet .opt, #sheet .yn, #sheet .oitem, #sheet .stem .ddv', mark),
    picks: all('#sheet select', s => s.value), pressed: all('#sheet [data-yn]', b => b.getAttribute('aria-pressed')), why: txt(document.querySelector('.why')), links: all('.why a', a => a.getAttribute('href')),
    foot: [...document.querySelector('#sheet .nav').children].map(b => [txt(b), b.disabled === true, b.getAttribute('href') || '']) } }"""
ACT = {'check': '[data-act=check]', 'next': '#sheet [data-act=next]'}
BOX_DAYS = [0, 1, 3, 7, 16, 35]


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


def play(tag, s, path, items, words, answers):
    """One session over `items` ([track, exam, question id, box, sure-but-wrong] or a quiz's question with its topic),
    checked before and after every answer. Returns how many were right and wrong."""
    s.open(path)
    p, now, weak = s.page, s.page.evaluate('Date.now()'), path.endswith('/weak/')
    w = lambda k, /, **v: re.sub(r'\{(\w+)\}', lambda m: str(v[m[1]]), words[k])
    cards, seen, flat = json.loads(s.storage()['bf-srs']), [0, 0], lambda x: re.sub(r'[`*\s]', '', x)
    due = lambda: str(sum(v['due'] <= now for k, v in cards.items() if k[0] != '_') or '')

    def look(what):
        got = p.evaluate(SESSION)
        same(f'{tag} {path} {what}: storage ', json.loads(s.storage()['bf-srs']), cards)
        same(f'{tag} {path} {what}: nav count ', got['nav'], due())
        return got

    for i, it in enumerate(items):
        step = f'question {i + 1}'
        tid, n, qid = (it['tid'], it['n'], it['q']) if weak else it[:3]
        t = next(t for t in cat['tracks'] if t['id'] == tid)
        q, k = next((q, k) for q, k in zip(load('site', 'data', tid, f'exam{n}.json')['qs'], load('site', 'data', tid, f'key{n}.json')) if q['id'] == qid)
        got = look(step)
        if 'end' in got:
            errors.append(f'{tag} {path}: ended after {i} of {len(items)}')
            return seen
        at = w('weakDue', i=i + 1, n=len(items), c=t['code'], t=t['topics'][it['topic']]) if weak else w('revDue', i=i + 1, n=len(items), c=t['code'], e=n, q=q['n'], b=it[3]) + (f" · {words['fSW']}" if it[4] else '')
        plain = flat(re.split(r'```|\{\{', q['stem'])[0])[:80]
        same(f'{tag} {path} {step} ', [got['at'], flat(got['stem']).startswith(plain), got['why'], got['cases'], got['brand'], [x[1] for x in got['foot']]], [at, True, '', [False] * bool(q.get('case')), t['theme'], [False, q['kind'] != 'none']])
        a = k['ans'] if answers(i) else first_choice(q)
        give(p, k['ans'] if answers(i) else None)
        got = look(f'{step} answered')
        same(f'{tag} {path} {step} answered ', [got['why'], got['foot'][1][1]], ['', False])
        p.click(ACT['check'])
        p.wait_for_selector(ACT['next'])
        v = score(q['kind'], k['ans'], a)
        key, card = f'{tid}|{n}|{qid}', cards.get(f'{tid}|{n}|{qid}')
        if weak:
            if v < 1:
                cards[key] = {'box': 1, 'due': now, 'sw': bool(card and card['sw'])}
        elif v < 1:
            cards[key] = {**card, 'box': 1, 'due': now}
        elif card['box'] == 5:
            del cards[key]
        else:
            cards[key] = {**card, 'box': card['box'] + 1, 'due': now + BOX_DAYS[card['box'] + 1] * 864 * 10**5}
        got = look(f'{step} checked')
        L = 'ABCDEFGH'
        if q['kind'] in ('yn', 'dd'):
            marks = [m for x, y in zip(a, k['ans']) for m in (['ok'] if x == y else ['bad'] if q['kind'] == 'yn' else ['bad', 'fix'])]
        elif q['kind'] == 'order':
            marks = ['ok' if x == y else 'bad' for x, y in zip(a, k['ans'])]
        else:
            marks = ['ok' if l in k['ans'] else 'bad' if l in a else '' for l in L[:len(q['opts'])]]
        verdict = words['rightL' if v >= 1 else 'partlyL' if v > 0 else 'wrongL']
        same(f'{tag} {path} {step} checked ', [got['at'], got['marks'], got['why'].split(' · ')[0], flat(k['expl'])[:60] in flat(got['why']), k['src'] in got['links'], got['foot'][1][0]], [at, marks, verdict, True, True, words['next']])
        seen[v < 1] += 1
        p.click(ACT['next'])
        p.wait_for_function("t => document.querySelector('[data-slot=quiz]').hidden || document.querySelector('[data-slot=at]').textContent !== t && !document.querySelector('#sheet .why')", arg=at)
    got = look('end')
    later = sorted(v['due'] for k, v in cards.items() if k[0] != '_')
    day = datetime.datetime.fromtimestamp(later[0] / 1000, datetime.timezone.utc) if later else None
    date = '—' if not day else f'{day:%d/%m/%Y}' if words['next'] == 'Próxima' else f'{day.month}/{day.day}/{day.year}'
    title, text = ('weakDone', w('weakDoneP', r=seen[0], n=len(items))) if weak else ('revDone', w('revDoneP', r=seen[0], n=len(items), d=date))
    if items:
        same(f'{tag} {path} end ', got.get('end', [])[:2], [words[title], text])
    else:
        same(f'{tag} {path} nothing due ', got.get('end', [])[:2], [words['revNone'], words['revNoneP']])
    return seen


def first_choice(q):
    """What give() leaves when it is not told what to answer."""
    n = len(q['opts'])
    return {'yn': 'Y' * n, 'dd': 'A' * n, 'order': 'ABCDEFGH'[:n], 'm2': 'AB', 'm3': 'ABC'}.get(q['kind'], 'A')


def answer(browser, lang):
    data, kinds = due_cards()
    if not {'s', 'm2', 'yn', 'order', 'dd'} <= kinds or not any(k.endswith('c') for k in kinds):
        errors.append(f'answer: kinds missing from the cards: {kinds}')
    s = Site(browser, 'answer', {**data, 'bf-lang': json.dumps(lang)}, learner_now)
    # every track, two of three right; four days later one track, with what is due again, all right; then nothing is due
    rounds = [(0, '/reviews/', lambda i: i % 3), (4, '/dp700/drill/', lambda i: True), (4, '/dp700/drill/', lambda i: True), (4, '/dp700/weak/', lambda i: False)]
    for i, (days, path, f) in list(enumerate(rounds))[lang == 'pt':]:
        now = learner_now + days * 864 * 10**5
        s.page.clock.set_fixed_time(now / 1000)
        x = facts(s.storage(), now)
        items = x['weak'] if 'weak' in path else [c for c in x['due'] if path == '/reviews/' or c[0] == 'dp700']
        right, wrong = play(f'answer/{lang}', s, path, items, x['words'][lang], f)
        if not [right and wrong, right, not right and not wrong, right and wrong][i]:
            errors.append(f'answer/{lang} {path}: {right} right and {wrong} wrong answers, not what this round is for')
    errors.extend(s.console)
    s.ctx.close()


def session(browser):
    """Focus, a language switch, a question that is gone, a failed download, reload."""
    data, _ = due_cards()
    cards = json.loads(data['bf-srs'])
    data['bf-srs'] = json.dumps({**cards, 'dp700|1|e1q4': {'box': 1, 'due': 1, 'sw': True}, 'dp700|99|e99q1': {'box': 1, 'due': 2, 'sw': True}, 'dp700|2|e2q999': {'box': 1, 'due': 3, 'sw': True}, 'gone|1|e1q1': {'box': 1, 'due': 4, 'sw': True}})
    s = Site(browser, 'session', data, learner_now)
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
    p.focus(ACT['check'])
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
    """New simulation, "Take the current version" and the share card on the track page."""
    st = {**json.loads(state(2, 50)), 'done': True, 'recorded': True}
    st['rv'][next(iter(st['rv']))] = 9
    rec = json.loads(learner['dp700-hist'])
    last = max(i for i, r in enumerate(rec) if r['n'] == 2)
    rec[last]['qr'] = [[q['id'], 9 if i < 3 else q.get('rev', 1), 'alm', 1] for i, q in enumerate(exam(2))]
    changed = {**learner, 'dp700-e2': json.dumps(st), 'dp700-hist': json.dumps(rec)}
    s = Site(browser, 'actions', changed, learner_now)
    p, x = s.page, facts(changed, learner_now)['tracks']['dp700']
    s.open('/dp700/')
    p.evaluate('document.fonts.ready')
    p.click('[data-act=shareprog]')
    if f"{pct(x['r']['p'], 1)}%" not in p.get_attribute('#dlgIn img', 'alt') or p.evaluate("(i => [i.naturalWidth, i.naturalHeight])(document.querySelector('#dlgIn img'))") != [1200, 630]:
        errors.append(f"share card: {p.get_attribute('#dlgIn img', 'alt')!r}")
    p.click('#dlg [data-act=close]')
    before = s.storage()
    if x['states']['2']['changed'] < 3 or p.locator('[data-act=retake]').count() != sum(v['changed'] > 0 for k, v in x['states'].items() if k[0] != 's'):
        errors.append(f"actions: {p.locator('[data-act=retake]').count()} exams offer their current version")
    button = '.ex[data-exam="2"] [data-act=retake]'
    p.click(button)
    same('the first click on "Take the current version" wrote ', s.storage(), before)
    same('retake button ', p.text_content(button), 'Click again to start over')
    p.click(button)
    p.wait_for_url('**/dp700/exam/2/')
    p.wait_for_selector('#grid .cell')
    fresh = json.loads(s.storage()['dp700-e2'])
    same('retake: a fresh exam ', [fresh['ans'], fresh['done'], fresh['left']], [{}, False, 6000])
    same('retake: history ', s.storage()['dp700-hist'], before['dp700-hist'])
    s.open('/dp700/')
    p.click('text="New simulation"')
    p.wait_for_url('**/dp700/exam/s3/')
    p.wait_for_selector('#grid .cell')
    same('new simulation: list ', json.loads(s.storage()['dp700-sims']), [1, 2, 3])
    p.go_back()
    p.wait_for_selector('text="S3"')
    if p.get_attribute('text="New simulation"', 'href') != '/dp700/exam/s4/':
        errors.append('new simulation: after Back, the next one is not s4')
    errors.extend(s.console)
    s.ctx.close()


def switch(browser):
    """The language switch redraws everything and writes nothing but bf-lang."""
    s = Site(browser, 'switch', learner, learner_now)
    for path, view in (('/', 'home'), ('/dp700/', 'track'), ('/dp700/pack/', 'pack')):
        s.page.evaluate("localStorage.setItem('bf-lang', '\"en\"')")
        s.open(path)
        before, en = s.storage(), s.page.evaluate(READ, view)
        for l in ('pt', 'en'):
            s.page.click('[data-act=settings]')
            s.page.click(f'[data-lang={l}]')
            if l == 'pt':
                pt = s.page.evaluate(READ, view)
                if view == 'pack' and s.page.title() != f"{pt['h1']} · DP-700 · Badgefier":
                    errors.append(f'switch {path}: the tab says {s.page.title()!r}')
                s.open(path)
                same(f'switch {path} pt', s.page.evaluate(READ, view), pt)
        same(f'switch {path} back to en', en, s.page.evaluate(READ, view))
        same(f'switch {path} storage', before, s.storage())


def backup(browser):
    """Export, import into an empty browser; what moves the reminder; files that are not a backup."""
    s = Site(browser, 'export', learner, learner_now)
    s.open('/')
    before = s.storage()
    s.page.click('[data-act=backup]')
    s.page.wait_for_selector('.dlg textarea')
    same('opening the backup dialog wrote ', s.storage(), before)
    with s.page.expect_download() as d:
        s.page.click('.dlg .btn.pri')
    text, when = open(d.value.path(), encoding='utf-8').read(), datetime.datetime.fromtimestamp(learner_now / 1000, datetime.timezone.utc)
    same('backup file name ', d.value.suggested_filename, f'badgefier-progress-{when:%Y-%m-%d}.json')
    own = {k: v for k, v in before.items() if k.startswith('bf-') or any(k.startswith(t['id'] + '-') for t in cat['tracks'])}
    same('backup file ', json.loads(text), {'app': 'badgefier', 'version': 2, 'schema': 3, 'exported': f'{when:%Y-%m-%dT%H:%M:%S}.{learner_now % 1000:03}Z', 'keys': own})
    same('bf-last-backup after the download ', s.storage().get('bf-last-backup'), str(learner_now))
    if 'bk-ok' not in (s.page.get_attribute('.tt[data-act=backup]', 'class') or ''):
        errors.append('backup: the tile did not turn green after the download')
    s.ctx.close()
    s = Site(browser, 'import', {}, learner_now)
    s.open('/')
    s.page.click('[data-act=backup]')
    s.page.fill('.dlg textarea', text)
    s.page.click('.dlg [data-b=import]')
    s.page.wait_for_function("document.querySelector('#impmsg')?.textContent || !document.querySelector('.dlg.on')")
    s.page.wait_for_timeout(1500)
    s.page.wait_for_load_state('networkidle')
    same('import ', {k: s.storage().get(k) for k in own}, own)
    s.ctx.close()

    # a copy that works moves the reminder; a blocked one does not
    for allow in (True, False):
        s = Site(browser, 'copy', partial_, NOW)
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
    s = Site(browser, 'bad import', partial_, NOW)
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
    s = Site(browser, 'hostile', evil, NOW)
    for path in ('/', '/dp700/', '/dp700/pack/', '/dp700/pack/1/', '/reviews/', '/dp700/drill/', '/dp700/weak/'):
        s.open(path)
        if s.page.evaluate('window.__xss') or s.page.query_selector('img[src=x]'):
            errors.append(f'hostile {path}: saved data became markup')
        if path == '/dp700/' and '<img src=x' not in s.page.text_content('[data-attempts]'):
            errors.append('hostile /dp700/: the saved text never reached the page, the check proves nothing')
    s.ctx.close()

    # damaged data: the static page stays readable, other tracks still fill in
    s = Site(browser, 'damaged', {**partial_, 'dp700-hist': '{"a":1}', 'dp600-hist': '[null]'}, NOW)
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
        s = Site(browser, f'{w}px', learner, learner_now, w)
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


JOBS = {**{f'{n}/{l}': (shows, n, l) for n in DATA for l in ('en', 'pt')}, **{f'answer/{l}': (answer, l) for l in ('en', 'pt')}, 'session': (session,), 'actions': (actions,), 'switch': (switch,), 'backup': (backup,), 'damaged': (damaged,), 'phone': (phone,)}


def run(job):
    global NEW, checks
    errors.clear()
    checks = 0
    if not NEW:
        NEW = serve(os.path.join(ROOT, 'web', 'dist'))[1]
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
    print('\n'.join(bad[:40]) if bad else f'web progress: {len(names)} jobs, {sum(c for _, c in res)} checks, ok')
    sys.exit(1 if bad else 0)
