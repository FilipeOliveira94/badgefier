// "Back up progress": export every `bf-*` and `<track>-*` key as JSON, import a backup (then migrate it, since it
// may come from an older version), and the backup-age state of the home tile.
import type { Core } from './core.ts';
import { hasProgress, migrate, progressKeys, SCHEMA } from './migrations.ts';
import { KEYS } from './storage.ts';

export interface Backup { app: 'badgefier'; version: number; schema?: number; exported: string; keys: Record<string, string> }

/** The backup file's text. */
export function exportBackup(core: Core): string {
  const b: Backup = { app: 'badgefier', version: 2, schema: SCHEMA, exported: new Date(core.now()).toISOString(), keys: progressKeys(core) };
  return JSON.stringify(b);
}

/** After a download or a copy succeeded: the reminder counts from now. */
export function markBackedUp(core: Core): void { core.s.set(KEYS.lastBackup, core.now()); }

/**
 * Writes every key of the backup as it is (raw values), marks a backup without `bf-schema` as version 1, then
 * migrates. Returns how many keys were written; throws on text that is not a Badgefier backup or a storage error.
 */
export async function importBackup(core: Core, text: string): Promise<number> {
  const o = JSON.parse(text) as Partial<Backup> | null;
  if (!o || o.app !== 'badgefier' || !o.keys) throw new Error('not a Badgefier backup');
  let n = 0;
  for (const [k, v] of Object.entries(o.keys)) { core.s.raw!.setItem(k, v); n++; }
  if (!o.keys[KEYS.schema]) core.s.set(KEYS.schema, 1);
  await migrate(core);
  return n;
}

export interface BackupAge {
  /** Whole days since the last backup; null when there has been none. */
  days: number | null;
  /** There is track progress to lose. */
  has: boolean;
  /** '' (nothing to back up), 'bk-ok' (< 7 days), 'bk-warn' (7–30), 'bk-bad' (older or never). */
  cls: '' | 'bk-ok' | 'bk-warn' | 'bk-bad';
}

export function backupAge(core: Core): BackupAge {
  const lb = core.s.get<number>(KEYS.lastBackup), days = lb ? Math.floor((core.now() - lb) / 864e5) : null, has = hasProgress(core);
  return { days, has, cls: !has && !lb ? '' : days === null || days > 30 ? 'bk-bad' : days >= 7 ? 'bk-warn' : 'bk-ok' };
}
