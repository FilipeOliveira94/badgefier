"""Deploy guard for .github/workflows/deploy.yml: the new site (web/) can never reach production.

badgefier.com serves the Cloudflare Pages deployment of the `main` branch. Until the cutover (#68),
only the `deploy` job may upload there, and it uploads `site/`. The new site's `deploy-web` job uploads
`web/dist` under the `next` alias (pushes to main) or `web-pr-<N>` (pull requests) only.

The checks also run against broken copies of the workflow (negative controls), so a check that stops
catching its case fails this test too.

Usage: python3 tests/test_deploy_workflow.py   (needs PyYAML; no build, no browser)
"""
import os, re, sys
import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WORKFLOW = os.path.join(ROOT, '.github', 'workflows', 'deploy.yml')

PROD_BRANCH = "${{ github.event_name == 'pull_request' && github.head_ref || 'main' }}"
WEB_BRANCH = "${{ github.event_name == 'pull_request' && format('web-pr-{0}', github.event.pull_request.number) || 'next' }}"


def needs(job):
    n = job.get('needs', [])
    return [n] if isinstance(n, str) else list(n)


def deploy_commands(job):
    """The wrangler `pages deploy` commands of a job, whitespace-normalised."""
    out = []
    for step in job.get('steps', []):
        cmd = (step.get('with') or {}).get('command', '')
        if 'pages deploy' in cmd:
            out.append(' '.join(cmd.split()))
    return out


def downloads(job):
    return [(s['with'].get('name'), s['with'].get('path')) for s in job.get('steps', [])
            if str(s.get('uses', '')).startswith('actions/download-artifact')]


def uploads(job):
    return [(s['with'].get('name'), s['with'].get('path')) for s in job.get('steps', [])
            if str(s.get('uses', '')).startswith('actions/upload-artifact')]


def problems(wf):
    """Every broken deploy rule in the parsed workflow; empty when the workflow is safe."""
    bad = []
    jobs = wf['jobs']
    for name in ('build', 'deploy', 'deploy-web', 'ci'):
        if name not in jobs:
            return [f'job {name!r} is missing']
    build, prod, web, ci = jobs['build'], jobs['deploy'], jobs['deploy-web'], jobs['ci']

    # 1. Only `deploy` uploads to Cloudflare with a branch that can be `main`, and it uploads site/.
    for name, job in jobs.items():
        for cmd in deploy_commands(job):
            target = cmd.split('pages deploy', 1)[1].split()[0]
            branch = re.search(r'--branch=(\$\{\{.*?\}\}|\S+)', cmd)
            branch = branch.group(1) if branch else ''
            if name == 'deploy':
                if target != 'site' or branch != PROD_BRANCH:
                    bad.append(f'deploy: expected `pages deploy site --branch={PROD_BRANCH}`, got {cmd!r}')
            elif name == 'deploy-web':
                if target != 'web/dist':
                    bad.append(f'deploy-web uploads {target!r}, not web/dist')
                if branch != WEB_BRANCH:
                    bad.append(f'deploy-web --branch must be {WEB_BRANCH}, got {branch!r}')
            else:
                bad.append(f'job {name!r} deploys to Cloudflare Pages: {cmd!r}')
    if len(deploy_commands(prod)) != 1:
        bad.append('deploy must have exactly one `pages deploy` command')
    if len(deploy_commands(web)) != 1:
        bad.append('deploy-web must have exactly one `pages deploy` command')
    # a literal main anywhere in deploy-web (branch, ref or environment) is a route to production
    web_text = yaml.safe_dump(web)
    if re.search(r"\bmain\b", web_text.replace("refs/heads/main", "")) or 'production' in web_text:
        bad.append('deploy-web mentions main or production')

    # 2. Artifacts: build uploads site/ and web/dist; each deploy job downloads only its own.
    up = uploads(build)
    if ('site', 'site') not in up or ('web', 'web/dist') not in up:
        bad.append(f'build must upload site -> site and web -> web/dist, uploads {up}')
    if downloads(prod) != [('site', 'site')]:
        bad.append(f'deploy must download only the site artifact, downloads {downloads(prod)}')
    if downloads(web) != [('web', 'web/dist')]:
        bad.append(f'deploy-web must download only the web artifact, downloads {downloads(web)}')

    # 3. deploy-web runs on its own: a failure there never blocks or changes the production deploy.
    if 'build' not in needs(web) or 'deploy' in needs(web):
        bad.append(f'deploy-web must need build and not deploy, needs {needs(web)}')
    if 'deploy-web' in needs(prod):
        bad.append('deploy must not wait for deploy-web')

    # 4. The required check covers the new site's job, and the build builds it.
    if 'deploy-web' not in needs(ci) or 'build' not in needs(ci):
        bad.append(f'ci must need build and deploy-web, needs {needs(ci)}')
    runs = ' '.join(str(s.get('run', '')) for s in build.get('steps', []))
    for cmd in ('npm ci', 'npm run check', 'npm run build', 'tests/test_web_build.py', 'tests/web_smoke.py', 'tests/test_deploy_workflow.py'):
        if cmd not in runs:
            bad.append(f'build does not run {cmd!r}')

    # 5. Fork pull requests have no secrets: deploy-web skips them, like deploy.
    cond = str(web.get('if', ''))
    if 'github.event.pull_request.head.repo.full_name == github.repository' not in cond:
        bad.append('deploy-web must skip pull requests from forks')
    return bad


def set_command(job, fn):
    for step in job['steps']:
        w = step.get('with') or {}
        if 'pages deploy' in w.get('command', ''):
            w['command'] = fn(w['command'])


def main():
    text = open(WORKFLOW, encoding='utf-8').read()
    fails = [f'workflow: {p}' for p in problems(yaml.safe_load(text))]

    # negative controls: each broken copy must be caught
    mutations = {
        'web deploys to main': lambda j: set_command(j['deploy-web'], lambda c: c.replace(WEB_BRANCH, "${{ 'main' }}")),
        'web deploys to the PR branch': lambda j: set_command(j['deploy-web'], lambda c: c.replace(WEB_BRANCH, PROD_BRANCH)),
        'web uploads site/': lambda j: set_command(j['deploy-web'], lambda c: c.replace('pages deploy web/dist', 'pages deploy site')),
        'prod uploads web/dist': lambda j: set_command(j['deploy'], lambda c: c.replace('pages deploy site', 'pages deploy web/dist')),
        'web in production env': lambda j: j['deploy-web']['environment'].update(name='production'),
        'web waits on deploy': lambda j: j['deploy-web'].update(needs=['changes', 'build', 'deploy']),
        'ci ignores deploy-web': lambda j: j['ci'].update(needs=['changes', 'build', 'deploy']),
        'web runs for forks': lambda j: j['deploy-web'].update({'if': "github.event_name != 'pull_request' || true"}),
        'build skips web tests': lambda j: j['build'].update(steps=[s for s in j['build']['steps'] if 'test_web_build' not in str(s.get('run', ''))]),
        'third job deploys': lambda j: j['build']['steps'].append({'with': {'command': 'pages deploy site --branch=main'}}),
    }
    for label, mutate in mutations.items():
        wf = yaml.safe_load(text)
        mutate(wf['jobs'])
        if not problems(wf):
            fails.append(f'negative control {label!r}: the broken workflow passed')

    for f in fails:
        print('FAIL', f)
    print('deploy workflow:', 'FAILED' if fails else 'ok', f'({len(mutations)} negative controls)')
    sys.exit(1 if fails else 0)


if __name__ == '__main__':
    main()
