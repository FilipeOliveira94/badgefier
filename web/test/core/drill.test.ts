// Answering outside an exam: what a checked answer saves, cards whose question is gone, and a new simulation's number.
// Whole sessions are compared with the current app in tests/web_progress.py.
import assert from 'node:assert/strict';
import { test } from 'node:test';
import {
  checkDrill, createCore, DAY, drillQuestion, KEYS, MemoryStorage, nextSim, srsDue,
  type DrillItem, type Exam, type Key, type Question, type Track,
} from '../../src/lib/core/index.ts';

const TR: Track = { id: 'dp700', status: 'ready', exams: [{ n: 1 }], domains: { 1: 'A' }, topicDomain: { a: 1 } };
const PLANNED: Track = { id: 'dp600', status: 'soon', exams: [], domains: {} };
const EX: Exam = { title: 'Practice Exam 1', qs: [1, 2].map((n): Question => ({ n, id: `e1q${n}`, rev: 1, kind: 'm2', stem: '', opts: ['a', 'b', 'c', 'd'] })) };
const KEY: Key[] = [1, 2].map(n => ({ n, id: `e1q${n}`, ans: 'AB', t: 'a', d: 1 }));
const NOW = 1000 * DAY;

function setup(srs: unknown) {
  const asked: string[] = [], raw = new MemoryStorage({ [KEYS.srs]: JSON.stringify(srs) });
  const get = <T>(what: string, v: T) => { asked.push(what); return Promise.resolve(v); };
  const core = createCore({
    storage: raw, tracks: [TR, PLANNED], now: () => NOW,
    loader: { exam: (t, n) => get(`${t} exam ${n}`, EX), key: (t, n) => get(`${t} key ${n}`, KEY), archive: () => get('archive', {}), docs: () => get('docs', []) },
  });
  return { core, raw, asked, saved: () => JSON.parse(raw.getItem(KEYS.srs)!) as Record<string, unknown> };
}
const card = (box: number, o = {}) => ({ box, due: 0, sw: false, ...o });

test('a review moves its card up when fully right, back to box 1 otherwise, and removes it after box 5', async () => {
  const { core, saved } = setup({ 'dp700|1|e1q1': card(2, { sw: true }), 'dp700|1|e1q2': card(5) });
  const due = (q: string) => srsDue(core).find(c => c.q === q)!, a = due('e1q1'), b = due('e1q2'), x = (await drillQuestion(core, a))!;
  assert.equal(checkDrill(core, a, x, 'AB'), true);
  assert.deepStrictEqual(saved()['dp700|1|e1q1'], { box: 3, due: NOW + 7 * DAY, sw: true });
  assert.equal(checkDrill(core, a, x, 'A'), false, 'half right is not right');
  assert.deepStrictEqual(saved()['dp700|1|e1q1'], { box: 1, due: NOW, sw: true });
  assert.equal(checkDrill(core, b, (await drillQuestion(core, b))!, 'AB'), true);
  assert.deepStrictEqual(Object.keys(saved()), ['dp700|1|e1q1']);
});

test('a quiz question joins the reviews only when missed', async () => {
  const { core, raw, saved } = setup({}), it: DrillItem = { tid: 'dp700', n: 1, q: 'e1q2', topic: 'a' }, x = (await drillQuestion(core, it))!, before = raw.dump();
  assert.equal(checkDrill(core, it, x, 'AB'), true);
  assert.deepStrictEqual(raw.dump(), before);
  assert.equal(checkDrill(core, it, x, 'CD'), false);
  assert.deepStrictEqual(saved(), { 'dp700|1|e1q2': { box: 1, due: NOW, sw: false } });
});

test('a card without its question gives null, asks for no missing file and changes nothing', async () => {
  const { core, raw, asked } = setup({ 'dp700|1|e1q9': card(1), 'dp700|7|e7q1': card(1), 'dp700|x|e1q1': card(1), 'dp700|s1|e1q1': card(1), 'dp600|1|e1q1': card(1), 'gone|1|e1q1': card(1), 'dp700|1|2': card(1) });
  const before = raw.dump(), got: Record<string, string | undefined> = {};
  for (const c of srsDue(core)) got[c.k] = (await drillQuestion(core, c))?.q.id;
  assert.deepStrictEqual(got, { 'dp700|1|e1q9': undefined, 'dp700|7|e7q1': undefined, 'dp700|x|e1q1': undefined, 'dp700|s1|e1q1': undefined, 'dp600|1|e1q1': undefined, 'gone|1|e1q1': undefined, 'dp700|1|2': 'e1q2' });
  assert.deepStrictEqual([...new Set(asked)], ['dp700 exam 1', 'dp700 key 1']);
  assert.deepStrictEqual(raw.dump(), before);
});

test("a new simulation's number follows the highest one, whatever else the list holds", () => {
  const { core } = setup({});
  const next = (l: unknown) => { core.s.set(KEYS.sims('dp700'), l); return nextSim(core.s, 'dp700'); };
  assert.deepStrictEqual([next([]), next([1]), next([1, 4, 2]), next(['<img>', null, 2])], [1, 2, 5, 3]);
});
