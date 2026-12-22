// Failure paths of taking an exam: stale pages, a second tab, storage that keeps nothing and a key that won't load.
// The normal path is compared with the current app, action by action, in tests/web_room.py.
import assert from 'node:assert/strict';
import { test } from 'node:test';
import {
  createCore, finishTake, fresh, getSt, hist, KEYS, MemoryStorage, openTake, rereadTake, retake, saveTake, sims, srsDue, tickTake,
  type Exam, type ExamState, type Key, type Loader, type Question, type StorageLike, type Track,
} from '../../src/lib/core/index.ts';

const TR: Track = { id: 'dp700', status: 'ready', exams: [{ n: 1 }], domains: { 1: 'A' }, topicDomain: { a: 1 }, simSize: 2 };
const q = (n: number, o: Partial<Question> = {}): Question => ({ n, id: `e1q${n}`, rev: 1, kind: 's', stem: '', opts: ['a', 'b', 'c', 'd'], ...o });
const EX: Exam = { title: 'Practice Exam 1', qs: [q(1), q(2, { rev: 2 }), q(3)] };
const KEY: Key[] = [1, 2, 3].map(n => ({ n, id: `e1q${n}`, ans: 'A', t: 'a', d: 1 }));

function setup(storage: StorageLike | null = new MemoryStorage()) {
  const load = { keys: 0, fail: false };
  const loader: Loader = {
    exam: () => Promise.resolve(EX),
    key: () => { load.keys++; return load.fail ? Promise.reject(new Error('offline')) : Promise.resolve(KEY); },
    archive: () => Promise.resolve({}), docs: () => Promise.resolve([]),
  };
  const tab = () => createCore({ storage, tracks: [TR], loader, now: () => 1000, log: () => {} });
  return { core: tab(), tab, load };
}
const state = (c: ReturnType<typeof setup>['core']) => c.s.get<ExamState>(KEYS.examState('dp700', 1));

test('finishing records one attempt; opening, saving or finishing again writes nothing', async () => {
  const { core, load } = setup(), t = (await openTake(core, TR, 1))!;
  t.st.ans = { e1q1: 'A', e1q2: 'B' };
  assert.equal(saveTake(core, t, 1), 'ok');
  assert.equal(load.keys, 0, 'the answer key must not load while the exam is taken');
  const stale = (await openTake(core, TR, 1))!; // the same exam in another tab
  assert.equal(await finishTake(core, t, 1), 'ok');
  assert.equal(hist(core.s, 'dp700').length, 1);
  assert.equal(srsDue(core).length + Object.keys(core.s.get(KEYS.srs) as object).length > 0, true);
  const after = (core.s.raw as MemoryStorage).dump();
  stale.st.ans.e1q1 = 'D';
  assert.equal(saveTake(core, stale, 0), 'done');
  assert.equal(await finishTake(core, stale, 0), 'done');
  assert.equal(await finishTake(core, t, 1), 'done', 'a second "Mark as complete"');
  assert.equal(rereadTake(core, stale), false);
  assert.equal(await openTake(core, TR, 1), null);
  assert.deepStrictEqual((core.s.raw as MemoryStorage).dump(), after);
});

test('an exam finished while the page was still loading its questions opens as finished', async () => {
  const { core } = setup(), exam = core.load.exam;
  core.load.exam = async (a, b) => { core.s.set(KEYS.examState('dp700', 1), { ...fresh(TR), done: true }); return exam(a, b); };
  assert.equal(await openTake(core, TR, 1), null);
});

test('a page brought back after a retake continues the new attempt', async () => {
  const { core } = setup(), old = (await openTake(core, TR, 1))!;
  old.st.ans = { e1q1: 'A' };
  await finishTake(core, old, 0);
  await retake(core, TR, 1);
  assert.equal(rereadTake(core, old), true);
  assert.deepStrictEqual([old.st.ans, old.st.done], [{}, false]);
});

test('a key that does not load leaves the exam open and unrecorded; trying again records it once', async () => {
  const { core, load } = setup(), t = (await openTake(core, TR, 1))!;
  t.st.ans = { e1q1: 'A' };
  saveTake(core, t, 0);
  load.fail = true;
  await assert.rejects(finishTake(core, t, 0), /offline/);
  assert.deepStrictEqual([t.st.done, state(core)!.done, hist(core.s, 'dp700').length], [false, false, 0]);
  load.fail = false;
  assert.equal(await finishTake(core, t, 0), 'ok');
  assert.equal(hist(core.s, 'dp700').length, 1);
});

