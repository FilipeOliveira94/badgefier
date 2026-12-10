Badgefier.lesson('data-skipping', ctx => {
  const LAYOUTS = {
    none: { name: 'No layout', files: () => Array.from({ length: 16 }, () => ({ d: [1, 8], c: [1, 1000] })) },
    pdate: { name: 'Partition by date', files: () => Array.from({ length: 16 }, (_, i) => ({ d: [1 + (i >> 1), 1 + (i >> 1)], c: [1, 1000] })) },
    zcust: { name: 'Z-order by customer_id', files: () => Array.from({ length: 16 }, (_, i) => ({ d: [1, 8], c: [1 + i * 62.5 | 0, (i + 1) * 62.5 | 0] })) },
    pdate_zcust: { name: 'Partition by date + Z-order customer_id', files: () => Array.from({ length: 16 }, (_, i) => ({ d: [1 + (i >> 1), 1 + (i >> 1)], c: i % 2 ? [501, 1000] : [1, 500] })) },
    zboth: { name: 'Z-order by (date, customer_id)', files: () => Array.from({ length: 16 }, (_, i) => ({ d: [1 + (i % 4) * 2, 2 + (i % 4) * 2], c: [1 + (i >> 2) * 250, ((i >> 2) + 1) * 250] })) },
    pcust: { name: 'Partition by customer_id', files: () => Array.from({ length: 1000 }, (_, i) => ({ d: [1, 8], c: [i + 1, i + 1] })) }
  };
  const QUERIES = {
    date: { name: 'WHERE date = 3', hit: f => f.d[0] <= 3 && 3 <= f.d[1] },
    cust: { name: 'WHERE customer_id = 742', hit: f => f.c[0] <= 742 && 742 <= f.c[1] },
    both: { name: 'WHERE date = 3 AND customer_id = 742', hit: f => f.d[0] <= 3 && 3 <= f.d[1] && f.c[0] <= 742 && 742 <= f.c[1] },
    range: { name: 'WHERE date BETWEEN 1 AND 2', hit: f => f.d[0] <= 2 && 1 <= f.d[1] }
  };
  let lay = ctx.store.get('lay', 'none'), q = ctx.store.get('q', 'date');
  ctx.panel.innerHTML = `<label>Table layout<select id="ly">${Object.entries(LAYOUTS).map(([k, v]) => `<option value="${k}">${v.name}</option>`).join('')}</select></label>
    <label>Query<select id="qy">${Object.entries(QUERIES).map(([k, v]) => `<option value="${k}">${v.name}</option>`).join('')}</select></label>
    <div class="small">16,000 rows: 8 dates × customers 1–1000. Each tile is a data file labelled with its min/max date (d) and customer (c).</div>
    <div class="stat" id="st"></div>`;
  ctx.$('#ly').value = lay; ctx.$('#qy').value = q;
  const fig = ctx.fig(360);
  fig.label('Data files coloured by whether the query reads or skips them');
  function update() {
    lay = ctx.$('#ly').value; q = ctx.$('#qy').value; ctx.store.set('lay', lay); ctx.store.set('q', q);
    const files = LAYOUTS[lay].files(), hits = files.map(QUERIES[q].hit), read = hits.filter(Boolean).length;
    if (q === 'date' && read === 2) ctx.reached('date-prune');
    if (files.filter(QUERIES.date.hit).length <= files.length / 2 && files.filter(QUERIES.cust.hit).length <= files.length / 2) ctx.reached('both-filters');
    if (lay === 'pcust') ctx.reached('tiny-files');
    ctx.$('#st').innerHTML = `<div><b>${files.length}</b><span>files in table</span></div><div><b>${read}</b><span>files read</span></div><div><b>${Math.round((1 - read / files.length) * 100)}%</b><span>skipped</span></div><div><b>${Math.round(16000 / files.length)}</b><span>rows per file</span></div>`;
    const tips = { none: 'Every file holds every date and customer, so min/max ranges never exclude anything.', pdate: 'Date filters prune whole partitions; customer filters still read everything.', zcust: 'Customer ranges per file are narrow, so customer filters skip most files; date filters don\'t.', pdate_zcust: 'Partitions prune by date, and Z-order narrows customers inside each partition.', zboth: 'Z-ordering on two columns gives both filters some skipping, less than a single-column layout gives one filter.', pcust: '<b style="color:var(--bad)">1,000 folders of 16 rows each.</b> Skipping looks perfect, but tiny files make every scan, write and metadata operation slow.' };
    ctx.say(tips[lay]);
    fig.draw((w, h, c) => {
      const n = files.length, cols = n > 100 ? Math.floor((w - 8) / 12) : w < 520 ? 4 : 8, tw = n > 100 ? 10 : (w - 8) / cols - 6, th = n > 100 ? 10 : 58;
      let o = '';
      files.forEach((f, i) => {
        const x = 4 + (i % cols) * (tw + (n > 100 ? 2 : 6)), y = 4 + Math.floor(i / cols) * (th + (n > 100 ? 2 : 6));
        if (y + th > h) return;
        o += `<rect x="${x}" y="${y}" width="${tw}" height="${th}" rx="${n > 100 ? 1 : 6}" fill="${hits[i] ? c.acc : 'none'}" stroke="${hits[i] ? c.acc : c.line}" stroke-width="1.5"/>`;
        if (n <= 100) o += `<text x="${x + tw / 2}" y="${y + 24}" fill="${hits[i] ? c.accInk : c.mute}" font-size="11" text-anchor="middle">d${f.d[0]}${f.d[1] !== f.d[0] ? '–' + f.d[1] : ''}</text><text x="${x + tw / 2}" y="${y + 42}" fill="${hits[i] ? c.accInk : c.mute}" font-size="11" text-anchor="middle">c${f.c[0]}–${f.c[1]}</text>`;
      });
      return o;
    });
  }
  ctx.panel.addEventListener('input', update);
  update();
});
