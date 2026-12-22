"""Golden fixtures for the core TypeScript modules (web/src/lib/core/), captured from the current app.

The current app (site/index.html) is loaded in Chromium unchanged, except for one added line that exposes its
own functions as `window.__bf`, plus tests/golden/driver.js, which runs one operation at a time. Each scenario
below is a list of operations (save an exam state, record it, answer reviews, build a sim, export a backup…);
for each one the fixture keeps what the app returned and how localStorage changed. web/test/core/ replays the
same operations on the TypeScript modules and must get exactly the same results.

The app reads a frozen copy of the data (web/test/golden/data.json: the catalog, docs and the dp700 bank,
trimmed), so content edits never change the fixtures. Scenario inputs come from a seeded generator; every
expected output comes from the app.

Usage (needs requirements-dev.txt and `python3 -m playwright install chromium`):
  python3 tests/golden_capture.py                  # capture the fixtures from site/index.html
  python3 tests/golden_capture.py --check          # fail if the app no longer gives the committed fixtures
  python3 build.py && python3 tests/golden_capture.py --refresh-data   # rebuild data.json from site/data, then capture
"""
import argparse, ast, datetime, json, os, random, sys
from urllib.parse import urlparse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, 'site')
GOLD = os.path.join(ROOT, 'web', 'test', 'golden')
DRIVER = os.path.join(ROOT, 'tests', 'golden', 'driver.js')
BASE = 'http://golden.test/'
TRACK = 'dp700'
L = 'ABCDEFGH'
DAY = 86_400_000
T0 = 1_759_309_200_000  # 2025-10-01T09:00:00Z


# ---------- frozen data ----------
def cut(s, n):
    return s if not isinstance(s, str) or len(s) <= n else s[:n]


def trim_q(q):
    o = {k: q[k] for k in ('n', 'id', 'rev', 'kind', 'case') if k in q}
    o['stem'] = cut(q['stem'], 40)
    o['opts'] = [[cut(x, 12) for x in o_] if isinstance(o_, list) else cut(o_, 12) for o_ in q['opts']]
    return o


def trim_k(k):
    return {x: k[x] for x in ('n', 'id', 'ans', 't', 'd') if x in k}


def refresh_data():
    """data.json from site/data: every catalog track and doc (tags and ids only), and the dp700 bank and archive."""
    D = os.path.join(SITE, 'data')
    cat = json.load(open(os.path.join(D, 'catalog.json')))
    keep = ('id', 'vendor', 'code', 'name', 'level', 'theme', 'status', 'domains', 'docPlatforms', 'topicTags', 'docTags',
            'timeLimitMin', 'bank', 'retired', 'topics', 'topicDomain', 'domainWeights', 'simSize')
    tracks = []
    for t in cat['tracks']:
        o = {k: t[k] for k in keep if k in t}
        o['exams'] = [{k: e[k] for k in ('n', 'title', 'caseName', 'count', 'reviewed', 'level') if k in e} for e in t.get('exams', [])]
        tracks.append(o)
    catalog = {'vendors': cat['vendors'], 'platforms': cat['platforms'], 'site': {}, 'tracks': tracks,
               'lessons': [{k: l[k] for k in ('id', 'title', 'platform', 'tags')} for l in cat.get('lessons', [])]}
    docs = [{'id': d['id'], 'title': cut(d['title'], 24), 'platform': d['platform'], 'verified': d.get('verified', ''), 'lead': '',
             'sections': [{'id': s['id'], 'title': cut(s['title'], 24), 'tags': s['tags'], 'key': '', 'body': ''} for s in d['sections']]}
            for d in json.load(open(os.path.join(D, 'docs.json')))]
    tr = next(t for t in cat['tracks'] if t['id'] == TRACK)
    exams = {}
    for e in tr['exams']:
        ex = json.load(open(os.path.join(D, TRACK, f"exam{e['n']}.json")))
        key = json.load(open(os.path.join(D, TRACK, f"key{e['n']}.json")))
        exams[str(e['n'])] = {'ex': {**{k: ex[k] for k in ('id', 'title', 'caseName', 'reviewed', 'level') if k in ex},
                                     'case': cut(ex.get('case', ''), 40), 'qs': [trim_q(q) for q in ex['qs']]},
                              'key': [trim_k(k) for k in key]}
    arch = json.load(open(os.path.join(D, TRACK, 'archive.json')))
    archive = {i: {**{k: v for k, v in a.items() if k not in ('q', 'k', 'case')}, 'q': trim_q(a['q']), 'k': trim_k(a['k']),
                   'case': cut(a.get('case', ''), 40)} for i, a in arch.items()}
    # dp700's archive has no retired question yet: add one (a copy of an exam-2 entry under the retired id e2q11),
    # so attempts exercise the "Retired question" path
    src = next(a for i, a in archive.items() if i.startswith('e2q'))
    archive['e2q11@1'] = {**src, 'q': {**src['q'], 'id': 'e2q11'}, 'k': {**src['k'], 'id': 'e2q11'}, 'retired': True}
    data = {'catalog': catalog, 'docs': docs, 'banks': {TRACK: {'exams': exams, 'archive': archive}}}
    os.makedirs(GOLD, exist_ok=True)
    with open(os.path.join(GOLD, 'data.json'), 'w') as f:
        json.dump(data, f, separators=(',', ':'), sort_keys=True)
        f.write('\n')


