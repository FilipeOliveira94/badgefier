"""Rev guard: a change in what a question means needs a rev bump or an explicit wording-only acknowledgement.

questions.lock.json keeps a short hash of each question's stem and of every option as written. With the same rev:
- changed keyed text (a correct option, any Yes/No statement or order item, the correct choice of a dd blank)
  fails the build, unless the id is listed in the exam file's WORDING = [...] (wording only, e.g. a typo);
- changed stem or distractor text only warns;
- a WORDING entry is used once: when its change is already in the lock, --check fails until it is removed.

Usage: python3 tests/test_rev_guard.py   (no browser needed; runs on a temp copy of the dp700 bank)
"""
import importlib, json, os, shutil, sys, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
# The exam file is rewritten many times a second, often at the same size: a cached .pyc would hide the edit.
sys.dont_write_bytecode = True
import build  # noqa: E402

BANK = os.path.join(ROOT, 'content', 'tracks', 'dp700', 'exams')
DOMAINS = set(json.load(open(os.path.join(ROOT, 'content', 'source-domains.json'), encoding='utf-8'))['domains'])
N = 2
SRC = 'source="https://learn.microsoft.com/fabric/"'
# One question of each kind, appended to exam N; K is the index of the first one in QS.
KINDS = f'''
K = len(QS)
QS += [
  Q("alm", "s", "Guard single?", ["alpha one", "beta two", "gamma three", "delta four"], "B", "Because.", {SRC},
    why=["a", "b", "c", "d"]),
  Q("alm", "m2", "Guard pick two?", ["one", "two", "three", "four", "five"], "AC", "Because.", {SRC},
    why=["a", "b", "c", "d", "e"]),
  Q("alm", "yn", "Guard statements?", ["first statement", "second statement", "third statement"], "YNY", "Because.", {SRC},
    why=["a", "b", "c"]),
  Q("alm", "order", "Guard order?", ["step one", "step two", "step three", "step four"], None, "Because.", {SRC}),
  Q("alm", "dd", "Guard code?\\n```python\\ndf.{{{{1}}}}().{{{{2}}}}()\\n```", [["select", "pick", "grab"], ["show", "print"]],
    "AA", "Because.", {SRC}),
]
'''
# name: (offset from K, code that edits QS[i], keyed?)
EDITS = {
    's keyed': (0, 'QS[i]["opts"][1] = "beta 2"', True),
    'm2 keyed': (1, 'QS[i]["opts"][2] = "three!"', True),
    'yn statement': (2, 'QS[i]["opts"][1] = "second statement, reworded"', True),
    'order item': (3, 'QS[i]["opts"][3] = "step four, reworded"', True),
    'dd correct choice': (4, 'QS[i]["opts"][1][0] = "display"', True),
    's distractor': (0, 'QS[i]["opts"][0] = "alpha 1"', False),
    'm2 distractor': (1, 'QS[i]["opts"][1] = "two!"', False),
    'dd distractor': (4, 'QS[i]["opts"][0][2] = "take"', False),
    's stem': (0, 'QS[i]["stem"] = "Guard single, reworded?"', False),
}
fails = []


def check(cond, msg):
    if not cond:
        fails.append(msg)


def new_track(tmp):
    """A track folder holding only exam N of dp700 (plus its shared modules) and no lock yet."""
    td = os.path.join(tmp, 'track')
    ed = os.path.join(td, 'exams')
    os.makedirs(ed)
    for f in os.listdir(BANK):
        if f.endswith('.py') and not (f.startswith('e') and f[1:-3].isdigit() and f != f'e{N}.py'):
            shutil.copy(os.path.join(BANK, f), ed)
    return td


def build_once(td, check_mode=False):
    """Build exam N against the track's lock; return (lock errors, lock warnings, SystemExit message or None)."""
    build.LOCK_ERRORS.clear()
    getattr(build, 'LOCK_WARNINGS', []).clear()
    build.CHECK = check_mode
    try:
        _, _, _, rows = build.build_exam(os.path.join(td, 'exams'), N, DOMAINS, build.read_lock(td))
        build.check_lock('t', td, rows)
        exit_msg = None
    except SystemExit as e:
        exit_msg = str(e)
    build.CHECK = False
    return list(build.LOCK_ERRORS), list(getattr(build, 'LOCK_WARNINGS', [])), exit_msg


def ids(td):
    """Ids of QS in order, numbered the way build.py numbers them."""
    ed = os.path.join(td, 'exams')
    sys.path.insert(0, ed)
    for m in ['common', 'src', 'fixes', 'formats', 'rationales', f'e{N}']:
        sys.modules.pop(m, None)
    mod = importlib.import_module(f'e{N}')
    sys.path.pop(0)
    out, j = [], 0
    for q in mod.QS:
        if not q.get('id'):
            j += 1
        out.append(q.get('id') or f'e{N}q{j}')
    return out, mod.K


