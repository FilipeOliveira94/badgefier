"""Grade an answer code copied from the site.

Usage: echo "DP700-E1 | time 52m | 1:A 2:C ..." | python3 tools/grade.py dp700
Requires a prior `python3 build.py`.
"""
import collections, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
track = sys.argv[1] if len(sys.argv) > 1 else sys.exit('usage: grade.py <track-id> < code.txt')
cat = json.load(open(os.path.join(ROOT, 'site', 'data', 'catalog.json')))
T = next(t for t in cat['tracks'] if t['id'] == track)
code = sys.stdin.read()
n = int(re.search(r'-E(\d+)', code).group(1))
D = os.path.join(ROOT, 'site', 'data', track)
ex = json.load(open(os.path.join(D, f'exam{n}.json')))
key = json.load(open(os.path.join(D, f'key{n}.json')))
got = dict(re.findall(r'(\d+):([A-Z\-]+)', code.split('|')[-1]))


def score(kind, ans, a):
    if kind in ('yn', 'order', 'dd'):
        return sum(x == y for x, y in zip(a.ljust(len(ans), '-'), ans)) / len(ans)
    if kind.startswith('m'):
        return max(0, len(set(a) & set(ans)) - len(set(a) - set(ans))) / len(ans)
    return float(a == ans)


rows = [(q, k, got.get(str(q['n']), '-')) for q, k in zip(ex['qs'], key)]
tot = sum(score(q['kind'], k['ans'], a) for q, k, a in rows)
print(f"{T['code']} exam {n}: {tot:.1f}/{len(rows)} = {tot / len(rows) * 100:.0f}%")
for label, f, names in [('DOMAIN', lambda k: str(k['d']), T['domains']), ('TOPIC', lambda k: k['t'], T['topics'])]:
    b = collections.defaultdict(lambda: [0, 0])
    for q, k, a in rows:
        b[f(k)][0] += score(q['kind'], k['ans'], a)
        b[f(k)][1] += 1
    print('\n' + label)
    for x, (s, c) in sorted(b.items(), key=lambda i: i[1][0] / i[1][1]):
        print(f'  {s / c * 100:4.0f}%  {s:.1f}/{c}  {names.get(x, x)}')
print('\nMISSED')
for q, k, a in rows:
    if score(q['kind'], k['ans'], a) < 1:
        print(f"Q{q['n']} [{k['t']}] you={a} correct={k['ans']}: {k['expl']}")
