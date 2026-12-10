Badgefier.lesson('capacity-throttling', ctx => {
  const H = 48, SKU = { F32: 50, F64: 100, F128: 200 };
  const STAGES = [[10, 'No throttling', 'ok'], [60, 'Interactive delay', 'flag'], [1440, 'Interactive rejection', 'bad'], [Infinity, 'Background rejection', 'bad']];
  ctx.panel.innerHTML = `<label>Capacity<select id="sku"><option>F32</option><option selected>F64</option><option>F128</option></select></label>
    <label><span>Nightly Spark job: <b id="jv"></b> capacity-hours</span><input type="range" id="job" min="0" max="40" value="12"></label>
    <label><span>Job starts at <b id="sv"></b>:00</span><input type="range" id="start" min="0" max="23" value="1"></label>
    <label><span>Interactive load 09:00–18:00: <b id="iv"></b>% of F64</span><input type="range" id="inter" min="0" max="160" step="5" value="60"></label>
    <div class="stat" id="st"></div>`;
  const fig = ctx.fig(380);
  fig.label('Hourly capacity use over two days with throttling stages');
  function simulate() {
    const cap = SKU[ctx.$('#sku').value], job = +ctx.$('#job').value * 100, start = +ctx.$('#start').value, inter = +ctx.$('#inter').value;
    const bg = Array(H).fill(0), it = Array(H).fill(0);
    for (const day of [0, 24]) for (let k = 0; k < 24; k++) { const t = day + start + k; if (t < H) bg[t] += job / 24 }   // 24-hour smoothing
    for (let t = 0; t < H; t++) if (t % 24 >= 9 && t % 24 < 18) it[t] = inter;
    let carry = 0; const rows = [];
    for (let t = 0; t < H; t++) {
      carry = Math.max(0, carry + bg[t] + it[t] - cap);
      const mins = carry / cap * 60, st = STAGES.findIndex(([lim]) => mins <= lim);
      rows.push({ t, bg: bg[t], it: it[t], mins, st });
    }
    return { cap, rows };
  }
  let prev = null;
  function update() {
    ['job', 'start', 'inter'].forEach((id, i) => ctx.$(['#jv', '#sv', '#iv'][i]).textContent = ctx.$('#' + id).value);
    const { cap, rows } = simulate(), worst = Math.max(...rows.map(r => r.st)), maxMin = Math.max(...rows.map(r => r.mins));
    const hours = s => rows.filter(r => r.st === s).length;
    const now = { sku: ctx.$('#sku').value, rest: ['job', 'start', 'inter'].map(id => ctx.$('#' + id).value).join(), worst };
    if (worst === 1) ctx.reached('delay-only');
    if (worst === 3) ctx.reached('bg-reject');
    if (prev && prev.worst > 0 && worst === 0 && prev.sku !== now.sku && prev.rest === now.rest) ctx.reached('scale-fix');
    prev = now;
    ctx.$('#st').innerHTML = `<div><b>${Math.round(maxMin)} min</b><span>peak future capacity used</span></div><div><b>${hours(1)}h</b><span>interactive delay</span></div><div><b>${hours(2) + hours(3)}h</b><span>rejections</span></div>`;
    ctx.say(`Worst stage: <b style="color:var(--${STAGES[worst][2]})">${STAGES[worst][1]}</b>. ${worst === 0 ? 'Smoothing spreads the job over 24 hours, so the capacity absorbs it.' : 'Usage above the capacity line is carried forward as debt; throttling depends on how many minutes of future capacity are already used.'}`);
    fig.draw((w, h, c) => {
      const pl = 40, pr = 8, pt = 22, pb = 26, max = Math.max(cap * 1.6, ...rows.map(r => r.bg + r.it)) * 1.05;
      const bw = (w - pl - pr) / H, y = v => h - pb - (h - pt - pb) * v / max;
      let o = '';
      rows.forEach(r => {
        const x = pl + r.t * bw;
        o += `<rect x="${x}" y="${pt - 16}" width="${bw - 1}" height="8" fill="${c[STAGES[r.st][2]]}" opacity="${r.st ? 1 : .35}"/>`;
        o += `<rect x="${x}" y="${y(r.bg)}" width="${bw - 1}" height="${h - pb - y(r.bg)}" fill="${c.acc}"/>`;
        o += `<rect x="${x}" y="${y(r.bg + r.it)}" width="${bw - 1}" height="${y(r.bg) - y(r.bg + r.it)}" fill="${c.ink}" opacity=".45"/>`;
      });
      o += `<line x1="${pl}" x2="${w - pr}" y1="${y(cap)}" y2="${y(cap)}" stroke="${c.bad}" stroke-dasharray="5 4" stroke-width="2"/><text x="${w - pr}" y="${y(cap) - 5}" fill="${c.bad}" font-size="11" text-anchor="end">capacity</text>`;
      for (let t = 0; t <= H; t += w < 520 ? 12 : 6) o += `<text x="${pl + t * bw}" y="${h - 8}" fill="${c.mute}" font-size="11" text-anchor="middle">${t % 24}h</text>`;
      o += `<rect x="${pl}" y="${pt + 4}" width="10" height="10" fill="${c.acc}"/><text x="${pl + 14}" y="${pt + 13}" fill="${c.mute}" font-size="11">background (smoothed)</text><rect x="${pl + 150}" y="${pt + 4}" width="10" height="10" fill="${c.ink}" opacity=".45"/><text x="${pl + 164}" y="${pt + 13}" fill="${c.mute}" font-size="11">interactive</text>`;
      return o;
    });
  }
  ctx.panel.addEventListener('input', update);
  update();
});
