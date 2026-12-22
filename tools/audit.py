"""Question-bank audit helpers (run after build.py). The method is in docs/question-rubric.md.

  python3 tools/audit.py dump <track> <out-dir>
      Writes one plain-text file per exam (every question with its key, rationales and source)
      plus similar.txt (the near-duplicate pairs from check_questions.py --similar), for a
      reviewer (a person or an agent) to score against the rubric.

  python3 tools/audit.py report <track>
      Reads docs/audits/<track>.scores.jsonl (one line per question, format in the rubric) and
      writes docs/audits/<track>.md. Fails when a question is missing, unknown or badly scored.

  python3 tools/audit.py check <track> <scores.jsonl>
      Validates a scores file kept anywhere (a scorer's scratch copy) as report does, writes nothing.

  python3 tools/audit.py compare <a.jsonl> <b.jsonl> [--disagreements <out.jsonl>] [--json <out.json>]
      Agreement between two scores files of one track, on the questions both scored: per flag the
      share agreeing, Cohen's kappa and the count in each file; per scale the share equal and the
      share within one point. Also the flag counts of each whole file, for before/after tables.
      --disagreements writes one line per question where the files differ on any flag or on
      difficulty by 2 or more. Needs no build: it reads only the two files.
"""
import collections, importlib.util, json, os, subprocess, sys, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, 'site', 'data')
AUDITS = os.path.join(ROOT, 'docs', 'audits')
L = 'ABCDEFGH'
FLAGS = ('suspect-key', 'ambiguous', 'low-context', 'trivial', 'off-outline', 'stale', 'giveaway', 'duplicate')
SCALES = {'difficulty': (1, 4), 'context': (1, 3), 'significance': (1, 3)}
THRESHOLD = 0.6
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


def load_scores(track, questions, path=None):
    path = path or os.path.join(AUDITS, f'{track}.scores.jsonl')
    scores, errors = {}, []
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
        bad_scale = [f for f, (lo, hi) in SCALES.items()
                     if type(s.get(f)) is not int or not lo <= s[f] <= hi]
        errors += [f'line {i}: {ref} {f} must be an integer {SCALES[f][0]}-{SCALES[f][1]}' for f in bad_scale]
        bad = [f for f in s.get('flags', []) if f not in FLAGS]
        if bad:
            errors.append(f'line {i}: {ref} unknown flags {bad}')
        fl = s.get('flags', [])
        if fl and not s.get('note'):
            errors.append(f'line {i}: {ref} has flags but no note')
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
    errors += [f'missing score for exam {e} id {q}' for e, q in questions if (e, q) not in scores]
    if errors:
        sys.exit('\n'.join(errors[:40]))
    return scores


def cell(s):
    return str(s).replace('|', '\\|').replace('\n', ' ')


def bank(track):
    return {(n, q['id']): (q, k) for n, ex, key in exams(track) for q, k in zip(ex['qs'], key)}


def check(track, path):
    scores = load_scores(track, bank(track), path)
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


GROUPS = {'any flag': lambda fl: bool(fl), 'any flag but low-context': lambda fl: bool(set(fl) - {'low-context'})}


def counts(scores):
    c = {f: sum(1 for s in scores.values() if f in s.get('flags', [])) for f in FLAGS}
    c.update({g: sum(1 for s in scores.values() if fn(s.get('flags', []))) for g, fn in GROUPS.items()})
    return c


