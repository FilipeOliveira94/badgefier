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
xa, xb = [1, 1, 1, 1, 1, 0, 0, 0, 0, 0] * 9, [1, 1, 1, 1, 0, 1, 0, 0, 0, 0] * 9
lo, hi = audit.kappa_interval(xa, xb)
check(0.35 < lo < 0.5 and 0.7 < hi < 0.85, f'90 questions at kappa .6 give a wide interval: {lo} {hi}')
check(audit.kappa_interval(xa, xb) == [lo, hi], 'the interval is reproducible')
check(audit.kappa_interval([1, 0] * 9, [1, 0] * 9) == [1.0, 1.0], 'perfect agreement has no spread')
check(audit.kappa_interval([0, 0], [0, 0]) is None, 'undefined kappa has no interval')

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

    # --exclude leaves a question out of every number
    write(a, [line(1, 1, 1, 3, ['low-context']), line(2, 2, 2, 3)])
    write(b, [line(1, 1, 1, 3, ['low-context']), line(2, 2, 2, 3, ['stale'])])
    r = audit.compare(a, b, {'e1q2'})
    check(r['questions'] == 1 and not r['disagreements'] and r['counts_b']['stale'] == 0, f'exclude: {r["questions"]}')
    try:
        audit.compare(a, b, {'e1q2', 'e1q99'})
        check(False, 'an excluded id that is in neither file must stop')
    except SystemExit as e:
        check('neither file: e1q99' in str(e), f'exclude unknown: {e}')

    # rubric version 3: the giveaway record is required, complete, and agrees with the flag
    opts = ['w', 'x', 'y', 'z']
    bank3 = {(1, 'e1q1'): ({'kind': 's', 'opts': opts}, {'ans': 'B'}),
             (1, 'e1q2'): ({'kind': 'yn', 'opts': opts[:3]}, {'ans': 'YNY'}),
             (1, 'e1q3'): ({'kind': 'order', 'opts': opts}, {'ans': 'CADB'}),
             (1, 'e1q4'): ({'kind': 'dd', 'opts': [['p', 'q'], ['r', 's']]}, {'ans': 'AB'}),
             (1, 'e1q5'): ({'kind': 'm2', 'opts': opts + ['v']}, {'ans': 'AC'})}
    F, S = 'falls: contradicts the stem', 'stays: needs a product fact'
    good = [{'A': F, 'C': F, 'D': S, 'cue': 'none'}, {'1': S, '2': S, '3': S, 'cue': 'none'}, {'cue': 'none'},
            {'1': F, '2': S, 'cue': 'none'}, {'B': F, 'D': S, 'E': F, 'cue': 'none'}]

    def errors(changes=None, flags=(), rubric=3, path=b):
        """Load five good lines with question 1's record replaced (or another's, by index)."""
        rows = [dict(line(i + 1, 2, 2, 2), rubric=3, test=dict(t)) for i, t in enumerate(good)]
        for i, t in (changes or {}).items():
            rows[i]['test'] = t
            rows[i]['flags'], rows[i]['note'] = list(flags), 'x'
        write(path, rows)
        try:
            audit.load_scores('x', bank3, path, rubric)
            return ''
        except SystemExit as e:
            return str(e)

    G = ['giveaway']
    check(errors() == '', f'good records pass: {errors()}')
    check('no giveaway record' in errors({0: None}), 'a missing record is an error')
    check('no line for D' in errors({0: {'A': F, 'C': F, 'cue': 'none'}}), 'a missing option line is an error')
    check('no line for cue' in errors({0: {'A': F, 'C': F, 'D': S}}), 'a missing cue is an error')
    check('a line for B' in errors({0: dict(good[0], B=S)}), 'a line for the key is an error')
    check('must be "falls' in errors({0: dict(good[0], D='maybe')}), 'a verdict other than falls or stays is an error')
    check('must be "falls' in errors({0: dict(good[0], D='stays:')}), 'a verdict with no reason is an error')
    check('cue must be' in errors({0: dict(good[0], cue='yes')}, G), 'a cue without its words is an error')
    allfall = {'A': F, 'C': F, 'D': F, 'cue': 'none'}
    check('says giveaway' in errors({0: allfall}), 'every option falls but no flag')
    check(errors({0: allfall}, G) == '', 'every option falls, flagged')
    check('says no giveaway' in errors({0: good[0]}, G), 'flagged though an option stays')
    cue = dict(good[0], cue='masked column = UNMASK')
    check(errors({0: cue}, G) == '' and 'says giveaway' in errors({0: cue}), 'a cue alone makes the flag')
    check('says giveaway' in errors({1: dict(good[1], **{'2': F})}), 'yes/no: one statement is enough')
    check('says giveaway' in errors({3: {'1': F, '2': F, 'cue': 'none'}}), 'dd: every blank falls')
    check(errors({2: {'cue': 'a = b'}}, G) == '' and 'says no giveaway' in errors({2: {'cue': 'none'}}, G), 'order: the cue alone')
    check('scored under rubric 3' in errors(rubric=2), 'a version 3 file is refused as version 2')

    # rubric version 4: at difficulty 1 the record also has a `trivial` line, and the flag follows it
    def errors4(t=None, flags=(), difficulty=1, rubric=4):
        write(b, [dict(line(1, difficulty, 2, 2, flags), rubric=rubric, test=dict(good[0], **({'trivial': t} if t else {})))])
        try:
            audit.load_scores('x', {(1, 'e1q1'): bank3[(1, 'e1q1')]}, b, rubric)
            return ''
        except SystemExit as e:
            return str(e)

    check(errors4('no: window functions') == '' and errors4('yes: basic SQL', ['trivial']) == '', 'trivial line and flag agree')
    check('no line for trivial' in errors4(), 'difficulty 1 needs the trivial line')
    check('only for difficulty 1' in errors4('no: x', difficulty=2) and errors4(difficulty=2) == '', 'difficulty 2 has no trivial line')
    check('must be "yes' in errors4('maybe') and 'must be "yes' in errors4('yes:', ['trivial']), 'a trivial line needs a verdict and a reason')
    check('says yes' in errors4('yes: basic SQL') and 'says no' in errors4('no: x', ['trivial']), 'the trivial line decides the flag')
    check(errors4(rubric=3) == '' and 'only for difficulty 1' in errors4('no: x', rubric=3), 'version 3 lines stay as they were')

    # rubric version 5: a giveaway has a level, as a record line and as a key that agree
    def errors5(t=None, level=None, give=True, rubric=5):
        rec = dict(allfall if give else good[0], **({'level': t} if t else {}))
        write(b, [dict(line(1, 2, 2, 2, G if give else ()), rubric=rubric, test=rec, **({'level': level} if level else {}))])
        try:
            audit.load_scores('x', {(1, 'e1q1'): bank3[(1, 'e1q1')]}, b, rubric)
            return ''
        except SystemExit as e:
            return str(e)

    check(errors5('rewrite: plain words', 'rewrite') == '' and errors5('minor: what a CDN is', 'minor') == '', 'level line and key agree')
    check('no line for level' in errors5(level='minor'), 'a giveaway needs the level line')
    check('must be "rewrite' in errors5('rewrite:', 'rewrite') and 'must be "rewrite' in errors5('major: x', 'major'), 'a level needs a known name and a reason')
    check('`level` says minor' in errors5('rewrite: x', 'minor') and '`level` says None' in errors5('rewrite: x'), 'the level line decides the key')
    check(errors5(give=False) == '' and 'only for a giveaway' in errors5('minor: x', give=False)
          and 'only for a giveaway' in errors5(level='minor', give=False), 'no giveaway, no level')
    for v in (4, 6):
        check(errors5(rubric=v) == '' and 'a line for level, which is only for a giveaway in rubric 5' in errors5('minor: x', rubric=v)
              and 'level is only for a giveaway in rubric 5' in errors5(level='minor', rubric=v), f'version {v} has no levels, as a line or as a key')

    # rubric version 6: no `trivial` either, neither as a flag nor as a line
    def errors6(rec=None, flags=(), difficulty=1, rubric=6, **keys):
        write(b, [dict(line(1, difficulty, 2, 2, flags), rubric=rubric, test=rec or good[0], **keys)])
        try:
            audit.load_scores('x', {(1, 'e1q1'): bank3[(1, 'e1q1')]}, b, rubric)
            return ''
        except SystemExit as e:
            return str(e)

    check(audit.RUBRIC == 6 and errors6() == '', f'difficulty 1 needs no trivial line: {errors6()}')
    check('trivial is no longer a flag from rubric 6 on' in errors6(flags=['trivial']), 'the trivial flag is refused')
    check('only for difficulty 1 in rubric 4 and 5' in errors6(dict(good[0], trivial='no: x')), 'the trivial line is refused')
    check('no line for trivial' in errors6(rubric=5) and errors6(dict(good[0], trivial='yes: x'), ['trivial'], rubric=5) == '', 'version 5 lines stay as they were')

    # compare: a dropped flag has a row while either file is older
    write(a, [dict(line(1, 1, 2, 2), rubric=6)])
    write(b, [dict(line(1, 1, 2, 2), rubric=6)])
    check('trivial' not in audit.compare_table(audit.compare(a, b)), 'two version 6 files: no trivial row')
    write(b, [dict(line(1, 1, 2, 2), rubric=5)])
    check('| trivial | 100% |' in audit.compare_table(audit.compare(a, b)), 'an older file: the trivial row stays')

    # compare: the levels are extra rows, only when both files grade every giveaway
    def lv(i, level=None):
        return dict(line(i, 2, 2, 2, G if level else ()), **({'level': level} if level else {}))
    write(a, [lv(1, 'rewrite'), lv(2, 'rewrite'), lv(3, 'minor'), lv(4)])
    write(b, [lv(1, 'rewrite'), lv(2, 'minor'), lv(3), lv(4)])
    r = audit.compare(a, b)
    v = r['flags']['giveaway: rewrite']
    check((v['a'], v['b'], v['both'], v['agree']) == (2, 1, 1, 0.75) and abs(v['kappa'] - 0.5) < 1e-9, f'rewrite row: {v}')
    check(r['counts_a']['giveaway: minor'] == 1 and '| giveaway: rewrite | 75% |' in audit.compare_table(r), 'level rows and counts')
    check([(x['id'], x.get('level')) for x in r['disagreements']] == [('e1q2', ['rewrite', 'minor']), ('e1q3', None)],
          f'level disagreements: {r["disagreements"]}')
    write(b, [line(1, 2, 2, 2, G), lv(2, 'minor'), lv(3), lv(4)])
    r = audit.compare(a, b)
    check('giveaway: rewrite' not in r['flags'] and 'level' not in audit.compare_table(r), 'an ungraded giveaway: no level rows')

    # report: the giveaways split by their record, the old table when there is none
    saved = audit.AUDITS, audit.track_meta, audit.bank, audit.similar
    q = {(e, i): (dict(q_, n=int(i[3:]), stem=f'stem {i[3:]}'), dict(k_, d=1)) for (e, i), (q_, k_) in bank3.items()}
    q[(1, 'e1q6')] = (dict(q[(1, 'e1q1')][0], n=6, stem='stem 6'), q[(1, 'e1q1')][1])
    audit.AUDITS, audit.similar, audit.bank = tmp, lambda t: [], lambda t: q
    audit.track_meta = lambda t: ({'domains': {'1': 'D'}}, {}, {})

    def giveaways(rows):
        write(os.path.join(tmp, 'x.scores.jsonl'), rows)
        audit.report('x')
        text = open(os.path.join(tmp, 'x.md')).read()
        check(('## Trivial questions' in text) == (rows[0].get('rubric', 2) < 6), 'the trivial section is for files before version 6')
        return text.split('## Giveaways')[1].split('\n## ')[0]
    def recorded(records, rubric=6):
        return [dict(line(i, 2, 2, 2, G if give else ()), rubric=rubric, test=t,
                     **({'level': t['level'].split(':')[0]} if 'level' in t else {})) for i, (give, t) in enumerate(records, 1)]
    C = 'a | b = b'  # in order: a cue alone, one statement, a cue (order), both blanks, both picks' wrong options, options and cue
    records = [(1, dict(good[0], cue=C)), (1, dict(good[1], **{'2': F})), (1, {'cue': C}), (1, {'1': F, '2': F, 'cue': 'none'}),
               (1, {'B': F, 'D': F, 'E': F, 'cue': 'none'}), (1, dict(allfall, cue=C))]
    out = giveaways(recorded(records))
    first, wait = out.split('### Only a cue (2)')
    check('### Every wrong option falls (4, 67% of the bank)' in first and '| Question | Replace | Stem | Note |' in first, f'first group: {first}')
    check([x for x in first.splitlines() if x.startswith('| E')] == [
        '| E1 #2 (e1q2) | statement 2 | stem 2 | x |', '| E1 #4 (e1q4) | blank 1, 2 | stem 4 | x |',
        '| E1 #5 (e1q5) | B, D, E | stem 5 | x |', '| E1 #6 (e1q6) | A, C, D | stem 6 | x |'], f'what to replace, per kind: {first}')
    check('| Question | Cue | Stem | Note |' in wait and [x for x in wait.splitlines() if x.startswith('| E')] == [
        '| E1 #1 (e1q1) | a \\| b = b | stem 1 | x |', '| E1 #3 (e1q3) | a \\| b = b | stem 3 | x |'], f'cue only: {wait}')
    out = giveaways(recorded([(1, dict(allfall, level='minor: x'))] + [(0, t) for t in good[1:] + good[:1]], 5))
    check('| E1 #1 (e1q1) | A, C, D | stem 1 | x |' in out and 'evel' not in out and '### Only a cue (0)' in out
          and out.count('| Question |') == 1, f'version 5 is split by the record too, and an empty group has no table: {out}')
    out = giveaways(recorded([(0, t) for t in good + good[:1]]))
    check('(0)' in out and '###' not in out, f'no giveaway, no groups: {out}')
    out = giveaways([line(1, 2, 2, 2, G)] + [line(i, 2, 2, 2) for i in range(2, 7)])
    check('###' not in out and '| Question | Stem | Note |' in out and '| E1 #1 (e1q1) | stem 1 | x |' in out, f'older report: {out}')
    audit.AUDITS, audit.track_meta, audit.bank, audit.similar = saved

    # agreement on single options: the shared record lines, without cue and trivial, drawn by question
    def rec(i, *verdicts):
        return dict(line(i, 2, 2, 2), test=dict(zip('ACD', [F if v else S for v in verdicts]), cue='none', trivial='no: x', level='minor: x'))
    write(a, [rec(1, 1, 1, 0), rec(2, 1, 0, 0), line(3, 2, 2, 2)])
    write(b, [rec(1, 1, 0, 0), rec(2, 1, 0, 0), rec(3, 1, 1, 1)])
    r = audit.compare(a, b)['options']
    # 5 of 6 agree; A 3 falls, B 2: pe = 1/2 * 1/3 + 1/2 * 2/3 = 1/2
    check(r['lines'] == 6 and r['a'] == 3 and r['b'] == 2 and abs(r['kappa'] - (5 / 6 - 0.5) / 0.5) < 1e-9, f'options: {r}')
    write(a, [line(1, 2, 2, 2)])
    check('options' not in audit.compare(a, b), 'no records, no agreement on options')

    write(b, [line(i + 1, 2, 2, 2) for i in range(5)])  # an older file: fine for report, not for check
    check(len(audit.load_scores('x', bank3, b)) == 5 and len(audit.load_scores('x', bank3, b, 2)) == 5, 'older files still load')
    try:
        audit.load_scores('x', bank3, b, 3)
        check(False, 'a file without its version must stop when version 3 is asked for')
    except SystemExit as e:
        check('rubric must be 3' in str(e), f'version missing: {e}')
    write(b, [dict(line(1, 2, 2, 2), rubric=3, test=good[0])] + [line(i + 1, 2, 2, 2) for i in range(1, 5)])
    try:
        audit.load_scores('x', bank3, b)
        check(False, 'mixed versions must stop')
    except SystemExit as e:
        check('mixes rubric versions: 2 or older, 3' in str(e), f'mixed: {e}')

if fails:
    sys.exit('FAIL\n' + '\n'.join(fails))
print('audit compare: all checks passed')
