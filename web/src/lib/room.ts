// The exam room's HTML around the question (clock and grid, Sure/Unsure, navigation, pause, the finish dialog) and
// the answer code. Pure functions of the saved state; src/scripts/exam.ts mounts them. Markup and wording are those
// of site/index.html (tests/web_room.py compares both in a browser).
import { answered } from './core/scoring.ts';
import { qk, tlimit } from './core/storage.ts';
import type { ExamNo, ExamState, Question, Track } from './core/types.ts';
import { t, type Key, type Lang } from './i18n.ts';
import { esc } from './md.ts';

/** What the room shows: the exam's questions, its state, the place, and the two display settings. */
export interface RoomView { tr: Pick<Track, 'timeLimitMin'> & { code: string }; n: ExamNo; qs: Question[]; st: ExamState; cur: number; pacing: boolean; conf: boolean; lang: Lang }

export const TYPES: Record<Question['kind'], Key> = { s: 'tSingle', m2: 'tTwo', m3: 'tThree', yn: 'tYN', order: 'tOrder', dd: 'tDD' };
const ans = (v: RoomView, q: Question) => v.st.ans[qk(q)] || '';
const isAns = (v: RoomView, q: Question) => answered(q, ans(v, q));
const nAns = (v: RoomView) => v.qs.filter(q => isAns(v, q)).length;

/** "Question n of m", its type, and a note on a question that changed since it was answered (until answered again). */
export function metaHtml(v: RoomView): string {
  const q = v.qs[v.cur]!, k = qk(q), T = (key: Key, vars = {}) => t(key, vars, v.lang);
  return `<div class="meta"><span class="qn">${T('question', { n: q.n, m: v.qs.length })}</span><span class="tag">${T(TYPES[q.kind])}</span>${q.case ? `<span class="tag">${T('caseTag')}</span>` : ''}${v.st.chg?.[k] ? `<span class="tag" data-chg style="color:var(--flag);border-color:var(--flag)" ${ans(v, q) ? 'hidden' : ''}>${T('chgTake')}</span>` : ''}</div>`;
}

export function clockText(left: number): string {
  const s = Math.max(0, left);
  return String(Math.floor(s / 60)).padStart(2, '0') + ':' + String(s % 60).padStart(2, '0');
}

/** The on-pace bar: questions answered against the time used. */
export function paceHtml(v: RoomView): string {
  const tot = tlimit(v.tr), N = v.qs.length, el = tot - Math.max(0, v.st.left), exp = Math.min(N, Math.floor(el / tot * N) + 1);
  const done = nAns(v), d = done - (exp - 1), cls = d >= 0 ? 'ok' : d > -4 ? 'flag' : 'bad';
  const lab = d > 0 ? t('pAhead', { n: d }, v.lang) : d < 0 ? t('pBehind', { n: -d }, v.lang) : t('pOk', {}, v.lang);
  return `<div class="pbar"><i style="width:${Math.min(100, done / N * 100)}%"></i><b style="left:${Math.min(100, el / tot * 100)}%"></b></div><div class="small" style="margin-top:4px"><span style="color:var(--${cls});font-weight:600">${lab}</span> · ${t('pTarget', { e: exp, c: v.cur + 1 }, v.lang)}</div>`;
}

/** The side panel; the clock, pace, count and grid cells are filled by the functions below. */
export function sideHtml(v: RoomView): string {
  const T = (key: Key, vars = {}) => t(key, vars, v.lang), on = (x: boolean) => T(x ? 'pOn' : 'pOff');
  return `<div class="card"><div class="small">${T('timeLeft', { m: v.tr.timeLimitMin || 100 })}</div><div class="clock" id="clock"></div><div id="pace"></div><button class="chip ptog" data-act="pacing" aria-pressed="${v.pacing}">${T('pacing')}: ${on(v.pacing)}</button> <button class="chip ptog" data-act="conftog" aria-pressed="${v.conf}">${T('confT')}: ${on(v.conf)}</button><div class="small" id="prog" style="margin-top:6px"></div>`
    + `<div class="grid" id="grid">${v.qs.map((q, i) => `<button class="cell" data-g="${i}" aria-label="${T('question', { n: q.n, m: v.qs.length })}">${q.n}</button>`).join('')}</div>`
    + `<div class="legend small"><span><i class="dot" style="background:var(--acc)"></i>${T('answered')}</span><span><i class="dot" style="background:var(--flag)"></i>${T('flagged')}</span>${v.conf ? `<span><i class="dot" style="background:var(--card);box-shadow:inset 0 0 0 2px var(--ink)"></i>${T('notRated')}</span>` : ''}</div></div>`
    + `<div class="card"><button class="btn pri" data-act="finish" style="width:100%;justify-content:center">${T('finish')}</button><div class="sidebtns"><button class="btn" data-act="pause"><svg width="12" height="12" viewBox="0 0 12 12" aria-hidden="true" style="vertical-align:-1px"><rect x="2" y="1" width="3" height="10" rx="1" fill="currentColor"/><rect x="7" y="1" width="3" height="10" rx="1" fill="currentColor"/></svg> ${T('pause')}</button><button class="btn" data-act="exit">${T('saveExit')}</button></div><p class="small" style="margin:10px 0 0">${T('savesLocal')}</p></div>`;
}
export const cellClass = (v: RoomView, i: number): string => {
  const q = v.qs[i]!, k = qk(q), a = isAns(v, q);
  return ['cell', a && 'done', a && v.conf && !v.st.conf[k] && 'noconf', i === v.cur && 'cur', v.st.flag[k] && 'flag'].filter(Boolean).join(' ');
};
export const progText = (v: RoomView): string => t('nAnswered', { a: nAns(v), b: v.qs.length }, v.lang);

