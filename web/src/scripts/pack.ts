// Study pack (viewPack in site/index.html): the doc sections for the topics missed, most missed first, built by
// tag matching from the latest attempts (one exam's on /pack/<n>/), with the questions each section helps with.
import { ensureRecorded, lessonsFor, missedByTopic, packWeights, r1, type Doc, type DocSection, type Question } from '../lib/core/index.ts';
import { html, raw, type Html } from '../lib/html';
import { isStale } from '../lib/stale';
import { reviewPath, roomRoute, trackPath } from '../lib/routes';
import { openApp } from './app';
import { drawDue } from './nav';
import { exLabel, fill, loadFail, slot, tl, view } from './view';

const TOP = 12;
const main = document.querySelector<HTMLElement>('[data-track]')!, isSimPage = main.dataset.exam === 'sim', at = roomRoute(location.pathname);
const n = isSimPage ? at?.view === 'pack' ? at.n : null : main.dataset.exam || null;
const stemText = (q: Question) => q.stem.replace(/[`*_#>]/g, '').replace(/\s+/g, ' ').trim();

if (isSimPage && !n) location.replace(trackPath(main.dataset.track!)); // the shared page's own address
else void view(async () => {
  const { core, cat, track } = await openApp(), tr = track(main.dataset.track!)!;
  await ensureRecorded(core, tr);
  const P = packWeights(core, tr, await core.load.docs(), n), missed = await missedByTopic(core, tr, n);
  const lessons = lessonsFor(cat.lessons.map(l => ({ ...l })), Object.keys(P.tagW));

  const refs = (k: string) => {
    const l = missed[k] || [];
    return l.length > 0 && html`<div class="small packq">${l.slice(0, 4).map(({ e, q }, i) => {
      const s = stemText(q);
      return html`${i > 0 && ' · '}<a href="${reviewPath(tr.id, e)}" target="_blank" rel="noopener" title="${s}">${n ? '' : `${exLabel(e)} · `}Q${q.n} “${s.slice(0, 60)}${s.length > 60 ? '…' : ''}”</a>`;
    })}${l.length > 4 && ` · +${l.length - 4}`}</div>`;
  };
  const section = ({ d, s, ts }: { d: Doc; s: DocSection; ts: string[] }): Html => {
    const ver = d.verified as string | undefined, key = s.key as string, old = isStale(ver);
    return html`<section class="doc" id="s-${d.id}--${s.id}"><h2>${s.title}</h2>
      <div class="from">${tl('from')} <a href="/docs/${d.id}/#${s.id}">${d.title}</a> · ${cat.platforms.find(p => p.id === d.platform)?.name || d.platform} ${ver && html`<span class="verified ${old ? 'stale' : ''}">${tl(old ? 'maybeOld' : 'lastVerified', { d: { month: ver } })}</span>`}</div>
      <div class="from">${tl('forL')}${ts.map(k => html`<b>${tr.topics?.[k] || k}</b> (${tl('missed', { n: r1(P.miss[k]!) })})${refs(k)}`)}</div>
      <div class="tagrow">${s.tags.map(x => html`<span>${x}</span>`)}</div>
      ${key && html`<div class="key"><div class="lbl">${tl('keyPts')}</div>${raw(key)}</div>`}
      <details class="full"><summary>${tl('fullSec')}</summary>${raw(s.body as string)}</details></section>`;
  };

  return () => {
    const all = P.secs, extra = all.length - TOP;
    fill(slot('title'), n ? tl('packHn', { n: exLabel(n) }) : tl('packH'));
    if (isSimPage) document.title = `${tl('packHn', { n: exLabel(n!) })} · ${tr.code} · Badgefier`;
    fill(slot('pack'), html`<p class="mute">${P.recs.length ? tl('packP', { x: n ? '' : tl('packAcross', { n: P.recs.length }) }) : tl('packNone')}</p>
      ${lessons.length > 0 && html`<div class="card" style="margin:10px 0 6px"><b>${tl('lessonsFor')}</b><div class="chips">${lessons.map(l => html`<a class="chip lchip" href="/lessons/${l.id}/">${l.title}</a>`)}</div></div>`}
      ${all.length > 0 ? html`<p class="small">${tl('packTop', { a: Math.min(TOP, all.length), b: extra > 0 ? tl('packOf', { n: all.length }) : '', c: Object.keys(P.miss).length })}</p>
        ${all.slice(0, TOP).map(section)}${extra > 0 && html`<details class="full" style="margin-top:18px"><summary>${tl('lower', { n: extra })}</summary>${all.slice(TOP).map(section)}</details>`}`
      : P.recs.length > 0 && html`<div class="card" style="margin-top:16px">${tl('packNoMiss')}</div>`}`);
    drawDue();
  };
}, e => fill(slot('pack'), loadFail(e)));
