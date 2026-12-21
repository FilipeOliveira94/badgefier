// Study pack: the missed amount per topic (latest attempts; sure-but-wrong counts again) becomes a weight on that
// topic's tags; each doc section weighs the sum of its tags' weights. Pure function of saved results and docs.
import type { Core } from './core.ts';
import { latest } from './history.ts';
import { topicTags } from './overlap.ts';
import { qScore } from './scoring.ts';
import { loadExam } from './sim.ts';
import { getSt, isSim, qk } from './storage.ts';
import type { Doc, DocSection, ExamNo, HistRecord, Question, Track } from './types.ts';

export interface PackSection { d: Doc; s: DocSection; w: number; ts: string[] }
export interface Pack {
  /** The records the pack is built from (one exam's latest, or every exam's latest). */
  recs: HistRecord[];
  /** Topic -> missed amount. */
  miss: Record<string, number>;
  /** Tag -> weight and the topics it came from. */
  tagW: Record<string, { w: number; topics: Set<string> }>;
  /** Weighted sections, heaviest first (the app shows the top 12 open). */
  secs: PackSection[];
}

export function packWeights(core: Core, tr: Track, docs: Doc[], n?: ExamNo | null): Pack {
  const lat = latest(core, tr.id), recs = n ? (lat[n as string] ? [lat[n as string]!] : []) : Object.values(lat);
  const miss: Record<string, number> = {};
  for (const r of recs) {
    for (const [k, [s, c]] of Object.entries(r.topics)) if (c - s > 0) miss[k] = (miss[k] || 0) + (c - s);
    for (const [k, v] of Object.entries(r.sw || {})) miss[k] = (miss[k] || 0) + v;
  }
  const tagW: Pack['tagW'] = {};
  for (const [k, v] of Object.entries(miss)) for (const tag of topicTags(tr, k)) {
    tagW[tag] = tagW[tag] || { w: 0, topics: new Set() }; tagW[tag].w += v; tagW[tag].topics.add(k);
  }
  const secs: PackSection[] = [], pl = tr.docPlatforms;
  for (const d of docs.filter(d => !pl || !pl.length || pl.includes(d.platform))) for (const s of d.sections) {
    const ts = new Set<string>();
    let w = 0;
    for (const tag of s.tags) if (tagW[tag]) { w += tagW[tag].w; tagW[tag].topics.forEach(x => ts.add(x)); }
    if (w > 0) secs.push({ d, s, w, ts: [...ts] });
  }
  secs.sort((a, b) => b.w - a.w);
  return { recs, miss, tagW, secs };
}

/** Topic -> the missed questions of the latest attempts (exam, question), so each section says what it helps with. */
export async function missedByTopic(core: Core, tr: Track, n?: ExamNo | null): Promise<Record<string, { e: string; q: Question }[]>> {
  const lat = latest(core, tr.id), mq: Record<string, { e: string; q: Question }[]> = {};
  for (const e of Object.keys(lat).filter(e => !n || String(e) === String(n))) {
    try {
      const x = isSim(e) ? e : +e, { ex, key } = await loadExam(core, tr, x), st = getSt(core.s, tr, x);
      ex.qs.forEach((q, i) => {
        const k = key[i]!;
        if (qScore(q, k.ans, st.ans[qk(q)]) < 1 || (st.conf[qk(q)] === 's' && qScore(q, k.ans, st.ans[qk(q)]) < 1)) (mq[k.t] = mq[k.t] || []).push({ e, q });
      });
    } catch { /* an exam that no longer loads adds nothing */ }
  }
  return mq;
}
