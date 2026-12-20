"""Build site/data/ from content/.

Usage:  python3 build.py            (requires: pip install markdown)

Outputs
  site/data/catalog.json            vendors, platforms, tracks (+ exams list, topics, tips)
  site/data/docs.json               every doc, split into tagged sections (key points + full body)
  site/data/<track>/examN.json      public exam (no answers)
  site/data/<track>/keyN.json       answers, topic, domain, explanation (used by review)
  site/p/doc-<id>.html, site/p/lesson-<id>.html   static, indexable pages (plus sitemap.xml/robots.txt when site.json has "url")
  site/_redirects                   short links badgefier.com/<track> -> /p/<track> (generated block; the file is committed)
"""
import collections, hashlib, importlib, json, os, random, re, shutil, sys

# --check (CI): fail instead of rewriting questions.lock.json or a stale site/_redirects block
CHECK = '--check' in sys.argv
import markdown

ROOT = os.path.dirname(os.path.abspath(__file__))
CONTENT = os.path.join(ROOT, 'content')
OUT = os.path.join(ROOT, 'site', 'data')
L = 'ABCDEFGH'
MD = lambda s: markdown.markdown(s, extensions=['tables', 'fenced_code'])
strip = lambda h: re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', h)).strip()
slug = lambda s: re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')


def front_matter(txt, path):
    m = re.match(r'---\n(.*?)\n---\n(.*)', txt, re.S)
    if not m:
        sys.exit(f'{path}: missing front matter')
    meta = dict(l.split(': ', 1) for l in m.group(1).splitlines() if ': ' in l)
    return meta, m.group(2)


def parse_doc(path, platform_ids):
    """A doc = front matter + lead + '## ' sections.
    Each section may start with 'tags: a, b' and a '> ' blockquote of key points."""
    meta, body = front_matter(open(path, encoding='utf-8').read(), path)
    for k in ('id', 'title', 'platform'):
        if k not in meta:
            sys.exit(f'{path}: front matter needs {k}')
    if meta['platform'] not in platform_ids:
        sys.exit(f"{path}: unknown platform {meta['platform']}")
    parts = re.split(r'^## ', body, flags=re.M)
    lead, sections, seen = parts[0].strip(), [], set()
    for p in parts[1:]:
        head, _, rest = p.partition('\n')
        title = head.strip()
        sid = slug(title)
        if sid in seen:
            sys.exit(f'{path}: duplicate section {title}')
        seen.add(sid)
        lines = rest.strip('\n').split('\n')
        tags = []
        if lines and lines[0].startswith('tags:'):
            tags = [t.strip() for t in lines.pop(0)[5:].split(',') if t.strip()]
        key = []
        while lines and lines[0].startswith('>'):
            key.append(re.sub(r'^> ?', '', lines.pop(0)))
        if not tags:
            print(f'  warning: {path} § {title} has no tags (it will never appear in study packs)')
        b = '\n'.join(lines).strip()
        k = '\n'.join(key).strip()
        sections.append(dict(id=sid, title=title, tags=tags, key=MD(k) if k else '', body=MD(b),
                             text=strip(MD(k + '\n\n' + b))))
    if not meta.get('verified'):
        print(f'  warning: {path} has no verified: YYYY-MM in front matter')
    return dict(id=meta['id'], title=meta['title'], platform=meta['platform'], summary=meta.get('summary', ''),
                verified=meta.get('verified', ''), lead=MD(lead), sections=sections)


def shuffled_perm(q, rnd):
    """A fresh option order for q drawn from rnd: the source index shown in each display slot (per blank for dd).
    Single-answer questions are placed by the caller (correct answers spread over positions)."""
    k, n = q['kind'], len(q['opts'])
    if k == 'yn':
        return list(range(n))  # statements keep their written order
    if k == 'order':
        # written in the correct order; never shown already solved
        idx = list(range(n))
        while idx == sorted(idx):
            rnd.shuffle(idx)
        return idx
    if k == 'dd':
        out = []
        for choices in q['opts']:
            idx = list(range(len(choices)))
            rnd.shuffle(idx)
            out.append(idx)
        return out
    idx = list(range(n))
    rnd.shuffle(idx)
    return idx


def single_perm(q, tgt, rnd):
    """Option order for a single-answer question with its correct option shown at display slot tgt."""
    c = L.index(q['ans'])
    others = [j for j in range(len(q['opts'])) if j != c]
    rnd.shuffle(others)
    return others[:tgt] + [c] + others[tgt:]


def legacy_layout(n, allq):
    """The layout every exam had before layouts were pinned: one Random(700 + n) sequence for the whole exam.
    Used only for an exam with no pinned layout yet (the first build after pinning, or a new exam file).
    Any change to the question list changes every later draw, which is why the result is pinned in the lock."""
    rnd = random.Random(700 + n)
    qs = [q for q in allq if q['case']]
    rest = [q for q in allq if not q['case']]
    rnd.shuffle(rest)
    qs += rest
    out, deck = [], []
    for q in qs:
        if q['kind'] == 's':
            if not deck:
                deck.extend(rnd.sample(range(len(q['opts'])), len(q['opts'])))
            out.append((q, single_perm(q, deck.pop() % len(q['opts']), rnd)))
        else:
            out.append((q, shuffled_perm(q, rnd)))
    return out


