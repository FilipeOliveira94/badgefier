Badgefier.lesson('incremental-loads', ctx => {
  const NAMES = ['Ana', 'Bruno', 'Carla', 'Davi', 'Elis', 'Fabio', 'Gabi', 'Hugo', 'Iris', 'João', 'Kaio', 'Lara'];
  let S, mode = ctx.store.get('mode', 'watermark');
  function reset() {
    S = { clock: 6, next: 7, ptr: 0, src: [1, 2, 3, 4, 5, 6].map(i => ({ id: i, name: NAMES[i - 1], amt: i * 10, mod: i })), log: [], lsn: 0, tgt: [], wm: 0, last: null, total: 0 };
    S.tgt = S.src.map(r => ({ ...r })); S.wm = 6;   // initial full load done
  }
  reset();
  ctx.panel.innerHTML = `<div><div style="font-weight:600;font-size:14px;margin-bottom:6px">Load strategy</div><div class="seg2" id="md">
      <button data-m="full">Full reload</button><button data-m="watermark">Watermark</button><button data-m="cdc">CDC</button></div></div>
    <div><div style="font-weight:600;font-size:14px;margin-bottom:6px">Change the source</div><div class="row" style="margin-top:0">
      <button class="btn" id="ins">Insert</button><button class="btn" id="upd">Update</button><button class="btn" id="del">Delete</button></div></div>
    <div class="row" style="margin-top:0"><button class="btn pri" id="run">Run load</button><button class="btn" id="rst">Reset</button></div>
    <div class="stat" id="st"></div>`;
  ctx.stage.innerHTML = '<div class="cols2"><div id="src"></div><div id="tgt"></div></div>';
  const tick = () => ++S.clock;
  function act(kind) {
    if (kind === 'ins') { const r = { id: S.next, name: NAMES[(S.next - 1) % NAMES.length], amt: S.next * 10, mod: tick() }; S.next++; S.src.push(r); S.log.push({ op: 'I', row: { ...r } }) }
    if (kind === 'upd' && S.src.length) { const r = S.src[S.ptr++ % S.src.length]; r.amt += 5; r.mod = tick(); S.log.push({ op: 'U', row: { ...r } }) }
    if (kind === 'del' && S.src.length) { const r = S.src.shift(); tick(); S.log.push({ op: 'D', row: { ...r } }) }
    update();
  }
  function run() {
    let read = 0;
    if (mode === 'full') { S.tgt = S.src.map(r => ({ ...r })); read = S.src.length; S.wm = S.clock; S.lsn = S.log.length }
    if (mode === 'watermark') {
      const newWm = Math.max(S.wm, ...S.src.map(r => r.mod));
      const rows = S.src.filter(r => r.mod > S.wm && r.mod <= newWm); read = rows.length;
      rows.forEach(r => { const i = S.tgt.findIndex(t => t.id === r.id); i >= 0 ? S.tgt[i] = { ...r } : S.tgt.push({ ...r }) });
      S.wm = newWm; S.lsn = S.log.length;
    }
    if (mode === 'cdc') {
      const ch = S.log.slice(S.lsn); read = ch.length; S.del = ch.some(c => c.op === 'D');
      ch.forEach(c => { const i = S.tgt.findIndex(t => t.id === c.row.id); if (c.op === 'D') { if (i >= 0) S.tgt.splice(i, 1) } else if (i >= 0) S.tgt[i] = { ...c.row }; else S.tgt.push({ ...c.row }) });
      S.lsn = S.log.length; S.wm = Math.max(S.wm, ...S.src.map(r => r.mod), 0);
    }
    S.last = { mode, read }; S.total += read; update();
  }
  function update() {
    ctx.store.set('mode', mode);
    ctx.$('#md').querySelectorAll('button').forEach(b => b.setAttribute('aria-pressed', b.dataset.m === mode));
    const srcIds = new Set(S.src.map(r => r.id)), tgtMap = new Map(S.tgt.map(r => [r.id, r]));
    const stale = S.src.filter(r => !tgtMap.has(r.id) || tgtMap.get(r.id).amt !== r.amt).length, ghosts = S.tgt.filter(r => !srcIds.has(r.id)).length;
    const tbl = (title, rows, cls) => `<div style="font-weight:600;margin-bottom:6px">${title}</div><table class="mini"><thead><tr><th>id</th><th>name</th><th>amount</th><th>modified</th></tr></thead><tbody>${rows.map(r => `<tr class="${cls(r)}"><td>${r.id}</td><td>${r.name}</td><td>${r.amt}</td><td>t${r.mod}</td></tr>`).join('')}</tbody></table>`;
    ctx.$('#src').innerHTML = tbl('Source', S.src, r => !tgtMap.has(r.id) || tgtMap.get(r.id).amt !== r.amt ? 'cur' : '');
    ctx.$('#tgt').innerHTML = tbl('Target', S.tgt, r => !srcIds.has(r.id) ? 'gone' : '');
    const pending = S.log.length - S.lsn;
    ctx.$('#st').innerHTML = `<div><b>t${S.wm}</b><span>stored watermark</span></div><div><b>${pending}</b><span>changes in CDC log</span></div><div><b>${S.last ? S.last.read : 0}</b><span>rows read last run</span></div><div><b>${S.total}</b><span>rows read in total</span></div>`;
    const ok = !stale && !ghosts;
    if (S.last && S.last.mode === 'watermark' && S.last.read > 0 && S.last.read < S.src.length && ok) ctx.reached('cheap-correct');
    if (S.last && S.last.mode === 'watermark' && ghosts) ctx.reached('missed-delete');
    if (S.last && S.last.mode === 'cdc' && S.del && ok) ctx.reached('cdc-delete');
    ctx.say(`${S.last ? `Last run (${S.last.mode}) read ${S.last.read} row${S.last.read === 1 ? '' : 's'}. ` : ''}${ok ? '<b style="color:var(--ok)">Target matches the source.</b>' : `<b style="color:var(--bad)">Target is out of sync:</b> ${stale ? `${stale} source row${stale > 1 ? 's' : ''} missing or outdated (highlighted)` : ''}${stale && ghosts ? ', ' : ''}${ghosts ? `${ghosts} deleted row${ghosts > 1 ? 's' : ''} still in the target (struck through)` : ''}.`}`);
  }
  ctx.$('#md').addEventListener('click', e => { const b = e.target.closest('button'); if (b) { mode = b.dataset.m; update() } });
  ctx.$('#ins').addEventListener('click', () => act('ins'));
  ctx.$('#upd').addEventListener('click', () => act('upd'));
  ctx.$('#del').addEventListener('click', () => act('del'));
  ctx.$('#run').addEventListener('click', run);
  ctx.$('#rst').addEventListener('click', () => { reset(); update() });
  update();
});
