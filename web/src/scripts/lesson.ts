// Lesson runtime: runs content/lessons/<id>/lesson.js on /lessons/<id>/ unchanged, with the `Badgefier.lesson(id, fn)`
// registration and the `ctx` API of docs/LESSONS.md, ported from viewLesson/makeCtx in site/index.html. The page
// (src/pages/lessons/[lesson].astro) is static HTML; this script fills the panel and stage, ticks the objectives saved
// in bf-lesson-<id>-done and checks typed answers. The element ids (#lpanel, #lstage, #lnote) match the old app.
import { KEYS } from '../lib/core/storage.ts';
import { t, tr, type Key, type Lang, type Vars } from '../lib/i18n';
import { answerOk, doneSet, type LessonData } from './lesson-data';
import { store } from './store';

type Draw = (w: number, h: number, c: Record<string, string>) => string;
type LessonFn = (ctx: ReturnType<typeof makeCtx>) => void;
declare global { interface Window { Badgefier: { lesson(id: string, fn: LessonFn): void } } }

const $ = <T extends HTMLElement = HTMLElement>(sel: string) => document.querySelector<T>(sel);
const lang = (): Lang => (store.get('bf-lang') === 'pt' ? 'pt' : 'en');
const esc = (s: unknown) => String(s ?? '').replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' })[c]!);
/** A string in the current language that settings.ts can still translate when the language changes. */
const label = (key: Key, vars: Vars = {}, el = 'span', attrs = '') =>
  `<${el} ${attrs} ${Object.entries(tr(key, vars)).map(([k, v]) => `${k}="${esc(v)}"`).join(' ')}>${esc(t(key, vars, lang()))}</${el}>`;

const fns: Record<string, LessonFn> = {};
window.Badgefier = { lesson(id, fn) { fns[id] = fn; } };

function load(id: string): Promise<void> {
  return new Promise((res, rej) => {
    const src = `/lessons/${id}.js`, sc = document.createElement('script');
    sc.src = src;
    sc.onload = () => res();
    sc.onerror = () => rej(new Error(src));
    document.head.appendChild(sc);
  });
}

function toast(msg: string) {
  const el = document.createElement('div');
  el.className = 'toast'; el.setAttribute('role', 'status'); el.textContent = msg;
  document.body.appendChild(el);
  setTimeout(() => el.remove(), 2600);
}

/** Shows an objective as complete: tick, locked answer box and its explanation. */
function showDone(l: LessonData, cid: string) {
  const row = $(`[data-ch="${cid}"]`), c = l.challenges.find((x) => x.id === cid);
  if (!row || !c) return;
  row.classList.add('done');
  row.querySelector('.st')!.textContent = '✓';
  row.querySelectorAll<HTMLInputElement | HTMLButtonElement>('[data-in],[data-chk]').forEach((x) => { x.disabled = true; });
  const fb = row.querySelector('.fb');
  if (fb) fb.innerHTML = c.why || '';
}

function showCount(l: LessonData, n: number) {
  const el = $('#chcount'), vars = { a: n, b: l.challenges.length };
  if (!el) return;
  el.dataset.i18nVars = JSON.stringify(vars);
  el.textContent = t('objDone', vars, lang());
}

function markDone(l: LessonData, cid: string) {
  const s = doneSet(store, l.id);
  if (s.has(cid)) return;
  s.add(cid);
  store.set(KEYS.lessonDone(l.id), [...s]);
  showDone(l, cid);
  $(`[data-ch="${cid}"]`)?.classList.add('flash');
  const text = l.challenges.find((x) => x.id === cid)!.text;
  toast(t('objReached', { t: text.length > 70 ? text.slice(0, 68) + '…' : text }, lang()));
  showCount(l, s.size);
}

function makeCtx(l: LessonData, panel: HTMLElement, stage: HTMLElement, note: HTMLElement) {
  const colors = () => {
    const css = getComputedStyle(document.body);
    return Object.fromEntries(['acc', 'ink', 'mute', 'line', 'ok', 'bad', 'flag', 'card', 'bg', 'accInk'].map((n) => [n, css.getPropertyValue('--' + n).trim()]));
  };
  return {
    panel, stage, esc, colors,
    say: (html: string) => { note.innerHTML = html; },
    $: (sel: string) => panel.querySelector(sel) || stage.querySelector(sel),
    alive: () => document.body.contains(stage),
    reached: (id: string) => { if (l.challenges.some((c) => c.id === id && c.auto) && document.body.contains(stage)) markDone(l, id); },
    fig(minH = 360, parent: HTMLElement = stage) {
      const f = document.createElement('div');
      f.className = 'fig'; f.style.minHeight = minH + 'px'; f.innerHTML = '<svg role="img"></svg>';
      parent.appendChild(f);
      const svg = f.firstChild as SVGSVGElement;
      let fn: Draw | null = null;
      const run = () => {
        if (!document.body.contains(svg)) { ro.disconnect(); return; }
        const w = svg.clientWidth, h = svg.clientHeight;
        if (!fn || !w) return;
        svg.setAttribute('viewBox', `0 0 ${w} ${h}`);
        svg.innerHTML = fn(w, h, colors());
      };
      const ro = new ResizeObserver(run);
      ro.observe(svg);
      return { svg, draw(f2?: Draw) { if (f2) fn = f2; run(); }, label(x: string) { svg.setAttribute('aria-label', x); } };
    },
    store: {
      get: (k: string, d?: unknown) => store.get(KEYS.lessonState(l.id, k)) ?? d,
      set: (k: string, v: unknown) => store.set(KEYS.lessonState(l.id, k), v),
    },
  };
}

function answers(l: LessonData) {
  const tries: Record<string, number> = {};
  const find = (id?: string) => l.challenges.find((c) => c.id === id)!;
  const check = (cid: string) => {
    const c = find(cid), fb = $(`[data-fb="${cid}"]`)!;
    if (answerOk(c, $<HTMLInputElement>(`[data-in="${cid}"]`)!.value)) { markDone(l, cid); return; }
    tries[cid] = (tries[cid] || 0) + 1;
    fb.innerHTML = label('notQuite', {}, 'span', 'style="color:var(--bad)"')
      + (tries[cid] >= 2 ? ' ' + label('showA', {}, 'button', `class="btn" style="min-height:32px;padding:2px 10px" data-show="${cid}"`) : '');
  };
  const list = $('.chlist')!;
  list.addEventListener('click', (e) => {
    const b = (e.target as HTMLElement).closest<HTMLElement>('[data-chk],[data-show]');
    if (b?.dataset.chk) check(b.dataset.chk);
    if (b?.dataset.show) {
      const c = find(b.dataset.show);
      $(`[data-fb="${c.id}"]`)!.innerHTML = label('answerIs', { a: c.answer![0]! }) + (c.why ? ' · ' + c.why : '');
    }
  });
  list.addEventListener('keydown', (e) => {
    const id = (e.target as HTMLElement).dataset.in;
    if (id && e.key === 'Enter') check(id);
  });
}

async function mount() {
  const l = JSON.parse($('#ldata')!.textContent!) as LessonData;
  const done = doneSet(store, l.id), note = $('#lnote')!;
  done.forEach((id) => showDone(l, id));
  showCount(l, done.size);
  answers(l);
  try {
    await load(l.id);
    fns[l.id]!(makeCtx(l, $('#lpanel')!, $('#lstage')!, note));
  } catch (e) {
    console.error(e);
    note.innerHTML = label('loadFail', { e: (e as Error).message });
  }
}
void mount();
