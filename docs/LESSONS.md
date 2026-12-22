# Writing interactive lessons

Interactive lessons are Badgefier's main differentiator: each one turns a single exam concept into something the learner **changes** and **watches react**. A good lesson makes the exam answer obvious because the learner has *seen* the consequence, not memorized a sentence.

This guide covers what makes a lesson good, how lessons are built, the visual patterns to reuse, and a backlog of lessons to write.

## 1. What a good lesson is

| Principle | In practice |
| --- | --- |
| **One concept, one picture** | "Watermarks decide which late events count", not "streaming". If you need two pictures, write two lessons. |
| **Manipulate → consequence** | Every control changes something visible within 100 ms: a bar grows, a row turns red, a count changes. No control is decorative. |
| **Reveal the trap** | Build the state where the wrong exam answer *looks* right, then let the learner break it (deletes missed by watermarks, Spark bypassing SQL security, a deployed lakehouse arriving empty). |
| **Numbers, not adjectives** | Show the quantities an exam reasons about: rows read, files scanned, MB moved, minutes of overage. Put 2–4 of them in a `.stat` row. |
| **Explain the current state** | `ctx.say()` describes what the learner is looking at *now*, in one or two sentences, and changes with the state. |
| **Simplify honestly** | Models are simplified; say so in the explanation when a simplification could mislead. Never invent behaviour: check vendor docs for anything the lesson asserts. |
| **Done in 3–5 minutes** | The objectives should take a few minutes in total. |

### Anatomy of the page

1. Title, platform, one-sentence summary.
2. **Panel** (left): controls and a stat row.
3. **Stage** (right): the picture, plus a live explanation underneath.
4. **Objectives**: 3–5 challenges, saved per browser. Two kinds:
   - **auto**: the learner reaches a state in the simulation and the row ticks itself, with a toast. The lesson calls `ctx.reached('<id>')` when the state holds.
   - **answer**: a question with a short typed answer (a number or a word read off the simulation). Checked on Enter or the Check button; after two wrong tries the learner can reveal the answer. The `why` line shows once solved.
5. **Exam takeaways**: 3–5 rules, each one something a question could test, key term in bold.
6. **Read more** and **Exams**: generated from the lesson's `tags` (doc sections and tracks that share a tag).

## 2. Files

```
content/lessons/<lesson-id>/
  lesson.json    metadata (validated by build.py)
  lesson.js      the interactive part
```

Scaffold with `python3 tools/new_lesson.py <lesson-id> <platform> "Title"`, then run `python3 build.py`. The build copies `lesson.js` to `site/lessons/<id>.js` and adds the metadata to `catalog.json`. On the current site the URL is `#lesson-<id>`; on the new site (`web/`) it is `/lessons/<id>/`.

### How the new site runs a lesson

The same `lesson.js` runs unchanged on both sites.

- **Page** (`web/src/pages/lessons/[lesson].astro`): title, summary, objectives, takeaways and links are static HTML built from `lesson.json`, so they read with JavaScript off. A note then replaces the simulation and the answer boxes.
- **Script**: `npm run build` and `npm run dev` copy `site/lessons/<id>.js` to `web/public/lessons/`, which serves it as `/lessons/<id>.js`.
- **Runtime** (`web/src/scripts/lesson.ts`): defines `window.Badgefier.lesson`, loads the script, calls your function with `ctx`, and handles objectives and answers. If the script is missing or throws while starting, the page says so and the browser console has the error.
- **Saved progress**: `bf-lesson-<id>-done` holds the completed objective ids and `bf-lesson-<id>-<key>` holds each `ctx.store` value, both as JSON. Learners keep these across updates, so don't rename a lesson, an objective id or a store key once it is published. Don't use `done` as a store key.

### Test a lesson

```
python3 build.py                               # validates lesson.json and lesson.js; run it again after every edit
python3 tests/smoke.py                         # the current site
cd web && npm ci && npm run dev                # http://localhost:4321/lessons/<id>/ (restart it after build.py)
cd web && npm run build && cd .. && python3 tests/test_web_build.py && python3 tests/web_smoke.py
```

### lesson.json

```json
{
 "title": "Late data and watermarks",
 "platform": "general",
 "summary": "Events arrive out of order. Move the watermark delay and see which late events still count.",
 "tags": ["streaming", "fabric.real-time"],
 "verified": "2026-12",
 "challenges": [
  {"id": "keep-all", "auto": true, "text": "Find the smallest delay that keeps every event."},
  {"id": "zero-drops", "text": "With the delay at 0, how many events are dropped?", "answer": ["3"], "why": "Events 4, 7 and 9 arrive after the watermark passed their window."},
  {"id": "cost", "text": "Name one cost of a long delay.", "answer": ["state", "memory", "latency"], "contains": true}
 ],
 "takeaways": ["Watermark = latest event time seen − allowed delay ...", "..."]
}
```

