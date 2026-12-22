// The question component's HTML: every kind (single, choose-N, Yes/No, put in order, dropdowns in code), before and
// after the answer is shown, with the case study, the explanation box and the current version of an updated question.
// Pure functions of their arguments; src/scripts/question.ts mounts them and handles input. Markup and wording are
// those of site/index.html (test/view/ checks them against output captured from it), with path URLs for links.
import type { AttemptQuestion } from './core/attempts.ts';
import { qScore } from './core/scoring.ts';
import type { BankEntry } from './core/sim.ts';
import { qk } from './core/storage.ts';
import type { ExamNo, Key, Question } from './core/types.ts';
import { fmtMonth, t, type Key as StrKey, type Lang, type Vars } from './i18n.ts';
import { esc, inline, md } from './md.ts';

export const L = 'ABCDEFGH';

/** The answer key as build.py writes it (data/<track>/key<N>.json); the core reads only the scored fields. */
export interface FullKey extends Key { expl?: string; why?: string[]; src?: string; ver?: string; specific?: boolean }
/** Study and Try links per topic: [url, title] (data from /<track>/study.json). */
export type StudyLinks = Record<string, { s: [string, string][]; l: [string, string][] }>;
export interface CaseSource { case?: string; caseName?: string; qs: Pick<Question, 'case'>[] }

/** What the component needs to know about where the question is shown. */
export interface QuestionCtx {
  tr: { id: string; code: string; topics?: Record<string, string> };
  /** The exam (or simulation) the question belongs to, for the report link. */
  n: ExamNo;
  lang: Lang;
  study?: StudyLinks;
  /** Repository URL; without it there is no "Report this question" link. */
  repo?: string;
  /** Page address quoted in a report. */
  href?: string;
}

export interface QuestionView {
  q: AttemptQuestion;
  /** Needed once `reveal` is on; the exam room never has it. */
  k?: FullKey | null;
  /** The saved answer string ('' = none). */
  a: string;
  /** Show the right answer and explanation instead of the controls. */
  reveal?: boolean;
  /** The recorded score of this answer (review); worked out from the key when missing. */
  score?: number | null;
  /** The exam the case study comes from; a question with its own `cs`/`cn` uses those. */
  ex?: CaseSource;
  caseOpen?: boolean;
  /** Selected case-study tab. */
  tab?: number;
  /** HTML placed between the case study and the stem (the views' "Question n of m" row). */
  meta?: string;
}

const tt = (c: QuestionCtx) => (k: StrKey, v?: Vars) => t(k, v, c.lang);

/** The answer after picking option `o`: replaces a single answer; toggles a choose-N, dropping the oldest letter when full. */
export function pick(q: Pick<Question, 'kind'>, a: string, o: string): string {
  if (q.kind[0] !== 'm') return o;
  const n = +q.kind[1]!;
  a = a.includes(o) ? a.replace(o, '') : (a.length >= n ? a.slice(1) + o : a + o);
  return a.split('').sort().join('');
}
/** The order shown: the saved one when complete, else the options as listed. */
export const orderOf = (q: Pick<Question, 'opts'>, a: string): string => a && a.length === q.opts.length ? a : L.slice(0, q.opts.length);
/** The answer with position `i` set (Yes/No statements and dropdown blanks; '-' = not set). */
export function setAt(q: Pick<Question, 'opts'>, a: string, i: number, v: string): string {
  const x = (a || '-'.repeat(q.opts.length)).split('');
  x[i] = v || '-';
  return x.join('');
}
/** The order after moving the item at `from` to `to`. */
export function moveItem(q: Pick<Question, 'opts'>, a: string, from: number, to: number): string {
  const seq = orderOf(q, a).split(''), [it] = seq.splice(from, 1);
  seq.splice(to, 0, it!);
  return seq.join('');
}

export interface CaseTab { title: string; body: string }
/** A case study split at the lines that start with `**Heading.**`. */
export function caseTabs(src: string): CaseTab[] {
  const parts: CaseTab[] = [];
  let cur: CaseTab | null = null;
  for (const ln of src.split('\n')) {
    const m = ln.match(/^\*\*(.+?)\.?\*\*\s*(.*)$/);
    if (m) { cur = { title: m[1]!, body: m[2] ? m[2] + '\n' : '' }; parts.push(cur); }
    else if (cur) cur.body += ln + '\n';
  }
  return parts.length ? parts : [{ title: 'Case', body: src }];
}
/** The case text of a question: its own (an attempt's, maybe archived) or the exam's. */
export const caseText = (v: Pick<QuestionView, 'q' | 'ex'>): string => v.q.cs != null ? v.q.cs : v.ex?.case || '';

