// robots.txt: crawling allowed (pages left out of the sitemap carry noindex, and crawlers must fetch a page to see it).
import { site } from '../lib/data';

export function GET() {
  const base = (site.url || '').replace(/\/$/, '');
  return new Response(`User-agent: *\nAllow: /\n${base ? `Sitemap: ${base}/sitemap.xml\n` : ''}`, { headers: { 'Content-Type': 'text/plain' } });
}