- `platform`: an id from `content/platforms.json`. Use `general` for concepts that hold on every platform (most data-engineering concepts do); use a platform id when the behaviour is product-specific.
- `tags`: doc tags (see the docs library). **The first tag is the primary one** and ranks "Read more". Tags connect the lesson to tracks (exam pages list lessons whose tags appear in their `topicTags`), to study packs (lessons for missed topics) and to review screens ("Try:" links). The build warns about tags no doc uses.
- `verified`: `YYYY-MM` when the behaviour was last checked against vendor docs. The page shows it, flagged after 6 months; `tools/stale_report.py` lists stale items.
- `challenges`: each needs a unique `id` and `text`, plus either `"auto": true` or an `answer` list. The build fails when an auto id never appears as `ctx.reached('<id>')` in lesson.js.
- Answers are compared after lower-casing, stripping accents and punctuation; any listed value matches; numbers match by value (`"10"` accepts `10 MB`). `"contains": true` accepts any input that contains a listed value (use it for one-word concepts). Make answers readable off the simulation, not trivia.
- `takeaways` and challenge `text`/`why` support `**bold**` and `` `code` ``.

### lesson.js and the `ctx` API

```js
Badgefier.lesson('<lesson-id>', ctx => {
  ctx.panel.innerHTML = `...controls...`;   // left card
  const fig = ctx.fig(360);                 // SVG figure appended to ctx.stage (min height px)
  function update() {
    // read controls → derive state → write stats → ctx.say(...) → fig.draw(...)
  }
  ctx.panel.addEventListener('input', update);
  update();
});
```

| Member | Purpose |
| --- | --- |
| `ctx.panel` | Left card element. Put controls here. Styled: `label` (stacked label + control), `select`, `input[type=range]`, `.checks` (checkbox list), `.seg2` (segmented buttons with `aria-pressed`), `.btn`, `.btn.pri`, `.row` (button row), `.stat` (number tiles: `<div><b>42</b><span>label</span></div>`). |
| `ctx.stage` | Right card element. Put the picture here: `ctx.fig()`, HTML tables (`table.mini`, rows can use classes `new`, `gone`, `cur`), `.cols2` / `.cols3` grids, `.lane` / `.lane-item` boxes. |
| `ctx.fig(minHeight, parent?)` | Creates a responsive SVG. `fig.draw((w, h, c) => svgMarkup)` renders at the real pixel size and re-renders on resize; call `fig.draw()` with no argument to redraw. `fig.label(text)` sets the accessible description. The observer disconnects itself when the lesson unmounts. |
| `c` / `ctx.colors()` | Theme colours: `acc, ink, mute, line, ok, bad, flag, card, bg, accInk`. Always draw with these; never hard-code colours, so lessons work in every platform theme and in light mode. |
| `ctx.say(html)` | Sets the live explanation under the stage (announced to screen readers). |
| `ctx.$(selector)` | Query inside the panel or stage. |
| `ctx.store.get(key, default)` / `.set(key, value)` | Per-lesson persistence in localStorage (e.g. the last chosen mode). |
| `ctx.esc(text)` | Escape text before putting it in HTML. |
| `ctx.reached(id)` | Marks an auto objective complete. Call it from `update()` whenever the state satisfies the objective; repeated calls are ignored. Ids not declared as `auto` in lesson.json are ignored. |

### Rules the smoke tests enforce

`tests/smoke.py` (current site) and `tests/web_smoke.py` (new site) open every lesson at 1280 px and 390 px, set every select to its last option, push every range to max, toggle every checkbox, press every button and type each listed answer. They fail on JavaScript errors, on horizontal overflow, or when `ctx.say()` leaves the explanation empty. `tests/web_smoke.py` also fails when the two sites show or save something different after the same actions, so a lesson must not depend on random numbers or the current time. Design for those extremes.

## 3. Visual patterns to reuse

