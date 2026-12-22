// Recording a finished exam: scores it, appends one record to `<track>-hist`, marks the state recorded and adds
// each missed question to the review queue (under its source exam for simulations).
import type { Core } from './core.ts';
import { attAns, q2src } from './history.ts';
import { qScore } from './scoring.ts';
import { loadExam } from './sim.ts';
import { srsAdd, srsSeed } from './srs.ts';
import { fresh, getSt, hist, KEYS, qk, r1, sims, tlimit } from './storage.ts';
import type { Conf, ExamNo, ExamState, HistRecord, QResult, Track } from './types.ts';

export async function record(core: Core, tr: Track, n: ExamNo, st: ExamState): Promise<void> {
  const { ex, key } = await loadExam(core, tr, n);
  const topics: Record<string, [number, number]> = {}, sw: Record<string, number> = {}, wrong: string[] = [], qr: QResult[] = [];
  let score = 0;
  const cal: { s: [number, number]; u: [number, number] } = { s: [0, 0], u: [0, 0] };
  ex.qs.forEach((q, i) => {
    const s = qScore(q, key[i]!.ans, st.ans[qk(q)]), k = key[i]!.t, c = st.conf[qk(q)] as Conf | undefined;
    score += s;
    topics[k] = topics[k] || [0, 0]; topics[k][0] += s; topics[k][1]++;
    if (c) { cal[c][0]++; if (s >= 1) cal[c][1]++; }
    qr.push([qk(q), q.rev || 1, k, r1(s)]);
    if (s < 1) {
      wrong.push(qk(q));
      if (c === 's') sw[k] = (sw[k] || 0) + 1;
      srsAdd(core, tr.id, q.src ? q.src[0] : n, qk(q), c === 's');
    }
  });
  const qt = st.qt || {}, h = hist(core.s, tr.id);
  const rec: HistRecord = {
    n, qt, date: new Date(core.now()).toISOString().slice(0, 10), score: r1(score), count: ex.qs.length,
    secs: tlimit(tr) - Math.max(0, st.left), topics, wrong, sw, cal, qr, src: q2src(ex), ...attAns(st),
  };
  h.push(rec);
  core.s.set(KEYS.hist(tr.id), h);
  st.recorded = true;
  core.s.set(KEYS.examState(tr.id, n), st);
}

/** Records every finished but unrecorded exam and sim of the track, then seeds its review cards once. */
export async function ensureRecorded(core: Core, tr: Track): Promise<void> {
  for (const n of [...tr.exams.map(e => e.n as ExamNo), ...sims(core.s, tr.id).map(k => 's' + k)]) {
    const st = getSt(core.s, tr, n);
    if (st.done && !st.recorded) await record(core, tr, n, st);
  }
  srsSeed(core, tr);
}

/** "Take the current version" / retake: the finished attempt stays in history, the exam starts fresh. */
export async function retake(core: Core, tr: Track, n: ExamNo): Promise<void> {
  const st = getSt(core.s, tr, n);
  if (st.done && !st.recorded) await record(core, tr, n, st);
  core.s.set(KEYS.examState(tr.id, n), fresh(tr));
}
