// The HTML around a reviewed question: score panel, filters and grid, attempts, notes, the results popup and a past
// attempt's summary. Pure functions; src/scripts/review.ts mounts them. Markup and wording are those of
// site/index.html (tests/web_review.py compares both in a browser). Everything read from saved data is escaped: it
// can come from an imported file.
import { confAt, scoreAt, secsAt, skipAt, tally, type AttemptRow, type Filter, type Review } from './core/review.ts';
import type { BackupAge } from './core/backup.ts';
import type { AttemptQuestion, VerDiff } from './core/attempts.ts';
import { qk, r1 } from './core/storage.ts';
import type { HistRecord } from './core/types.ts';
import { t, type Key, type Lang, type Vars } from './i18n.ts';
import { esc } from './md.ts';
import { TYPES } from './room.ts';
import { attemptPath, drillPath, packPath, reviewPath, trackPath } from './routes.ts';

const T = (lang: Lang) => (k: Key, v: Vars = {}) => t(k, v, lang);
const FLAG = 'style="color:var(--flag);border-color:var(--flag)"';
const pct = (s: unknown, c: unknown) => Math.round(Number(s) / (Number(c) || 1) * 100) || 0;

export function mmss(s: number): string {
  s = Math.max(0, Math.round(s));
  return `${Math.floor(s / 60)}:${String(s % 60).padStart(2, '0')}`;
}
/** Rows of label, score, count as bars. */
export const barsHtml = (rows: [string, number, number][]): string => '<div class="bars">' + rows.map(([lab, s, c]) => {
  const p = c ? pct(s, c) : 0;
  return `<div class="bar"><span>${esc(lab)} <span class="small">${r1(s)}/${esc(c)}</span></span><b>${p}%</b><div class="tr"><i class="${p < 60 ? 'low' : p < 80 ? 'mid' : ''}" style="width:${p}%"></i></div></div>`;
}).join('') + '</div>';

/** The row above a question: its number and type, then what happened to it in this attempt. */
export function reviewMeta(r: Review, i: number, lang: Lang): string {
  const q = r.ex.qs[i]! as AttemptQuestion, w = T(lang), c = confAt(r, i), s = secsAt(r, i), tag = (x: string, a = '') => `<span class="tag" ${a}>${x}</span>`;
  const old = q.old && w(({ upd: 'oldVer', ret: 'retQ', gone: 'noCopy' } as const)[q.old]);
  return `<div class="meta"><span class="qn">${w('question', { n: q.n, m: r.ex.qs.length })}</span>${tag(w(TYPES[q.kind]))}${q.case ? tag(w('caseTag')) : ''}${r.st.flag[qk(q)] ? tag(w('flagTag'), FLAG) : ''}${c ? tag(w(c === 's' ? 'youSure' : 'youUnsure')) : ''}${old ? tag(old, FLAG) : ''}${skipAt(r, i) ? tag(w('chgRev'), FLAG) : ''}${s ? tag(`⏱ ${w('qTime', { t: mmss(s) })}`) : ''}</div>`;
}

const verParts = (d: VerDiff, w: ReturnType<typeof T>) => [d.upd && w('verUpd', { n: d.upd }), d.ret && w('verRet', { n: d.ret }), d.add && w('verAdd', { n: d.add })].filter(Boolean).join(' · ');

/** Notes above a review: an earlier attempt, one without its answers, questions changed since. */
export function notesHtml(r: Review, lang: Lang): string {
  const w = T(lang), note = (x: string) => `<div class="pnote stack" role="note">${x}</div>`;
  return (r.att ? note(`<span>${w('attOld', { d: esc(r.rec!.date) })} <a href="${esc(reviewPath(r.tr.id, r.n))}">${w('attLatest')}</a></span>`) : '')
    + (r.fix && !r.rec!.a ? note(`<span>${w('noAnsNote')}</span>`) : '')
    + (r.diff?.n ? note(`<span><b>${w('chgNote', { n: r.diff.n })}</b> ${verParts(r.diff, w)}</span>${r.att ? '' : `<span><button class="btn pri" data-act="retake">${w('takeCur')}</button></span>`}`) : '');
}

const range = (p: number): Key => p >= 80 ? 'passComf' : p >= 70 ? 'passBorder' : 'passBelow';
const right = (x: [number, number]) => x[0] ? Math.round(x[1] / x[0] * 100) : 0;

