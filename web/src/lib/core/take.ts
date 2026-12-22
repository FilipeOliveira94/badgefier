// Taking an exam: open, save, the clock and finishing. Every write of the exam room goes through here, so a stale
// page (Back, a second tab) can't undo or repeat a finished exam and storage that keeps nothing is noticed.
import type { Core } from './core.ts';
import { record } from './record.ts';
import { loadExam, loadPublic } from './sim.ts';
import { clearChanged, getSt, hist, isSim, KEYS, qk, sims, stampRv } from './storage.ts';
import type { Exam, ExamNo, ExamState, Question, Track } from './types.ts';

export interface Take { tr: Track; n: ExamNo; ex: Exam; st: ExamState }
/** `done`: the exam was finished elsewhere, nothing was written. `lost`: storage is blocked or full. */
export type Saved = 'ok' | 'done' | 'lost';

function put(core: Core, k: string, v: unknown): boolean {
  core.s.set(k, v);
  try { return core.s.raw!.getItem(k) === JSON.stringify(v); } catch { return false; }
}

/** The saved state as the room uses it: answers to questions changed since are cleared and re-asked. */
function readSt(core: Core, tr: Track, n: ExamNo, ex: Exam): ExamState | null {
  const st = getSt(core.s, tr, n);
  if (st.done) return null;
  if (clearChanged(st, ex.qs)) core.s.set(KEYS.examState(tr.id, n), st);
  return st;
}

/** Opens an exam or simulation to take it; null when it is finished (its review shows it). */
export async function openTake(core: Core, tr: Track, n: ExamNo): Promise<Take | null> {
  if (getSt(core.s, tr, n).done) return null;
  const ex = await loadPublic(core, tr, n), st = readSt(core, tr, n, ex);
  if (!st) return null;
  // a simulation is in the track's list from the moment it is opened, however it was reached
  const k = isSim(n) ? +String(n).slice(1) : 0, l = sims(core.s, tr.id);
  if (k && !l.includes(k)) core.s.set(KEYS.sims(tr.id), [...l, k]);
  return { tr, n, ex, st };
}

/** Reads the saved state again (a page brought back by the browser); false when the exam is finished. */
export function rereadTake(core: Core, t: Take): boolean {
  if (!core.s.get(KEYS.examState(t.tr.id, t.n))) return true; // nothing saved: keep what the page holds
  const st = readSt(core, t.tr, t.n, t.ex);
  if (st) t.st = st;
  return !!st;
}

/** Saves the state with the question shown and the rev each answer was given on. */
export function saveTake(core: Core, t: Take, cur: number): Saved {
  const k = KEYS.examState(t.tr.id, t.n);
  if (core.s.get<ExamState>(k)?.done) return 'done';
  t.st.cur = cur;
  stampRv(t.st, t.ex.qs);
  return put(core, k, t.st) ? 'ok' : 'lost';
}

/** One second on question q; true when it is time to save (every 10 seconds of exam time). */
export function tickTake(st: ExamState, q: Question): boolean {
  const qt = st.qt = st.qt || {}, k = qk(q);
  qt[k] = (qt[k] || 0) + 1;
  if (st.left <= 0) return false;
  st.left--;
  return st.left % 10 === 0;
}

/**
 * Marks the exam complete and records it, once. The answer key loads first: when it can't, this throws and the exam
 * stays open. `lost` leaves it open too, since a result that isn't saved could never be reviewed.
 */
export async function finishTake(core: Core, t: Take, cur: number): Promise<Saved> {
  await loadExam(core, t.tr, t.n);
  const s = saveTake(core, t, cur), k = KEYS.examState(t.tr.id, t.n), before = hist(core.s, t.tr.id).length;
  if (s !== 'ok') return s;
  // `recorded` is saved before the record itself: were there room for the record but not for the mark, the exam would
  // be recorded again on the next visit
  t.st.done = t.st.recorded = true;
  try {
    if (put(core, k, t.st)) await record(core, t.tr, t.n, t.st);
  } finally {
    if (hist(core.s, t.tr.id).length <= before) {
      t.st.done = false;
      delete t.st.recorded;
      core.s.set(k, t.st);
    }
  }
  return t.st.done ? 'ok' : 'lost';
}