/** Sure/Unsure and the navigation row under the question. */
export function footHtml(v: RoomView): string {
  const T = (key: Key) => t(key, {}, v.lang), k = qk(v.qs[v.cur]!), c = v.st.conf[k], fl = !!v.st.flag[k];
  return (v.conf ? `<div class="conf"><span>${T('howSure')}</span><button data-conf="s" aria-pressed="${c === 's'}">${T('sure')}</button><button data-conf="u" aria-pressed="${c === 'u'}">${T('unsure')}</button></div>` : '')
    + `<div class="nav"><button class="btn" data-act="prev" ${v.cur ? '' : 'disabled'}>${T('prev')}</button><button class="btn flag" data-act="flag" aria-pressed="${fl}">${T(fl ? 'flaggedQ' : 'flagQ')}</button><button class="btn pri" data-act="next">${T(v.cur === v.qs.length - 1 ? 'finish' : 'next')}</button></div>`;
}

export const pauseHtml = (lang: Lang): string =>
  `<div class="card"><h2 style="font-size:22px">${t('pausedH', {}, lang)}</h2><p class="small">${t('pausedP', {}, lang)}</p><div class="row"><button class="btn pri" data-act="resume">${t('resume', {}, lang)}</button><button class="btn" data-act="exit">${t('saveExit', {}, lang)}</button></div></div>`;

/** Every answer on one line, for tools/grade.py: `DP700-E1 | time 12m | 1:B! 2:-`. */
export function answerCode(v: Pick<RoomView, 'tr' | 'n' | 'qs' | 'st'>): string {
  const parts = v.qs.map(q => {
    const a = v.st.ans[qk(q)] || '', c = v.st.conf[qk(q)];
    const x = q.kind === 'yn' || q.kind === 'dd' ? q.opts.map((_, i) => a[i] || '-').join('') : a;
    return `${q.n}:${x || '-'}${c === 's' ? '!' : c === 'u' ? '?' : ''}`;
  });
  return `${v.tr.code.replace(/[^A-Z0-9]/gi, '')}-E${v.n} | time ${Math.floor((tlimit(v.tr) - Math.max(0, v.st.left)) / 60)}m | ${parts.join(' ')}`;
}

/** The finish dialog: what is unanswered or unrated (with jumps), "Mark as complete" and the answer code. */
export function finishHtml(v: RoomView): string {
  const T = (key: Key, vars = {}) => t(key, vars, v.lang), miss = v.qs.filter(q => !isAns(v, q)).map(q => q.n);
  const unr = v.conf ? v.qs.flatMap((q, i) => isAns(v, q) && !v.st.conf[qk(q)] ? [i] : []) : [];
  return `<h2 id="dlgT" style="font-size:28px">${T('finishH', { n: v.n })}</h2><p class="small">${miss.length ? T('unans', { n: miss.length, l: miss.join(', ') }) : T('allAns')} ${T('finishP')}</p>`
    + (unr.length ? `<div class="pnote exp" role="note"><b>${T('unrH', { n: unr.length })}</b><span>${T('unrP')} ${unr.slice(0, 20).map(i => `<button class="lnk" data-jump="${i}">Q${v.qs[i]!.n}</button>`).join(' ')}${unr.length > 20 ? ' …' : ''}</span></div>` : '')
    + `<div class="row"><button class="btn pri" data-act="complete">${T('markDone')}</button><button class="btn" data-act="close">${T('backExam')}</button></div><p class="small" role="alert" data-err style="color:var(--bad)"></p>`
    + `<h3 style="font-size:16px;margin-top:20px">${T('codeH')}</h3><p class="small">${T('codeP')}</p><textarea id="code" readonly aria-label="${T('codeH')}">${esc(answerCode(v))}</textarea><div class="row"><button class="btn" data-act="copy">${T('copy')}</button><span class="small" role="status" data-copied></span></div>`;
}
