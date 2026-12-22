// Saved data: the localStorage wrapper and every key the app uses (CLAUDE.md "State"). Values are JSON-encoded
// exactly as site/index.html writes them, so progress saved by the old app carries over. Never rename a key or reshape a
// value here without a numbered step in MIGRATIONS (migrations.ts).
import type { ExamNo, ExamState, HistRecord, Question, Track } from './types.ts';

/** The part of the Web Storage API the app uses; `localStorage` in the browser, MemoryStorage in tests. */
export interface StorageLike {
  readonly length: number;
  key(i: number): string | null;
  getItem(k: string): string | null;
  setItem(k: string, v: string): void;
  removeItem(k: string): void;
}

/** JSON get/set that never throws (private mode, blocked storage, a full quota, a corrupt value). */
export class Store {
  readonly raw: StorageLike | null;
  constructor(raw: StorageLike | null) { this.raw = raw; }
  get<T = unknown>(k: string): T | null {
    try { return JSON.parse(this.raw!.getItem(k) as string) as T; } catch { return null; }
  }
  set(k: string, v: unknown): void {
    try { this.raw!.setItem(k, JSON.stringify(v) as string); } catch { /* storage unavailable: keep going */ }
  }
  /** Every key, in storage order; [] when storage is unavailable. */
  keys(): string[] {
    const out: string[] = [];
    try { for (let i = 0; i < this.raw!.length; i++) out.push(this.raw!.key(i) as string); } catch { /* unavailable */ }
    return out;
  }
}

/** In-memory StorageLike with localStorage's semantics (values coerced to strings, insertion order). */
export class MemoryStorage implements StorageLike {
  private m = new Map<string, string>();
  constructor(init?: Record<string, string>) { for (const [k, v] of Object.entries(init || {})) this.setItem(k, v); }
  get length(): number { return this.m.size; }
  key(i: number): string | null { return [...this.m.keys()][i] ?? null; }
  getItem(k: string): string | null { return this.m.has(String(k)) ? this.m.get(String(k))! : null; }
  setItem(k: string, v: string): void { this.m.set(String(k), String(v)); }
  removeItem(k: string): void { this.m.delete(String(k)); }
  dump(): Record<string, string> { return Object.fromEntries(this.m); }
}

/** Every saved key. Track-scoped keys start with `<track>-`; the rest with `bf-`. */
export const KEYS = {
  schema: 'bf-schema',
  srs: 'bf-srs',
  lang: 'bf-lang',
  theme: 'bf-theme',
  lastBackup: 'bf-last-backup',
  pacing: 'bf-pacing',
  conf: 'bf-conf',
  intro: 'bf-intro',
  homeFilter: 'bf-home-filter',
  homeLevel: 'bf-home-level',
  docsPlatform: 'bf-docs-platform',
  lessonsPlatform: 'bf-lessons-platform',
  lessonDone: (id: string) => `bf-lesson-${id}-done`,
  lessonState: (id: string, key: string) => `bf-lesson-${id}-${key}`,
  examState: (track: string, n: ExamNo) => `${track}-e${n}`,
  hist: (track: string) => `${track}-hist`,
  /** A history kept aside by a `bank` bump. */
  histArchive: (track: string, was: number) => `${track}-hist-v${was}`,
  sims: (track: string) => `${track}-sims`,
  /** Legacy drill store, read only when seeding review cards. */
  fixed: (track: string) => `${track}-fixed`,
  bank: (track: string) => `${track}-bank`,
  /** Marker inside bf-srs: the track's review cards were seeded from its history. */
  seeded: (track: string) => `_seeded_${track}`,
} as const;

export const isSim = (n: ExamNo): boolean => /^s\d+$/.test(String(n));
/** Question key for saved progress: the permanent question id (schema 2); falls back to the display number. */
export const qk = (q: Pick<Question, 'id' | 'n'>): string => q.id || String(q.n);
export const tlimit = (tr: Pick<Track, 'timeLimitMin'>): number => (tr.timeLimitMin || 100) * 60;
export const fresh = (tr: Pick<Track, 'timeLimitMin'>): ExamState => ({ ans: {}, flag: {}, conf: {}, left: tlimit(tr), done: false });
export const r1 = (x: number): number => Math.round(x * 10) / 10;

export function getSt(s: Store, tr: Track, n: ExamNo): ExamState {
  const st = s.get<ExamState>(KEYS.examState(tr.id, n)) || fresh(tr);
  st.conf = st.conf || {};
  return st;
}
export const hist = (s: Store, track: string): HistRecord[] => s.get<HistRecord[]>(KEYS.hist(track)) || [];
export const sims = (s: Store, track: string): number[] => s.get<number[]>(KEYS.sims(track)) || [];
/** The number a new simulation gets; opening it (openTake) adds it to the list. */
export const nextSim = (s: Store, track: string): number => Math.max(0, ...sims(s, track).filter(k => Number.isInteger(k))) + 1;

/** The question changed (new rev) since this answer was given. */
export function chg(st: ExamState, q: Question): boolean {
  const r = (st.rv || {})[qk(q)];
  return !!r && r !== (q.rev || 1);
}

/** Records the rev each answer was given on (the exam room's save()); drops it for unanswered questions. */
export function stampRv(st: ExamState, qs: Question[]): void {
  const rv = st.rv = st.rv || {};
  for (const q of qs) {
    const k = qk(q);
    if (st.ans[k]) rv[k] = rv[k] || q.rev || 1;
    else delete rv[k];
  }
}

/** Opening an exam to take it: answers to questions changed since are cleared and re-asked. Returns how many. */
export function clearChanged(st: ExamState, qs: Question[]): number {
  let ch = 0;
  st.chg = st.chg || {};
  for (const q of qs) if (chg(st, q)) {
    const k = qk(q);
    delete st.ans[k]; delete st.conf[k]; delete st.rv![k];
    st.chg[k] = 1; ch++;
  }
  return ch;
}
