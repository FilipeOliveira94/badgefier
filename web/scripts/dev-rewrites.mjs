// Applies the status-200 rules of public/_redirects in `npm run dev`, as Cloudflare Pages does on a deploy.
import { readFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';

const file = fileURLToPath(new URL('../public/_redirects', import.meta.url));

/** [pattern, target] per rule; `:name` matches within one path segment. */
export function rewrites(text) {
  return text.split('\n').map((l) => l.trim().split(/\s+/)).filter((r) => r.length === 3 && r[2] === '200')
    .map(([from, to]) => [new RegExp('^' + from.replace(/:([A-Za-z]\w*)/g, '(?<$1>[^/]+)') + '$'), to]);
}
export const devRewrites = () => ({
  name: 'pages-rewrites',
  configureServer(server) {
    const rules = rewrites(readFileSync(file, 'utf8'));
    server.middlewares.use((req, _res, next) => {
      const [path, query] = (req.url || '').split('?');
      for (const [re, to] of rules) {
        const m = path.match(re);
        if (m) { req.url = to.replace(/:([A-Za-z]\w*)/g, (_, k) => m.groups[k]) + (query ? `?${query}` : ''); break; }
      }
      next();
    });
  },
});
