// Filters and search on the listing pages: home (vendor, level, search; intro open state), docs library (platform,
// search over every section), lessons index (platform, search) and a track's exam docs (search). Each toolbar is
// rendered `hidden`, so with JavaScript off the page simply lists everything. Same localStorage keys and rules as
// site/index.html (bf-home-filter, bf-home-level, bf-docs-platform, bf-lessons-platform, bf-intro).
import { t, type Lang } from '../lib/i18n';

const S = {
  get(k: string): unknown { try { return JSON.parse(localStorage.getItem(k) ?? 'null'); } catch { return null; } },
  set(k: string, v: unknown) { try { localStorage.setItem(k, JSON.stringify(v)); } catch { /* storage blocked */ } },
};
const $ = <T extends HTMLElement = HTMLElement>(sel: string) => document.querySelector<T>(sel);
const $$ = <T extends HTMLElement = HTMLElement>(sel: string) => [...document.querySelectorAll<T>(sel)];
const words = (v: string) => v.toLowerCase().split(/\s+/).filter(Boolean);
const match = (w: string[], txt: string) => { const s = txt.toLowerCase(); return w.every((x) => s.includes(x)); };
const lang = (): Lang => (S.get('bf-lang') === 'pt' ? 'pt' : 'en');
const esc = (s: string) => s.replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' })[c]!);
const pressed = (attr: string, val: string) => $$(`[${attr}]`).forEach((b) => b.setAttribute('aria-pressed', String(b.getAttribute(attr) === val)));
// a stored value that names no button (a vendor or platform that went away) falls back to "all"
const stored = (key: string, attr: string) => { const v = String(S.get(key) ?? 'all'); return $(`[${attr}="${CSS.escape(v)}"]`) ? v : 'all'; };
const onChip = (attr: string, key: string, apply: () => void) => $$(`[${attr}]`).forEach((b) => b.addEventListener('click', () => { S.set(key, b.getAttribute(attr)); apply(); }));

function home() {
  const intro = $<HTMLDetailsElement>('#intro');
  if (intro) { intro.open = !!S.get('bf-intro'); intro.addEventListener('toggle', () => S.set('bf-intro', intro.open)); }
  const hs = $<HTMLInputElement>('#hs')!;
  const apply = () => {
    const f = stored('bf-home-filter', 'data-vf'), lf = stored('bf-home-level', 'data-lvf'), w = words(hs.value);
    $$('.vend').forEach((v) => {
      let any = false;
      v.querySelectorAll<HTMLElement>('.tcard').forEach((c) => {
        const ok = match(w, c.dataset.q || '') && (lf === 'all' || c.dataset.l === lf);
        c.style.display = ok ? '' : 'none'; any ||= ok;
      });
      v.style.display = (f === 'all' || f === v.dataset.v) && any ? '' : 'none';
    });
    pressed('data-vf', f); pressed('data-lvf', lf);
  };
  onChip('data-vf', 'bf-home-filter', apply); onChip('data-lvf', 'bf-home-level', apply);
  hs.addEventListener('input', apply); apply();
}

interface DocJ { id: string; title: string; platform: string; sections: { id: string; title: string; tags: string[]; text: string }[] }
function docs() {
  const ds = $<HTMLInputElement>('#ds')!, list = $('#dres')!, hits = $('#dhits')!;
  const pname = (id: string) => $(`[data-pf="${CSS.escape(id)}"]`)?.textContent?.replace(/\s*\d+$/, '') || id;
  let all: Promise<DocJ[]> | null = null;
  const apply = async () => {
    const pf = stored('bf-docs-platform', 'data-pf'), w = words(ds.value);
    pressed('data-pf', pf);
    $$('#dres [data-p]').forEach((g) => { g.hidden = pf !== 'all' && g.dataset.p !== pf; });
    list.hidden = !!w.length; hits.hidden = !w.length;
    if (!w.length) return;
    all ??= fetch('/data/docs.json').then((r) => r.json() as Promise<DocJ[]>);
    const out: string[] = [];
    for (const d of await all) {
      if (pf !== 'all' && d.platform !== pf) continue;
      for (const s of d.sections) if (match(w, `${d.title} ${s.title} ${s.tags.join(' ')} ${s.text}`))
        out.push(`<a class="hit" href="/docs/${esc(d.id)}/#${esc(s.id)}"><b>${esc(s.title)}</b><span>${esc(d.title)} · ${esc(pname(d.platform))}</span></a>`);
    }
    if (words(ds.value).join(' ') !== w.join(' ')) return; // a newer keystroke already redrew
    hits.innerHTML = `<p class="small" style="margin-top:14px">${esc(t('nSections', { n: out.length }, lang()))}</p>${out.join('')}`;
  };
  onChip('data-pf', 'bf-docs-platform', () => void apply());
  ds.addEventListener('input', () => void apply()); void apply();
}

function lessons() {
  const ls = $<HTMLInputElement>('#ls')!, none = $('#lnone')!;
  const apply = () => {
    const pf = stored('bf-lessons-platform', 'data-lf'), w = words(ls.value);
    let n = 0;
    $$('#lres .lcard').forEach((c) => { const ok = (pf === 'all' || c.dataset.p === pf) && match(w, c.dataset.q || ''); c.hidden = !ok; n += +ok; });
    none.hidden = n > 0; pressed('data-lf', pf);
  };
  onChip('data-lf', 'bf-lessons-platform', apply);
  ls.addEventListener('input', apply); apply();
}

function trackDocs() {
  const ts = $<HTMLInputElement>('#ts')!, none = $('#tnone')!;
  const secs = $$('#tres section.doc').map((el) => ({ el, txt: el.textContent || '' }));
  ts.addEventListener('input', () => {
    const w = words(ts.value); let n = 0;
    for (const { el, txt } of secs) { const ok = match(w, txt); el.hidden = !ok; n += +ok; }
    none.hidden = n > 0;
  });
}

const RUN: Record<string, () => void> = { home, docs, lessons, trackdocs: trackDocs };
$$('[data-filters]').forEach((el) => { el.hidden = false; RUN[el.dataset.filters!]?.(); });