def data_files(data):
    """URL path -> JSON body, as the app fetches them."""
    out = {'/data/catalog.json': data['catalog'], '/data/docs.json': data['docs']}
    for tid, b in data['banks'].items():
        for n, e in b['exams'].items():
            out[f'/data/{tid}/exam{n}.json'] = e['ex']
            out[f'/data/{tid}/key{n}.json'] = e['key']
        out[f'/data/{tid}/archive.json'] = b['archive']
    return {k: json.dumps(v) for k, v in out.items()}


def page_html():
    """site/index.html with its functions exposed as window.__bf and the driver appended."""
    html = open(os.path.join(SITE, 'index.html'), encoding='utf-8').read()
    end = html.rindex('\n}\n</script>')
    expose = ('\nwindow.__bf={S,T:()=>T,qScore,answered,record,getSt,ensureRecorded,srsDue,srsAnswer,srsNext,mastery,readiness,'
              'latest,lastRec,buildSim,viewExam,save,viewWeak,viewPack,overlapHtml,docs,attemptExam,hist,backupDlg,doImport,'
              'bkState,hasAnyProgress,hasProgress,get D(){return D}};')
    html = html[:end] + expose + html[end:]
    return html.replace('</body>', '<script>' + open(DRIVER, encoding='utf-8').read() + '</script>\n</body>')


# ---------- tools/grade.py's score(), from the file itself ----------
def grade_score():
    src = open(os.path.join(ROOT, 'tools', 'grade.py'), encoding='utf-8').read()
    fn = next(n for n in ast.parse(src).body if isinstance(n, ast.FunctionDef) and n.name == 'score')
    ns = {}
    exec(compile(ast.Module(body=[fn], type_ignores=[]), 'tools/grade.py', 'exec'), ns)
    return ns['score']


# ---------- browser session ----------
class Run:
    def __init__(self, browser, files, html):
        self.files, self.html, self.steps, self.logs, self.errors = files, html, [], 0, []
        self.ctx = browser.new_context(timezone_id='UTC', locale='en-US')
        self.page = self.ctx.new_page()
        self.page.route('**/*', self.serve)
        self.page.on('console', self.console)
        self.page.on('pageerror', lambda e: self.errors.append(str(e)))
        self.now = T0
        self.page.clock.set_fixed_time(self.dt(T0))
        self.page.goto(BASE + '__seed')

    def console(self, m):
        if m.type == 'error' and m.text.startswith('migration'):
            self.logs += 1

    def serve(self, route):
        path = urlparse(route.request.url).path
        if path == '/index.html':
            return route.fulfill(status=200, content_type='text/html', body=self.html)
        if path == '/__seed':
            return route.fulfill(status=200, content_type='text/html',
                                 body='<!doctype html><script>' + open(DRIVER, encoding='utf-8').read() + '</script>')
        if path in self.files:
            return route.fulfill(status=200, content_type='application/json', body=self.files[path])
        return route.fulfill(status=404, body='')

    @staticmethod
    def dt(ms):
        return datetime.datetime.fromtimestamp(ms / 1000, datetime.timezone.utc)

    def clock(self, ms):
        self.now = ms
        self.page.clock.set_fixed_time(self.dt(ms))
        if self.page.evaluate('Date.now()') != ms:
            sys.exit('golden_capture: the fixed clock did not take')
        self.steps.append({'op': {'op': 'clock', 't': ms}})

    def reload(self):
        """Load the app: bank resets and MIGRATIONS run, then the About page (no saved-data effects) renders."""
        before, logs = self.page.evaluate('__snap()'), self.logs
        self.page.goto(BASE + '__seed')  # a real page load, never a same-document hash navigation
        self.page.goto(BASE + 'index.html#about')
        self.page.wait_for_function("window.__bf && document.querySelector('#app h1') && localStorage.getItem('bf-schema')!==null")
        after = self.page.evaluate('__snap()')
        self.steps.append({'op': {'op': 'reload'}, 'ret': None,
                           'set': {k: v for k, v in after.items() if before.get(k) != v},
                           'del': sorted(k for k in before if k not in after), 'logs': self.logs - logs})

    def op(self, **o):
        r = json.loads(self.page.evaluate('o=>__op(o)', o))
        self.steps.append({'op': o, **r})
        return r['ret']

    def close(self):
        self.ctx.close()
        if self.errors:
            sys.exit('golden_capture: page errors:\n' + '\n'.join(self.errors))


