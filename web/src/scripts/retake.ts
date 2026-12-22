// "Retake exam" and "Take the current version": the first click asks for a second one, which starts the exam over and
// opens it. The finished attempt stays in history.
import { startAgain, type Core, type ExamNo } from '../lib/core/index.ts';
import { t } from '../lib/i18n.ts';
import { examPath } from '../lib/routes.ts';
import { lang, type AppTrack } from './app.ts';

export async function retakeClick(core: Core, tr: AppTrack, n: ExamNo, b: HTMLButtonElement): Promise<void> {
  if (b.dataset.arm == null) { b.dataset.arm = ''; b.textContent = t('retakeSure', {}, lang()); return; }
  b.disabled = true;
  const ok = await startAgain(core, tr, n).catch(e => { console.error(e); return false; });
  if (ok) { location.href = examPath(tr.id, n); return; }
  b.disabled = false; delete b.dataset.arm;
  b.textContent = t('retakeFail', {}, lang());
}
