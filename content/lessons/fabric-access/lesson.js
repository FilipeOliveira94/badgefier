Badgefier.lesson('fabric-access', ctx => {
  ctx.panel.innerHTML = `
    <label>Workspace role<select id="ar"><option value="none">Not in the workspace</option><option>Viewer</option><option>Contributor</option><option>Member</option><option>Admin</option></select></label>
    <div><div style="font-weight:600;font-size:14px">Lakehouse shared with</div><div class="checks">
      <label><input type="checkbox" id="pData">Read all SQL endpoint data (ReadData)</label>
      <label><input type="checkbox" id="pAll">Read all Apache Spark data (ReadAll)</label>
      <label><input type="checkbox" id="pBuild">Build reports (Build)</label>
      <label><input type="checkbox" id="pShare">Share (Reshare)</label></div></div>
    <div><div style="font-weight:600;font-size:14px">SQL security on dbo.Customer</div><div class="checks">
      <label><input type="checkbox" id="sRls" checked>Row-level security by region</label>
      <label><input type="checkbox" id="sDdm" checked>Email masked with email()</label>
      <label><input type="checkbox" id="sUnmask">User granted UNMASK</label></div></div>`;
  ctx.stage.innerHTML = '<table class="t res" id="ares"></table>';
  const $ = ctx.$, v = id => $('#' + id).checked;
  function update() {
    const r = $('#ar').value, inWs = r !== 'none', elev = ['Contributor', 'Member', 'Admin'].includes(r), mgr = ['Member', 'Admin'].includes(r);
    const sql = inWs || v('pData'), spark = elev || v('pAll'), rows = [];
    if (sql && !spark) ctx.reached('sql-only');
    if (r === 'Viewer' && v('pAll') && (v('sRls') || v('sDdm'))) ctx.reached('bypass');
    if (r === 'Contributor') ctx.reached('contrib');
    if (r === 'Viewer' && v('sDdm') && v('sUnmask') && !v('pAll')) ctx.reached('unmask');
    rows.push(['Query dbo.Customer with T-SQL', sql, sql ? (inWs && !v('pData') ? 'Any workspace role can read through SQL.' : 'ReadData grants SELECT through SQL.') + (v('sRls') ? ' RLS filters rows to their region.' : '') + (v('sDdm') ? (elev || v('sUnmask') ? ` Email unmasked (${elev ? 'Contributor or above sees real data' : 'UNMASK granted'}).` : ' Email shows masked.') : '') : 'Not in the workspace and no ReadData.']);
    rows.push(['Read the Delta files with Spark / OneLake', spark, spark ? (elev ? `${r} can read OneLake data.` : 'ReadAll grants Spark/OneLake access.') + ((v('sRls') || v('sDdm')) ? ' <b>SQL security does not apply here: all rows, real emails.</b>' : '') : (r === 'Viewer' ? 'Viewer can query SQL but not read files with Spark; needs ReadAll.' : 'Needs ReadAll or a Contributor+ role.')]);
    const build = elev || v('pBuild'); rows.push(['Build a report on the default semantic model', build, build ? (elev ? 'Contributor or above can build.' : 'Build permission granted.') : 'Needs Build permission.']);
    const share = mgr || v('pShare'); rows.push(['Share the lakehouse with someone else', share, share ? (mgr ? `${r} can share items.` : 'Reshare permission granted.') : (r === 'Contributor' ? "Contributors can't share or manage permissions." : 'Needs Reshare or Member/Admin.')]);
    rows.push(['Create a notebook in the workspace', elev, elev ? 'Contributor or above can create items.' : 'Needs Contributor or above.']);
    rows.push(['Add a colleague to the workspace', mgr, mgr ? 'Members and Admins can add users.' : 'Only Members and Admins can.']);
    rows.push(['Delete the workspace', r === 'Admin', 'Admin only.']);
    $('#ares').innerHTML = '<thead><tr><th>Action</th><th>Result</th><th>Why</th></tr></thead><tbody>' + rows.map(([a, ok, w]) => `<tr><td>${a}</td><td class="${ok ? 'y' : 'n'}">${ok ? 'Allowed' : 'Denied'}</td><td>${w}</td></tr>`).join('') + '</tbody>';
    ctx.say(spark && (v('sRls') || v('sDdm')) ? '<b>Exam trap:</b> this user bypasses RLS and masking through Spark. For SQL-only consumers, share with ReadData and no role above Viewer.' : 'Simplified model of documented behaviour; OneLake security roles and item-level overrides are left out.');
  }
  ctx.panel.addEventListener('input', update);
  update();
});
