# CLAUDE.md — Badgefier

Badgefier is a static certification-study site: timed mock exams with review, a platform-wide docs library, study packs generated from mistakes (tag matching, no AI at runtime), spaced-repetition reviews, readiness estimates, cross-exam overlap, an EN/pt-BR interface and **interactive lessons** (small visual simulations of one concept each). One **track** per certification, themed in its platform's colours, dark by default.

## Commands

```
pip install -r requirements.txt          # markdown
python3 build.py                         # content/ -> site/data/ (always run after editing content)
./serve.sh                               # build + serve the previous app (site/index.html) at http://localhost:8000
python3 tests/smoke.py                   # the previous app: every route, desktop + phone; JS errors, overflow, exam flow (needs requirements-dev.txt)
python3 tests/test_short_links.py        # short links block in site/_redirects and the track-id guard
python3 tests/test_layout_pin.py         # DROP and appended questions never move the other questions' options
python3 tests/test_rev_guard.py          # keyed text changed without a rev bump (or WORDING) fails the build
python3 tests/test_archive.py            # a rev bump archives the replaced version from git; --check verifies it without git
python3 tools/check_questions.py dp700   # bank quality: domain balance, answer letters, longest-answer bias
python3 tools/check_questions.py --similar [--threshold 0.6] dp700   # near-duplicate stems/option sets (warning only; CI: question-audit.yml)
python3 tools/audit.py dump|report dp700 # question audit against docs/question-rubric.md; reports in docs/audits/<track>.md
python3 tools/audit.py compare a.jsonl b.jsonl  # agreement between two scores files (kappa per flag); test: python3 tests/test_audit_compare.py
python3 tools/grade.py dp700 < code.txt  # grade an answer code copied from the site
python3 tools/new_lesson.py <id> <platform> "Title"   # scaffold an interactive lesson
python3 tools/og_images.py               # re-render link-preview images (after build.py; needs requirements-dev.txt)
python3 tests/test_deploy_workflow.py    # deploy guard: only the tested web/dist, built from main, reaches production

# the site (web/, Node 22): run python3 build.py first, it reads site/data/
cd web && npm ci                         # install (package-lock.json; Astro and TypeScript pinned exactly)
npm run dev                              # dev server at http://localhost:4321
npm run check                            # astro check: TypeScript and templates
npm test                                 # core modules: no-DOM type check, then golden and unit tests (node --test)
python3 tests/golden_capture.py [--check]   # (repo root) re-capture the core golden fixtures from site/index.html, or verify them
npm run build                            # copies site/data and site/fonts into web/public/, writes web/dist/
python3 tests/test_web_build.py          # (repo root) one page per route in web/dist, robots tags, _headers, canonical, preview tags, sitemap, no-JS content
python3 tests/render_capture.py [--check]   # (repo root) re-capture the question component's and share card's HTML/canvas fixture from site/index.html, or verify it
python3 tests/web_question.py            # (repo root) every question kind by mouse, touch and keyboard, share dialog, saved data on load (test-only page, web/test/harness/)
python3 tests/web_room.py                # (repo root) exam room against the current app, action by action, plus its failure paths
python3 tests/web_review.py              # (repo root) review and past attempts against the current app for the same saved data, plus read-only and hostile-data checks
python3 tests/web_progress.py [job]      # (repo root) saved-progress views against the current app: same saved data and clock, same text and localStorage, whole review sessions included
python3 tests/web_smoke.py               # (repo root) route types at 1280/390/360px, theme, language and filters persist, every lesson against the current app, JS off
python3 tests/web_pages.py [part of a path]   # (repo root) every page at 1280 and 390px: HTTP and JS errors, overflow
python3 tests/test_old_urls.py [--base URL]   # (repo root) every address of the old site and its new page, on web/dist or on a deploy
python3 tests/web_saved_data.py          # (repo root) progress saved by the old app (schema 1, 2, 3), opened and imported
npm run lighthouse [-- /path/]           # SEO and accessibility >= 95 on home, tracks, docs and every lesson (after the build)
```

CI (`.github/workflows/deploy.yml`) builds, runs `tools/check_questions.py` (fails on missing `why` or a much-longer correct option) and the smoke test, builds and tests the site (`web/`), then an `audit` job runs the slower tests on that same build (old addresses in Chromium and WebKit, saved progress, every page, Lighthouse). `deploy` uploads `web/dist` to Cloudflare Pages with Wrangler: production for `main` only (custom domain badgefier.com), `pr-<N>.badgefier.pages.dev` for same-repo pull requests, nothing for manual runs on other branches; `tests/test_deploy_workflow.py` fails the build if anything else could reach production. `verify` then runs `tests/test_old_urls.py` against the deploy itself. To roll back, use an earlier production deployment's Rollback in the Cloudflare dashboard, then revert the change on `main` (the next push deploys again). A `changes` job skips build and deploy on pull requests that touch only the docs list in `AGENTS.md` ("CI docs list"); the aggregate `ci` job is the check to require (`python3 tests/test_ci_docs_skip.py` covers the list). Secrets: `CLOUDFLARE_API_TOKEN`, `CLOUDFLARE_ACCOUNT_ID`. `web/public/_headers` and `web/public/_redirects` are the live Cloudflare Pages config; `site/_headers` and `site/_redirects` belong to the previous app and are no longer deployed. `site/_redirects` has a block generated by `build.py` (see "Short links"); edit only the hand-written rules above it, and commit the file after a build that changes it (`build.py --check` fails in CI when it is stale). `site/data/` and `site/lessons/` are generated and git-ignored.

## Repository map

