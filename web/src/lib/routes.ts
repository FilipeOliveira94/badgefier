// URLs of the exam room, review and attempt pages. Simulations (`s<k>`) and attempts (`<i>`, the record's 1-based
// place in history) have no fixed count: web/public/_redirects serves one page per track for all of them (status
// 200, the address stays), and the page's script reads the number from the address with roomRoute().
import type { ExamNo } from './core/types.ts';

export const trackPath = (track: string) => `/${track}/`;
export const examPath = (track: string, n: ExamNo) => `/${track}/exam/${n}/`;
export const reviewPath = (track: string, n: ExamNo) => `/${track}/review/${n}/`;
export const attemptPath = (track: string, i: number) => `/${track}/attempt/${i}/`;
/** Study pack for exam n's latest attempt. A simulation has no page of its own yet (second part of #67): the track's pack, which counts it too. */
export const packPath = (track: string, n: ExamNo) => typeof n === 'number' ? `/${track}/pack/${n}/` : `/${track}/pack/`;
export const drillPath = (track: string) => `/${track}/drill/`;
export const docPath = (doc: string, section: string) => `/docs/${doc}/#${section}`;
export const lessonPath = (id: string) => `/lessons/${id}/`;

export type RoomRoute = { track: string; view: 'exam' | 'review'; n: ExamNo } | { track: string; view: 'attempt'; i: number };

/** The room page an address names; null for anything else, such as the simulation page's own path (/exam/sim/). */
export function roomRoute(pathname: string): RoomRoute | null {
  const m = pathname.match(/^\/([a-z0-9-]+)\/(exam|review|attempt)\/(s?)([1-9]\d{0,5})\/?$/);
  if (!m) return null;
  const [, track, view, sim, num] = m as unknown as [string, string, RoomRoute['view'], string, string];
  if (view === 'attempt') return sim ? null : { track, view, i: +num };
  return { track, view, n: sim ? `s${num}` : +num };
}
