// The share dialog: the card (lib/share-card.ts) with Post to LinkedIn, Copy image and Download. Used by the review
// (one result) and the track page's progress card.
import { t, type Lang } from '../lib/i18n.ts';
import { esc } from '../lib/md.ts';
import { paintShare, SHARE_H, SHARE_W, type ShareResult, type ShareTrack } from '../lib/share-card.ts';
import { openDialog } from './dialog.ts';

export function openShare(tr: ShareTrack, o: ShareResult, site: { url?: string; repo?: string }, lang: Lang): void {
  const c = document.createElement('canvas');
  c.width = SHARE_W; c.height = SHARE_H;
  paintShare(c.getContext('2d')!, tr, o, site.repo);
  const url = c.toDataURL('image/png'), text = t('liText', { p: o.pct, c: tr.code, n: tr.name }, lang) + (site.url ? ' ' + site.url : '');
  const el = openDialog(`<h2 id="dlgT" style="font-size:26px">${t('shareH', {}, lang)}</h2><p class="small">${t('shareP', {}, lang)}</p><img src="${url}" alt="${esc(tr.code)} ${o.pct}%" style="width:100%;border-radius:10px;border:1px solid var(--line)">
   <div class="row"><button class="btn pri" data-share="linkedin">${t('postLi', {}, lang)}</button><button class="btn" data-share="copy">${t('copyImg', {}, lang)}</button><a class="btn" href="${url}" download="badgefier-${esc(tr.id)}.png">${t('dlImg', {}, lang)}</a><button class="btn" data-act="close">${t('close', {}, lang)}</button><span class="small" role="status" data-share-msg></span></div>`);
  const say = (k: 'imgCopied' | 'imgBlocked' | 'liCopied' | 'liDl') => { const m = el.querySelector('[data-share-msg]'); if (m) m.textContent = t(k, {}, lang); };
  const copy = () => new Promise<void>((res, rej) => c.toBlob(b => {
    try { navigator.clipboard.write([new ClipboardItem({ 'image/png': b! })]).then(res, rej); } catch (e) { rej(e); }
  }));
  el.querySelector('[data-share=copy]')!.addEventListener('click', () => { copy().then(() => say('imgCopied'), () => say('imgBlocked')); });
  // LinkedIn has no way for a static page to attach an image: copy the card (or download it), then open the composer.
  el.querySelector('[data-share=linkedin]')!.addEventListener('click', () => {
    const post = () => window.open('https://www.linkedin.com/feed/?shareActive=true&text=' + encodeURIComponent(text), '_blank', 'noopener');
    copy().then(() => { say('liCopied'); post(); }, () => {
      const a = document.createElement('a');
      a.href = url; a.download = 'badgefier-result.png'; a.click();
      say('liDl'); post();
    });
  });
}
