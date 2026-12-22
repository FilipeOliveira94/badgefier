// Settings island: theme (dark | light | system) and language (en | pt), on every page.
// Uses the same localStorage keys as the current app (bf-theme, bf-lang, JSON-encoded), so a choice made on
// one site holds on the other. The inline script in Base.astro applies bf-theme before first paint.
import { STR, t, type Key, type Lang, type Vars } from '../lib/i18n';

const S = {
  get(k: string): unknown { try { return JSON.parse(localStorage.getItem(k) ?? 'null'); } catch { return null; } },
  set(k: string, v: unknown) { try { localStorage.setItem(k, JSON.stringify(v)); } catch { /* storage blocked */ } },
};
const root = document.documentElement;
const themeMode = () => { const m = S.get('bf-theme'); return m === 'light' || m === 'system' ? m : 'dark'; };
const lang = (): Lang => (S.get('bf-lang') === 'pt' ? 'pt' : 'en');

function applyLang(l: Lang) {
  root.lang = l === 'pt' ? 'pt-BR' : 'en';
  document.querySelectorAll<HTMLElement>('[data-i18n]').forEach((el) => {
    const key = el.dataset.i18n as Key;
    if (!(key in STR[l])) return;
    let vars: Vars = {};
    try { vars = JSON.parse(el.dataset.i18nVars || '{}') as Vars; } catch { /* keep the key's raw text */ }
    el.textContent = t(key, vars, l);
  });
  // long bilingual blocks (About): one element per language, the other hidden
  document.querySelectorAll<HTMLElement>('[data-lang-block]').forEach((el) => { el.hidden = el.dataset.langBlock !== l; });  // data-i18n-attr="aria-label:settings title:settings"
  document.querySelectorAll<HTMLElement>('[data-i18n-attr]').forEach((el) => {
    for (const pair of (el.dataset.i18nAttr || '').split(' ')) {
      const [attr, key] = pair.split(':');
      const s = attr && key ? STR[l][key as Key] : undefined;
      if (attr && s) el.setAttribute(attr, s);
    }
  });
  document.querySelectorAll<HTMLElement>('[data-lang]').forEach((b) => b.setAttribute('aria-pressed', String(b.dataset.lang === l)));
}

function applyTheme(m: string) {
  root.dataset.bfTheme = m;
  document.querySelectorAll<HTMLElement>('[data-theme-set]').forEach((b) => b.setAttribute('aria-pressed', String(b.dataset.themeSet === m)));
}

const gear = document.querySelector<HTMLButtonElement>('[data-act=settings]');
const panel = document.getElementById('setp');
const open = (on: boolean) => { panel?.classList.toggle('on', on); gear?.setAttribute('aria-expanded', String(on)); };

gear?.addEventListener('click', () => {
  const on = !panel?.classList.contains('on');
  open(on);
  if (on) panel?.querySelector<HTMLElement>('button[aria-pressed=true]')?.focus();
});
panel?.addEventListener('click', (e) => {
  const b = (e.target as HTMLElement).closest<HTMLButtonElement>('button');
  if (!b) return;
  if (b.dataset.themeSet) { S.set('bf-theme', b.dataset.themeSet); applyTheme(b.dataset.themeSet); }
  if (b.dataset.lang === 'en' || b.dataset.lang === 'pt') { S.set('bf-lang', b.dataset.lang); applyLang(b.dataset.lang); document.dispatchEvent(new Event('bf:redraw')); }
});
document.addEventListener('click', (e) => {
  if (panel?.classList.contains('on') && !(e.target as HTMLElement).closest('.set')) open(false);
}, true);
document.addEventListener('keydown', (e) => {
  if (e.key === 'Escape' && panel?.classList.contains('on')) { open(false); gear?.focus(); }
});

applyTheme(themeMode());
applyLang(lang());
