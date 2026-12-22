"""Question-bank audit helpers (run after build.py). The method is in docs/question-rubric.md.

  python3 tools/audit.py dump <track> <out-dir>
      Writes one plain-text file per exam (every question with its key, rationales and source)
      plus similar.txt (the near-duplicate pairs from check_questions.py --similar), for a
      reviewer (a person or an agent) to score against the rubric.

  python3 tools/audit.py report <track>
      Reads docs/audits/<track>.scores.jsonl (one line per question, format in the rubric) and
      writes docs/audits/<track>.md. Fails when a question is missing, unknown or badly scored.
      When the lines hold giveaway records, the giveaways are split by them: first those where every
      wrong option falls, with what to replace, then those flagged only for a cue.

  python3 tools/audit.py check <track> <scores.jsonl> [--exams 2,7] [--rubric 2]
      Validates a scores file kept anywhere (a scorer's scratch copy) as report does, writes nothing.
      Every line must carry the current rubric version and its giveaway record; --rubric 2 to 5
      checks a file scored under an older version. --exams limits the bank to those exams.

  python3 tools/audit.py compare <a.jsonl> <b.jsonl> [--disagreements <out.jsonl>] [--json <out.json>]
                                 [--exclude <id,id,...>]
      Agreement between two scores files of one track, on the questions both scored: per flag the
      share agreeing, Cohen's kappa with a 95% bootstrap interval and the count in each file; per
      scale the share equal and the share within one point. When both files hold giveaway records,
      also the agreement on `falls` and `stays` per wrong option (interval over questions). When both files give
      their giveaways a level (rubric 5), each level is compared like a flag. Also the flag counts of each whole file, for before/after tables. --exclude leaves those question ids out of every number.
      --disagreements writes one line per question where the files differ on any flag, on
      the giveaway level or on difficulty by 2 or more. Needs no build: it reads only the two files.
"""
import collections, importlib.util, json, os, random, re, subprocess, sys, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, 'site', 'data')
AUDITS = os.path.join(ROOT, 'docs', 'audits')
L = 'ABCDEFGH'
FLAGS = ('suspect-key', 'ambiguous', 'low-context', 'trivial', 'off-outline', 'stale', 'giveaway', 'duplicate')
SCALES = {'difficulty': (1, 4), 'context': (1, 3), 'significance': (1, 3)}
DROPPED = {'trivial': 6}  # flag -> the rubric version that removed it; older files keep it
LEVELS = ('rewrite', 'minor')  # of a giveaway, in rubric version 5 only
THRESHOLD = 0.6
RUBRIC = 6  # current version of docs/question-rubric.md; from 3 on, a line records its giveaway test, in 4 and 5 also `trivial`, in 5 also `level`
BOOTSTRAP = 2000
# tracks whose scores were corrected after a second, independent pass -> the write-up, relative to docs/audits/
ADJUDICATED = {'dp700': 'poc-2026-12.md', 'dea-c01': 'poc-2026-12.md'}


def exams(track):
    n = 1
    while os.path.exists(os.path.join(DATA, track, f'exam{n}.json')):
        yield n, json.load(open(os.path.join(DATA, track, f'exam{n}.json'))), json.load(open(os.path.join(DATA, track, f'key{n}.json')))
        n += 1


def track_meta(track):
    tj = json.load(open(os.path.join(ROOT, 'content', 'tracks', track, 'track.json')))
    spec = importlib.util.spec_from_file_location('common', os.path.join(ROOT, 'content', 'tracks', track, 'exams', 'common.py'))
    common = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(common)
    cat = json.load(open(os.path.join(ROOT, 'content', 'catalog.json')))
    entry = next((t for t in cat['tracks'] if t['id'] == track), {})
    return tj, common.TOPICS, entry


def similar(track):
    with tempfile.TemporaryDirectory() as tmp:
        path = os.path.join(tmp, 'pairs.json')
        subprocess.run([sys.executable, os.path.join(ROOT, 'tools', 'check_questions.py'), '--similar',
                        '--threshold', str(THRESHOLD), '--json', path, track], capture_output=True, check=True)
        return json.load(open(path))[track]


