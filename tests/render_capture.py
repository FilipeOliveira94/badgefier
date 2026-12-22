"""Rendering fixtures for the question component and the share card, captured from the current app.

Loads site/index.html in Chromium through tests/golden_capture.py's harness (one added line exposes the app's own
functions) and records the HTML its qBody, ddStem, whyBox, caseBox, nowBox and md return, and every canvas call
drawShare makes, for the questions and answers below, in English and Portuguese. web/test/view/render.test.ts must get
the same output from web/src/lib/question.ts and share-card.ts. Inputs are written here; outputs come only from the app.

Usage (needs requirements-dev.txt and Chromium):
  python3 tests/render_capture.py            # write web/test/view/render.json
  python3 tests/render_capture.py --check    # fail if the app no longer gives the committed output
"""
import argparse, json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import golden_capture as G

OUT = os.path.join(G.ROOT, 'web', 'test', 'view', 'render.json')

CASE = '**Overview.** Contoso runs `x < y` & more.\n- one\n- two **bold**\n**Requirements**\nLine <b>raw</b>\n**Costs.**\nKeep it low.'
NASTY = 'Which <img src=x onerror=alert(1)> is "right" & `a<b`?'
Q = [
    {'q': {'n': 1, 'id': 'e1q1', 'rev': 1, 'kind': 's', 'case': True, 'stem': NASTY + '\n```sql\nselect 1 < 2 -- **no**\n```\nThen what?',
           'opts': ['`A` <i>', 'B **b**', 'C', 'D']},
     'k': {'n': 1, 'id': 'e1q1', 'ans': 'B', 't': 'sec', 'd': 1, 'expl': 'Because **B**.\n- x\n- y', 'why': ['no `a`', 'yes', '', 'no'],
           'src': 'https://learn.microsoft.com/fabric/?a=1&b=2', 'ver': '2026-12', 'specific': True}, 'a': ['', 'B', 'C']},
    {'q': {'n': 2, 'id': 'e1q9', 'rev': 3, 'kind': 'm2', 'stem': 'Which two?', 'opts': ['one', 'two', 'three', 'four', 'five']},
     'k': {'n': 2, 'id': 'e1q9', 'ans': 'AC', 't': 'alm', 'd': 1, 'expl': 'A and C.', 'why': ['w1', 'w2', 'w3', 'w4', 'w5'], 'src': 'https://x.test/'},
     'a': ['', 'A', 'AC', 'AB', 'BD']},
    {'q': {'n': 3, 'id': 'e1q3', 'kind': 'm3', 'stem': 'Which **three**?', 'opts': ['a', 'b', 'c', 'd', 'e', 'f']},
     'k': {'n': 3, 'id': 'e1q3', 'ans': 'ADF', 't': 'load', 'd': 2, 'expl': 'ADF.'}, 'a': ['', 'ADF', 'ADE']},
    {'q': {'n': 4, 'id': 'e1q4', 'rev': 1, 'kind': 'yn', 'stem': 'Yes or no?', 'opts': ['S1 `x`', 'S2', 'S3 <b>']},
     'k': {'n': 4, 'id': 'e1q4', 'ans': 'YNY', 't': 'mon', 'd': 3, 'expl': 'YNY.', 'why': ['1', '2', '3'], 'ver': '2026-01'},
     'a': ['', 'Y--', 'YNY', 'NYN', 'YNN']},
    {'q': {'n': 5, 'id': 'e1q5', 'rev': 1, 'kind': 'order', 'stem': 'Order them.', 'opts': ['`first`', 'second', 'third <', 'fourth']},
     'k': {'n': 5, 'id': 'e1q5', 'ans': 'CADB', 't': 'stream', 'd': 2, 'expl': 'In order.'}, 'a': ['', 'CADB', 'ABCD', 'CABD']},
    {'q': {'n': 6, 'id': 'e1q6', 'rev': 2, 'kind': 'dd', 'stem': 'Complete.\n```python\ndf.{{1}}(x).{{2}}() # <ok>\n```\nand `{{3}}`',
           'opts': [['select', 'pick<'], ['show', 'count', 'len'], ['a', 'b']]},
     'k': {'n': 6, 'id': 'e1q6', 'ans': 'BCA', 't': 'nope', 'd': 2, 'expl': 'Code.', 'src': 'https://y.test/', 'specific': False},
     'a': ['', 'B--', 'BCA', 'ACB']},
]
MD = ['', 'plain', 'a\n\nb', '- x\n- y\nz', '**a** `b` **c**', '```\ncode <x>\n```', '```py\nx = 1\n```\nafter', 'open ``` fence', '<script>alert(1)</script>', "it's \"q\" & r"]
SHARE = [
    {'track': 'dp700', 'o': {'label': 'Practice result · Practice Exam 1', 'pct': 82, 'topics': {'alm': [3, 4], 'sec': [2, 5], 'load': [6.5, 8], 'mon': [3, 3], 'gone': [1, 1]}}},
    {'track': 'dp700', 'o': {'label': 'A very long label that goes on for more than forty-eight characters in all', 'pct': 71, 'topics': {}}},
    {'track': 'aif-c01', 'o': {'label': 'Readiness', 'pct': 40, 'topics': '*'}},
    {'track': 'ccdv-p', 'o': {'label': 'x', 'pct': 0, 'topics': '*'}},
]

