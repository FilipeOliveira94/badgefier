// Shapes of the data the core modules read (site/data/*.json, written by build.py) and of the saved data they
// read and write (localStorage, CLAUDE.md "State"). Saved shapes must not change: existing learners' progress
// depends on them.

export type Kind = 's' | 'm2' | 'm3' | 'yn' | 'order' | 'dd';
/** An exam number, or `s<k>` for simulation k. */
export type ExamNo = number | string;

export interface Question {
  n: number;
  id?: string;
  rev?: number;
  kind: Kind;
  stem: string;
  /** One string per option; one list of choices per blank for `dd`. */
  opts: (string | string[])[];
  case?: boolean;
  /** Simulations only: [source exam, display number there]. */
  src?: [number, number];
  [extra: string]: unknown;
}

export interface Key {
  n: number;
  id?: string;
  ans: string;
  /** Topic. */
  t: string;
  /** Domain. */
  d: number | string;
  [extra: string]: unknown;
}

export interface Exam {
  id?: number;
  title: string;
  caseName?: string;
  case?: string;
  qs: Question[];
  [extra: string]: unknown;
}

export interface Loaded { ex: Exam; key: Key[] }

export interface TrackExam { n: number; title?: string; caseName?: string; count?: number; [extra: string]: unknown }

export interface Track {
  id: string;
  status?: string;
  exams: TrackExam[];
  domains: Record<string, string>;
  topics?: Record<string, string>;
  topicDomain?: Record<string, number | string>;
  topicTags?: Record<string, string[]>;
  docTags?: string[];
  docPlatforms?: string[];
  timeLimitMin?: number;
  retired?: string[];
  bank?: number;
  domainWeights?: Record<string, number>;
  simSize?: number;
  [extra: string]: unknown;
}

export interface DocSection { id: string; title?: string; tags: string[]; [extra: string]: unknown }
export interface Doc { id: string; title?: string; platform: string; sections: DocSection[]; [extra: string]: unknown }
export interface Lesson { id: string; title?: string; tags: string[]; [extra: string]: unknown }

/** One archived question version (data/<track>/archive.json, key `<id>@<rev>`). */
export interface ArchivedQuestion { q: Question; k: Key; case?: string; caseName?: string; retired?: boolean; [extra: string]: unknown }
export type Archive = Record<string, ArchivedQuestion>;

// ---------- saved data ----------

export type Conf = 's' | 'u';

/** `<track>-e<N>`: one exam's state. */
export interface ExamState {
  ans: Record<string, string>;
  flag: Record<string, boolean>;
  conf: Record<string, Conf>;
  left: number;
  done: boolean;
  recorded?: boolean;
  cur?: number;
  caseOpen?: boolean;
  /** Seconds per question. */
  qt?: Record<string, number>;
  /** The question rev each answer was given on. */
  rv?: Record<string, number>;
  /** Answers cleared because their question changed. */
  chg?: Record<string, number>;
  paused?: boolean;
  seenSummary?: boolean;
  [extra: string]: unknown;
}

/** [question id, rev, topic, score]. */
export type QResult = [string, number, string, number];

/** One entry of `<track>-hist`. */
export interface HistRecord {
  n: ExamNo;
  qt?: Record<string, number>;
  date: string;
  score: number;
  count: number;
  secs: number;
  topics: Record<string, [number, number]>;
  wrong: (string | number)[];
  sw?: Record<string, number>;
  cal?: { s: [number, number]; u: [number, number] };
  qr?: QResult[];
  src?: Record<string, number>;
  a?: Record<string, string>;
  cf?: Record<string, Conf>;
  fl?: Record<string, boolean>;
  [extra: string]: unknown;
}

/** A `bf-srs` review card. */
export interface SrsCard { box: number; due: number; sw: boolean }
/** `bf-srs`: cards by `<track>|<exam>|<question id>`, plus `_seeded_<track>: true` markers. */
export type SrsStore = Record<string, SrsCard | boolean>;
