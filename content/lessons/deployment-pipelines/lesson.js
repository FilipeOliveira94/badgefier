Badgefier.lesson('deployment-pipelines', ctx => {
  const STAGES = ['Dev', 'Test', 'Prod'];
  const ITEMS = [['LH', 'Lakehouse'], ['SM', 'Semantic model'], ['RP', 'Report'], ['PL', 'Pipeline'], ['VL', 'Variable library']];
  let W, msg = '';
  function reset() {
    W = { Dev: { LH: { v: 1, rows: 5000 }, SM: { v: 1, server: 'sql-dev' }, RP: { v: 1, model: 'Dev' }, PL: { v: 1 }, VL: { v: 1 } }, Test: {}, Prod: {} };
    msg = 'Dev has every item. Test and Prod are empty workspaces assigned to the next stages.';
  }
  reset();
  ctx.panel.innerHTML = `<div><div style="font-weight:600;font-size:14px;margin-bottom:6px">Items to deploy</div><div class="checks">${ITEMS.map(([k, n]) => `<label><input type="checkbox" data-sel="${k}" checked>${n}</label>`).join('')}</div></div>
    <div class="checks"><label><input type="checkbox" id="rule">Data source rule on Test/Prod models (server = stage server)</label></div>
    <div class="row" style="margin-top:0"><button class="btn pri" data-d="Dev">Deploy Dev → Test</button><button class="btn" data-d="Test">Deploy Test → Prod</button></div>
    <div class="row" style="margin-top:0"><button class="btn" id="edit">Edit report in Dev</button><button class="btn" id="load">Load 1,000 rows in Dev</button><button class="btn" id="rst">Reset</button></div>`;
  ctx.stage.innerHTML = '<div class="cols3" id="lanes"></div>';
  function deploy(from) {
    const to = STAGES[STAGES.indexOf(from) + 1], src = W[from], dst = W[to];
    const sel = [...ctx.panel.querySelectorAll('[data-sel]:checked')].map(c => c.dataset.sel).filter(k => src[k]);
    if (!sel.length) { msg = `Nothing selected exists in ${from}.`; return }
    if (sel.includes('RP') && !sel.includes('SM') && !dst.SM) { ctx.reached('blocked'); msg = `<b style="color:var(--bad)">Blocked:</b> the report depends on a semantic model that doesn't exist in ${to}. Deploy the model too ("Select related").`; return }
    const notes = [];
    sel.forEach(k => {
      if (k === 'LH') { dst.LH = { v: src.LH.v, rows: dst.LH ? dst.LH.rows : 0 }; notes.push(`lakehouse definition copied, data not (${dst.LH.rows} rows in ${to})`) }
      if (k === 'SM') { const rule = ctx.$('#rule').checked; dst.SM = { v: src.SM.v, server: rule ? `sql-${to.toLowerCase()}` : src.SM.server }; notes.push(rule ? `model rebound to ${dst.SM.server} by the deployment rule` : `model still points to <b>${dst.SM.server}</b>`) }
      if (k === 'RP') { dst.RP = { v: src.RP.v, model: to }; notes.push(`report autobound to the ${to} model`) }
      if (k === 'PL') { dst.PL = { v: src.PL.v } }
      if (k === 'VL') { dst.VL = { v: src.VL.v } }
    });
    msg = `Deployed ${sel.length} item${sel.length > 1 ? 's' : ''} to ${to}: ${notes.join('; ') || 'definitions copied'}.`;
  }
  function status(stage, k) {
    const it = W[stage][k], dev = W.Dev[k];
    if (!it) return '<span class="small">not deployed</span>';
    let d = `v${it.v}${stage !== 'Dev' && dev && dev.v !== it.v ? ' <span style="color:var(--flag)">(differs from Dev)</span>' : ''}`;
    if (k === 'LH') d += ` · ${it.rows.toLocaleString()} rows`;
    if (k === 'SM') d += ` · server <b style="color:var(--${it.server === 'sql-' + stage.toLowerCase() ? 'ok' : 'bad'})">${it.server}</b>`;
    if (k === 'RP') d += ` · bound to ${it.model} model`;
    if (k === 'PL') d += W[stage].VL ? ` · runs against <b style="color:var(--ok)">${stage.toLowerCase()}-warehouse</b>` : ' · <b style="color:var(--bad)">no variable library: connection unresolved</b>';
    return d;
  }
  function update() {
    if (W.Test.SM && W.Test.SM.server === 'sql-test') ctx.reached('rule-fix');
    if (W.Prod.PL && W.Prod.VL) ctx.reached('prod-pipeline');
    ctx.$('#lanes').innerHTML = STAGES.map(s => `<div class="lane"><div style="font-family:'Space Grotesk';font-weight:600;font-size:18px;margin-bottom:8px">${s}</div>${ITEMS.map(([k, n]) => `<div class="lane-item ${W[s][k] ? '' : 'empty'}"><b>${n}</b><div class="small" style="color:var(--ink)">${status(s, k)}</div></div>`).join('')}</div>`).join('');
    ctx.say(msg);
  }
  ctx.panel.addEventListener('click', e => { const b = e.target.closest('[data-d]'); if (b) { deploy(b.dataset.d); update() } });
  ctx.$('#edit').addEventListener('click', () => { W.Dev.RP.v++; msg = 'The Dev report is now ahead of the other stages; compare shows it as different.'; update() });
  ctx.$('#load').addEventListener('click', () => { W.Dev.LH.rows += 1000; msg = 'Data changed in Dev only. Deployment never copies it.'; update() });
  ctx.$('#rst').addEventListener('click', () => { reset(); update() });
  update();
});
