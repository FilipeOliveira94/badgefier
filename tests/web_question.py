"""The new site's question component and share dialog in a browser, on a test-only page (web/test/harness/): every
question kind answered with mouse, touch and keyboard at 1280 and 390px, keyboard focus kept, locked and revealed
questions take no input, case tabs, and the share card copied, downloaded and posted.

Usage: (cd web && npm ci) && python3 build.py && (cd web && npm run sync) && python3 tests/web_question.py   (needs requirements-dev.txt)
"""
import json, os, shutil, subprocess, sys, tempfile
from playwright.sync_api import sync_playwright
from pages_server import serve

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WEB = os.path.join(ROOT, 'web')
out = tempfile.mkdtemp()
subprocess.run(['node_modules/.bin/vite', 'build', 'test/harness', '--outDir', out, '--emptyOutDir', '--logLevel', 'error'], cwd=WEB, check=True)
srv, base = serve(out)
errors = []

# what each kind must save, step by step: (action, target, expected answer)
WANT = {
    's': [('opt', 'C', 'C'), ('opt', 'B', 'B')],
    'm2': [('opt', 'A', 'A'), ('opt', 'C', 'AC'), ('opt', 'E', 'CE'), ('opt', 'C', 'E')],
    'm3': [('opt', 'F', 'F'), ('opt', 'A', 'AF'), ('opt', 'D', 'ADF')],
    'yn': [('yn', (1, 'N'), '-N-'), ('yn', (0, 'Y'), 'YN-'), ('yn', (2, 'Y'), 'YNY'), ('yn', (1, 'Y'), 'YYY')],
    'order': [('keep', None, 'ABCD'), ('mv', (0, 1), 'BACD'), ('mv', (1, 1), 'BCAD'), ('mv', (3, -1), 'BCDA')],
    'dd': [('dd', (0, 'B'), 'B--'), ('dd', (2, 'A'), 'B-A'), ('dd', (1, 'C'), 'BCA'), ('dd', (0, ''), '-CA')],
}


def sel(act, x):
    return {'opt': lambda: f'[data-o="{x}"]', 'yn': lambda: f'[data-yn="{x[0]}"][data-v="{x[1]}"]', 'keep': lambda: '[data-act=keeporder]',
            'mv': lambda: f'[data-mv="{x[0]}"][data-d="{x[1]}"]', 'dd': lambda: f'select[data-dd="{x[0]}"]'}[act]()


def tab_to(page, s):
    """Moves focus with Tab only, from the button before the question, until it is on `s`."""
    page.focus('#before')
    for _ in range(40):
        page.keyboard.press('Tab')
        if page.evaluate('s => document.activeElement.matches(s)', s):
            return True
    return False


def run(browser, how, w):
    ctx = browser.new_context(viewport={'width': w, 'height': 800}, has_touch=how == 'touch')
    page = ctx.new_page()
    where = f'{how} {w}px'
    page.on('pageerror', lambda e: errors.append(f'{where}: JS error {e}'))
    check = lambda ok, msg: ok or errors.append(f'{where}: {msg}')
    page.goto(base + '/')
    page.wait_for_function('window.H')
    for kind, steps in WANT.items():
        page.evaluate('k => H.mount(k)', kind)
        check(page.evaluate('document.documentElement.scrollWidth <= innerWidth'), f'{kind}: horizontal overflow')
        for act, x, want in steps:
            s = sel(act, x)
            if how == 'keyboard':
                if not tab_to(page, s):
                    check(False, f'{kind}: Tab does not reach {s}')
                    continue
                if act == 'dd':
                    # a closed select takes the arrow keys and typed letters
                    page.keyboard.press('Home')
                    for _ in range(' ABC'.index(x[1] or ' ')):
                        page.keyboard.press('ArrowDown')
                else:
                    page.keyboard.press('Space' if act == 'opt' else 'Enter')
            elif act == 'dd':
                page.select_option(s, x[1])  # the browser's own picker, opened by a click or a tap
            elif how == 'touch':
                page.tap(s)
            else:
                page.click(s)
            got = page.evaluate('H.answers.at(-1)')
            check(got == want, f'{kind}: {act} {x} saved {got!r}, want {want!r}')
            check(kind == 'dd' or page.evaluate('H.fresh()'), f'{kind}: the page differs from a fresh render after {act} {x}')
            if how == 'keyboard':
                f = page.evaluate('({in: !!document.activeElement.closest("#q"), mv: document.activeElement.dataset.mv, d: document.activeElement.dataset.d})')
                check(f['in'], f'{kind}: focus left the question after {act} {x}')
                if act == 'mv':
                    check(f['mv'] == str(x[0] + x[1]), f'order: focus is on item {f["mv"]}, not on the one that moved')
    # 44px targets for the answer controls
    for kind in WANT:
        page.evaluate('k => H.mount(k)', kind)
        small = page.evaluate('''[...document.querySelectorAll('.qans button, select.dd')].map(b => b.getBoundingClientRect()).filter(r => r.height < 43.5 || r.width < 43.5).length''')
        check(not small, f'{kind}: {small} answer controls under 44px')
    if how == 'mouse':
        page.evaluate('H.mount("order")')
        page.drag_and_drop('[data-oi="0"]', '[data-oi="2"]')
        check(page.evaluate('H.answers.at(-1)') == 'BCAD', f'order: dragging saved {page.evaluate("H.answers")}')
    ctx.close()


