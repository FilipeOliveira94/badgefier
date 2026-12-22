// The share card: a 1200x630 picture of a result (score ring and domain bars) in the track's colours. Draws on any
// 2D context; src/scripts/share.ts makes the canvas and the dialog. Same drawing as drawShare() in site/index.html
// (test/view/ compares every canvas call).
import { BR } from './brands.ts';

export const SHARE_W = 1200, SHARE_H = 630;
export interface ShareTrack { id: string; code: string; name: string; theme?: string; domains?: Record<string, string>; topicDomain?: Record<string, number | string> }
/** `label` is the line at the top right; `topics` is [score, count] per topic, summed here by domain. */
export interface ShareResult { label: string; pct: number; topics?: Record<string, [number, number]> }

export function paintShare(g: CanvasRenderingContext2D, tr: ShareTrack, o: ShareResult, repo?: string): void {
  const W = SHARE_W, H = SHARE_H, b = BR[tr.theme || 'hub'] || BR.hub!;
  const F = (w: number, sz: number, fam?: 'h') => `${w} ${sz}px ${fam === 'h' ? '"Space Grotesk",system-ui,sans-serif' : 'Inter,system-ui,sans-serif'}`;
  g.fillStyle = b[0]; g.fillRect(0, 0, W, H); g.fillStyle = b[2]; g.fillRect(0, 0, W, 10);
  // top row: Badgefier mark and name on the left, result label on the right
  const rr = (x: number, y: number, w: number, h: number, r: number) => { g.beginPath(); g.moveTo(x + r, y); g.arcTo(x + w, y, x + w, y + h, r); g.arcTo(x + w, y + h, x, y + h, r); g.arcTo(x, y + h, x, y, r); g.arcTo(x, y, x + w, y, r); g.closePath(); };
  g.save(); rr(64, 44, 40, 40, 11); g.fillStyle = b[2]; g.fill(); g.clip(); g.fillStyle = 'rgba(0,0,0,.32)'; g.fillRect(64 + 29, 44, 11, 40); g.fillRect(64, 44 + 29, 40, 11); g.restore();
  g.fillStyle = b[3]; g.font = F(700, 32, 'h'); g.fillText('Badgefier', 118, 75);
  g.fillStyle = b[4]; g.font = F(500, 24); g.textAlign = 'right'; g.fillText(o.label.length > 48 ? o.label.slice(0, 47) + '…' : o.label, 1136, 74); g.textAlign = 'left';
  g.fillStyle = b[2]; g.font = F(700, 84, 'h'); g.fillText(tr.code, 64, 180);
  g.fillStyle = b[3]; g.font = F(600, 34); g.fillText(tr.name, 64, 232);
  const p = o.pct, col = p >= 80 ? '#3fb950' : p >= 70 ? '#e3b341' : '#f85149';
  g.lineWidth = 26; g.strokeStyle = b[1]; g.beginPath(); g.arc(240, 420, 120, 0, 2 * Math.PI); g.stroke();
  g.strokeStyle = col; g.lineCap = 'round'; g.beginPath(); g.arc(240, 420, 120, -Math.PI / 2, -Math.PI / 2 + 2 * Math.PI * p / 100); g.stroke();
  g.fillStyle = b[3]; g.font = F(700, 76, 'h'); g.textAlign = 'center'; g.fillText(p + '%', 240, 446); g.textAlign = 'left';
  const dom: Record<string, [number, number]> = {};
  for (const [k, [s, cn]] of Object.entries(o.topics || {})) {
    const d = tr.topicDomain?.[k];
    if (!d) continue;
    const x = dom[d] = dom[d] || [0, 0];
    x[0] += s; x[1] += cn;
  }
  const ents = Object.entries(dom).sort(), step = Math.min(78, Math.floor((H - 96 - 290) / Math.max(1, ents.length)));
  const fs = step < 50 ? 19 : step < 62 ? 21 : 24, bh = step < 50 ? 7 : step < 62 ? 10 : 14, off = step < 50 ? 9 : 10;
  let y = step < 62 ? 300 : 320;
  for (const [d, [s, cn]] of ents) {
    const v = cn ? s / cn : 0, lab = tr.domains?.[d] || d;
    g.fillStyle = b[3]; g.font = F(500, fs); g.fillText(lab.length > 48 ? lab.slice(0, 47) + '…' : lab, 460, y);
    g.textAlign = 'right'; g.font = F(700, fs); g.fillText(Math.round(v * 100) + '%', 1136, y); g.textAlign = 'left';
    g.fillStyle = b[1]; g.fillRect(460, y + off, 676, bh); g.fillStyle = v >= .8 ? '#3fb950' : v >= .7 ? '#e3b341' : '#f85149'; g.fillRect(460, y + off, 676 * v, bh);
    y += step;
  }
  g.fillStyle = b[4]; g.font = F(500, 22);
  g.fillText('Badgefier · practice score, not an official result' + (repo ? ' · ' + repo.replace(/^https?:\/\//, '') : ''), 64, H - 44);
}
