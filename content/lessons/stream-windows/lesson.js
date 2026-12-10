Badgefier.lesson('stream-windows', ctx => {
  const EV = [0.6, 1.8, 2.2, 3.1, 3.1, 5.4, 6.0, 9.5, 10.2, 10.8, 14.0, 14.0, 14.5, 19.2, 20.1, 21.0, 26.5, 27.2];
  const TX = {
    tumbling: 'Fixed size, back to back, no overlap: every event lands in exactly one window. KQL <code>bin(ts, 5m)</code>, Spark <code>window("ts","5 minutes")</code>.',
    hopping: 'Fixed size, a new window every hop, so windows overlap and one event counts in several. Spark <code>window("ts","5 minutes","2 minutes")</code>.',
    sliding: 'A window ends at each event and looks back the window size; output only changes when events arrive.',
    session: 'Events closer together than the timeout share a window; it closes after the timeout passes with no events. Spark <code>session_window("ts","3 minutes")</code>.',
    snapshot: 'Groups events that share exactly the same timestamp (here 3.1 and 14.0).'
  };
  ctx.panel.innerHTML = `
    <label>Window type<select id="wt"><option value="tumbling">Tumbling</option><option value="hopping">Hopping</option><option value="sliding">Sliding</option><option value="session">Session</option><option value="snapshot">Snapshot</option></select></label>
    <label id="wsL"><span>Window size: <b id="wsv"></b> min</span><input type="range" id="ws" min="2" max="10" value="5"></label>
    <label id="whL"><span>Hop: <b id="whv"></b> min</span><input type="range" id="wh" min="1" max="5" value="2"></label>
    <label id="wgL"><span>Session timeout: <b id="wgv"></b> min</span><input type="range" id="wg" min="1" max="6" value="3"></label>`;
  const fig = ctx.fig(380);
  fig.label('Timeline of 18 events with the windows that group them');
  const $ = ctx.$;
  function windows(type, size, hop, gap) {
    const W = [];
    if (type === 'tumbling') for (let s = 0; s < 30; s += size) W.push({ a: s, b: Math.min(30, s + size), n: EV.filter(e => e >= s && e < s + size).length });
    if (type === 'hopping') for (let s = 0; s < 30; s += hop) W.push({ a: s, b: Math.min(30, s + size), n: EV.filter(e => e >= s && e < s + size).length });
    if (type === 'sliding') [...new Set(EV)].forEach(e => W.push({ a: Math.max(0, e - size), b: e, n: EV.filter(x => x > e - size && x <= e).length }));
    if (type === 'session') { let st = EV[0], last = EV[0], n = 1; EV.slice(1).forEach(e => { if (e - last >= gap) { W.push({ a: st, b: last, tail: last + gap, n }); st = e; n = 0 } last = e; n++ }); W.push({ a: st, b: last, tail: last + gap, n }) }
    if (type === 'snapshot') { const c = {}; EV.forEach(e => c[e] = (c[e] || 0) + 1); Object.entries(c).filter(([, n]) => n > 1).forEach(([e, n]) => W.push({ a: +e - 0.15, b: +e + 0.15, n })) }
    return W;
  }
  function update() {
    const type = $('#wt').value, size = +$('#ws').value, hop = +$('#wh').value, gap = +$('#wg').value;
    $('#wsv').textContent = size; $('#whv').textContent = hop; $('#wgv').textContent = gap;
    $('#whL').style.display = type === 'hopping' ? '' : 'none';
    $('#wgL').style.display = type === 'session' ? '' : 'none';
    $('#wsL').style.display = type === 'session' || type === 'snapshot' ? 'none' : '';
    const W = windows(type, size, hop, gap), total = W.reduce((a, w) => a + w.n, 0);
    if (type === 'tumbling' && W.length === 3) ctx.reached('three-windows');
    if (type === 'session' && W.some(x => x.a <= 0.6 && x.b >= 10.8)) ctx.reached('session-merge');
    if (W.length === 2) ctx.reached('two-windows');
    ctx.say(`${TX[type]} <b>${W.length} windows</b>, counts add up to <b>${total}</b> for 18 events.`);
    fig.draw((w, h, c) => {
      const pl = 34, pr = 22, x = v => pl + (w - pl - pr) * v / 30, rowH = Math.max(12, Math.min(26, (h - 80) / Math.max(1, W.length)));
      let o = `<line x1="${pl}" x2="${w - pr}" y1="40" y2="40" stroke="${c.line}" stroke-width="2"/>`;
      for (let m = 0; m <= 30; m += w < 520 ? 10 : 5) o += `<text x="${x(m)}" y="20" fill="${c.mute}" font-size="12" text-anchor="middle">${m}m</text><line x1="${x(m)}" x2="${x(m)}" y1="34" y2="${h - 8}" stroke="${c.line}" stroke-dasharray="2 4"/>`;
      const stack = {};
      EV.forEach(e => { stack[e] = (stack[e] || 0) + 1; o += `<circle cx="${x(e)}" cy="${40 - (stack[e] - 1) * 9}" r="4.5" fill="${c.ink}"/>` });
      W.forEach((win, i) => {
        const y = 58 + i * rowH;
        if (win.tail) o += `<rect x="${x(win.b)}" y="${y}" width="${Math.max(2, x(Math.min(30, win.tail)) - x(win.b))}" height="${rowH - 4}" rx="3" fill="${c.acc}" opacity=".25"/>`;
        o += `<rect x="${x(win.a)}" y="${y}" width="${Math.max(4, x(win.b) - x(win.a))}" height="${rowH - 4}" rx="3" fill="${c.acc}" opacity="${win.n ? .85 : .3}"/>`;
        o += `<text x="${Math.min(w - pr + 4, x(Math.max(win.b, win.tail || 0)) + 6)}" y="${y + rowH - 7}" fill="${c.ink}" font-size="12">${win.n}</text>`;
      });
      return o;
    });
  }
  ['wt', 'ws', 'wh', 'wg'].forEach(id => $('#' + id).addEventListener('input', update));
  update();
});
