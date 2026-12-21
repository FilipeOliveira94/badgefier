// Unit tests for behaviour the golden scenarios can't reach: storage failures, rules the app's own flow never
// tells apart, and the saved-key names themselves.
import assert from 'node:assert/strict';
import { test } from 'node:test';
import {
  answered, backupAge, chg, clearChanged, createCore, exportBackup, fresh, getSt, importBackup, KEYS, markBackedUp, MemoryStorage,
  migrate, qk, qScore, readiness, retake, rng, SCHEMA, shuffle, srsAdd, srsAnswer, srsDue, srsNextDue, stampRv, Store,
  type ExamState, type Loader, type Question, type SrsCard, type StorageLike, type Track,
} from '../../src/lib/core/index.ts';

const noData: Loader = { exam: () => Promise.reject(new Error('x')), key: () => Promise.reject(new Error('x')), archive: () => Promise.reject(new Error('x')), docs: () => Promise.resolve([]) };
const TR: Track = { id: 'dp700', status: 'ready', exams: [{ n: 1 }], domains: { 1: 'A' }, topicDomain: { a: 1, b: 2 } };
const core = (storage: StorageLike | null = new MemoryStorage(), now = 1000) =>
  createCore({ storage, tracks: [TR], loader: noData, now: () => now, log: () => {} });
const q = (o: Partial<Question>): Question => ({ n: 1, kind: 's', stem: '', opts: ['a', 'b', 'c', 'd'], ...o });

test('saved keys keep their names (CLAUDE.md "State")', () => {
  assert.deepStrictEqual(
    [KEYS.schema, KEYS.srs, KEYS.lang, KEYS.theme, KEYS.lastBackup, KEYS.pacing, KEYS.conf, KEYS.intro, KEYS.homeFilter, KEYS.homeLevel, KEYS.docsPlatform, KEYS.lessonsPlatform],
    ['bf-schema', 'bf-srs', 'bf-lang', 'bf-theme', 'bf-last-backup', 'bf-pacing', 'bf-conf', 'bf-intro', 'bf-home-filter', 'bf-home-level', 'bf-docs-platform', 'bf-lessons-platform']);
  assert.deepStrictEqual(
    [KEYS.examState('dp700', 3), KEYS.examState('dp700', 's2'), KEYS.hist('dp700'), KEYS.histArchive('dp700', 2), KEYS.sims('dp700'), KEYS.fixed('dp700'), KEYS.bank('dp700'), KEYS.seeded('dp700'), KEYS.lessonDone('x'), KEYS.lessonState('x', 'k')],
    ['dp700-e3', 'dp700-es2', 'dp700-hist', 'dp700-hist-v2', 'dp700-sims', 'dp700-fixed', 'dp700-bank', '_seeded_dp700', 'bf-lesson-x-done', 'bf-lesson-x-k']);
  assert.equal(SCHEMA, 3);
});

test('Store never throws: blocked storage, no storage, corrupt JSON', () => {
  const boom = () => { throw new Error('SecurityError'); };
  const blocked: StorageLike = { get length(): number { return boom(); }, key: boom, getItem: boom, setItem: boom, removeItem: boom };
  for (const s of [new Store(blocked), new Store(null)]) {
    assert.equal(s.get('bf-srs'), null);
    s.set('bf-srs', { a: 1 });
    assert.deepStrictEqual(s.keys(), []);
  }
  const m = new MemoryStorage({ 'bf-srs': '{not json', 'dp700-e1': 'null' });
  const s = new Store(m);
  assert.equal(s.get('bf-srs'), null);
  assert.equal(s.get('missing'), null);
  assert.deepStrictEqual(getSt(s, TR, 1), fresh(TR), 'a null or missing state reads as a fresh one');
  s.set('k', undefined);
  assert.equal(m.getItem('k'), 'undefined', 'same as localStorage.setItem(k, JSON.stringify(undefined))');
});

test('core state functions survive blocked storage', async () => {
  const c = core(null);
  srsAdd(c, 'dp700', 1, 'e1q1', true);
  assert.deepStrictEqual(srsDue(c), []);
  assert.equal(backupAge(c).cls, '');
  assert.match(exportBackup(c), /"keys":\{\}/);
  await migrate(c);
  await assert.rejects(importBackup(c, '{"app":"badgefier","keys":{"a":"1"}}'));
});

test('rev stamps: kept once given, dropped when the answer goes; a changed question is cleared and re-asked', () => {
  const qs = [q({ id: 'a', rev: 2 }), q({ id: 'b' }), q({ id: 'c', rev: 3 })];
  const st: ExamState = { ...fresh(TR), ans: { a: 'A', b: 'B' }, conf: { a: 's' }, rv: { a: 1, c: 3 } };
  stampRv(st, qs);
  assert.deepStrictEqual(st.rv, { a: 1, b: 1 }, 'an existing stamp is kept even when the rev moved on');
  assert.equal(chg(st, qs[0]!), true);
  assert.equal(chg(st, qs[1]!), false);
  assert.equal(clearChanged(st, qs), 1);
  assert.deepStrictEqual([st.ans, st.conf, st.rv, st.chg], [{ b: 'B' }, {}, { b: 1 }, { a: 1 }]);
  assert.equal(qk({ n: 7 }), '7');
});

