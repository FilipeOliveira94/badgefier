// Doc sections by tag, and the cross-exam overlap panel: for each other track, the share of its doc sections that
// this track also uses; plus how many of this track's sections touch topics already scored ≥ 80% anywhere.
import type { Core } from './core.ts';
import { mastery } from './stats.ts';
import type { Doc, DocSection, Lesson, Track } from './types.ts';

export interface SecRef { d: Doc; s: DocSection }

/** Sections carrying any of the tags, limited to the track's doc platforms when it lists some. */
export function secsForTags(docs: Doc[], tags: string[], tr?: Pick<Track, 'docPlatforms'> | null): SecRef[] {
  const out: SecRef[] = [], set = new Set(tags), pl = tr && tr.docPlatforms;
  for (const d of docs) {
    if (pl && pl.length && !pl.includes(d.platform)) continue;
    for (const s of d.sections) if (s.tags.some(x => set.has(x))) out.push({ d, s });
  }
  return out;
}

export const trackTags = (tr: Track): string[] => [...new Set([...Object.values(tr.topicTags || {}).flat(), ...(tr.docTags || [])])];
export const topicTags = (tr: Track, k: string): string[] => (tr.topicTags || {})[k] || [];
export const lessonsFor = (lessons: Lesson[], tags: string[]): Lesson[] => { const set = new Set(tags); return lessons.filter(l => l.tags.some(x => set.has(x))); };

export interface Overlap {
  /** Up to 6 other tracks sharing sections, highest share first: [track, percent of its sections]. */
  rows: { o: Track; p: number }[];
  /** This track's sections touching a topic already scored ≥ 80% on any track, out of `total`. */
  good: number;
  total: number;
}

/** null when the panel is empty (the app renders nothing). */
export function overlap(core: Core, tr: Track, docs: Doc[]): Overlap | null {
  const keyOf = ({ d, s }: SecRef) => d.id + '#' + s.id, mine = new Set(secsForTags(docs, trackTags(tr), tr).map(keyOf));
  if (!mine.size) return null;
  const rows = core.tracks.filter(o => o.id !== tr.id).map(o => {
    const os = secsForTags(docs, trackTags(o), o).map(keyOf);
    if (!os.length) return null;
    const sh = os.filter(k => mine.has(k)).length;
    return sh ? { o, p: Math.round(sh / os.length * 100) } : null;
  }).filter((x): x is { o: Track; p: number } => !!x).sort((a, b) => b.p - a.p).slice(0, 6);
  const mt = new Set<string>();
  for (const o of core.tracks) for (const [k, [s, c]] of Object.entries(mastery(core, o.id))) if (c && s / c >= .8) topicTags(o, k).forEach(x => mt.add(x));
  const mySecs = secsForTags(docs, trackTags(tr), tr), good = mySecs.filter(({ s }) => s.tags.some(x => mt.has(x))).length;
  if (!rows.length && !good) return null;
  return { rows, good, total: mySecs.length };
}
