"""The review and past-attempt pages in a browser. For saved data of every age, each page must show what `expect()` below
works out from that data and the question files: score, calibration, filters, search, domains, attempts and notes, and
for every question its text, the marks on its options, its tags and its verdict. Then the rest: time saved by either
version of the exam room, reading an attempt writes nothing, a retake keeps the finished attempt and never wipes one in
progress, no HTML from an imported backup, links that lead somewhere, the share card, keyboard focus and phone widths.

Usage: python3 build.py && (cd web && npm run build) && python3 tests/web_review.py   (needs requirements-dev.txt)
"""
import copy, datetime, json, os, re, sys
from concurrent.futures import ThreadPoolExecutor
from playwright.sync_api import sync_playwright
from expected import DUMP, ROOT, answered, core, data, diff, load, pct, r1, score
from pages_server import serve

TR = 'dp700'
T0 = datetime.datetime(2026, 12, 1, 9, 0, 0)
new_srv, NEW = serve(os.path.join(ROOT, 'web', 'dist'))
CAT = next(t for t in data('catalog.json')['tracks'] if t['id'] == TR)
ARCHIVE = data(f'{TR}/archive.json')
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
SCHEMA1 = {k: json.loads(v) for k, v in load('tests', 'fixtures', 'schema1-dp700.json')['keys'].items()}
SIM = taken('s1', list(zip(*core('const x = await C.loadExam(core, tr(args[0]), args[1]); return [x.ex.qs, x.key]', TR, 's1'))))

# name: (page, saved data, language)
VIEWS = {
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
    'simulation': ('review/s1', {**BASE, f'{TR}-sims': [1], f'{TR}-es1': {**SIM[0], **SEEN}, f'{TR}-hist': [SIM[1]]}, 'en'),
}