def states(browser):
    """Case tabs, lock, reveal, language."""
    page = browser.new_page()
    page.on('pageerror', lambda e: errors.append(f'states: JS error {e}'))
    check = lambda ok, msg: ok or errors.append(f'states: {msg}')
    page.goto(base + '/')
    page.wait_for_function('window.H')
    page.evaluate('H.mount("s")')
    check(page.locator('.stem img, details.case .body b:text("raw")').count() == 0, 'HTML in question text was not escaped')
    page.click('[data-tab="1"]')
    check('Line' in page.inner_text('details.case .body') and page.get_attribute('[data-tab="1"]', 'aria-selected') == 'true', 'case tab 2 did not open')
    page.click('[data-o=B]')
    check(page.get_attribute('[data-tab="1"]', 'aria-selected') == 'true', 'answering reset the case tab')
    page.click('details.case summary')
    page.wait_for_function('H.toggles.at(-1) === false')
    page.evaluate('H.qv.lock(true)')
    n = page.evaluate('H.answers.length')
    page.click('[data-o=C]', force=True)
    page.evaluate('document.querySelector("[data-o=C]").click()')
    check(page.evaluate('H.answers.length') == n, 'a locked question took an answer')
    check(not tab_to(page, '#q *') , 'Tab reaches a locked question')
    page.evaluate('H.qv.lock(false)')
    page.click('[data-o=C]')
    check(page.evaluate('H.answers.at(-1)') == 'C', 'an unlocked question takes no answer')
    for kind in WANT:
        page.evaluate('k => H.mount(k, {reveal: true})', kind)
        check(page.locator('.why').count() == 1 and page.locator('#q [data-o], #q [data-yn], #q [data-mv], #q select').count() == 0, f'{kind}: revealed question still has controls')
    page.evaluate('H.qv.set({}, {lang: "pt"})')
    check('Reportar esta questão' in page.inner_text('.why'), 'the language did not change')
    page.close()


