// Lighthouse SEO and accessibility of the built site: at least MIN on home, tracks, docs and every lesson (#41).
// Run after `npm run build`: node scripts/lighthouse.mjs [path...]. CHROME_PATH picks the browser.
// Serves dist/ itself, so preview-only headers (Cloudflare's noindex) don't count against a page.
import { readFileSync } from 'node:fs';
import { spawn } from 'node:child_process';
import lighthouse from 'lighthouse';
import * as chromeLauncher from 'chrome-launcher';

const MIN = 95, CATEGORIES = ['seo', 'accessibility'];
const cat = JSON.parse(readFileSync('dist/data/catalog.json', 'utf8')), docs = JSON.parse(readFileSync('dist/data/docs.json', 'utf8'));
const ready = cat.tracks.find(t => t.status === 'ready'), planned = cat.tracks.find(t => t.status !== 'ready');
const paths = process.argv.length > 2 ? process.argv.slice(2) : ['/', '/about/', `/${ready.id}/`, `/${ready.id}/docs/`, `/${planned.id}/`, '/docs/',
  `/docs/${docs[0].id}/`, '/lessons/', ...cat.lessons.map(l => `/lessons/${l.id}/`)];

// the same server the Python tests use: it applies _redirects and _headers
const server = spawn('python3', ['-c', 'import sys, time; sys.path.insert(0, "../tests"); from pages_server import serve; print(serve("dist")[1], flush=True); time.sleep(3600)'],
  { stdio: ['ignore', 'pipe', 'inherit'] });
const base = await new Promise((ok, no) => { server.stdout.once('data', d => ok(String(d).trim())); server.once('exit', c => no(new Error(`server exited (${c})`))); });

let failed = 0;
// one page at a time: Lighthouse keeps its state in globals
const chrome = await chromeLauncher.launch({ chromeFlags: ['--headless=new', '--no-sandbox'] });
try {
  for (const path of paths) {
    const { lhr } = await lighthouse(base + path, { port: chrome.port, onlyCategories: CATEGORIES, logLevel: 'error' });
    const score = CATEGORIES.map(c => Math.round((lhr.categories[c]?.score ?? 0) * 100));
    const bad = !!lhr.runtimeError || score.some(s => s < MIN);
    if (bad) failed++;
    console.log(`${bad ? 'FAIL' : 'ok  '} ${path} ${CATEGORIES.map((c, i) => `${c} ${score[i]}`).join(', ')} ${lhr.runtimeError?.message || ''}`);
    for (const { id, weight } of CATEGORIES.flatMap(c => lhr.categories[c].auditRefs)) {
      const a = lhr.audits[id];
      if (weight && a.score !== null && a.score < 1) console.log(`       ${id}: ${(a.details?.items || []).slice(0, 5).map(i => i.node?.selector || i.href || '').join(' | ')}`);
    }
  }
} finally {
  chrome.kill();
  server.removeAllListeners('exit');
  server.kill();
}
console.log(`lighthouse: ${paths.length} pages,`, failed ? `${failed} FAILED (minimum ${MIN})` : 'ok');
process.exit(failed ? 1 : 0);
