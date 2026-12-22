// Test-only page for the question component and the dialogs (tests/web_question.py builds and drives it). It lives
// outside src/, so it is never part of web/dist.
import '../../src/styles/theme.css';
import '../../src/styles/app.css';
import '../../src/styles/room.css';
import { renderQuestion, type QuestionCtx, type QuestionView } from '../../src/lib/question.ts';
import { openApp, studyLinks } from '../../src/scripts/app.ts';
import { mountQuestion, type MountedQuestion } from '../../src/scripts/question.ts';
import { openShare } from '../../src/scripts/share.ts';
import fixture from '../view/render.json';

const el = document.getElementById('q')!;
const ctx = { tr: fixture.track, n: 1, lang: 'en', study: fixture.study, repo: fixture.repo, href: 'x' } as unknown as QuestionCtx;
const ex = { ...fixture.case, qs: fixture.questions.map(x => x.q) };
let qv: MountedQuestion | null = null;
const H = {
  answers: [] as string[], toggles: [] as boolean[],
  mount(kind: string, o: Partial<QuestionView> = {}) {
    const { q, k } = fixture.questions.find(x => x.q.kind === kind)!;
    qv?.destroy(); H.answers = []; H.toggles = [];
    qv = mountQuestion(el, { q, k: o.reveal ? k : null, a: '', ex, caseOpen: true, ...o } as unknown as QuestionView, ctx, { onAnswer: a => H.answers.push(a), onCaseToggle: x => H.toggles.push(x) });
  },
  get qv() { return qv!; },
  /** The mounted DOM equals a fresh render of the same view. */
  fresh() { const d = document.createElement('div'); d.innerHTML = renderQuestion(qv!.view, ctx); return d.querySelector('.qans')!.innerHTML === el.querySelector('.qans')!.innerHTML; },
  share() { const s = fixture.share[0]!; openShare(s.track as never, s.o as never, { url: 'https://b.test', repo: 'https://github.com/o/r' }, 'en'); },
  /** openApp() over the page's localStorage and /data/, then one exam, key and simulation through its core. */
  async app() {
    const [a, b] = await Promise.all([openApp(), openApp()]), tr = a.track('dp700')!, planned = a.core.tracks.find(t => !t.exams.length);
    const ex = await a.core.load.exam('dp700', 1), key = await a.core.load.key('dp700', 1);
    return { same: a === b, theme: tr.theme, qs: ex.qs.length, keys: key.length, sim: a.core.label.sim(2), exam: a.core.label.exam(3), planned: !!planned, study: Object.keys(await studyLinks('nope')).length };
  },
};
Object.assign(window, { H });