# ---------- input generators (seeded; inputs only, never expected results) ----------
def qid(q):
    return q.get('id') or str(q['n'])


def answer(q, ans, mode, r):
    k, nopt = q['kind'], len(q['opts'])
    m = r.choice(['right', 'right', 'wrong', 'partial', 'blank']) if mode == 'mixed' else mode
    if m == 'blank':
        return ''
    if m == 'right':
        return ans
    if k == 's':
        return r.choice([c for c in L[:nopt] if c != ans])
    if k in ('m2', 'm3'):
        need, others = int(k[1]), [c for c in L[:nopt] if c not in ans]
        if m == 'partial':
            return ''.join(sorted(ans[:need - 1] + r.choice(others)))
        return ''.join(sorted(r.sample(others, min(need, len(others)))))
    if k == 'yn':
        flip = {'Y': 'N', 'N': 'Y'}
        a = [flip[c] if (m == 'wrong' or (m == 'partial' and i == 0)) else c for i, c in enumerate(ans)]
        if m == 'partial' and r.random() < .4:
            a[-1] = '-'
        return ''.join(a)
    if k == 'order':
        a = list(ans)
        if m == 'partial':  # two neighbours swapped
            i = r.randrange(len(a) - 1)
            a[i], a[i + 1] = a[i + 1], a[i]
            return ''.join(a)
        while ''.join(a) == ans:
            r.shuffle(a)
        return ''.join(a)
    if k == 'dd':
        out = []
        for i, c in enumerate(ans):
            ch = L[:len(q['opts'][i])]
            out.append(c if (m == 'partial' and i > 0) else r.choice([x for x in ch if x != c] or [c]))
        if m == 'partial' and r.random() < .3:
            out[-1] = '-'
        return ''.join(out)
    return ans


def gen_state(ex, key, mode, done, r, by_number=False):
    ans, conf, flag, qt = {}, {}, {}, {}
    for q, k in zip(ex['qs'], key):
        i = str(q['n']) if by_number else qid(q)
        a = answer(q, k['ans'], mode, r)
        if a:
            ans[i] = a
            if r.random() < .6:
                conf[i] = r.choice('su')
        if r.random() < .12:
            flag[i] = True
        if a or r.random() < .3:
            qt[str(q['n'])] = r.randint(5, 180)
    st = {'ans': ans, 'flag': flag, 'conf': conf, 'qt': qt, 'left': r.randint(0, 3000), 'done': done, 'cur': r.randint(0, len(ex['qs']) - 1)}
    if not by_number:
        st['rv'] = {i: next((q.get('rev', 1) for q in ex['qs'] if qid(q) == i), 1) for i in ans}
    return st


def exam(data, n):
    e = data['banks'][TRACK]['exams'][str(n)]
    return e['ex'], e['key']