def answer_text(q, k):
    if q['kind'] == 'yn':
        return ' '.join(f'{i + 1}={"Yes" if c == "Y" else "No"}' for i, c in enumerate(k['ans']))
    if q['kind'] == 'order':
        return 'order ' + ' > '.join(k['ans'])
    if q['kind'] == 'dd':
        return ' '.join(f'{{{{{i + 1}}}}}={c}' for i, c in enumerate(k['ans']))
    return k['ans']


def dump(track, out):
    os.makedirs(out, exist_ok=True)
    tj, topics, entry = track_meta(track)
    for n, ex, key in exams(track):
        lines = [f'# {track} exam {n}: {ex["title"]}', f'Outline: {tj.get("guideUrl") or entry.get("outline", "")}',
                 'Domains: ' + '; '.join(f'{d} {name}' for d, name in tj['domains'].items()), '']
        if ex.get('case'):
            lines += [f'## Case study: {ex.get("caseName", "")}', ex['case'], '']
        for q, k in zip(ex['qs'], key):
            lines.append(f'## exam {n} #{q["n"]}  id={q["id"]}  kind={q["kind"]}  topic={k["t"]} ({topics.get(k["t"], "?")})'
                         f'  domain={k["d"]}{"  case=yes" if q.get("case") else ""}')
            lines.append(q['stem'])
            for i, o in enumerate(q['opts']):
                if isinstance(o, list):
                    lines.append(f'  blank {{{{{i + 1}}}}}: ' + ' | '.join(f'{L[j]}. {c}' for j, c in enumerate(o)))
                else:
                    tag = f'{i + 1}.' if q['kind'] == 'yn' else f'{L[i]}.'
                    lines.append(f'  {tag} {o}' + (f'   -- why: {k["why"][i]}' if k.get('why') and i < len(k['why']) else ''))
            lines += [f'ANSWER: {answer_text(q, k)}', f'EXPLANATION: {k.get("expl", "")}', f'SOURCE: {k.get("src", "")}', '']
        with open(os.path.join(out, f'exam{n}.txt'), 'w') as f:
            f.write('\n'.join(lines))
    with open(os.path.join(out, 'similar.txt'), 'w') as f:
        for p in similar(track):
            f.write(f"exam {p['a'][1:].split('q')[0]} #{p['a'].split('q')[1]} (id={p['ida']}) ~ "
                    f"exam {p['b'][1:].split('q')[0]} #{p['b'].split('q')[1]} (id={p['idb']})  stem {p['stem']:.2f} opts {p['opts']:.2f}\n")
    print(f'wrote {out}')


def test_lines(q, k):
    """The lines the giveaway record of a question must have, besides `cue` (rubric section 4)."""
    if q['kind'] in ('yn', 'dd'):  # one per statement, one per blank
        return [str(i + 1) for i in range(len(q['opts']))]
    if q['kind'] == 'order':
        return []
    return [L[i] for i in range(len(q['opts'])) if L[i] not in k['ans']]


