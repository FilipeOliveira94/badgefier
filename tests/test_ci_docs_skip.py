"""Docs-only skip in .github/workflows/deploy.yml: which pull requests skip the build and the preview deploy.

Runs the `changes` job's script (step `id: diff`) in bash with a stand-in `git` that returns a fixed file list,
and checks the `docs_only` output it writes. Content Markdown (content/docs/**, tips.md) must never count as docs.

Usage: python3 tests/test_ci_docs_skip.py   (needs bash; no browser, no build)
"""
import os, re, subprocess, sys, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WORKFLOW = os.path.join(ROOT, '.github', 'workflows', 'deploy.yml')
fails = []


def diff_script():
    """The `run: |` block of the step with `id: diff`, dedented."""
    lines = open(WORKFLOW, encoding='utf-8').read().splitlines()
    start = next(i for i, l in enumerate(lines) if re.match(r'\s*- id: diff\s*$', l))
    run = next(i for i in range(start + 1, len(lines)) if re.match(r'\s*run: \|\s*$', lines[i]))
    body = []
    for l in lines[run + 1:]:
        if l.strip() and not l.startswith(' ' * 10):
            break
        body.append(l[10:])
    return '\n'.join(body) + '\n'


SCRIPT = diff_script()


def docs_only(files, git_fails=False):
    """Run the script with `git diff` printing `files` (one per line); return the docs_only output."""
    with tempfile.TemporaryDirectory() as d:
        listing = os.path.join(d, 'files.txt')
        with open(listing, 'w', encoding='utf-8') as f:
            f.write(''.join(x + '\n' for x in files))
        git = os.path.join(d, 'git')
        with open(git, 'w', encoding='utf-8') as f:
            f.write('#!/bin/sh\nexit 1\n' if git_fails else f'#!/bin/sh\ncat "{listing}"\n')
        os.chmod(git, 0o755)
        out = os.path.join(d, 'out')
        env = dict(os.environ, PATH=d + os.pathsep + os.environ['PATH'], GITHUB_OUTPUT=out)
        subprocess.run(['bash', '--noprofile', '--norc', '-eo', 'pipefail', '-c', SCRIPT], env=env, check=True, capture_output=True)
        vals = re.findall(r'^docs_only=(\w+)$', open(out, encoding='utf-8').read(), re.M)
        return vals[-1] if vals else None


DOCS = [
    ['README.md'],
    ['AGENTS.md', 'CLAUDE.md'],
    ['CONTRIBUTING.md', 'CODE_OF_CONDUCT.md', 'LICENSE', 'LICENSE-CONTENT.md'],
    ['docs/LESSONS.md', 'docs/audits/dp700.md', 'docs/audits/dp700.scores.jsonl'],
    ['.claude/agents/reviewer.md', 'README.md'],
]
RUN_ALL = [
    ['content/docs/microsoft-fabric/fabric-security.md'],
    ['content/tracks/dp700/tips.md'],
    ['README.md', 'content/docs/general/scd.md'],
    ['content/tracks/dp700/exams/e1.py'],
    ['sub/README.md'],
    ['docs'],
    ['README.md.bak'],
    ['.github/workflows/deploy.yml'],
    ['.github/pull_request_template.md'],
    ['web/src/pages/index.astro', 'README.md'],
    ['"docs/odd\\tname.md"'],
    [],
]

for files in DOCS:
    got = docs_only(files)
    if got != 'true':
        fails.append(f'{files}: docs_only={got}, expected true')
for files in RUN_ALL:
    got = docs_only(files)
    if got != 'false':
        fails.append(f'{files}: docs_only={got}, expected false')
got = docs_only(['README.md'], git_fails=True)
if got != 'false':
    fails.append(f'git diff fails: docs_only={got}, expected false')

if fails:
    print('FAIL\n  ' + '\n  '.join(fails))
    sys.exit(1)
print(f'ok: {len(DOCS) + len(RUN_ALL) + 1} file lists classified')