# ---------- scenarios ----------
def sc_progress(R, data, r):
    """A learner's whole journey on dp700: exams, records, reviews over weeks, sims, retakes, packs, backups."""
    R.reload()
    R.op(op='progress')
    for n, mode, done in [(1, 'right', True), (2, 'wrong', True), (3, 'mixed', True), (4, 'mixed', False), (5, 'mixed', True), (8, 'mixed', True)]:
        R.op(op='setSt', tr=TRACK, n=n, st=gen_state(*exam(data, n), mode, done, r))
    R.op(op='progress')
    R.op(op='record', tr=TRACK, n=1)
    R.op(op='record', tr=TRACK, n=2)
    R.op(op='ensureRecorded', tr=TRACK)
    R.op(op='srsDue', tr=TRACK)
    R.op(op='srsDue')
    R.clock(T0 + DAY + 3_600_000)
    for i, ok in [(0, True), (0, True), (1, False), (2, True), (0, False)]:
        R.op(op='srsAnswer', tr=TRACK, i=i, ok=ok)
    R.op(op='srsDue', tr=TRACK)
    for o in ('mastery', 'readiness', 'latest'):
        R.op(op=o, tr=TRACK)
    R.op(op='lastRec', tr=TRACK, n=1)
    R.op(op='lastRec', tr=TRACK, n=7)
    # simulations
    R.op(op='seed', keys={f'{TRACK}-sims': '[1,2]'})
    s1 = R.op(op='sim', tr=TRACK, k=1)
    R.op(op='setSt', tr=TRACK, n='s1', st=gen_state(s1['ex'], s1['key'], 'mixed', True, r))
    R.op(op='record', tr=TRACK, n='s1')
    s2 = R.op(op='sim', tr=TRACK, k=2)
    R.op(op='setSt', tr=TRACK, n='s2', st=gen_state(s2['ex'], s2['key'], 'mixed', False, r))
    R.op(op='sim', tr=TRACK, k=9)
    # a retake of exam 1, finished but not recorded yet (ensureRecorded picks it up)
    R.clock(T0 + 2 * DAY)
    R.op(op='setSt', tr=TRACK, n=1, st=gen_state(*exam(data, 1), 'mixed', True, r))
    R.op(op='ensureRecorded', tr=TRACK)
    R.op(op='lastRec', tr=TRACK, n=1)
    R.op(op='mastery', tr=TRACK)
    R.op(op='readiness', tr=TRACK)
    # opening an exam whose question changed since it was answered clears that answer and stamps rv
    n = next(int(n) for n, e in sorted(data['banks'][TRACK]['exams'].items()) if any(q.get('rev', 1) > 1 for q in e['ex']['qs']) and int(n) not in (1, 2, 3, 5, 8))
    ex, key = exam(data, n)
    st = gen_state(ex, key, 'mixed', False, r)
    changed = next(qid(q) for q in ex['qs'] if q.get('rev', 1) > 1)
    st['ans'][changed] = key[[qid(q) for q in ex['qs']].index(changed)]['ans']
    st['conf'][changed] = 's'
    st['rv'][changed] = 1
    first = qid(ex['qs'][0])
    st['ans'][first] = 'A'
    st['rv'].pop(first, None)
    st['rv']['nope'] = 1
    st['cur'] = 999
    R.op(op='setSt', tr=TRACK, n=n, st=st)
    R.op(op='take', tr=TRACK, n=n)
    # views over the results
    R.op(op='weak', tr=TRACK)
    for pn in (None, 1, 3, 's1'):
        R.op(op='pack', tr=TRACK, n=pn)
    for t in (TRACK, 'dp600', 'dbx-dea', 'az900'):
        R.op(op='overlap', tr=t)
    # another track with one topic at exactly 80% (counts as mastered) and one at 75% (doesn't)
    o = next(t for t in data['catalog']['tracks'] if t['id'] == 'dp600')
    t80, t75 = list(o['topicTags'])[:2]
    R.op(op='seed', keys={'dp600-hist': json.dumps([{'n': 1, 'date': '2025-09-01', 'score': 7, 'count': 9, 'secs': 1,
                                                       'topics': {t80: [4, 5], t75: [3, 4]}, 'wrong': [], 'sw': {}}])})
    for t in (TRACK, 'dp600', 'dp900'):
        R.op(op='overlap', tr=t)
    R.op(op='seed', keys={'dp600-hist': None})
    hist = json.loads(R.op(op='raw', k=f'{TRACK}-hist'))
    for i in range(len(hist)):
        R.op(op='attempt', tr=TRACK, i=i)
    # an older attempt at exam 2 whose questions were updated or retired since
    arch = data['banks'][TRACK]['archive']
    ex, key = exam(data, 2)
    rows = []
    for q, k in zip(ex['qs'], key):
        rv = q.get('rev', 1)
        rows.append([qid(q), 1 if rv != 1 and f'{qid(q)}@1' in arch else rv, k['t'], round(r.random(), 1)])
    rows[1][1] = 7  # a rev with no archived copy: shown as the current question
    rows.insert(5, ['e2q11', 1, rows[5][2], 0])  # retired, archived copy: "Retired question"
    rows.insert(9, ['e2q20', 1, rows[9][2], 0.5])  # retired, no archived copy: left out
    rows += [[i.split('@')[0], 1, arch[i]['k']['t'], 1] for i in list(arch)[:3] if not i.startswith('e2')]
    topics = {}
    for _, _, t, s in rows:
        topics.setdefault(t, [0, 0])
        topics[t][0] += s
        topics[t][1] += 1
    old = {'n': 2, 'qt': {}, 'date': '2025-09-01', 'score': round(sum(x[3] for x in rows), 1), 'count': len(rows), 'secs': 3000,
           'topics': topics, 'wrong': [x[0] for x in rows if x[3] < 1], 'sw': {}, 'cal': {'s': [0, 0], 'u': [0, 0]}, 'qr': rows,
           'a': {}, 'cf': {}, 'fl': {}}
    R.op(op='seed', keys={f'{TRACK}-hist': json.dumps(hist + [old], separators=(',', ':'))})
    R.op(op='attempt', tr=TRACK, i=len(hist))
    R.op(op='mastery', tr=TRACK)
    R.op(op='latest', tr=TRACK)
    # reviews later on
    R.clock(T0 + 5 * DAY)
    R.op(op='srsDue', tr=TRACK)
    for i, ok in [(0, True), (1, True), (2, False), (3, True)]:
        R.op(op='srsAnswer', tr=TRACK, i=i, ok=ok)
    R.op(op='srsNext')
    R.clock(T0 + 45 * DAY)
    R.op(op='srsDue')
    for _ in range(6):
        R.op(op='srsAnswer', tr=TRACK, i=0, ok=True)
    R.op(op='srsNext')
    # backup age
    R.op(op='bkState')
    for ago in (3_600_000, 7 * DAY - 1, 7 * DAY, 10 * DAY, 30 * DAY, 31 * DAY - 1, 31 * DAY, 40 * DAY):
        R.op(op='seed', keys={'bf-last-backup': str(T0 + 45 * DAY - ago)})
        R.op(op='bkState')
    R.op(op='seed', keys={'bf-lang': '"en"', 'bf-home-filter': '"microsoft"', 'bf-lesson-stream-windows-done': '["a"]', 'other-key': '1'})
    R.op(op='export')
    # a reload runs MIGRATIONS on schema-3 data: nothing changes
    R.reload()
    R.op(op='export')