def opt_shape(kind, opts):
    return [len(c) for c in opts] if kind == 'dd' else len(opts)


def pinned_layout(n, allq, pins):
    """Pinned questions keep their position and option order; a reshaped one (kind or option count changed,
    which needs a rev bump) gets a fresh order in place; new questions go after the existing ones with a
    fresh order seeded by their id, single-answer ones placing the correct option on the least-used slot."""
    nxt = max(r['pos'] for r in pins.values()) + 1  # retired rows keep their pos, so it is never reused
    pins = {i: r for i, r in pins.items() if not r.get('retired')}
    pos = {q['id']: pins[q['id']]['pos'] for q in allq if q['id'] in pins}
    for q in allq:
        if q['id'] not in pos:
            pos[q['id']] = nxt
            nxt += 1
    out, used = [], collections.Counter()
    for q in sorted(allq, key=lambda q: pos[q['id']]):
        p = pins.get(q['id'])
        if p and p['kind'] == q['kind'] and opt_shape(p['kind'], p['perm']) == opt_shape(q['kind'], q['opts']):
            perm = p['perm']
        else:
            rnd = random.Random(f'{700 + n}/{q["id"]}')
            if q['kind'] == 's':
                slots = range(len(q['opts']))
                low = min(used[s] for s in slots)
                perm = single_perm(q, rnd.choice([s for s in slots if used[s] == low]), rnd)
            else:
                perm = shuffled_perm(q, rnd)
        if q['kind'] == 's':
            used[perm.index(L.index(q['ans']))] += 1
        out.append((q, perm, pos[q['id']]))
    return out


def apply_perm(q, perm):
    """Display options, answer letters and rationales of q under perm."""
    k, opts, ans, why = q['kind'], q['opts'], q['ans'], q.get('why')
    if k == 'yn':
        return opts, ans, why
    if k == 'order':
        return [opts[j] for j in perm], ''.join(L[perm.index(j)] for j in range(len(opts))), why
    if k == 'dd':
        return ([[ch[j] for j in p] for ch, p in zip(opts, perm)],
                ''.join(L[p.index(L.index(a))] for a, p in zip(ans, perm)), why)
    return ([opts[j] for j in perm], ''.join(sorted(L[perm.index(L.index(c))] for c in ans)),
            [why[j] for j in perm] if why else why)


def build_exam(exam_dir, n, domains, pins=None):
    """pins: the track's questions.lock.json rows by id (read_lock); rows with a layout fix that question's place."""
    sys.path.insert(0, exam_dir)
    for m in ['common', 'src', 'fixes', 'formats', 'rationales', f'e{n}']:
        sys.modules.pop(m, None)
    common = importlib.import_module('common')
    m = importlib.import_module(f'e{n}')
    reviewed = getattr(m, 'REVIEWED', '')
    if reviewed and not re.fullmatch(r'\d{4}-(0[1-9]|1[0-2])', str(reviewed)):
        sys.exit(f'{exam_dir}/e{n}.py: REVIEWED must be "YYYY-MM", got {reviewed!r}')
    try:
        F = importlib.import_module('fixes').F
    except ModuleNotFoundError:
        F = {}
    try:
        RAT = importlib.import_module('rationales').R
    except ModuleNotFoundError:
        RAT = {}
    sys.path.pop(0)
    for i, q in enumerate(m.QS):
        if q.get('why') is None and f'{n}.{i}' in RAT:
            q['why'] = RAT[f'{n}.{i}']
        if f'{n}.{i}' in F:
            assert len(F[f'{n}.{i}']) == len(q['opts'])
            q['opts'] = F[f'{n}.{i}']
    # Stable ids: explicit id (shared questions), else e<exam>q<j> counting only questions without one.
    # Exam files are append-only, so ids never move; DROP retires a question instead of deleting it.
    j = 0
    for q in m.QS:
        q.setdefault('rev', 1)
        if not q.get('id'):
            j += 1
            q['id'] = f'e{n}q{j}'
    # WORDING: ids whose text changed without a change in meaning, so the rev guard (check_lock) accepts it once.
    wording = set(getattr(m, 'WORDING', []))
    unknown = sorted(wording - {q['id'] for q in m.QS})
    if unknown:
        sys.exit(f'{exam_dir}/e{n}.py: WORDING lists {unknown}, which are not questions of this exam')
    drop = set(getattr(m, 'DROP', []))
    retired = [q for i, q in enumerate(m.QS) if i in drop]
    allq = [q for i, q in enumerate(m.QS) if i not in drop]
    pub, key = [], []
    fallback = getattr(m, 'SOURCE', None)
    for q in allq:
        k = q['kind']
        if k not in ('s', 'm2', 'm3', 'yn', 'order', 'dd'):
            sys.exit(f'{exam_dir}/e{n}.py: unknown kind {k}')
        if k == 'dd' and len(re.findall(r'\{\{\d+\}\}', q['stem'])) != len(q['opts']):
            sys.exit(f'{exam_dir}/e{n}.py: dropdown question needs one choice list per {{{{n}}}} blank: "{q["stem"][:50]}"')
        if k == 'dd' and len(q['ans']) != len(q['opts']):
            sys.exit(f'{exam_dir}/e{n}.py: dropdown answer needs one letter per blank: "{q["stem"][:50]}"')
        if q.get('why') is not None and len(q['why']) != len(q['opts']):
            sys.exit(f'{exam_dir}/e{n}.py: why needs one rationale per option: "{q["stem"][:50]}"')
        if q.get('why') is not None and k in ('order', 'dd'):
            sys.exit(f'{exam_dir}/e{n}.py: why is not supported for {k} questions (use expl): "{q["stem"][:50]}"')
        src = q.get('source') or fallback
        if not src:
            sys.exit(f'{exam_dir}/e{n}.py: question "{q["stem"][:60]}…" has no source (pass source="<docs URL>" to Q() or set SOURCE)')
        host = re.match(r'https://([^/]+)/', src + '/')
        if not host or host.group(1) not in domains:
            sys.exit(f'{exam_dir}/e{n}.py: source {src} is not https on an allowed domain (content/source-domains.json)')
    # Layout: pinned in questions.lock.json once published, so saved answers (display letters) keep their meaning.
    mine = {r['id']: r for r in (pins or {}).values() if r['exam'] == n and 'perm' in r}
    if any(not r.get('retired') for r in mine.values()):
        layout = pinned_layout(n, allq, mine)
    else:
        layout = [(q, perm, i) for i, (q, perm) in enumerate(legacy_layout(n, allq), 1)]
    lock = []
    for i, (q, perm, pos) in enumerate(layout, 1):
        opts, ans, why = apply_perm(q, perm)
        pub.append(dict(n=i, id=q['id'], rev=q['rev'], kind=q['kind'], stem=q['stem'], opts=opts, case=q['case']))
        key.append(dict(n=i, id=q['id'], ans=ans, t=q['t'], d=common.DOMAIN[q['t']], expl=q['expl'], why=why, src=q.get('source') or fallback, specific=bool(q.get('source')), ver=getattr(m, 'VERIFIED', '')))
        lock.append(dict(lockrow(n, q), kind=q['kind'], pos=pos, perm=perm))
    for q in retired:
        old = {k: mine[q['id']][k] for k in ('kind', 'pos', 'perm')} if q['id'] in mine else {}
        lock.append(dict(lockrow(n, q), **old, retired=True))
    for r in lock:
        if r['id'] in wording:
            r['_wording'] = True  # read by check_lock, never written to the lock
    return dict(id=n, title=m.TITLE, caseName=m.CASE_NAME, case=m.CASE.strip(), reviewed=reviewed, qs=pub), key, common, lock


