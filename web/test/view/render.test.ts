// The question component and the share card against a recorded copy (render.json, from the first
// version of the app): same HTML for every kind, answer and language, same canvas calls.
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { test } from 'node:test';
import type { Key, Question } from '../../src/lib/core/types.ts';
import type { Lang } from '../../src/lib/i18n.ts';
import { inline, md } from '../../src/lib/md.ts';
import { bodyHtml, caseBox, moveItem, nowBox, pick, renderQuestion, setAt, stemHtml, whyBox, type FullKey, type QuestionCtx, type StudyLinks } from '../../src/lib/question.ts';
import { roomRoute } from '../../src/lib/routes.ts';
import { paintShare, type ShareResult, type ShareTrack } from '../../src/lib/share-card.ts';

type Rendered = { body: [number, string, boolean, string, string][]; why: [number, string, number | null, string][]; cases: [number, boolean, boolean | null, string][]; now: [number, string][] };
interface Fixture {
  questions: { q: Question; k: FullKey }[]; case: { case: string; caseName: string }; href: string; repo: string;
  track: QuestionCtx['tr']; study: StudyLinks; en: Rendered; pt: Rendered;
  md: [string, string, string][]; pick: [string, string, string, string][]; share: { track: ShareTrack; o: ShareResult; calls: unknown[][] }[];
}
// Recorded with that version's #doc- and #lesson- links; the site's are paths.
const text = readFileSync(new URL('./render.json', import.meta.url), 'utf8')
  .replace(/#doc-([a-z0-9-]+?)--([a-z0-9-]+)/g, '/docs/$1/#$2').replace(/#lesson-([a-z0-9-]+)/g, '/lessons/$1/');
const F = JSON.parse(text) as Fixture, Q = F.questions;
const ctx = (lang: Lang): QuestionCtx => ({ tr: F.track, n: 1, lang, study: F.study, repo: F.repo, href: F.href });
const ex = { ...F.case, qs: Q.map(x => x.q) };

for (const lang of ['en', 'pt'] as const) {
  const c = ctx(lang), R = F[lang];
  test(`question HTML equals the recorded one (${lang})`, () => {
    const seen = new Set<string>();
    for (const [i, a, reveal, stem, body] of R.body) {
      const { q, k } = Q[i]!, v = { q, k: reveal ? k : null, a, reveal };
      assert.equal(stemHtml(v), stem, `stem ${q.kind} "${a}" ${reveal}`);
      assert.equal(bodyHtml(v, c), body, `body ${q.kind} "${a}" ${reveal}`);
      seen.add(`${q.kind}:${reveal}`);
    }
    assert.equal(seen.size, 12, 'every kind, before and after the answer is shown');
    for (const [i, a, score, html] of R.why) assert.equal(whyBox({ ...Q[i]!, a, score }, c), html, `why ${i} "${a}" ${score}`);
    for (const [i, html] of R.now) assert.equal(nowBox({ e: 1, ex: { title: '', qs: [] }, ...Q[i]! }, c), html, `now ${i}`);
    for (const [tab, caseOpen, own, html] of R.cases) {
      const q = own === null ? Q[1]!.q : own ? { ...Q[0]!.q, cs: '**Old.** text', cn: 'Older' } : Q[0]!.q;
      assert.equal(caseBox({ q, a: '', ex, tab, caseOpen }, c), html, `case tab ${tab}`);
    }
  });
}

test('the fixture has study and lesson links, and they are the new paths', () => {
  const s = Object.values(F.study);
  assert.ok(s.some(x => x.s.length) && s.some(x => x.l.length));
  assert.ok(!text.includes('#doc-') && !text.includes('#lesson-'));
});

test('markdown and choosing options equal the recorded results', () => {
  for (const [s, m, i] of F.md) { assert.equal(md(s), m); assert.equal(inline(s), i); }
  for (const [kind, a, o, want] of F.pick) assert.equal(pick({ kind: kind as Question['kind'] }, a, o), want, `${kind} ${a}+${o}`);
});

test('share card makes the same canvas calls as recorded', () => {
  for (const { track, o, calls } of F.share) {
    const got: unknown[][] = [];
    const g = new Proxy({}, { set: (_, k, v) => (got.push([k, v]), true), get: (_, k) => (...a: unknown[]) => { got.push([k, ...a]); } });
    paintShare(g as CanvasRenderingContext2D, track, o, F.repo);
    assert.deepStrictEqual(JSON.parse(JSON.stringify(got)), calls, `${track.id} ${o.pct}%`);
  }
});

test('answers: statements, blanks and order keep the saved format', () => {
  const three = { opts: ['a', 'b', 'c'] };
  assert.equal(setAt(three, '', 1, 'Y'), '-Y-');
  assert.equal(setAt(three, 'YYN', 2, ''), 'YY-');
  assert.equal(moveItem(three, '', 0, 2), 'BCA');
  assert.equal(moveItem(three, 'BCA', 2, 1), 'BAC');
  assert.equal(moveItem(three, 'BC', 0, 1), 'BAC', 'an incomplete saved order starts from the listed one');
});

test('before the answer is shown, the key never reaches the HTML', () => {
  for (const { q, k } of Q) {
    const html = renderQuestion({ q, k: { ...k, expl: 'SECRET' } as Key as FullKey, a: '', ex }, ctx('en'));
    assert.ok(!html.includes('SECRET') && !html.includes('class="why"') && !/ (ok|bad)"/.test(html), q.kind);
  }
});

test('room addresses', () => {
  assert.deepStrictEqual(roomRoute('/dp700/exam/3/'), { track: 'dp700', view: 'exam', n: 3 });
  assert.deepStrictEqual(roomRoute('/dbx-dea/review/s12/'), { track: 'dbx-dea', view: 'review', n: 's12' });
  assert.equal(roomRoute('/dp700/exam/s99999999999999999999/'), null, 'a number too long to be kept exactly');
  assert.deepStrictEqual(roomRoute('/dp700/attempt/7'), { track: 'dp700', view: 'attempt', i: 7 });
  for (const p of ['/dp700/exam/sim/', '/dp700/exam/s0/', '/dp700/exam/0/', '/dp700/exam/s/', '/dp700/attempt/', '/dp700/attempt/s1/', '/dp700/exam/special/', '/dp700/exam/1/x/', '/dp700/'])
    assert.equal(roomRoute(p), null, p);
});
