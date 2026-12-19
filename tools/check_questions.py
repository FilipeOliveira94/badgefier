"""Quality checks for question banks (run after build.py).

Usage: python3 tools/check_questions.py [track-id ...]   (every track with questions when omitted)

Reports per exam: question count, domain balance, answer-letter balance, question kinds,
the "longest option is correct" bias (test-takers can game a bank where the correct option
is usually the longest) and source coverage. Aim for answer letters roughly even and the
longest-correct share near 1/number-of-options.

Exits non-zero when a question lacks per-option rationales (why) or when a correct option is
much longer than every distractor, or much shorter than every distractor, so CI catches them.
Longest/shortest shares outside BIAS_RANGE are reported as warnings.

Near-duplicates (no AI, warning only, always exits 0):
  python3 tools/check_questions.py --similar [--threshold 0.6] [--json pairs.json] [track-id ...]
compares every pair of questions in a track, within and across its exams: stems by word-trigram
Jaccard similarity, option sets by Jaccard similarity of the normalised options. A pair is listed
when either score reaches the threshold (option sets only count with at least 3 options each;
Yes/No questions compare stem plus statements). It catches literal repeats and reused option
lists, not paraphrases: judging those is part of the audit in docs/question-rubric.md.
"""
import argparse, collections, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, 'site', 'data')
L = 'ABCDEFGH'


def exams(track):
    """Yield (exam number, exam json, key json) for every built exam of a track."""
    n = 1
    while os.path.exists(os.path.join(DATA, track, f'exam{n}.json')):
        yield n, json.load(open(os.path.join(DATA, track, f'exam{n}.json'))), json.load(open(os.path.join(DATA, track, f'key{n}.json')))
        n += 1


def norm(s):
    return re.sub(r'[^a-z0-9_.]+', ' ', s.lower().replace('`', ' ')).split()


def trigrams(words):
    return {tuple(words[i:i + 3]) for i in range(len(words) - 2)} or {tuple(words)}


def jaccard(a, b):
    return len(a & b) / len(a | b) if a and b else 0.0


def flat_opts(q):
    """Options as a set of normalised strings; dropdown questions list every choice of every blank."""
    out = set()
    for o in q['opts']:
        for x in (o if isinstance(o, list) else [o]):
            w = ' '.join(norm(x))
            if w:
                out.add(w)
    return out


def similar_pairs(track, threshold):
    items = []
    for n, ex, _ in exams(track):
        for q in ex['qs']:
            if q['kind'] == 'yn':  # the statements carry the content; the stem is boilerplate
                items.append((n, q, trigrams(norm(q['stem'] + ' ' + ' '.join(q['opts']))), set()))
            else:
                items.append((n, q, trigrams(norm(q['stem'])), flat_opts(q)))
    pairs = []
    for i in range(len(items)):
        n1, q1, s1, o1 = items[i]
        for n2, q2, s2, o2 in items[i + 1:]:
            stem = jaccard(s1, s2)
            opts = jaccard(o1, o2) if len(o1) >= 3 and len(o2) >= 3 else 0.0
            if stem >= threshold or opts >= threshold:
                pairs.append({'a': f'e{n1}q{q1["n"]}', 'b': f'e{n2}q{q2["n"]}', 'ida': q1['id'], 'idb': q2['id'],
                              'stem': round(stem, 2), 'opts': round(opts, 2),
                              'sa': q1['stem'][:60], 'sb': q2['stem'][:60]})
    pairs.sort(key=lambda p: -max(p['stem'], p['opts']))
    return pairs


