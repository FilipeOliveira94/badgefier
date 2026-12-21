// Exams and simulations. A simulation (`s<k>`) is built at run time from every bank: one exam's case study
// (rotating with k) plus non-case questions picked per domain by `domainWeights`, seeded by 9000 + k. Its
// questions keep `src: [exam, n]`, so a missed one joins the review queue under its original exam.
import type { Core } from './core.ts';
import { rng, shuffle } from './rng.ts';
import { isSim } from './storage.ts';
import type { Exam, ExamNo, Key, Loaded, Question, Track } from './types.ts';

/** One question of a track's bank: its exam number, the exam it came from, the question and its key. */
export interface BankEntry { e: number; ex: Exam; q: Question; k: Key }

export async function allBank(core: Core, tr: Track): Promise<BankEntry[]> {
  const out: BankEntry[] = [];
  for (const e of tr.exams) {
    const ex = await core.load.exam(tr.id, e.n), key = await core.load.key(tr.id, e.n);
    ex.qs.forEach((q, i) => out.push({ e: e.n, ex, q, k: key[i]! }));
  }
  return out;
}

export async function buildSim(core: Core, tr: Track, k: number): Promise<Loaded> {
  const id = tr.id + k, hit = core.simCache.get(id);
  if (hit) return hit;
  const r = rng(9000 + k), bank = await allBank(core, tr), N = tr.simSize || 50, ce = tr.exams[(k - 1) % tr.exams.length]!.n;
  const cs = bank.filter(x => x.e === ce && x.q.case), rest = shuffle(bank.filter(x => !x.q.case), r);
  const doms = Object.keys(tr.domains), w = tr.domainWeights || Object.fromEntries(doms.map(d => [d, 1]));
  const tw = doms.reduce((a, d) => a + (w[d] || 0), 0), left = N - cs.length;
  const want: Record<string, number> = Object.fromEntries(doms.map(d => [d, Math.round(left * (w[d] || 0) / tw)]));
  let diff = left - Object.values(want).reduce((a, b) => a + b, 0);
  for (const d of doms) { if (!diff) break; want[d]! += Math.sign(diff); diff -= Math.sign(diff); }
  const pick: BankEntry[] = [];
  for (const d of doms) pick.push(...rest.filter(x => String(x.k.d) === String(d)).slice(0, want[d]));
  const sel = [...cs, ...shuffle(pick, r)];
  const ex: Exam = {
    title: core.label.sim(k), caseName: sel[0] && sel[0].ex.caseName, case: cs.length ? cs[0]!.ex.case : '',
    qs: sel.map((x, i) => ({ ...x.q, n: i + 1, src: [x.e, x.q.n] as [number, number] })),
  };
  const built = { ex, key: sel.map((x, i) => ({ ...x.k, n: i + 1 })) };
  core.simCache.set(id, built);
  return built;
}

const simK = (n: ExamNo) => +String(n).slice(1);

/** An exam or a simulation with its answer key. */
export async function loadExam(core: Core, tr: Track, n: ExamNo): Promise<Loaded> {
  if (isSim(n)) return buildSim(core, tr, simK(n));
  return { ex: await core.load.exam(tr.id, n as number), key: await core.load.key(tr.id, n as number) };
}

/** An exam or a simulation without loading its answer key file. */
export async function loadPublic(core: Core, tr: Track, n: ExamNo): Promise<Exam> {
  return isSim(n) ? (await buildSim(core, tr, simK(n))).ex : core.load.exam(tr.id, n as number);
}
