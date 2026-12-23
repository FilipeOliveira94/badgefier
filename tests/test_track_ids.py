"""The track-id guard: a track's page is badgefier.com/<id>/, so build.py refuses an id that can't be one or that
belongs to another page, a served file or a redirect.

Usage: python3 tests/test_track_ids.py   (no browser needed; runs before or after build.py)
"""
import json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
import build  # noqa: E402

fails = []


def refused(ids):
    try:
        build.check_track_ids(ids)
    except SystemExit as e:
        return str(e)
    return ''


def check(cond, msg):
    if not cond:
        fails.append(msg)


tracks = [t['id'] for t in json.load(open(os.path.join(ROOT, 'content', 'catalog.json'), encoding='utf-8'))['tracks']]
check(not refused(tracks), f'the catalog is refused: {refused(tracks)}')
# pages, served folders and files, and addresses that redirect (old links must keep working)
for bad in ['docs', 'about', 'reviews', 'lessons', 'data', 'fonts', 'og', 'index', '404', 'sitemap', 'robots', 'p', 'docs-index']:
    err = refused(['dp700', bad])
    check(f"'{bad}'" in err and 'clashes' in err, f'{bad!r} was not refused as a clash: {err!r}')
# every page and file at the top of the built site is on that list, or is a track
dist = os.path.join(ROOT, 'web', 'dist')
for name in os.listdir(dist) if os.path.isdir(dist) else []:
    i = name.split('.')[0]
    check(i in tracks or refused([i]), f'web/dist has /{name}, but a track may be called {i!r}')
# ids that would break an address
for bad in ['DP700', 'a b', '../x', 'x/y', '-x', 'x--y', '']:
    check(repr(bad) in refused([bad]), f'{bad!r} was not refused as malformed')
check('duplicate' in refused(['dp700', 'dp700']), 'duplicate id not refused')
err = refused(['p', 'og'])
check("'p'" in err and "'og'" in err, 'the error should list every bad id')

if fails:
    sys.exit('track ids test failed:\n  ' + '\n  '.join(fails))
print('track ids test passed')
