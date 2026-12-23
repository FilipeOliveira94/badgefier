# Contributing to Badgefier

Thanks for helping. Badgefier is an open community project for learning purposes only: free, unofficial, and maintained by the people who use it. Please read the content rules before adding questions or docs, and follow the [Code of Conduct](CODE_OF_CONDUCT.md).

## Sign-off (DCO)

Sign off every commit with `git commit -s`. This adds a `Signed-off-by:` line certifying, under the [Developer Certificate of Origin 1.1](https://developercertificate.org/), that you wrote the change (or have the right to submit it) and that it may be published under the project's licenses: MIT for code, CC BY-SA 4.0 for content in `content/`.

If you use AI tools to draft questions or docs, you are still the author responsible for them: check every fact against the cited page and rewrite anything that reads like copied documentation.

## Zero tolerance for dumps

Exam dumps, braindumps, questions recalled from a real exam, screenshots or paraphrases of real exam items, and content from paid practice tests are **strictly forbidden**. Pull requests containing them are closed, the content is removed from history where possible, and repeat submitters are blocked. Do not post them in issues or discussions either.

## Content rules

1. **Original work only.** Questions must be written from public documentation and the official exam outline. Do not submit questions recalled from a real exam, from "dump" sites or from paid practice tests. Certification candidate agreements forbid sharing exam content, and such submissions will be removed.
2. **No copied documentation.** Write docs in your own words. Quote at most a short phrase, and link to the official page for detail.
3. **No logos or trademarks as branding.** Vendor and product names are used only to identify the exam a track prepares for.
4. **Accuracy.** Cite or verify current facts (limits, defaults, exam details). If something changed, update the doc and the affected questions in place.

## Sources are mandatory

Every question must cite the public page it was written from: `Q(..., source="https://learn.microsoft.com/...")`. `build.py` fails when a question has no source or cites a domain outside `content/source-domains.json` (official vendor docs and exam pages only). An exam file may set `SOURCE = "<official outline URL>"` as a fallback, but new questions should always cite the specific page.

New questions also need `why=[...]`: one short line per option saying why it is right or wrong (shown in review). Keep all options about the same length and shape. `tools/check_questions.py` fails when the correct option is much longer or much shorter than every distractor, and warns when, in an exam, the correct option is the longest (or the shortest) in fewer than 15% or more than 45% of single-answer questions.

## Changing published questions

Progress is saved by permanent question id, so the rules below keep everyone's history valid:

- **Exam files are append-only.** Add new questions at the end of `QS`; never reorder or delete. Ids are `e<exam>q<n>` by position (format questions shared across exams set `id=` explicitly).
- **Wording, typo or explanation fixes** in the stem, a wrong option or the explanation: edit in place. The build prints a warning listing the question ids, as a reminder to bump `rev` if the meaning changed.
- **Answer or meaning changes**, or a different number of options or question kind: edit and add `rev=2` (or the next number) to that `Q(...)`. Run `python3 build.py` in a git checkout **before committing the edit**: it copies the replaced version from git history into `content/tracks/<id>/archive.json`, so people who answered it still review it as they took it. Commit `archive.json` with the lock. An exam in progress clears and asks again the answers given on the old revision.
- **Case-study text**: an edit is treated as wording (the build warns). If it changes what a case question means, bump that question's `rev`; its archived copy keeps the old case.
- **Editing the text of a keyed option** (a correct option, any Yes/No statement or `order` item, the correct choice of a dropdown) fails the build unless you choose: add `rev=<next>` if the meaning changed, or, for a wording-only fix such as a typo, list the id in the exam file as `WORDING = ["e3q12"]` (the error message names the id). Run `python3 build.py` once with it, then remove the id from `WORDING` before committing: CI fails while an entry the lock already records is still listed, so it can never cover a later edit.
- **Removing a question**: leave it in place and add its index to `DROP = [...]` in the exam file. It becomes retired: old reviews show it from the exam file, history still counts correctly, new attempts skip it. A retired question is frozen: editing its text or rev fails the build.
- Run `python3 build.py` and **commit `content/tracks/<id>/questions.lock.json`** (and `archive.json` when it changed). CI runs `python build.py --check` and fails if the lock is out of date, an answer or keyed text changed without a rev bump (or `WORDING`), a spent `WORDING` entry is still listed, a question disappeared without DROP, a retired id came back or changed, or `archive.json` lacks or alters a version the lock records as replaced. That check needs no git history.

## Reviewing an exam

Each practice exam shows "Reviewed by a person" or "Not yet reviewed by a person". To review one:

1. Take the exam in the app, then go through every question in review.
2. For each question, open its cited source and check that the answer and every explanation agree with it. Fix or report what doesn't (the rules above apply).
3. Judge whether the exam was useful for studying.
4. Set `REVIEWED = "YYYY-MM"` (the month you finished) in the exam file and open a pull request.

**What "reviewed" means, and what it does not.** A reviewed exam is one a person took and checked: every question's answer and explanation agree with its cited public source, and the exam was useful for studying. It never means the questions match, resemble or were checked against the real exam. As a reviewer, do not compare questions with what you saw in a real exam, do not add anything recalled from one, and never report "this was on the exam" (or "this was not"). Certification candidate agreements forbid sharing exam content, and such comments or contributions are removed.

## What CI checks on your pull request

Every pull request runs `.github/workflows/deploy.yml`: `python build.py --check`, `python tools/check_questions.py` and the browser tests in `tests/`. Pull requests from branches of this repo also get a preview deployment.

| Your change | What you do | CI |
|---|---|---|
| Fix wording in the stem, a wrong option or an explanation | Run `python3 build.py`, commit the updated `questions.lock.json` | Passes (the build warns with the ids); the lock diff shows only `stem` or `opts` hashes changing |
| Fix a typo in a correct option, a Yes/No statement, an `order` item or a correct dropdown choice | Add the id to `WORDING = [...]`, run `python3 build.py`, remove it again, commit the lock | Passes; the lock diff shows `opts` hashes changing with the same `rev`. Without `WORDING` or a rev bump it fails: "changed the text of a correct option … bump rev … or add it to WORDING" |
| Change what a correct option, statement or item says | Add `rev=<next>` to that `Q(...)`, run the build before committing, commit the lock and `archive.json` | Passes; the lock diff shows `opts` and `rev` changing and a `was` entry; `archive.json` gains the old version |
| Change a correct answer | Add `rev=<next>` to that `Q(...)`, as above | Passes; the lock diff shows `ans` and `rev` changing and a `was` entry. Without the rev bump it fails: "answer changed A -> B; bump rev" |
| Forget to commit `archive.json` after a rev bump | | Fails: "archive.json has no copy of e3q12@1" |
| Add or remove an option | Add `rev=<next>` to that `Q(...)` | Passes; the lock diff shows `perm` and `rev` changing. Without the rev bump it fails: "changed its kind or number of options; bump rev" |
| Remove a question | Add its index to `DROP` | Passes; the lock marks it `retired`, and every other question keeps its option order (pinned in the lock). Deleting it fails: "question disappeared" |
| Add questions or a new exam file | Append, run the build, commit the lock | Passes; new rows in the lock |
| Re-add a retired question | Add it as a new question instead | Fails |
| Forget to commit the lock | | Fails: "questions.lock.json is out of date" |
| Unbalanced options or missing `why`/sources | Rebalance or complete them | `check_questions.py` fails |
| Change how the app stores progress | Ask in an issue first. A numbered step in `MIGRATIONS` (`web/src/lib/core/migrations.ts`), never a reshaped key | `npm test` (recorded results in `web/test/golden/`) and `tests/web_saved_data.py` must pass |

Reviewers: read the `questions.lock.json` diff first. Any change in an `ans` column is an answer-key change and needs a source that supports it. A changed `pos` or `perm` on an existing row moves saved answers to other options; it should only appear together with a `rev` bump. A changed `opts` hash with the same `rev` is an edit someone declared wording only: check that the new text means the same thing. An `archive.json` entry should only appear together with a `rev` bump and the matching `was` entry in the lock; never edit an archived copy.

## Reporting and takedowns

- Wrong or outdated question: use **Report this question** in the review screen (opens a prefilled issue) or the "Wrong or outdated question" issue form.
- Suspected copied content: open a "Content concern / takedown request" issue. Reported content is removed first and reviewed after.
- Anything else (a new track, a doc, a lesson, a site change): open a "Task or idea" issue with its scope and acceptance.

### Labels

Every issue gets one `type:` label and, once it is planned, one `size:` label. The scheme lives in `.github/labels.json`; the "Sync labels" workflow applies it when that file changes on `main`.

| Type | When |
| --- | --- |
| `type:fix` | Something does not work as intended: a wrong answer, a bug |
| `type:user-requested` | Came from using the site |
| `type:planned` | New track or capability from planning |
| `type:optimization` | Same behaviour, faster or smaller |
| `type:infrastructure` | CI, deploy, tooling |
| `type:security` | Vulnerability or privacy |
| `type:visibility` | Launch, SEO, outreach |
| `type:maintenance` | Docs, chores, refactors |
| `type:research` | The outcome is a decision or report |

Take the first type that fits. Sizes: `size:Sm` about one session, `size:Md` one to two, `size:Lg` more (consider splitting it). `content`, `takedown`, `good first issue` and `help wanted` are added where they apply.

## Workflow

```
pip install -r requirements-dev.txt && playwright install chromium
python3 build.py
python3 tools/check_questions.py <track>
python3 tools/check_questions.py --similar <track>   # near-duplicates, warning only
(cd web && npm ci && npm run build)                  # the site, needs Node 22
python3 tests/web_smoke.py
```

To audit a bank's difficulty, context and repetition, follow `docs/question-rubric.md`; results go in `docs/audits/<track>.md`.

See `CLAUDE.md` for file formats, architecture and the track checklist. Never reorder or delete questions in a published exam file; add a new exam file instead.
