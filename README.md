# Badgefier

> **An open community project for learning purposes only.** Free, unofficial and open for contribution. Not affiliated with, sponsored or endorsed by any certification vendor. Practice scores are not certifications.
>
> **No dumps, ever.** Exam dumps, recalled questions and any real exam content are strictly forbidden. They are never published, contributions containing them are rejected, and reported content is removed immediately.
>
> If Badgefier helps you, please ⭐ star the repo so others can find it.

Certification prep that runs as a static site: timed mock exams with full review, a docs library shared across platforms, study packs generated from your mistakes, spaced-repetition reviews, and interactive lessons. Interface in English and Brazilian Portuguese. Each exam track uses its platform's colours, dark by default.

**Claude tracks are experimental:** the products change weekly and the exams are new, so questions can go stale quickly. Treat them as an early branch.

**Catalog:** 47 exams across Anthropic Claude, Microsoft, AWS, Google Cloud and Databricks, labelled by difficulty (Foundational → Expert). **Ready (eight mock exams each):** DP-700, DP-750, Databricks Data Engineer Associate and Professional, Google Cloud Professional Data Engineer, AWS DEA-C01 and Claude CCDV-P. **Docs:** Microsoft Fabric, Azure Databricks, Databricks, AWS data engineering, Google Cloud data engineering, Claude in production, and general data engineering.

## Features

- **Mock exams**: the real formats: case studies in tabs, single answer, choose-two/three, Yes/No, drag-to-order and dropdowns inside code; timer, flags, Sure/Unsure marking, progress saved in the browser.
- **Review**: after marking an exam complete, every option is marked right/wrong with an explanation; calibration (how often your "sure" answers were right); filter by wrong, sure-but-wrong or flagged; search the text; jump to the docs that cover the topic.
- **Docs library**: full reference docs; every section carries tags and a key-points summary; search across all platforms.
- **Study pack**: picks the doc sections tagged with the topics you missed, ranks them by how much you missed and shows their key points. Deterministic, no AI.
- **Exam simulation**: fresh 50-question exams mixed from every mock, weighted by the official domain split.
- **Weak-topic quiz**: 15 questions from your three weakest topics with instant feedback.
- **Pacing** (optional): an on-pace bar during the exam and time per question in review.
- **Why each option is right or wrong** in review, for every new question.
- **Shareable result card**: a PNG of your score and domain bars, with a **Post to LinkedIn** button that copies the image and opens the LinkedIn composer with prefilled text (paste the image into the post).
- **Indexable static pages** for every doc and lesson (`site/p/`).
- **Spaced-repetition reviews**: missed questions from every track come back after 1, 3, 7, 16 and 35 days; sure-but-wrong first.
- **Progress and readiness**: scores by domain and topic, a pass-readiness estimate with its margin, attempt history.
- **Cross-exam overlap**: how much of another exam's material this one shares, and how much you already know from other tracks.
- **Freshness**: questions, docs and lessons show when they were last verified; old items are flagged (`tools/stale_report.py`).
- **Interactive lessons**: small visual simulations, one concept each, with objectives that tick themselves when you reach them and short answer questions (window types, watermarks, SCD types, incremental loads, Delta files, joins and skew, data skipping, Fabric access, capacity throttling, deployment pipelines), linked from exams, reviews, packs and docs. See [docs/LESSONS.md](docs/LESSONS.md) to write one.
- **Sources on every question** and a **Report this question** link that opens a prefilled GitHub issue.
- **Progress backup**: export and import your progress as a JSON file.

## Run locally

```
pip install -r requirements.txt
./serve.sh        # macOS/Linux  (serve.bat on Windows)
```

Open http://localhost:8000. The site is plain HTML/JS plus JSON files, so it must be served over HTTP; opening `index.html` directly won't load data.

## Deploy to Cloudflare Pages (badgefier.com)

`.github/workflows/deploy.yml` builds the data, runs the question checks and the smoke test, then uploads `site/` to Cloudflare Pages with Wrangler.

