// The answer code's "Copy code" button (finish dialog, review): copies #code, or selects it when copying is blocked.
import { t, type Key } from '../lib/i18n.ts';
import { lang } from './app.ts';

export function bindCopy(el: HTMLElement): void {
  el.querySelector('[data-act=copy]')!.addEventListener('click', () => {
    const code = el.querySelector<HTMLTextAreaElement>('#code')!, say = (k: Key) => { el.querySelector('[data-copied]')!.textContent = t(k, {}, lang()); };
    const no = () => { code.select(); say('copyBlocked'); };
    try { navigator.clipboard.writeText(code.value).then(() => say('copied'), no); } catch { no(); }
  });
}
