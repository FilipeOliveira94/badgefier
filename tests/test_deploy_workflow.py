"""Deploy guard for .github/workflows/deploy.yml: only the tested site, built from `main`, reaches production.

badgefier.com serves the Cloudflare Pages deployment of the `main` branch. One job, `deploy`, uploads there, and it
uploads `web/dist`, the artifact that `build` made and `build` and `audit` tested. It deploys as `main` only for the
`main` branch itself; pull requests go to `pr-<N>`, and any other run (a manual one on a feature branch) not at all.

The checks also run against broken copies of the workflow (negative controls), so a check that stops
catching its case fails this test too.

Usage: python3 tests/test_deploy_workflow.py   (needs PyYAML; no build, no browser)
"""
import os, re, sys
import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WORKFLOW = os.path.join(ROOT, '.github', 'workflows', 'deploy.yml')

BRANCH = "${{ github.event_name == 'pull_request' && format('pr-{0}', github.event.pull_request.number) || github.ref == 'refs/heads/main' && 'main' || 'not-main' }}"
DEPLOY_IF = ("github.ref == 'refs/heads/main' || (github.event_name == 'pull_request' && "
             "github.event.pull_request.head.repo.full_name == github.repository && needs.changes.outputs.docs_only != 'true')")
# what has to pass on a build before it is deployed
TESTS = {
    'build': ('build.py --check', 'npm ci', 'npm run check', 'npm test', 'npm run build', 'tests/test_deploy_workflow.py', 'tests/test_web_build.py', 'tests/test_track_ids.py',
              'tests/web_smoke.py', 'tests/web_question.py', 'tests/web_room.py', 'tests/web_review.py', 'tests/web_progress.py'),
    'audit': ('tests/test_old_urls.py --engines chromium,webkit', 'tests/web_saved_data.py', 'tests/web_pages.py', 'npm run lighthouse'),
    'verify': ('tests/test_old_urls.py --wait --base',),
}


def needs(job):
    n = job.get('needs', [])
    return [n] if isinstance(n, str) else list(n)


def artifacts(job, kind):
    return [(s['with'].get('name'), s['with'].get('path')) for s in job.get('steps', [])
            if str(s.get('uses', '')).startswith(f'actions/{kind}-artifact')]


def problems(wf):
    """Every broken deploy rule in the parsed workflow; empty when the workflow is safe."""
    bad = []
    jobs = wf['jobs']
    for name in ('changes', 'build', 'audit', 'deploy', 'verify', 'ci'):
        if name not in jobs:
            return [f'job {name!r} is missing']
    deploy, ci = jobs['deploy'], jobs['ci']

    # 1. One command uploads to Cloudflare: web/dist, as `main` only from main.
    for name, job in jobs.items():
        for step in job.get('steps', []):
            text = yaml.safe_dump(step, width=10**6)
            if name != 'deploy' and re.search(r'wrangler|pages deploy|CLOUDFLARE_API_TOKEN', text):
                bad.append(f'job {name!r} can deploy to Cloudflare: {text[:120]!r}')
    cmds = [' '.join(s['with']['command'].split()) for s in deploy['steps'] if 'command' in (s.get('with') or {})]
    want = f'pages deploy web/dist --project-name=${{{{ env.PROJECT }}}} --branch={BRANCH} --commit-hash=${{{{ github.event.pull_request.head.sha || github.sha }}}}'
    if cmds != [want]:
        bad.append(f'deploy must run exactly {want!r}, runs {cmds}')
    if any('wrangler' in str(s.get('run', '')) for s in deploy['steps']):
        bad.append('deploy runs wrangler outside its one command')
    if ' '.join(str(deploy.get('if', '')).split()) != DEPLOY_IF:
        bad.append(f"deploy must run if {DEPLOY_IF}, has {deploy.get('if')!r}")

    # 2. What is deployed is what was built and tested in this run.
    if artifacts(jobs['build'], 'upload') != [('web', 'web/dist')]:
        bad.append(f"build must upload web/dist as web, uploads {artifacts(jobs['build'], 'upload')}")
    for name, job in jobs.items():
        if name != 'build' and artifacts(job, 'upload'):
            bad.append(f'job {name!r} uploads an artifact, which could replace the tested one')
        if name in ('audit', 'deploy', 'verify') and artifacts(job, 'download') != [('web', 'web/dist')]:
            bad.append(f"{name} must download the web artifact, downloads {artifacts(job, 'download')}")
    for name, job, on in (('audit', jobs['audit'], {'build'}), ('deploy', deploy, {'changes', 'build', 'audit'}),
                          ('verify', jobs['verify'], {'deploy'}), ('ci', ci, {'changes', 'build', 'audit', 'deploy', 'verify'})):
        if not on <= set(needs(job)):
            bad.append(f'{name} must need {sorted(on)}, needs {needs(job)}')
    for name, cmds in TESTS.items():
        steps = [s for s in jobs[name].get('steps', []) if 'run' in s]
        for cmd in cmds:
            if not any(cmd in s['run'] and not s.get('if') and not s.get('continue-on-error') for s in steps):
                bad.append(f'{name} does not run {cmd!r}')
        if jobs[name].get('continue-on-error') or (name != 'build' and jobs[name].get('if')):
            bad.append(f'{name} can fail or be skipped without stopping the run')

    # 3. The required check reports every job, also when one failed.
    if ci.get('if') != 'always()':
        bad.append('ci must run always()')
    return bad