def run_similar(tracks, threshold, json_path):
    out = {}
    for track in tracks:
        pairs = similar_pairs(track, threshold)
        out[track] = pairs
        print(f'== {track}: {len(pairs)} near-duplicate pair(s) at threshold {threshold}')
        for p in pairs:
            print(f"  {p['a']} ~ {p['b']}  stem {p['stem']:.2f} opts {p['opts']:.2f}  | {p['sa']!r} | {p['sb']!r}")
        if pairs and os.environ.get('GITHUB_ACTIONS'):  # a warning annotation on the run, never a failure
            print(f'::warning title=Near-duplicate questions::{track}: {len(pairs)} pair(s) at threshold {threshold}')
    if json_path:
        with open(json_path, 'w') as f:
            json.dump(out, f, indent=1)
    sys.exit(0)


def much_longer(opts, c):
    rest = max(len(x) for j, x in enumerate(opts) if j != c)
    return len(opts[c]) > 1.4 * rest and len(opts[c]) - rest > 25


def much_shorter(opts, c):
    rest = min(len(x) for j, x in enumerate(opts) if j != c)
    return len(opts[c]) < 0.6 * rest and rest - len(opts[c]) > 20


# Share of single-answer questions whose correct option is the longest / the shortest.
# With 4 options chance is 25%; outside BIAS_RANGE the length alone gives answers away (warning only).
BIAS_RANGE = (0.15, 0.45)


ap = argparse.ArgumentParser(description='Quality checks for question banks (run after build.py).')
ap.add_argument('tracks', nargs='*', help='track ids (default: every track with questions)')
ap.add_argument('--similar', action='store_true', help='list near-duplicate questions instead (warning only)')
ap.add_argument('--threshold', type=float, default=0.6, help='similarity threshold for --similar (0-1, default 0.6)')
ap.add_argument('--json', metavar='FILE', help='with --similar, also write the pairs as JSON')
args = ap.parse_args()
tracks = args.tracks or sorted(d for d in os.listdir(DATA) if os.path.isdir(os.path.join(DATA, d)))
if args.similar:
    run_similar(tracks, args.threshold, args.json)
problems = 0
for track in tracks:
    print(f'== {track}')
    for n, ex, key in exams(track):
        singles = [(q, k) for q, k in zip(ex['qs'], key) if q['kind'] == 's']
        longest = sum(1 for q, k in singles if max(range(len(q['opts'])), key=lambda i: len(q['opts'][i])) == L.index(k['ans']))
        much = [q['n'] for q, k in singles if much_longer(q['opts'], L.index(k['ans']))]
        short = [q['n'] for q, k in singles if much_shorter(q['opts'], L.index(k['ans']))]
        shortest = sum(1 for q, k in singles if min(range(len(q['opts'])), key=lambda i: len(q['opts'][i])) == L.index(k['ans']))
        missing = [q['n'] for q, k in zip(ex['qs'], key) if q['kind'] not in ('order', 'dd') and not k.get('why')]
        print(f"exam {n}: {len(ex['qs'])} questions | domains {dict(sorted(collections.Counter(k['d'] for k in key).items()))}"
              f" | letters {dict(sorted(collections.Counter(k['ans'] for q, k in singles).items()))}"
              f" | kinds {dict(collections.Counter(q['kind'] for q in ex['qs']))}"
              f" | correct-is-longest {longest}/{len(singles)} (much longer: {len(much)})"
              f" | correct-is-shortest {shortest}/{len(singles)} (much shorter: {len(short)})"
              f" | question-specific sources {sum(1 for k in key if k.get('specific'))}/{len(key)}")
        if much:
            print(f"  much-longer correct option: questions {much}")
        if short:
            print(f"  much-shorter correct option: questions {short}")
        for name, v in (('longest', longest), ('shortest', shortest)):
            if singles and not BIAS_RANGE[0] <= v / len(singles) <= BIAS_RANGE[1]:
                print(f"  warning: correct-is-{name} share {v}/{len(singles)} is outside {BIAS_RANGE[0]:.0%}-{BIAS_RANGE[1]:.0%}")
        if missing:
            print(f"  questions without why: {missing}")
        problems += len(much) + len(short) + len(missing)
sys.exit(1 if problems else 0)
