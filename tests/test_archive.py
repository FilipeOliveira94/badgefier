"""Question archive: a rev bump keeps the replaced version reviewable, as it was shown.

When the build accepts a rev bump it copies the replaced version from git history (the newest commit whose exam
file matches the lock's hashes) into content/tracks/<id>/archive.json, and the lock row records it under "was".
--check needs no git history: every recorded version must have a matching copy, and the archive nothing else.
Retired questions (DROP) stay in their exam file, so the site archive renders them from there and their text
is frozen. Case-study text travels with each archived case question.

Usage: python3 tests/test_archive.py   (no browser needed; runs on a temp git repo holding a copy of dp700 exam 2)
"""
import json, os, shutil, subprocess, sys, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
sys.dont_write_bytecode = True  # exam files are rewritten quickly, often at the same size
import build  # noqa: E402

BANK = os.path.join(ROOT, 'content', 'tracks', 'dp700', 'exams')
DOMAINS = set(json.load(open(os.path.join(ROOT, 'content', 'source-domains.json'), encoding='utf-8'))['domains'])
N = 2
SRC = 'source="https://learn.microsoft.com/fabric/"'
# appended to exam 2: a single-answer, a dropdown and a case question (ids e2q<K+1>…, found after the first build)
EXTRA = f'''
QS += [
  Q("alm", "s", "Archive single?", ["alpha one", "beta two", "gamma three", "delta four"], "B", "Because B.", {SRC},
    why=["a", "b", "c", "d"]),
  Q("alm", "dd", "Archive code?\\n```python\\ndf.{{{{1}}}}().{{{{2}}}}()\\n```", [["select", "pick", "grab"], ["show", "print"]],
    "AA", "Because select.", {SRC}),
  Q("alm", "s", "Archive case?", ["north", "south", "east", "west"], "C", "Because east.", {SRC}, case=True,
    why=["n", "s", "e", "w"]),
]
'''
fails = []


def check(cond, msg):
    if not cond:
        fails.append(msg)


def sh(cwd, *args):
    subprocess.run(['git', '-c', 'user.email=t@example.com', '-c', 'user.name=t', *args], cwd=cwd, check=True,
                   capture_output=True)


def build_once(td, check_mode=False):
    """Build the track; return (errors, warnings, exit message, exam pub, exam key, site archive)."""
    build.LOCK_ERRORS.clear()
    build.LOCK_WARNINGS.clear()
    build.CHECK = check_mode
    out = ([], [], None, None, None, None)
    try:
        exams, _, _, site = build.build_track('t', td, DOMAINS)
        out = (list(build.LOCK_ERRORS), list(build.LOCK_WARNINGS), None, exams[0][1], exams[0][2], site)
    except SystemExit as e:
        out = (list(build.LOCK_ERRORS), list(build.LOCK_WARNINGS), str(e), None, None, None)
    build.CHECK = False
    return out


def base_repo(tmp):
    """A git repo holding a track with only exam N of dp700 plus EXTRA, built and committed."""
    repo = os.path.join(tmp, 'base')
    ed = os.path.join(repo, 'track', 'exams')
    os.makedirs(ed)
    for f in os.listdir(BANK):
        if f.endswith('.py') and not (f.startswith('e') and f[1:-3].isdigit() and f != f'e{N}.py'):
            shutil.copy(os.path.join(BANK, f), ed)
    with open(os.path.join(ed, f'e{N}.py'), 'a', encoding='utf-8') as f:
        f.write(EXTRA)
    err, warn, ex, pub, key, _ = build_once(os.path.join(repo, 'track'))
    check(not err and not ex, f'first build: {err} {ex}')
    sh(repo, 'init', '-q')
    sh(repo, 'add', '-A')
    sh(repo, 'commit', '-qm', 'base')
    return repo, pub, key


def clone(repo, tmp, name):
    dst = os.path.join(tmp, name)
    shutil.copytree(repo, dst)
    return os.path.join(dst, 'track')


def edit(td, code):
    with open(os.path.join(td, 'exams', f'e{N}.py'), 'a', encoding='utf-8') as f:
        f.write('\n' + code + '\n')


def lock(td):
    return {r['id']: r for r in json.load(open(os.path.join(td, 'questions.lock.json'), encoding='utf-8'))}


def archive(td):
    p = os.path.join(td, 'archive.json')
    return {f"{e['id']}@{e['rev']}": e for e in json.load(open(p, encoding='utf-8'))} if os.path.isfile(p) else None


