## What this changes

<!-- Track / docs / lessons / app. One line per change. -->

## Content checklist (required for questions, docs and lessons)

- [ ] Every new or changed question passes `source="<URL>"` pointing to the public page it was written from (official docs or exam outline).
- [ ] I wrote all questions, explanations and docs myself from public documentation and the official exam outline.
- [ ] Nothing here comes from a real exam (including questions I remember), a "dump" or braindump site, or a paid practice test.
- [ ] Docs are in my own words; any quote is a short phrase and the source is linked.
- [ ] No vendor logos, badge images or screenshots were added.
- [ ] I did not reorder or delete questions in an already-published exam file.
- [ ] My commits are signed off (`git commit -s`) under the Developer Certificate of Origin, and I agree to license content under CC BY-SA 4.0 and code under MIT.

## Checks

- [ ] `python3 build.py` passes with no new warnings
- [ ] `python3 tools/check_questions.py <track>` looks balanced (letters, domains, longest-answer share)
- [ ] `python3 tests/web_smoke.py` passes (after `cd web && npm run build`)
