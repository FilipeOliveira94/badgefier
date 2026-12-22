// The new static-first site (#41). Every page is generated as HTML at build time at a path URL
// (/dp700/, /docs/<id>/): `format: 'directory'` writes /dp700/index.html, which Cloudflare Pages serves at /dp700/.
import { defineConfig } from 'astro/config';
import { devRewrites } from './scripts/dev-rewrites.mjs';

export default defineConfig({
  output: 'static',
  trailingSlash: 'always',
  build: { format: 'directory' },
  vite: { plugins: [devRewrites()] },
  // site.json's url is the canonical base; read in src/lib/data.ts so there is one source.
});
