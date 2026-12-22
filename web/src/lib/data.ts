// Build-time access to the JSON that build.py (the content compiler) writes into ../site/data/.
// Pages read it in their frontmatter and getStaticPaths; nothing here ships to the browser.
import { readFileSync } from 'node:fs';
import { resolve } from 'node:path';

// npm scripts run with web/ as the working directory
const DATA = resolve(process.cwd(), '../site/data');
const read = <T>(name: string): T => JSON.parse(readFileSync(resolve(DATA, name), 'utf8')) as T;

export interface Exam { n: number; title: string; count: number; level?: string; reviewed?: string; caseName?: string }
export interface Track {
  id: string; vendor: string; code: string; name: string; level: string; theme?: string;
  status: string; exams?: Exam[];
  facts?: string[]; outline?: string; domains?: Record<string, string>; domainWeights?: Record<string, number>;
  topicTags?: Record<string, string[]>; docTags?: string[]; docPlatforms?: string[]; topics?: Record<string, string>;
  guideUpdated?: string; guideUrl?: string; guideNote?: string; verified?: string; tips?: string; simSize?: number;
}
export interface Lesson {
  id: string; title: string; platform: string; summary?: string; tags: string[]; verified?: string; takeaways: string[];
  challenges: { id: string; text: string; auto?: boolean; answer?: string[]; contains?: boolean; why?: string }[];
}
export interface Platform { id: string; name: string; theme: string }
export interface Site { url?: string; repo?: string; contact?: string; maintainer?: string }
export interface Catalog { tracks: Track[]; lessons: Lesson[]; platforms: Platform[]; site: Site; vendors: { id: string; name: string; theme?: string }[] }
// docs.json: section `key` (key points), `body` and the doc `lead` are HTML rendered by build.py from our own Markdown
export interface Section { id: string; title: string; tags: string[]; key: string; body: string; text: string }
export interface DocFull { id: string; title: string; platform: string; summary: string; verified?: string; lead: string; sections: Section[] }
export interface Doc { id: string; title: string; platform: string; summary: string }

export const catalog = read<Catalog>('catalog.json');
export const docsFull = read<DocFull[]>('docs.json');
export const docs: Doc[] = docsFull.map(({ id, title, platform, summary }) => ({ id, title, platform, summary }));
export const site = catalog.site || {};
export const ready = (t: Track) => t.status === 'ready' && !!t.exams?.length;
export const theme = (t?: { theme?: string }) => t?.theme || 'hub';
export const platformTheme = (id: string) => catalog.platforms.find((p) => p.id === id)?.theme || 'hub';
export const platformName = (id: string) => catalog.platforms.find((p) => p.id === id)?.name || id;
