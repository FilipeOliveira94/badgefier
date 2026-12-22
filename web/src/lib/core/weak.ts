// Weak-topic quiz: 15 non-case questions from the three lowest-scoring topics, questions missed before first.
import type { Core } from './core.ts';
import { latest } from './history.ts';
import { rng, shuffle } from './rng.ts';
import { allBank } from './sim.ts';
import { isSim, qk } from './storage.ts';
import { mastery } from './stats.ts';
import type { Track } from './types.ts';

export interface WeakItem { tid: string; n: number; q: string; topic: string }

export const weakTopics = (m: Record<string, [number, number]>): string[] =>
  Object.entries(m).filter(([, [, c]]) => c).sort((a, b) => a[1][0] / a[1][1] - b[1][0] / b[1][1]).slice(0, 3).map(([k]) => k);

/** The quiz's questions; the order is random (seeded by the clock), so every run differs. */
export async function weakItems(core: Core, tr: Track): Promise<WeakItem[]> {
  const weak = weakTopics(mastery(core, tr.id)), items: WeakItem[] = [];
  if (!weak.length) return items;
  const bank = (await allBank(core, tr)).filter(x => weak.includes(x.k.t) && !x.q.case), wrongSet = new Set<string>();
  for (const h of Object.values(latest(core, tr.id))) if (!isSim(h.n)) h.wrong.forEach(q => wrongSet.add(h.n + '.' + q));
  const r = rng(core.now() % 1e9);
  shuffle(bank, r);
  bank.sort((a, b) => Number(wrongSet.has(b.e + '.' + qk(b.q))) - Number(wrongSet.has(a.e + '.' + qk(a.q))));
  const per = Math.ceil(15 / weak.length), cnt: Record<string, number> = {};
  for (const x of bank) {
    if (items.length >= 15) break;
    if ((cnt[x.k.t] || 0) >= per) continue;
    cnt[x.k.t] = (cnt[x.k.t] || 0) + 1;
    items.push({ tid: tr.id, n: x.e, q: qk(x.q), topic: x.k.t });
  }
  shuffle(items, r);
  return items;
}
