Badgefier.lesson('delta-files', ctx => {
  let S;
  function reset() {
    S = { day: 0, nextFile: 3, files: [{ id: 1, rows: 400, addedDay: 0, removedDay: null, deleted: false }, { id: 2, rows: 400, addedDay: 0, removedDay: null, deleted: false }], versions: [], msg: '' };
    S.versions.push({ v: 0, day: 0, op: 'CREATE TABLE', files: [1, 2] });
  }
  reset();
  const cur = () => S.versions[S.versions.length - 1].files;
  const file = id => S.files.find(f => f.id === id);
  function commit(op, files) {
    const prev = new Set(cur());
    S.versions.push({ v: S.versions.length, day: S.day, op, files });
    prev.forEach(id => { if (!files.includes(id)) file(id).removedDay = S.day });
  }
  const add = rows => { const f = { id: S.nextFile++, rows, addedDay: S.day, removedDay: null, deleted: false }; S.files.push(f); return f.id };
  const ACT = {
    append() { S.day++; commit('WRITE (append)', [...cur(), add(20)]); S.msg = 'An append adds a new small file and a new version.' },
    update() {
      S.day++; const target = cur()[0]; const f = file(target);
      commit('UPDATE', [...cur().filter(id => id !== target), add(f.rows)]);
      S.msg = `UPDATE rewrote file ${target} as a new file; ${target} is no longer referenced but still on storage.`;
      ctx.reached('update-old');
    },
    optimize() {
      S.day++; const small = cur().filter(id => file(id).rows < 200);
      if (small.length < 2) { S.msg = 'Nothing to compact: fewer than two small files.'; return }
      commit('OPTIMIZE', [...cur().filter(id => !small.includes(id)), add(small.reduce((a, id) => a + file(id).rows, 0))]);
      S.msg = `OPTIMIZE merged ${small.length} small files into one. The current version reads ${cur().length} files.`;
      if (cur().length <= 3) ctx.reached('compact');
    },
    vacuum() {
      const ret = +ctx.$('#ret').value; let n = 0;
      S.files.forEach(f => { if (!f.deleted && f.removedDay !== null && S.day - f.removedDay >= ret) { f.deleted = true; n++ } });
      S.msg = n ? `VACUUM (retain ${ret} days) deleted ${n} unreferenced file${n > 1 ? 's' : ''}.` : `VACUUM (retain ${ret} days) found nothing old enough to delete.`;
    },
    wait() { S.day += 3; S.msg = 'Three days pass.' }
  };
  ctx.panel.innerHTML = `<div class="row" style="margin-top:0"><button class="btn" data-a="append">Append batch</button><button class="btn" data-a="update">Update rows</button><button class="btn" data-a="optimize">OPTIMIZE</button></div>
    <label><span>VACUUM retention: <b id="rv"></b> days</span><input type="range" id="ret" min="0" max="10" value="7"></label>
    <div class="row" style="margin-top:0"><button class="btn pri" data-a="vacuum">VACUUM</button><button class="btn" data-a="wait">Wait 3 days</button><button class="btn" data-a="reset">Reset</button></div>
    <div class="stat" id="st"></div>`;
  ctx.stage.innerHTML = '<div style="font-weight:600;margin-bottom:8px">Files on storage</div><div id="files" style="display:flex;flex-wrap:wrap;gap:6px"></div><div class="small" style="margin-top:8px">Filled: read by the current version · outlined: unreferenced, still on storage · dashed: deleted by VACUUM</div><div style="font-weight:600;margin:14px 0 6px">Table history</div><div id="hist"></div>';
  function update() {
    ctx.$('#rv').textContent = ctx.$('#ret').value;
    const c = new Set(cur());
    ctx.$('#files').innerHTML = S.files.map(f => {
      const w = Math.max(48, Math.min(150, f.rows / 4));
      const st = f.deleted ? 'border:1.5px dashed var(--line);color:var(--mute);opacity:.5' : c.has(f.id) ? 'background:var(--acc);color:var(--accInk);border:1.5px solid var(--acc)' : 'border:1.5px solid var(--acc);color:var(--ink)';
      return `<div title="file ${f.id}: ${f.rows} MB" style="${st};width:${w}px;height:44px;border-radius:6px;display:grid;place-items:center;font-size:12px;font-weight:600">${f.deleted ? '✗' : f.rows + 'MB'}</div>`;
    }).join('');
    ctx.$('#hist').innerHTML = `<table class="mini"><thead><tr><th>version</th><th>day</th><th>operation</th><th>files</th><th>time travel</th></tr></thead><tbody>${S.versions.slice().reverse().map(v => {
      const ok = v.files.every(id => !file(id).deleted);
      return `<tr class="${v.v === S.versions.length - 1 ? 'cur' : ''}"><td>${v.v}</td><td>${v.day}</td><td>${v.op}</td><td>${v.files.length}</td><td style="color:var(--${ok ? 'ok' : 'bad'});font-weight:600">${ok ? 'readable' : 'files missing'}</td></tr>`;
    }).join('')}</tbody></table>`;
    const onDisk = S.files.filter(f => !f.deleted), unref = onDisk.filter(f => !c.has(f.id));
    if (S.versions.some(v => v.files.some(id => file(id).deleted))) ctx.reached('broken-travel');
    ctx.$('#st').innerHTML = `<div><b>${c.size}</b><span>files read now</span></div><div><b>${unref.length}</b><span>unreferenced files</span></div><div><b>${onDisk.reduce((a, f) => a + f.rows, 0)}MB</b><span>storage used</span></div><div><b>day ${S.day}</b><span>table clock</span></div>`;
    ctx.say(S.msg || 'Start by appending a few small batches.');
  }
  ctx.panel.addEventListener('click', e => { const b = e.target.closest('[data-a]'); if (!b) return; if (b.dataset.a === 'reset') { reset(); S.msg = '' } else ACT[b.dataset.a](); update() });
  ctx.$('#ret').addEventListener('input', update);
  update();
});