| Pattern | Use it for | Example |
| --- | --- | --- |
| **Timeline** (x = time, marks or bars) | Windows, triggers, schedules, retention | `stream-windows`, `capacity-throttling` |
| **Two-time scatter** (event time × arrival time) | Lateness, ordering, watermarks | `late-data-watermarks` |
| **Before/after tables** with row states (`new`, `gone`, `cur`) | SCD, MERGE, CDC, dedup, joins | `scd-types`, `incremental-loads` |
| **File/partition tiles** | Storage layout, compaction, skipping, small files | `delta-files`, `data-skipping` |
| **Task bars** (one bar per task/partition) | Parallelism, skew, shuffles, throughput | `join-strategies` |
| **Stage lanes** (columns of boxes) | Environments, promotion, replication, regions | `deployment-pipelines` |
| **Decision matrix** (inputs → allowed/denied table with reasons) | Permissions, policies, feature support | `fabric-access` |
| **Flow with tokens** (boxes and arrows, dots moving through) | Pipelines, queues, retries, backpressure | backlog |
| **Budget gauge** (stacked bars vs a limit line) | Capacity, quotas, cost, throttling | `capacity-throttling` |

Drawing rules: SVG sized from `w`/`h`; labels never overlap marks (put values beside bars, not inside thin ones); show fewer ticks under 520 px; minimum 44 px touch targets for controls; colour is never the only signal (pair red/green with a word or a strike-through).

## 4. Checklist before opening a PR

- [ ] One concept; the summary states what the learner changes and watches.
- [ ] Every control visibly changes the picture or the numbers.
- [ ] The trap state is reachable and explained.
- [ ] `ctx.say()` describes the current state, not generic text.
- [ ] Behaviour checked against vendor docs; simplifications stated.
- [ ] 3–5 `challenges` (mix auto and answer), every auto id wired to `ctx.reached`; 3–5 testable `takeaways`; `verified` set.
- [ ] Tags match existing doc tags; the first tag is the primary concept.
- [ ] Colours only from `c` / `ctx.colors()`; works at 390 px.
- [ ] `python3 build.py`, both smoke tests and `tests/test_web_build.py` pass (see "Test a lesson"). A new lesson also needs its preview checked on the pull request's `web-pr-<N>` deploy.

## 5. Backlog

Grouped by platform; ✓ = exists. Pick one, scaffold it, follow the checklist.

**General (data engineering)**
- ✓ Stream window types · ✓ Late data and watermarks · ✓ SCD types · ✓ Full/watermark/CDC loads · ✓ Delta files, OPTIMIZE, VACUUM · ✓ Join strategies and skew · ✓ Partitioning, Z-order, data skipping
- Deduplication: `row_number` vs `dropDuplicates` vs `arg_max` on the same messy table
- MERGE step by step: matched/not matched/not matched by source, duplicate-source failure
- Star vs snowflake: query joins counted as dimensions are normalized
- Exactly-once: checkpoints and idempotent sinks across a simulated crash
- Shuffle partitions and AQE coalescing: too many vs too few partitions
- File formats: row vs columnar scan cost for a narrow query
- Isolation levels: concurrent writers and snapshot conflicts

**Microsoft Fabric**
- ✓ Access simulator · ✓ Capacity smoothing and throttling · ✓ Deployment pipelines
- Git integration: workspace vs branch, commit/update, conflicts, branch out
- Pipeline expression playground: Lookup output → `@activity().output.value`, ForEach `@item()`
- Shortcut vs mirroring vs copy: latency, storage and freshness side by side
- Eventstream builder: drag operators, see the event schema change at each step
- Eventhouse caching vs retention: where a query reads from as the hot window moves
- Starter vs custom pools: session start time with and without managed VNet
- Direct Lake framing and fallback to DirectQuery

**Power BI / Azure**
- Star schema relationships and filter direction
- DAX row context vs filter context (`CALCULATE` with one filter at a time)
- Azure SQL vector search basics (DP-800): embeddings and nearest neighbours in 2D

**AWS**
- IAM policy evaluation: explicit deny, allow, SCP, permission boundary
- S3 storage classes and lifecycle cost over a year
- Kinesis shards and throughput; Glue job bookmarks (incremental)
- VPC routing: public/private subnets, NAT, endpoints

**Google Cloud**
- BigQuery partitioning and clustering: bytes scanned per query
- Pub/Sub delivery: ack deadlines, redelivery and ordering keys
- IAM resource hierarchy: org → folder → project inheritance

**Databricks**
- Unity Catalog privileges and inheritance
- Delta Live Tables expectations: warn vs drop vs fail
- Auto Loader vs COPY INTO: file discovery modes

**Anthropic Claude**
- Context window budget: system prompt, history, tools, output
- Prompt caching: what gets cached and what invalidates it
- Tool use loop: model ↔ tool calls step by step
- RAG pipeline: chunk size vs retrieval quality