with tempfile.TemporaryDirectory() as tmp:
    td = new_track(tmp)
    exam_py = os.path.join(td, 'exams', f'e{N}.py')
    lock_path = os.path.join(td, 'questions.lock.json')
    with open(exam_py, 'a', encoding='utf-8') as f:
        f.write(KINDS)
    err, warn, ex = build_once(td)
    check(not err and not ex, f'first build has no lock errors: {err} {ex}')
    qids, K = ids(td)
    base_py = open(exam_py, encoding='utf-8').read()
    base_lock = open(lock_path, encoding='utf-8').read()
    rows = {r['id']: r for r in json.loads(base_lock)}

    # 1. the lock keeps a hash per option as written (one list per blank for dd), live and retired rows alike
    check(all('stem' in r and 'opts' in r for r in rows.values()), 'every lock row has stem and opts hashes')
    dd = rows[qids[K + 4]]
    check(isinstance(dd.get('opts'), list) and [len(c) for c in dd['opts']] == [3, 2],
          f'a dd row has one hash list per blank: {dd.get("opts")}')
    check(len(rows[qids[K]].get('opts', [])) == 4, 'a single-answer row has one hash per option')
    again, warn, ex = build_once(td, check_mode=True)
    check(not again and not warn and not ex, f'rebuilding with no change passes --check quietly: {again} {warn} {ex}')

    def restore():
        open(exam_py, 'w', encoding='utf-8').write(base_py)
        open(lock_path, 'w', encoding='utf-8').write(base_lock)

    def edit(off, code, extra=''):
        open(exam_py, 'w', encoding='utf-8').write(base_py + f'i = K + {off}\n{code}\n{extra}')

    for name, (off, code, keyed) in EDITS.items():
        qid = qids[K + off]
        # 2. the edit without a rev bump: keyed text fails with both fixes named; stem or distractor text warns
        restore()
        edit(off, code)
        err, warn, ex = build_once(td)
        if keyed:
            check(any(qid in e and 'bump rev' in e and 'WORDING' in e for e in err),
                  f'{name}: changed without a rev bump fails with the id and both fixes: {err}')
            check(open(lock_path, encoding='utf-8').read() == base_lock, f'{name}: the refused build leaves the lock as it was')
            _, _, ex2 = build_once(td, check_mode=True)
            check(any(qid in e and 'bump rev' in e for e in build.LOCK_ERRORS), f'{name}: --check refuses it too')
        else:
            check(not err and not ex, f'{name}: changed without a rev bump never fails: {err} {ex}')
            check(any(qid in w for w in warn), f'{name}: changed without a rev bump warns with the id: {warn}')
            check(open(lock_path, encoding='utf-8').read() != base_lock, f'{name}: the lock records the new hash')

        # 3. the same edit with a rev bump passes without a warning
        restore()
        edit(off, code, 'QS[i]["rev"] += 1\n')
        err, warn, ex = build_once(td)
        check(not err and not ex and not any(qid in w for w in warn), f'{name}: with a rev bump it passes quietly: {err} {warn} {ex}')

        # 4. the same edit listed in WORDING passes; once in the lock, the entry must go
        restore()
        edit(off, code, f'WORDING = ["{qid}"]\n')
        err, _, ex = build_once(td)
        check(not err and not ex, f'{name}: listed in WORDING it passes: {err} {ex}')
        check(json.loads(open(lock_path, encoding='utf-8').read()) != json.loads(base_lock), f'{name}: WORDING records the new hash')
        err, _, ex = build_once(td, check_mode=True)
        check(any(qid in e and 'WORDING' in e for e in err), f'{name}: a spent WORDING entry fails --check: {err}')
        edit(off, code)
        err, warn, ex = build_once(td, check_mode=True)
        check(not err and not ex and not warn, f'{name}: with the entry removed --check passes: {err} {warn} {ex}')

    # 5. a WORDING id that is not a question of this exam stops the build
    restore()
    edit(0, 'pass', 'WORDING = ["e2q999"]\n')
    _, _, ex = build_once(td)
    check(ex and 'e2q999' in ex and 'WORDING' in ex, f'an unknown WORDING id stops the build: {ex}')

    # 6. a lock without option hashes (the format before the guard) fails --check; a build adds only that field
    restore()
    stripped = [{k: v for k, v in r.items() if k != 'opts'} for r in json.loads(base_lock)]
    json.dump(stripped, open(lock_path, 'w', encoding='utf-8'))
    err, _, _ = build_once(td, check_mode=True)
    check(any('out of date' in e for e in err), f'--check fails on a lock without option hashes: {err}')
    err, warn, ex = build_once(td)
    check(not err and not warn and not ex, f'the build adds option hashes without errors or warnings: {err} {warn} {ex}')
    check(open(lock_path, encoding='utf-8').read() == base_lock, 'the build restores the lock with option hashes and nothing else')

if fails:
    sys.exit('rev guard test failed:\n  ' + '\n  '.join(fails))
print('rev guard: ok')
