<div align="center">

# Badgefier

**Free, open, community-built practice for cloud and data certifications.**

[**badgefier.com**](https://badgefier.com) · [Contribute](CONTRIBUTING.md) · [Report a question](https://github.com/FilipeOliveira94/badgefier/issues/new?template=question-error.yml) · [Issues](https://github.com/FilipeOliveira94/badgefier/issues)

[![Deploy](https://github.com/FilipeOliveira94/badgefier/actions/workflows/deploy.yml/badge.svg)](https://github.com/FilipeOliveira94/badgefier/actions/workflows/deploy.yml)
[![Code: MIT](https://img.shields.io/badge/code-MIT-blue)](LICENSE)
[![Content: CC BY-SA 4.0](https://img.shields.io/badge/content-CC%20BY--SA%204.0-lightgrey)](LICENSE-CONTENT.md)
[![Stars](https://img.shields.io/github/stars/FilipeOliveira94/badgefier?style=social)](https://github.com/FilipeOliveira94/badgefier/stargazers)

</div>

## Why Badgefier

Every time we prepare for a cloud certification, we go through the same thing. We study the same topics again, look for courses, and then take mock exam after mock exam until we trust we'll pass. Each of us does this alone, and the next person starts from zero.

Badgefier is the idea that we can do it together: one shared question bank that each person who studies leaves a little better for the next one. Imagine if we had started this years ago.

It's also the only way it works. Nobody studies for every certification, so no one person could ever review them all. A community can, and studying is no different from anything else people build together.

Come help make the path easier for everyone who is learning after you.

> [!TIP]
> If Badgefier helps you, a ⭐ on the repo helps others find it.

## Content and contribution

```mermaid
flowchart LR
    A[Public docs and<br/>official exam guide] --> B[Original question<br/>with source and why]
    B --> C[Pull request]
    C --> D{CI checks}
    D -- pass --> E[Review and merge]
    E --> F[badgefier.com]
    G[Learners] -- Report this question --> H[Issue]
    H --> B
```

| ✅ Always | ❌ Never |
| --- | --- |
| Original questions written from public documentation and the official exam guide | Exam dumps, recalled questions or any real exam content |
| A source link and a "why" for every option | Text copied from docs, courses or paid practice tests |
| Brand colours only | Vendor logos, badge art or screenshots |
| Commits signed off under the DCO (`git commit -s`) | Unreviewed AI output: AI drafts are checked against the cited page before they merge |

> [!IMPORTANT]
> **No dumps, ever.** Contributions with real exam content are rejected, and reported content is removed first and reviewed after, normally within 72 hours. Open a [content concern](https://github.com/FilipeOliveira94/badgefier/issues/new?template=content-takedown.yml) or email filipeoliveira94@hotmail.com.

> [!NOTE]
> Badgefier is an open community project for learning purposes only. It is unofficial and not affiliated with, sponsored or endorsed by any certification vendor. A practice score is not a certification.

## Certifications

**47 certifications** from 5 vendors, labelled Foundational → Expert. ✅ = eight mock exams ready · the rest are open for contribution.

| Vendor | Ready | Catalog |
| --- | --- | :---: |
| Microsoft | ✅ DP-700 Fabric Data Engineer · ✅ DP-750 Azure Databricks Data Engineer · ✅ DP-600 Fabric Analytics Engineer · ✅ DP-900 Azure Data Fundamentals · ✅ AI-300 MLOps Engineer · ✅ AZ-900 Azure Fundamentals · ✅ AZ-104 Azure Administrator · ✅ DP-800 SQL AI Developer · ✅ DP-300 Azure Database Administrator · ✅ AI-103 AI Apps and Agents Developer | 14 |
| AWS | ✅ DEA-C01 Data Engineer Associate · ✅ AIF-C01 AI Practitioner · ✅ MLA-C02 ML Engineer Associate · ✅ CLF-C02 Cloud Practitioner · ✅ SCS-C03 Security Specialty | 11 |
| Google Cloud | ✅ PDE Professional Data Engineer · ✅ ACE Associate Cloud Engineer · ✅ CDL Cloud Digital Leader · ✅ PCD Professional Cloud Developer · ✅ PCDBE Professional Cloud Database Engineer | 9 |
| Databricks | ✅ Data Engineer Associate · ✅ Data Engineer Professional · ✅ Data Analyst Associate · ✅ ML Associate · ✅ ML Professional | 8 |
| Anthropic Claude | ✅ CCDV-P Developer Professional *(experimental)* | 5 |

Every certification has a short link to share: `badgefier.com/<track>`, for example [badgefier.com/dp700](https://badgefier.com/dp700).

<details>
<summary>Full catalog</summary>

| Vendor | Certifications |
| --- | --- |
| Microsoft | DP-700 ✅, DP-750 ✅, DP-600 ✅, DP-900 ✅, DP-800 ✅, AZ-900 ✅, AZ-104 ✅, DP-300 ✅, AI-103 ✅, PL-300, AZ-305, AZ-400, AI-200, AI-300 ✅ |
| AWS | DEA-C01 ✅, AIF-C01 ✅, MLA-C02 ✅, CLF-C02 ✅, SAA-C03, DVA-C03, SOA-C03, SAP-C03, DOP-C02, AIP-C01, SCS-C03 ✅ |
| Google Cloud | PDE ✅, ACE ✅, CDL ✅, ADP, PCA, PCDOE, PMLE, PCD ✅, PCDBE ✅ |
| Databricks | Data Engineer Associate ✅, Data Engineer Professional ✅, Data Analyst Associate ✅, ML Associate ✅, ML Professional ✅, Spark Developer Associate, GenAI Engineer Associate, Context Engineer Associate |
| Anthropic Claude | CCDV-P ✅, CCAO-F, CCDV-F, CCA-F, CCAR-P |

Claude tracks are experimental: the products change every week and the exams are new, so their questions can go stale quickly.

</details>

## Features

| | |
| --- | --- |
| **Study pack from your mistakes** | Ranks the doc sections behind the topics you missed and shows their key points. Deterministic, no AI. |
| **Spaced repetition across tracks** | Missed questions come back after 1, 3, 7, 16 and 35 days, sure-but-wrong first. |
| **Progress that survives updates** | Every question has a permanent id and revision, so fixing a question never wipes anyone's history. |
| **Sure / Unsure calibration** | Shows how often your "sure" answers were right, and filters review by sure-but-wrong. |
| **Pass readiness** | Per-domain estimate with its margin of error, from your latest attempts. |
| **Real exam formats** | Case studies in tabs, choose two or three, Yes/No, drag to order and dropdowns inside code. |
| **Simulations** | Fresh exams mixed from every mock, weighted by the official domain split. |
| **Interactive lessons** | Small visual simulations of one concept each: watermarks, SCD types, joins and skew, Delta files and more. |
| **Cross-exam overlap** | How much of another exam you already cover. |
| **No account, no tracking** | Everything stays in your browser, in English or Brazilian Portuguese. |

## Roadmap

Planned work, new tracks and ideas live in the [issues](https://github.com/FilipeOliveira94/badgefier/issues). Pick one, or open your own.

## Project layout

```
content/    catalog, docs library (Markdown), tracks and question banks (Python), lessons
docs/       contributor guides (LESSONS.md)
site/       the live app (a single index.html); site/data/ is generated by build.py
web/        the new site being built beside it (Astro + TypeScript, one real URL per page); preview only for now
tools/      grading and question-bank checks
tests/      Playwright smoke tests, short-link test, deploy guard
```

Formats, architecture and conventions are in [CLAUDE.md](CLAUDE.md).

## Contributing

Badgefier is built by its community. Fix a question, add an exam, write a doc or build a lesson: read [CONTRIBUTING.md](CONTRIBUTING.md) and the [Code of Conduct](CODE_OF_CONDUCT.md). Every commit is signed off under the [Developer Certificate of Origin](https://developercertificate.org/) (`git commit -s`), which certifies you wrote it and may submit it.

To run it locally:

```
pip install -r requirements.txt
./serve.sh        # macOS/Linux  (serve.bat on Windows), then open http://localhost:8000
```

The new site in `web/` needs Node 22. After `python3 build.py`:

```
cd web
npm ci
npm run dev       # then open http://localhost:4321
```

Every pull request from this repository also gets a preview of the new site at `web-pr-<N>.badgefier.pages.dev`. Pushes to `main` update `next.badgefier.pages.dev`. Neither is indexed, and badgefier.com keeps serving the current app until the switch.

## Privacy

No accounts, ads, analytics or cookies. Progress lives only in the browser's localStorage: it is not synced, and clearing site data, private windows or switching browser or device loses it. The app reminds users to export a backup (JSON) and import it elsewhere. Fonts are self-hosted (SIL OFL, see `site/fonts/`). The only third-party request is the LinkedIn composer, opened when a user presses that button.

## Disclaimer

Badgefier is an independent, unofficial study aid for learning purposes only, provided as is without warranty. Content may be incomplete or out of date; confirm details in the official documentation. A practice score is not a certification or a prediction of an exam result. All questions and docs are original. It is not affiliated with or endorsed by Anthropic, Microsoft, Amazon Web Services, Google or Databricks; product and certification names are trademarks of their respective owners and are used only to identify the exams covered.

## License

- Code (`build.py`, `site/index.html`, `tools/`, `tests/`, workflows): MIT, see [LICENSE](LICENSE).
- Content (`content/`: questions, explanations, docs, lessons): [CC BY-SA 4.0](LICENSE-CONTENT.md). Reuse is welcome with attribution, under the same license.
- Fonts in `site/fonts/`: SIL Open Font License 1.1.
