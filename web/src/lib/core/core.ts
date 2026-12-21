// The context every stateful core function takes: saved data, the catalog's tracks, a data loader, the clock and
// the few labels that end up in saved or built data. Views create one per page (steps 5 and 6); tests create one
// over MemoryStorage and a fixture loader.
import { isSim, Store, type StorageLike } from './storage.ts';
import type { Archive, Doc, Exam, ExamNo, Key, Loaded, Track } from './types.ts';

/** Reads build.py's JSON (data/<track>/exam<N>.json, key<N>.json, archive.json, data/docs.json). */
export interface Loader {
  exam(track: string, n: number): Promise<Exam>;
  key(track: string, n: number): Promise<Key[]>;
  archive(track: string): Promise<Archive>;
  docs(): Promise<Doc[]>;
}

/** Interface text the core needs: a simulation's title and an exam's label (`t('simN')`, `t('exam')`). */
export interface Labels {
  sim(k: number | string): string;
  exam(n: ExamNo): string;
}

// The one host API the core touches (no DOM or Node types are loaded here).
declare const console: { error(...a: unknown[]): void };

export const EN_LABELS: Labels = {
  sim: k => `Simulation ${k}`,
  exam: n => isSim(n) ? `Simulation ${String(n).slice(1)}` : `Exam ${n}`,
};

export interface Core {
  s: Store;
  tracks: Track[];
  load: Loader;
  now(): number;
  label: Labels;
  /** Where a failed migration is reported (console.error in the app). */
  log(...a: unknown[]): void;
  /** Built simulations by `<track><k>`, for this page's life. */
  simCache: Map<string, Loaded>;
  archiveCache: Map<string, Promise<Archive>>;
}

export function createCore(o: { storage: StorageLike | null; tracks: Track[]; loader: Loader; now?: () => number; label?: Labels; log?: (...a: unknown[]) => void }): Core {
  return {
    s: new Store(o.storage), tracks: o.tracks, load: o.loader, now: o.now || Date.now, label: o.label || EN_LABELS,
    log: o.log || ((...a) => console.error(...a)), simCache: new Map(), archiveCache: new Map(),
  };
}

/** The track's archive.json, or {} when it is missing (cached, like the app's ARCH). */
export function archive(core: Core, tr: Track): Promise<Archive> {
  let p = core.archiveCache.get(tr.id);
  if (!p) { p = core.load.archive(tr.id).catch(() => ({})); core.archiveCache.set(tr.id, p); }
  return p;
}