def fp(text):
    return hashlib.sha1(text.encode()).hexdigest()[:10]


def lockrow(n, q):
    """id, exam, rev, written answer, and short hashes of the stem and of each option as written (per blank for dd)."""
    opts = [[fp(c) for c in ch] for ch in q['opts']] if q['kind'] == 'dd' else [fp(o) for o in q['opts']]
    return dict(id=q['id'], exam=n, rev=q['rev'], ans=q['ans'], stem=fp(q['stem']), opts=opts)


def text_changes(o, r):
    """(keyed text changed, stem or other option text changed) between the old and new lock rows of one question.
    Keyed text decides what an answer means: the correct options (s, m2, m3), every statement or item (yn, order),
    the correct choice of each blank (dd). The answer letters are equal here (a change needs a rev bump)."""
    k = r['kind']
    if k == 'dd':
        new = {(b, j): h for b, ch in enumerate(r['opts']) for j, h in enumerate(ch)}
        old = {(b, j): h for b, ch in enumerate(o['opts']) for j, h in enumerate(ch)}
        key = {(b, L.index(a)) for b, a in enumerate(r['ans'])}
    else:
        new, old = dict(enumerate(r['opts'])), dict(enumerate(o['opts']))
        key = set(new) if k in ('yn', 'order') else {L.index(c) for c in r['ans']}
    diff = {i for i in new.keys() | old.keys() if new.get(i) != old.get(i)}
    return bool(diff & key), bool(diff - key) or r['stem'] != o['stem']


LOCK_ERRORS = []
LOCK_WARNINGS = []


def read_lock(td):
    """The track's questions.lock.json rows by id ({} before its first build)."""
    path = os.path.join(td, 'questions.lock.json')
    return {r['id']: r for r in json.load(open(path, encoding='utf-8'))} if os.path.isfile(path) else {}


