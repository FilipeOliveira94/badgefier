// Spaced repetition (`bf-srs`, Leitner boxes). Boxes 1–5 wait 1/3/7/16/35 days; a right answer moves a card up
// (past box 5 it is removed), a wrong one sends it back to box 1, due now. Cards are seeded once per track from
// the recorded mistakes (`_seeded_<track>` marker), skipping those the legacy `<track>-fixed` drill marked fixed.
import type { Core } from './core.ts';
import { latest } from './history.ts';
import { isSim, KEYS } from './storage.ts';
import type { SrsCard, SrsStore, Track } from './types.ts';

export const BOX_DAYS = [0, 1, 3, 7, 16, 35];
export const DAY = 864e5;

export const srs = (core: Core): SrsStore => core.s.get<SrsStore>(KEYS.srs) || {};
export const srsKey = (track: string, n: number | string, q: string | number) => `${track}|${n}|${q}`;

/** A missed question joins (or restarts) the queue; once sure-but-wrong, the card keeps that mark. */
export function srsAdd(core: Core, track: string, n: number | string, q: string, sure: boolean): void {
  const s = srs(core), k = srsKey(track, n, q), old = s[k] as SrsCard | undefined;
  s[k] = { box: 1, due: core.now(), sw: !!sure || !!(old && old.sw) };
  core.s.set(KEYS.srs, s);
}

export function srsSeed(core: Core, tr: Track): void {
  const s = srs(core);
  if (s[KEYS.seeded(tr.id)]) return;
  const fixed = core.s.get<Record<string, unknown>>(KEYS.fixed(tr.id)) || {};
  for (const r of Object.values(latest(core, tr.id)).filter(r => !isSim(r.n)))
    for (const q of r.wrong) {
      const k = srsKey(tr.id, r.n, q);
      if (!s[k] && !fixed[r.n + '.' + q]) s[k] = { box: 1, due: core.now(), sw: false };
    }
  s[KEYS.seeded(tr.id)] = true;
  core.s.set(KEYS.srs, s);
}

export interface DueCard extends SrsCard { k: string; tid: string; n: number | string; q: number | string }

/** Cards due now (for one track, or all): sure-but-wrong first, then lower boxes, then the oldest. */
export function srsDue(core: Core, track?: string | null): DueCard[] {
  const s = srs(core), now = core.now();
  return Object.entries(s)
    .filter(([k, v]) => !k.startsWith('_') && (v as SrsCard).due <= now && (!track || k.startsWith(track + '|')))
    .map(([k, v]) => {
      const [tid, n, q] = k.split('|') as [string, string, string];
      return { k, tid, n: isSim(n) ? n : +n, q: /^\d+$/.test(q) ? +q : q, ...(v as SrsCard) };
    })
    .sort((a, b) => (Number(b.sw) - Number(a.sw)) || (a.box - b.box) || (a.due - b.due));
}

export function srsAnswer(core: Core, k: string, ok: boolean): void {
  const s = srs(core), v = s[k] as SrsCard | undefined;
  if (!v) return;
  if (ok) {
    v.box++;
    if (v.box >= BOX_DAYS.length) delete s[k];
    else v.due = core.now() + BOX_DAYS[v.box]! * DAY;
  } else { v.box = 1; v.due = core.now(); }
  core.s.set(KEYS.srs, s);
}

/** When the next card is due (ms), or null when the queue is empty. */
export function srsNextDue(core: Core): number | null {
  const v = Object.entries(srs(core)).filter(([k]) => !k.startsWith('_')).map(([, v]) => (v as SrsCard).due).sort((a, b) => a - b)[0];
  return v ? v : null;
}