# ---------- what a page shows, and what it should ----------
READ = """async () => {
  const t = e => e ? e.innerText.replace(/\\s+/g, ' ').trim() : '', $ = s => document.querySelector(s), all = (s, r = document) => [...r.querySelectorAll(s)];
  const wait = () => new Promise(r => { const c = new MessageChannel(); c.port1.onmessage = () => r(); c.port2.postMessage(0) });
  const bars = s => all(s).map(b => [t(b.querySelector('span')), t(b.querySelector('b')), b.querySelector('i').className, b.querySelector('i').style.width]);
  const o = {crumb: t($('.crumb')), notes: all('.pnote').filter(e => !e.closest('#side, .exp')).map(t), popup: !!$('#dlg')?.classList.contains('on')};
  if (o.popup) $('#dlg [data-act=close]').click();
  if (!$('#grid .cell')) { o.page = t($('.card')); o.bars = bars('.card .bar'); return o; }
  const cells = () => all('#grid .cell').map(c => [...c.classList].filter(x => x !== 'cell').sort().join(' '));
  const listed = () => all('#grid .cell').flatMap((c, i) => c.classList.contains('off') ? [] : [i]);
  const mark = e => ['ok', 'bad', 'fix'].filter(x => e.classList.contains(x)).join('');
  o.side = t($('#side')); o.score = t($('#side .big')); o.chips = all('#side [data-filter]').map(b => +t(b).match(/\\d+$/)[0]);
  o.attempts = all('#side table.t tbody tr').map(r => [...all('td', r).map(t), r.querySelector('a')?.getAttribute('href') || '']);
  o.questions = [];
  for (const c of all('#grid .cell').keys()) {
    all('#grid .cell')[c].click(); await wait();
    const s = $('#sheet'), own = e => !e.closest('details'), cell = cells()[c];
    all('details', s).forEach(d => { d.open = true }); await wait();
    o.questions.push({cell, at: t(s.querySelector('.qn')), tags: all('.meta .tag', s).map(t), text: s.textContent.replace(/[`*\\s]/g, ''), verdict: t(s.querySelector('.why h3')).split(' · ')[0],
      marks: all('.opt, .yn, .oitem, .stem .ddv', s).filter(own).map(mark), yours: all('.opt', s).filter(own).map(e => [...e.querySelectorAll('.pill')].map(t).join()), now: all('details.case', s).length,
      links: all('.why a', s).map(a => a.getAttribute('href')), off: all('.nav button', s).map(b => b.disabled)});
  }
  o.filters = {}; o.search = {};
  for (const f of ['wrong', 'sw', 'uw', 'ur', 'flag', 'all']) {
    $(`[data-filter=${f}]`).click(); await wait();
    o.filters[f] = [listed(), +t($('#prog')).match(/\\d+/)[0], all('[data-filter][aria-pressed=true]').map(b => b.dataset.filter).join()];
  }
  for (const q of ['lakehouse', 'WAREHOUSE  a ', 'delta table']) {
    $('#q').value = q; $('#q').dispatchEvent(new InputEvent('input', {bubbles: true})); await wait();
    o.search[q] = listed();
  }
  $('[data-act=code]').click(); o.code = $('#code').value; $('#dlg [data-act=close]').click();
  $('[data-act=results]').click(); o.results = t($('#dlgIn')); o.bars = bars('#dlgIn .bar'); $('#dlg [data-act=close]').click();
  return o;
}"""
WORDS = {
    'en': dict(question='Question {} of {}', case='Case study', flag='Flagged', s='You were sure', u='You were unsure', upd='Updated after you took this exam', ret='Retired question',
               gone='the version you answered was not kept', skip='Updated since you answered · not scored', sec='{} on this question', verdict=('Right', 'Partly right', 'Wrong', 'Not answered'), yours='Your answer', key='Correct answer',
               att='An earlier attempt ({})', noans='your answers were not saved', chg='{} questions changed since you took this exam.', parts=('updated', 'retired', 'added'), noqr='only its score and topics were saved',
               cal='Sure: {} answers, {}% right · Unsure: {}, {}% right', ver=('Current', 'Earlier'), backup=('Last backup: {} days ago', 'No backup yet'), pas=('comfortably in pass range', 'borderline pass range', 'below pass range')),
    'pt': dict(question='Questão {} de {}', case='Estudo de caso', flag='Marcada', s='Você tinha certeza', u='Você não tinha certeza', upd='Atualizada depois que você fez o simulado', ret='Questão retirada',
               gone='a versão que você respondeu não foi guardada', skip='Atualizada depois da sua resposta · não pontua', sec='{} nesta questão', verdict=('Certa', 'Parcialmente certa', 'Errada', 'Não respondida'), yours='Sua resposta', key='Resposta correta',
               att='Uma tentativa anterior ({})', noans='suas respostas não foram salvas', chg='{} questões mudaram desde que você fez este simulado.', parts=('atualizadas', 'retiradas', 'novas'), noqr='só a nota e os tópicos foram salvos',
               cal='Com certeza: {} respostas, {}% certas · Sem certeza: {}, {}% certas', ver=('Atual', 'Anterior'), backup=('Último backup: há {} dias', 'Nenhum backup ainda'), pas=('com folga na faixa de aprovação', 'no limite da aprovação', 'abaixo da aprovação')),
}
mmss = lambda s: f'{s // 60}:{s % 60:02}'
flat = lambda x: re.sub(r'[`*\s]', '', x)
BANK = {q['id']: (e['n'], q, k) for e in CAT['exams'] for q, k in exam(e['n'])}


def changes(rec):
    """Questions updated, retired and added since an attempt; None when its questions were not recorded."""
    if 'qr' not in rec:
        return None
    seen = {i: rev for i, rev, *_ in rec['qr']}
    return (sum(i in BANK and BANK[i][1].get('rev', 1) != v for i, v in seen.items()), sum(i not in BANK for i in seen),
            sum(n == rec['n'] and i not in seen for i, (n, *_) in BANK.items()))


def rows(rec, st):
    """The questions of a review: (question, key, score, what happened to the question since, seconds)."""
    out = []
    if 'qr' not in rec:
        for q, k in exam(rec['n']):
            skip = st.get('rv', {}).get(q['id'], q.get('rev', 1)) != q.get('rev', 1)
            out.append((q, k, score(q['kind'], k['ans'], st['ans'].get(q['id'])), 'skip' if skip else ''))
        return out
    for i, rev, _, s in rec['qr']:
        now, kept = BANK.get(i), GIVEN.get(f'{i}@{rev}')
        if now and now[1].get('rev', 1) == rev:
            out.append((now[1], now[2], s, ''))
        else:
            out.append((kept['q'], kept['k'], s, 'upd' if now else 'ret') if kept else (now[1], now[2], s, 'gone'))
    return out


