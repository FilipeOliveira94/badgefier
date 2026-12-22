// The nav's count of reviews due, on every page. It only reads `bf-srs`, so it needs neither the catalog nor startup().
import { createCore, srsDue, type Loader } from '../lib/core/index.ts';
import { store } from './store';

const core = createCore({ storage: store.raw, tracks: [], loader: null as unknown as Loader });
export function drawDue(): void {
  const el = document.querySelector<HTMLElement>('[data-slot="navdue"]');
  if (!el) return;
  let n = 0;
  try { n = srsDue(core).length; } catch { /* a damaged bf-srs: no badge */ }
  el.textContent = String(n);
  el.hidden = !n;
}
drawDue();