test('scoring and completeness per kind', () => {
  assert.equal(qScore({ kind: 'm3' }, 'ACE', 'ACB'), 1 / 3);
  assert.equal(qScore({ kind: 'm2' }, 'AC', 'BD'), 0);
  assert.equal(qScore({ kind: 's' }, 'A', undefined), 0);
  assert.equal(qScore({ kind: 'order' }, 'BCA', 'BAC'), 1 / 3);
  assert.equal(answered(q({ kind: 'yn', opts: ['x', 'y'] }), 'Y-'), false);
  assert.equal(answered(q({ kind: 'dd', opts: [['x'], ['y']] }), 'AA'), true);
  assert.equal(answered(q({ kind: 'm2' }), 'A'), false);
});

test('rng: mulberry32 sequence is fixed (simulations depend on it)', () => {
  const r = rng(9001);
  assert.deepStrictEqual([r(), r(), r()], [0.8673377186059952, 0.42265214351937175, 0.5292259221896529]);
  assert.deepStrictEqual(shuffle([1, 2, 3, 4, 5, 6], rng(9001)), [4, 1, 2, 5, 3, 6]);
});

test('review cards: due order, box waits, removal past box 5', () => {
  let now = 0;
  const c = createCore({ storage: new MemoryStorage(), tracks: [TR], loader: noData, now: () => now });
  srsAdd(c, 'dp700', 1, 'a', false);
  srsAdd(c, 'dp700', 's1', 'b', true);
  assert.deepStrictEqual(srsDue(c).map(x => [x.k, x.n]), [['dp700|s1|b', 's1'], ['dp700|1|a', 1]]);
  const card = () => (c.s.get<Record<string, SrsCard>>('bf-srs') || {})['dp700|1|a'], waits: number[] = [];
  // A new card sits in box 1, due at once; each right answer moves it up a box and waits BOX_DAYS[box]: 3, 7, 16,
  // 35 days. (Box 1's 1-day wait is never used: a miss also resets to box 1 due now.) Past box 5 it is removed.
  for (let i = 0; i < 4; i++) { srsAnswer(c, 'dp700|1|a', true); waits.push((card()!.due - now) / 864e5); now = card()!.due; }
  assert.deepStrictEqual(waits, [3, 7, 16, 35]);
  assert.equal(card()!.box, 5);
  srsAnswer(c, 'dp700|1|a', true);
  assert.equal(card(), undefined, 'past box 5 the card is gone');
  srsAnswer(c, 'dp700|s1|b', false);
  assert.deepStrictEqual(c.s.get<Record<string, SrsCard>>('bf-srs')!['dp700|s1|b'], { box: 1, due: now, sw: true }, 'a miss: box 1, due now, still sure-but-wrong');
  assert.equal(srsNextDue(c), now);
});

test('readiness: none without results; Laplace per domain', () => {
  assert.equal(readiness(TR, {}), null);
  const r = readiness(TR, { a: [8, 10], b: [0, 0] })!;
  assert.equal(r.p, (9 / 12 + 1 / 2) / 2);
});

test('import refuses what is not a Badgefier backup and leaves storage alone', async () => {
  const m = new MemoryStorage({ 'bf-lang': '"pt"' }), c = core(m);
  for (const t of ['null', '{"app":"other","keys":{}}', '{"app":"badgefier"}']) await assert.rejects(importBackup(c, t), /not a Badgefier backup/);
  await assert.rejects(importBackup(c, 'not json'), SyntaxError);
  assert.deepStrictEqual(m.dump(), { 'bf-lang': '"pt"' });
});

test('retake keeps the finished attempt and starts fresh; a backup stamps bf-last-backup', async () => {
  const m = new MemoryStorage({ 'dp700-e1': JSON.stringify({ ...fresh(TR), ans: { x: 'A' }, done: true, recorded: true }) }), c = core(m, 5000);
  await retake(c, TR, 1);
  assert.equal(m.getItem('dp700-e1'), JSON.stringify(fresh(TR)));
  assert.equal(m.getItem('dp700-hist'), null, 'already recorded: nothing appended');
  markBackedUp(c);
  assert.equal(m.getItem('bf-last-backup'), '5000');
  srsAdd(c, 'dp700', 1, 'q', false);
  assert.deepStrictEqual(c.s.get('bf-srs'), { 'dp700|1|q': { box: 1, due: 5000, sw: false } });
});

test('backup age: nothing to back up, never, today', () => {
  assert.deepStrictEqual(backupAge(core()), { days: null, has: false, cls: '' });
  assert.deepStrictEqual(backupAge(core(new MemoryStorage({ 'dp700-e1': '{}' }))), { days: null, has: true, cls: 'bk-bad' });
  assert.deepStrictEqual(backupAge(core(new MemoryStorage({ 'bf-last-backup': '999' }))), { days: 0, has: false, cls: 'bk-ok' });
});