def main():
    text = open(WORKFLOW, encoding='utf-8').read()
    fails = [f'workflow: {p}' for p in problems(yaml.safe_load(text))]

    def command(j, old, new):
        s = next(s for s in j['deploy']['steps'] if 'command' in (s.get('with') or {}))
        assert old in s['with']['command'], old
        s['with']['command'] = s['with']['command'].replace(old, new)

    def drop(job, cmd):
        return lambda j: j[job].update(steps=[s for s in j[job]['steps'] if cmd not in str(s.get('run', ''))])

    # negative controls: each broken copy must be caught
    mutations = {
        'pull requests deploy as main': lambda j: command(j, "format('pr-{0}', github.event.pull_request.number)", "'main'"),
        'pull requests deploy as their branch': lambda j: command(j, "format('pr-{0}', github.event.pull_request.number)", 'github.head_ref'),
        'manual runs deploy as main': lambda j: command(j, "|| github.ref == 'refs/heads/main' && 'main' || 'not-main'", "|| 'main'"),
        'an untested folder is deployed': lambda j: command(j, 'pages deploy web/dist', 'pages deploy site'),
        'manual runs deploy': lambda j: j['deploy'].update({'if': j['deploy']['if'].replace("github.ref == 'refs/heads/main'", "github.event_name != 'pull_request'")}),
        'forks deploy': lambda j: j['deploy'].update({'if': "github.ref == 'refs/heads/main' || github.event_name == 'pull_request'"}),
        'deploy without build': lambda j: j['deploy'].update(needs=['changes', 'audit']),
        'deploy without audit': lambda j: j['deploy'].update(needs=['changes', 'build']),
        'another job deploys': lambda j: j['build']['steps'].append({'uses': 'cloudflare/wrangler-action@v4', 'with': {'command': 'pages deploy site --branch=main'}}),
        'another job deploys by hand': lambda j: j['verify']['steps'].append({'run': 'npx wrangler pages deploy web/dist --branch main'}),
        'a second command deploys': lambda j: j['deploy']['steps'].append({'run': 'npx wrangler pages deploy site --branch main'}),
        'audit replaces the build': lambda j: j['audit']['steps'].append({'uses': 'actions/upload-artifact@v4', 'with': {'name': 'web', 'path': 'web/dist'}}),
        'deploy takes another artifact': lambda j: j['deploy']['steps'][0]['with'].update(name='site'),
        'no build test': drop('build', 'test_web_build'),
        'no saved data test': drop('audit', 'web_saved_data'),
        'no old address test': drop('audit', 'test_old_urls'),
        'no Lighthouse': drop('audit', 'lighthouse'),
        'a failed test is ignored': lambda j: next(s for s in j['audit']['steps'] if 'web_pages' in str(s.get('run'))).update({'continue-on-error': True}),
        'the deploy is not checked': drop('verify', 'test_old_urls'),
        'ci ignores verify': lambda j: j['ci'].update(needs=['changes', 'build', 'audit', 'deploy']),
        'ci skipped on failure': lambda j: j['ci'].pop('if'),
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