def sc_import(R, data, r, backup):
    """A backup exported by the app (scenario progress) imports into an empty browser with no loss."""
    R.clock(T0 + 50 * DAY)
    R.reload()
    R.op(op='bkState')
    R.op(op='import', text=json.dumps(backup))
    R.op(op='export')
    R.op(op='import', text='{"app":"other","keys":{}}')
    # (text that isn't JSON fails with the engine's own SyntaxError message; unit.test.ts covers it, so a browser
    # or Node update can't break the fixtures)
    R.op(op='srsDue')
    R.op(op='mastery', tr=TRACK)


def schema1_fixture():
    return json.load(open(os.path.join(ROOT, 'tests', 'fixtures', 'schema1-dp700.json')))


def sc_schema1(R, data, r):
    """tests/fixtures/schema1-dp700.json (saved by display number) loads and migrates to schema 3."""
    R.op(op='seed', keys=schema1_fixture()['keys'])
    R.reload()
    R.op(op='progress')
    R.op(op='ensureRecorded', tr=TRACK)
    R.op(op='srsDue', tr=TRACK)
    R.op(op='mastery', tr=TRACK)
    R.op(op='pack', tr=TRACK, n=None)
    R.op(op='export')


def sc_import_schema1(R, data, r):
    """The schema-1 fixture is itself a backup file: importing it migrates it."""
    R.reload()
    R.op(op='import', text=json.dumps(schema1_fixture()))
    R.op(op='srsDue', tr=TRACK)


