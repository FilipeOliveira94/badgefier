// Home's saved-progress parts (viewHome in site/index.html): per track the readiness ring, one segment per exam and
// the status line; the count of reviews due; the backup tile with its age colour.
import { backupAge, ensureRecorded, getSt, latest, mastery, readiness, srsDue, type Core } from '../lib/core/index.ts';
import { html } from '../lib/html';
import { openApp, type AppTrack } from './app';
import { drawDue } from './nav';
import { fill, lvlCol, pct, slot, tl, view } from './view';
import './backup';

const C = 2 * Math.PI * 20;

function card(core: Core, tr: AppTrack, el: HTMLElement) {
  const lat = latest(core, tr.id), r = readiness(tr, mastery(core, tr.id)), due = srsDue(core, tr.id).length;
  let done = 0;
  const segs = tr.exams.map(e => {
    const st = getSt(core.s, tr, e.n), h = lat[e.n], a = Object.keys(st.ans).length, name = `${tl('exam')} ${e.n}`;
    if (st.done && h) {
      done++;
      const p = pct(h.score, h.count);
      return html`<span class="seg ${lvlCol(h.score / h.count)}" title="${name}: ${p}%"><i style="height:${Math.max(8, p)}%"></i><b>${p}</b></span>`;
    }
    return a ? html`<span class="seg prog" title="${name}: ${a}/${e.count}"><i style="height:${Math.max(8, pct(a, e.count!))}%"></i><b>${a}/${e.count}</b></span>`
      : html`<span class="seg" title="${name}"><b>${e.n}</b></span>`;
  });
  const v = r ? Math.round(r.p * 100) : 0;
  const ring = r && html`<span class="ring" title="${tl('readiness')}: ${v}% ± ${r.m95}"><svg viewBox="0 0 48 48" aria-hidden="true"><circle cx="24" cy="24" r="20" class="bgc"/><circle cx="24" cy="24" r="20" class="fg ${lvlCol(r.p)}" stroke-dasharray="${C * r.p} ${C}" transform="rotate(-90 24 24)"/></svg><b>${v}</b></span>`;
  fill(slot('segs', el), segs);
  fill(slot('ring', el), ring);
  fill(slot('sub', el), [tl('completed', { n: `${done}/${tr.exams.length}` }), r && readyLabel(r.p), due && tl('ttReviews', { n: due })].filter(Boolean).join(' · '));
}
const readyLabel = (p: number) => p >= .8 ? tl('likely') : p >= .7 ? tl('border') : tl('notyet');

// Back can restore this page as it was left, with an exam taken since: go by what is saved.
window.addEventListener('pageshow', e => { if (e.persisted) location.reload(); });

void view(async () => {
  const { core } = await openApp();
  const ready = (core.tracks as AppTrack[]).filter(x => x.status === 'ready');
  // one damaged track (a hand-edited or half-imported key) must not blank the others
  const each = async (f: (tr: AppTrack) => void | Promise<void>) => { for (const tr of ready) try { await f(tr); } catch (e) { console.error(tr.id, e); } };
  await each(tr => ensureRecorded(core, tr));
  return () => {
    void each(tr => { const el = document.querySelector<HTMLElement>(`.tcard[data-t="${tr.id}"]`); if (el) card(core, tr, el); });
    const due = srsDue(core).length, b = backupAge(core), tile = slot('backup')!;
    fill(slot('due'), due ? tl('ttReviews', { n: due }) : tl('ttReviews0'));
    const txt = b.days === null ? tl('neverBackup') : tl('lastBackup', { d: b.days < 1 ? tl('today') : tl('daysAgo', { n: b.days }) });
    tile.className = `tt ${b.cls}`;
    tile.title = txt;
    fill(slot('backupAge'), b.cls ? html`<b>${txt}</b>` : tl('ttBackupD'));
    tile.hidden = false;
    drawDue();
  };
});
