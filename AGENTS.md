# AGENTS.md — Badgefier

Project guide for coding agents: see `CLAUDE.md`.

## Agent workflow

Language, size and risk, review gates and model policy: `~/.agents/claude/workflow.md` (repo `FilipeOliveira94/agent-config`).

- **Profile:** solo
- **Language:** English for everything; the interface is bilingual (en + pt-BR) through `STR.en` / `STR.pt`
- **Hi risk here:** saved-data migrations (`MIGRATIONS`, localStorage keys, questions lock); new exams or tracks not in `content/catalog.json`; changes in exam coverage (domains, topics, domain weights); new content sources (`content/source-domains.json`); deploy (`.github/workflows/deploy.yml`, Cloudflare Pages config `web/public/_headers`, `web/public/_redirects`)
- **Risk rules:** `.github/risk.yml` rates a pull request by the files it changes; a file it does not list is Med, and so is a change to only `questions.lock.json`
- **Audit reports:** never run `tools/audit.py report` while `build.py` is running: it reads the `site/data/` the build rewrites
- **Skip review:** n/a (solo)
- **Plan stops:** above Sm + Lo (the default)
- **Model exceptions:** none
- **OpenAI project access:** approved
- **Framework:** none
- **Actions minutes:** public (free)
- **CI docs list:** a pull request that touches only `README.md`, `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `AGENTS.md`, `CLAUDE.md`, `LICENSE`, `LICENSE-CONTENT.md`, `docs/**` or `.claude/**` skips build and preview deploy. Not `**/*.md` and not `content/**`: `content/docs/**/*.md` and `tips.md` are built site content. The list lives in the `changes` job of `.github/workflows/deploy.yml`; the required check is the `ci` job