def schema1_rich(data, r):
    ex3, key3 = exam(data, 3)
    st3 = gen_state(ex3, key3, 'mixed', True, r, by_number=True)
    st3['recorded'] = True
    sts1 = {'ans': {str(i): r.choice('ABCD') for i in range(1, 12)}, 'flag': {'4': True}, 'conf': {'2': 's', '3': 'u'},
            'qt': {'2': 30}, 'left': 100, 'done': True, 'recorded': True}
    st6 = gen_state(*exam(data, 6), 'mixed', False, r, by_number=True)
    del st6['qt']
    rec3 = {'n': 3, 'date': '2025-08-01T10:00:00.000Z', 'score': 30.5, 'count': 50, 'secs': 4000, 'topics': {'alm': [3, 4]},
            'wrong': [2, 5, 9, 40], 'sw': {'alm': 1}, 'cal': {'s': [3, 2], 'u': [1, 0]}, 'qt': {'2': 10, '5': 20}}
    recs1 = {'n': 's1', 'date': '2025-08-02T10:00:00.000Z', 'score': 20, 'count': 50, 'secs': 3000, 'topics': {},
             'wrong': [2, 5], 'sw': {}, 'cal': {'s': [0, 0], 'u': [0, 0]}}
    srs = {f'{TRACK}|3|5': {'box': 2, 'due': T0 - DAY, 'sw': True}, f'{TRACK}|3|9': {'box': 1, 'due': T0 + DAY, 'sw': False},
           f'{TRACK}|s1|7': {'box': 3, 'due': T0 - 1, 'sw': False}, f'{TRACK}|3|e3q1': {'box': 1, 'due': T0, 'sw': False},
           f'{TRACK}|3|999': {'box': 1, 'due': T0, 'sw': False}, 'dp600|1|4': {'box': 1, 'due': T0, 'sw': False}}
    j = lambda v: json.dumps(v, separators=(',', ':'))
    return {f'{TRACK}-e3': j(st3), f'{TRACK}-es1': j(sts1), f'{TRACK}-e6': j(st6), f'{TRACK}-sims': '[1]',
            f'{TRACK}-hist': j([rec3, recs1]), 'bf-srs': j(srs), f'{TRACK}-fixed': j({'3.e3q2': True, '3.40': True}),
            f'{TRACK}-bank': '3', 'bf-lang': '"en"'}


def sc_schema1_rich(R, data, r):
    """Schema-1 data with a sim, review cards keyed by number and the legacy -fixed store migrates as the app does."""
    R.op(op='seed', keys=schema1_rich(data, r))
    R.reload()
    R.op(op='ensureRecorded', tr=TRACK)
    R.op(op='srsDue')
    R.op(op='mastery', tr=TRACK)
    R.op(op='latest', tr=TRACK)


def sc_bank(R, data, r):
    """A `bank` bump in track.json archives the track's history and clears its progress, as today."""
    j = lambda v: json.dumps(v, separators=(',', ':'))
    R.op(op='seed', keys={'bf-schema': '3', f'{TRACK}-bank': '2', f'{TRACK}-hist': j([{'n': 1, 'score': 1, 'count': 2}]),
                          f'{TRACK}-e1': j({'ans': {'e1q1': 'A'}}), f'{TRACK}-es1': '{}', f'{TRACK}-sims': '[1]',
                          f'{TRACK}-fixed': '{}', f'{TRACK}-e1x': '1', f'{TRACK}-notes': '1',
                          'bf-srs': j({f'{TRACK}|1|e1q1': {'box': 1, 'due': 1, 'sw': False}, f'_seeded_{TRACK}': True,
                                       'dp600|1|e1q1': {'box': 1, 'due': 1, 'sw': False}, '_seeded_dp600': True})})
    R.reload()
    R.op(op='progress')


def sc_no_bank_key(R, data, r):
    """First visit to a track with `bank`: no -bank key yet, so `was` is null and the history copy is -hist-v1."""
    R.op(op='seed', keys={f'{TRACK}-hist': '[]', f'{TRACK}-e2': '{"ans":{}}'})
    R.reload()


def sc_migration_error(R, data, r):
    """A migration that throws is logged and skipped; the others still run and bf-schema becomes 3."""
    j = lambda v: json.dumps(v, separators=(',', ':'))
    R.op(op='seed', keys={f'{TRACK}-bank': '3', f'{TRACK}-hist': '{"x":1}',
                          f'{TRACK}-e2': j({'ans': {'1': 'A', '3': 'B'}, 'flag': {}, 'conf': {}, 'done': False})})
    R.reload()


