Badgefier.lesson('join-strategies', ctx => {
  const FACT = 800, PARTS = 8, EXEC = 4;
  ctx.panel.innerHTML = `<div><div style="font-weight:600;font-size:14px;margin-bottom:6px">Join strategy</div><div class="seg2" id="sj"><button data-s="shuffle">Shuffle join</button><button data-s="broadcast">Broadcast join</button></div></div>
    <label><span>Dimension size: <b id="dv"></b> MB</span><input type="range" id="dim" min="5" max="400" step="5" value="5"></label>
    <div class="checks"><label><input type="checkbox" id="skew">Skewed key: one customer has 45% of the rows</label>
      <label><input type="checkbox" id="aqe">AQE skew-join handling</label><label><input type="checkbox" id="salt">Salt the hot key (×4)</label></div>
    <div class="stat" id="st"></div>`;
  const fig = ctx.fig(340);
  fig.label('Bar chart of task sizes in the join stage');
  let strat = ctx.store.get('strat', 'shuffle');
  function tasks(dim, skew, aqe, salt) {
    if (strat === 'broadcast') return Array.from({ length: PARTS }, (_, i) => ({ mb: FACT / PARTS, label: `p${i}` }));
    let parts = skew ? [FACT * .45, ...Array(PARTS - 1).fill(FACT * .55 / (PARTS - 1))] : Array(PARTS).fill(FACT / PARTS);
    parts = parts.map((mb, i) => ({ mb: mb + dim / PARTS, label: `k${i}`, hot: skew && i === 0 }));
    if (skew && salt) { const hot = parts.shift(); parts = [...Array(4)].map((_, j) => ({ mb: hot.mb / 4 + dim / PARTS, label: `k0-s${j}`, fixed: 'salt' })).concat(parts) }
    if (aqe) { const med = [...parts].map(p => p.mb).sort((a, b) => a - b)[Math.floor(parts.length / 2)]; parts = parts.flatMap(p => p.mb > 2.5 * med ? [...Array(Math.ceil(p.mb / med))].map((_, j, arr) => ({ mb: p.mb / arr.length, label: `${p.label}.${j}`, fixed: 'aqe' })) : [p]) }
    return parts;
  }
  function update() {
    const dim = +ctx.$('#dim').value, skew = ctx.$('#skew').checked, aqe = ctx.$('#aqe').checked, salt = ctx.$('#salt').checked;
    ctx.store.set('strat', strat);
    ctx.$('#dv').textContent = dim;
    ctx.$('#sj').querySelectorAll('button').forEach(b => b.setAttribute('aria-pressed', b.dataset.s === strat));
    ctx.$('#aqe').disabled = ctx.$('#salt').disabled = strat === 'broadcast';
    const T = tasks(dim, skew, aqe && strat === 'shuffle', salt && strat === 'shuffle');
    const moved = strat === 'broadcast' ? dim * EXEC : FACT + dim, slow = Math.max(...T.map(t => t.mb)), avg = T.reduce((a, t) => a + t.mb, 0) / T.length;
    if (strat === 'shuffle' && skew && !aqe && !salt) ctx.reached('skew-seen');
    if (strat === 'shuffle' && skew && slow / 50 < 2.5) ctx.reached('skew-fixed');
    if (strat === 'broadcast' && dim > 100) ctx.reached('bad-broadcast');
    ctx.$('#st').innerHTML = `<div><b>${Math.round(moved)} MB</b><span>moved over network</span></div><div><b>${(slow / 50).toFixed(1)}s</b><span>slowest task</span></div><div><b>${T.length}</b><span>tasks</span></div>`;
    let msg;
    if (strat === 'broadcast') msg = dim > 100 ? `<b style="color:var(--bad)">Risky:</b> each of ${EXEC} executors must hold a ${dim} MB copy in memory; large broadcasts cause out-of-memory errors and slow the driver.` : `Broadcast copies the ${dim} MB dimension to ${EXEC} executors; the fact table never moves, so skew in the join key doesn't matter.${dim > 10 ? ' Above the 10 MB default threshold Spark won\'t do this automatically; use a broadcast hint or raise the threshold.' : ''}`;
    else msg = skew && slow > 2 * avg ? `One task holds ${Math.round(slow)} MB while the average is ${Math.round(avg)} MB: the whole stage waits for it. That's skew.` : skew ? 'The hot key is split, so tasks are balanced again.' : `Both sides are shuffled by key: ${Math.round(moved)} MB crosses the network.${dim <= 10 ? ' A dimension this small would be broadcast automatically.' : ''}`;
    ctx.say(msg);
    fig.draw((w, h, c) => {
      const pl = 64, pr = 60, top = 10, bh = Math.max(10, Math.min(26, (h - 30) / T.length - 4)), max = Math.max(slow, 200);
      let o = '';
      T.forEach((t, i) => {
        const y = top + i * (bh + 4), bw = (w - pl - pr) * t.mb / max;
        o += `<text x="${pl - 8}" y="${y + bh - 4}" fill="${c.mute}" font-size="11" text-anchor="end">${t.label}</text>`;
        o += `<rect x="${pl}" y="${y}" width="${Math.max(2, bw)}" height="${bh}" rx="3" fill="${t.hot && !t.fixed ? c.bad : c.acc}" opacity="${t.fixed ? .7 : .9}"/>`;
        o += `<text x="${pl + bw + 6}" y="${y + bh - 4}" fill="${c.ink}" font-size="11">${Math.round(t.mb)} MB</text>`;
      });
      return o;
    });
  }
  ctx.$('#sj').addEventListener('click', e => { const b = e.target.closest('button'); if (b) { strat = b.dataset.s; update() } });
  ctx.panel.addEventListener('input', update);
  update();
});
