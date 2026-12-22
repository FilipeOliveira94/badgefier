// A finished exam's review: /<track>/review/<n>/ (its latest attempt; /<track>/review/s<k>/ for a simulation) and
// /<track>/attempt/<i>/ (an earlier attempt, read-only). What each attempt shows comes from lib/core/review.ts.
import { backupAge, listed, openAttempt, openReview, saveReview, scoreAt, startAgain, tally, qk, type Filter, type Review } from '../lib/core/index.ts';
import { t } from '../lib/i18n.ts';
import { esc } from '../lib/md.ts';
import type { FullKey, StudyLinks } from '../lib/question.ts';
import { codeHtml, notesHtml, resultsHtml, reviewCell, reviewFoot, reviewMeta, reviewSide, summaryHtml } from '../lib/review.ts';
import { answerCode } from '../lib/room.ts';
import { examPath, reviewPath, roomRoute, trackPath } from '../lib/routes.ts';
import { lang, onLang, openApp, studyLinks, type App, type AppTrack } from './app.ts';
import { bindCopy } from './copy-code.ts';
import { dialogOpen, openDialog } from './dialog.ts';
import { mountQuestion } from './question.ts';
import { openShare } from './share.ts';

const $ = <T extends HTMLElement = HTMLElement>(s: string, el: ParentNode = document) => el.querySelector<T>(s)!;
const room = $('[data-room]'), sheet = $('#sheet'), side = $('#side'), notes = $('[data-slot=notes]');

function start({ core, cat }: App, tr: AppTrack, r: Review, study: StudyLinks) {
  let cur = 0, filter: Filter = 'all', search = '', caseOpen = r.st.caseOpen !== false;
  const list = () => listed(r, filter, search), name = () => core.label.exam(r.n);

  sheet.innerHTML = '<div id="qv"></div><div id="qfoot"></div><p class="mute" id="none" hidden></p>';
  const qvEl = $('#qv'), foot = $('#qfoot'), none = $('#none');

  const shown = () => {
    const q = r.ex.qs[cur]!;
    return { q, k: r.key[cur] as FullKey, a: r.st.ans[qk(q)] || '', score: scoreAt(r, cur), meta: reviewMeta(r, cur, lang()) };
  };
  const qv = mountQuestion(qvEl, { ...shown(), reveal: true, ex: r.ex, caseOpen }, { tr, n: r.n, lang: lang(), study, repo: cat.site.repo, href: location.href }, {
    // the browser also reports a case study that was already open when shown
    onCaseToggle(open) { if (open !== caseOpen) { caseOpen = open; saveReview(core, r, { caseOpen }); } },
  });

  /** The grid, the count, the pressed filter and the navigation row, after a move, a filter or a search. */
  function draw() {
    const l = list(), had = foot.contains(document.activeElement) ? (document.activeElement as HTMLElement).dataset.act : null;
    side.querySelectorAll<HTMLElement>('#grid [data-g]').forEach((b, i) => { b.className = reviewCell(r, i, cur, l); if (i === cur) b.setAttribute('aria-current', 'true'); else b.removeAttribute('aria-current'); });
    side.querySelectorAll<HTMLElement>('[data-filter]').forEach(b => b.setAttribute('aria-pressed', String(b.dataset.filter === filter)));
    $('#prog').textContent = t('nMatch', { n: l.length }, lang());
    none.hidden = !!l.length;
    none.textContent = l.length ? '' : t('noMatchQ', {}, lang());
    qvEl.hidden = foot.hidden = !l.length;
    foot.innerHTML = reviewFoot(cur, l, lang());
    if (had) ($(`[data-act=${had}]:not(:disabled)`, foot) || $('button:not(:disabled)', foot))?.focus();
  }
  function go(i: number, o: { tab?: number; scroll?: boolean } = {}) {
    cur = i;
    qv.set({ ...shown(), ...(o.tab != null && { tab: o.tab }) });
    draw();
    if (o.scroll !== false) sheet.scrollIntoView({ block: 'start' });
  }
  /** After a filter or a search: stays on the question if it is still listed. */
  function narrow() {
    const l = list();
    if (l.length && !l.includes(cur)) go(l[0]!, { scroll: false }); else draw();
  }
  function step(d: 1 | -1) {
    const l = list(), p = l.indexOf(cur), to = l[p + d];
    if (p >= 0 && to != null) go(to);
  }

  const results = () => { openDialog(resultsHtml(r, name(), lang())); };
  function code() {
    bindCopy(openDialog(codeHtml(answerCode({ tr, n: r.n, qs: r.ex.qs, st: r.st }), lang())));
  }
  function share() {
    openShare(tr, { label: `${t('practiceRes', {}, lang())} · ${r.ex.title}`, pct: tally(r).pct, topics: r.rec?.topics || {} }, cat.site, lang());
  }
  /** The first click asks for a second one. */
  async function again(b: HTMLButtonElement) {
    if (b.dataset.arm == null) { b.dataset.arm = ''; b.textContent = t('retakeSure', {}, lang()); return; }
    b.disabled = true;
    const ok = await startAgain(core, tr, r.n).catch(e => { console.error(e); return false; });
    if (ok) { location.href = examPath(tr.id, r.n); return; }
    b.disabled = false; delete b.dataset.arm;
    b.textContent = t('retakeFail', {}, lang());
  }

  $('main').addEventListener('click', e => {
    const b = (e.target as Element).closest('button');
    if (!b) return;
    const { act, g, filter: f } = b.dataset;
    if (g) { go(+g, { tab: 0 }); return; }
    if (f) { filter = f as Filter; narrow(); return; }
    switch (act) {
      case 'prev': step(-1); break;
      case 'next': step(1); break;
      case 'results': results(); break;
      case 'share': share(); break;
      case 'code': code(); break;
      case 'retake': again(b); break;
    }
  });
  side.addEventListener('input', e => {
    const q = e.target as HTMLInputElement;
    if (q.id === 'q') { search = q.value; narrow(); }
  });
  document.addEventListener('keydown', e => {
    if ((e.key !== 'ArrowRight' && e.key !== 'ArrowLeft') || e.altKey || e.ctrlKey || e.metaKey || e.shiftKey) return;
    if (dialogOpen() || (e.target as Element).closest('input,textarea,select')) return;
    step(e.key === 'ArrowRight' ? 1 : -1);
  });

  function drawSide() {
    notes.innerHTML = notesHtml(r, lang());
    side.innerHTML = reviewSide(r, { backup: backupAge(core), repo: cat.site.repo }, lang());
    $<HTMLInputElement>('#q').value = search;
    draw();
  }
  onLang(() => { qv.set({ ...shown(), caseOpen }, { lang: lang() }); drawSide(); });
  drawSide();

  if (!r.att && !r.st.seenSummary) { saveReview(core, r, { seenSummary: true }); results(); }
}

