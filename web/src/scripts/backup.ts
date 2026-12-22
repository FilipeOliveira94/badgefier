// "Back up progress" (backupDlg and doImport in site/index.html): download, copy, import from a file or pasted text.
// Any element with data-act="backup" opens it. The reminder's date moves only after a download or a copy that worked.
import { exportBackup, importBackup, markBackedUp } from '../lib/core/index.ts';
import { html } from '../lib/html';
import { openApp } from './app';
import { openDialog } from './dialog';
import { REDRAW, tl } from './view';

async function open() {
  const { core } = await openApp(), data = exportBackup(core);
  const d = openDialog(html`<h2 id="dlgT" style="font-size:26px">${tl('backupH')}</h2><p class="small">${tl('backupP')}</p>
    <div class="row"><button class="btn pri" data-b="save">${tl('download')}</button><button class="btn" data-b="copy">${tl('copyBackup')}</button><span class="small" id="copied" role="status"></span></div>
    <h3 style="font-size:16px;margin-top:18px">${tl('importH')}</h3><p class="small">${tl('importP')}</p>
    <input type="file" id="impf" accept="application/json,.json" aria-label="${tl('importH')}" style="margin-top:6px;max-width:100%"><textarea id="code" aria-label="${tl('pasteHere')}" placeholder="${tl('pasteHere')}" style="margin-top:8px"></textarea>
    <div class="row"><button class="btn" data-b="import">${tl('importB')}</button><button class="btn" data-act="close">${tl('close')}</button><span class="small" id="impmsg" role="status"></span></div>`.s);
  const $ = <T extends HTMLElement>(sel: string) => d.querySelector<T>(sel)!;
  const box = $<HTMLTextAreaElement>('#code'), say = (id: string, text: string) => { $(id).textContent = text; };
  const done = () => { markBackedUp(core); document.dispatchEvent(new Event(REDRAW)); };

  $('[data-b="save"]').addEventListener('click', () => {
    const a = document.createElement('a'), url = URL.createObjectURL(new Blob([data], { type: 'application/json' }));
    a.href = url;
    a.download = `badgefier-progress-${new Date(core.now()).toISOString().slice(0, 10)}.json`;
    a.click();
    setTimeout(() => URL.revokeObjectURL(url), 60000);
    done(); say('#copied', tl('noDownload'));
  });
  $('[data-b="copy"]').addEventListener('click', async () => {
    try { await navigator.clipboard.writeText(data); done(); say('#copied', tl('copied')); }
    catch { box.value = data; box.select(); say('#copied', tl('copyInBox')); }
  });
  $<HTMLInputElement>('#impf').addEventListener('change', async e => {
    const f = (e.target as HTMLInputElement).files?.[0];
    if (f) box.value = await f.text();
  });
  $('[data-b="import"]').addEventListener('click', async () => {
    try {
      say('#impmsg', tl('imported', { n: await importBackup(core, box.value) }));
      setTimeout(() => location.reload(), 600); // every view, the theme and the language start over from the imported data
    } catch (e) { say('#impmsg', tl('importFail', { e: (e as Error).message })); }
  });
}

document.addEventListener('click', e => {
  if ((e.target as HTMLElement).closest('[data-act="backup"]')) void open().catch(console.error);
});