def test_errors(q, k, s):
    """What is missing or inconsistent in a line's giveaway record, as a list of messages."""
    t = s.get('test')
    if not isinstance(t, dict):
        return ['no giveaway record (`test`)']
    want, extra = test_lines(q, k), ['cue']
    if 4 <= s['rubric'] < DROPPED['trivial'] and s.get('difficulty') == 1:
        extra.append('trivial')
    if s['rubric'] == 5 and 'giveaway' in s.get('flags', []):
        extra.append('level')
    only = {'trivial': 'difficulty 1 in rubric 4 and 5', 'level': 'a giveaway in rubric 5'}
    out = [f'test has no line for {x}' for x in want + extra if x not in t]
    out += [f'test has a line for {x}, which is not a wrong option, statement or blank' if x not in only else
            f'test has a line for {x}, which is only for {only[x]}' for x in t if x not in want + extra]
    out += [f'test {x} must be "falls: <why>" or "stays: <why>"' for x in want
            if x in t and not re.match(r'(falls|stays): *\S', str(t[x]))]
    if 'cue' in t and t['cue'] != 'none' and not re.search(r'\S = \S', str(t['cue'])):
        out.append('test cue must be "none" or "<words of the stem> = <words of the key>"')
    if 'trivial' in t and 'trivial' in extra and not re.match(r'(yes|no): *\S', str(t['trivial'])):
        out.append('test trivial must be "yes: <why>" or "no: <why>"')
    if 'level' in t and 'level' in extra and not re.match(r'(rewrite|minor): *\S', str(t['level'])):
        out.append('test level must be "rewrite: <why>" or "minor: <why>"')
    if out:
        return out
    if 'level' in extra and str(t['level']).split(':')[0] != s.get('level'):
        out.append(f'the level line says {str(t["level"]).split(":")[0]}, `level` says {s.get("level")}')
    if 'trivial' in extra and str(t['trivial']).startswith('yes') != ('trivial' in s.get('flags', [])):
        out.append(f'the trivial line says {str(t["trivial"]).split(":")[0]}, the flags say otherwise')
    falls = [t[x].startswith('falls') for x in want]
    give = t['cue'] != 'none' or (any(falls) if q['kind'] == 'yn' else bool(falls) and all(falls))
    if give != ('giveaway' in s.get('flags', [])):
        out.append(f'the giveaway record says {"giveaway" if give else "no giveaway"}, the flags say otherwise')
    return out


def to_replace(q, k, s):
    """What the record of a giveaway says to replace: the wrong options when every one falls, the blanks
    when every one falls, or the yes/no statements that fall. '' when only the cue made the flag."""
    lines = test_lines(q, k)
    falls = [x for x in lines if str(s['test'][x]).startswith('falls')]
    if q['kind'] == 'yn':
        return 'statement ' + ', '.join(falls) if falls else ''
    if not lines or len(falls) < len(lines):
        return ''
    return ('blank ' if q['kind'] == 'dd' else '') + ', '.join(falls)


def load_scores(track, questions, path=None, rubric=None):
    """Scores by (exam, id), or exit with what is wrong. Lines of rubric version 3 or later carry their
    version and a giveaway record; older files have neither. `rubric` demands one version."""
    path = path or os.path.join(AUDITS, f'{track}.scores.jsonl')
    scores, errors, versions = {}, [], set()
    for i, line in enumerate(open(path), 1):
        if not line.strip():
            continue
        s = json.loads(line)
        ref = (s.get('exam'), s.get('id'))
        if ref not in questions:
            errors.append(f'line {i}: unknown question {ref}')
            continue
        if ref in scores:
            errors.append(f'line {i}: {ref} scored twice')
        v = s.get('rubric')
        versions.add(v)
        if v is not None and (type(v) is not int or not 3 <= v <= RUBRIC):
            errors.append(f'line {i}: {ref} unknown rubric version {v!r}')
        elif rubric and (v or 2) != max(rubric, 2):
            errors.append(f'line {i}: {ref} rubric must be {rubric}' if rubric >= 3 else f'line {i}: {ref} is scored under rubric {v}')
        elif v:
            errors += [f'line {i}: {ref} {e}' for e in test_errors(*questions[ref], s)]
        bad_scale = [f for f, (lo, hi) in SCALES.items()
                     if type(s.get(f)) is not int or not lo <= s[f] <= hi]
        errors += [f'line {i}: {ref} {f} must be an integer {SCALES[f][0]}-{SCALES[f][1]}' for f in bad_scale]
        bad = [f for f in s.get('flags', []) if f not in FLAGS]
        if bad:
            errors.append(f'line {i}: {ref} unknown flags {bad}')
        fl = s.get('flags', [])
        errors += [f'line {i}: {ref} {f} is no longer a flag from rubric {since} on' for f, since in DROPPED.items() if f in fl and (v or 2) >= since]
        if fl and not s.get('note'):
            errors.append(f'line {i}: {ref} has flags but no note')
        if 'level' in s and ('giveaway' not in fl or v != 5):
            errors.append(f'line {i}: {ref} level is only for a giveaway in rubric 5')
        if not bad_scale:  # the flag rules of rubric section 4
            if ('low-context' in fl) != (s['context'] == 1):
                errors.append(f'line {i}: {ref} low-context must be set exactly when context is 1')
            if 'trivial' in fl and s['difficulty'] != 1:
                errors.append(f'line {i}: {ref} trivial needs difficulty 1')
            if 'off-outline' in fl and s['significance'] != 1:
                errors.append(f'line {i}: {ref} off-outline needs significance 1')
            if 'suspect-key' in fl and 'ambiguous' in fl:
                errors.append(f'line {i}: {ref} suspect-key and ambiguous are exclusive')
        scores[ref] = s
    if len(versions) > 1:
        errors.append('the file mixes rubric versions: ' + ', '.join(sorted('2 or older' if v is None else str(v) for v in versions)))
    errors += [f'missing score for exam {e} id {q}' for e, q in questions if (e, q) not in scores]
    if errors:
        sys.exit('\n'.join(errors[:40]))
    return scores


