// Reviewing attempts: what is shown for records of every age, and what may be written. The screens are compared with
// the current app in tests/web_review.py.
import assert from 'node:assert/strict';
import { test } from 'node:test';
import {
  confAt, createCore, getSt, hist, KEYS, listed, MemoryStorage, openAttempt, openReview, saveReview, scoreAt, secsAt, skipAt, startAgain, tally,
  type Exam, type ExamState, type HistRecord, type Key, type Loader, type Question, type Review, type Track,
} from '../../src/lib/core/index.ts';

const TR: Track = { id: 'dp700', status: 'ready', exams: [{ n: 1 }], domains: { 1: 'A', 2: 'B' }, topicDomain: { a: 1, b: 2 }, topics: { a: 'Loading', b: 'Security' }, timeLimitMin: 100 };
const q = (n: number, o: Partial<Question> = {}): Question => ({ n, id: `e1q${n}`, rev: 1, kind: 's', stem: `Stem ${n}`, opts: ['a', 'b', 'c', 'd'], ...o });
const EX: Exam = { title: 'Practice Exam 1', qs: [q(1), q(2, { rev: 2 }), q(3), q(4)] };
const KEY = [1, 2, 3, 4].map(n => ({ n, id: `e1q${n}`, ans: 'A', t: n < 3 ? 'a' : 'b', d: 1, expl: `Because ${n}` })) as Key[];
const done = (o: Partial<ExamState> = {}): ExamState => ({ ans: { e1q1: 'A', e1q2: 'A', e1q3: 'B' }, flag: { e1q3: true }, conf: { e1q1: 's', e1q2: 'u', e1q3: 's' }, rv: { e1q1: 1, e1q2: 2, e1q3: 1 }, left: 5000, done: true, ...o });
const rec = (o: Partial<HistRecord> = {}): HistRecord => ({ n: 1, date: '2026-11-01', score: 3, count: 4, secs: 100, topics: { a: [2, 2] }, wrong: [], qr: [['e1q1', 1, 'a', 1], ['e1q2', 1, 'a', 0.5], ['e1q3', 1, 'b', 0], ['e1q4', 1, 'b', 1]], ...o } as HistRecord);

function setup(st: ExamState | null, records: HistRecord[] = []) {
  const storage = new MemoryStorage(), load = { onExam: () => {} };
  const loader: Loader = {
    exam: () => { load.onExam(); return Promise.resolve(EX); }, key: () => Promise.resolve(KEY),
    archive: () => Promise.resolve({ 'e1q2@1': { q: q(2, { stem: 'Old stem' }), k: { ...KEY[1]!, ans: 'C' } } } as never), docs: () => Promise.resolve([]),
  };
  const core = createCore({ storage, tracks: [TR], loader, now: () => 1000, log: () => {} });
  if (st) core.s.set(KEYS.examState('dp700', 1), st);
  if (records.length) core.s.set(KEYS.hist('dp700'), records);
  return { core, load, dump: () => storage.dump() };
}
const review = async (o: Partial<ExamState>, records: HistRecord[]): Promise<Review> => (await openReview(setup(done(o), records).core, TR, 1))!;

test('an unfinished exam has no review', async () => {
  const { core, dump } = setup(done({ done: false })), was = dump();
  assert.equal(await openReview(core, TR, 1), null);
  assert.deepStrictEqual(dump(), was);
});

test('a finished exam without its record is recorded once', async () => {
  const { core } = setup(done());
  const a = (await openReview(core, TR, 1))!, b = (await openReview(core, TR, 1))!;
  assert.equal(hist(core.s, 'dp700').length, 1);
  assert.deepStrictEqual([a.ai, tally(a).score, tally(a).pct], [1, 2, 50]);
  assert.deepStrictEqual(tally(b), tally(a));
});

test('an exam recorded by another tab while this one loads is not recorded again', async () => {
  const { core, load } = setup(done());
  load.onExam = () => { core.s.set(KEYS.examState('dp700', 1), done({ recorded: true })); core.s.set(KEYS.hist('dp700'), [rec()]); };
  await openReview(core, TR, 1);
  assert.equal(hist(core.s, 'dp700').length, 1);
});

test('an exam started again while the review loads has no review and stays as it is', async () => {
  const { core, load } = setup(done()), now = done({ done: false, ans: { e1q1: 'C' } });
  load.onExam = () => { core.s.set(KEYS.examState('dp700', 1), now); };
  assert.equal(await openReview(core, TR, 1), null);
  assert.deepStrictEqual([core.s.get(KEYS.examState('dp700', 1)), hist(core.s, 'dp700').length], [now, 0]);
});

test('scores come from the record, question by question and in total', async () => {
  const r = await review({ recorded: true }, [rec({ score: 2.4 })]);
  assert.deepStrictEqual(r.ex.qs.map((_, i) => scoreAt(r, i)), [1, 0.5, 0, 1]);
  assert.deepStrictEqual([tally(r).score, tally(r).pct, r.ex.qs[1]!.stem, r.ex.qs[1]!.old, r.diff!.upd], [2.4, 60, 'Old stem', 'upd', 1]);
  assert.deepStrictEqual(tally(r).dom, { 1: [1.5, 2], 2: [1, 2] });
});

test('a record without its questions is scored now, leaving out a question that changed', async () => {
  const r = await review({ recorded: true, rv: { e1q1: 1, e1q2: 1, e1q3: 1 } }, [rec({ qr: undefined })]), y = tally(r);
  assert.deepStrictEqual([r.fix, y.score, y.count, y.skipped, y.blank], [null, 1, 3, 1, 1]);
  assert.deepStrictEqual(r.ex.qs.map((_, i) => skipAt(r, i)), [false, true, false, false]);
});

