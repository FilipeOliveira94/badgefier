// Attempts as they were taken (schema 3). A record lists its questions in `qr` ([id, rev, topic, score]) in the
// order shown. Each comes back as the current question while its rev matches, else the archived copy (updated or
// retired since); scores come from `qr`, so a review matches its history record.
import { archive, type Core } from './core.ts';
import { allBank, type BankEntry } from './sim.ts';
import { isSim, qk } from './storage.ts';
import type { Exam, HistRecord, Key, Question, Track } from './types.ts';

/** Bank entries by question id. */
export const curById = (bank: BankEntry[]): Record<string, BankEntry> => {
  const m: Record<string, BankEntry> = {};
  for (const x of bank) m[qk(x.q)] = x;
  return m;
};

export interface VerDiff { upd: number; ret: number; add: number; n: number }

/** What changed since an attempt: questions updated (new rev), retired, and added to the exam (exams only). */
export function verDiff(rec: HistRecord | null | undefined, cur: Record<string, BankEntry>): VerDiff | null {
  if (!rec || !rec.qr) return null;
  const seen = new Set(rec.qr.map(r => r[0]));
  let upd = 0, ret = 0;
  for (const [id, rv] of rec.qr) { const c = cur[id]; if (!c) ret++; else if ((c.q.rev || 1) !== rv) upd++; }
  const add = isSim(rec.n) ? 0 : Object.values(cur).filter(x => String(x.e) === String(rec.n) && !seen.has(qk(x.q))).length;
  return { upd, ret, add, n: upd + ret + add };
}

/** A question of a rebuilt attempt: `cs`/`cn` its case text and name; `old` when it is not the current version. */
export interface AttemptQuestion extends Question { cs?: string; cn?: string; old?: 'upd' | 'ret' | 'gone'; now?: BankEntry | null }
export interface Attempt { ex: Omit<Exam, 'qs'> & { qs: AttemptQuestion[] }; key: Key[]; fix: number[]; diff: VerDiff | null }

/** Rebuilds an attempt from a record with `qr`. A question with neither a current nor an archived copy is left out. */
export async function attemptExam(core: Core, tr: Track, rec: HistRecord): Promise<Attempt> {
  const bank = await allBank(core, tr), cur = curById(bank), qr = rec.qr || [];
  const arch = qr.some(([id, rv]) => !cur[id] || (cur[id].q.rev || 1) !== rv) ? await archive(core, tr) : {};
  const base: Partial<Exam> = isSim(rec.n) ? { title: core.label.sim(String(rec.n).slice(1)) }
    : (bank.find(x => String(x.e) === String(rec.n)) || {} as Partial<BankEntry>).ex || { title: core.label.exam(rec.n) };
  const qs: AttemptQuestion[] = [], key: Key[] = [], fix: number[] = [];
  for (const [id, rv, , s] of qr) {
    const c = cur[id], a = arch[`${id}@${rv}`];
    let q: AttemptQuestion, k: Key;
    if (c && (c.q.rev || 1) === rv) { q = { ...c.q, cs: c.ex.case, cn: c.ex.caseName }; k = c.k; }
    else if (a) { q = { ...a.q, cs: a.case, cn: a.caseName, old: c ? 'upd' : 'ret', now: c || null }; k = a.k; }
    else if (c) { q = { ...c.q, cs: c.ex.case, cn: c.ex.caseName, old: 'gone' }; k = c.k; }
    else continue;
    const i = qs.length + 1;
    qs.push({ ...q, n: i }); key.push({ ...k, n: i }); fix.push(s);
  }
  const cq = qs.find(q => q.case);
  return {
    ex: { title: base.title!, caseName: cq ? cq.cn : base.caseName, case: cq ? cq.cs : base.case || '', qs },
    key, fix, diff: verDiff(rec, cur),
  };
}
