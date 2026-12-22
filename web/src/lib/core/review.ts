// Reviewing a finished exam: its latest attempt (/review/<n>/) or any earlier one (/attempt/<i>/, read-only), each
// as it was taken. Scores come from the attempt's record; only a record from before per-question results is scored
// here, with qScore. Reading an attempt writes nothing.
import { attemptExam, curById, verDiff, type AttemptQuestion, type Attempt, type VerDiff } from './attempts.ts';
import type { Core } from './core.ts';
import { lastRec } from './history.ts';
import { record, retake } from './record.ts';
import { answered, qScore } from './scoring.ts';
import { allBank, loadExam } from './sim.ts';
import { chg, getSt, hist, KEYS, qk, tlimit } from './storage.ts';
import type { ExamNo, ExamState, HistRecord, Key, Track } from './types.ts';

export interface AttemptRow { r: HistRecord; i: number; d: VerDiff | null }
export interface Review {
  tr: Track; n: ExamNo; ex: Attempt['ex']; key: Key[]; st: ExamState;
  /** The attempt's record and its 1-based place in history; null and 0 when there is none. */
  rec: HistRecord | null; ai: number;
  /** An earlier attempt: read-only. */
  att: boolean;
  /** Recorded score per question; null for a record without them, whose questions are the exam's current ones. */
  fix: number[] | null;
  diff: VerDiff | null;
  /** Every attempt at this exam, oldest first. */
  atts: AttemptRow[];
}

async function attemptsAt(core: Core, tr: Track, n: ExamNo): Promise<AttemptRow[]> {
  const cur = curById(await allBank(core, tr));
  return hist(core.s, tr.id).map((r, i) => ({ r, i: i + 1, d: verDiff(r, cur) })).filter(x => String(x.r.n) === String(n));
}

/** The review of exam n; null while it isn't finished. A finished exam without its record is recorded first. */
export async function openReview(core: Core, tr: Track, n: ExamNo): Promise<Review | null> {
  if (!getSt(core.s, tr, n).done) return null;
  // the files load before the state is read, so two tabs opening the same unrecorded exam don't both record it
  const cur = await loadExam(core, tr, n), st = getSt(core.s, tr, n);
  if (!st.done) return null;
  if (!st.recorded) await record(core, tr, n, st);
  const [rec, ai] = lastRec(core, tr.id, n), base = { tr, n, st, rec, ai, att: false };
  const A = rec?.qr ? await attemptExam(core, tr, rec) : null;
  return { ...base, ...(A?.ex.qs.length ? A : { ex: cur.ex as Attempt['ex'], key: cur.key, fix: null, diff: null }), atts: await attemptsAt(core, tr, n) };
}

/** Attempt i: its review, `latest` (the exam's own review shows it), `summary` (no question left to show), or null. */
export async function openAttempt(core: Core, tr: Track, i: number): Promise<{ review: Review } | { latest: ExamNo } | { summary: HistRecord } | null> {
  const rec = hist(core.s, tr.id)[i - 1];
  if (!rec) return null;
  const n = rec.n;
  if (lastRec(core, tr.id, n)[1] === i && getSt(core.s, tr, n).done) return { latest: n };
  const A = rec.qr ? await attemptExam(core, tr, rec) : null;
  if (!A?.ex.qs.length) return { summary: rec };
  const st: ExamState = { ans: rec.a || {}, conf: rec.cf || {}, flag: rec.fl || {}, qt: rec.qt || {}, left: tlimit(tr) - (rec.secs || 0), done: true, recorded: true };
  return { review: { tr, n, st, rec, ai: i, att: true, ...A, atts: await attemptsAt(core, tr, n) } };
}

/** Saves how the review was left (popup seen, case study closed), unless the exam was taken again meanwhile. */
export function saveReview(core: Core, r: Review, v: Pick<ExamState, 'seenSummary' | 'caseOpen'>): void {
  if (r.att) return;
  const st = getSt(core.s, r.tr, r.n);
  if (st.done && lastRec(core, r.tr.id, r.n)[1] === r.ai) core.s.set(KEYS.examState(r.tr.id, r.n), { ...st, ...v });
}

