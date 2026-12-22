// The track page's saved-progress parts (viewTrack in site/index.html): each exam's status and buttons, progress and
// readiness, attempts, simulations, the study tools' lines and what carries over from other exams.
import {
  curById, allBank, ensureRecorded, getSt, hist, lastRec, latest, mastery, overlap, readiness, sims, srsDue, swTotal, verDiff,
  type BankEntry, type Core, type Doc, type ExamNo, type HistRecord,
} from '../lib/core/index.ts';
import { html, type Html } from '../lib/html';
import { examPath, reviewPath } from '../lib/routes';
import { getJson, openApp, type AppTrack } from './app';
import { drawDue } from './nav';
import { exLabel, fill, lvlCol, pct, slot, tl, view } from './view';

type Cur = Record<string, BankEntry>;
type Row = [label: string, score: number, count: number];
const r1 = (x: number) => Math.round(x * 10) / 10;

export const bars = (rows: Row[]): Html => html`<div class="bars">${rows.map(([lab, s, c]) => {
  const p = c ? pct(s, c) : 0;
  return html`<div class="bar"><span>${lab} <span class="small">${r1(s)}/${c}</span></span><b>${p}%</b><div class="tr"><i class="${p < 60 ? 'low' : p < 80 ? 'mid' : ''}" style="width:${p}%"></i></div></div>`;
})}</div>`;

const doneText = (r: HistRecord) => tl('statusDone', { p: pct(r.score, r.count), s: r.score, c: r.count });

function exams(core: Core, tr: AppTrack, cur: Cur) {
  const lat = latest(core, tr.id);
  for (const e of tr.exams) {
    const el = document.querySelector<HTMLElement>(`.ex[data-exam="${e.n}"]`), st = getSt(core.s, tr, e.n), r = lat[e.n], a = Object.keys(st.ans).length;
    if (!el) continue;
    const d = st.done ? verDiff(lastRec(core, tr.id, e.n)[0], cur) : null;
    const status = st.done && r ? doneText(r) : a ? tl('statusProg', { a, c: e.count! })
      : e.caseName ? tl('statusNew', { c: e.count!, k: e.caseName }) : tl('statusNew0', { c: e.count! });
    el.classList.toggle('done', !!st.done);
    fill(slot('status', el), [status, d && d.n > 0 && html`<div style="color:var(--flag)">${tl('chgNote', { n: d.n })}</div>`]);
    fill(slot('acts', el), st.done
      ? html`<a class="btn pri" href="${reviewPath(tr.id, e.n)}">${tl('review')}</a><a class="btn" href="/${tr.id}/pack/${e.n}/">${tl('pack')}</a>`
      : html`<a class="btn ${a ? 'pri' : ''}" href="${examPath(tr.id, e.n)}">${a ? tl('cont') : tl('start')}</a>`);
  }
}

// The simulations already opened. "New simulation" comes with the second part of #67; until then the static link opens the first one.
function simulations(core: Core, tr: AppTrack) {
  const l = sims(core.s, tr.id), lat = latest(core, tr.id);
  if (!l.length) return;
  fill(slot('sims'), l.map(k => {
    const n: ExamNo = 's' + k, st = getSt(core.s, tr, n), r = lat[n], a = Object.keys(st.ans).length;
    return html`<div class="card ex ${st.done ? 'done' : ''}"><span class="num">S${k}</span><div><b>${exLabel(n)}</b><div class="small">${st.done && r ? doneText(r) : tl('statusProg', { a, c: tr.simSize || 50 })}</div></div><div class="acts">${st.done ? html`<a class="btn pri" href="${reviewPath(tr.id, n)}">${tl('review')}</a>` : html`<a class="btn pri" href="${examPath(tr.id, n)}">${tl('cont')}</a>`}</div></div>`;
  }));
}