def cell(s):
    return str(s).replace('|', '\\|').replace('\n', ' ')


def bank(track):
    return {(n, q['id']): (q, k) for n, ex, key in exams(track) for q, k in zip(ex['qs'], key)}


def check(track, path, only=None, rubric=RUBRIC):
    questions = bank(track)
    if only:
        questions = {r: v for r, v in questions.items() if r[0] in only}
    scores = load_scores(track, questions, path, rubric)
    print(f'{path}: {len(scores)} questions, valid')


def read_lines(path):
    """A scores file as {(exam, id): line}, without checking it against the bank (old files may
    hold retired ids). Fails on a line that is not JSON, a question scored twice or a missing scale."""
    out = {}
    for i, line in enumerate(open(path), 1):
        if not line.strip():
            continue
        try:
            s = json.loads(line)
        except json.JSONDecodeError as e:
            sys.exit(f'{path} line {i}: not JSON ({e})')
        ref = (s.get('exam'), s.get('id'))
        if ref in out:
            sys.exit(f'{path} line {i}: {ref} scored twice')
        missing = [f for f in SCALES if type(s.get(f)) is not int]
        if missing:
            sys.exit(f'{path} line {i}: {ref} has no whole number for {", ".join(missing)}')
        out[ref] = s
    return out


def kappa(a, b):
    """Cohen's kappa for two equal-length lists of booleans; None when chance agreement is total."""
    n = len(a)
    if not n:
        return None
    po = sum(x == y for x, y in zip(a, b)) / n
    pa, pb = sum(a) / n, sum(b) / n
    pe = pa * pb + (1 - pa) * (1 - pb)
    return None if pe == 1 else (po - pe) / (1 - pe)


def kappa_interval(a, b, runs=BOOTSTRAP, groups=None):
    """95% percentile bootstrap interval of kappa, resampling questions; the seed is fixed, so a
    table can be reproduced. None when kappa is undefined. `groups` names the question each pair
    belongs to when a question has several (its wrong options), so they are drawn together."""
    if kappa(a, b) is None:
        return None
    by = collections.defaultdict(list)
    for g, pair in zip(groups or range(len(a)), zip(a, b)):
        by[g].append(pair)
    rnd, clusters, ks = random.Random(0), list(by.values()), []
    for _ in range(runs):
        k = kappa(*zip(*(p for c in rnd.choices(clusters, k=len(clusters)) for p in c)))
        if k is not None:
            ks.append(k)
    ks.sort()
    return [ks[int(0.025 * len(ks))], ks[min(len(ks) - 1, int(0.975 * len(ks)))]]


GROUPS = {'any flag': lambda fl: bool(fl), 'any flag but low-context': lambda fl: bool(set(fl) - {'low-context'})}


