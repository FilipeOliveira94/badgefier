// The one modal dialog (results, finish, share, backup): opens with HTML, closes with Escape or any
// [data-act=close], keeps Tab inside while open and gives focus back to what opened it. The HTML needs a heading
// with id="dlgT", which names the dialog.
let box: HTMLElement | null = null, back: Element | null = null, onClose: (() => void) | undefined;

const focusable = () => [...box!.querySelectorAll<HTMLElement>('a[href],button:not(:disabled),input,textarea,select')].filter(x => x.offsetParent !== null);

function make(): HTMLElement {
  const d = document.createElement('div');
  d.className = 'dlg'; d.id = 'dlg';
  d.setAttribute('role', 'dialog'); d.setAttribute('aria-modal', 'true'); d.setAttribute('aria-labelledby', 'dlgT');
  d.innerHTML = '<div class="in" id="dlgIn"></div>';
  d.addEventListener('click', e => { if ((e.target as Element).closest('[data-act=close]')) closeDialog(); });
  document.addEventListener('keydown', e => {
    if (!dialogOpen()) return;
    if (e.key === 'Escape') { closeDialog(); return; }
    if (e.key !== 'Tab') return;
    const f = focusable(), i = f.indexOf(document.activeElement as HTMLElement);
    if (f.length && (e.shiftKey ? i <= 0 : i === f.length - 1 || i < 0)) { e.preventDefault(); f[e.shiftKey ? f.length - 1 : 0]!.focus(); }
  });
  document.body.appendChild(d);
  return d;
}

export const dialogOpen = (): boolean => !!box?.classList.contains('on');

/** Shows the dialog and returns its content element; opening another replaces the content. */
export function openDialog(html: string, closed?: () => void): HTMLElement {
  if (!dialogOpen()) back = document.activeElement;
  box = box || make();
  onClose = closed;
  const el = box.querySelector<HTMLElement>('#dlgIn')!;
  el.innerHTML = html;
  box.classList.add('on');
  el.querySelector<HTMLElement>('button')?.focus();
  return el;
}

export function closeDialog(): void {
  if (!dialogOpen()) return;
  box!.classList.remove('on');
  if (back instanceof HTMLElement && back.isConnected) back.focus();
  back = null;
  const f = onClose; onClose = undefined; f?.();
}