def app(browser):
    """openApp(): saved data from the first version of the app is migrated once, before a view can read it."""
    page = browser.new_page()
    page.on('pageerror', lambda e: errors.append(f'app: JS error {e}'))
    check = lambda ok, msg: ok or errors.append(f'app: {msg}')
    hits = []

    def data(route):
        path = route.request.url.split('/data/')[1]
        hits.append(path)
        route.fulfill(path=os.path.join(ROOT, 'site', 'data', *path.split('/')), content_type='application/json')
    page.route('**/data/**', data)
    old = json.load(open(os.path.join(ROOT, 'tests', 'fixtures', 'schema1-dp700.json'), encoding='utf-8'))
    old = old.get('keys', old)
    page.goto(base + '/')
    page.wait_for_function('window.H')
    page.evaluate('o => { for (const [k, v] of Object.entries(o)) localStorage.setItem(k, typeof v === "string" ? v : JSON.stringify(v)); localStorage.setItem("bf-lang", "\\"pt\\""); }', old)
    got = page.evaluate('H.app()')
    n = len(json.load(open(os.path.join(ROOT, 'site', 'data', 'dp700', 'exam1.json'), encoding='utf-8'))['qs'])
    check(got == {'same': True, 'theme': 'fabric', 'qs': n, 'keys': n, 'sim': 'Simulação 2', 'exam': 'Simulado 3', 'planned': True, 'study': 0}, f'openApp gave {got}')
    check(page.evaluate('localStorage.getItem("bf-schema")') == '3', 'saved data was not migrated')
    check(all(k.startswith('e') for k in json.loads(page.evaluate('localStorage.getItem("dp700-e2")'))['ans']), 'answers are not keyed by question id')
    check(hits.count('catalog.json') == 1, f'catalog.json was fetched {hits.count("catalog.json")} times')
    page.close()


def share(browser):
    ctx = browser.new_context(accept_downloads=True)
    ctx.grant_permissions(['clipboard-read', 'clipboard-write'], origin=base)
    ctx.route('https://www.linkedin.com/**', lambda r: r.fulfill(status=200, body='ok'))
    page = ctx.new_page()
    page.on('pageerror', lambda e: errors.append(f'share: JS error {e}'))
    check = lambda ok, msg: ok or errors.append(f'share: {msg}')
    page.goto(base + '/')
    page.wait_for_function('window.H')
    page.focus('#after')
    page.evaluate('H.share()')
    check(page.evaluate('(async () => { const i = document.querySelector("#dlgIn img"); await i.decode(); return i.naturalWidth + "x" + i.naturalHeight; })()') == '1200x630', 'the card image is not 1200x630')
    page.click('[data-share=copy]')
    page.wait_for_function('document.querySelector("[data-share-msg]").textContent === "Image copied."')
    check(page.evaluate('navigator.clipboard.read().then(x => x[0].types.join())') == 'image/png', 'the clipboard has no PNG')
    with page.expect_download() as d:
        page.click('a[download]')
    check(d.value.suggested_filename == 'badgefier-dp700.png', f'downloaded {d.value.suggested_filename}')
    check(open(d.value.path(), 'rb').read(8) == b'\x89PNG\r\n\x1a\n', 'the download is not a PNG')
    with page.expect_popup() as pop:
        page.click('[data-share=linkedin]')
    check('linkedin.com/feed/?shareActive=true&text=I%20scored%2082%25' in pop.value.url, f'LinkedIn opened {pop.value.url}')
    page.bring_to_front()
    for _ in range(9):
        page.keyboard.press('Tab')
        if not page.evaluate('!!document.activeElement.closest("#dlg")'):
            check(False, 'Tab leaves the dialog')
            break
    page.keyboard.press('Escape')
    check(not page.is_visible('#dlg') and page.evaluate('document.activeElement.id') == 'after', 'Escape does not close the dialog and give focus back')
    # a browser that refuses the clipboard: copy says so, LinkedIn falls back to a download
    page.evaluate('() => { navigator.clipboard.write = () => Promise.reject(new Error("denied")); }')
    page.evaluate('H.share()')
    page.click('[data-share=copy]')
    page.wait_for_function('document.querySelector("[data-share-msg]").textContent.startsWith("Copy blocked")')
    with page.expect_download() as d, page.expect_popup():
        page.click('[data-share=linkedin]')
    check(d.value.suggested_filename == 'badgefier-result.png', 'LinkedIn without a clipboard did not download the card')
    ctx.close()


with sync_playwright() as p:
    b = p.chromium.launch()
    for how in ('mouse', 'touch', 'keyboard'):
        for w in (1280, 390):
            run(b, how, w)
    states(b)
    app(b)
    share(b)
    b.close()
srv.shutdown()
shutil.rmtree(out, ignore_errors=True)
for e in errors:
    print('FAIL', e)
print('web question: 6 kinds x mouse, touch, keyboard x 2 widths, states, saved data, share,', 'FAILED' if errors else 'ok')
sys.exit(1 if errors else 0)