def compare(a_path, b_path):
    a, b = read_lines(a_path), read_lines(b_path)
    common = sorted(set(a) & set(b), key=lambda r: (r[0], a[r].get('n', 0)))
    res = {'a': a_path, 'b': b_path, 'questions': len(common), 'only_a': len(set(a) - set(b)),
           'only_b': len(set(b) - set(a)), 'counts_a': counts(a), 'counts_b': counts(b), 'flags': {}, 'scales': {}}
    for name in list(GROUPS) + list(FLAGS):
        test = GROUPS.get(name) or (lambda fl, f=name: f in fl)
        xa = [test(a[r].get('flags', [])) for r in common]
        xb = [test(b[r].get('flags', [])) for r in common]
        res['flags'][name] = {'agree': sum(x == y for x, y in zip(xa, xb)) / len(common) if common else None,
                              'kappa': kappa(xa, xb), 'a': sum(xa), 'b': sum(xb), 'both': sum(x and y for x, y in zip(xa, xb))}
    for f in SCALES:
        d = [abs(a[r][f] - b[r][f]) for r in common]
        res['scales'][f] = {'equal': d.count(0) / len(d) if d else None,
                            'within1': sum(1 for x in d if x <= 1) / len(d) if d else None,
                            'mean_a': sum(a[r][f] for r in common) / len(d) if d else None,
                            'mean_b': sum(b[r][f] for r in common) / len(d) if d else None}
    res['disagreements'] = []
    for r in common:
        fa, fb = set(a[r].get('flags', [])), set(b[r].get('flags', []))
        gap = abs(a[r]['difficulty'] - b[r]['difficulty'])
        if fa != fb or gap >= 2:
            res['disagreements'].append({'exam': r[0], 'id': r[1], 'n': a[r].get('n'), 'flags_a': sorted(fa - fb),
                                         'flags_b': sorted(fb - fa), 'difficulty': [a[r]['difficulty'], b[r]['difficulty']]})
    return res


def pct(x):
    return 'n/a' if x is None else f'{x:.0%}'


def compare_table(res):
    out = [f'A = `{res["a"]}`, B = `{res["b"]}`: {res["questions"]} questions in both'
           + (f', {res["only_a"]} only in A, {res["only_b"]} only in B' if res['only_a'] or res['only_b'] else ''), '',
           '| Flag | Agree | Kappa | A flags | B flags | Both |', '| --- | --- | --- | --- | --- | --- |']
    for name, v in res['flags'].items():
        k = 'n/a' if v['kappa'] is None else f'{v["kappa"]:.2f}'
        out.append(f'| {name} | {pct(v["agree"])} | {k} | {v["a"]} | {v["b"]} | {v["both"]} |')
    out += ['', '| Scale | Equal | Within ±1 | Mean A | Mean B |', '| --- | --- | --- | --- | --- |']
    for f, v in res['scales'].items():
        ma = 'n/a' if v['mean_a'] is None else f'{v["mean_a"]:.2f}'
        mb = 'n/a' if v['mean_b'] is None else f'{v["mean_b"]:.2f}'
        out.append(f'| {f} | {pct(v["equal"])} | {pct(v["within1"])} | {ma} | {mb} |')
    out += ['', '| Flag | Whole file A | Whole file B |', '| --- | --- | --- |']
    out += [f'| {f} | {res["counts_a"][f]} | {res["counts_b"][f]} |' for f in list(GROUPS) + list(FLAGS)]
    out += ['', f'Disagreements (any flag differs, or difficulty by 2 or more): {len(res["disagreements"])}']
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
        rows = [(r, s) for r, s in scores.items() if flag in s.get('flags', [])]
        out += ['', f'## {title} ({len(rows)})', '', desc, '']
        if rows:
            out += ['| Question | Stem | Note |', '| --- | --- | --- |']
            for (e, i), s in sorted(rows, key=lambda x: (x[0][0], questions[x[0]][0]['n'])):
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
    elif len(sys.argv) == 4 and sys.argv[1] == 'check':
        check(sys.argv[2], sys.argv[3])
    elif len(sys.argv) in (4, 6, 8) and sys.argv[1] == 'compare':
        opts = dict(zip(sys.argv[4::2], sys.argv[5::2]))
        if set(opts) - {'--disagreements', '--json'}:
            sys.exit(__doc__)
        result = compare(sys.argv[2], sys.argv[3])
        print(compare_table(result))
        if '--disagreements' in opts:
            with open(opts['--disagreements'], 'w') as f:
                f.writelines(json.dumps(d) + '\n' for d in result['disagreements'])
        if '--json' in opts:
            with open(opts['--json'], 'w') as f:
                json.dump(result, f, indent=1)
    else:
        sys.exit(__doc__)
