// The exam room: /<track>/exam/<n>/ and, for every simulation, /<track>/exam/s<k>/. All saving goes through
// lib/core/take.ts. The answer key is only downloaded when the exam is marked complete (a simulation needs every
// bank and key to be built).
import { finishTake, KEYS, openTake, qk, rereadTake, saveTake, tickTake, type ExamState, type Saved, type Take } from '../lib/core/index.ts';
import { t, type Key } from '../lib/i18n.ts';
import { esc } from '../lib/md.ts';
import { cellClass, clockText, finishHtml, footHtml, metaHtml, paceHtml, pauseHtml, progText, sideHtml, type RoomView } from '../lib/room.ts';
import { reviewPath, roomRoute, trackPath } from '../lib/routes.ts';
import { lang, onLang, openApp, type App, type AppTrack } from './app.ts';
import { closeDialog, dialogOpen, openDialog } from './dialog.ts';
import { mountQuestion } from './question.ts';

const $ = <T extends HTMLElement = HTMLElement>(s: string, el: ParentNode = document) => el.querySelector<T>(s)!;
const room = $('[data-room]'), sheet = $('#sheet'), side = $('#side'), note = $('[data-slot=unsaved]');

function start(core: App['core'], tr: AppTrack, x: Take) {
  const { n } = x, store = core.s, review = () => location.replace(reviewPath(tr.id, n));
  let cur = 0, busy = false;
  const place = () => { cur = Math.min(x.st.cur || 0, x.ex.qs.length - 1); };
  const view = (): RoomView => ({ tr, n, qs: x.ex.qs, st: x.st, cur, pacing: !!store.get(KEYS.pacing), conf: store.get(KEYS.conf) !== false, lang: lang() });
  const q = () => x.ex.qs[cur]!;

  sheet.innerHTML = '<div id="qv"></div><div id="qfoot"></div><div class="pauseov" id="pauseov" hidden></div>';
  const qvEl = $('#qv'), foot = $('#qfoot'), over = $('#pauseov');
  place();

  /** False when the page has moved on to the review because the exam was finished elsewhere. */
  function save(): boolean {
    const r = saveTake(core, x, cur);
    if (r === 'done') { review(); return false; }
    note.hidden = r === 'ok';
    note.firstElementChild!.textContent = t('notSaved', {}, lang());
    return r === 'ok';
  }

  function drawClock() {
    const c = $('#clock');
    c.textContent = clockText(x.st.left);
    c.classList.toggle('low', x.st.left < 600);
    const v = view();
    $('#pace').innerHTML = v.pacing ? paceHtml(v) : '';
  }
  function drawGrid() {
    const v = view();
    side.querySelectorAll<HTMLElement>('[data-g]').forEach((b, i) => { b.className = cellClass(v, i); if (i === cur) b.setAttribute('aria-current', 'true'); else b.removeAttribute('aria-current'); });
    $('#prog').textContent = progText(v);
  }
  /** Redraws a part and gives focus back to the control that had it (the next one when it is now disabled). */
  function redraw(el: HTMLElement, html: string) {
    const f = el.contains(document.activeElement) ? (document.activeElement as HTMLElement).dataset : null;
    el.innerHTML = html;
    if (!f) return;
    const same = f.act ? `[data-act="${f.act}"]` : f.conf ? `[data-conf="${f.conf}"]` : `[data-g="${f.g}"]`;
    (el.querySelector<HTMLElement>(`${same}:not(:disabled)`) || el.querySelector<HTMLElement>('[data-act=next]'))?.focus();
  }
  const drawSide = () => { redraw(side, sideHtml(view())); drawClock(); drawGrid(); };
  const drawFoot = () => redraw(foot, footHtml(view()));

  const shown = () => ({ q: q(), a: x.st.ans[qk(q())] || '', meta: metaHtml(view()) });
  const qv = mountQuestion(qvEl, { ...shown(), ex: x.ex, caseOpen: x.st.caseOpen !== false }, { tr, n, lang: lang() }, {
    onAnswer(a) {
      x.st.ans[qk(q())] = a;
      save(); drawGrid(); drawClock();
      const chg = qvEl.querySelector<HTMLElement>('[data-chg]');
      if (chg) chg.hidden = !!a;
    },
    onCaseToggle(open) { x.st.caseOpen = open; save(); },
  });
  function drawAll() {
    qv.set({ ...shown(), caseOpen: x.st.caseOpen !== false }, { lang: lang() });
    drawFoot(); drawSide(); drawPause();
  }

  function go(i: number, o: { tab?: number; scroll?: boolean } = {}) {
    cur = i;
    save();
    qv.set({ ...shown(), ...(o.tab != null && { tab: o.tab }) });
    drawFoot(); drawGrid(); drawClock();
    if (o.scroll !== false) sheet.scrollIntoView({ block: 'start' });
  }

  function drawPause() {
    const on = !!x.st.paused;
    room.classList.toggle('paused', on);
    qv.lock(on); foot.inert = on; side.inert = on;
    over.hidden = !on;
    over.innerHTML = on ? pauseHtml(lang()) : '';
  }
  function pause(on: boolean) {
    x.st.paused = on;
    save(); drawPause();
    $(on ? '[data-act=resume]' : '[data-act=pause]').focus();
  }

  function finish() {
    const el = openDialog(finishHtml(view())), err = $('[data-err]', el);
    el.inert = false;
    el.querySelectorAll<HTMLElement>('[data-jump]').forEach(b => b.addEventListener('click', () => { closeDialog(); go(+b.dataset.jump!, { scroll: false }); }));
    $('[data-act=copy]', el).addEventListener('click', () => {
      const code = $<HTMLTextAreaElement>('#code', el), say = (k: Key) => { $('[data-copied]', el).textContent = t(k, {}, lang()); };
      const no = () => { code.select(); say('copyBlocked'); };
      try { navigator.clipboard.writeText(code.value).then(() => say('copied'), no); } catch { no(); }
    });
    $('[data-act=complete]', el).addEventListener('click', async () => {
      if (busy) return;
      busy = el.inert = true; err.textContent = '';
      let r: Saved | 'key';
      try { r = await finishTake(core, x, cur); } catch (e) { console.error(e); r = 'key'; }
      // replaces the exam in the browser's history, so Back goes to the page before it
      if (r === 'ok' || r === 'done') { review(); return; }
      busy = el.inert = false;
      $('[data-act=complete]', el).focus();
      err.textContent = t(r === 'lost' ? 'notSaved' : 'keyFail', {}, lang());
    });
  }

  room.addEventListener('click', e => {
    const b = (e.target as Element).closest('button');
    if (!b || busy) return;
    const { act, g, conf } = b.dataset, k = qk(q());
    if (g) { go(+g, { tab: 0 }); return; }
    if (conf) {
      if (x.st.conf[k] === conf) delete x.st.conf[k]; else x.st.conf[k] = conf as 's' | 'u';
      save(); drawFoot(); drawGrid();
      return;
    }
    switch (act) {
      case 'flag': x.st.flag[k] = !x.st.flag[k]; save(); drawFoot(); drawGrid(); break;
      case 'prev': go(Math.max(0, cur - 1)); break;
      case 'next': if (cur === x.ex.qs.length - 1) finish(); else go(cur + 1); break;
      case 'finish': finish(); break;
      case 'pause': pause(true); break;
      case 'resume': pause(false); break;
      case 'exit': if (save()) location.href = trackPath(tr.id); break;
      case 'pacing': store.set(KEYS.pacing, !view().pacing); drawSide(); break;
      case 'conftog': store.set(KEYS.conf, !view().conf); drawSide(); drawFoot(); break;
    }
  });
  document.addEventListener('keydown', e => {
    if ((e.key !== 'ArrowRight' && e.key !== 'ArrowLeft') || e.altKey || e.ctrlKey || e.metaKey || e.shiftKey) return;
    if (dialogOpen() || x.st.paused || (e.target as Element).closest('input,textarea,select')) return;
    $<HTMLButtonElement>(`[data-act="${e.key === 'ArrowRight' ? 'next' : 'prev'}"]`, foot).click();
  });
  onLang(drawAll);

  // The clock runs while the page is visible and the exam isn't paused.
  setInterval(() => {
    if (busy || document.hidden || x.st.paused) return;
    if (tickTake(x.st, q())) save();
    drawClock();
  }, 1000);

  // Back can restore this page as it was left, and another tab can finish the same exam: go by what is saved.
  window.addEventListener('pageshow', e => {
    if (!e.persisted) return;
    busy = false;
    closeDialog();
    if (!rereadTake(core, x)) { review(); return; }
    place(); drawAll();
  });
  window.addEventListener('storage', e => {
    if (e.key === KEYS.examState(tr.id, n) && store.get<ExamState>(e.key)?.done && !busy) review();
  });

  drawFoot(); drawSide(); drawPause();
}

try {
  const r = roomRoute(location.pathname), id = room.dataset.track!;
  if (r?.view !== 'exam') location.replace(trackPath(id)); // the simulation page's own address
  else {
    const { core, track } = await openApp(), tr = track(id)!, label = $('[data-slot=label]');
    if (label.dataset.sim != null) {
      const name = () => {
        const s = core.label.exam(r.n), was = label.textContent!;
        document.querySelectorAll('[data-slot=label]').forEach(el => { el.textContent = s; });
        document.title = document.title.replace(was, s);
      };
      name(); onLang(name);
    }
    const take = await openTake(core, tr, r.n);
    if (take) start(core, tr, take); else location.replace(reviewPath(id, r.n));
  }
} catch (e) {
  console.error(e);
  sheet.innerHTML = `<p class="mute">${esc(t('loadFail', { e: (e as Error).message }, lang()))}</p>`;
}
