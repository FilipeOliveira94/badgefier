"""Pinned exam layout: retiring or appending a question never moves the options of the other questions.

The app saves answers as display letters under the question id, so every published question must keep
its position and option order across builds. questions.lock.json records that layout (kind, pos, perm).

Usage: python3 tests/test_layout_pin.py   (no browser needed; runs on a temp copy of the dp700 bank)
"""
import collections, importlib, json, os, shutil, sys, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
import build  # noqa: E402

BANK = os.path.join(ROOT, 'content', 'tracks', 'dp700', 'exams')
DOMAINS = set(json.load(open(os.path.join(ROOT, 'content', 'source-domains.json'), encoding='utf-8'))['domains'])
N = 2
NEW_Q = ('\nQS += [Q("alm", "s", "Appended question {i}?", ["one", "two", "three", "four"], "A", "Because.",'
         ' source="https://learn.microsoft.com/fabric/", why=["a", "b", "c", "d"])]\n')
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


def append(td, code):
    with open(os.path.join(td, 'exams', f'e{N}.py'), 'a', encoding='utf-8') as f:
        f.write(code)


def build_once(td, check_mode=False):
    """Build exam N against the track's lock; return (layout by id in display order, lock errors)."""
    build.LOCK_ERRORS.clear()
    build.CHECK = check_mode
    if hasattr(build, 'read_lock'):
        pub, key, _, rows = build.build_exam(os.path.join(td, 'exams'), N, DOMAINS, build.read_lock(td))
    else:  # main before pinning: lets this test show the bug there instead of crashing
        pub, key, _, rows = build.build_exam(os.path.join(td, 'exams'), N, DOMAINS)
    build.check_lock('t', td, rows)
    build.CHECK = False
    check([q['n'] for q in pub['qs']] == list(range(1, len(pub['qs']) + 1)), 'display numbers run 1..N without gaps')
    lay = collections.OrderedDict((q['id'], (q['kind'], q['opts'], k['ans'], k.get('why'))) for q, k in zip(pub['qs'], key))
    return lay, list(build.LOCK_ERRORS)


def lock(td):
    return json.load(open(os.path.join(td, 'questions.lock.json'), encoding='utf-8'))


def source_qs(td):
    """{id: (index in QS, question as written)}, ids numbered the way build.py numbers them."""
    ed = os.path.join(td, 'exams')
    sys.path.insert(0, ed)
    for m in ['common', 'src', 'fixes', 'formats', 'rationales', f'e{N}']:
        sys.modules.pop(m, None)
    qs = importlib.import_module(f'e{N}').QS
    sys.path.pop(0)
    out, j = {}, 0
    for i, q in enumerate(qs):
        if not q.get('id'):
            j += 1
        out[q.get('id') or f'e{N}q{j}'] = (i, q)
    return out


def letters(lay, ids):
    """Count of correct display letters among 4-option single-answer questions."""
    return collections.Counter(a for i, (k, o, a, _) in lay.items() if i in ids and k == 's' and len(o) == 4)


with tempfile.TemporaryDirectory() as tmp:
    td = new_track(tmp)
    base, err = build_once(td)
    check(not err, f'first build has no lock errors: {err}')
    rows = {r['id']: r for r in lock(td)}
    check(all({'kind', 'pos', 'perm'} <= set(r) for r in rows.values() if not r.get('retired')),
          'the first build pins kind, pos and perm for every live question')

    # 1. the build with pins reproduces the layout it pinned (the first build is today's layout)
    again, err = build_once(td)
    check(again == base and not err, 'rebuilding with the pinned lock changes nothing')

    # 2. a lock without layout (the format before pinning) gives the same layout and fails --check
    stripped = [{k: v for k, v in r.items() if k not in ('kind', 'pos', 'perm')} for r in lock(td)]
    full = open(os.path.join(td, 'questions.lock.json'), encoding='utf-8').read()
    json.dump(stripped, open(os.path.join(td, 'questions.lock.json'), 'w', encoding='utf-8'))
    legacy, err = build_once(td, check_mode=True)
    check(legacy == base, 'a lock without layout lays the exam out as before')
    check(any('out of date' in e for e in err), f'--check fails on a lock without layout: {err}')
    open(os.path.join(td, 'questions.lock.json'), 'w', encoding='utf-8').write(full)

    # 3. retire one question with DROP and append one: every other question keeps its order and letters
    live = list(base)
    append(td, NEW_Q.format(i=1) + 'DROP = list(DROP) + [7]\n')
    after, err = build_once(td)
    check(not err, f'DROP + append builds without lock errors: {err}')
    gone = [i for i in base if i not in after]
    added = [i for i in after if i not in base]
    check(len(gone) == 1 and len(added) == 1, f'one question retired and one added (gone {gone}, added {added})')
    kept = [i for i in live if i in after]
    check(kept == [i for i in after if i in base], 'surviving questions keep their relative order')
    moved = [i for i in kept if after[i] != base[i]]
    check(not moved, f'surviving questions keep their options, answer letters and rationales ({len(moved)} moved)')
    check(list(after)[-1] == added[0], 'the appended question comes last')
    check(any(r['id'] == gone[0] and r.get('retired') for r in lock(td)), 'the dropped question stays in the lock as retired')

    # 4. appended single-answer questions spread their correct letters over the least-used positions
    before = letters(after, set(after))
    append(td, ''.join(NEW_Q.format(i=i) for i in range(2, 10)))
    spread, err = build_once(td)
    check(not err, f'appending more questions builds without lock errors: {err}')
    check(all(spread[i] == after[i] for i in after), 'earlier questions stay put when more are appended')
    now = letters(spread, set(spread))
    check(max(now.values()) - min(now.values()) <= max(max(before.values()) - min(before.values()), 1),
          f'correct letters stay spread: before {dict(before)}, after {dict(now)}')

    # 5. a pinned question whose option count changes needs a rev bump, then is laid out fresh in place
    written = source_qs(td)
    # an original question (not one appended above) with 4 options and its own rationales
    qid = next(i for i, (k, o, *_) in spread.items() if i in base and k == 's' and len(o) == 4 and written[i][1].get('why'))
    pos, idx = list(spread).index(qid), written[qid][0]
    grow = f'QS[{idx}]["opts"] = QS[{idx}]["opts"] + ["Extra option"]\nQS[{idx}]["why"] = QS[{idx}]["why"] + ["Extra."]\n'
    exam_py = os.path.join(td, 'exams', f'e{N}.py')
    saved = open(exam_py, encoding='utf-8').read()
    append(td, grow)
    _, err = build_once(td)
    check(any(qid in e and 'bump rev' in e for e in err), f'changing the option count without a rev bump is refused: {err}')
    append(td, f'QS[{idx}]["rev"] += 1\n')
    bumped, err = build_once(td)
    check(not err, f'with a rev bump the build accepts the new option count: {err}')
    check(list(bumped).index(qid) == pos and len(bumped[qid][1]) == 5, 'the reshaped question keeps its position with five options')
    check(all(bumped[i] == spread[i] for i in spread if i != qid), 'reshaping one question moves no other question')
    open(exam_py, 'w', encoding='utf-8').write(saved)

if fails:
    sys.exit('layout pin test failed:\n  ' + '\n  '.join(fails))
print('layout pin: ok')
