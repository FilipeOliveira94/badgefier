// Golden tests: every recorded scenario replays on the core modules with the same return values and the same
// localStorage writes, byte for byte. The results in web/test/golden/ were recorded from the first version of the app
// (removed in #68) and stand for what learners have saved: change one only with the rule it records.
import assert from 'node:assert/strict';
import { readdirSync } from 'node:fs';
import { test } from 'node:test';
import { GOLD, loadScenario, replay } from './replay.ts';

const names = readdirSync(GOLD).filter(f => f.endsWith('.json') && f !== 'data.json').map(f => f.slice(0, -5)).sort();

test('golden fixtures are present', () => {
  for (const n of ['progress', 'import', 'schema1', 'import-schema1', 'schema1-rich', 'bank', 'no-bank-key', 'migration-error', 'fresh', 'scoring', 'srs-boxes', 'schema2', 'stats'])
    assert.ok(names.includes(n), `web/test/golden/${n}.json is missing`);
});

for (const name of names) {
  test(`golden: ${name}`, async () => {
    const sc = loadScenario(name), got = await replay(sc);
    assert.equal(got.length, sc.steps.length);
    sc.steps.forEach((want, i) => {
      const op = JSON.stringify(want.op).slice(0, 120);
      assert.deepStrictEqual(got[i], want, `${name} step ${i} ${op}`);
    });
  });
}

test('scoring equals tools/grade.py on every case', () => {
  const sc = loadScenario('scoring'), cases = sc.steps.at(-1)!.op.cases as unknown[], ret = sc.steps.at(-1)!.ret as [number, boolean][];
  assert.ok(sc.grade && sc.grade.length === cases.length && cases.length > 300);
  sc.grade!.forEach((g, i) => assert.ok(Math.abs(g - ret[i]![0]) < 1e-12, `case ${i}: grade.py ${g}, app ${ret[i]![0]}`));
  const kinds = new Set((cases as { q: { kind: string } }[]).map(c => c.q.kind));
  assert.deepStrictEqual([...kinds].sort(), ['dd', 'm2', 'm3', 'order', 's', 'yn']);
});
