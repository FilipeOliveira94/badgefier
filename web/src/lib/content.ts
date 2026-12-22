// Build-time helpers for the static pages: tag matching between tracks, doc sections and lessons, difficulty tiers,
// freshness and preview images. Same rules as the helpers of the same names in site/index.html. Nothing here
// reads saved progress; the parts of a page that depend on it are filled in the browser (step 6, #67).
import { existsSync } from 'node:fs';
import { resolve } from 'node:path';
import { catalog, docsFull, type DocFull, type Section, type Track } from './data';

export const TIERS = ['foundational', 'associate', 'professional', 'expert'] as const;
export const LEVELS = ['easy', 'hard'] as const; // exams[].level

/** Vendor level name -> 1..4 (Foundational, Associate, Professional, Expert). */
export const tier = (lv?: string) => {
  const l = String(lv || '').toLowerCase();
  return /found|fundament|practition/.test(l) ? 1 : /assoc/.test(l) ? 2 : /prof/.test(l) ? 3 : /expert|special/.test(l) ? 4 : 2;
};
export const tierKey = (lv?: string) => `lv_${TIERS[tier(lv) - 1]}` as const;

export const isExp = (tr: Track) => tr.vendor === 'anthropic';

/** Track cards carry their own colours (BR in site/index.html): ground, line, accent, ink, muted. */
const BR: Record<string, string[]> = {
  hub: ['#171a20', '#2a2f38', '#f2c14e', '#e8eaed', '#9aa4ae'], fabric: ['#0a1817', '#1f3d3a', '#34c6a8', '#e2f3f0', '#8fb5ae'],
  azure: ['#0d1520', '#253750', '#4fa3ff', '#e6eef7', '#93a7bf'], powerbi: ['#16140b', '#3a3420', '#f2c811', '#f5f1e3', '#b0a882'],
  claude: ['#1c1a17', '#3b3631', '#d97757', '#f0ede6', '#b3aa9c'], aws: ['#131a26', '#2d3a50', '#ff9900', '#e9edf3', '#9aa7ba'],
  gcp: ['#121316', '#2d3137', '#8ab4f8', '#e8eaed', '#9aa0a6'], databricks: ['#0e1d22', '#264047', '#ff5a3c', '#eef3f4', '#93a9ae'],
};
export const cardVars = (th?: string) => {
  const b = BR[th || 'hub'] || BR.hub!;
  return `--tbg:${b[0]};--tline:${b[1]};--tacc:${b[2]};--tink:${b[3]};--tmute:${b[4]}`;
};

/** Older than ~6 months (183 days) at build time. */
export const isStale = (ym?: string) => {
  if (!ym) return false;
  const [y, m] = ym.split('-');
  return (Date.now() - new Date(+y!, (+m! || 1) - 1, 1).getTime()) / 864e5 > 183;
};

export const trackTags = (tr: Track) => [...new Set([...Object.values(tr.topicTags || {}).flat(), ...(tr.docTags || [])])];

export interface Hit { d: DocFull; s: Section }
/** Doc sections with any of the tags, limited to the track's doc platforms when it names them. */
export function secsForTags(tags: string[], tr?: Track): Hit[] {
  const set = new Set(tags), pl = tr?.docPlatforms, out: Hit[] = [];
  for (const d of docsFull) {
    if (pl?.length && !pl.includes(d.platform)) continue;
    for (const s of d.sections) if (s.tags.some((x) => set.has(x))) out.push({ d, s });
  }
  return out;
}
/** `**bold**` and `code` in a lesson's objectives and takeaways, as HTML. */
export const inline = (s: string) => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;')
  .replace(/\*\*(.+?)\*\*/g, '<b>$1</b>').replace(/`([^`]+)`/g, '<code>$1</code>');
export const lessonsFor = (tags: string[]) => { const set = new Set(tags); return catalog.lessons.filter((l) => l.tags.some((x) => set.has(x))); };

/** Share of each other track's doc sections that this track's material also covers (top 6). */
export function overlapRows(tr: Track) {
  const key = ({ d, s }: Hit) => `${d.id}#${s.id}`;
  const mine = new Set(secsForTags(trackTags(tr), tr).map(key));
  if (!mine.size) return [];
  return catalog.tracks.filter((o) => o.id !== tr.id).map((o) => {
    const os = secsForTags(trackTags(o), o).map(key);
    const sh = os.filter((k) => mine.has(k)).length;
    return os.length && sh ? { o, p: Math.round((sh / os.length) * 100) } : null;
  }).filter((x): x is { o: Track; p: number } => !!x).sort((a, b) => b.p - a.p).slice(0, 6);
}

/** Preview image (1200x630, made by tools/og_images.py) under site/; falls back to og.png when missing. */
const SITE = resolve(process.cwd(), '../site');
export const ogImage = (path: string) => (existsSync(resolve(SITE, path)) ? `/${path}` : '/og.png');
export const trackImage = (tr: Track) => ogImage(`og/vendor-${tr.vendor}.jpg`);
export const DOCS_IMAGE = () => ogImage('og/docs.jpg');

/** Every indexable page of the new site, for sitemap.xml (app pages such as exams and reviews are left out). */
export const sitemapPaths = () => [
  '/', '/about/', '/docs/', '/lessons/',
  ...catalog.tracks.flatMap((tr) => [`/${tr.id}/`, `/${tr.id}/docs/`]),
  ...docsFull.map((d) => `/docs/${d.id}/`),
  ...catalog.lessons.map((l) => `/lessons/${l.id}/`),
];