test('attempts: the latest is the review, an earlier one is read-only, one without questions is a summary', async () => {
  const { core, dump } = setup(done({ recorded: true }), [rec({ qr: undefined }), rec({ a: { e1q1: 'D' }, cf: { e1q1: 'u' } }), rec()]), was = dump();
  assert.deepStrictEqual(await openAttempt(core, TR, 3), { latest: 1 });
  assert.ok('summary' in (await openAttempt(core, TR, 1))!);
  assert.equal(await openAttempt(core, TR, 4), null);
  assert.equal(await openAttempt(core, TR, 0), null);
  const x = (await openAttempt(core, TR, 2)) as { review: Review };
  assert.deepStrictEqual([x.review.att, x.review.st.ans, x.review.atts.map(a => a.i)], [true, { e1q1: 'D' }, [1, 2, 3]]);
  saveReview(core, x.review, { seenSummary: true, caseOpen: false });
  assert.deepStrictEqual(dump(), was);
});

test('the latest attempt has its own page once the exam is started again', async () => {
  const { core } = setup(done({ done: false }), [rec()]);
  assert.ok('review' in (await openAttempt(core, TR, 1))!);
});

test('an old review page never writes over an exam in progress', async () => {
  const { core } = setup(done({ recorded: true }), [rec()]), r = (await openReview(core, TR, 1))!;
  await startAgain(core, TR, 1);
  assert.deepStrictEqual([getSt(core.s, TR, 1).done, hist(core.s, 'dp700').length], [false, 1]);
  const now = { ...getSt(core.s, TR, 1), ans: { e1q1: 'B' } };
  core.s.set(KEYS.examState('dp700', 1), now);
  saveReview(core, r, { seenSummary: true });
  await startAgain(core, TR, 1);
  assert.deepStrictEqual(core.s.get(KEYS.examState('dp700', 1)), now);
});

test('an old review page never marks a later attempt as seen', async () => {
  const { core } = setup(done({ recorded: true }), [rec()]), r = (await openReview(core, TR, 1))!;
  core.s.set(KEYS.hist('dp700'), [rec(), rec()]);
  saveReview(core, r, { seenSummary: true });
  assert.equal(core.s.get<ExamState>(KEYS.examState('dp700', 1))!.seenSummary, undefined);
});

test('a retake that storage does not keep is reported', async () => {
  const { core } = setup(done({ recorded: true }), [rec()]);
  assert.equal(await startAgain(core, TR, 1), true);
  core.s.set(KEYS.examState('dp700', 1), done({ recorded: true }));
  core.s.raw!.setItem = () => { throw new Error('full'); };
  assert.equal(await startAgain(core, TR, 1), false);
});

test('a record none of whose questions is left shows the current exam in the review, a summary as an attempt', async () => {
  for (const qr of [[], [['e1q99', 1, 'a', 1]]] as HistRecord['qr'][]) {
    const { core } = setup(done({ recorded: true }), [rec({ qr }), rec({ qr })]);
    assert.deepStrictEqual([(await openReview(core, TR, 1))!.ex.qs.length, 'summary' in (await openAttempt(core, TR, 1))!], [4, true]);
  }
});

test('starting again records a finished exam that had no record', async () => {
  const { core } = setup(done());
  await startAgain(core, TR, 1);
  assert.equal(hist(core.s, 'dp700').length, 1);
});

test('time per question: by id, by the number shown when it was answered, or both', async () => {
  const r = await review({ recorded: true, qt: { 1: 40, e1q2: 7, 2: 5, 9: 99 } }, [rec()]);
  assert.deepStrictEqual(r.ex.qs.map((_, i) => secsAt(r, i)), [40, 12, 0, 0]);
  // a question without any copy is left out: the numbers still follow the exam as it was
  const gone = rec({ qr: [['e1q99', 1, 'a', 1], ['e1q1', 1, 'a', 1], ['e1q3', 1, 'b', 1]] }), g = await review({ recorded: true, qt: { 1: 5, 2: 6, 3: 7 } }, [gone]);
  assert.deepStrictEqual(g.ex.qs.map((x, i) => [x.id, x.n, secsAt(g, i)]), [['e1q1', 1, 6], ['e1q3', 2, 7]]);
});

test('saved values that are not what they should be count as missing', async () => {
  const r = await review({ recorded: true, conf: { e1q1: '<b>' as never }, qt: { e1q1: '<b>' as never } }, [rec({ score: '<b>' as never, count: '<b>' as never })]);
  assert.deepStrictEqual([confAt(r, 0), secsAt(r, 0), tally(r).score, tally(r).count, tally(r).pct], [null, 0, 0, 0, 0]);
});

test('filters and search', async () => {
  const r = await review({ recorded: true }, [rec()]);
  const f = (x: Parameters<typeof listed>[1], s = '') => listed(r, x, s);
  assert.deepStrictEqual([f('all'), f('wrong'), f('sw'), f('uw'), f('ur'), f('flag')], [[0, 1, 2, 3], [1, 2], [2], [1], [], [2]]);
  assert.deepStrictEqual([f('all', ' SECURITY  because '), f('all', 'stem 3'), f('wrong', 'old'), f('all', 'nothing')], [[2, 3], [2], [1], []]);
});