export function caseBox(v: QuestionView, c: QuestionCtx): string {
  const { q, ex } = v;
  if (!q.case || !ex) return '';
  const name = q.cs != null ? q.cn || ex.caseName : ex.caseName;
  const tabs = caseTabs(caseText(v)), i = Math.min(v.tab || 0, tabs.length - 1);
  return `<details class="case" ${v.caseOpen ? 'open' : ''}><summary>${tt(c)('caseH', { k: esc(name), n: ex.qs.filter(x => x.case).length })}</summary><div class="ctabs" role="tablist">${tabs.map((tb, j) => `<button role="tab" data-tab="${j}" aria-selected="${j === i}">${esc(tb.title)}</button>`).join('')}</div><div class="body">${md(tabs[i]!.body)}</div></details>`;
}

/** A dropdown question's stem: a select per blank, or each blank marked right or corrected. */
export function ddStem(q: Question, a: string, k: Key | null | undefined, reveal: boolean): string {
  return md(q.stem).replace(/\{\{(\d+)\}\}/g, (_, num: string) => {
    const b = +num - 1, ch = (q.opts[b] || []) as string[], v = a[b] && a[b] !== '-' ? a[b]! : '';
    if (!reveal || !k) return `<select class="dd" data-dd="${b}" aria-label="Blank ${num}"><option value="">▾</option>${ch.map((c, j) => `<option value="${L[j]}" ${v === L[j] ? 'selected' : ''}>${esc(c)}</option>`).join('')}</select>`;
    const right = ch[L.indexOf(k.ans[b]!)], mine = v ? ch[L.indexOf(v)] : '—';
    return v === k.ans[b] ? `<span class="ddv ok">${esc(right)}</span>` : `<span class="ddv bad">${esc(mine)}</span><span class="ddv fix">${esc(right)}</span>`;
  });
}

export const stemHtml = (v: QuestionView): string => v.q.kind === 'dd' ? ddStem(v.q, v.a, v.k, !!v.reveal) : md(v.q.stem);

/** The options, statements or items: controls before the answer is shown, marked right and wrong after. */
export function bodyHtml(v: QuestionView, c: QuestionCtx): string {
  const { q, a } = v, T = tt(c), k = v.reveal ? v.k : null, opts = q.opts as string[];
  const why = (i: number) => k?.why && k.why[i] ? `<div class="ow">${inline(k.why[i])}</div>` : '';
  if (q.kind === 'dd') return '';
  if (q.kind === 'yn') return opts.map((o, i) => {
    const x = a[i] || '-';
    if (!k) return `<div class="yn"><div>${md(o)}</div><div class="seg" role="group"><button data-yn="${i}" data-v="Y" aria-pressed="${x === 'Y'}">${T('yes')}</button><button data-yn="${i}" data-v="N" aria-pressed="${x === 'N'}">${T('no')}</button></div></div>`;
    const ok = x === k.ans[i];
    return `<div class="yn ${ok ? 'ok' : 'bad'}"><div>${md(o)}${why(i)}<div class="pills"><span class="pill ${ok ? 'ok' : 'bad'}">${ok ? T('rightL') : T('wrongL')}</span><span class="pill you">${T('correctIs', { v: k.ans[i] === 'Y' ? T('yes') : T('no') })}</span></div></div><div class="seg"><span class="${ok ? 'ok' : 'bad'}">${x === 'Y' ? T('yes') : x === 'N' ? T('no') : '—'}</span></div></div>`;
  }).join('');
  if (q.kind === 'order') {
    const text = (l: string) => opts[L.indexOf(l)] ?? '';
    if (!k) {
      const seq = orderOf(q, a);
      return `<p class="hint">${T('orderHint')}</p><ol class="olist" id="olist">${seq.split('').map((l, i) => `<li class="oitem" draggable="true" data-oi="${i}"><span class="pos">${i + 1}</span><span>${inline(text(l))}</span><span class="mv"><button data-mv="${i}" data-d="-1" aria-label="Up" ${i ? '' : 'disabled'}>↑</button><button data-mv="${i}" data-d="1" aria-label="Down" ${i < seq.length - 1 ? '' : 'disabled'}>↓</button></span></li>`).join('')}</ol>${a ? '' : `<div class="row"><button class="btn" data-act="keeporder">${T('keepOrder')}</button></div>`}`;
    }
    return `<ol class="olist">${(a || k.ans).split('').map((l, i) => { const ok = a && l === k.ans[i]; return `<li class="oitem ${a ? (ok ? 'ok' : 'bad') : ''}" style="cursor:default"><span class="pos">${i + 1}</span><span>${inline(text(l))}</span><span></span></li>`; }).join('')}</ol><p class="small">${T('correctOrder', { o: k.ans.split('').map((l, i) => `${i + 1}. ${esc(text(l).replace(/`/g, ''))}`).join(' → ') })}</p>`;
  }
  const multi = q.kind[0] === 'm', need = multi ? +q.kind[1]! : 1;
  return (multi ? `<p class="hint">${need === 3 ? T('selectThree') : T('selectTwo')}</p>` : '') + `<div class="opts" role="${multi ? 'group' : 'radiogroup'}">` + opts.map((o, i) => {
    const l = L[i]!, pk = a.includes(l);
    if (!k) return `<button class="opt" role="${multi ? 'checkbox' : 'radio'}" data-o="${l}" aria-checked="${pk}"><span class="l">${l}</span><span>${md(o)}</span></button>`;
    const good = k.ans.includes(l);
    return `<div class="opt rev ${good ? 'ok' : pk ? 'bad' : ''}"><span class="l">${good ? '✓' : pk ? '✗' : l}</span><div>${md(o)}${why(i)}${good || pk ? `<div class="pills">${good ? `<span class="pill ok">${T('correctAns')}</span>` : ''}${pk ? `<span class="pill ${good ? 'ok' : 'bad'}">${T('yourAns')}</span>` : ''}</div>` : ''}</div></div>`;
  }).join('') + '</div>';
}

/** The prefilled GitHub issue for "Report this question"; '' without a repository. */
export function reportUrl(v: QuestionView, c: QuestionCtx): string {
  const { q, a } = v, k = v.k;
  if (!c.repo || !k) return '';
  const cor = ['yn', 'order', 'dd'].includes(q.kind) ? k.ans : k.ans.split('').map(l => `${l}) ${q.opts[L.indexOf(l)]}`).join('; ');
  const body = `Question: ${q.stem.replace(/\s+/g, ' ').slice(0, 400)}\nAnswer key: ${cor}\nMy answer: ${a || '(none)'}\nPage: ${c.href || ''}\n\nWhat's wrong: `;
  const p = encodeURIComponent;
  return `${c.repo.replace(/\/$/, '')}/issues/new?template=question-error.yml&title=${p(`[${c.tr.code} exam ${c.n} Q${q.n}] `)}&ref=${p(`${c.tr.id} exam ${c.n} question ${q.n} (id ${qk(q)}, rev ${q.rev || 1})`)}&problem=${p(body)}&evidence=${p(k.src || '')}`;
}