def sc_srs_boxes(R, data, r):
    """Review cards climb boxes 1-5 (1/3/7/16/35 days), leave after box 5, and a miss sends a card back to box 1."""
    j = lambda v: json.dumps(v, separators=(',', ':'))
    R.reload()
    R.op(op='srsNext')
    a, b, c = f'{TRACK}|1|e1q1', f'{TRACK}|2|e2q5', f'{TRACK}|s1|e3q2'
    R.op(op='seed', keys={'bf-srs': j({a: {'box': 1, 'due': T0, 'sw': False}, b: {'box': 4, 'due': T0, 'sw': True},
                                         c: {'box': 5, 'due': T0 - 1, 'sw': False}, 'dp600|3|e3q1': {'box': 2, 'due': T0 - DAY, 'sw': False},
                                         f'_seeded_{TRACK}': True})})
    R.op(op='srsDue')
    R.op(op='srsDue', tr=TRACK)
    R.op(op='srsAnswer', k=c, ok=True)
    t = T0
    for _ in range(6):
        R.op(op='srsAnswer', k=a, ok=True)
        R.op(op='srsNext')
        t += 36 * DAY
        R.clock(t)
        R.op(op='srsDue', tr=TRACK)
    R.op(op='srsAnswer', k=b, ok=False)
    R.op(op='srsAnswer', k=f'{TRACK}|9|nope', ok=True)
    R.op(op='srsDue')
    R.op(op='srsNext')


def sc_schema2(R, data, r):
    """Schema-2 data: migration 3 copies each finished, recorded exam's answers into that exam's latest record only."""
    j = lambda v: json.dumps(v, separators=(',', ':'))
    st = {}
    for n, done, rec in [(1, True, True), (2, True, True), (3, True, False), (4, False, False)]:
        st[n] = gen_state(*exam(data, n), 'mixed', done, r)
        st[n]['recorded'] = rec
    rec = lambda n, **x: {'n': n, 'date': '2025-09-01', 'score': 1, 'count': 2, 'secs': 3, 'topics': {}, 'wrong': [], 'sw': {}, **x}
    R.op(op='seed', keys={'bf-schema': '2', f'{TRACK}-bank': '3', f'{TRACK}-sims': '[1]',
                          **{f'{TRACK}-e{n}': j(s) for n, s in st.items()},
                          f'{TRACK}-es1': j({'ans': {'e1q2': 'A'}, 'flag': {'e1q2': True, 'e1q3': False}, 'conf': {'e1q2': 's', 'e1q4': None},
                                             'left': 0, 'done': True, 'recorded': True}),
                          f'{TRACK}-hist': j([rec(1), rec(2), rec(1, a={'e1q1': 'B'}), rec(2), rec(3), rec('s1'), rec(4)]),
                          'dp600-e1': j({'ans': {'x': 'A'}, 'flag': {}, 'conf': {}, 'left': 0, 'done': True, 'recorded': True}),
                          'dp600-hist': j([rec(1)])})
    R.reload()
    R.op(op='export')


def sc_stats(R, data, r):
    """readiness() over varied mastery maps, including none and a single topic."""
    R.reload()
    topics = list(next(t for t in data['catalog']['tracks'] if t['id'] == TRACK)['topicDomain'])
    ms = [{}, {topics[0]: [0, 1]}, {topics[0]: [3, 3]}]
    for _ in range(80):
        ms.append({t: [round(r.uniform(0, c), 1), c] for t in r.sample(topics, r.randint(1, len(topics))) for c in [r.randint(1, 40)]})
    R.op(op='readinessOf', tr=TRACK, ms=ms)


def sc_fresh(R, data, r):
    """No bf-schema and no progress: set straight to the current schema, no migration runs."""
    R.op(op='seed', keys={'bf-lang': '"en"', 'bf-theme': '"light"'})
    R.reload()
    R.op(op='progress')


def sc_scoring(R, data, r, cases):
    R.reload()
    R.op(op='score', cases=cases)


