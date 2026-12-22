// HTML strings for the views drawn in the browser. html`…` escapes every value it is given, so saved data (which can
// come from an imported backup file) never becomes markup. Only another html`…` result or raw() goes in as it is.
export class Html {
  readonly s: string;
  constructor(s: string) { this.s = s; }
  toString(): string { return this.s; }
}
/** Trusted HTML: section bodies and key points rendered by build.py from our own Markdown. Never saved data. */
export const raw = (s: string): Html => new Html(s);

export type Part = Html | string | number | boolean | null | undefined | Part[];

const ESC: Record<string, string> = { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' };
export const esc = (s: unknown): string => String(s ?? '').replace(/[&<>"']/g, c => ESC[c]!);

const part = (v: Part): string =>
  v instanceof Html ? v.s : Array.isArray(v) ? v.map(part).join('') : v === false || v === true || v == null ? '' : esc(v);

export const html = (strings: TemplateStringsArray, ...vals: Part[]): Html =>
  new Html(strings.reduce((a, s, i) => a + part(vals[i - 1]) + s));
