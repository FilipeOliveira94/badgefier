// The small Markdown subset of question text (md() in site/index.html): fenced code, bold, inline code, bullet
// lists, one paragraph per line. Everything is escaped first, so question text and saved data never become HTML.
export const esc = (s: unknown): string =>
  String(s ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' })[c]!);

export function md(s: unknown): string {
  return String(s).split(/```/).map((p, i) => {
    if (i % 2) return '<pre><code>' + esc(p.replace(/^\w*\n/, '').replace(/\n$/, '')) + '</code></pre>';
    const h = esc(p).replace(/\*\*(.+?)\*\*/g, '<b>$1</b>').replace(/`([^`]+)`/g, '<code>$1</code>');
    let out = '', ul = false;
    for (const ln of h.split('\n')) {
      if (/^\s*- /.test(ln)) { if (!ul) { out += '<ul>'; ul = true; } out += '<li>' + ln.replace(/^\s*- /, '') + '</li>'; }
      else { if (ul) { out += '</ul>'; ul = false; } if (ln.trim()) out += '<p>' + ln + '</p>'; }
    }
    return out + (ul ? '</ul>' : '');
  }).join('');
}

/** One line of Markdown without its paragraph tags. */
export const inline = (s: unknown): string => md(s).replace(/^<p>|<\/p>$/g, '');
