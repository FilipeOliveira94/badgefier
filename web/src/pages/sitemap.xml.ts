// sitemap.xml: every indexable page (src/lib/content.ts sitemapPaths), at site.json's url.
// Pages that are not in it carry a noindex tag (layouts/Base.astro).
import { site } from '../lib/data';
import { sitemapPaths } from '../lib/content';

export function GET() {
  const base = (site.url || '').replace(/\/$/, '');
  const urls = sitemapPaths().map((p) => `<url><loc>${base}${p}</loc></url>`).join('');
  return new Response(`<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">${urls}</urlset>`,
    { headers: { 'Content-Type': 'application/xml' } });
}