/** Verdict, explanation, Study and Try links, source and the report link. */
export function whyBox(v: QuestionView, c: QuestionCtx): string {
  const { q, a } = v, k = v.k!, T = tt(c), s = v.score ?? qScore(q, k.ans, a), st = c.study?.[k.t], rep = reportUrl(v, c);
  const links = (xs: [string, string][]) => xs.map(([u, x]) => `<a href="${esc(u)}" target="_blank" rel="noopener">${esc(x)}</a>`).join('');
  return `<div class="why"><h3>${s >= 1 ? T('rightL') : s > 0 ? T('partlyL') : a ? T('wrongL') : T('notAns')} · ${esc(c.tr.topics?.[k.t] || k.t)}</h3><div>${md(k.expl)}</div>`
    + (st?.s.length ? `<div class="links"><span class="small">${T('studyL')}</span>${links(st.s)}</div>` : '')
    + (st?.l.length ? `<div class="links"><span class="small">${T('tryL')}</span>${links(st.l)}</div>` : '')
    + `<div class="links small">${k.src ? `<a href="${esc(k.src)}" target="_blank" rel="noopener">${k.specific ? T('source') : T('sourceOutline')}</a>` : ''}${k.ver ? `<span class="mute">${T('verifiedL', { d: fmtMonth(k.ver, c.lang) })}</span>` : ''}</div>`
    + (rep ? `<div class="links"><a class="rbtn" href="${esc(rep)}" target="_blank" rel="noopener">⚑ ${T('report')}</a></div>` : '') + '</div>';
}

/** The current version of a question that was answered in an earlier one: stem, key and explanation. */
export function nowBox(now: BankEntry | null | undefined, c: QuestionCtx): string {
  if (!now) return '';
  const k = now.k as FullKey, v: QuestionView = { q: now.q, k, a: ['yn', 'order', 'dd'].includes(now.q.kind) ? k.ans : '', reveal: true };
  return `<details class="case"><summary>${tt(c)('curVer')}</summary><div class="body"><div class="stem">${stemHtml(v)}</div>${bodyHtml(v, c)}<div>${md(k.expl)}</div></div></details>`;
}

/** The whole question: case study, the view's meta row, stem, answer area and, once revealed, the explanation. */
export function renderQuestion(v: QuestionView, c: QuestionCtx): string {
  return `${caseBox(v, c)}${v.meta || ''}<div class="stem">${stemHtml(v)}</div><div class="qans">${bodyHtml(v, c)}</div>${v.reveal && v.k ? whyBox(v, c) + nowBox(v.q.now, c) : ''}`;
}
