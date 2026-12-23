// Browser setup for every page that uses saved progress: the catalog, a core over localStorage and /data/, bank
// resets and migrations (once per page, before any view reads or writes), the interface language.
//   const { core, cat } = await openApp();
import { createCore, isSim, startup, type Core, type Loader, type Track as CoreTrack } from '../lib/core/index.ts';
import type { Catalog, Track } from '../lib/data.ts';
import type { StudyLinks } from '../lib/question.ts';
import { t, type Lang } from '../lib/i18n.ts';
import { store } from './store.ts';

const cache = new Map<string, Promise<unknown>>();
/** A JSON file of the site, fetched once per page; a failed request can be tried again. */
export function getJson<T>(path: string): Promise<T> {
  let p = cache.get(path);
  if (!p) {
    p = fetch(path).then(r => { if (!r.ok) throw new Error(path); return r.json(); });
    p.catch(() => cache.delete(path));
    cache.set(path, p);
  }
  return p as Promise<T>;
}

export const lang = (): Lang => (store.get('bf-lang') === 'pt' ? 'pt' : 'en');
/** Runs `f` after the reader switches language, for text a script rendered without data-i18n. */
export const onLang = (f: () => void) => document.addEventListener('bf:lang', f);

const loader: Loader = {
  exam: (tr, n) => getJson(`/data/${tr}/exam${n}.json`),
  key: (tr, n) => getJson(`/data/${tr}/key${n}.json`),
  archive: tr => getJson(`/data/${tr}/archive.json`),
  docs: () => getJson('/data/docs.json'),
};
/** Study and Try links per topic (src/pages/[track]/study.json.ts); {} when they can't be loaded. */
export const studyLinks = (track: string): Promise<StudyLinks> => getJson<StudyLinks>(`/${track}/study.json`).catch(() => ({}));

export type AppTrack = Track & CoreTrack;
export interface App { core: Core; cat: Catalog; track(id: string): AppTrack | undefined }

let app: Promise<App> | null = null;
export function openApp(): Promise<App> {
  // an old link is on its way to its page (components/LegacyLinks.astro): that page opens the app, once
  if (document.documentElement.hasAttribute('data-leaving')) return new Promise(() => {});
  return app ||= (async () => {
    const cat = await getJson<Catalog>('/data/catalog.json');
    const tracks = cat.tracks.map(x => ({ ...x, exams: x.exams || [] })) as unknown as AppTrack[];
    const core = createCore({
      storage: store.raw, tracks, loader,
      label: { sim: k => t('simN', { n: k }, lang()), exam: n => isSim(n) ? t('simN', { n: String(n).slice(1) }, lang()) : `${t('exam', {}, lang())} ${n}` },
    });
    await startup(core);
    return { core, cat, track: (id: string) => tracks.find(x => x.id === id) };
  })().catch(e => { app = null; throw e; });
}