1. In Cloudflare, create a Pages project named `badgefier` (Workers & Pages → Create → Pages → **Direct Upload**; upload any folder once, or run `npx wrangler pages project create badgefier`).
2. Create an API token with **Cloudflare Pages: Edit** and note your account ID.
3. In GitHub → Settings → Secrets and variables → Actions, add secrets `CLOUDFLARE_API_TOKEN` and `CLOUDFLARE_ACCOUNT_ID` (and optionally the variable `CLOUDFLARE_PROJECT` if the project has another name).
4. Push to `main`: production deploys. Pull requests from branches of this repo get a preview URL posted as a comment; forks are built and tested only.
5. In the Pages project → **Custom domains**, add `badgefier.com` and `www.badgefier.com`. The domain is registered with Cloudflare Registrar, so its DNS zone is already in the same account and Cloudflare creates the records and the TLS certificate automatically (no nameserver changes). Then add a Redirect Rule (Rules → Redirect Rules → "Redirect from WWW to root") so `badgefier.com` is the one canonical host.
6. Optional hardening in the zone: SSL/TLS mode **Full (strict)**, **Always Use HTTPS**, and HSTS once everything works.

`content/site.json` sets `url` to `https://badgefier.com`, so the build writes canonical links, `sitemap.xml` and `robots.txt`. `site/_headers` sets security and cache headers.

## Roadmap ideas

- Question banks for more tracks; docs for AWS, Google Cloud, Databricks and Claude.
- Hotspot questions (click a region of a diagram).
- Offline install (PWA).

## Project layout

```
content/   catalog, docs library (Markdown), tracks and question banks (Python), interactive lessons
docs/      contributor guides (LESSONS.md)
site/      the app (single index.html); site/data/ is generated by build.py
tools/     grading and question-bank checks
tests/     Playwright smoke test
```

Formats, architecture and conventions are documented in [CLAUDE.md](CLAUDE.md); contribution rules in [CONTRIBUTING.md](CONTRIBUTING.md).

## Contributing

Badgefier is built by its community. Fix a question, add an exam, write a doc or build a lesson: read [CONTRIBUTING.md](CONTRIBUTING.md) and the [Code of Conduct](CODE_OF_CONDUCT.md). Every commit is signed off under the [Developer Certificate of Origin](https://developercertificate.org/) (`git commit -s`), which certifies you wrote it and may submit it.

## Content policy and takedowns

- All questions, explanations and docs are original and cite the public page they were written from. Real exam content, recalled questions, dumps and paid practice tests are never accepted.
- No vendor logos, badge images or screenshots.
- Questions and docs are drafted with AI assistance, then checked against the cited pages and reviewed before publishing.
- Anyone who believes content is copied or infringes their rights can open a [content concern](https://github.com/FilipeOliveira94/badgefier/issues/new?template=content-takedown.yml) or email the maintainer, Filipe de Paula Oliveira, at filipeoliveira94@hotmail.com. Reported content is removed first and reviewed after, normally within 72 hours.

## Privacy

No accounts, ads, analytics or cookies. Progress lives only in the browser's localStorage: it is not synced, and clearing site data, private windows or switching browser or device loses it. The app reminds users to export a backup (JSON) and import it elsewhere. Fonts are self-hosted (SIL OFL, see `site/fonts/`). The only third-party request is the LinkedIn composer, opened when a user presses that button.

## Disclaimer

Badgefier is an independent, unofficial study aid for learning purposes only, provided as is without warranty. Content may be incomplete or out of date; confirm details in the official documentation. A practice score is not a certification or a prediction of an exam result. All questions and docs are original. It is not affiliated with or endorsed by Anthropic, Microsoft, Amazon Web Services, Google or Databricks; product and certification names are trademarks of their respective owners and are used only to identify the exams covered.

## License

- Code (`build.py`, `site/index.html`, `tools/`, `tests/`, workflows): MIT, see [LICENSE](LICENSE).
- Content (`content/`: questions, explanations, docs, lessons): [CC BY-SA 4.0](LICENSE-CONTENT.md). Reuse is welcome with attribution, under the same license.
- Fonts in `site/fonts/`: SIL Open Font License 1.1.
