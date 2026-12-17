# CLAUDE.md — Badgefier

Badgefier is a static certification-study site: timed mock exams with review, a platform-wide docs library, study packs generated from mistakes (tag matching, no AI at runtime), spaced-repetition reviews, readiness estimates, cross-exam overlap, an EN/pt-BR interface and **interactive lessons** (small visual simulations of one concept each). One **track** per certification, themed in its platform's colours, dark by default.

## Commands

```
pip install -r requirements.txt          # markdown
python3 build.py                         # content/ -> site/data/ (always run after editing content)
./serve.sh                               # build + serve at http://localhost:8000
python3 tests/smoke.py                   # every route, desktop + phone; JS errors, overflow, exam flow (needs requirements-dev.txt)
python3 tools/check_questions.py dp700   # bank quality: domain balance, answer letters, longest-answer bias
python3 tools/grade.py dp700 < code.txt  # grade an answer code copied from the site
python3 tools/new_lesson.py <id> <platform> "Title"   # scaffold an interactive lesson
python3 tools/og_images.py               # re-render link-preview images (after build.py; needs requirements-dev.txt)
```

CI (`.github/workflows/deploy.yml`) builds, runs `tools/check_questions.py` (fails on missing `why` or a much-longer correct option) and the smoke test, then deploys `site/` to Cloudflare Pages with Wrangler: production on pushes to `main` (custom domain badgefier.com), previews for same-repo pull requests. Secrets: `CLOUDFLARE_API_TOKEN`, `CLOUDFLARE_ACCOUNT_ID`. `site/_headers` and `site/_redirects` are Cloudflare Pages config files (committed). `site/data/` and `site/lessons/` are generated and git-ignored.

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
site/index.html                the entire app: HTML + CSS + JS in one file, no framework, no build step
docs/LESSONS.md                how to design and write interactive lessons, API, patterns, backlog
tools/, tests/                 grading, bank checks, smoke test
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

**Exam files are append-only.** Never reorder or delete questions in a published exam: ids come from position, and the layout is seeded per exam (`random.Random(700 + n)`). Reword in place freely; for answer changes bump `rev=`; to remove, use `DROP` (retires the id). See "Question ids and saved data" below. `"bank"` in track.json still exists as a last resort: bumping it archives `<track>-hist` and clears that track's progress, which the id scheme makes unnecessary.

## App architecture (`site/index.html`)

