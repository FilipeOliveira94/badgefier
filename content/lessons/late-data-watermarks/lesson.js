Badgefier.lesson('late-data-watermarks', ctx => {
  // event time (min) and network delay (min) for 22 events; a few are very late
  const EV = [[0.4,.3],[1.1,.5],[1.9,.2],[2.6,6.5],[3.3,.4],[4.2,.6],[4.8,.3],[5.5,.5],[6.1,1.2],[6.9,.4],[7.7,8.5],[8.4,.3],[9.2,.6],[10.3,.4],[11.0,3.2],[11.8,.5],[12.9,.3],[13.6,.7],[14.4,4.6],[15.5,.4],[17.2,.5],[18.9,.3]]
    .map(([e, d], i) => ({ id: i, e, arr: +(e + d).toFixed(2) }));
  const WIN = 5;
  ctx.panel.innerHTML = `<label><span>Watermark delay: <b id="dv"></b> min</span><input type="range" id="d" min="0" max="10" step="0.5" value="2"></label>
    <div class="small">Tumbling windows of ${WIN} minutes. Each dot is an event: left–right is when it happened, top–bottom is when it arrived.</div>
    <div class="stat" id="st"></div>`;
  const fig = ctx.fig(420);
  fig.label('Events plotted by event time and arrival time, with the watermark line');
  function simulate(delay) {
    const byArr = [...EV].sort((a, b) => a.arr - b.arr);
    let maxSeen = -Infinity; const line = [];
    for (const ev of byArr) {
      const wm = maxSeen - delay;                       // watermark before this event is processed
      const end = Math.floor(ev.e / WIN) * WIN + WIN;    // end of the event's window
      ev.dropped = end <= wm;
      maxSeen = Math.max(maxSeen, ev.e);
      line.push([Math.max(0, maxSeen - delay), ev.arr]);
    }
    return line;
  }
  let minKeep = 0;
  for (let d = 0; d <= 10; d += 0.5) { simulate(d); if (!EV.some(e => e.dropped)) { minKeep = d; break } }
  function update() {
    const delay = +ctx.$('#d').value; ctx.$('#dv').textContent = delay;
    const line = simulate(delay), dropped = EV.filter(e => e.dropped);
    if (!dropped.length && delay === minKeep) ctx.reached('keep-all');
    const wins = [0, 5, 10, 15].map(s => ({ s, kept: EV.filter(e => !e.dropped && e.e >= s && e.e < s + WIN).length, lost: EV.filter(e => e.dropped && e.e >= s && e.e < s + WIN).length }));
    ctx.$('#st').innerHTML = `<div><b>${EV.length - dropped.length}</b><span>events counted</span></div><div><b style="color:var(--bad)">${dropped.length}</b><span>dropped as too late</span></div><div><b>${delay}m</b><span>extra state held</span></div>`;
    ctx.say(dropped.length ? `With a ${delay}-minute delay, ${dropped.length} event${dropped.length > 1 ? 's arrive' : ' arrives'} after the watermark has passed the end of ${dropped.length > 1 ? 'their' : 'its'} window and ${dropped.length > 1 ? 'are' : 'is'} dropped.` : `With a ${delay}-minute delay every event is counted, at the cost of holding each window open ${delay} minutes longer.`);
    fig.draw((w, h, c) => {
      const pl = 44, pr = 16, pt = 26, pb = 46, maxY = 24;
      const x = v => pl + (w - pl - pr) * v / 20, y = v => pt + (h - pt - pb) * v / maxY;
      let o = '';
      wins.forEach((wn, i) => {
        o += `<rect x="${x(wn.s)}" y="${pt}" width="${x(wn.s + WIN) - x(wn.s)}" height="${h - pt - pb}" fill="${c.acc}" opacity="${i % 2 ? .05 : .11}"/>`;
        o += `<text x="${(x(wn.s) + x(wn.s + WIN)) / 2}" y="${h - 24}" fill="${c.ink}" font-size="12" text-anchor="middle">${wn.kept} counted${wn.lost ? ` · ${wn.lost} lost` : ''}</text>`;
      });
      for (let m = 0; m <= 20; m += 5) o += `<text x="${x(m)}" y="16" fill="${c.mute}" font-size="11" text-anchor="middle">${m}m</text>`;
      for (let m = 0; m <= maxY; m += w < 520 ? 8 : 4) o += `<text x="${pl - 6}" y="${y(m) + 4}" fill="${c.mute}" font-size="11" text-anchor="end">${m}m</text><line x1="${pl}" x2="${w - pr}" y1="${y(m)}" y2="${y(m)}" stroke="${c.line}" stroke-dasharray="2 4"/>`;
      o += `<text x="${pl}" y="${h - 4}" fill="${c.mute}" font-size="11">event time →   arrival time ↓</text>`;
      o += `<polyline fill="none" stroke="${c.flag}" stroke-width="2" points="${line.map(([a, b]) => `${x(Math.min(20, a))},${y(b)}`).join(' ')}"/>`;
      EV.forEach(ev => {
        o += `<line x1="${x(ev.e)}" x2="${x(ev.e)}" y1="${y(ev.e)}" y2="${y(ev.arr)}" stroke="${c.line}"/>`;
        o += `<circle cx="${x(ev.e)}" cy="${y(ev.arr)}" r="5.5" fill="${ev.dropped ? c.bad : c.ok}"/>`;
      });
      o += `<text x="${w - pr}" y="${pt + 14}" fill="${c.flag}" font-size="12" text-anchor="end">watermark</text>`;
      return o;
    });
  }
  ctx.$('#d').addEventListener('input', update);
  update();
});
