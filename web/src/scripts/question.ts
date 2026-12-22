// Mounts the question component in an element and handles its input: mouse, touch and keyboard, for every kind. The
// views (exam room, review, drill, weak-topic quiz) own what surrounds it (navigation, Sure/Unsure, "Check answer")
// and decide what to do with each answer.
//
//   const qv = mountQuestion(el, { q, a: saved, ex, caseOpen: true }, ctx, { onAnswer: a => save(a) });
//   qv.set({ q: next, a: '' });          // another question
//   qv.set({ k: key, reveal: true });    // instant feedback: show the right answer and the explanation
import { bodyHtml, caseTabs, caseText, moveItem, orderOf, pick, renderQuestion, setAt, type QuestionCtx, type QuestionView } from '../lib/question.ts';
import { md } from '../lib/md.ts';

export interface QuestionHandlers {
  /** The answer after each change, in the saved format. Not called while the answer is shown or the question is locked. */
  onAnswer?(a: string): void;
  /** The case study was opened or closed (also once after rendering an open one, as the browser reports it). */
  onCaseToggle?(open: boolean): void;
}
export interface MountedQuestion {
  readonly view: Readonly<QuestionView>;
  /** Changes the view (and the context, for a language switch) and renders again. */
  set(v?: Partial<QuestionView>, c?: Partial<QuestionCtx>): void;
  /** Locked: no input, and out of reach of the keyboard (a paused exam). */
  lock(on: boolean): void;
  destroy(): void;
}

const mounted = new WeakMap<HTMLElement, MountedQuestion>();

/** Mounting again on the same element replaces the earlier mount, so an input is never handled twice. */
export function mountQuestion(el: HTMLElement, view: QuestionView, ctx: QuestionCtx, on: QuestionHandlers = {}): MountedQuestion {
  mounted.get(el)?.destroy();
  let v = { ...view }, c = { ...ctx }, locked = false, from: number | null = null;
  const off = new AbortController(), o = { signal: off.signal };
  const editable = () => !locked && !v.reveal;
  const render = () => { el.innerHTML = renderQuestion(v, c); };

  // An answer updates the pressed controls in place, so keyboard focus and the case study's scroll stay put; only a
  // new order redraws its list. `focus` says which item to follow after a move.
  function answer(a: string, focus?: { i: number; d: number }) {
    v.a = a;
    if (v.q.kind === 'order') {
      const box = el.querySelector('.qans')!, had = box.contains(document.activeElement);
      box.innerHTML = bodyHtml(v, c);
      if (had) {
        const at = (i: number, d: number) => box.querySelector<HTMLButtonElement>(`[data-mv="${i}"][data-d="${d}"]:not(:disabled)`);
        (focus ? at(focus.i, focus.d) || at(focus.i, -focus.d) : at(0, 1))?.focus();
      }
    } else {
      el.querySelectorAll<HTMLElement>('.qans [data-o]').forEach(b => b.setAttribute('aria-checked', String(a.includes(b.dataset.o!))));
      el.querySelectorAll<HTMLElement>('.qans [data-yn]').forEach(b => b.setAttribute('aria-pressed', String(a[+b.dataset.yn!] === b.dataset.v)));
    }
    on.onAnswer?.(a);
  }

  el.addEventListener('click', e => {
    const b = (e.target as Element).closest<HTMLButtonElement>('button');
    if (!b || !el.contains(b)) return;
    const d = b.dataset;
    if (d.tab != null) {
      v.tab = +d.tab;
      const box = b.closest('details')!;
      box.querySelectorAll('[data-tab]').forEach(x => x.setAttribute('aria-selected', String(x === b)));
      box.querySelector('.body')!.innerHTML = md(caseTabs(caseText(v))[v.tab]!.body);
      return;
    }
    if (!editable()) return;
    if (d.o) answer(pick(v.q, v.a, d.o));
    else if (d.yn) answer(setAt(v.q, v.a, +d.yn, d.v!));
    else if (d.mv) { const i = +d.mv, to = i + +d.d!; answer(moveItem(v.q, v.a, i, to), { i: to, d: +d.d! }); }
    else if (d.act === 'keeporder') answer(orderOf(v.q, ''));
  }, o);

  el.addEventListener('change', e => {
    const s = (e.target as Element).closest<HTMLSelectElement>('select.dd');
    if (s && editable()) answer(setAt(v.q, v.a, +s.dataset.dd!, s.value));
  }, o);

  // `toggle` doesn't bubble: listen on the way down, for the case study only (not "Current version").
  el.addEventListener('toggle', e => {
    const d = e.target as HTMLDetailsElement;
    if (v.q.case && v.ex && d === el.querySelector('details.case')) { v.caseOpen = d.open; on.onCaseToggle?.(d.open); }
  }, { ...o, capture: true });

  // Drag to order (mouse); touch and keyboard use the arrows.
  const item = (e: Event) => (e.target as Element).closest?.<HTMLElement>('.oitem[data-oi]') || null;
  el.addEventListener('dragstart', e => {
    const li = item(e);
    if (!li || !editable()) return;
    from = +li.dataset.oi!; li.classList.add('drag');
    if (e.dataTransfer) e.dataTransfer.effectAllowed = 'move';
  }, o);
  el.addEventListener('dragend', e => { item(e)?.classList.remove('drag'); from = null; }, o);
  el.addEventListener('dragover', e => { if (from != null && item(e)) e.preventDefault(); }, o);
  el.addEventListener('drop', e => {
    const li = item(e), was = from;
    if (!li || was == null) return;
    e.preventDefault(); from = null;
    if (editable() && was !== +li.dataset.oi!) answer(moveItem(v.q, v.a, was, +li.dataset.oi!));
  }, o);

  render();
  const self: MountedQuestion = {
    get view() { return v; },
    set(nv = {}, nc = {}) { v = { ...v, ...nv }; c = { ...c, ...nc }; from = null; render(); },
    lock(x) { locked = x; el.inert = x; },
    destroy() { off.abort(); el.innerHTML = ''; mounted.delete(el); },
  };
  mounted.set(el, self);
  return self;
}