```
build.py                       content/ -> site/data/ ; validates front matter, platforms, duplicate ids, untagged sections
content/platforms.json         doc platforms: id, display name, theme
content/catalog.json           vendors + every track (id, vendor, code, name, level, theme, facts, outline URL)
content/site.json              repo URL (for "Report this question" links) and takedown contact
content/source-domains.json    domains questions may cite as sources
content/lessons/<id>/          interactive lessons: lesson.json (metadata) + lesson.js (see docs/LESSONS.md)
content/docs/<platform>/*.md   the docs library (shared by all tracks)
content/tracks/<id>/track.json track details: facts, domains, topicTags, docPlatforms, labs, timeLimitMin
content/tracks/<id>/tips.md    optional "exam cues" table shown on the track page
content/tracks/<id>/exams/     common.py (TOPICS, DOMAIN, Q helper), e1.py…eN.py, fixes.py
content/tracks/<id>/questions.lock.json, archive.json   pinned ids, revs and layouts; question versions replaced by a rev bump
web/                           the site (Astro, TypeScript): see "The site (web/)"
site/index.html                the previous single-page app: not deployed, kept as the reference for tests and for a rollback until #68 removes it
docs/LESSONS.md                how to design and write interactive lessons, API, patterns, backlog
tools/, tests/                 grading, bank checks, smoke tests, deploy guard
```

A track is **ready** when `content/tracks/<id>/exams/` has at least one `eN.py`; otherwise it shows as "questions coming soon".

## Content formats

### Docs (`content/docs/<platform>/<name>.md`)

```
---
id: fabric-security            # globally unique, used in URLs (#doc-<id>--<section>)
title: Security and governance in Fabric
platform: microsoft-fabric     # must exist in platforms.json
summary: One line for the library card.
---
Lead paragraph(s).

## Section title                # section id = slug of the title; must be unique within the doc
tags: fabric.security, fabric.warehouse
> - Key points: 2–5 terse bullets. This block is what study packs show.
> - Bold the term a question would hinge on.

Full body: tables, lists, code blocks. Everything a learner needs; no length limit.
```

- **Tags** connect docs to exam topics. Platform-specific tags are namespaced (`fabric.lifecycle`, `aws.iam`); general tags are bare (`loading`, `modeling`, `streaming`, `spark-perf`, `delta`, `pyspark`, `sql`). Reuse existing tags before inventing new ones (`build.py` prints the tag count; grep `content/docs` for `tags:`).
- **General vs platform docs**: concepts that hold on every platform (SCD types, watermarks, window types, Spark tuning) go in `general/` and are reused by many tracks; product behaviour goes in the platform folder.
- A section without tags never appears in packs (build warns).

### Tracks (`content/tracks/<id>/track.json`)

```
{
 "facts": ["About 50 questions", "100 minutes", "Pass mark 700 of 1000 (scaled)"],
 "domains": {"1": "Domain name", "2": "…"},
 "docPlatforms": ["microsoft-fabric", "general"],
 "topicTags": {"alm": ["fabric.lifecycle"], "load": ["loading", "modeling"]},
 "timeLimitMin": 100,
 "domainWeights": {"1": 34, "2": 26},   // optional: simulation mix (defaults to equal)
 "simSize": 50                          // optional: simulation length
}
```

A track without a question bank can still have a `track.json` with only `"docTags": [...]`: it gives the planned track an "Exam docs" page and feeds the cross-exam overlap panel.

`topicTags` (and `docTags`) map each question topic (from `common.TOPICS`) to doc tags. It drives review "Study:" links, the track's "Exam docs" page and study packs. `build.py` warns when a topic matches no doc section.

### Questions (`content/tracks/<id>/exams/eN.py`)

```
from common import Q
TITLE = "Practice Exam 1"
VERIFIED = "2026-12"             # YYYY-MM the questions were last checked against the docs; shown in review
REVIEWED = "2026-12"             # optional: YYYY-MM a person last worked through every question (see below)
LEVEL = "easy"                   # optional: "easy" (default, short direct stems) or "hard" (long fictional scenarios); see "Exam level"
CASE_NAME = "Contoso"            # fictional company
CASE = """markdown case study"""
QS = [
  Q('alm', 's',  "Stem…", ["opt A", "opt B", "opt C", "opt D"], "B", "Why B is right (and why the trap is wrong).", case=True,
    source="https://learn.microsoft.com/fabric/cicd/deployment-pipelines/intro-to-deployment-pipelines"),
  Q('sec', 'm2', "Which two…? Each correct answer is a complete solution.", [5 options], "AC", "…"),
  Q('opt', 'yn', "For each statement, select Yes if true.", ["stmt 1", "stmt 2", "stmt 3"], "YNY", "…"),
  Q('stream', 'order', "Put the steps in order.", ["first", "second", "third", "fourth"], None, "…"),
  Q('xf', 'dd', "Complete the code.\n```python\ndf.{{1}}(...).{{2}}()\n```", [["right", "wrong", "wrong"], ["right", "wrong"]], "AA", "…"),
]
```

- **Every question needs a `source`**: the public page it was written from, on a domain in `content/source-domains.json`. `build.py` fails otherwise. An exam file may set `SOURCE = "<official outline URL>"` as a fallback (the original DP-700 exams use the study guide), but new questions must cite their specific docs page. Review shows the source link.
- Kinds: `s` single answer, `m2`/`m3` choose two/three, `yn` Yes/No statements, `order` (drag into sequence), `dd` (dropdowns inside code). Answers use the letters of the options **as written**; the build shuffles options and spreads correct letters evenly.
  - `order`: write the items in the **correct** order with `ans=None`; the build shuffles them and stores the answer as the display letters in correct order (e.g. `CADEB`).
  - `dd`: the stem holds `{{1}}`, `{{2}}`… placeholders (usually inside a code block); `opts` is one list of choices per blank, **correct choice first**, `ans` is `"A"` × blanks. The build shuffles each list and remaps. The number of blanks must match.
  - Case-study markdown is split into tabs at lines starting `**Heading.**`.