/** Starts the exam over; the finished attempt stays in history. An attempt already in progress is left alone. False when it can't be saved. */
export async function startAgain(core: Core, tr: Track, n: ExamNo): Promise<boolean> {
  await loadExam(core, tr, n);
  if (getSt(core.s, tr, n).done) await retake(core, tr, n);
  return !getSt(core.s, tr, n).done;
}

export const scoreAt = (r: Review, i: number): number => r.fix ? r.fix[i]! : qScore(r.ex.qs[i]!, r.key[i]!.ans, r.st.ans[qk(r.ex.qs[i]!)]);
/** Without recorded scores, a question that changed since it was answered can't be scored. */
export const skipAt = (r: Review, i: number): boolean => !r.fix && chg(r.st, r.ex.qs[i]!);
export const confAt = (r: Review, i: number): 's' | 'u' | null => { const c = r.st.conf[qk(r.ex.qs[i]!)]; return c === 's' || c === 'u' ? c : null; };

/**
 * Seconds spent on question i. The exam room saves them by question id; the first app's clock used the number shown,
 * and an attempt begun there and finished here has both.
 */
export function secsAt(r: Review, i: number): number {
  const qt = r.st.qt || {}, q = r.ex.qs[i]! as AttemptQuestion, id = qk(q);
  const place = r.rec?.qr ? r.rec.qr.findIndex(x => x[0] === id) + 1 : q.n, num = String(place);
  return (Number(qt[id]) || 0) + (num === id ? 0 : Number(qt[num]) || 0);
}

export interface Tally {
  score: number; count: number; pct: number;
  /** Questions left out of the score (changed since, no recorded result). */
  skipped: number;
  wrong: number; flagged: number; sureWrong: number; unsureWrong: number; unsureRight: number; blank: number;
  /** [answers, right] for Sure and Unsure. */
  cal: { s: [number, number]; u: [number, number] };
  /** [score, count] per domain. */
  dom: Record<string, [number, number]>;
}
export function tally(r: Review): Tally {
  const o: Tally = { score: 0, count: 0, pct: 0, skipped: 0, wrong: 0, flagged: 0, sureWrong: 0, unsureWrong: 0, unsureRight: 0, blank: 0, cal: { s: [0, 0], u: [0, 0] }, dom: {} };
  r.ex.qs.forEach((q, i) => {
    if (skipAt(r, i)) { o.skipped++; return; }
    const s = scoreAt(r, i), k = r.key[i]!, c = confAt(r, i), d = String(r.tr.topicDomain?.[k.t] || k.d || 1);
    o.score += s; o.count++;
    if (s < 1) o.wrong++;
    if (r.st.flag[qk(q)]) o.flagged++;
    if (!answered(q, r.st.ans[qk(q)])) o.blank++;
    if (c) { o.cal[c][0]++; if (s >= 1) o.cal[c][1]++; }
    if (c === 's' && s < 1) o.sureWrong++;
    if (c === 'u') { if (s >= 1) o.unsureRight++; else o.unsureWrong++; }
    const x = o.dom[d] = o.dom[d] || [0, 0]; x[0] += s; x[1]++;
  });
  if (r.rec && r.fix) { o.score = Number(r.rec.score) || 0; o.count = Number(r.rec.count) || 0; }
  o.pct = Math.round(o.score / Math.max(1, o.count) * 100);
  return o;
}

export type Filter = 'all' | 'wrong' | 'sw' | 'uw' | 'ur' | 'flag';
/** The places of the questions a filter and a search (every word, in stem, options, explanation or topic) keep. */
export function listed(r: Review, f: Filter, search: string): number[] {
  const words = search.toLowerCase().split(/\s+/).filter(Boolean);
  return r.ex.qs.flatMap((q, i) => {
    const s = scoreAt(r, i), c = confAt(r, i), k = r.key[i]!;
    if ((f === 'wrong' || f === 'sw' || f === 'uw') && s >= 1) return [];
    if ((f === 'sw' && c !== 's') || ((f === 'uw' || f === 'ur') && c !== 'u') || (f === 'ur' && s < 1) || (f === 'flag' && !r.st.flag[qk(q)])) return [];
    const text = `${q.stem} ${JSON.stringify(q.opts)} ${k.expl} ${r.tr.topics?.[k.t] || ''}`.toLowerCase();
    return words.every(w => text.includes(w)) ? [i] : [];
  });
}