def scoring_cases(data, r):
    cases = []
    syn = [('s', 4, 'B', ['', 'B', 'C', '-', 'BB', 'b']), ('m2', 5, 'AC', ['', 'A', 'AC', 'CA', 'AB', 'ABC', 'AA', 'ACD', 'BD', 'ACE', 'AAC']),
           ('m3', 6, 'ADF', ['', 'ADF', 'AD', 'ADE', 'BCE', 'ABCDEF', 'FDA', 'AAA']),
           ('yn', 3, 'YNY', ['', 'YNY', 'Y', 'YN-', 'NNN', 'YNYY', '---', 'NYN']),
           ('order', 4, 'CADB', ['', 'CADB', 'ABCD', 'CA', 'CADBX', 'BDAC']),
           ('dd', 2, 'BA', ['', 'BA', 'B-', '-A', 'AB', 'BAA'])]
    for kind, nopt, ans, answers in syn:
        opts = [['x', 'y', 'z']] * nopt if kind == 'dd' else ['o'] * nopt
        for a in answers:
            cases.append({'q': {'kind': kind, 'opts': opts}, 'ans': ans, 'a': a})
    for n in range(1, 9):
        ex, key = exam(data, n)
        for q, k in zip(ex['qs'], key):
            for mode in ('right', 'wrong', 'partial') if r.random() < .5 or q['kind'] != 's' else ('mixed',):
                cases.append({'q': {'kind': q['kind'], 'opts': q['opts']}, 'ans': k['ans'], 'a': answer(q, k['ans'], mode, r)})
    return cases


def capture(browser, data):
    files, html = data_files(data), page_html()
    out = {}

    def run(name, fn, *a):
        R = Run(browser, files, html)
        fn(R, data, random.Random(name), *a)
        R.close()
        out[name] = {'name': name, 'doc': fn.__doc__ or '', 't0': T0, 'steps': R.steps}
        return R

    R = run('progress', sc_progress)
    backup = next(s['ret'] for s in R.steps if s['op']['op'] == 'export')
    run('import', sc_import, backup)
    run('schema1', sc_schema1)
    run('import-schema1', sc_import_schema1)
    run('schema1-rich', sc_schema1_rich)
    run('bank', sc_bank)
    run('no-bank-key', sc_no_bank_key)
    run('migration-error', sc_migration_error)
    run('fresh', sc_fresh)
    run('srs-boxes', sc_srs_boxes)
    run('schema2', sc_schema2)
    run('stats', sc_stats)
    cases = scoring_cases(data, random.Random('scoring'))
    R = run('scoring', sc_scoring, cases)
    got, score = R.steps[-1]['ret'], grade_score()
    for c, (s, _) in zip(cases, got):
        g = score(c['q']['kind'], c['ans'], c['a'])
        if abs(g - s) > 1e-12:
            sys.exit(f"golden_capture: app qScore {s} != tools/grade.py {g} for {c}")
    out['scoring']['grade'] = [score(c['q']['kind'], c['ans'], c['a']) for c in cases]
    return out


def dump(sc):
    """One line per top-level key and per step, so a fixture's line count follows its steps, not its values."""
    j = lambda v: json.dumps(v, ensure_ascii=False, separators=(',', ':'))
    row = lambda k, v: f'{j(k)}:[\n' + ',\n'.join(map(j, v)) + '\n]' if k == 'steps' else f'{j(k)}:{j(v)}'
    return '{\n' + ',\n'.join(row(k, v) for k, v in sc.items()) + '\n}\n'


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--check', action='store_true', help='fail if the app no longer gives the committed fixtures')
    ap.add_argument('--refresh-data', action='store_true', help='rebuild web/test/golden/data.json from site/data first')
    a = ap.parse_args()
    if a.refresh_data:
        refresh_data()
    data = json.load(open(os.path.join(GOLD, 'data.json')))
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        browser = p.chromium.launch()
        out = capture(browser, data)
        browser.close()
    bad = []
    for name, sc in out.items():
        path = os.path.join(GOLD, f'{name}.json')
        if a.check:
            if not os.path.exists(path) or open(path, encoding='utf-8').read() != dump(sc):
                bad.append(name)
        else:
            with open(path, 'w', encoding='utf-8') as f:
                f.write(dump(sc))
    if bad:
        sys.exit('golden_capture --check: site/index.html no longer gives the committed fixtures for: ' + ', '.join(bad))
    print(f"golden_capture: {len(out)} scenarios, {sum(len(s['steps']) for s in out.values())} steps"
          + (' match the committed fixtures' if a.check else f' written to {os.path.relpath(GOLD, ROOT)}/'))


if __name__ == '__main__':
    main()