function timeHtml(r: Review, w: ReturnType<typeof T>): string {
  const v = r.ex.qs.map((_, i) => [i, secsAt(r, i)] as const).filter(([, s]) => s > 0);
  if (!v.length) return '';
  const tot = v.reduce((a, [, s]) => a + s, 0), slow = [...v].sort((a, b) => b[1] - a[1]).slice(0, 3);
  return `<div class="small" style="margin-top:8px">${w('avgTime', { a: mmss(tot / r.ex.qs.length), n: v.filter(([, s]) => s > 180).length })} · ${w('slowest')}: ${slow.map(([i, s]) => `<button class="lnk" data-g="${i}">Q${r.ex.qs[i]!.n}</button> ${mmss(s)}`).join(', ')}</div>`;
}
function attemptsHtml(r: Review, w: ReturnType<typeof T>): string {
  if (!r.atts.length) return '';
  const row = ({ r: x, i, d }: AttemptRow) => `<tr><td>${i === r.ai ? `<b>${esc(x.date)}</b>` : `<a href="${attemptPath(r.tr.id, i)}">${esc(x.date)}</a>`}</td><td class="r">${pct(x.score, x.count)}%</td><td>${!d ? '—' : w(d.n ? 'verOld' : 'verCur')}</td></tr>`;
  return `<h3 style="font-size:15px;margin:14px 0 6px">${w('attemptsEx')}</h3><table class="t"><thead><tr><th>${w('date')}</th><th class="r">${w('score')}</th><th>${w('version')}</th></tr></thead><tbody>${[...r.atts].reverse().map(row).join('')}</tbody></table>`;
}
/** Only with progress and no backup in the last 7 days. The backup dialog is on the home page (#67). */
function backupHtml(b: BackupAge, w: ReturnType<typeof T>): string {
  if (!b.has || (b.days !== null && b.days < 7)) return '';
  return `<div class="pnote save stack" role="note"><b>${w('saveH')}</b><span>${w('saveP')}</span><a class="btn pbtn ${b.cls}" href="/">${w('backupNow')} · ${b.days === null ? w('neverBackup') : w('lastBackup', { d: w('daysAgo', { n: b.days }) })}</a></div>`;
}
const STAR = '<svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2.5l2.9 6.1 6.6.8-4.9 4.6 1.3 6.6L12 17.3l-5.9 3.3 1.3-6.6-4.9-4.6 6.6-.8z"/></svg>';

/** The side panel. The grid's classes, the count and the pressed filter are set by the script as they change. */
export function reviewSide(r: Review, o: { backup: BackupAge; repo?: string }, lang: Lang): string {
  const w = T(lang), y = tally(r), id = r.tr.id;
  const chips: [Filter, Key, number][] = [['all', 'fAll', r.ex.qs.length], ['wrong', 'fWrong', y.wrong], ['sw', 'fSW', y.sureWrong], ['uw', 'fUW', y.unsureWrong], ['ur', 'fUR', y.unsureRight], ['flag', 'fFlag', y.flagged]];
  const dot = (c: string, k: Key) => `<span><i class="dot" style="background:var(--${c})"></i>${w(k)}</span>`;
  return `<div class="card"><div class="small">${w('score')}</div><div class="big">${y.pct}%</div><div class="small" style="margin-top:4px">${r1(y.score)} / ${y.count}${y.skipped ? ` (${w('chgN', { n: y.skipped })})` : ''} · ${w(range(y.pct))}</div>`
    + (y.cal.s[0] + y.cal.u[0] ? `<div class="small" style="margin-top:6px">${w('calib', { a: y.cal.s[0], b: right(y.cal.s), c: y.cal.u[0], d: right(y.cal.u) })}</div>` : '')
    + `<div class="chips" role="group">${chips.map(([f, k, c]) => `<button class="chip" data-filter="${f}" aria-pressed="false">${w(k)} ${c}</button>`).join('')}</div>`
    + `<input class="search" id="q" type="search" placeholder="${w('searchHint')}" aria-label="${w('searchQ')}"><div class="small" id="prog" role="status" style="margin-top:8px"></div>`
    + `<div class="grid" id="grid">${r.ex.qs.map((q, i) => `<button class="cell" data-g="${i}" aria-label="${w('question', { n: q.n, m: r.ex.qs.length })}">${q.n}</button>`).join('')}</div>`
    + `<div class="legend small">${dot('ok', 'right')}${dot('flag', 'partly')}${dot('bad', 'wrong')}</div>${timeHtml(r, w)}`
    + `<div class="racts"><a class="btn" href="${esc(packPath(id, r.n))}">${w('packBtn')}</a><button class="btn" data-act="share">${w('share')}</button><button class="btn" data-act="results">${w('resultsBtn')}</button>${r.att ? '' : `<button class="btn" data-act="retake">${w('retake')}</button>`}<a class="btn pri wide" href="${drillPath(id)}">▶ ${w('drillWide')}</a><button class="btn wide" data-act="code" style="font-size:13px;padding:6px 10px">${w('code')}</button></div>`
    + attemptsHtml(r, w) + backupHtml(o.backup, w)
    + (o.repo ? `<div class="card starbox"><span>${w('starP')}</span><a class="star" href="${esc(o.repo)}" target="_blank" rel="noopener">${STAR}${w('starL')}</a></div>` : '') + '</div>';
}
export function reviewCell(r: Review, i: number, cur: number, list: number[]): string {
  const s = scoreAt(r, i);
  return ['cell', s >= 1 ? 'ok' : s > 0 ? 'part' : 'bad', !list.includes(i) && 'off', i === cur && 'cur', r.st.flag[qk(r.ex.qs[i]!)] && 'flag'].filter(Boolean).join(' ');
}

