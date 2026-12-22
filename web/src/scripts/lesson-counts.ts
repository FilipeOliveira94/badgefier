// Lessons index: each card's "objectives done" count from the saved bf-lesson-<id>-done.
import { t, type Lang } from '../lib/i18n';
import { doneSet } from './lesson-data';
import { store } from './store';

const lang: Lang = store.get('bf-lang') === 'pt' ? 'pt' : 'en';
document.querySelectorAll<HTMLElement>('[data-slot=objdone]').forEach((el) => {
  const vars = { a: doneSet(store, el.dataset.lesson!).size, b: +el.dataset.total! };
  el.dataset.i18nVars = JSON.stringify(vars);
  el.textContent = t('objDone', vars, lang);
});
