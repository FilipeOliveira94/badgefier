"""Quality checks for question banks (run after build.py).

Usage: python3 tools/check_questions.py [track-id ...]   (every track with questions when omitted)

Reports per exam: question count, domain balance, answer-letter balance, question kinds,
the "longest option is correct" bias (test-takers can game a bank where the correct option
is usually the longest) and source coverage. Aim for answer letters roughly even and the
longest-correct share near 1/number-of-options.

Exits non-zero when a question lacks per-option rationales (why) or when a correct option is
much longer than every distractor, or much shorter than every distractor, so CI catches them.
Longest/shortest shares outside BIAS_RANGE are reported as warnings.
"""
import collections, json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, 'site', 'data')
L = 'ABCDEFGH'


def much_longer(opts, c):
    rest = max(len(x) for j, x in enumerate(opts) if j != c)
    return len(opts[c]) > 1.4 * rest and len(opts[c]) - rest > 25


def much_shorter(opts, c):
    rest = min(len(x) for j, x in enumerate(opts) if j != c)
    return len(opts[c]) < 0.6 * rest and rest - len(opts[c]) > 20


# Share of single-answer questions whose correct option is the longest / the shortest.
# With 4 options chance is 25%; outside BIAS_RANGE the length alone gives answers away (warning only).
BIAS_RANGE = (0.15, 0.45)


tracks = sys.argv[1:] or sorted(d for d in os.listdir(DATA) if os.path.isdir(os.path.join(DATA, d)))
problems = 0
for track in tracks:
    print(f'== {track}')
    n = 1
    while os.path.exists(os.path.join(DATA, track, f'exam{n}.json')):
        ex = json.load(open(os.path.join(DATA, track, f'exam{n}.json')))
        key = json.load(open(os.path.join(DATA, track, f'key{n}.json')))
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
        n += 1
sys.exit(1 if problems else 0)