def expect(o, page, hist, st, lang, backup):
    """Checks what READ gave for one page; `st` holds the attempt's answers, marks, flags and seconds."""
    errs, w, view = [], WORDS[lang], page.split('/')
    check = lambda ok, msg: ok or errs.append(msg)
    same = lambda got, want, at: errs.extend(diff(got, want, '.' + at)[:3])
    at = int(view[1]) if view[0] == 'attempt' else max(i for i, r in enumerate(hist, 1) if str(r['n']) == view[1])
    rec, notes = hist[at - 1], ' | '.join(o['notes'])
    check((w['att'].format(rec['date']) in notes) == (view[0] == 'attempt' and 'page' not in o), f'earlier-attempt note: {notes!r}')
    bar = lambda label, s, c: [f'{label} {r1(s):g}/{c}', f'{pct(s, c)}%', 'low' if pct(s, c) < 60 else 'mid' if pct(s, c) < 80 else '', f'{pct(s, c)}%']
    if 'page' in o:
        check(rec['date'] in o['page'] and f"{pct(rec['score'], rec['count'])}%" in o['page'] and w['noqr'] in o['page'], f"summary: {o['page'][:300]!r}")
        same(o['bars'], [bar(CAT['topics'].get(t, t), s, c) for t, (s, c) in rec['topics'].items()], 'topics')
        return errs
    qs, N = rows(rec, st), len(rec['qr'] if 'qr' in rec else exam(rec['n']))
    ans, conf, flag = st['ans'], st['conf'], {k for k, v in st['flag'].items() if v}
    ids = [q['id'] for q, *_ in qs]
    scored = [i for i, x in enumerate(qs) if x[3] != 'skip']
    total, count = (rec['score'], rec['count']) if 'qr' in rec else (sum(qs[i][2] for i in scored), len(scored))
    same(o['score'], f'{pct(total, count)}%', 'score')
    p = pct(total, count)
    check(f'{r1(total):g} / {count}' in o['side'] and w['pas'][0 if p >= 80 else 1 if p >= 70 else 2] in o['side'], f"score line: {o['side'][:160]!r}")
    diffs = changes(rec)
    check((w['noans'] in notes) == ('qr' in rec and 'a' not in rec), f'note on missing answers: {notes!r}')
    if diffs and sum(diffs):
        check(w['chg'].format(sum(diffs)) in notes and all(f'{n} {x}' in notes for n, x in zip(diffs, w['parts']) if n), f'changed questions: {notes!r}, want {diffs}')
    else:
        check(w['chg'].split('{} ')[1] not in notes, f'a note on changed questions: {notes!r}')
    # filters and calibration
    keep = {'all': [*range(N)], 'wrong': [i for i in range(N) if qs[i][2] < 1], 'flag': [i for i in range(N) if ids[i] in flag]}
    for f, c, right in (('sw', 's', False), ('uw', 'u', False), ('ur', 'u', True)):
        keep[f] = [i for i in range(N) if conf.get(ids[i]) == c and (qs[i][2] >= 1) == right]
    same(o['filters'], {f: [v, len(v), f] for f, v in keep.items()}, 'filters')
    same(o['chips'], [len(set(keep[f]) & set(scored)) if f != 'all' else N for f in ('all', 'wrong', 'sw', 'uw', 'ur', 'flag')], 'chips')
    cal = [[i for i in scored if conf.get(ids[i]) == c] for c in 'su']
    if any(cal):
        text = w['cal'].format(*[x for c in cal for x in (len(c), pct(sum(qs[i][2] >= 1 for i in c), len(c)) if c else 0)])
        check(text in o['side'], f"calibration: no {text!r}")
    for text, found in o['search'].items():
        hay = lambda q, k: f"{q['stem']} {json.dumps(q['opts'], ensure_ascii=False)} {k['expl']} {CAT['topics'].get(k['t'], '')}".lower()
        same(found, [i for i, (q, k, *_) in enumerate(qs) if all(x in hay(q, k) for x in text.lower().split())], f'search {text!r}')
        check(found and len(found) < N, f'search {text!r} finds {len(found)} of {N}: it proves nothing')
    # every question
    for i, ((q, k, s, old), got) in enumerate(zip(qs, o['questions'], strict=True)):
        a, c, sec, n = ans.get(q['id'], ''), conf.get(q['id']), st.get('qt', {}).get(q['id'], 0), i + 1
        tags = [w['case']] * bool(q.get('case')) + [w['flag']] * (q['id'] in flag) + [w[x] for x in (c, old) if x] + [w['sec'].format(mmss(sec))] * bool(sec)
        check(got['at'] == w['question'].format(n, N) and len(got['tags']) == len(tags) + 1 and all(x in y for x, y in zip(tags, got['tags'][1:])), f"question {n}: {got['at']} {got['tags']}, want {tags}")
        same(got['cell'].split(), sorted(['cur', 'ok' if s >= 1 else 'part' if s > 0 else 'bad'] + ['flag'] * (q['id'] in flag)), f'question {n} cell')
        if old == 'skip':
            continue
        same(got['verdict'], w['verdict'][0 if s >= 1 else 1 if s > 0 else 2 if a else 3], f'question {n} verdict')
        L, kind, opts = 'ABCDEFGH', q['kind'], q['opts']
        if kind in ('yn', 'dd'):
            marks = [m for j, x in enumerate(k['ans']) for m in (['ok'] if a[j:j + 1] == x else ['bad'] if kind == 'yn' else ['bad', 'fix'])]
        elif kind == 'order':
            marks = ['ok' if x == y else 'bad' for x, y in zip(a, k['ans'])] or [''] * len(opts)
        else:
            marks = ['ok' if L[j] in k['ans'] else 'bad' if L[j] in a else '' for j in range(len(opts))]
            same(got['yours'], [','.join([w['key']] * (L[j] in k['ans']) + [w['yours']] * (L[j] in a)) for j in range(len(opts))], f'question {n} answers')
        same(got['marks'], marks, f'question {n} marks')
        shown = [flat(x) for x in re.split(r'```\w*|\{\{\d+\}\}', q['stem'])] + ([flat(x) for x in opts] if kind != 'dd' else [])
        lost = [x for x in shown if not re.search(r'[<>\[|#]|^-', x) and x[:80] not in got['text']]
        check(not lost and flat(k['expl'])[:40] in got['text'], f'question {n}: text missing: {lost[:2] or k["expl"][:60]}')
        check(k.get('src') in got['links'] and any('/issues/new?' in x and q['id'] in x for x in got['links']), f"question {n}: no source or report link: {got['links']}")
        same(got['now'], (old == 'upd') + bool(q.get('case')), f'question {n} case study and current version')
        same(got['off'], [i == 0, n == N], f'question {n} buttons')
    # attempts, results, answer code, backup reminder
    ver = lambda r: '—' if changes(r) is None else w['ver'][sum(changes(r)) > 0]
    same(o['attempts'], [[r['date'], f"{pct(r['score'], r['count'])}%", ver(r), '' if i == at else f'/{TR}/attempt/{i}/'] for i, r in reversed([*enumerate(hist, 1)]) if r['n'] == rec['n']], 'attempts')
    dom = {}
    for i in scored:
        d = dom.setdefault(str(CAT['topicDomain'].get(qs[i][1]['t']) or qs[i][1]['d']), [0, 0])
        d[0], d[1] = d[0] + qs[i][2], d[1] + 1
    same(o['bars'], [bar(CAT['domains'][d], r1(dom[d][0]), dom[d][1]) for d in sorted(dom)], 'domains')
    blank = sum(not answered(qs[i][0], ans.get(ids[i])) for i in scored)
    check(f'{p}%' in o['results'] and f'{r1(total):g}/{count}' in o['results'] and re.search(rf'\b{blank} (unanswered|em branco)', o['results']), f"results: {o['results'][:300]!r}")
    if ans:
        code = ' '.join(f"{i + 1}:{ans.get(q['id'], '').ljust(len(q['opts']) if q['kind'] in ('yn', 'dd') else 1, '-')}{dict(s='!', u='?').get(conf.get(q['id']), '')}" for i, (q, *_) in enumerate(qs))
        same(o['code'], f"DP700-E{rec['n']} | time {(6000 - st['left']) // 60}m | {code}", 'code')
    want = None if backup is not None and backup < 7 else w['backup'][0].format(backup) if backup else w['backup'][1]
    check((want or w['backup'][1]) in o['side'] if want else not any(x.split('{')[0] in o['side'] for x in w['backup']), f'backup reminder: want {want!r}')
    return errs


