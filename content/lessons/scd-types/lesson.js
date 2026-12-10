Badgefier.lesson('scd-types', ctx => {
  const BASE = [{ id: 'C1', name: 'Ana', city: 'São Paulo', seg: 'Retail' }, { id: 'C2', name: 'Bruno', city: 'Curitiba', seg: 'SMB' }];
  const CHANGES = [{ date: '2026-03-01', id: 'C1', col: 'city', val: 'Recife', text: 'Ana moves to Recife' }, { date: '2026-05-01', id: 'C2', col: 'seg', val: 'Enterprise', text: 'Bruno becomes an Enterprise customer' }];
  const FACTS = [{ f: 'F1', date: '2026-02-10', id: 'C1', amt: 100 }, { f: 'F2', date: '2026-04-05', id: 'C1', amt: 80 }, { f: 'F3', date: '2026-06-02', id: 'C2', amt: 50 }];
  let type = ctx.store.get('type', 2), step = 0;
  ctx.panel.innerHTML = `<div><div style="font-weight:600;font-size:14px;margin-bottom:6px">SCD type</div><div class="seg2" id="ty">${[1, 2, 3].map(t => `<button data-t="${t}">Type ${t}</button>`).join('')}</div></div>
    <div><div style="font-weight:600;font-size:14px;margin-bottom:6px">Changes</div><ol id="chg" class="small" style="margin:0;padding-left:18px"></ol></div>
    <div class="row" style="margin-top:0"><button class="btn pri" id="next">Apply next change</button><button class="btn" id="reset">Reset</button></div>`;
  ctx.stage.innerHTML = '<div id="dim"></div><div id="fact" style="margin-top:14px"></div><div id="rep" style="margin-top:14px"></div>';
  function dimension() {
    const applied = CHANGES.slice(0, step);
    if (type === 1) {
      const rows = BASE.map((b, i) => ({ sk: i + 1, ...b }));
      applied.forEach(c => { const r = rows.find(r => r.id === c.id); r[c.col] = c.val; r.changed = true });
      return { cols: ['sk', 'id', 'name', 'city', 'seg'], rows };
    }
    if (type === 3) {
      const rows = BASE.map((b, i) => ({ sk: i + 1, ...b, prev_city: '' }));
      applied.forEach(c => { const r = rows.find(r => r.id === c.id); if (c.col === 'city') { r.prev_city = r.city; } r[c.col] = c.val; r.changed = true });
      return { cols: ['sk', 'id', 'name', 'city', 'prev_city', 'seg'], rows };
    }
    const rows = BASE.map((b, i) => ({ sk: i + 1, ...b, from: '2026-01-01', to: '9999-12-31', cur: 1 }));
    applied.forEach(c => { const old = rows.find(r => r.id === c.id && r.cur); old.to = c.date; old.cur = 0; old.expired = true; rows.push({ ...old, sk: rows.length + 1, [c.col]: c.val, from: c.date, to: '9999-12-31', cur: 1, expired: false, added: true }) });
    return { cols: ['sk', 'id', 'name', 'city', 'seg', 'from', 'to', 'cur'], rows };
  }
  const skFor = (dim, f) => type === 2 ? dim.rows.find(r => r.id === f.id && r.from <= f.date && f.date < r.to).sk : dim.rows.find(r => r.id === f.id).sk;
  const table = (title, cols, rows, cls) => `<div style="font-weight:600;margin-bottom:6px">${title}</div><div class="scroll" style="display:block"><table class="mini"><thead><tr>${cols.map(c => `<th>${c}</th>`).join('')}</tr></thead><tbody>${rows.map(r => `<tr class="${cls ? cls(r) : ''}">${cols.map(c => `<td>${ctx.esc(r[c] ?? '')}</td>`).join('')}</tr>`).join('')}</tbody></table></div>`;
  function update() {
    ctx.store.set('type', type);
    ctx.$('#ty').querySelectorAll('button').forEach(b => b.setAttribute('aria-pressed', +b.dataset.t === type));
    ctx.$('#chg').innerHTML = CHANGES.map((c, i) => `<li style="${i < step ? '' : 'opacity:.5'}">${c.date}: ${c.text}${i < step ? ' ✓' : ''}</li>`).join('');
    ctx.$('#next').disabled = step >= CHANGES.length;
    const dim = dimension();
    if (type === 1 && step === 2) ctx.reached('type1-rewrite');
    if (type === 3 && step >= 1) ctx.reached('type3-prev');
    ctx.$('#dim').innerHTML = table('DimCustomer', dim.cols, dim.rows, r => r.added ? 'new' : r.expired ? 'gone' : r.changed ? 'cur' : '');
    const facts = FACTS.map(f => ({ ...f, customer_sk: skFor(dim, f) }));
    ctx.$('#fact').innerHTML = table('FactSales', ['f', 'date', 'customer_sk', 'amt'], facts);
    const rep = {}; facts.forEach(f => { const city = dim.rows.find(r => r.sk === f.customer_sk).city; rep[city] = (rep[city] || 0) + f.amt });
    ctx.$('#rep').innerHTML = table('Report: sales by city (join on customer_sk)', ['city', 'sales'], Object.entries(rep).map(([city, sales]) => ({ city, sales })));
    const note = { 1: 'Type 1 overwrote the city, so <b>all</b> of Ana\'s sales now report under her current city. History is lost.', 2: 'Type 2 expired the old row and inserted a new version with a new surrogate key; each sale keeps the key that was valid on its date, so the report is historically correct.', 3: 'Type 3 keeps the previous city in a column: you can compare current vs previous, but not older history, and facts still join to one row per customer.' };
    ctx.say(step ? note[type] : 'Apply a change to see how each type handles it.');
  }
  ctx.$('#ty').addEventListener('click', e => { const b = e.target.closest('button'); if (b) { type = +b.dataset.t; update() } });
  ctx.$('#next').addEventListener('click', () => { step++; update() });
  ctx.$('#reset').addEventListener('click', () => { step = 0; update() });
  update();
});