def check_lock(track_id, td, rows):
    """questions.lock.json records every published question: id, exam, rev, answer key, hashes of the stem and of
    each option as written, and its pinned layout (kind, pos = display order, perm = source option shown in each
    slot, per blank for dd). Changing its answer, kind or number of options needs a rev bump; so does changing keyed
    text (text_changes), unless the exam file lists the id in WORDING because the change is wording only. A WORDING
    entry is used once: when the lock already holds its text, --check fails until it is removed. Stem or
    distractor edits only warn. Removing a question needs DROP (retired)."""
    path = os.path.join(td, 'questions.lock.json')
    if not rows and not os.path.isfile(path):
        return  # no questions yet (e.g. an exams/ folder holding only __pycache__): nothing to lock
    old = read_lock(td)
    new = {r['id']: r for r in rows}
    if len(new) != len(rows):
        LOCK_ERRORS.append(f'{track_id}: duplicate question ids')
    accepted, reworded = [], []
    for qid, o in old.items():
        r = new.get(qid)
        if r is None:
            LOCK_ERRORS.append(f'{track_id}: question {qid} disappeared; keep it in place and add its index to DROP to retire it')
        elif o.get('retired') and not r.get('retired'):
            LOCK_ERRORS.append(f'{track_id}: question {qid} was retired; a retired id cannot come back, add a new question instead')
        elif r['ans'] != o['ans'] and r['rev'] <= o['rev']:
            LOCK_ERRORS.append(f'{track_id}: question {qid} answer changed {o["ans"]} -> {r["ans"]}; bump rev (rev={o["rev"] + 1})')
        elif r['rev'] < o['rev']:
            LOCK_ERRORS.append(f'{track_id}: question {qid} rev went down')
        elif ('perm' in o and not r.get('retired') and r['rev'] == o['rev']
              and (r['kind'] != o['kind'] or opt_shape(r['kind'], r['perm']) != opt_shape(o['kind'], o['perm']))):
            LOCK_ERRORS.append(f'{track_id}: question {qid} changed its kind or number of options, so saved answers no longer fit; '
                               f'bump rev (rev={o["rev"] + 1}) and it gets a fresh option order in the same place')
        elif 'opts' in o and not r.get('retired') and r['rev'] == o['rev']:
            keyed, other = text_changes(o, r)
            if r.get('_wording'):
                if keyed or other:
                    accepted.append(qid)
            elif keyed:
                LOCK_ERRORS.append(f'{track_id}: question {qid} changed the text of a correct option (or a statement, item or '
                                   f'correct dropdown choice), so saved answers would be scored against a different question; '
                                   f'bump rev (rev={o["rev"] + 1}) if the meaning changed, or add "{qid}" to WORDING = [...] '
                                   f'in e{r["exam"]}.py if it is wording only (a typo, a clearer phrase)')
            elif other:
                reworded.append(qid)
    if reworded:
        LOCK_WARNINGS.append(f'{track_id}: stem or distractor text changed without a rev bump in {", ".join(reworded)}; '
                             f'fine for wording, but bump rev if the meaning changed')
    for r in rows:
        if not r.get('_wording'):
            continue
        if r['id'] in accepted:
            if not CHECK:
                LOCK_WARNINGS.append(f'{track_id}: wording change of {r["id"]} accepted and recorded in the lock; '
                                     f'remove it from WORDING in e{r["exam"]}.py before committing')
        else:
            (LOCK_ERRORS if CHECK else LOCK_WARNINGS).append(
                f'{track_id}: {r["id"]} is in WORDING in e{r["exam"]}.py but the lock already holds its text; remove it from WORDING')
    nat = lambda i: [int(x) if x.isdigit() else x for x in re.split(r'(\d+)', i)]
    out = sorted(({k: v for k, v in r.items() if not k.startswith('_')} for r in new.values()),
                 key=lambda r: (r['exam'], nat(r['id'])))
    text = '[\n' + ',\n'.join(json.dumps(r, ensure_ascii=False) for r in out) + '\n]\n'
    cur = open(path, encoding='utf-8').read() if os.path.isfile(path) else ''
    if text != cur:
        if CHECK:
            LOCK_ERRORS.append(f'{track_id}: questions.lock.json is out of date; run python3 build.py and commit it')
        elif not LOCK_ERRORS:
            open(path, 'w', encoding='utf-8').write(text)
    return [r['id'] for r in out if r.get('retired')]


SL_BEGIN = '# BEGIN short links: generated by build.py from content/catalog.json, do not edit'
SL_END = '# END short links'
SL_BLOCK = re.compile(r'\n*' + re.escape(SL_BEGIN) + r'.*?' + re.escape(SL_END) + r'\n?', re.S)
# outputs build.py writes into site/, reserved even before the first build creates them
GENERATED_PATHS = {'data', 'lessons', 'p', 'sitemap', 'robots'}


def short_links_file(text, track_ids, site_names):
    """Return _redirects text with one generated block of /<track> -> /p/<track> rules.

    Hand-written rules stay first and unchanged. Raises ValueError naming every track id that is not
    a plain lowercase slug, repeats, or clashes with a site path, a generated output or a hand-written rule.
    """
    hand = SL_BLOCK.sub('', text).rstrip('\n') + '\n'
    reserved = {os.path.splitext(n)[0] for n in site_names} | GENERATED_PATHS
    for line in hand.splitlines():
        if line.strip() and not line.lstrip().startswith('#'):
            reserved.add(line.split()[0].strip('/').split('/')[0])
    bad = []
    for i, c in collections.Counter(track_ids).items():
        if not re.fullmatch(r'[a-z0-9]+(-[a-z0-9]+)*', i):
            bad.append(f'{i!r}: use lowercase letters, digits and single hyphens')
        elif i in reserved:
            bad.append(f'{i!r}: clashes with the site path /{i}')
        elif c > 1:
            bad.append(f'{i!r}: duplicate track id')
    if bad:
        raise ValueError('track ids cannot become short links (badgefier.com/<id>):\n  ' + '\n  '.join(bad))
    rules = ''.join(f'/{i}   /p/{i}   301\n/{i}/   /p/{i}   301\n' for i in track_ids)
    return f'{hand}\n{SL_BEGIN}\n{rules}{SL_END}\n'