function progress(core: Core, tr: AppTrack, cur: Cur) {
  const m = mastery(core, tr.id), h = hist(core.s, tr.id), r = readiness(tr, m), dom: Record<string, [number, number]> = {};
  for (const [k, [s, c]] of Object.entries(m)) { const d = String(tr.topicDomain![k]); dom[d] ??= [0, 0]; dom[d][0] += s; dom[d][1] += c; }
  const topics = Object.entries(m).map(([k, [s, c]]): Row => [tr.topics?.[k] || k, s, c]).sort((a, b) => a[1] / a[2] - b[1] / b[2]);
  const h3 = (text: string, top = 18) => html`<h3 style="font-size:16px;margin:${top}px 0 8px">${text}</h3>`;
  const ver = (x: HistRecord) => { const d = verDiff(x, cur); return !d ? '—' : d.n ? tl('verOld') : tl('verCur'); };
  fill(slot('progress'), [
    r ? html`<div class="readybox"><div class="big" style="color:var(--${lvlCol(r.p)})">${Math.round(r.p * 100)}%</div><div><b>${tl('readiness')}: ${r.p >= .8 ? tl('likely') : r.p >= .7 ? tl('border') : tl('notyet')}</b><div class="small">${tl('readyNote', { m: r.m95, sw: swTotal(latest(core, tr.id)) })}</div></div></div>
      <p class="small" style="margin-top:-6px">${tl('latestNote')}</p>
      ${h3(tl('byDomain'), 12)}${bars(Object.entries(dom).sort().map(([d, [s, c]]): Row => [tr.domains[d] || d, s, c]))}
      ${h3(tl('byTopic'))}${bars(topics)}`
      : html`<p class="mute" style="margin:0">${tl('noProgress')}</p>`,
    h.length > 0 && html`${h3(tl('attempts'))}<div style="overflow-x:auto"><table class="t" data-attempts><thead><tr><th>${tl('exam')}</th><th>${tl('date')}</th><th class="r">${tl('score')}</th><th class="r">${tl('time')}</th><th>${tl('version')}</th></tr></thead>
      <tbody>${[...h].reverse().map(x => html`<tr><td>${exLabel(x.n)}</td><td>${x.date}</td><td class="r">${pct(x.score, x.count)}%</td><td class="r">${Math.round(x.secs / 60)}m</td><td>${ver(x)}</td></tr>`)}</tbody></table></div>`,
  ]);
}

function carry(core: Core, tr: AppTrack, docs: Doc[]) {
  const o = docs.length ? overlap(core, tr, docs) : null, el = slot('carry');
  if (!el || !o?.good) return;
  fill(el, tl('carry', { a: o.good, b: o.total }));
  // a track that shares no section with another has no panel until there is something to carry over
  for (const x of document.querySelectorAll<HTMLElement>('[data-overlap]')) x.hidden = false;
}

const main = document.querySelector<HTMLElement>('[data-track]')!;
void view(async () => {
  const { core, track } = await openApp(), tr = track(main.dataset.track!)!, isReady = tr.status === 'ready';
  if (isReady) await ensureRecorded(core, tr);
  const scored = core.tracks.some(x => Object.keys(mastery(core, x.id)).length);
  const docs = scored ? await getJson<Doc[]>('/data/doc-tags.json') : [];
  const cur = isReady && hist(core.s, tr.id).length ? curById(await allBank(core, tr)) : {};
  return () => {
    if (isReady) {
      const any = Object.keys(latest(core, tr.id)).length > 0, due = srsDue(core, tr.id).length;
      exams(core, tr, cur); simulations(core, tr); progress(core, tr, cur);
      fill(slot('pack'), any ? tl('packD') : tl('packLocked'));
      fill(slot('drill'), due ? tl('drillD', { n: due }) : tl('drill0'));
      fill(slot('weak'), any ? tl('weakD') : tl('weakNone'));
    }
    carry(core, tr, docs);
    drawDue();
  };
});
