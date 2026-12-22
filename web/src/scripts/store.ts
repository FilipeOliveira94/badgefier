// The browser's saved data, read through the core Store (src/lib/core/storage.ts). Reading `localStorage` can itself
// throw when site data is blocked; the page then works without saving.
import { Store } from '../lib/core/storage.ts';

let raw: Storage | null = null;
try { raw = window.localStorage; } catch { /* blocked: Store reads as empty and drops writes */ }
export const store = new Store(raw);
