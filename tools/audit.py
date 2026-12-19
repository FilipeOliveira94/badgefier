"""Question-bank audit helpers (run after build.py). The method is in docs/question-rubric.md.

  python3 tools/audit.py dump <track> <out-dir>
      Writes one plain-text file per exam (every question with its key, rationales and source)
      plus similar.txt (the near-duplicate pairs from check_questions.py --similar), for a
      reviewer (a person or an agent) to score against the rubric.

  python3 tools/audit.py report <track>
      Reads docs/audits/<track>.scores.jsonl (one line per question, format in the rubric) and
      writes docs/audits/<track>.md. Fails when a question is missing, unknown or badly scored.
"""
import collections, importlib.util, json, os, subprocess, sys, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, 'site', 'data')
AUDITS = os.path.join(ROOT, 'docs', 'audits')
L = 'ABCDEFGH'
FLAGS = ('suspect-key', 'ambiguous', 'low-context', 'trivial', 'off-outline', 'stale', 'giveaway', 'duplicate')
SCALES = {'difficulty': (1, 4), 'context': (1, 3), 'significance': (1, 3)}
THRESHOLD = 0.6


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


def load_scores(track, questions):
    path = os.path.join(AUDITS, f'{track}.scores.jsonl')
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


def report(track):
    tj, topics, entry = track_meta(track)
    questions = {}
    for n, ex, key in exams(track):
        for q, k in zip(ex['qs'], key):
            questions[(n, q['id'])] = (q, k)
    scores = load_scores(track, questions)

    def ref(e, i):
        return f'E{e} #{questions[(e, i)][0]["n"]} ({i})'

    def stem(e, i):
        return cell(questions[(e, i)][0]['stem'].split('\n')[0][:90])

    by_exam = collections.defaultdict(list)
    for (e, i), s in sorted(scores.items(), key=lambda x: (x[0][0], questions[x[0]][0]['n'])):
        by_exam[e].append(((e, i), s))
    out = [f'# Question audit: {entry.get("code", track)} ({track})', '',
           f'Scored against [the rubric](../question-rubric.md) by a lower-cost model, one pass over every question; '
           f'the rubric was written by a top-tier model. Questions are judged only against public documentation and '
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
    else:
        sys.exit(__doc__)