with tempfile.TemporaryDirectory() as tmp:
    repo, pub0, key0 = base_repo(tmp)
    by_stem = {q['stem']: q['id'] for q in pub0['qs']}
    S, DD, CQ = (next(i for s, i in by_stem.items() if s.startswith(p)) for p in ('Archive single', 'Archive code', 'Archive case'))
    shown = {q['id']: (q, k) for q, k in zip(pub0['qs'], key0)}
    lock0 = lock(os.path.join(repo, 'track'))

    # 1. no change: --check passes, no archive file is written, the lock has no "was"
    td = clone(repo, tmp, 'noop')
    err, warn, ex, _, _, site = build_once(td, check_mode=True)
    check(not err and not ex, f'no change passes --check: {err} {ex}')
    check(archive(td) is None and site == {}, 'no change writes no archive')
    check(not any('was' in r for r in lock(td).values()), 'no change records no replaced versions')

    # 2. a rev bump of a single-answer question archives the old version in its old option order
    td = clone(repo, tmp, 'single')
    edit(td, f'QS[K_S]["stem"] = "Archive single, new?"\nQS[K_S]["opts"][1] = "beta 2"\nQS[K_S]["ans"] = "C"\nQS[K_S]["rev"] = 2'
         .replace('K_S', f'len(QS) - 3'))
    err, warn, ex, pub, key, site = build_once(td)
    check(not err and not ex, f'single bump builds: {err} {ex}')
    a = archive(td) or {}
    e = a.get(f'{S}@1')
    check(e and e['stem'] == 'Archive single?' and e['opts'][1] == 'beta two' and e['ans'] == 'B',
          f'the archive holds the old text and key as written: {e}')
    check(e and e['perm'] == lock0[S]['perm'] and e['pos'] == lock0[S]['pos'], 'the archive keeps the old layout')
    w = lock(td)[S].get('was')
    check(w and w[0]['rev'] == 1 and w[0]['stem'] == lock0[S]['stem'] and w[0]['perm'] == lock0[S]['perm'],
          f'the lock row records the replaced version: {w}')
    so = (site or {}).get(f'{S}@1')
    oq, ok = shown[S]
    check(so and so['q']['opts'] == oq['opts'] and so['q']['stem'] == oq['stem'] and so['k']['ans'] == ok['ans']
          and so['k']['why'] == ok['why'] and so['k']['expl'] == ok['expl'], f'the site archive shows it as it was shown: {so}')
    err, warn, ex, *_ = build_once(td, check_mode=True)
    check(not err and not ex, f'--check passes after the bump: {err}')
    # --check needs no git history
    nogit = os.path.join(tmp, 'single-nogit')
    shutil.copytree(os.path.dirname(td), nogit, ignore=shutil.ignore_patterns('.git'))
    err, warn, ex, *_ = build_once(os.path.join(nogit, 'track'), check_mode=True)
    check(not err and not ex, f'--check passes without git history: {err} {ex}')
    # a missing or edited copy fails --check
    ap = os.path.join(nogit, 'track', 'archive.json')
    good = open(ap, encoding='utf-8').read()
    os.remove(ap)
    err, *_ = build_once(os.path.join(nogit, 'track'), check_mode=True)
    check(any(f'{S}@1' in x and 'no copy' in x for x in err), f'--check fails when the archive entry is missing: {err}')
    open(ap, 'w', encoding='utf-8').write(good.replace('Archive single?', 'Archive single, edited?'))
    err, *_ = build_once(os.path.join(nogit, 'track'), check_mode=True)
    check(any(f'{S}@1' in x and 'differs' in x for x in err), f'--check fails when the archive entry was edited: {err}')
    open(ap, 'w', encoding='utf-8').write(good.replace('\n]', ',\n' + json.dumps(dict(e or {}, rev=7)) + '\n]'))
    err, *_ = build_once(os.path.join(nogit, 'track'), check_mode=True)
    check(any(f'{S}@7' in x and 'does not record' in x for x in err), f'--check fails on an entry the lock does not record: {err}')

    # 3. a bump without git history stops the build and leaves the lock alone
    nogit = os.path.join(tmp, 'nogit')
    shutil.copytree(repo, nogit, ignore=shutil.ignore_patterns('.git'))
    td = os.path.join(nogit, 'track')
    edit(td, 'QS[len(QS) - 3]["ans"] = "C"\nQS[len(QS) - 3]["rev"] = 2')
    err, *_ = build_once(td)
    check(any(S in x and 'not in git' in x for x in err), f'a bump with no git history fails clearly: {err}')
    check(lock(td) == lock0 and archive(td) is None, 'the refused build writes no lock and no archive')

    # 4. the edit committed before building: the build walks back to the commit that matches the lock
    td = clone(repo, tmp, 'committed')
    edit(td, 'QS[len(QS) - 3]["opts"][1] = "beta 2"\nQS[len(QS) - 3]["rev"] = 2')
    sh(os.path.dirname(td), 'commit', '-qam', 'edit')
    err, warn, ex, *_ = build_once(td)
    e = (archive(td) or {}).get(f'{S}@1')
    check(not err and e and e['opts'][1] == 'beta two', f'a committed edit still archives the old version: {err} {e}')

    # 5. dropdown: each blank keeps its own old option order
    td = clone(repo, tmp, 'dd')
    edit(td, 'QS[len(QS) - 2]["opts"][0][0] = "choose"\nQS[len(QS) - 2]["rev"] = 2')
    err, warn, ex, pub, key, site = build_once(td)
    so, (oq, ok) = (site or {}).get(f'{DD}@1'), shown[DD]
    check(not err and so and so['q']['opts'] == oq['opts'] and so['k']['ans'] == ok['ans'],
          f'the dd archive keeps each blank in its old order: {err} {so}')
    check(so and 'select' in so['q']['opts'][0], 'the dd archive holds the old choice text')

    # 6. case study: edited without a bump it warns; with a bump the archived copy keeps the old case text
    td = clone(repo, tmp, 'case')
    old_case = shown[CQ][0]['case'] and pub0['case']
    edit(td, 'CASE = CASE + "\\n\\nAn added paragraph."')
    err, warn, ex, *_ = build_once(td)
    check(not err and any('case study of exam 2' in x for x in warn), f'a case edit warns: {err} {warn}')
    edit(td, 'QS[len(QS) - 1]["rev"] = 2')
    err, warn, ex, pub, key, site = build_once(td)
    e, so = (archive(td) or {}).get(f'{CQ}@1'), (site or {}).get(f'{CQ}@1')
    check(not err and e and e['case'] == old_case and so and so['case'] == old_case and so['caseName'] == pub0['caseName'],
          f'the archived case question keeps the old case text: {err}')
    check(pub['case'] != old_case, 'the current exam shows the new case')

    # 7. DROP: the retired question renders from its exam file in its pinned layout, with no archive.json entry;
    #    its text is frozen
    td = clone(repo, tmp, 'drop')
    edit(td, 'DROP = DROP + [len(QS) - 3]')
    err, warn, ex, pub, key, site = build_once(td)
    so, (oq, ok) = (site or {}).get(f'{S}@1'), shown[S]
    check(not err and so and so.get('retired') and so['q']['opts'] == oq['opts'] and so['k']['ans'] == ok['ans'],
          f'the retired question is in the site archive as it was shown: {err} {so}')
    check(archive(td) is None and S not in [q['id'] for q in pub['qs']], 'retiring needs no archive.json entry')
    sh(os.path.dirname(td), 'commit', '-qam', 'drop')
    for name, code in [('stem', 'QS[len(QS) - 3]["stem"] = "Archive single, retired edit?"'),
                       ('option', 'QS[len(QS) - 3]["opts"][0] = "alpha 1"'),
                       ('rev', 'QS[len(QS) - 3]["rev"] = 2')]:
        before = open(os.path.join(td, 'exams', f'e{N}.py'), encoding='utf-8').read()
        edit(td, code)
        err, *_ = build_once(td)
        check(any(S in x and 'frozen' in x for x in err), f'editing a retired question ({name}) fails: {err}')
        open(os.path.join(td, 'exams', f'e{N}.py'), 'w', encoding='utf-8').write(before)

    # 8. a second bump keeps the first copy and adds the next
    td = clone(repo, tmp, 'twice')
    edit(td, 'QS[len(QS) - 3]["opts"][1] = "beta 2"\nQS[len(QS) - 3]["rev"] = 2')
    build_once(td)
    sh(os.path.dirname(td), 'add', '-A')
    sh(os.path.dirname(td), 'commit', '-qm', 'rev 2')
    edit(td, 'QS[len(QS) - 3]["opts"][1] = "beta 3"\nQS[len(QS) - 3]["rev"] = 3')
    err, *_ = build_once(td)
    a = archive(td) or {}
    check(not err and a.get(f'{S}@1', {}).get('opts', [0, 0])[1] == 'beta two' and a.get(f'{S}@2', {}).get('opts', [0, 0])[1] == 'beta 2'
          and [w['rev'] for w in lock(td)[S].get('was', [])] == [1, 2], f'two bumps keep both versions: {err} {list(a)}')

if fails:
    sys.exit('archive test failed:\n  ' + '\n  '.join(fails))
print('archive: ok')
