// Scoring (CLAUDE.md "Scoring"); tools/grade.py's score() gives the same result for every kind.
import type { Question } from './types.ts';

/**
 * Score of one answer, 0 to 1. Single: all or nothing. Choose-N: (right picks − wrong picks) / N, floored at 0.
 * Yes/No, order and dropdowns: the fraction of statements, positions or blanks right.
 */
export function qScore(q: Pick<Question, 'kind'>, ans: string, a?: string | null): number {
  const x = a || '', k = q.kind;
  if (k === 'yn' || k === 'order' || k === 'dd') {
    let s = 0;
    for (let i = 0; i < ans.length; i++) if (x[i] === ans[i]) s++;
    return s / ans.length;
  }
  if (k[0] === 'm') {
    let hit = 0, miss = 0;
    for (const c of new Set(x)) ans.includes(c) ? hit++ : miss++;
    return Math.max(0, hit - miss) / ans.length;
  }
  return x === ans ? 1 : 0;
}

/** The answer is complete: every statement or blank set, every item placed, N options picked, or one chosen. */
export function answered(q: Pick<Question, 'kind' | 'opts'>, a?: string | null): boolean {
  const x = a || '', k = q.kind;
  if (k === 'yn' || k === 'dd') return x.length === q.opts.length && !x.includes('-');
  if (k === 'order') return x.length === q.opts.length;
  if (k[0] === 'm') return x.length === +k[1]!;
  return x.length === 1;
}