def view(browser, name):
    page, storage, lang = VIEWS[name]
    ctx = browser.new_context(viewport={'width': 1280, 'height': 900})
    ctx.route('**/archive.json', lambda r: r.fulfill(json=GIVEN))
    errs = []
    p = ctx.new_page()
    p.on('pageerror', lambda e: errs.append(f'JS error: {e}'))
    p.goto(NEW + '/fonts/')
    p.evaluate('s => { for (const k in s) localStorage.setItem(k, JSON.stringify(s[k])) }', {**storage, 'bf-lang': lang})
    p.clock.set_fixed_time(T0)
    p.goto(f'{NEW}/{TR}/{page}/')
    p.wait_for_selector('#side .cell, .card .big')
    o, d = p.evaluate(READ), p.evaluate(DUMP)
    ctx.close()
    hist, n = d[f'{TR}-hist'], page.split('/')[1]
    if page.startswith('attempt'):
        rec = hist[int(n) - 1]
        st = {'ans': rec.get('a', {}), 'conf': rec.get('cf', {}), 'flag': rec.get('fl', {}), 'qt': rec.get('qt', {}), 'left': 6000 - rec['secs']}
    else:
        st = d[f'{TR}-e{n}']
    was = storage.get('bf-last-backup')
    errs += expect(o, page, hist, st, lang, was and (ago(0) - was) // 86400000)
    # what was saved: the exam is recorded if it was not, its results count as seen, and nothing else changes
    k = f'{TR}-e{n}'
    if page.startswith('review') and storage is not SCHEMA1:
        if o['popup'] == bool(storage[k].get('seenSummary')):
            errs.append(f"results popup: open is {o['popup']}")
        extra = {'seenSummary', 'recorded', 'caseOpen'}
        errs += diff(without(d[k], *extra), without(storage[k], *extra), '.saved state')
        if not storage[k].get('recorded'):
            mine = {x: R1[x] for x in ('n', 'count', 'secs', 'wrong', 'a', 'cf', 'fl', 'qt')}
            errs += diff({x: hist[0][x] for x in mine}, mine, '.new record')
            errs += diff([[*x[:3]] for x in hist[0]['qr']], [x[:3] for x in R1['qr']], '.new record') + ([] if abs(hist[0]['score'] - R1['score']) < .2 else ['new record: score'])
    if storage is not SCHEMA1:
        keys = [x for x in storage if x != k and x != 'bf-srs' and not (x == f'{TR}-hist' and not storage.get(k, {'recorded': 1}).get('recorded'))]
        errs += diff({x: d.get(x) for x in keys}, {x: storage[x] for x in keys}, '.saved')
    return [f'{name}: {x}' for x in errs[:8]]


# ---------- everything else ----------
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
    # seconds per question, saved by the first version of the app (display number), the exam room (question id) or both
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
            return own(b, OWN[name]) if name in OWN else view(b, name)
        except Exception as e:
            return [f'{name}: {type(e).__name__}: {str(e)[:600]}']
        finally:
            b.close()


if __name__ == '__main__':
    names = [n for n in [*OWN, *VIEWS] if len(sys.argv) < 2 or sys.argv[1] in n]
    with ThreadPoolExecutor(6) as ex:
        errors = [e for r in ex.map(job, names) for e in r]
    for e in errors:
        print('FAIL', e)
    print('review:', len(names), 'runs', 'FAILED' if errors else 'ok')
    new_srv.shutdown()
    sys.exit(1 if errors else 0)