- `common.py` holds `TOPICS` (tag → label), `DOMAIN` (tag → domain number) and `Q()`. Copy `content/tracks/dp700/exams/common.py` for a new track.
- `fixes.py` (optional) holds `F = {"<exam>.<index>": [options…]}` overrides; used to rewrite options without touching question order.
- Stems may use `**bold**`, `` `code` `` and fenced code blocks; options may use inline code.

- `formats.py` (dp700) holds the questions in the interactive formats; each exam file appends its share with `QS += FOR_EXAM(n)`. Spread new formats across exams this way rather than creating a format-only exam.

**Exam files are append-only.** Never reorder or delete questions in a published exam: ids come from position. Each question's display position and option order are pinned in `questions.lock.json` (see "Question ids and saved data"). Reword stems and distractors in place freely (the build warns); for answer changes, a change of kind or number of options, or new text in a keyed option (a correct option, any Yes/No statement or `order` item, a correct `dd` choice), bump `rev=`, or list the id in `WORDING` when the keyed edit is wording only; to remove, use `DROP` (retires the id). See "Question ids and saved data" below. `"bank"` in track.json still exists as a last resort: bumping it archives `<track>-hist` and clears that track's progress, which the id scheme makes unnecessary.

## The site (`web/`)

badgefier.com is static-first pages with interactive islands (epic #41, steps #62–#68): every page gets one real URL (`/dp700/`, `/docs/<id>/`) served as complete HTML, and TypeScript adds the parts that depend on saved progress. A framework and a build step are allowed when they serve users better; the old "single `index.html`, no framework, no build step" rule no longer applies. Production serves `web/dist` since the first part of #68. The previous app, `site/index.html`, stays in the repo undeployed until the second part removes it: "App architecture" below describes it, tests compare the two ("the current app" in them), and a rollback serves it again. **Until then, add no step to `MIGRATIONS`**: the previous app could not read the data after a rollback.

- **Stack**: Astro (static output) with plain TypeScript; no client framework. Versions are pinned exactly in `web/package.json` with `package-lock.json`; Node 22.
- **`build.py` stays the content compiler**: it keeps every validation and writes `site/data/`. Pages read that JSON at build time (`web/src/lib/data.ts`); `npm run build` first copies `site/data/` and `site/fonts/` into `web/public/` (`web/scripts/sync.mjs`, git-ignored copies), so runtime `fetch('/data/…')` works and each file keeps one source.
- **Routes** are files in `web/src/pages/` (`format: 'directory'`, `trailingSlash: 'always'`, so `/dp700/` is `dp700/index.html`): `/`, `/about/`, `/reviews/`, `/docs/`, `/docs/<id>/`, `/lessons/`, `/lessons/<id>/`, `/<track>/`, `/<track>/docs/` (every track), and for tracks with a bank `/<track>/pack/`, `/pack/<n>/`, `/drill/`, `/weak/`, `/exam/<n>/`, `/review/<n>/`, `/exam/s<k>/`, `/review/s<k>/`, `/pack/s<k>/`, `/attempt/<i>/`, plus `404.html`. There is no SPA fallback on Cloudflare Pages, so every route the app uses must be a generated page or a `_redirects` rewrite. **Open-ended URLs** (simulations, attempts) are status-200 rules in `web/public/_redirects`: one page per track (`/exam/sim/`, `/review/sim/`, `/pack/sim/`, `/attempt/`) serves every number, the address stays, and the script reads the number with `roomRoute()` (`web/src/lib/routes.ts`, which also builds these URLs). Rules win over files, so a rule must never match an existing page; use the same kind of rule for any other open-ended URL. `npm run dev` and `tests/pages_server.py` apply the rules too. Top-level names (`docs`, `about`, `reviews`, `lessons`) are reserved track ids in `build.py`.
- **Layout** (`web/src/layouts/Base.astro`): title, description, canonical (`site.json` url + path), `<meta name="robots" content="noindex">` on every page that is not in `sitemapPaths()` (exams, reviews, packs, drills, 404), the inline `bf-theme` script before first paint, top nav with the settings gear, footer and disclaimer. `web/public/_headers` sends `X-Robots-Tag: noindex` only on `badgefier.pages.dev`; Cloudflare adds it to previews.
- **Old addresses** (#68): hash links (`/#dp700-exam-3`) are mapped by `web/src/lib/legacy-hash.js`, which `LegacyLinks.astro` puts inline in the home page's head; while it leaves, `data-leaving` keeps `openApp()` from migrating saved data there. `/p/…` and `/docs-index` are 301s in `web/public/_redirects`. `/<track>/`, the old short link, is now the page itself, and browsers may still hold the old 301 from it to `/p/<track>`: `/p/*` therefore sends `Clear-Site-Data: "cache"` (never `"storage"` or `"*"`, which would delete progress), without which Chromium loops forever. Keep all of these for good; `tests/test_old_urls.py` holds the list.
- **Theme**: `web/src/styles/theme.css` holds the same brand variable sets as `site/index.html` (`body[data-brand=…]`, dark by default, `html[data-bf-theme]` light/dark/system); both copies exist until #68 deletes the old file.
- **i18n**: `web/src/lib/i18n.ts` holds `STR.en`/`STR.pt` (a key missing in `pt` is a type error) and `t(key, vars, lang)`. Pages render English HTML with `data-i18n="<key>"` (and `data-i18n-attr="attr:key …"`) on each translatable element; `web/src/scripts/settings.ts` swaps them when `bf-lang` is `pt`. Later steps move the rest of `STR` here as they port each view.
- **Public pages** (step 3, #64): home, track, track docs, docs library, doc pages, lessons index and About are complete HTML that reads with JavaScript off; `web/src/lib/content.ts` holds the build-time tag matching (`secsForTags`, `lessonsFor`, `overlapRows`), tiers, `BR` card colours, preview images and `sitemapPaths()` (`sitemap.xml`, `robots.txt`). View CSS is `web/src/styles/app.css`. Filters and search are `web/src/scripts/filters.ts`; their toolbars render `hidden` and the script shows them (same `bf-home-*`, `bf-docs-platform`, `bf-lessons-platform`, `bf-intro` keys). Anything that depends on saved progress is an element with `data-slot="…"` whose static text is the empty state (see "Saved-progress views"). Translatable text uses `{...tr(key, vars)}` from `i18n.ts` (`data-i18n` plus `data-i18n-vars`; dates as `{month}`/`{day}` so each language formats them); long bilingual blocks (About) render both languages with `data-lang-block`. pt-BR stays a browser switch on the same URL (no `/pt/` pages; Filipe's call on #64).
- **Lesson pages** (step 4, #65): `/lessons/<id>/` is static HTML plus `web/src/scripts/lesson.ts`, which runs `content/lessons/<id>/lesson.js` unchanged (same `Badgefier.lesson`/`ctx` API, element ids and saved keys as the app; served as `/lessons/<id>.js`). Browser scripts read saved data through `web/src/scripts/store.ts` (the core `Store` on localStorage). See `docs/LESSONS.md`.
- **Saved data**: the site uses the same localStorage keys as the previous app; localStorage belongs to the origin, so progress carried over at the cutover (`tests/web_saved_data.py`). Keep every key in "App architecture" stable.
- **Core logic** (`web/src/lib/core/`, no DOM: its own `tsconfig.json` has no DOM lib): storage keys and the `Store` wrapper, scoring, records, `bf-srs`, mastery and readiness, packs, overlap, sims, weak-topic quiz, attempts (`attemptExam`, `verDiff`), `MIGRATIONS`/`bf-schema` and backup, ported from `site/index.html` with the same results. Views pass storage, a data loader and the clock through `createCore()`. `tests/golden_capture.py` runs the old app's own functions in Chromium over scenarios on a frozen dataset (`web/test/golden/data.json`) and records each result and localStorage write; `web/test/core/` replays them on the modules byte for byte. CI runs `--check` until #68 removes `site/index.html`. A change to saved-data logic in either copy fails one of the two.
- **Question component** (#66; used by the exam room, review, drill and weak-topic quiz, never re-written per view): `web/src/lib/question.ts` renders every kind as HTML from its arguments (`renderQuestion(view, ctx)`; `reveal` shows the key and explanation) and `web/src/scripts/question.ts` mounts it (`mountQuestion(el, view, ctx, {onAnswer})`, `set()`, `lock()`). Answers update the controls in place, so focus stays where it was. Pages that show a question import `web/src/styles/room.css`. `/<track>/study.json` holds the Study and Try links per topic, so a review never loads `docs.json`.
- **Exam room** (#66): `/<track>/exam/<n>/` and simulations are `web/src/scripts/exam.ts` (mounts) over `web/src/lib/room.ts` (HTML, answer code); every write goes through `web/src/lib/core/take.ts` (`openTake`, `saveTake`, `tickTake`, `finishTake`). `saveTake` refuses to write over an exam finished in another tab and reports storage that keeps nothing; `finishTake` loads the answer key first and records once. Opening a simulation adds it to `<track>-sims`. Seconds per question (`qt`) are saved by question id; older states and records also have display-number keys (the current app's clock writes those), so a reader of `qt` must accept both (`secsAt`). `ExamNotes.astro` is the level pill, person-reviewed badge and notes above the room and review.
- **Review and past attempts** (#66): `/<track>/review/<n>/` (an exam's or simulation's latest attempt) and `/<track>/attempt/<i>/` (an earlier record; the latest one redirects to its review) are `web/src/scripts/review.ts` over `web/src/lib/review.ts` (HTML) and `web/src/lib/core/review.ts` (`openReview`, `openAttempt`, `tally`, `listed`, `secsAt`). Scores come from the attempt's record. A review writes only `seenSummary` and `caseOpen`, and only while the exam is still finished (`saveReview`); `startAgain` never wipes an attempt in progress; an attempt page writes nothing. Everything read from saved data is escaped or coerced to a number, since a backup can hold anything. `packPath()` leads to the exam's or simulation's own pack.
- **Browser setup**: `openApp()` in `web/src/scripts/app.ts` gives the page's one core over localStorage, after bank resets and migrations; every page that reads or writes progress awaits it first. `lang()`/`onLang()` for text a script renders. `openShare()` (`share.ts`), `openDialog()` (`dialog.ts`) and `retakeClick()` (`retake.ts`, the two-click retake) are the only share card, modal and retake.
- **Saved-progress views** (step 6, #67): `view(load, failed)` in `web/src/scripts/view.ts` loads once (the only place a view may write, after `openApp()`: without `bf-schema`, saved data counts as version 1 and would be migrated again), then draws, and draws again after a language switch and on the `bf:redraw` event (saved data changed, such as a backup made); drawing only reads. Views: `home.ts`, `track.ts`, `pack.ts` (packs load `docs.json`; the track page's "carries over" line loads the small `/data/doc-tags.json`), `drill.ts` (reviews, drill and weak-topic quiz, in `Drill.astro`'s frame: one question at a time, saved by `checkDrill()` in `web/src/lib/core/drill.ts` when the answer is checked; a card whose question no longer exists is left out and stays saved), `backup.ts` (any `data-act="backup"` element opens the dialog), `nav.ts` (due badge on every page). Build markup with `html` from `web/src/lib/html.ts`, which escapes every value: saved data can come from an imported file and is never trusted.
- **Tests**: `tests/test_web_build.py` (every expected page from `catalog.json`/`docs.json` and no extra ones; robots tags, `_headers`, canonical, `data-brand`, footer, fonts inside `dist`, no third-party hosts; per public page a unique title and description, Open Graph and Twitter tags with an image inside `dist`, `sitemap.xml` listing exactly those pages, and their content in the HTML), `tests/web_room.py` (the same actions in the current app and the new exam room, comparing text and saved data after each one) and `tests/web_review.py` (reviews and attempts of the same saved data in both; both need another reference once #68 removes `site/index.html`), `tests/web_smoke.py` (Playwright, one page per route type at 1280, 390 and 360px; theme, language and filters persist across pages; public pages read with JavaScript off), `tests/web_progress.py` (the saved-progress views against `site/index.html`, plus backup, hostile and damaged data; goes with the old app at #68) and `tests/test_deploy_workflow.py` (deploy guard with negative controls).

## App architecture (`site/index.html`)

- Single script block wrapped in `{ }`. Data loads with `fetch` from `data/` (relative paths, so it works on any static host or sub-path).
- Hash routes (plain `#name`, letters/digits/hyphens only): `home`, `docs`, `doc-<docId>[--<sectionId>]`, `lessons`, `lesson-<id>`, `<track>`, `<track>-exam-N`, `<track>-review-N`, `<track>-attempt-<i>` (one history record, i = its 1-based place in `<track>-hist`), `<track>-docs`, `<track>-pack[-N]`, `<track>-drill` (due reviews for one track), `reviews` (all tracks), `<track>-exam-s<k>`/`<track>-review-s<k>` (simulations), `<track>-weak`. Track ids must never be a prefix of another id followed by `-`.
- **State** lives in `localStorage` (wrapped in try/catch):
  - `<track>-e<N>`: `{ans:{qn:answer}, flag:{qn:true}, conf:{qn:'s'|'u'}, left:seconds, done, recorded, cur, caseOpen}`
  - `<track>-hist`: array of attempts `{n, date, score, count, secs, topics:{topic:[got,count]}, wrong:[qn], sw:{topic:n}, cal:{s:[n,right],u:[n,right]}, qr, a, cf, fl}`; the latest per exam feeds progress, readiness and packs. `sw` = sure-but-wrong per topic. `a`/`cf`/`fl` (schema 3) are the attempt's answers, Sure/Unsure and flags by question id, so a retake keeps it reviewable; records from before schema 3 lack them except each finished exam's latest, which migration 3 filled from `<track>-e<N>`. Append-only: `<track>-attempt-<i>` addresses a record by its place.
  - `bf-srs`: spaced repetition, `{"<track>|<exam>|<qn>": {box, due(ms), sw}}`; boxes 1–5 wait 1/3/7/16/35 days, a right answer moves up (past 5 it is removed), a wrong one resets to box 1. Seeded once per track from recorded mistakes (`_seeded_<track>` marker). `<track>-fixed` is the legacy drill store, read only when seeding.
  - `bf-lesson-<id>-done` (completed objective ids) and `bf-lesson-<id>-<key>` (lesson state via `ctx.store`).
  - `bf-lang`: `en` | `pt` (default `en`, since the exams are in English; set from the settings gear).
  - `bf-home-filter`, `bf-docs-platform`, `bf-lessons-platform`: UI preferences.
  - "Back up progress" on the home page exports/imports every `bf-*` and `<track>-*` key as JSON.
  Keep these keys stable; existing users' progress depends on them.
- **Scoring**: single = all or nothing; choose-N = (right picks − wrong picks) / N, floored at 0; Yes/No, order and dd = fraction of statements / positions / blanks right. `tools/grade.py` mirrors this.
- **Confidence**: each answer can be marked Sure/Unsure. Review shows calibration and a "Sure but wrong" filter; sure-but-wrong counts double in study packs and goes first in reviews.
- **Readiness**: per domain p = (score+1)/(count+2) over the latest attempts, averaged; ±1.96·SE shown. ≥80% "likely", ≥70% "borderline".
- **Overlap**: for each other track, share of its doc sections (via `topicTags`/`docTags`) that this track also uses; plus how many of this track's sections touch tags from topics already scored ≥80% anywhere.
- **Simulations**: `<track>-exam-s<k>` builds a 50-question exam (`simSize`) at run time from every bank: one exam's case study (rotating) plus non-case questions picked per domain by `domainWeights` (track.json), seeded by `9000 + k`. Sim questions keep `src: [exam, qn]`, so missed ones enter the review queue under their original exam. Created sims are listed in `<track>-sims`.
- **Weak-topic quiz** (`<track>-weak`): 15 questions from the three lowest-scoring topics, previously missed first, instant feedback; misses are added to `bf-srs`.
- **Pacing** (`bf-pacing`): optional on-pace bar during an exam; seconds per question are always recorded in `st.qt` and shown in review (average, slowest, per-question time).
- **Per-option rationales**: `Q(..., why=[...])`, one short line per option (per statement for `yn`), in the order written; the build reorders them with the options. Shown under each option in review. Required for every question (CI fails otherwise). DP-700 exams 1–5 keep theirs in `exams/rationales.py` (key `<exam>.<index>`), applied by the build when a question has no `why` of its own.
- **Share card**: canvas-rendered PNG (score ring + domain bars) from review or the track's progress card; copy, download, or Post to LinkedIn (`postLinkedIn`: copies the PNG, or downloads it if clipboard images are blocked, then opens `linkedin.com/feed/?shareActive=true&text=`). LinkedIn's official share-offsite URL only takes a link, and a static site can't serve a per-result og:image, so the user pastes the image themselves.
- **Static pages**: `build.py` writes `site/p/<track>.html` (one per catalog track: facts, guide date, practice exam links, domains, study docs and lessons, a "Start practicing" link into the app), `site/p/doc-<id>.html`, `site/p/lesson-<id>.html` and `site/p/index.html` (plain HTML, indexable, coloured with the track's or platform's `BR` palette), plus `sitemap.xml`/`robots.txt` when `content/site.json` has `url`. These pages are no longer deployed: `/p/…` redirects to the track, doc or lesson page. Share `badgefier.com/<track>`.
- **Short links**: `build.py` writes one generated block in `site/_redirects` with `/<track>` and `/<track>/` → `/p/<track>` (301) for every catalog track; link previewers follow the redirect and read the track page's own tags. The target has no `.html` because Cloudflare Pages 308s `/p/<track>.html` to `/p/<track>`. The build refuses a track id that is not a lowercase slug or that clashes with a site path: a top-level name in `site/` (`fonts`, `og`, `index`…), a generated output (`data`, `lessons`, `p`, `sitemap`, `robots`), a top-level route of the new site (`docs`, `about`, `reviews`) or a hand-written redirect source (`docs-index`).
- **Link previews**: every page has Open Graph and Twitter card tags with its own title and description. Images (1200×630, committed): `site/og.png` (home and pages index), `site/og/vendor-<id>.jpg` (that vendor's track pages), `site/og/docs.jpg` (docs and lessons). `python3 tools/og_images.py` re-renders them from the catalog and the `BR` colours after `build.py`; re-run it when a vendor, its ready tracks or a theme changes.
- **Difficulty**: `tier(level)` maps vendor level names to 1–4 (Foundational, Associate, Professional, Expert); `lvlTag(tr)` renders the badge on cards and track headers, and the home page filters by it (`bf-home-level`).
- **Exam room**: Sure/Unsure toggle (`bf-conf`, on by default; answered-but-unrated cells get a ring marker), Pause (`st.paused`: clock stops, sheet and grid blur, answers locked) and Save & exit (progress and time kept; resume from the track page).
- **Review**: a results popup (`resultsDlg`, once per completed exam via `st.seenSummary`, reopen with Results); filters include sure-but-wrong, unsure-and-wrong, unsure-but-right; study links open in a new tab; each question has a "Report this question" button that opens a prefilled GitHub issue form (ref, question, key, my answer, source).
- **Study pack**: each section's "For:" lists the missed questions (number and first 60 characters, linked to the review).
- **Home**: the intro (description, policy and browser-storage notices) is a collapsed `<details>` (`bf-intro`) so filters and exams fit the first screen; the Back up tile shows the last backup age, coloured green < 7 days, amber 7–30, red older or never.
- **Question ids and saved data (schema 2)**: every question has a permanent id (`e<exam>q<n>` by position in `QS`, append-only; explicit `id=` for shared format questions) and a `rev`. The app saves answers, flags, Sure/Unsure, time, history and review cards by id (`qk(q)`), records the `rev` each answer was given on (`st.rv`), and flags answers whose question's rev changed (`chg()`): cleared and re-asked while in progress; review shows the version answered (see "Question versions"). History records keep per-question results (`qr`: id, rev, topic, score); `mastery()` skips ids in the track's `retired` list. Saved-data changes go through numbered steps in `MIGRATIONS` (run on load and after importing a backup; `bf-schema`); never reshape a key without one. `content/tracks/<id>/questions.lock.json` records id, exam, rev, answer, short hashes of the stem (`stem`) and of each option as written (`opts`; one list per blank for `dd`) and the pinned layout: `kind`, `pos` (display order) and `perm` (the written option shown in each display slot; one list per blank for `dd`, item order for `order`, identity for `yn`). Answers are saved as display letters, so the build reuses the pinned layout for every existing id; only new questions get a fresh layout (seeded by exam and id, placed after the existing ones, single-answer correct options on the least-used letter). An exam with no pinned layout yet (a new exam file) uses the old whole-exam `random.Random(700 + n)` layout and pins it. `build.py` refuses an answer change, or a change of kind or number of options, without a rev bump (with the bump, that question gets a fresh option order in its place), a vanished id or a revived retired id, and `--check` (CI) also refuses a stale lock or a missing layout. **Rev guard**: with the same rev, new text in a keyed option (the correct options of `s`/`m2`/`m3`, every `yn` statement and `order` item, the correct choice of each `dd` blank) fails the build, since saved answers would be scored against a different question: bump `rev`, or, when the edit is wording only (a typo, a clearer phrase), list the id in the exam file's `WORDING = ["e3q12", …]`. A `WORDING` entry is used once: the build that accepts it records the new hashes, and `--check` then fails until the id is removed, so an entry never silently accepts a later edit. An id in `WORDING` that is not a question of that exam stops the build. Stem or distractor edits with the same rev only warn. `tests/test_rev_guard.py` covers each kind. With this, `bank` bumps (which wipe a track's progress) should no longer be needed.
- **Question versions (schema 3)**: a review shows each attempt as it was taken. **Archive**: when the build accepts a rev bump, it copies the replaced version from git history (the newest commit that changed the exam files and whose copy matches the old lock row's rev, answer and hashes) into `content/tracks/<id>/archive.json` (committed; one entry per `id@rev`: text as written, key, why, explanation, topic, domain, source, `VERIFIED`, case text for case questions, `pos`, `perm`) and records it in the lock row's `was` list (rev, answer, hashes, layout). So run the build before committing a rev bump; with no matching commit (no git, or history lacks it) the build stops and writes no lock. `--check` needs no git: every `was` version must have a copy whose hashes and layout match, and the archive holds nothing else. Retired questions (`DROP`) need no copy: they stay in the exam file and are frozen (text or rev changes fail), and the build renders them in their pinned layout. Rows retired before layouts were pinned (dp700's first DROPs) were never shown, so they have none. Case-study edits count as wording (the build warns, comparing with the last commit); a case change that alters meaning needs rev bumps on the affected case questions, whose archived copies keep the old case. `site/data/<track>/archive.json` (`id@rev` -> `{q, k, case, caseName, retired?}`, display order) loads only when an attempt needs an old version. The 20 rev-2 rows in az104, clf-c02, gcp-cdl and dp800 were bumped before their track reached `main`, so they have no `was` and no copy. **App**: `attemptExam(tr, rec)` rebuilds an attempt from its record's `qr` in order: the current question while its rev matches, else the archived copy (tagged "Updated after you took this exam", with a collapsible current version, or "Retired question"); scores come from `qr` and the total from the record, so review matches history. `<track>-review-N` shows the latest attempt this way (records without `qr` keep the old view); `<track>-attempt-<i>` shows any record read-only (`X.att`, `save()` is a no-op), with a note when it has no saved answers. Review lists every attempt at that exam (date, score, version: "Current", or "Earlier" when questions were updated, retired or added since, `verDiff`), the track page's attempts table links each record and shows its version, and a finished exam with changes offers "Take the current version" (a retake). Retake keeps the finished attempt in history with its answers.
- **Reviewed by a person**: an exam file's optional `REVIEWED = "YYYY-MM"` (build fails on another format) goes to `catalog.json` as `exams[].reviewed`. `revBadge(tr,e)` shows "Reviewed by a person (date): answers checked against public docs" or "Not yet reviewed by a person: report anything wrong" (link to the `question-error.yml` form) on the track page's exam list and at the top of the exam room and review; static track pages show the same per exam. Not on home cards (Filipe's call) and not on simulations. Set `REVIEWED` only when a person has taken the exam and checked every answer and explanation against its cited source. The rule: "reviewed" never means the questions match, resemble or were checked against the real exam; no badge, tooltip, About, CONTRIBUTING.md or report-form text may suggest it ("exam-like", "verified against the exam" and similar are banned), and reviewers never compare with or recall a real exam. Agents set `REVIEWED` only when Filipe says a person finished reviewing that exam.
- **Exam level**: an exam file's optional `LEVEL` is `"easy"` (default: short stems that go straight to the answer) or `"hard"` (long fictional scenarios with more context); `build.py` stops on any other value and writes it to `catalog.json` as `exams[].level`. The track page groups its exam list into two collapsible sections, "Quick practice" and "Scenario-based" (`LEVELS`, strings `lv_easy`/`lv_hard`), both always shown, an empty one saying "None yet"; the exam room and review show the level pill (`exLvl`) next to `revBadge`; static track pages group exams the same way (`LEVELS` in `build.py`). Labels describe the format only: never call a level "exam-like" or "like the real exam" (same rule as "Reviewed by a person"). Simulations draw from every exam whatever its level. No saved data depends on it.
- **Exam version note**: track.json `guideUpdated`/`guideUrl`/`guideNote` show the official guide date on the track page next to our last review (`verified`, the latest exam `VERIFIED`), amber when the guide changed less than 2 months before our review, red when after.
- **Exam size**: an exam file may set `DROP = [indices]` (into `QS` after formats are appended) to remove questions; retired questions stay in the lock and in history. The other questions keep their option letters because the layout is pinned in the lock; later questions' display numbers shift down by one (labels only: saved data is by id).
- **Notices**: `policyNote()` (unofficial, no dumps) on home and track pages; `expNote(tr)` plus an `xtag` badge mark Anthropic tracks as experimental (`isExp` = vendor `anthropic`), showing the track's `verified` date (build takes the latest exam `VERIFIED`). `starBox()` asks for a GitHub star on home, review results and About when `site.json` has `repo`.
- **Backup reminder**: `saveNote()` on home (always) and on review results (only with progress and no backup in 7 days); exporting or copying a backup stores `bf-last-backup`.
- **About** (`#about`, `viewAbout`, text in `ABOUT.en/pt`): project purpose (open community, learning only), content sourcing rules, licenses, non-affiliation, privacy and the report/takedown route. Footer links to About, the repo and the content-concern issue form when `site.json` has `repo`.
- **i18n**: interface strings live in `STR.en` / `STR.pt` and go through `t(key, vars)`; add every new UI string to both. Content (questions, docs, lessons) stays English, as the exams are.
- **Freshness**: docs (`verified:` front matter), lessons (`verified`) and exams (`VERIFIED`) carry `YYYY-MM`; pages flag anything older than 6 months. `tools/stale_report.py [months]` lists them.
- **Study pack**: missed amount per topic (latest attempts) → weights on that topic's tags → each section's weight = sum of its tags' weights → sorted; the top 12 show key points with the full section collapsed, the rest sit behind a toggle. Pure function of stored results + `docs.json`.
- Answer keys are separate files (`keyN.json`) loaded only for review/drill, so they're public on the host.

## Design system

- Themes are CSS variable sets on `body[data-brand=…]`: `hub` (neutral), `fabric`, `azure`, `powerbi`, `claude`, `aws`, `gcp`, `databricks`. Each defines `--bg --card --line --ink --acc --accInk` with `light-dark()`; dark is the default (`color-scheme: dark`). The navbar gear (`data-act=settings`, panel `#setp`) sets `data-theme` on `<html>` to `dark`, `light` or `system` (stored in `bf-theme`, applied by an inline script in `<head>` before first paint) and switches language. Fonts are self-hosted in `site/fonts/` (latin subsets, OFL); don't add third-party font or script hosts.
- Track cards on the home page carry their own colours via `BR` in the script (ground, line, accent, ink, muted).
- Use brand **colours** only. No vendor logos, icons, badge art or product screenshots; the footer disclaimer must stay.
- Fonts: Space Grotesk (headings), Inter (body), JetBrains Mono (code), from Google Fonts with system fallbacks.
- 44px minimum touch targets, visible focus, no horizontal overflow at 360px (the smoke test checks 390px), `prefers-reduced-motion` respected.

## Content rules (important)

- Licensing: code is MIT (`LICENSE`), everything in `content/` is CC BY-SA 4.0 (`LICENSE-CONTENT.md`); contributors sign off commits (DCO). `build.py` warns when `site.json` has a `url` but no `repo` or `contact`, since report and takedown links depend on them.

- **Original questions only.** Write scenarios from public documentation and the official skills outline. Never add questions recalled from a real exam, "dumps", or text from paid practice tests; exam candidate agreements prohibit sharing exam content.
- **Don't copy documentation text.** Write docs in your own words, keep them concise and factual, and link to official sources where useful. Short facts (limits, defaults, names) are fine.
- **Verify current facts** (exam codes, question counts, durations, retirements, product limits) against the vendor's pages before adding them; products and exams change often. Put dates in prose only when they matter.
- Distractors must be plausible and similar in length to the correct answer; run `tools/check_questions.py` and keep "correct-is-longest" close to chance.
- Every explanation says why the right answer is right and, where useful, why the tempting distractor is wrong.
- Keep exams to the real exam's domain weights (balance shown by `check_questions.py`).

## Adding a track (checklist)

Exam files may `from src import *` to share source URL constants in `exams/src.py` (see `dbx-dea`).

1. Entry exists in `content/catalog.json` (add one if the exam is new; verify code, name and outline URL).
2. Create `content/tracks/<id>/track.json` with facts, domains, `topicTags`, `timeLimitMin`.
3. Write `exams/common.py` with topics mapped to domains following the official outline weights.
4. Write or extend docs so every topic has tagged sections (general docs first, then platform docs).
5. Write exams (`e1.py`…), ~50 questions each, with one case study block, a few choose-two and Yes/No items.
6. `python3 build.py && python3 tools/check_questions.py <id> && python3 tests/test_short_links.py && python3 tests/smoke.py`, and commit `site/_redirects` (a new catalog track adds its short link).
7. Optional: `tips.md` (keyword → answer reflexes); write interactive lessons for the track's hardest topics (see `docs/LESSONS.md` backlog).

## Interactive lessons

Lessons live in `content/lessons/<id>/` and are loaded on demand by `#lesson-<id>`. They're linked automatically by tag: track pages list lessons whose tags appear in the track's `topicTags`, study packs list lessons for missed topics, review shows "Try:" links, doc pages list lessons sharing a tag. **Read `docs/LESSONS.md` before writing one**: it has the design principles, the `ctx` API, reusable visual patterns, the PR checklist and a backlog of lessons per platform. Scaffold with `tools/new_lesson.py`.

## Known gaps / roadmap

- Docs exist for Microsoft Fabric, Databricks (associate and `dbx-pro-*` professional), Azure Databricks, AWS data engineering, Google Cloud data engineering and cloud engineering (`gcp-ace-*`), Azure data fundamentals (`azure-data-*`), Power BI (`pbi-*`), Databricks analyst and ML (`dbx-da-*`, `dbx-ml-*`, `dbx-mlp-*`), AWS AI and ML (`aws-ai-*`, `aws-ml-*`), Azure MLOps and GenAIOps (`azure-mlops-*`), Azure fundamentals and administration (`azure-fund-*`, `azure-admin-*`), SQL AI development (`sql-ai-*`), AWS Cloud Practitioner (`aws-cp-*`), Cloud Digital Leader (`gcp-cdl-*`), Google Cloud developer and database engineer (`gcp-dev-*`, `gcp-db-*`), Azure SQL administration (`azure-sqladmin-*`), Azure AI apps and agents (`azure-ai-*`), AWS security specialty (`aws-sec-*`), Claude in production and general data engineering.
- Question banks (8 exams each): `dp700`, `dp600`, `dp900`, `dp750`, `dbx-dea` (45 questions per exam), `dbx-dep` (60), `dbx-da` (45), `dbx-mla` (45), `dbx-mlp` (59), `gcp-pde`, `gcp-ace`, `gcp-cdl`, `dea-c01`, `aif-c01`, `mla-c02`, `clf-c02`, `scs-c03`, `ai300`, `ai103`, `az900`, `az104`, `dp800`, `dp300`, `gcp-pcd`, `gcp-pcdbe`, `ccdv-p` (50 unless noted). Other catalog tracks are placeholders.
- `docs.json` is a single file; split per platform with a search index once it grows past a few MB.
- Lessons exist for general data engineering and Fabric only; `docs/LESSONS.md` lists the backlog.
- Product renames to keep in mind when writing questions (Dec 2026): Dataproc → Managed Service for Apache Spark, Cloud Composer → Managed Service for Apache Airflow, Dataplex Universal Catalog → Knowledge Catalog, Vertex AI → Gemini Enterprise Agent Platform, Delta Sharing → OpenSharing, Databricks Asset Bundles → Declarative Automation Bundles, Delta Live Tables → Lakeflow Spark Declarative Pipelines.
- Ideas and planned work live in GitHub issues. Labels: one `type:` and one `size:` per issue, defined in `.github/labels.json` and applied by `.github/workflows/labels.yml` (see CONTRIBUTING.md).