def flags_of(*files):
    """The flags to show for these files: all, less those dropped before every line of them was scored."""
    lines = [s for scores in files for s in scores.values()]
    return [f for f in FLAGS if f not in DROPPED or not lines or any((s.get('rubric') or 2) < DROPPED[f] or f in s.get('flags', []) for s in lines)]


def counts(scores):
    c = {f: sum(1 for s in scores.values() if f in s.get('flags', [])) for f in FLAGS}
    c.update({g: sum(1 for s in scores.values() if fn(s.get('flags', []))) for g, fn in GROUPS.items()})
    return c


def has_levels(scores):
    """Whether the file grades its giveaways (rubric 5): at least one, and every one of them."""
    give = [s for s in scores.values() if 'giveaway' in s.get('flags', [])]
    return bool(give) and all(s.get('level') in LEVELS for s in give)


def compare(a_path, b_path, exclude=()):
    a, b = read_lines(a_path), read_lines(b_path)
    unknown = set(exclude) - {r[1] for r in set(a) | set(b)}
    if unknown:
        sys.exit(f'--exclude names ids in neither file: {", ".join(sorted(unknown))}')
    a, b = ({r: s for r, s in x.items() if r[1] not in exclude} for x in (a, b))
    common = sorted(set(a) & set(b), key=lambda r: (r[0], a[r].get('n', 0)))
    res = {'a': a_path, 'b': b_path, 'questions': len(common), 'only_a': len(set(a) - set(b)),
           'only_b': len(set(b) - set(a)), 'counts_a': counts(a), 'counts_b': counts(b), 'flags': {}, 'scales': {}}
    for name in list(GROUPS) + flags_of(a, b):
        test = GROUPS.get(name) or (lambda fl, f=name: f in fl)
        xa = [test(a[r].get('flags', [])) for r in common]
        xb = [test(b[r].get('flags', [])) for r in common]
        res['flags'][name] = {'agree': sum(x == y for x, y in zip(xa, xb)) / len(common) if common else None,
                              'kappa': kappa(xa, xb), 'interval': kappa_interval(xa, xb), 'a': sum(xa), 'b': sum(xb), 'both': sum(x and y for x, y in zip(xa, xb))}
    if has_levels(a) and has_levels(b):
        for name in LEVELS:
            xa, xb = ([s[r].get('level') == name for r in common] for s in (a, b))
            res['flags'][f'giveaway: {name}'] = {'agree': sum(x == y for x, y in zip(xa, xb)) / len(common) if common else None,
                                                 'kappa': kappa(xa, xb), 'interval': kappa_interval(xa, xb), 'a': sum(xa), 'b': sum(xb),
                                                 'both': sum(x and y for x, y in zip(xa, xb))}
            for x, s in (('counts_a', a), ('counts_b', b)):
                res[x][f'giveaway: {name}'] = sum(1 for q in s.values() if q.get('level') == name)
    for f in SCALES:
        d = [abs(a[r][f] - b[r][f]) for r in common]
        res['scales'][f] = {'equal': d.count(0) / len(d) if d else None,
                            'within1': sum(1 for x in d if x <= 1) / len(d) if d else None,
                            'mean_a': sum(a[r][f] for r in common) / len(d) if d else None,
                            'mean_b': sum(b[r][f] for r in common) / len(d) if d else None}
    pairs = [(r, x) for r in common for x in a[r].get('test') or {}
             if x not in ('cue', 'trivial', 'level') and x in (b[r].get('test') or {})]
    if pairs:
        xa, xb = ([str(s[r]['test'][x]).startswith('falls') for r, x in pairs] for s in (a, b))
        res['options'] = {'lines': len(pairs), 'agree': sum(x == y for x, y in zip(xa, xb)) / len(pairs), 'kappa': kappa(xa, xb),
                          'interval': kappa_interval(xa, xb, groups=[r for r, _ in pairs]), 'a': sum(xa), 'b': sum(xb)}
    res['disagreements'] = []
    for r in common:
        fa, fb = set(a[r].get('flags', [])), set(b[r].get('flags', []))
        gap = abs(a[r]['difficulty'] - b[r]['difficulty'])
        lv = [a[r].get('level'), b[r].get('level')]
        level = 'giveaway: rewrite' in res['flags'] and 'giveaway' in fa & fb and lv[0] != lv[1]
        if fa != fb or gap >= 2 or level:
            res['disagreements'].append({'exam': r[0], 'id': r[1], 'n': a[r].get('n'), 'flags_a': sorted(fa - fb),
                                         'flags_b': sorted(fb - fa), 'difficulty': [a[r]['difficulty'], b[r]['difficulty']],
                                         **({'level': lv} if level else {})})
    return res


