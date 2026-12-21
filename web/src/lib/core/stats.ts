// Mastery per topic and the readiness estimate, from the latest attempt at each exam.
import type { Core } from './core.ts';
import { latest } from './history.ts';
import type { HistRecord, Track } from './types.ts';

/** Topic -> [score, count] over the latest attempts. With retired ids, results come per question and skip them. */
export function mastery(core: Core, track: string): Record<string, [number, number]> {
  const agg: Record<string, [number, number]> = {}, tr = core.tracks.find(x => x.id === track), ret = new Set(tr?.retired || []);
  for (const h of Object.values(latest(core, track))) {
    if (h.qr && ret.size) {
      for (const [qid, , k, s] of h.qr) {
        if (ret.has(qid)) continue;
        agg[k] = agg[k] || [0, 0]; agg[k][0] += s; agg[k][1]++;
      }
      continue;
    }
    for (const [k, [s, c]] of Object.entries(h.topics)) { agg[k] = agg[k] || [0, 0]; agg[k][0] += s; agg[k][1] += c; }
  }
  return agg;
}

export interface Readiness {
  /** Estimated chance per domain, averaged (Laplace: (score + 1) / (count + 2)). */
  p: number;
  /** 95% margin, in percentage points. */
  m95: number;
}

/** null without any scored topic. ≥ 0.8 reads "likely", ≥ 0.7 "borderline". */
export function readiness(tr: Pick<Track, 'topicDomain'>, m: Record<string, [number, number]>): Readiness | null {
  const dom: Record<string, [number, number]> = {};
  for (const [k, [s, c]] of Object.entries(m)) {
    const d = String(tr.topicDomain![k]);
    dom[d] = dom[d] || [0, 0]; dom[d][0] += s; dom[d][1] += c;
  }
  const ps = Object.values(dom).map(([s, c]) => { const p = (s + 1) / (c + 2); return { p, v: p * (1 - p) / (c + 2) }; });
  if (!ps.length) return null;
  const p = ps.reduce((a, x) => a + x.p, 0) / ps.length, se = Math.sqrt(ps.reduce((a, x) => a + x.v, 0)) / ps.length;
  return { p, m95: Math.round(196 * se) };
}

/** Sure-but-wrong answers across the latest attempts (readiness note). */
export const swTotal = (lat: Record<string, HistRecord>): number =>
  Object.values(lat).reduce((a, h) => a + Object.values(h.sw || {}).reduce((x, y) => x + y, 0), 0);
