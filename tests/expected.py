"""What the browser tests expect, worked out without the site's own scripts: scoring (as in tools/grade.py), the record
an exam leaves and the review cards of its misses. `core()` asks the core modules (web/src/lib/core/, held by the golden
tests) for what is not worth writing twice, such as a simulation's questions."""
import json, os, subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
load = lambda *p: json.load(open(os.path.join(ROOT, *p), encoding='utf-8'))
data = lambda f: load('site', 'data', f)
DUMP = "Object.fromEntries(Object.keys(localStorage).map(k => [k, JSON.parse(localStorage.getItem(k))]))"
r1 = lambda x: int(x * 10 + .5) / 10
pct = lambda s, c: int(s / c * 100 + .5)


def score(kind, ans, a):
    a = a or ''
    if kind in ('yn', 'order', 'dd'):
        return sum(x == y for x, y in zip(a.ljust(len(ans), '-'), ans)) / len(ans)
    if kind[0] == 'm':
        return max(0, len(set(a) & set(ans)) - len(set(a) - set(ans))) / len(ans)
    return float(a == ans)


def answered(q, a):
    a, n = a or '', len(q['opts'])
    return len(a) == {'yn': n, 'dd': n, 'order': n, 'm2': 2, 'm3': 3}.get(q['kind'], 1) and '-' not in a


def record(n, pairs, st, now, date, limit):
    """(history record, review cards of the misses) of an exam finished with state `st`; pairs: [(question, key)]."""
    rec = {'n': n, 'qt': st['qt'], 'date': date, 'count': len(pairs), 'secs': limit - st['left'], 'topics': {}, 'wrong': [], 'sw': {},
           'cal': {'s': [0, 0], 'u': [0, 0]}, 'qr': [], 'src': {}, 'a': st['ans'], 'cf': st['conf'], 'fl': {k: v for k, v in st['flag'].items() if v}}
    total, cards = 0, {}
    for q, k in pairs:
        i, s = q['id'], score(q['kind'], k['ans'], st['ans'].get(q['id']))
        total += s
        t = rec['topics'].setdefault(k['t'], [0, 0])
        t[0], t[1] = t[0] + s, t[1] + 1
        c = st['conf'].get(i)
        if c:
            rec['cal'][c][0] += 1
            rec['cal'][c][1] += s >= 1
        rec['qr'].append([i, q.get('rev', 1), k['t'], r1(s)])
        if q.get('src'):
            rec['src'][i] = q['src'][0]
        if s < 1:
            rec['wrong'].append(i)
            if c == 's':
                rec['sw'][k['t']] = rec['sw'].get(k['t'], 0) + 1
            cards[f"{q['src'][0] if q.get('src') else n}|{i}"] = {'box': 1, 'due': now, 'sw': c == 's'}
    return {**rec, 'score': r1(total)}, cards


def core(js, *args):
    """The JSON that `js` gives (an async function body) with `core`, `tr(id)`, `file(path)` and the core's exports in `C`."""
    src = """import { readFileSync } from 'node:fs'; import * as C from './web/src/lib/core/index.ts';
      const file = p => JSON.parse(readFileSync('site/data/' + p)), tracks = file('catalog.json').tracks, tr = id => tracks.find(t => t.id === id);
      const loader = { exam: async (t, n) => file(`${t}/exam${n}.json`), key: async (t, n) => file(`${t}/key${n}.json`), archive: async t => file(`${t}/archive.json`), docs: async () => file('docs.json') };
      const { storage: kv, now, args } = JSON.parse(readFileSync(0)), storage = new C.MemoryStorage();
      for (const k in kv || {}) storage.setItem(k, kv[k]);
      const core = C.createCore({ storage, tracks, loader, now: () => now });
      console.log(JSON.stringify(await (async () => {""" + js + "})()))"
    opts = args[-1] if args and isinstance(args[-1], dict) else {}
    r = subprocess.run(['node', '--input-type=module', '-e', src], cwd=ROOT, input=json.dumps({'now': 0, **opts, 'args': [a for a in args if a is not opts]}), capture_output=True, text=True)
    if r.returncode:
        raise RuntimeError(r.stderr[-1500:])
    return json.loads(r.stdout)


def diff(got, want, at=''):
    """Every place where two values differ, as text."""
    if isinstance(got, dict) and isinstance(want, dict):
        return [x for k in sorted(set(got) | set(want), key=str) for x in diff(got.get(k, '(none)'), want.get(k, '(none)'), f'{at}.{k}')]
    if isinstance(got, list) and isinstance(want, list) and len(got) == len(want):
        return [x for i, (y, z) in enumerate(zip(got, want)) for x in diff(y, z, f'{at}[{i}]')]
    if got == want or (isinstance(got, float) or isinstance(want, float)) and not isinstance(got, str) and not isinstance(want, str) and got is not None and want is not None and abs(got - want) < 1e-9:
        return []
    a, b = str(got), str(want)
    i = next((i for i, (x, y) in enumerate(zip(a, b)) if x != y), min(len(a), len(b)))
    return [f'{at[1:]}: {a[max(0, i - 60):i + 200]!r}, want {b[max(0, i - 60):i + 200]!r}']
