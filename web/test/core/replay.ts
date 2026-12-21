// Replays a golden scenario (captured from site/index.html by tests/golden_capture.py) on the core modules.
// Each operation mirrors what tests/golden/driver.js does in the app; where the app runs a view (taking an exam,
// a pack, the weak-topic quiz), this file calls the modules the way steps 5 and 6 will.
import { readFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import {
  answered, attemptExam, backupAge, buildSim, clearChanged, createCore, ensureRecorded, exportBackup, getSt,
  hasAnyProgress, hasProgress, hist, importBackup, KEYS, lastRec, latest, lessonsFor, loadPublic, mastery,
  MemoryStorage, missedByTopic, overlap, packWeights, qScore, r1, readiness, record, srsAnswer, srsDue, srsNextDue,
  stampRv, startup, weakItems, type Attempt, type Core, type Doc, type Lesson, type Loader, type Track,
} from '../../src/lib/core/index.ts';

export const GOLD = fileURLToPath(new URL('../golden/', import.meta.url));

interface Data {
  catalog: { tracks: Track[]; lessons: Lesson[] };
  docs: Doc[];
  banks: Record<string, { exams: Record<string, { ex: unknown; key: unknown }>; archive: unknown }>;
}
export interface Step { op: Record<string, any>; ret?: unknown; set?: Record<string, string>; del?: string[]; logs?: number }
export interface Scenario { name: string; doc: string; t0: number; steps: Step[]; grade?: number[] }

const RAW = readFileSync(GOLD + 'data.json', 'utf8');
export const loadScenario = (name: string): Scenario => JSON.parse(readFileSync(GOLD + name + '.json', 'utf8'));

/** A loader over a fresh copy of data.json; like the app's fetch cache, each file is one object for the page's life. */
function fixtureLoader(data: Data): Loader {
  const miss = (what: string) => Promise.reject(new Error('data/' + what));
  return {
    exam: (t, n) => { const e = data.banks[t]?.exams[String(n)]; return e ? Promise.resolve(e.ex as any) : miss(`${t}/exam${n}.json`); },
    key: (t, n) => { const e = data.banks[t]?.exams[String(n)]; return e ? Promise.resolve(e.key as any) : miss(`${t}/key${n}.json`); },
    archive: t => data.banks[t] ? Promise.resolve(data.banks[t].archive as any) : miss(`${t}/archive.json`),
    docs: () => Promise.resolve(data.docs),
  };
}

const plain = (x: unknown) => x === undefined ? null : JSON.parse(JSON.stringify(x));
const diff = (a: Record<string, string>, b: Record<string, string>) => {
  const set: Record<string, string> = {}, del: string[] = [];
  for (const k of Object.keys(b)) if (a[k] !== b[k]) set[k] = b[k]!;
  for (const k of Object.keys(a)) if (!(k in b)) del.push(k);
  return { set, del: del.sort() };
};
const compactAttempt = (A: Attempt) => ({ ...A, ex: { ...A.ex, qs: A.ex.qs.map(q => q.now ? { ...q, now: { e: q.now.e, id: q.now.q.id || String(q.now.q.n) } } : q) } });

/** Runs every step and returns what each gave, in the fixture's shape. */
export async function replay(sc: Scenario): Promise<Step[]> {
  const storage = new MemoryStorage();
  let now = sc.t0, logs = 0, data: Data, core!: Core;
  const page = () => {
    data = JSON.parse(RAW);
    core = createCore({ storage, tracks: data.catalog.tracks, loader: fixtureLoader(data), now: () => now, log: () => { logs++; } });
  };
  page();
  const out: Step[] = [];
  for (const { op } of sc.steps) {
    if (op.op === 'clock') { now = op.t; out.push({ op }); continue; }
    const before = storage.dump(), logs0 = logs;
    const tr = op.tr && core.tracks.find(x => x.id === op.tr)!;
    let ret: unknown = null;
    switch (op.op) {
      case 'reload': page(); await startup(core); break;
      case 'seed': for (const [k, v] of Object.entries(op.keys as Record<string, string | null>)) v === null ? storage.removeItem(k) : storage.setItem(k, v); break;
      case 'raw': ret = storage.getItem(op.k); break;
      case 'setSt': core.s.set(KEYS.examState(op.tr, op.n), op.st); break;
      case 'record': await record(core, tr, op.n, getSt(core.s, tr, op.n)); break;
      case 'ensureRecorded': await ensureRecorded(core, tr); break;
      case 'srsDue': ret = srsDue(core, op.tr); break;
      case 'srsAnswer': { const it = op.k ? { k: op.k as string } : srsDue(core, op.tr)[op.i]; if (it) srsAnswer(core, it.k, op.ok); ret = it ? it.k : null; break; }
      case 'srsNext': { const ms = srsNextDue(core); ret = ms ? new Date(ms).toLocaleDateString('en-US', { timeZone: 'UTC' }) : '—'; break; }
      case 'mastery': ret = mastery(core, op.tr); break;
      case 'readiness': ret = readiness(tr, mastery(core, op.tr)); break;
      case 'readinessOf': ret = (op.ms as Record<string, [number, number]>[]).map(m => readiness(tr, m)); break;
      case 'latest': ret = latest(core, op.tr); break;
      case 'lastRec': ret = lastRec(core, op.tr, op.n); break;
      case 'sim': ret = await buildSim(core, tr, op.k); break;
      case 'take': {
        // viewExam(tr, n, 'take') on an unfinished exam, then the exam room's save()
        const st = getSt(core.s, tr, op.n), ex = await loadPublic(core, tr, op.n), key = KEYS.examState(tr.id, op.n);
        if (clearChanged(st, ex.qs)) core.s.set(key, st);
        st.cur = Math.min(st.cur || 0, ex.qs.length - 1);
        stampRv(st, ex.qs);
        core.s.set(key, st);
        break;
      }
      case 'weak': await ensureRecorded(core, tr); ret = await weakItems(core, tr); break;
      case 'pack': {
        await ensureRecorded(core, tr);
        const docs = await core.load.docs(), P = packWeights(core, tr, docs, op.n), mq = await missedByTopic(core, tr, op.n);
        ret = {
          secs: P.secs.map(x => ({
            id: x.d.id + '--' + x.s.id,
            topics: x.ts.map(k => ({ label: (tr.topics || {})[k] || k, missed: r1(P.miss[k]!), refs: (mq[k] || []).slice(0, 4).map(({ e, q }) => `${e}|${q.n}`), more: Math.max(0, (mq[k] || []).length - 4) })),
          })),
          lessons: lessonsFor(data!.catalog.lessons, Object.keys(P.tagW)).map(l => l.id),
        };
        break;
      }
      case 'overlap': { const o = overlap(core, tr, await core.load.docs()); ret = o && { rows: o.rows.map(({ o, p }) => ({ id: o.id, p })), good: o.good, total: o.good ? o.total : null }; break; }
      case 'attempt': ret = compactAttempt(await attemptExam(core, tr, hist(core.s, op.tr)[op.i]!)); break;
      case 'export': ret = JSON.parse(exportBackup(core)); break;
      case 'import': try { ret = `Imported ${await importBackup(core, op.text)} items.`; } catch (e) { ret = `Import failed: ${(e as Error).message}`; } break;
      case 'bkState': ret = backupAge(core); break;
      case 'progress': ret = { any: hasAnyProgress(core), progress: hasProgress(core) }; break;
      case 'score': ret = (op.cases as any[]).map(c => [qScore(c.q, c.ans, c.a), answered(c.q, c.a)]); break;
      default: throw new Error('unknown op ' + op.op);
    }
    const step: Step = { op, ret: plain(ret), ...diff(before, storage.dump()) };
    if (op.op === 'reload') step.logs = logs - logs0;
    out.push(step);
  }
  return out;
}