def pct(x):
    return 'n/a' if x is None else f'{x:.0%}'


def compare_table(res):
    out = [f'A = `{res["a"]}`, B = `{res["b"]}`: {res["questions"]} questions in both'
           + (f', {res["only_a"]} only in A, {res["only_b"]} only in B' if res['only_a'] or res['only_b'] else ''), '',
           '| Flag | Agree | Kappa (95% interval) | A flags | B flags | Both |', '| --- | --- | --- | --- | --- | --- |']
    for name, v in res['flags'].items():
        k = 'n/a' if v['kappa'] is None else '{:.2f} ({:.2f} to {:.2f})'.format(v['kappa'], *v['interval'])
        out.append(f'| {name} | {pct(v["agree"])} | {k} | {v["a"]} | {v["b"]} | {v["both"]} |')
    out += ['', '| Scale | Equal | Within ±1 | Mean A | Mean B |', '| --- | --- | --- | --- | --- |']
    for f, v in res['scales'].items():
        ma = 'n/a' if v['mean_a'] is None else f'{v["mean_a"]:.2f}'
        mb = 'n/a' if v['mean_b'] is None else f'{v["mean_b"]:.2f}'
        out.append(f'| {f} | {pct(v["equal"])} | {pct(v["within1"])} | {ma} | {mb} |')
    if 'options' in res:
        v = res['options']
        k = 'n/a' if v['kappa'] is None else '{:.2f} ({:.2f} to {:.2f})'.format(v['kappa'], *v['interval'])
        out += ['', f'`falls` or `stays` on {v["lines"]} record lines: {pct(v["agree"])} agree, kappa {k}, `falls` in A {v["a"]}, in B {v["b"]}']
    out += ['', '| Flag | Whole file A | Whole file B |', '| --- | --- | --- |']
    out += [f'| {f} | {res["counts_a"][f]} | {res["counts_b"][f]} |' for f in res['flags']]
    levels = ', the giveaway level differs' if 'giveaway: rewrite' in res['flags'] else ''
    out += ['', f'Disagreements (any flag differs{levels}, or difficulty by 2 or more): {len(res["disagreements"])}']
    return '\n'.join(out)


