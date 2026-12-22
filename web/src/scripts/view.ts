// What every saved-progress view shares, on top of openApp() (app.ts): when a view loads and draws, slots, labels, colours.
// A view must never write a `<track>-*` key before openApp() resolves: without `bf-schema`, data with progress is
// taken for version 1 and migrated again.
import { isSim, type ExamNo } from '../lib/core/index.ts';
import { t, type Key, type Vars } from '../lib/i18n';
import { html, type Html, type Part } from '../lib/html';
import { lang, onLang } from './app';

/** t() in the visitor's language. */
export const tl = (key: Key, vars?: Vars) => t(key, vars, lang());
export const exLabel = (n: ExamNo) => isSim(n) ? tl('simN', { n: String(n).slice(1) }) : `${tl('exam')} ${n}`;

/** Dispatched on document when saved data changed under a drawn view (a backup was made). */
export const REDRAW = 'bf:redraw';

/** Loads once (this is where saved data may be written), then draws, and draws again on REDRAW and after a language switch. Drawing only reads. */
export async function view(load: () => Promise<() => void>, failed?: (e: Error) => void): Promise<void> {
  try {
    const draw = await load();
    draw();
    document.addEventListener(REDRAW, draw);
    onLang(draw);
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