RUN = '''({Q, MD, SHARE, CASE}) => {
  const B = window.__bf, V = window.__view, T = B.T(), tr = T.find(x => x.id === 'dp700'), out = {};
  const ex = {title: 'E', caseName: 'Contoso <&>', case: CASE, qs: Q.map(x => x.q)};
  for (const lang of ['en', 'pt']) {
    V.lang(lang);
    const r = out[lang] = {body: [], why: [], cases: [], now: []};
    Q.forEach((x, i) => {
      V.X({tr, n: 1, ex, key: Q.map(y => y.k), DOCS: V.docs, st: {ans: {}, conf: {}, flag: {}}, tab: 0});
      for (const a of x.a) {
        for (const rev of [false, true]) r.body.push([i, a, rev, (x.q.kind === 'dd' ? V.ddStem(x.q, a, x.k, rev) : V.md(x.q.stem)), V.qBody(x.q, a, rev ? x.k : null, rev)]);
        r.why.push([i, a, null, V.whyBox(x.k, x.q, a)], [i, a, .5, V.whyBox(x.k, x.q, a, .5)]);
      }
      r.now.push([i, V.nowBox({now: {q: x.q, k: x.k}})]);
    });
    for (const [tab, open, own] of [[0, true, false], [1, false, false], [9, true, false], [0, true, true]]) {
      V.X({tr, n: 1, ex, st: {}, tab});
      r.cases.push([tab, open, own, V.caseBox(ex, own ? {...Q[0].q, cs: '**Old.** text', cn: 'Older'} : Q[0].q, open)]);
    }
    r.cases.push([0, true, null, V.caseBox(ex, Q[1].q, true)]);
  }
  V.lang('en');
  out.md = MD.map(s => [s, V.md(s), V.inline(s)]);
  out.pick = [];
  for (const kind of ['s', 'm2', 'm3']) for (const a of ['', 'A', 'AB', 'BD', 'ACD']) for (const c of 'ABE') out.pick.push([kind, a, c, V.pick({kind}, a, c)]);
  // every property set and method call on the canvas context, in order
  const get = HTMLCanvasElement.prototype.getContext;
  out.share = SHARE.map(s => {
    const calls = [];
    HTMLCanvasElement.prototype.getContext = () => new Proxy({}, {set: (_, k, v) => (calls.push([k, v]), true), get: (_, k) => (...a) => { calls.push([k, ...a]); }});
    const t = T.find(x => x.id === s.track), o = {...s.o, topics: s.o.topics === '*' ? Object.fromEntries(Object.keys(t.topicDomain).map((k, i) => [k, [i % 4, 4]])) : s.o.topics};
    V.drawShare(t, o);
    return {track: Object.fromEntries(['id', 'code', 'name', 'theme', 'domains', 'topicDomain'].map(k => [k, t[k]])), o, calls};
  });
  HTMLCanvasElement.prototype.getContext = get;
  return JSON.stringify({href: location.href, repo: V.repo, track: {id: tr.id, code: tr.code, topics: tr.topics}, study: Object.fromEntries(Q.map(x => x.k.t).map(t => [t, V.study(tr, t)])), ...out});
}'''


def capture():
    data = json.load(open(os.path.join(G.GOLD, 'data.json')))
    data['catalog']['site'] = {'repo': 'https://github.com/o/r/', 'url': 'https://b.test'}
    data['catalog']['lessons'][0]['title'] = 'L <1>'
    html = G.page_html()
    line = '\nwindow.__bf={'
    assert line in html, 'golden_capture.page_html() changed: __bf line not found'
    # topic links as data, worked out by the app's own matching, so the component is tested on the same links
    html = html.replace(line, "\nwindow.__view={md,inline,qBody,ddStem,whyBox,caseBox,nowBox,pick,drawShare,lang:l=>{LANG=l},X:v=>{X=v},"
                              "docs:null,get repo(){return CAT.site.repo},study:(tr,t)=>({s:secsForTags(window.__view.docs,topicTags(tr,t),tr).slice(0,6)"
                              ".map(({d,s})=>[secLink(d,s),s.title]),l:lessonsFor(topicTags(tr,t)).map(l=>['#lesson-'+l.id,l.title])})};" + line, 1)
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        browser = p.chromium.launch()
        R = G.Run(browser, G.data_files(data), html)
        R.reload()
        R.page.evaluate('async () => { window.__view.docs = await window.__bf.docs(); }')
        got = json.loads(R.page.evaluate(RUN, {'Q': Q, 'MD': MD, 'SHARE': SHARE, 'CASE': CASE}))
        R.close()
        browser.close()
    return {'questions': [{'q': x['q'], 'k': x['k']} for x in Q], 'case': {'case': CASE, 'caseName': 'Contoso <&>'}, **got}


def dump(o):
    j = lambda v: json.dumps(v, ensure_ascii=False, separators=(',', ':'))
    return '{\n' + ',\n'.join(f'{j(k)}:{j(v)}' for k, v in o.items()) + '\n}\n'


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--check', action='store_true', help='fail if the app no longer gives the committed output')
    a = ap.parse_args()
    text = dump(capture())
    if a.check:
        if not os.path.exists(OUT) or open(OUT, encoding='utf-8').read() != text:
            sys.exit('render_capture --check: site/index.html no longer gives web/test/view/render.json')
        print('render_capture: matches web/test/view/render.json')
    else:
        open(OUT, 'w', encoding='utf-8').write(text)
        print('render_capture: wrote web/test/view/render.json')


if __name__ == '__main__':
    main()