def report(track):
    tj, topics, entry = track_meta(track)
    questions = bank(track)
    scores = load_scores(track, questions)

    def ref(e, i):
        return f'E{e} #{questions[(e, i)][0]["n"]} ({i})'

    def stem(e, i):
        return cell(questions[(e, i)][0]['stem'].split('\n')[0][:90])

    by_exam = collections.defaultdict(list)
    for (e, i), s in sorted(scores.items(), key=lambda x: (x[0][0], questions[x[0]][0]['n'])):
        by_exam[e].append(((e, i), s))
    out = [f'# Question audit: {entry.get("code", track)} ({track})', '',
           (f'Scored against [the rubric](../question-rubric.md) by a lower-cost model, one pass over every question; '
            f'the rubric was written by a top-tier model. ' if track not in ADJUDICATED else
            f'Scored against [the rubric](../question-rubric.md) by a lower-cost model. A top-tier model settled every question '
            f'where that pass and an independent one disagreed, under version 2 of the rubric ([method]({ADJUDICATED[track]})). ') +
           f'Questions are judged only against public documentation and '
           f'[the official outline]({tj.get("guideUrl") or entry.get("outline", "")}). Findings are leads to check, not verdicts: '
           f'no question was changed by this audit.', '',
           f'Bank: {len(questions)} questions in {len(by_exam)} exams. Regenerate with `python3 tools/audit.py report {track}` '
           f'after editing `{track}.scores.jsonl`.', '', '## Difficulty mix per exam', '',
           '| Exam | Questions | D1 recall | D2 apply | D3 analyse | D4 evaluate | Mean difficulty | Mean context | Low-context | Flagged |',
           '| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |']
    tot = collections.Counter()
    for e, rows in by_exam.items():
        c = collections.Counter(s['difficulty'] for _, s in rows)
        tot.update(c)
        md = sum(s['difficulty'] for _, s in rows) / len(rows)
        mc = sum(s['context'] for _, s in rows) / len(rows)
        lc = sum(1 for _, s in rows if 'low-context' in s.get('flags', []))
        fl = sum(1 for _, s in rows if s.get('flags'))
        out.append(f'| {e} | {len(rows)} | {c[1]} | {c[2]} | {c[3]} | {c[4]} | {md:.2f} | {mc:.2f} | {lc} | {fl} |')
    allr = list(scores.values())
    out.append(f'| All | {len(allr)} | {tot[1]} | {tot[2]} | {tot[3]} | {tot[4]} | '
               f'{sum(s["difficulty"] for s in allr) / len(allr):.2f} | {sum(s["context"] for s in allr) / len(allr):.2f} | '
               f'{sum(1 for s in allr if "low-context" in s.get("flags", []))} | {sum(1 for s in allr if s.get("flags"))} |')

    out += ['', '## Difficulty by domain', '', '| Domain | Questions | Mean difficulty | Mean significance | D3+D4 share |', '| --- | --- | --- | --- | --- |']
    dom = collections.defaultdict(list)
    for r, s in scores.items():
        dom[str(questions[r][1]['d'])].append(s)
    for d in sorted(dom):
        rows = dom[d]
        out.append(f'| {d} {cell(tj["domains"].get(d, ""))} | {len(rows)} | {sum(s["difficulty"] for s in rows) / len(rows):.2f} | '
                   f'{sum(s["significance"] for s in rows) / len(rows):.2f} | {sum(1 for s in rows if s["difficulty"] >= 3) / len(rows):.0%} |')

    sections = [('suspect-key', 'Suspected wrong answers', 'Check each against its source before anything else.'),
                ('ambiguous', 'Ambiguous questions', 'More than one option is defensible, or the stem leaves out a deciding fact.'),
                ('duplicate', 'Duplicates', 'Repeats within or across exams (agent judgement, including paraphrases).'),
                ('off-outline', 'Off-outline questions', 'Not tied to a skill in the official outline.'),
                ('trivial', 'Trivial questions', 'Pure recall of a name, default or limit with no decision to make.'),
                ('low-context', 'Low-context stems', 'No scenario or constraint; answerable from a glossary.'),
                ('stale', 'Possibly stale facts', 'Product names, defaults or limits that may have changed; recheck the source.'),
                ('giveaway', 'Giveaways', 'The wording or the options give the answer away.')]
    for flag, title, desc in sections:
        if flag not in flags_of(scores):
            continue
        rows = sorted(((r, s) for r, s in scores.items() if flag in s.get('flags', [])), key=lambda x: (x[0][0], questions[x[0]][0]['n']))
        out += ['', f'## {title} ({len(rows)})', '', desc, '']
        if rows and flag == 'giveaway' and all(s.get('rubric') for _, s in rows):  # rubric 3 on: the record gives the work list
            todo = [(r, s, to_replace(*questions[r], s)) for r, s in rows]
            first, wait = [x for x in todo if x[2]], [(r, s, s['test']['cue']) for r, s, what in todo if not what]
            groups = [(f'Every wrong option falls ({len(first)}, {len(first) / len(allr):.0%} of the bank)', 'Replace', first,
                       'Work on these first. "Replace" has the letters of the wrong options as displayed, the number of each '
                       'blank whose wrong choices all fall, or the number of each Yes/No statement that falls.'),
                      (f'Only a cue ({len(wait)})', 'Cue', wait,
                       'These can wait: the key repeats words of the stem, but the record does not show every wrong option falling. An `order` '
                       'question is always here, because its record has only the cue.')]
            for head, column, lines, text in groups:
                out += [f'### {head}', '', text, '']
                if lines:
                    out += [f'| Question | {column} | Stem | Note |', '| --- | --- | --- | --- |']
                    out += [f'| {ref(*r)} | {cell(what)} | {stem(*r)} | {cell(s.get("note", ""))} |' for r, s, what in lines] + ['']
            out.pop()
        elif rows:
            out += ['| Question | Stem | Note |', '| --- | --- | --- |']
            for (e, i), s in rows:
                out.append(f'| {ref(e, i)} | {stem(e, i)} | {cell(s.get("note", ""))} |')

    rows = [(r, s) for r, s in scores.items() if not s.get('flags') and s.get('note')]
    out += ['', f'## Other notes ({len(rows)})', '', 'Unflagged findings: a wrong `why` line or explanation under a correct key '
            '(`rationale:`), or a wrong topic or domain tag (`tagging:`).', '']
    if rows:
        out += ['| Question | Stem | Note |', '| --- | --- | --- |']
        for (e, i), s in sorted(rows, key=lambda x: (x[0][0], questions[x[0]][0]['n'])):
            out.append(f'| {ref(e, i)} | {stem(e, i)} | {cell(s["note"])} |')

    pairs = similar(track)
    out += ['', f'## Near-duplicate check ({len(pairs)} pairs)', '',
            f'`check_questions.py --similar --threshold {THRESHOLD}`: text similarity only. A pair with a high option score and a '
            'low stem score usually reuses an option list (for example the same four roles) for a different question.', '']
    if pairs:
        out += ['| Pair | Stem score | Option score |', '| --- | --- | --- |']
        for p in pairs:
            out.append(f"| {p['a'].upper()} ({p['ida']}) ~ {p['b'].upper()} ({p['idb']}) | {p['stem']:.2f} | {p['opts']:.2f} |")
    with open(os.path.join(AUDITS, f'{track}.md'), 'w') as f:
        f.write('\n'.join(out) + '\n')
    print(f'wrote docs/audits/{track}.md: {len(scores)} questions, {sum(1 for s in allr if s.get("flags"))} flagged')