test('a record that fails half way leaves the exam open, not marked recorded', async () => {
  const { core } = setup(), t = (await openTake(core, TR, 1))!;
  core.s.set(KEYS.srs, 'corrupt');
  core.s.set(KEYS.hist('dp700'), { length: 0 }); // not a list: adding to it throws
  t.st.ans = { e1q1: 'A', e1q2: 'A', e1q3: 'A' };
  await assert.rejects(finishTake(core, t, 0));
  assert.deepStrictEqual([state(core)!.done, state(core)!.recorded], [false, undefined]);
});

test('blocked or full storage is reported, and the exam stays open', async () => {
  const boom = () => { throw new Error('SecurityError'); };
  const blocked: StorageLike = { get length(): number { return boom(); }, key: boom, getItem: boom, setItem: boom, removeItem: boom };
  for (const s of [blocked, null]) {
    const { core } = setup(s), t = (await openTake(core, TR, 1))!;
    t.st.ans = { e1q1: 'A' };
    assert.equal(saveTake(core, t, 0), 'lost');
    assert.equal(await finishTake(core, t, 0), 'lost');
    assert.equal(t.st.done, false);
    assert.equal(rereadTake(core, t), true);
    assert.deepStrictEqual(t.st.ans, { e1q1: 'A' }, 'answers held by the page are kept');
  }
  // room for the exam's state but not for its history record
  class Full extends MemoryStorage { override setItem(k: string, v: string) { if (k === 'dp700-hist') throw new Error('QuotaExceededError'); super.setItem(k, v); } }
  // or for the record but not for the mark that it is recorded
  class Tight extends MemoryStorage { override setItem(k: string, v: string) { if (k === 'dp700-e1' && v.includes('recorded')) throw new Error('QuotaExceededError'); super.setItem(k, v); } }
  const { core: c2 } = setup(new Tight()), t2 = (await openTake(c2, TR, 1))!;
  assert.equal(await finishTake(c2, t2, 0), 'lost');
  assert.deepStrictEqual([state(c2)!.done, hist(c2.s, 'dp700').length], [false, 0], 'recorded without its mark: the next visit would record it again');
  const { core } = setup(new Full()), t = (await openTake(core, TR, 1))!;
  assert.equal(await finishTake(core, t, 0), 'lost');
  assert.deepStrictEqual([state(core)!.done, state(core)!.recorded], [false, undefined], 'not marked recorded without a record');
});

test('opening clears answers to changed questions; saving stamps revs and the place', async () => {
  const { core } = setup();
  core.s.set(KEYS.examState('dp700', 1), { ...fresh(TR), ans: { e1q1: 'A', e1q2: 'B' }, conf: { e1q2: 's' }, rv: { e1q1: 1, e1q2: 1 } });
  const t = (await openTake(core, TR, 1))!;
  assert.deepStrictEqual([t.st.ans, t.st.conf, t.st.chg], [{ e1q1: 'A' }, {}, { e1q2: 1 }]);
  assert.deepStrictEqual(state(core)!.ans, { e1q1: 'A' }, 'cleared in storage too');
  t.st.ans.e1q2 = 'C';
  saveTake(core, t, 2);
  assert.deepStrictEqual([state(core)!.rv, state(core)!.cur], [{ e1q1: 1, e1q2: 2 }, 2]);
});

test('the clock counts by question id, saves every 10 seconds and stops at zero', () => {
  const st = { ...fresh(TR), left: 11 };
  assert.deepStrictEqual([tickTake(st, EX.qs[0]!), tickTake(st, EX.qs[0]!), tickTake(st, EX.qs[1]!)], [true, false, false]);
  assert.deepStrictEqual([st.left, st.qt], [8, { e1q1: 2, e1q2: 1 }]);
  st.left = 0;
  assert.equal(tickTake(st, EX.qs[1]!), false);
  assert.deepStrictEqual([st.left, st.qt!.e1q2], [0, 2]);
});

test('opening a simulation lists it once', async () => {
  const { core } = setup();
  core.s.set(KEYS.sims('dp700'), [1]);
  for (const n of ['s3', 's3', 's1']) assert.ok(await openTake(core, TR, n));
  assert.deepStrictEqual(sims(core.s, 'dp700'), [1, 3]);
  assert.equal(getSt(core.s, TR, 's3').done, false);
});