/** "Exam 1 · Review" in the address row, the heading and the tab's title, for pages that serve several numbers. */
function names(tr: AppTrack, what: () => string) {
  const put = () => {
    const s = what();
    document.querySelectorAll('[data-slot=label]').forEach(el => { el.textContent = s; });
    document.title = `${s} · ${tr.code}`;
  };
  put(); onLang(put);
}
const showBadge = (n: unknown) => { const b = document.querySelector<HTMLElement>(`[data-exam="${CSS.escape(String(n))}"]`); if (b) b.hidden = false; };

// Back can restore this page as it was left, with the exam started again since: go by what is saved.
window.addEventListener('pageshow', e => { if (e.persisted) location.reload(); });

try {
  const at = roomRoute(location.pathname), id = room.dataset.track!;
  if (at?.view !== 'review' && at?.view !== 'attempt') location.replace(trackPath(id)); // the shared page's own address
  else {
    const app = await openApp(), { core } = app, tr = app.track(id)!;
    if ('n' in at) {
      if ($('[data-slot=label]').dataset.sim != null) names(tr, () => `${core.label.exam(at.n)} · ${t('review', {}, lang())}`);
      const r = await openReview(core, tr, at.n);
      if (r) start(app, tr, r, await studyLinks(id)); else location.replace(examPath(id, at.n));
    } else {
      const x = await openAttempt(core, tr, at.i);
      if (!x) location.replace(trackPath(id));
      else if ('latest' in x) location.replace(reviewPath(id, x.latest));
      else {
        const rec = 'summary' in x ? x.summary : x.review.rec!;
        names(tr, () => `${core.label.exam(rec.n)} · ${t('attemptN', { d: rec.date }, lang())}`);
        if ('review' in x) { showBadge(rec.n); start(app, tr, x.review, await studyLinks(id)); }
        else {
          const draw = () => { room.innerHTML = summaryHtml(tr, rec, core.label.exam(rec.n), lang()); };
          room.classList.remove('room');
          draw(); onLang(draw);
        }
      }
    }
  }
} catch (e) {
  console.error(e);
  sheet.innerHTML = `<p class="mute">${esc(t('loadFail', { e: (e as Error).message }, lang()))}</p>`;
}