if __name__ == '__main__':
    if len(sys.argv) == 4 and sys.argv[1] == 'dump':
        dump(sys.argv[2], sys.argv[3])
    elif len(sys.argv) == 3 and sys.argv[1] == 'report':
        report(sys.argv[2])
    elif len(sys.argv) in (4, 6, 8) and sys.argv[1] == 'check':
        opts = dict(zip(sys.argv[4::2], sys.argv[5::2]))
        if set(opts) - {'--exams', '--rubric'}:
            sys.exit(__doc__)
        check(sys.argv[2], sys.argv[3], {int(n) for n in opts.get('--exams', '').split(',') if n},
              int(opts.get('--rubric', RUBRIC)))
    elif len(sys.argv) in (4, 6, 8, 10) and sys.argv[1] == 'compare':
        opts = dict(zip(sys.argv[4::2], sys.argv[5::2]))
        if set(opts) - {'--disagreements', '--json', '--exclude'}:
            sys.exit(__doc__)
        result = compare(sys.argv[2], sys.argv[3], {i for i in opts.get('--exclude', '').split(',') if i})
        print(compare_table(result))
        if '--disagreements' in opts:
            with open(opts['--disagreements'], 'w') as f:
                f.writelines(json.dumps(d) + '\n' for d in result['disagreements'])
        if '--json' in opts:
            with open(opts['--json'], 'w') as f:
                json.dump(result, f, indent=1)
    else:
        sys.exit(__doc__)
