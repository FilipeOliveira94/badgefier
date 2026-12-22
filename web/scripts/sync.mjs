// Copies build.py's output (data/ and each lesson's script, lessons/<id>.js) and the self-hosted fonts from ../site/ into public/ before every build,
// so each file keeps one source until the cutover (#68). Run `python3 build.py` first.
import { cpSync, existsSync, rmSync } from 'node:fs';
import { fileURLToPath } from 'node:url';

const site = fileURLToPath(new URL('../../site/', import.meta.url));
const pub = fileURLToPath(new URL('../public/', import.meta.url));

if (!existsSync(`${site}data/catalog.json`)) {
  console.error('site/data/catalog.json is missing: run `python3 build.py` in the repository root first.');
  process.exit(1);
}
// og.png and og/ are the committed link-preview images (tools/og_images.py)
for (const dir of ['data', 'lessons', 'fonts', 'og', 'og.png']) {
  rmSync(`${pub}${dir}`, { recursive: true, force: true });
  cpSync(`${site}${dir}`, `${pub}${dir}`, { recursive: true });
}
console.log('synced site/data, site/lessons, site/fonts and the preview images into web/public/');
