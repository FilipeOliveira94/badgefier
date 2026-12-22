// /reviews/ (every track), /<track>/drill/ and /<track>/weak/ (viewReviews, viewWeak and drawReview in
// site/index.html): one question at a time with instant feedback. Checking an answer is the only thing that saves.
import {
  answered, checkDrill, drillQuestion, ensureRecorded, srsDue, srsNextDue, weakItems, type DrillItem, type DrillQuestion,
} from '../lib/core/index.ts';
import { html } from '../lib/html';
import type { FullKey, StudyLinks } from '../lib/question';
import { lang, openApp, studyLinks, type AppTrack } from './app';
import { drawDue } from './nav';
import { mountQuestion, type MountedQuestion } from './question';
import { fill, loadFail, slot, tl, view } from './view';

const main = document.querySelector<HTMLElement>('[data-due]')!, weak = main.dataset.due === 'weak';
const card = slot('card')!, quiz = slot('quiz')!;

void view(async () => {
  const { core, cat, track } = await openApp(), tr = main.dataset.track ? track(main.dataset.track)! : null;
  for (const x of tr ? [tr] : core.tracks) if (x.status === 'ready') await ensureRecorded(core, x);
  const items: DrillItem[] = weak ? await weakItems(core, tr!) : srsDue(core, tr?.id);
  let i = 0, right = 0, x: DrillQuestion | null = null, study: StudyLinks = {}, qv: MountedQuestion | null = null, busy = false, failed = false;
  const back = tr ? `/${tr.id}/` : '/';

  /** Loads the question at i, leaving out those that no longer exist. */
  async function load() {
    let q: DrillQuestion | null = null;
    while (i < items.length && !(q = await drillQuestion(core, items[i]!))) items.splice(i, 1);
    if (q && q.tr !== x?.tr) study = await studyLinks(q.tr.id);
    x = q;
  }

  function place() {
    const it = items[i]!, { tr: t, q } = x!, c = t.code as string, n = items.length;
    const at = weak ? tl('weakDue', { i: i + 1, n, c, t: (t as AppTrack).topics?.[it.topic!] || it.topic! })
      : tl('revDue', { i: i + 1, n, c, e: it.n, q: q.n, b: it.box! });
    fill(slot('at'), at + (it.sw ? ` · ${tl('fSW')}` : ''));
  }
  function foot() {
    const v = qv!.view, had = slot('foot')!.contains(document.activeElement);
    fill(slot('foot'), html`<a class="btn" href="${back}">${tl('stop')}</a>${v.reveal ? html`<button class="btn pri" data-act="next">${tl('next')}</button>`
      : html`<button class="btn pri" data-act="check" disabled="">${tl('check')}</button>`}`);
    if (!v.reveal) ready(v.a);
    if (had) quiz.querySelector<HTMLElement>('[data-act]:not(:disabled)')?.focus();
    slot('err')!.textContent = failed ? tl('nextFail') : '';
  }
  const ready = (a: string) => { quiz.querySelector<HTMLButtonElement>('[data-act=check]')!.disabled = !answered(x!.q, a); };

  /** Shows the question just loaded, or how the session went. */
  function show() {
    card.hidden = !!x; quiz.hidden = !x;
    if (!x) { quiz.innerHTML = ''; qv = null; message(); return; }
    if (!tr) document.body.dataset.brand = (x.tr as AppTrack).theme || 'hub';
    quiz.innerHTML = '<h1 class="small" data-slot="at" tabindex="-1" style="font-family:inherit;font-weight:400;line-height:1.5;margin:0 0 10px"></h1><section class="sheet" id="sheet"><div id="qv"></div><div class="nav" data-slot="foot"></div><p class="small" role="alert" data-slot="err" style="margin:10px 0 0"></p></section>';
    qv = mountQuestion(quiz.querySelector('#qv')!, { q: x.q, k: x.k as FullKey, a: '', ex: x.ex, caseOpen: false },
      { tr: x.tr as AppTrack, n: items[i]!.n, lang: lang(), study, repo: cat.site.repo, href: location.href }, { onAnswer: ready });
    place(); foot();
  }
  function message() {
    const n = items.length, d = srsNextDue(core);
    fill(slot('title'), weak ? tl(n ? 'weakDone' : 'weakH') : tl(n ? 'revDone' : 'revNone'));
    fill(slot('due'), html`<p class="mute">${weak ? n ? tl('weakDoneP', { r: right, n }) : tl('weakNone')
      : n ? tl('revDoneP', { r: right, n, d: d ? new Date(d).toLocaleDateString(lang() === 'pt' ? 'pt-BR' : 'en-US') : '—' }) : tl('revNoneP')}</p>
      ${weak ? n > 0 && html`<div class="row"><a class="btn pri" href="${location.pathname}">${tl('again')}</a></div>` : html`<p class="small">${tl('revP')}</p>`}
      <div class="row"><a class="btn" href="${back}">${tr ? tl('backTo', { c: tr.code }) : 'Badgefier'}</a></div>`);
  }

  async function next() {
    if (busy) return;
    busy = true;
    i++;
    try { await load(); failed = false; } catch (e) { console.error(e); i--; failed = true; }
    busy = false;
    if (failed) { foot(); return; } // the button stays, to try again
    show();
    window.scrollTo(0, 0);
    (x ? slot('at')! : slot('title')!).focus();
  }
  quiz.addEventListener('click', e => {
    const act = (e.target as Element).closest<HTMLElement>('[data-act]')?.dataset.act;
    if (act === 'next') void next();
    else if (act === 'check' && qv && !qv.view.reveal) {
      if (checkDrill(core, items[i]!, x!, qv.view.a)) right++;
      qv.set({ reveal: true });
      foot(); drawDue();
    }
  });

  await load();
  show();
  return () => {
    document.title = `${tl(weak ? 'weakH' : 'reviews')}${tr ? ` · ${tr.code}` : ''} · Badgefier`;
    if (x) { qv!.set({}, { lang: lang() }); place(); foot(); } else message();
    drawDue();
  };
}, e => fill(slot('due'), loadFail(e)));
