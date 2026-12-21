// Interface strings, English and Portuguese, and t(key, vars). Same keys and wording as STR in site/index.html;
// later steps move the rest of STR here as they port each view. Content (questions, docs, lessons) stays English.
// Pages render English HTML (the default, and what crawlers read); src/scripts/settings.ts swaps every
// [data-i18n] element to Portuguese in the browser when bf-lang is "pt".
export const STR = {
  en: {
    lessons: 'Lessons', docs: 'Docs', reviews: 'Reviews', lib: 'Docs library', ilessons: 'Interactive lessons',
    settings: 'Settings', theme: 'Theme', th_dark: 'Dark', th_light: 'Light', th_system: 'System', language: 'Language',
    aboutL: 'About', contribL: 'Contribute', starL: 'Star on GitHub', concernL: 'Report a concern',
    polH: 'Unofficial · no dumps',
    polP: 'Badgefier is an independent community project for learning, not affiliated with or endorsed by any certification vendor. Every question is original and written from public documentation. Real exam content, recalled questions and dumps are strictly forbidden and are removed on report.',
    foot: 'Badgefier · an open community project for learning purposes only. Original, unofficial practice material. Exam dumps and real exam content are strictly forbidden. Not affiliated with or endorsed by Anthropic, Microsoft, AWS, Google or Databricks; product names are trademarks of their owners.',
    preview: 'Preview of the new site: this page is a placeholder. The live site is at badgefier.com.',
    notFound: 'Page not found',
  },
  pt: {
    lessons: 'Lições', docs: 'Docs', reviews: 'Revisões', lib: 'Biblioteca de docs', ilessons: 'Lições interativas',
    settings: 'Configurações', theme: 'Tema', th_dark: 'Escuro', th_light: 'Claro', th_system: 'Sistema', language: 'Idioma',
    aboutL: 'Sobre', contribL: 'Contribuir', starL: 'Dar estrela no GitHub', concernL: 'Relatar uma preocupação',
    polH: 'Não oficial · sem dumps',
    polP: 'O Badgefier é um projeto comunitário independente para aprendizado, sem afiliação ou endosso de qualquer fornecedor de certificações. Toda questão é original e escrita a partir da documentação pública. Conteúdo de prova real, questões lembradas e dumps são estritamente proibidos e removidos quando relatados.',
    foot: 'Badgefier · projeto comunitário aberto, apenas para fins de aprendizado. Material de prática original e não oficial. Dumps e conteúdo de prova real são estritamente proibidos. Sem afiliação ou endosso de Anthropic, Microsoft, AWS, Google ou Databricks; nomes de produtos são marcas de seus donos.',
    preview: 'Prévia do novo site: esta página é provisória. O site no ar está em badgefier.com.',
    notFound: 'Página não encontrada',
  },
} as const;

export type Lang = keyof typeof STR;
export type Key = keyof typeof STR.en;

// every key must exist in both languages (a missing pt string is a type error)
const _sameKeys: Record<Key, string> = STR.pt;
void _sameKeys;

export function t(key: Key, vars: Record<string, string | number> = {}, lang: Lang = 'en'): string {
  const s: string = STR[lang][key] ?? STR.en[key] ?? key;
  return s.replace(/\{(\w+)\}/g, (m, k: string) => (k in vars ? String(vars[k]) : m));
}
