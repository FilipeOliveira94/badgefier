// Answering outside an exam: review cards that are due, and the weak-topic quiz. A review's answer moves its card; a
// quiz question missed joins the review queue, one answered right changes nothing.
import type { Core } from './core.ts';
import { qScore } from './scoring.ts';
import { srsAdd, srsAnswer } from './srs.ts';
import { qk } from './storage.ts';
import type { Exam, Key, Question, Track } from './types.ts';

/** A due card (srsDue) or a quiz question (weakItems, which has no card key `k`). */
export interface DrillItem { k?: string; tid: string; n: number | string; q: number | string; topic?: string; box?: number; sw?: boolean }
export interface DrillQuestion { tr: Track; ex: Exam; q: Question; k: Key }

/** The item's question and key; null when they no longer exist (a removed question, or a card from a damaged backup). */
export async function drillQuestion(core: Core, it: DrillItem): Promise<DrillQuestion | null> {
  const tr = core.tracks.find(x => x.id === it.tid), n = tr?.exams.find(e => e.n === it.n)?.n;
  if (!tr || n == null) return null;
  const [ex, key] = await Promise.all([core.load.exam(tr.id, n), core.load.key(tr.id, n)]);
  const i = ex.qs.findIndex(q => qk(q) === String(it.q) || q.n === it.q);
  return i < 0 ? null : { tr, ex, q: ex.qs[i]!, k: key[i]! };
}

/** Scores a checked answer and saves what it changes. Only a fully right answer counts as right. */
export function checkDrill(core: Core, it: DrillItem, x: DrillQuestion, a: string): boolean {
  const ok = qScore(x.q, x.k.ans, a) >= 1;
  if (it.k) srsAnswer(core, it.k, ok);
  else if (!ok) srsAdd(core, it.tid, it.n, String(it.q), false);
  return ok;
}
