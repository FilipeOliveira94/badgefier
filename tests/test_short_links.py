"""Short links (badgefier.com/<track>): the generated block in site/_redirects and the track-id guard.

Usage: python3 tests/test_short_links.py   (no browser needed; runs before or after build.py)
"""
import os, sys, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
import build  # noqa: E402

SITE_NAMES = ['_headers', '_redirects', 'fonts', 'index.html', 'og', 'og.png']
HAND = '# Cloudflare Pages redirects\n/docs-index   /p/index.html   301\n'
fails = []


def check(cond, msg):
    if not cond:
        fails.append(msg)


def refused(ids, text=HAND):
    try:
        build.short_links_file(text, ids, SITE_NAMES)
    except ValueError as e:
        return str(e)
    return ''


# valid ids: two lines each, pointing at the extension-less page (Cloudflare 308s /p/<id>.html to /p/<id>)
out = build.short_links_file(HAND, ['dp700', 'clf-c02'], SITE_NAMES)
for i in ('dp700', 'clf-c02'):
    check(f'/{i}   /p/{i}   301' in out.splitlines(), f'missing short link for {i}')
    check(f'/{i}/   /p/{i}   301' in out.splitlines(), f'missing trailing-slash short link for {i}')
check(out.startswith(HAND), 'hand-written rules must stay first and unchanged')
check(out.count(build.SL_BEGIN) == 1 and out.count(build.SL_END) == 1, 'exactly one generated block')

# rebuilding is stable and replaces the old block instead of stacking a new one
check(build.short_links_file(out, ['dp700', 'clf-c02'], SITE_NAMES) == out, 'rebuild changed an up-to-date file')
again = build.short_links_file(out, ['dp700'], SITE_NAMES)
check('clf-c02' not in again and again.count(build.SL_BEGIN) == 1, 'old block not replaced')
# a track's own generated line is not a clash on the next build
check(not refused(['dp700'], out), 'a generated short link was read as a hand-written clash')

# clashes with site paths, generated outputs and hand-written redirect sources
for bad in ['p', 'og', 'fonts', 'data', 'lessons', 'index', 'sitemap', 'robots', 'docs-index', 'docs', 'about', 'reviews']:
    err = refused(['dp700', bad])
    check(f"'{bad}'" in err and 'clashes' in err, f'{bad!r} was not refused as a clash: {err!r}')
# ids that would break or escape a _redirects line
for bad in ['DP700', 'a b', '../x', 'x/y', '-x', 'x--y', '']:
    err = refused([bad])
    check(repr(bad) in err, f'{bad!r} was not refused as malformed: {err!r}')
check('duplicate' in refused(['dp700', 'dp700']), 'duplicate id not refused')
# every bad id is named in one error, not only the first
err = refused(['p', 'og'])
check("'p'" in err and "'og'" in err, 'error should list every bad id')

# --check refuses a stale file and leaves it alone; a normal build rewrites it
with tempfile.TemporaryDirectory() as d:
    for n in SITE_NAMES:
        if n in ('fonts', 'og'):
            os.mkdir(os.path.join(d, n))
        else:
            open(os.path.join(d, n), 'w').close()
    path = os.path.join(d, '_redirects')
    open(path, 'w').write(HAND)
    try:
        build.sync_short_links(path, ['dp700'], check=True)
        check(False, '--check accepted a stale _redirects')
    except SystemExit as e:
        check('stale' in str(e), f'unexpected --check message: {e}')
    check(open(path).read() == HAND, '--check must not write')
    build.sync_short_links(path, ['dp700'], check=False)
    check('/dp700   /p/dp700   301' in open(path).read(), 'build did not write the block')
    build.sync_short_links(path, ['dp700'], check=True)  # up to date: passes

# the committed file matches the catalog
cat = build.json.load(open(os.path.join(ROOT, 'content', 'catalog.json'), encoding='utf-8'))
cur = open(os.path.join(ROOT, 'site', '_redirects'), encoding='utf-8').read()
want = build.short_links_file(cur, [t['id'] for t in cat['tracks']], os.listdir(os.path.join(ROOT, 'site')))
check(cur == want, 'site/_redirects is stale: run python3 build.py and commit it')

if fails:
    sys.exit('short links test failed:\n  ' + '\n  '.join(fails))
print('short links test passed')
