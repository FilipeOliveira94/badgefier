// Runs one golden-capture operation against the current app (site/index.html) in the browser.
// tests/golden_capture.py injects `window.__bf` (the app's own functions, unchanged) and this file, then calls
// `__op(op)` for each step and records what it returns and how localStorage changed. The TypeScript replay in
// web/test/core/replay.ts runs the same operations on the core modules; keep the two in step.
(() => {
  const snap = () => {
    const o = {};
    for (let i = 0; i < localStorage.length; i++) { const k = localStorage.key(i); o[k] = localStorage.getItem(k); }
    return o;
  };
  const diff = (a, b) => {
    const set = {}, del = [];
    for (const k of Object.keys(b)) if (a[k] !== b[k]) set[k] = b[k];
    for (const k of Object.keys(a)) if (!(k in b)) del.push(k);
    return { set, del: del.sort() };
  };
  const wait = ms => new Promise(r => setTimeout(r, ms));
  const $ = s => document.querySelector(s);

  // Study pack, as viewPack renders it: each section in order with the topics it is for, their missed amount and
  // the missed questions linked under each topic (exam|Qn, first four, plus how many more).
  function scrapePack() {
    const secs = [...document.querySelectorAll('#app section.doc')].map(sec => {
      const why = sec.querySelectorAll(':scope > .from')[1], topics = [];
      let cur = null;
      for (const node of why ? why.childNodes : []) {
        if (node.nodeName === 'B') { cur = { label: node.textContent, missed: null, refs: [], more: 0 }; topics.push(cur); }
        else if (node.nodeType === 3 && cur) { const m = node.textContent.match(/\(([\d.]+) missed\)/); if (m) cur.missed = +m[1]; }
        else if (node.classList && node.classList.contains('packq') && cur) {
          cur.refs = [...node.querySelectorAll('a')].map(a => a.getAttribute('href').split('-review-')[1] + '|' + a.textContent.match(/Q(\d+)/)[1]);
          const mm = node.textContent.match(/\+(\d+)\s*$/); cur.more = mm ? +mm[1] : 0;
        }
      }
      return { id: sec.id.replace(/^s-/, ''), topics };
    });
    const lessons = [...document.querySelectorAll('#app .lchip')].map(a => a.getAttribute('href').replace(/^#lesson-/, ''));
    return { secs, lessons };
  }
  // Overlap panel, as overlapHtml returns it: rows (track id, percent) and the carry-over count.
  function parseOverlap(html) {
    if (!html) return null;
    const d = document.createElement('div'); d.innerHTML = html;
    const rows = [...d.querySelectorAll('.ovl a')].map(a => ({ id: a.getAttribute('href').slice(1), p: +a.querySelector('b').textContent.replace('%', '') }));
    const m = d.textContent.match(/score well on (\d+) of the (\d+)/);
    return { rows, good: m ? +m[1] : 0, total: m ? +m[2] : null };
  }
  // attemptExam returns, for an updated question, the whole current bank entry in `now`; keep its exam and id.
  const compactAttempt = A => ({ ...A, ex: { ...A.ex, qs: A.ex.qs.map(q => q.now ? { ...q, now: { e: q.now.e, id: q.now.q.id || String(q.now.q.n) } } : q) } });

  window.__snap = snap;
  window.__op = async op => {
    const B = window.__bf, T = B ? B.T() : [], tr = op.tr && T.find(x => x.id === op.tr);
    const before = snap();
    let ret = null;
    switch (op.op) {
      case 'seed': for (const [k, v] of Object.entries(op.keys)) v === null ? localStorage.removeItem(k) : localStorage.setItem(k, v); break;
      case 'raw': ret = localStorage.getItem(op.k); break;
      case 'setSt': B.S.set(`${op.tr}-e${op.n}`, op.st); break;
      case 'record': await B.record(tr, op.n, B.getSt(tr, op.n)); break;
      case 'ensureRecorded': await B.ensureRecorded(tr); break;
      case 'srsDue': ret = B.srsDue(op.tr); break;
      case 'srsAnswer': { const it = op.k ? { k: op.k } : B.srsDue(op.tr)[op.i]; if (it) B.srsAnswer(it.k, op.ok); ret = it ? it.k : null; break; }
      case 'srsNext': ret = B.srsNext(); break;
      case 'mastery': ret = B.mastery(op.tr); break;
      case 'readiness': ret = B.readiness(tr, B.mastery(op.tr)); break;
      case 'readinessOf': ret = op.ms.map(m => B.readiness(tr, m)); break;
      case 'latest': ret = B.latest(op.tr); break;
      case 'lastRec': ret = B.lastRec(op.tr, op.n); break;
      case 'sim': ret = await B.buildSim(tr, op.k); break;
      case 'take': {
        await B.viewExam(tr, op.n, 'take'); B.save();
        // leave the exam room: route() stops its clock before the next tick
        location.hash = '#about'; await wait(50); break;
      }
      case 'weak': await B.viewWeak(tr); ret = B.D ? B.D.items : null; break;
      case 'pack': await B.viewPack(tr, op.n); ret = scrapePack(); break;
      case 'overlap': ret = parseOverlap(B.overlapHtml(tr, await B.docs())); break;
      case 'attempt': ret = compactAttempt(await B.attemptExam(tr, B.hist(op.tr)[op.i])); break;
      case 'export': B.backupDlg(); ret = JSON.parse($('#dlgIn').dataset.export); $('#dlg').classList.remove('on'); break;
      case 'import': {
        B.backupDlg(); $('#code').value = op.text; await B.doImport(); ret = $('#impmsg').textContent;
        await wait(700); $('#dlg').classList.remove('on'); break; // doImport re-routes after 600 ms
      }
      case 'bkState': { const b = B.bkState(); ret = { days: b.days, has: b.has, cls: b.cls }; break; }
      case 'progress': ret = { any: B.hasAnyProgress(), progress: B.hasProgress() }; break;
      case 'score': ret = op.cases.map(c => [B.qScore(c.q, c.ans, c.a), B.answered(c.q, c.a)]); break;
      default: throw new Error('unknown op ' + op.op);
    }
    return JSON.stringify({ ret, ...diff(before, snap()) });
  };
})();
