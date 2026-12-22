// /reviews/ (every track), /<track>/drill/ and /<track>/weak/: what is waiting, or why nothing is. Answering the
// questions here comes with the second part of #67.
import { ensureRecorded, mastery, srsDue, weakTopics } from '../lib/core/index.ts';
import { html } from '../lib/html';
import { openApp } from './app';
import { drawDue } from './nav';
import { fill, loadFail, slot, tl, view } from './view';

const main = document.querySelector<HTMLElement>('[data-due]')!, weak = main.dataset.due === 'weak';
void view(async () => {
  const { core, track } = await openApp(), tr = main.dataset.track ? track(main.dataset.track)! : null;
  for (const x of tr ? [tr] : core.tracks) if (x.status === 'ready') await ensureRecorded(core, x);
  return () => {
    const n = weak ? weakTopics(mastery(core, tr!.id)).length : srsDue(core, tr?.id).length;
    const [title, text] = weak ? [tl('weakH'), n ? tl('weakD') : tl('weakNone')]
      : n ? [tl('reviews'), tl('drillD', { n })] : [tl('revNone'), tl('revNoneP')];
    fill(slot('title'), title);
    fill(slot('due'), html`<p class="mute" data-n="${n}">${text}</p>${n > 0 && html`<p class="small">${tl('preview')}</p>`}${!weak && html`<p class="small">${tl('revP')}</p>`}
      <div class="row"><a class="btn" href="${tr ? `/${tr.id}/` : '/'}">${tr ? tl('backTo', { c: tr.code }) : 'Badgefier'}</a></div>`);
    drawDue();
  };
}, e => fill(slot('due'), loadFail(e)));