/** The popup shown once per finished exam, and by the Results button. */
export function resultsHtml(r: Review, label: string, lang: Lang): string {
  const w = T(lang), y = tally(r), secs = r.ex.qs.reduce((a, _, i) => a + secsAt(r, i), 0), stat = (v: string | number, k: Key) => `<div><b>${v}</b><span class="small">${w(k)}</span></div>`;
  return `<h2 id="dlgT" style="font-size:26px">${w('resultsH')}</h2><p class="small">${esc(r.tr.code)} · ${esc(label)}</p>`
    + `<div style="display:flex;align-items:baseline;gap:14px;flex-wrap:wrap"><div class="big" style="font-size:56px">${y.pct}%</div><b style="color:var(--${y.pct >= 80 ? 'ok' : y.pct >= 70 ? 'flag' : 'bad'})">${w(range(y.pct))}</b></div>`
    + `<div class="rstat">${stat(`${r1(y.score)}/${y.count}`, 'rsCorrect')}${stat(y.blank, 'rsBlank')}${stat(secs ? mmss(secs) : '—', 'rsTime')}${stat(y.cal.s[0] ? `${right(y.cal.s)}%` : '—', 'rsSureAcc')}${stat(y.sureWrong, 'fSW')}${stat(y.unsureWrong, 'fUW')}</div>`
    + `<h3 style="font-size:16px;margin:10px 0 6px">${w('rsDomains')}</h3>${barsHtml(Object.keys(y.dom).sort().map(d => [r.tr.domains?.[d] || `Domain ${d}`, r1(y.dom[d]![0]), y.dom[d]![1]]))}`
    + `<div class="row" style="margin-top:16px"><button class="btn pri" data-act="close">${w('rsGo')}</button><a class="btn" href="${esc(packPath(r.tr.id, r.n))}">${w('packBtn')}</a></div>`;
}

/** An attempt saved before per-question results: its score and topics. */
export function summaryHtml(tr: Review['tr'], rec: HistRecord, label: string, lang: Lang): string {
  const w = T(lang);
  return `<div class="card" style="max-width:640px"><h2 style="font-size:22px">${esc(label)} · ${esc(rec.date)}</h2><div class="big">${pct(rec.score, rec.count)}%</div><p class="small">${r1(rec.score)} / ${esc(rec.count)}</p><p class="small">${w('noQrNote')}</p>${barsHtml(Object.entries(rec.topics || {}).map(([k, [s, c]]) => [tr.topics?.[k] || k, s, c]))}<p><a class="btn" href="${trackPath(tr.id)}">${w('backTrack')}</a></p></div>`;
}

/** The answer code on its own; the exam's finish dialog has the same field. */
export function codeHtml(code: string, lang: Lang): string {
  const w = T(lang);
  return `<h2 id="dlgT" style="font-size:26px">${w('code')}</h2><p class="small">${w('codeP')}</p><textarea id="code" readonly aria-label="${w('code')}">${esc(code)}</textarea><div class="row"><button class="btn pri" data-act="copy">${w('copy')}</button><button class="btn" data-act="close">${w('close')}</button><span class="small" role="status" data-copied></span></div>`;
}

export function reviewFoot(cur: number, list: number[], lang: Lang): string {
  const p = list.indexOf(cur), w = T(lang);
  return `<div class="nav"><button class="btn" data-act="prev" ${p <= 0 ? 'disabled' : ''}>${w('prev')}</button><button class="btn pri" data-act="next" ${p < 0 || p >= list.length - 1 ? 'disabled' : ''}>${w('next')}</button></div>`;
}
