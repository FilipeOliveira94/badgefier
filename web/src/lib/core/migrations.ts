// Saved-data versions (`bf-schema`). Each reshape of saved data is one numbered step in MIGRATIONS, run in order
// on load and after a backup import. Never edit a published step and never reshape a key without a new one: a
// learner's progress may still be at any version. Ported unchanged from site/index.html (SCHEMA 3).
import type { Core } from './core.ts';
import { attAns } from './history.ts';
import { loadPublic } from './sim.ts';
import { srs } from './srs.ts';
import { hist, isSim, KEYS, qk } from './storage.ts';
import type { ExamState, SrsStore } from './types.ts';

export const SCHEMA = 3;

/** Every saved key of the app (`bf-*` and `<track>-*`) with its raw value: what a backup holds. */
export function progressKeys(core: Core): Record<string, string> {
  const ids = core.tracks.map(x => x.id), out: Record<string, string> = {};
  try {
    for (let i = 0; i < core.s.raw!.length; i++) {
      const k = core.s.raw!.key(i)!;
      if (k.startsWith('bf-') || ids.some(id => k.startsWith(id + '-'))) out[k] = core.s.raw!.getItem(k)!;
    }
  } catch { /* storage unavailable */ }
  return out;
}

/** Any track key (the backup reminder's "progress to lose"). */
export const hasProgress = (core: Core): boolean => core.s.keys().some(k => core.tracks.some(x => k.startsWith(x.id + '-')));
/** Any track key or review cards: data that predates `bf-schema` is at version 1. */
export const hasAnyProgress = (core: Core): boolean => core.s.keys().some(k => core.tracks.some(x => k.startsWith(x.id + '-')) || k === KEYS.srs);

const examKey = (track: string) => new RegExp(`^${track}-e(s?\\d+)$`);

export const MIGRATIONS: Record<number, (core: Core) => Promise<void>> = {
  // 1 -> 2: progress keyed by display number -> keyed by permanent question id (exam states, history, review cards)
  2: async core => {
    const S = core.s;
    for (const tr of core.tracks.filter(x => x.status === 'ready')) {
      const maps: Record<string, Record<string, string>> = {};
      const mapFor = async (n: string | number) => {
        if (maps[n]) return maps[n];
        try {
          const ex = await loadPublic(core, tr, isSim(String(n)) ? String(n) : +n);
          maps[n] = Object.fromEntries(ex.qs.map(q => [String(q.n), qk(q)]));
        } catch { maps[n] = {}; }
        return maps[n];
      };
      const re = <V>(m: Record<string, string>, o: Record<string, V> | undefined) => {
        if (!o) return o;
        const r: Record<string, V> = {};
        for (const [x, v] of Object.entries(o)) r[m[x] || x] = v;
        return r;
      };
      for (const key of Object.keys(progressKeys(core))) {
        const mm = key.match(examKey(tr.id));
        if (!mm) continue;
        const st = S.get<ExamState>(key);
        if (!st) continue;
        const m = await mapFor(mm[1]!);
        for (const f of ['ans', 'flag', 'conf', 'qt'] as const) (st as Record<string, unknown>)[f] = re(m, st[f] as Record<string, unknown> | undefined);
        st.rv = st.rv || {};
        for (const k of Object.keys(st.ans || {})) st.rv[k] = st.rv[k] || 1;
        S.set(key, st);
      }
      const h = hist(S, tr.id);
      for (const r of h) {
        const m = await mapFor(r.n);
        if (r.wrong) r.wrong = r.wrong.map(x => m[String(x)] || x);
        if (r.qt) r.qt = re(m, r.qt);
      }
      S.set(KEYS.hist(tr.id), h);
      const s: SrsStore = srs(core);
      for (const k of Object.keys(s)) {
        const [tid, n, q] = k.split('|');
        if (tid !== tr.id || q === undefined || !/^\d+$/.test(q)) continue;
        const m = await mapFor(n!);
        if (m[q]) { s[`${tid}|${n}|${m[q]}`] = s[k]!; delete s[k]; }
      }
      S.set(KEYS.srs, s);
    }
  },
  // 2 -> 3: history records keep their attempt's answers (a, cf, fl) so a retake no longer loses them. The answers
  // of each finished, recorded exam are copied into that exam's latest record; nothing else in history changes.
  3: async core => {
    const S = core.s;
    for (const tr of core.tracks) {
      const h = hist(S, tr.id);
      if (!h.length) continue;
      let ch = 0;
      for (const key of Object.keys(progressKeys(core))) {
        const mm = key.match(examKey(tr.id));
        if (!mm) continue;
        const st = S.get<ExamState>(key);
        if (!st || !st.done || !st.recorded) continue;
        for (let i = h.length - 1; i >= 0; i--) if (String(h[i]!.n) === mm[1]) { if (!h[i]!.a) { Object.assign(h[i]!, attAns(st)); ch++; } break; }
      }
      if (ch) S.set(KEYS.hist(tr.id), h);
    }
  },
};

/**
 * Brings saved data to SCHEMA. Without `bf-schema`, data with progress is version 1 and anything else is new. A step
 * that throws is logged and skipped (as the app does), so one bad key never blocks the page.
 */
export async function migrate(core: Core): Promise<void> {
  let v = core.s.get<number>(KEYS.schema);
  if (v == null) v = hasAnyProgress(core) ? 1 : SCHEMA;
  for (let i = v + 1; i <= SCHEMA; i++) {
    try { await MIGRATIONS[i]!(core); } catch (e) { core.log('migration', i, e); }
  }
  core.s.set(KEYS.schema, SCHEMA);
}

/**
 * A `bank` change in track.json (last resort): the track's history is kept aside as `<track>-hist-v<old>`, its
 * exam states, history, legacy drill, sims and review cards are cleared, and the new bank is stored.
 */
export function bankBumps(core: Core): void {
  const S = core.s;
  for (const tr of core.tracks) {
    if (!tr.bank) continue;
    const k = KEYS.bank(tr.id), was = S.get<number>(k);
    if (was === tr.bank) continue;
    try {
      const raw = S.raw!, h = raw.getItem(KEYS.hist(tr.id));
      if (h) raw.setItem(KEYS.histArchive(tr.id, was || 1), h);
      const del: string[] = [], re = new RegExp(`^${tr.id}-(es?\\d+|hist|fixed|sims)$`);
      for (let i = 0; i < raw.length; i++) { const x = raw.key(i)!; if (re.test(x)) del.push(x); }
      del.forEach(x => raw.removeItem(x));
      const s = srs(core);
      for (const x of Object.keys(s)) if (x.startsWith(tr.id + '|') || x === KEYS.seeded(tr.id)) delete s[x];
      S.set(KEYS.srs, s);
    } catch { /* storage unavailable */ }
    S.set(k, tr.bank);
  }
}

/** What the app does on every load, before routing: bank resets, then migrations. */
export async function startup(core: Core): Promise<void> {
  bankBumps(core);
  await migrate(core);
}
