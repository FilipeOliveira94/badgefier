"""tools/audit.py compare: agreement shares, Cohen's kappa, counts and disagreements on two small files;
and the validation that `check` and `report` share, on a file outside docs/audits/.

Usage: python3 tests/test_audit_compare.py   (no build or browser needed)
"""
import json, os, subprocess, sys, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
import audit  # noqa: E402

fails = []


def check(cond, msg):
    if not cond:
        fails.append(msg)


def line(i, d, c, s, flags=()):
    return {'exam': 1, 'id': f'e1q{i}', 'n': i, 'difficulty': d, 'context': c, 'significance': s,
            'flags': list(flags), 'note': 'x' if flags else ''}


def write(path, rows):
    with open(path, 'w') as f:
        f.writelines(json.dumps(r) + '\n' for r in rows)


# kappa = (po - pe) / (1 - pe); with each rater flagging half the questions pe is .5
check(abs(audit.kappa([1, 1, 1, 1, 1, 0, 0, 0, 0, 0], [1, 1, 1, 1, 0, 1, 0, 0, 0, 0]) - 0.6) < 1e-9,
      'agree on 8 of 10 with balanced marginals: kappa .6')
check(abs(audit.kappa([1, 1, 1, 0, 0, 0, 1, 0, 1, 0], [1, 1, 0, 0, 0, 1, 1, 0, 0, 1]) - 0.2) < 1e-9,
      'agree on 6 of 10 with balanced marginals: kappa .2')
check(audit.kappa([0, 0, 0], [0, 0, 0]) is None, 'kappa is undefined when neither rater ever flags')
check(audit.kappa([1, 0], [1, 0]) == 1.0, 'perfect agreement is kappa 1')
check(audit.kappa([], []) is None, 'no questions, no kappa')

with tempfile.TemporaryDirectory() as tmp:
    a, b = os.path.join(tmp, 'a.jsonl'), os.path.join(tmp, 'b.jsonl')
    write(a, [line(1, 1, 1, 3, ['low-context']), line(2, 2, 2, 3), line(3, 3, 3, 2, ['giveaway']),
              line(4, 1, 2, 1, ['trivial']), line(9, 2, 2, 2)])          # e1q9 only in A (retired since)
    write(b, [line(1, 1, 1, 3, ['low-context']), line(2, 2, 3, 3, ['duplicate']), line(3, 1, 3, 2, ['giveaway']),
              line(4, 2, 2, 1), line(5, 2, 2, 2)])                        # e1q5 only in B (new)
    r = audit.compare(a, b)
    check(r['questions'] == 4 and r['only_a'] == 1 and r['only_b'] == 1, f'common/only counts: {r["questions"]} {r["only_a"]} {r["only_b"]}')
    anyf = r['flags']['any flag']
    # A flags q1 q3 q4; B flags q1 q2 q3 -> agree on q1 q3 only
    check(anyf['agree'] == 0.5 and anyf['a'] == 3 and anyf['b'] == 3 and anyf['both'] == 2, f'any flag: {anyf}')
    check(abs(anyf['kappa'] - (0.5 - 0.625) / 0.375) < 1e-9, f'any flag kappa: {anyf["kappa"]}')
    nolc = r['flags']['any flag but low-context']
    check(nolc['a'] == 2 and nolc['b'] == 2 and nolc['both'] == 1, f'any flag but low-context: {nolc}')
    check(r['flags']['low-context']['kappa'] == 1.0, 'low-context agrees fully')
    check(r['flags']['off-outline']['kappa'] is None, 'off-outline never raised: kappa n/a')
    d = r['scales']['difficulty']
    check(d['equal'] == 0.5 and d['within1'] == 0.75, f'difficulty: {d}')
    check(d['mean_a'] == 1.75 and d['mean_b'] == 1.5, f'difficulty means: {d}')
    check(r['scales']['context']['equal'] == 0.75 and r['scales']['context']['within1'] == 1.0, 'context shares')
    check(r['counts_a']['any flag'] == 3 and r['counts_b']['any flag'] == 3, 'whole-file counts')
    check(r['counts_a']['trivial'] == 1 and r['counts_b']['duplicate'] == 1, 'whole-file per-flag counts')
    ids = [(x['id'], x['flags_a'], x['flags_b'], x['difficulty']) for x in r['disagreements']]
    check(ids == [('e1q2', [], ['duplicate'], [2, 2]), ('e1q3', [], [], [3, 1]), ('e1q4', ['trivial'], [], [1, 2])],
          f'disagreements: {ids}')

    # the command line: table to stdout, the two optional output files
    dis, js = os.path.join(tmp, 'd.jsonl'), os.path.join(tmp, 'r.json')
    p = subprocess.run([sys.executable, os.path.join(ROOT, 'tools', 'audit.py'), 'compare', a, b,
                        '--disagreements', dis, '--json', js], capture_output=True, text=True)
    check(p.returncode == 0, f'compare exits 0: {p.stderr}')
    check('| any flag | 50% |' in p.stdout and 'Disagreements (any flag differs, or difficulty by 2 or more): 3' in p.stdout,
          'table printed')
    check(len(open(dis).read().splitlines()) == 3, 'disagreements file has 3 lines')
    check(json.load(open(js))['questions'] == 4, 'json file written')
    p = subprocess.run([sys.executable, os.path.join(ROOT, 'tools', 'audit.py'), 'compare', a, b, '--bogus', 'x'],
                       capture_output=True, text=True)
    check(p.returncode != 0, 'unknown option refused')

    # a question scored twice, or a line that is not JSON, stops the comparison
    write(b, [line(1, 1, 1, 3, ['low-context']), line(1, 1, 1, 3, ['low-context'])])
    p = subprocess.run([sys.executable, os.path.join(ROOT, 'tools', 'audit.py'), 'compare', a, b], capture_output=True, text=True)
    check(p.returncode != 0 and 'scored twice' in p.stderr, 'repeat refused')
    with open(b, 'w') as f:
        f.write('{not json\n')
    p = subprocess.run([sys.executable, os.path.join(ROOT, 'tools', 'audit.py'), 'compare', a, b], capture_output=True, text=True)
    check(p.returncode != 0 and 'not JSON' in p.stderr, 'bad JSON refused')
    write(b, [{k: v for k, v in line(1, 1, 1, 3, ['low-context']).items() if k != 'context'}])
    p = subprocess.run([sys.executable, os.path.join(ROOT, 'tools', 'audit.py'), 'compare', a, b], capture_output=True, text=True)
    check(p.returncode != 0 and 'no whole number for context' in p.stderr, 'missing scale refused')

    # load_scores with a path, as `check` calls it: a valid file, then a missing question and a broken flag rule
    bank = {(1, 'e1q1'): None, (1, 'e1q2'): None}
    write(b, [line(1, 1, 1, 3, ['low-context']), line(2, 2, 2, 3)])
    check(set(audit.load_scores('x', bank, b)) == set(bank), 'a valid file at any path loads')
    write(b, [line(1, 1, 2, 3, ['low-context'])])
    try:
        audit.load_scores('x', bank, b)
        check(False, 'an invalid file must stop')
    except SystemExit as e:
        check('missing score for exam 1 id e1q2' in str(e) and 'low-context must be set exactly' in str(e), f'errors: {e}')

if fails:
    sys.exit('FAIL\n' + '\n'.join(fails))
print('audit compare: all checks passed')