- Single script block wrapped in `{ }`. Data loads with `fetch` from `data/` (relative paths, so it works on any static host or sub-path).
- Hash routes (plain `#name`, letters/digits/hyphens only): `home`, `docs`, `doc-<docId>[--<sectionId>]`, `lessons`, `lesson-<id>`, `<track>`, `<track>-exam-N`, `<track>-review-N`, `<track>-docs`, `<track>-pack[-N]`, `<track>-drill` (due reviews for one track), `reviews` (all tracks), `<track>-exam-s<k>`/`<track>-review-s<k>` (simulations), `<track>-weak`. Track ids must never be a prefix of another id followed by `-`.
- **State** lives in `localStorage` (wrapped in try/catch):
  - `<track>-e<N>`: `{ans:{qn:answer}, flag:{qn:true}, conf:{qn:'s'|'u'}, left:seconds, done, recorded, cur, caseOpen}`
  - `<track>-hist`: array of attempts `{n, date, score, count, secs, topics:{topic:[got,count]}, wrong:[qn], sw:{topic:n}, cal:{s:[n,right],u:[n,right]}}`; the latest per exam feeds progress, readiness and packs. `sw` = sure-but-wrong per topic.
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
- **Static pages**: `build.py` writes `site/p/<track>.html` (one per catalog track: facts, guide date, practice exam links, domains, study docs and lessons, a "Start practicing" link into the app), `site/p/doc-<id>.html`, `site/p/lesson-<id>.html` and `site/p/index.html` (plain HTML, indexable, coloured with the track's or platform's `BR` palette), plus `sitemap.xml`/`robots.txt` when `content/site.json` has `url`. Share `badgefier.com/p/<track>.html` rather than an app `#route`: crawlers ignore the hash, so app links all show the home preview.
- **Link previews**: every page has Open Graph and Twitter card tags with its own title and description. Images (1200×630, committed): `site/og.png` (home and pages index), `site/og/vendor-<id>.jpg` (that vendor's track pages), `site/og/docs.jpg` (docs and lessons). `python3 tools/og_images.py` re-renders them from the catalog and the `BR` colours after `build.py`; re-run it when a vendor, its ready tracks or a theme changes.
- **Difficulty**: `tier(level)` maps vendor level names to 1–4 (Foundational, Associate, Professional, Expert); `lvlTag(tr)` renders the badge on cards and track headers, and the home page filters by it (`bf-home-level`).
- **Exam room**: Sure/Unsure toggle (`bf-conf`, on by default; answered-but-unrated cells get a ring marker), Pause (`st.paused`: clock stops, sheet and grid blur, answers locked) and Save & exit (progress and time kept; resume from the track page).
- **Review**: a results popup (`resultsDlg`, once per completed exam via `st.seenSummary`, reopen with Results); filters include sure-but-wrong, unsure-and-wrong, unsure-but-right; study links open in a new tab; each question has a "Report this question" button that opens a prefilled GitHub issue form (ref, question, key, my answer, source).
- **Study pack**: each section's "For:" lists the missed questions (number and first 60 characters, linked to the review).
- **Home**: the intro (description, policy and browser-storage notices) is a collapsed `<details>` (`bf-intro`) so filters and exams fit the first screen; the Back up tile shows the last backup age, coloured green < 7 days, amber 7–30, red older or never.
- **Question ids and saved data (schema 2)**: every question has a permanent id (`e<exam>q<n>` by position in `QS`, append-only; explicit `id=` for shared format questions) and a `rev`. The app saves answers, flags, Sure/Unsure, time, history and review cards by id (`qk(q)`), records the `rev` each answer was given on (`st.rv`), and flags answers whose question's rev changed (`chg()`): cleared and re-asked while in progress, shown as "updated" and excluded from the score in review. History records keep per-question results (`qr`: id, rev, topic, score); `mastery()` skips ids in the track's `retired` list. Saved-data changes go through numbered steps in `MIGRATIONS` (run on load and after importing a backup; `bf-schema`); never reshape a key without one. `content/tracks/<id>/questions.lock.json` records id, exam, rev, answer and stem hash; `build.py` refuses an answer change without a rev bump, a vanished id or a revived retired id, and `--check` (CI) also refuses a stale lock. With this, `bank` bumps (which wipe a track's progress) should no longer be needed.
- **Reviewed by a person**: an exam file's optional `REVIEWED = "YYYY-MM"` (build fails on another format) goes to `catalog.json` as `exams[].reviewed`. `revBadge(tr,e)` shows "Reviewed by a person (date): answers checked against public docs" or "Not yet reviewed by a person: report anything wrong" (link to the `question-error.yml` form) on the track page's exam list and at the top of the exam room and review; static track pages show the same per exam. Not on home cards (Filipe's call) and not on simulations. Set `REVIEWED` only when a person has taken the exam and checked every answer and explanation against its cited source. The rule: "reviewed" never means the questions match, resemble or were checked against the real exam; no badge, tooltip, About, CONTRIBUTING.md or report-form text may suggest it ("exam-like", "verified against the exam" and similar are banned), and reviewers never compare with or recall a real exam. Agents set `REVIEWED` only when Filipe says a person finished reviewing that exam.
- **Exam version note**: track.json `guideUpdated`/`guideUrl`/`guideNote` show the official guide date on the track page next to our last review (`verified`, the latest exam `VERIFIED`), amber when the guide changed less than 2 months before our review, red when after.
- **Exam size**: an exam file may set `DROP = [indices]` (into `QS` after formats are appended) to remove questions; retired questions stay in the lock and in history; no reset is needed.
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
6. `python3 build.py && python3 tools/check_questions.py <id> && python3 tests/smoke.py`.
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
