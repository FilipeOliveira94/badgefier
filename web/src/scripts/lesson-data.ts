// Lesson objectives without the DOM: the data the page embeds, the saved set and the answer check (answerOk in site/index.html).
import { KEYS, type Store } from '../lib/core/storage.ts';

/** `why` is HTML rendered at build time from the lesson's own Markdown. */
export interface Challenge { id: string; text: string; auto?: boolean; answer?: string[]; contains?: boolean; why?: string }
export interface LessonData { id: string; challenges: Challenge[] }

export function doneSet(s: Store, id: string): Set<string> {
  const v = s.get(KEYS.lessonDone(id));
  return new Set(Array.isArray(v) ? (v as string[]) : []);
}

const norm = (v: string) => v.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[^a-z0-9. ]/g, ' ').replace(/\s+/g, ' ').trim();

/** Any listed answer matches; numbers match by value ("10 MB" for "10"); `contains` accepts input holding a listed answer. */
export function answerOk(c: Challenge, v: string): boolean {
  const x = norm(v);
  if (!x) return false;
  return (c.answer || []).some((a) => {
    const y = norm(a);
    if (x === y) return true;
    if (/^[\d.]+\b/.test(x) && parseFloat(x) === parseFloat(y)) return true;
    return !!c.contains && x.includes(y);
  });
}
