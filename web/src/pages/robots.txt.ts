// robots.txt: crawling allowed (pages carry noindex until the cutover, #68, and crawlers must fetch a page to see it).
import { site } from '../lib/data';

export function GET() {
  const base = (site.url || '').replace(/\/$/, '');
  return new Response(`User-agent: *\nAllow: /\n${base ? `Sitemap: ${base}/sitemap.xml\n` : ''}`, { headers: { 'Content-Type': 'text/plain' } });
}
