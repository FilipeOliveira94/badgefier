// Reading `<track>-hist`, the append-only list of recorded attempts. `<track>-attempt-<i>` addresses a record by
// its 1-based place, so records are never removed or reordered.
import type { Core } from './core.ts';
import { hist, qk } from './storage.ts';
import type { Exam, ExamNo, ExamState, HistRecord } from './types.ts';

/** The latest record of each exam, by exam number (insertion order of the last write). */
export function latest(core: Core, track: string): Record<string, HistRecord> {
  const m: Record<string, HistRecord> = {};
  for (const h of hist(core.s, track)) m[h.n as string] = h;
  return m;
}

/** The latest record of exam n and its 1-based place in history; [null, 0] when there is none. */
export function lastRec(core: Core, track: string, n: ExamNo): [HistRecord | null, number] {
  const h = hist(core.s, track);
  for (let i = h.length - 1; i >= 0; i--) if (String(h[i]!.n) === String(n)) return [h[i]!, i + 1];
  return [null, 0];
}

/** An attempt's answers, Sure/Unsure and flags, kept in its record so a retake doesn't lose them (schema 3). */
export function attAns(st: ExamState): Pick<HistRecord, 'a' | 'cf' | 'fl'> {
  return {
    a: { ...st.ans },
    cf: Object.fromEntries(Object.entries(st.conf || {}).filter(([, v]) => v)) as HistRecord['cf'],
    fl: Object.fromEntries(Object.entries(st.flag || {}).filter(([, v]) => v)),
  };
}

/** Question id -> source exam, for a simulation's questions (sims mix exams). */
export const q2src = (ex: Exam): Record<string, number> =>
  Object.fromEntries(ex.qs.filter(q => q.src).map(q => [qk(q), q.src![0]]));