def sync_short_links(path, track_ids, check=CHECK):
    """Write the short-link block into site/_redirects; with --check, fail if it is stale instead."""
    text = open(path, encoding='utf-8').read()
    try:
        new = short_links_file(text, track_ids, os.listdir(os.path.dirname(path)))
    except ValueError as e:
        sys.exit(str(e))
    if new != text:
        if check:
            sys.exit('site/_redirects short links are stale: run python3 build.py and commit site/_redirects')
        open(path, 'w', encoding='utf-8').write(new)
    print(f'short links: {len(track_ids)} tracks in site/_redirects')


def main():
    platforms = json.load(open(os.path.join(CONTENT, 'platforms.json'), encoding='utf-8'))
    pids = {p['id'] for p in platforms}
    catalog = json.load(open(os.path.join(CONTENT, 'catalog.json'), encoding='utf-8'))
    domains = set(json.load(open(os.path.join(CONTENT, 'source-domains.json'), encoding='utf-8'))['domains'])
    catalog['site'] = json.load(open(os.path.join(CONTENT, 'site.json'), encoding='utf-8'))
    if catalog['site'].get('url'):
        for k in ('repo', 'contact'):
            if not catalog['site'].get(k):
                print(f'warning: content/site.json "{k}" is empty; set it before publishing (report and takedown links depend on it)')
    sync_short_links(os.path.join(ROOT, 'site', '_redirects'), [t['id'] for t in catalog['tracks']])
    if os.path.isdir(OUT):
        shutil.rmtree(OUT)
    os.makedirs(OUT)

    docs = []
    for dirpath, _, files in sorted(os.walk(os.path.join(CONTENT, 'docs'))):
        for f in sorted(files):
            if f.endswith('.md'):
                docs.append(parse_doc(os.path.join(dirpath, f), pids))
    ids = [d['id'] for d in docs]
    dup = [i for i, c in collections.Counter(ids).items() if c > 1]
    if dup:
        sys.exit(f'duplicate doc ids: {dup}')
    json.dump(docs, open(os.path.join(OUT, 'docs.json'), 'w', encoding='utf-8'), ensure_ascii=False)
    all_tags = {t for d in docs for s in d['sections'] for t in s['tags']}
    print(f'docs: {len(docs)} docs, {sum(len(d["sections"]) for d in docs)} sections, {len(all_tags)} tags')

    for t in catalog['tracks']:
        td = os.path.join(CONTENT, 'tracks', t['id'])
        t.setdefault('facts', [])
        t['exams'] = []
        t['status'] = 'planned'
        if os.path.isfile(os.path.join(td, 'track.json')):
            t.update(json.load(open(os.path.join(td, 'track.json'), encoding='utf-8')))
        if os.path.isfile(os.path.join(td, 'tips.md')):
            t['tips'] = MD(open(os.path.join(td, 'tips.md'), encoding='utf-8').read())
        ed = os.path.join(td, 'exams')
        if os.path.isdir(ed):
            os.makedirs(os.path.join(OUT, t['id']), exist_ok=True)
            lockrows, pins = [], read_lock(td)
            for n in sorted(int(f[1:-3]) for f in os.listdir(ed) if re.match(r'e\d+\.py$', f)):
                pub, key, common, lk = build_exam(ed, n, domains, pins)
                lockrows += lk
                json.dump(pub, open(os.path.join(OUT, t['id'], f'exam{n}.json'), 'w', encoding='utf-8'), ensure_ascii=False)
                json.dump(key, open(os.path.join(OUT, t['id'], f'key{n}.json'), 'w', encoding='utf-8'), ensure_ascii=False)
                t['exams'].append(dict(n=n, title=pub['title'], caseName=pub['caseName'], count=len(pub['qs']), reviewed=pub['reviewed']))
                vers = [k['ver'] for k in key if k.get('ver')]
                if vers:
                    t['verified'] = max([t.get('verified', '')] + vers)
            t['retired'] = check_lock(t['id'], td, lockrows)
            t['topics'], t['topicDomain'] = common.TOPICS, common.DOMAIN
            t['status'] = 'ready' if t['exams'] else 'planned'
            missing = [k for k in t['topics'] if not set(t.get('topicTags', {}).get(k, [])) & all_tags]
            if missing:
                print(f'  warning: {t["id"]} topics with no matching doc sections: {missing}')
        print(f"track {t['id']}: {t['status']}, {len(t['exams'])} exams")
    # interactive lessons: content/lessons/<id>/lesson.json + lesson.js -> catalog.lessons + site/lessons/<id>.js
    lessons, LOUT = [], os.path.join(ROOT, 'site', 'lessons')
    if os.path.isdir(LOUT):
        shutil.rmtree(LOUT)
    os.makedirs(LOUT)
    ldir = os.path.join(CONTENT, 'lessons')
    for lid in sorted(os.listdir(ldir)) if os.path.isdir(ldir) else []:
        meta_p, js_p = os.path.join(ldir, lid, 'lesson.json'), os.path.join(ldir, lid, 'lesson.js')
        if not (os.path.isfile(meta_p) and os.path.isfile(js_p)):
            sys.exit(f'lesson {lid}: needs lesson.json and lesson.js')
        meta = json.load(open(meta_p, encoding='utf-8'))
        for k in ('title', 'platform', 'summary', 'tags', 'challenges', 'takeaways'):
            if not meta.get(k):
                sys.exit(f'lesson {lid}: lesson.json needs a non-empty "{k}"')
        if meta['platform'] not in pids:
            sys.exit(f"lesson {lid}: unknown platform {meta['platform']}")
        js = open(js_p, encoding='utf-8').read()
        if f"Badgefier.lesson('{lid}'" not in js:
            sys.exit(f"lesson {lid}: lesson.js must call Badgefier.lesson('{lid}', ctx => ...)")
        for ch in meta['challenges']:
            if not ch.get('id') or not ch.get('text') or not (ch.get('auto') or ch.get('answer')):
                sys.exit(f'lesson {lid}: each challenge needs id, text and either "auto": true or an "answer" list')
            if ch.get('auto') and f"reached('{ch['id']}')" not in js:
                sys.exit(f"lesson {lid}: auto challenge {ch['id']} is never reached; call ctx.reached('{ch['id']}') in lesson.js")
        if not meta.get('verified'):
            print(f'  warning: lesson {lid} has no "verified": "YYYY-MM"')
        unknown = [t for t in meta['tags'] if t not in all_tags]
        if unknown:
            print(f'  warning: lesson {lid} tags not used by any doc section: {unknown}')
        shutil.copy(js_p, os.path.join(LOUT, f'{lid}.js'))
        lessons.append(dict(id=lid, **meta))
    catalog['lessons'] = lessons
    print(f'lessons: {len(lessons)}')
    catalog['platforms'] = platforms
    json.dump(catalog, open(os.path.join(OUT, 'catalog.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    static_pages(catalog, docs, lessons)


PAGE = '''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} · Badgefier</title><meta name="description" content="{desc}">{canon}{og}
<style>
@font-face{{font-family:Inter;font-weight:400;font-display:swap;src:url(../fonts/inter-latin-400-normal.woff2) format("woff2")}}
@font-face{{font-family:"Space Grotesk";font-weight:600;font-display:swap;src:url(../fonts/space-grotesk-latin-600-normal.woff2) format("woff2")}}
@font-face{{font-family:"JetBrains Mono";font-weight:400;font-display:swap;src:url(../fonts/jetbrains-mono-latin-400-normal.woff2) format("woff2")}}
:root{{color-scheme:dark;--bg:#171a20;--card:#1e222a;--line:#2a2f38;--ink:#e8eaed;--mute:#9aa4ae;--acc:#f2c14e}}
body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.6 Inter,system-ui,sans-serif}}
main{{max-width:820px;margin:0 auto;padding:28px 20px 60px}}a{{color:var(--acc)}}
h1{{font:600 34px/1.15 "Space Grotesk",system-ui,sans-serif;margin:8px 0 10px}}h2{{font:600 22px/1.25 "Space Grotesk",system-ui,sans-serif;margin:34px 0 8px}}
.top{{display:flex;justify-content:space-between;gap:12px;align-items:center;font-size:14px}}.mute{{color:var(--mute);font-size:14px}}
.key{{border-left:3px solid var(--acc);background:var(--card);padding:8px 14px;border-radius:0 10px 10px 0}}
.cta{{display:inline-block;margin:14px 0;padding:10px 16px;border-radius:10px;background:var(--acc);color:#171a20;font-weight:600;text-decoration:none}}
pre{{background:#0e1014;padding:12px;border-radius:10px;overflow:auto}}code{{font-family:"JetBrains Mono",ui-monospace,monospace;font-size:.92em}}
table{{border-collapse:collapse}}td,th{{border:1px solid var(--line);padding:4px 8px}}
footer{{margin-top:40px;font-size:13px;color:var(--mute)}}
</style>{theme}</head><body><main>
<div class="top"><a href="../index.html">Badgefier</a><span class="mute">{crumb}</span></div>
{body}
<footer><a href="../index.html#about">About</a> · Badgefier is an open community project for learning purposes only. Not affiliated with any certification vendor. Original, unofficial study material; exam dumps and real exam content are strictly forbidden. Content is CC BY-SA 4.0. Not affiliated with or endorsed by Anthropic, Microsoft, AWS, Google or Databricks; product names are trademarks of their owners.</footer>
</main></body></html>
'''


def static_pages(catalog, docs, lessons):
    """One plain HTML page per track, doc and lesson, so search engines and link previews can read them."""
    out = os.path.join(ROOT, 'site', 'p')
    if os.path.isdir(out):
        shutil.rmtree(out)
    os.makedirs(out)
    esc = lambda x: (x or '').replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;').replace('"', '&quot;')
    base = (catalog['site'].get('url') or '').rstrip('/')
    pname = {p['id']: p['name'] for p in catalog['platforms']}
    urls = []
    src = open(os.path.join(ROOT, 'site', 'index.html'), encoding='utf-8').read()
    m = re.search(r'const BR=(\{.*?\});', src)
    BR = json.loads(re.sub(r'(\w+):\[', r'"\1":[', m.group(1)).replace("'", '"')) if m else {}
    ptheme = {p['id']: p['theme'] for p in catalog['platforms']}

    def palette(theme):
        """The app's colours for a track or platform theme (BR in site/index.html)."""
        b = BR.get(theme or '')
        return f'\n<style>:root{{--bg:{b[0]};--card:{b[1]}55;--line:{b[1]};--ink:{b[3]};--mute:{b[4]};--acc:{b[2]}}}.cta{{color:{b[0]}}}</style>' if b else ''

    def write(name, title, desc, crumb, body, img='og.png', alt=None, theme=None):
        """img: path under site/ of the 1200x630 preview (tools/og_images.py); falls back to og.png."""
        if not os.path.exists(os.path.join(ROOT, 'site', img)):
            img = 'og.png'
        canon = f'<link rel="canonical" href="{base}/p/{name}">' if base else ''
        og = (f'\n<meta property="og:type" content="article"><meta property="og:site_name" content="Badgefier"><meta property="og:url" content="{base}/p/{name}">'
              f'<meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}">'
              f'<meta property="og:image" content="{base}/{img}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">'
              f'<meta property="og:image:alt" content="{esc(alt or title)}"><meta name="twitter:card" content="summary_large_image">') if base else ''
        open(os.path.join(out, name), 'w', encoding='utf-8').write(PAGE.format(title=esc(title), desc=esc(desc), canon=canon, og=og, theme=palette(theme), crumb=esc(crumb), body=body))
        urls.append(f'p/{name}')

    VENDOR_PLATFORMS = {'microsoft': ['microsoft-fabric', 'azure', 'power-bi'], 'aws': ['aws'], 'gcp': ['gcp'], 'databricks': ['databricks'], 'anthropic': ['anthropic']}
    plats = lambda t: t.get('docPlatforms') or VENDOR_PLATFORMS.get(t['vendor'], []) + ['general']
    tracks_for = lambda tags, plat: [t for t in catalog['tracks'] if plat in plats(t)
                                     and set(tags) & set(sum((t.get('topicTags') or {}).values(), []) + (t.get('docTags') or []))]
    for d in docs:
        tags = sorted({x for s in d['sections'] for x in s['tags']})
        secs = ''.join(f'<h2 id="{s["id"]}">{esc(s["title"])}</h2>' + (f'<div class="key">{s["key"]}</div>' if s.get('key') else '') + s['body'] for s in d['sections'])
        ex = tracks_for(tags, d['platform'])
        body = (f'<p class="mute">{esc(pname.get(d["platform"], d["platform"]))}' + (f' · last verified {esc(d.get("verified"))}' if d.get('verified') else '') + '</p>'
                f'<h1>{esc(d["title"])}</h1>{d["lead"]}<a class="cta" href="../index.html#doc-{d["id"]}">Open in Badgefier</a>'
                + (f'<p class="mute">Used by: ' + ', '.join(f'<a href="{t["id"]}.html">{esc(t["code"])}</a>' for t in ex) + '</p>' if ex else '') + secs)
        write(f'doc-{d["id"]}.html', d['title'], d['summary'], 'Docs library', body, 'og/docs.jpg', theme=ptheme.get(d['platform']))
    for l in lessons:
        ch = ''.join(f'<li>{esc(c["text"])}</li>' for c in l['challenges'])
        tk = ''.join(f'<li>{MD(x)[3:-4]}</li>' for x in l['takeaways'])
        ex = tracks_for(l['tags'], l['platform'])
        body = (f'<p class="mute">{esc(pname.get(l["platform"], l["platform"]))} · interactive lesson</p><h1>{esc(l["title"])}</h1><p>{esc(l["summary"])}</p>'
                f'<a class="cta" href="../index.html#lesson-{l["id"]}">Open the interactive lesson</a><h2>Objectives</h2><ul>{ch}</ul><h2>Exam takeaways</h2><ul>{tk}</ul>'
                + (f'<p class="mute">Exams: ' + ', '.join(f'<a href="{t["id"]}.html">{esc(t["code"])}</a>' for t in ex) + '</p>' if ex else ''))
        write(f'lesson-{l["id"]}.html', l['title'], l['summary'], 'Interactive lessons', body, 'og/docs.jpg', theme=ptheme.get(l['platform']))
    n_docs = len(urls)
    vname = {v['id']: v['name'] for v in catalog['vendors']}
    sec_by_tag = {}
    for d in docs:
        for sct in d['sections']:
            for tg in sct['tags']:
                sec_by_tag.setdefault(tg, []).append((d, sct))
    for t in catalog['tracks']:
        ready = t.get('status') == 'ready' and t.get('exams')
        vn = vname.get(t['vendor'], t['vendor'])
        tags = set(sum((t.get('topicTags') or {}).values(), []) + (t.get('docTags') or []))
        nq = sum(e.get('count', 0) for e in t.get('exams') or [])
        if ready:
            desc = f'Free practice for the {vn} {t["code"]} exam: {len(t["exams"])} practice exams ({nq} questions) with full review, study packs from your mistakes and spaced repetition.'
            cta = f'<a class="cta" href="../index.html#{t["id"]}">Start practicing</a>'
        else:
            desc = f'{vn} {t["code"]} {t["name"]}: practice exams are coming soon. Badgefier is open source and open for contribution.'
            repo = catalog['site'].get('repo')
            cta = (f'<a class="cta" href="../index.html#{t["id"]}">Open in Badgefier</a> ' +
                   (f'<a href="{esc(repo)}/blob/main/CONTRIBUTING.md">Help write the questions</a>' if repo else ''))
        facts = ''.join(f'<li>{esc(f)}</li>' for f in t.get('facts') or [])
        guide = (f'<p class="mute">Official exam guide: <a href="{esc(t.get("guideUrl") or t["outline"])}">{esc(t.get("guideUrl") or t["outline"])}</a>'
                 + (f' · updated {esc(t["guideUpdated"])}' if t.get('guideUpdated') else '')
                 + (f' · our questions last reviewed {esc(t["verified"])}' if t.get('verified') else '') + '</p>') if t.get('outline') else ''
        exams = ''.join(f'<li><a href="../index.html#{t["id"]}-exam-{e["n"]}">{esc(e["title"])}</a> · {e.get("count", 0)} questions'
                        + (f' · case study: {esc(e["caseName"])}' if e.get('caseName') else '')
                        + (f' · reviewed by a person ({esc(e["reviewed"])}): answers checked against public docs' if e.get('reviewed') else ' · not yet reviewed by a person')
                        + '</li>' for e in t.get('exams') or [])
        dw = t.get('domainWeights') or {}
        doms = ''.join(f'<tr><td>{esc(v)}</td>' + (f'<td>{dw.get(k, "")}%</td>' if dw else '') + '</tr>' for k, v in (t.get('domains') or {}).items())
        dmap = {}
        for tg in sorted(tags):
            for d, sct in sec_by_tag.get(tg, []):
                if d['platform'] not in plats(t):
                    continue
                dmap.setdefault(d['id'], [d, set()])[1].add(sct['id'])
        dl = ''.join(f'<li><a href="doc-{d["id"]}.html">{esc(d["title"])}</a> <span class="mute">({len(ss)} sections)</span></li>'
                     for d, ss in sorted(dmap.values(), key=lambda x: -len(x[1])))
        ll = ''.join(f'<li><a href="lesson-{l["id"]}.html">{esc(l["title"])}</a></li>' for l in lessons if tags & set(l['tags']))
        exp = ' · experimental' if t['vendor'] == 'anthropic' else ''
        body = (f'<p class="mute">{esc(vn)} · {esc(t["level"])}{exp}</p><h1>{esc(t["code"])}: {esc(t["name"])}</h1><p>{esc(desc)}</p>{cta}'
                + (f'<h2>About the exam</h2><ul>{facts}</ul>' if facts else '') + guide
                + (f'<h2>Practice exams</h2><ul>{exams}</ul>' if exams else '')
                + (f'<h2>Exam domains</h2><table>{doms}</table>' if doms else '')
                + (f'<h2>Study docs</h2><ul>{dl}</ul>' if dl else '')
                + (f'<h2>Interactive lessons</h2><ul>{ll}</ul>' if ll else ''))
        title = f'{t["code"]} practice exams · {t["name"]}' if ready else f'{t["code"]} · {t["name"]}'
        write(f'{t["id"]}.html', title, desc, vn, body, f'og/vendor-{t["vendor"]}.jpg', f'{vn} certification practice on Badgefier', t.get('theme'))
    by_v = {}
    for t in catalog['tracks']:
        by_v.setdefault(t['vendor'], []).append(t)
    tl = ''.join(f'<h3>{esc(vname.get(v, v))}</h3><ul>' + ''.join(
        f'<li><a href="{t["id"]}.html">{esc(t["code"])}</a> {esc(t["name"])}' + (' <span class="mute">· practice exams</span>' if t.get('status') == 'ready' else '') + '</li>'
        for t in ts) + '</ul>' for v, ts in by_v.items())
    dl = ''.join(f'<li><a href="{u[2:]}">{esc(u[2:-5])}</a></li>' for u in urls[:n_docs])
    write('index.html', 'Certifications, docs and lessons', 'Every certification, doc and interactive lesson on Badgefier.', 'Index',
          f'<h1>Certifications, docs and lessons</h1><h2>Certifications</h2>{tl}<h2>Docs and lessons</h2><ul>{dl}</ul>')
    if base:
        sm = ''.join(f'<url><loc>{base}/{u}</loc></url>' for u in [''] + urls)
        open(os.path.join(ROOT, 'site', 'sitemap.xml'), 'w').write(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{sm}</urlset>')
        open(os.path.join(ROOT, 'site', 'robots.txt'), 'w').write(f'User-agent: *\nAllow: /\nSitemap: {base}/sitemap.xml\n')
    print(f'static pages: {len(urls)} in site/p/' + ('' if base else ' (set "url" in content/site.json for sitemap.xml)'))


if __name__ == '__main__':
    main()
    for w in LOCK_WARNINGS:
        print(f'warning: {w}')
    if LOCK_ERRORS:
        sys.exit('question lock check failed:\n  ' + '\n  '.join(LOCK_ERRORS))
