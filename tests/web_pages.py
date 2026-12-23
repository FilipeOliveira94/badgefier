"""Every page of the built site at 1280 and 390px: it answers 200, runs without JavaScript errors or failed requests
and never scrolls sideways. tests/web_smoke.py goes deeper on one page per route type.

Usage: python3 build.py && (cd web && npm run build) && python3 tests/web_pages.py [part of a path...]
"""
import os, sys
from concurrent.futures import ThreadPoolExecutor
from playwright.sync_api import sync_playwright
from pages_server import serve

DIST = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'web', 'dist')
WORKERS = 6
srv, base = serve(DIST)
paths = sorted('/' + os.path.relpath(d, DIST).replace(os.sep, '/').strip('.') + '/' for d, _, fs in os.walk(DIST) if 'index.html' in fs)
paths = [p.replace('//', '/') for p in paths]
# addresses a _redirects rule serves from the page of the same track
paths += [p.replace('/sim/', '/s1/') for p in paths if p.endswith('/sim/')] + [p + '1/' for p in paths if p.endswith('/attempt/')]
if sys.argv[1:]:
    paths = [p for p in paths if any(a in p for a in sys.argv[1:])]
errors = []


def work(mine):
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page, cur = browser.new_page(), ['']
        page.on('pageerror', lambda e: errors.append(f'{cur[0]}: JS error {e}'))
        page.on('console', lambda m: m.type == 'error' and errors.append(f'{cur[0]}: console error {m.text}'))
        page.on('response', lambda r: r.status >= 400 and errors.append(f'{cur[0]}: HTTP {r.status} {r.url}'))
        for path in mine:
            cur[0] = path
            try:
                for w in (1280, 390):
                    page.set_viewport_size({'width': w, 'height': 900})
                    if w == 1280:
                        page.goto(base + path, wait_until='networkidle')  # a review of nothing moves on to its exam
                    if page.evaluate('document.documentElement.scrollWidth > window.innerWidth'):
                        errors.append(f'{w}px {path}: horizontal overflow')
            except Exception as e:
                errors.append(f'{path}: {str(e).splitlines()[0]}')
        browser.close()


with ThreadPoolExecutor(WORKERS) as pool:
    list(pool.map(work, [paths[i::WORKERS] for i in range(WORKERS)]))
srv.shutdown()
for e in errors[:60]:
    print('FAIL', e)
print(f'web pages: {len(paths)} pages x 2 widths,', f'{len(errors)} FAILED' if errors else 'ok')
sys.exit(1 if errors else 0)
