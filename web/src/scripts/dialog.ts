// One modal for the whole page (native <dialog>: Esc closes it, focus stays inside and returns to the opener).
// Elements with data-act="close" close it.
import type { Html } from '../lib/html';

let el: HTMLDialogElement | null = null;
/** Opens the modal with this content; its heading must have id="dlgT". */
export function dialog(content: Html): HTMLDialogElement {
  if (!el) {
    el = document.createElement('dialog');
    el.className = 'dlg';
    el.setAttribute('aria-labelledby', 'dlgT');
    el.addEventListener('click', e => { if ((e.target as HTMLElement).closest('[data-act="close"]')) el!.close(); });
    document.body.append(el);
  }
  el.innerHTML = content.s;
  if (!el.open) el.showModal();
  return el;
}
