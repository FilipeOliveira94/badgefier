// The browser runtime behind every view that reads or writes saved progress: one core context per page (saved data,
// the catalog, build.py's JSON) and startup() (bank resets, then migrations) run once before anything else.
// A view must never write a `<track>-*` key before app() resolves: without `bf-schema`, data with progress is taken
// for version 1 and migrated again.
import { createCore, isSim, startup, type Core, type ExamNo, type Lesson, type Loader, type Track as CoreTrack } from '../lib/core/index.ts';
import { t, type Key, type Lang, type Vars } from '../lib/i18n';
import { html, type Html, type Part } from '../lib/html';
import { store } from './store';

export type Track = CoreTrack & { code: string; name: string; theme?: string };
export interface Catalog {
  tracks: Track[];
  lessons: (Lesson & { title: string })[];
  platforms: { id: string; name: string; theme: string }[];
}

const cache = new Map<string, Promise<unknown>>();
/** One fetch per file for the page's life; a failed one is tried again next time. */
export function json<T>(path: string): Promise<T> {
  let p = cache.get(path);
  if (!p) {
    p = fetch(path).then(r => { if (!r.ok) throw new Error(path); return r.json(); }).catch(e => { cache.delete(path); throw e; });
    cache.set(path, p);
  }
  return p as Promise<T>;
}

const loader: Loader = {
  exam: (id, n) => json(`/data/${id}/exam${n}.json`),
  key: (id, n) => json(`/data/${id}/key${n}.json`),
  archive: id => json(`/data/${id}/archive.json`),
  docs: () => json('/data/docs.json'),
};

export const lang = (): Lang => (store.get('bf-lang') === 'pt' ? 'pt' : 'en');
/** t() in the visitor's language. */
export const tl = (key: Key, vars?: Vars) => t(key, vars, lang());
export const exLabel = (n: ExamNo) => isSim(n) ? tl('simN', { n: String(n).slice(1) }) : `${tl('exam')} ${n}`;

export interface App { core: Core; cat: Catalog; track(id: string): Track }
let ready: Promise<App> | null = null;
export const app = (): Promise<App> => ready ??= (async () => {
  const cat = await json<Catalog>('/data/catalog.json');
  const core = createCore({ storage: store.raw, tracks: cat.tracks, loader, label: { sim: k => tl('simN', { n: k }), exam: exLabel } });
  await startup(core);
  return { core, cat, track: id => cat.tracks.find(x => x.id === id)! };
})();

/** Views redraw on this event: the language changed (settings.ts) or saved data did (a backup was made). */
export const REDRAW = 'bf:redraw';

/** Loads once (this is where saved data may be written), then draws, and draws again on REDRAW. Drawing only reads. */
export async function view(load: () => Promise<() => void>, failed?: (e: Error) => void): Promise<void> {
  try {
    const draw = await load();
    draw();
    document.addEventListener(REDRAW, draw);
  } catch (e) {
    console.error(e);
    failed?.(e as Error);
  }
}

export const slot = <T extends HTMLElement = HTMLElement>(name: string, root: ParentNode = document) => root.querySelector<T>(`[data-slot="${name}"]`);
/** Fills a slot. Its data-i18n goes, so the language switch doesn't put the empty state back. */
export function fill(el: HTMLElement | null | undefined, content: Part): void {
  if (!el) return;
  el.removeAttribute('data-i18n'); el.removeAttribute('data-i18n-vars');
  el.innerHTML = html`${content}`.s;
  el.hidden = false;
}

export const pct = (score: number, count: number) => Math.round(score / count * 100);
/** Bar and ring colour for a score from 0 to 1. */
export const lvlCol = (p: number) => p >= .8 ? 'ok' : p >= .7 ? 'flag' : 'bad';
export const loadFail = (e: Error): Html => html`<p class="mute">${tl('loadFail', { e: e.message })}</p>`;
