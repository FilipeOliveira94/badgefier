"""Smoke test for the new site (web/dist): one page per route type at 1280, 390 and 360px; the theme and language
switches, which must hold across page loads (localStorage `bf-theme`, `bf-lang`); the listing filters, which must
persist; every lesson, driven the same way on the current app and on the new page; and the public pages with
JavaScript off.

Fails on JS errors, failed requests, horizontal overflow, fonts that don't load, or a switch that
doesn't apply or doesn't persist.

Usage: python3 build.py && (cd web && npm run build) && python3 tests/web_smoke.py   (needs requirements-dev.txt)
"""
import http.server, json, os, socketserver, sys, threading
from concurrent.futures import ThreadPoolExecutor
from functools import partial
from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIST = os.path.join(ROOT, 'web', 'dist')
SITE = os.path.join(ROOT, 'site')
cat = json.load(open(os.path.join(ROOT, 'site', 'data', 'catalog.json'), encoding='utf-8'))
docs = json.load(open(os.path.join(ROOT, 'site', 'data', 'docs.json'), encoding='utf-8'))
ready = next(t for t in cat['tracks'] if t.get('status') == 'ready')
planned = next(t for t in cat['tracks'] if t.get('status') != 'ready')
r, n = ready['id'], ready['exams'][0]['n']
routes = ['/', '/about/', '/reviews/', '/docs/', f"/docs/{docs[0]['id']}/", '/lessons/', f"/lessons/{cat['lessons'][0]['id']}/",
          f'/{r}/', f'/{r}/docs/', f'/{r}/pack/', f'/{r}/drill/', f'/{r}/weak/', f'/{r}/exam/{n}/', f'/{r}/review/{n}/',
          f'/{r}/exam/s1/', f"/{planned['id']}/", f"/{planned['id']}/docs/", '/404.html']


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


srv = socketserver.ThreadingTCPServer(('127.0.0.1', 0), partial(Quiet, directory=DIST))
threading.Thread(target=srv.serve_forever, daemon=True).start()
base = f'http://127.0.0.1:{srv.server_address[1]}'
old_srv = socketserver.ThreadingTCPServer(('127.0.0.1', 0), partial(Quiet, directory=SITE))  # the current app, until the cutover (#68)
threading.Thread(target=old_srv.serve_forever, daemon=True).start()
old_base = f'http://127.0.0.1:{old_srv.server_address[1]}/index.html'
errors = []


def watch(page, label):
    page.on('pageerror', lambda e: errors.append(f'{label()}: JS error {e}'))
    page.on('console', lambda m: m.type == 'error' and errors.append(f'{label()}: console error {m.text}'))
    page.on('response', lambda res: res.status >= 400 and not res.url.endswith('/404.html')
            and errors.append(f'{label()}: HTTP {res.status} {res.url}'))


def bg_light(page):
    """True when the body background is light (sum of RGB above the midpoint)."""
    rgb = page.evaluate("getComputedStyle(document.body).backgroundColor")
    vals = [int(float(x)) for x in rgb[rgb.index('(') + 1:rgb.index(')')].split(',')[:3]]
    return sum(vals) > 382


def saved(page):
    """Every saved lesson key with its raw string."""
    return page.evaluate("Object.fromEntries(Object.entries(localStorage).filter(([k]) => k.startsWith('bf-lesson-') && k !== 'bf-lessons-platform').sort())")


def lesson_state(page):
    """What the learner sees: control values, panel and explanation text, ticked objectives and their count,
    and the computed layout of every element in the panel and stage (a CSS rule that was not ported shows here)."""
    return page.evaluate('''() => ({
      controls: [...document.querySelectorAll('#lpanel select, #lpanel input')].map(e => e.type === 'checkbox' || e.type === 'radio' ? e.checked : e.value),
      pressed: [...document.querySelectorAll('#lpanel button')].map(b => b.textContent + b.getAttribute('aria-pressed') + b.disabled),
      panel: document.querySelector('#lpanel').textContent, note: document.querySelector('#lnote').innerHTML,
      stage: document.querySelector('#lstage').textContent,
      done: [...document.querySelectorAll('.ch.done')].map(e => e.dataset.ch), ticks: [...document.querySelectorAll('.ch .st')].map(e => e.textContent).join('|'),
      locked: [...document.querySelectorAll('[data-in]')].map(e => e.disabled), why: [...document.querySelectorAll('.fb')].map(e => e.textContent),
      count: document.querySelector('#chcount').textContent,
      look: [...document.querySelectorAll('#lpanel, #lpanel *, #lstage, #lstage *:not(svg *), #lnote, #lnote *')].map(e => { const s = getComputedStyle(e);
        return [e.tagName, e.className, s.display, s.flexWrap, s.columnGap, s.rowGap, s.marginTop, s.marginBottom, s.padding, s.fontSize, s.fontWeight, s.minHeight, s.borderWidth, s.color, s.backgroundColor].join(' ') })})''')


def ready_lesson(page):
    page.wait_for_function("document.querySelector('#lpanel')?.children.length && document.querySelector('#lnote')?.textContent.trim()", timeout=5000)
    page.wait_for_timeout(100)


def drive_lesson(page, l):
    """Selects to their last option, ranges to max, every checkbox and button, then each question: wrong answers
    until "Show answer" works, then the listed one."""
    for sel in page.query_selector_all('#lpanel select'):
        sel.select_option(sel.eval_on_selector_all('option', 'os => os.map(o => o.value)')[-1])
    for rng in page.query_selector_all('#lpanel input[type=range]'):
        rng.evaluate("e => { e.value = e.max; e.dispatchEvent(new Event('input', {bubbles: true})) }")
    for cb in page.query_selector_all('#lpanel input[type=checkbox]'):
        cb.click()
    for b in page.query_selector_all('#lpanel button'):
        if b.is_enabled():
            b.click()
    page.wait_for_timeout(150)
    shown = []
    for c in (c for c in l['challenges'] if not c.get('auto')):
        for _ in range(2):
            page.fill(f'[data-in="{c["id"]}"]', 'zzz')
            page.click(f'[data-chk="{c["id"]}"]')
        page.click(f'[data-show="{c["id"]}"]')
        shown.append(page.inner_text(f'[data-fb="{c["id"]}"]'))
        page.fill(f'[data-in="{c["id"]}"]', c['answer'][0])
        page.press(f'[data-in="{c["id"]}"]', 'Enter')
    return shown


def check_lesson(browser, w, l):
    """The same actions on the current app and on the new page give the same screen and the same saved strings, and
    progress saved by the current app shows up on the new page."""
    lid, got = l['id'], {}
    for name, url in (('old', f'{old_base}#lesson-{lid}'), ('new', f'{base}/lessons/{lid}/')):
        ctx = browser.new_context(viewport={'width': w, 'height': 900})
        page = ctx.new_page()
        watch(page, lambda: f'{w}px lesson {lid} ({name})')
        page.goto(url)
        try:
            ready_lesson(page)
            first = lesson_state(page)
            shown = drive_lesson(page, l)
            got[name] = {'first': first, 'shown': shown, 'after': lesson_state(page), 'saved': saved(page)}
        except Exception as e:
            errors.append(f'{w}px lesson {lid} ({name}): {str(e).splitlines()[0]}')
            ctx.close()
            break
        if page.evaluate('document.documentElement.scrollWidth > window.innerWidth'):
            errors.append(f'{w}px lesson {lid} ({name}): horizontal overflow after interaction')
        if name == 'old':
            page.reload()
            ready_lesson(page)
            got['reloaded'] = lesson_state(page)
        ctx.close()
    if len(got) < 3:
        return
    for part in ('first', 'shown', 'after', 'saved'):
        if got['old'][part] != got['new'][part]:
            a, b = got['old'][part], got['new'][part]
            if part in ('first', 'after'):  # name the field, and for the layout the first element that differs
                k = next(k for k in a if a[k] != b[k])
                part, a, b = f'{part}.{k}', a[k], b[k]
                if k == 'look':
                    a, b = next(((x, y) for x, y in zip(a, b) if x != y), (len(a), len(b)))
            errors.append(f'{w}px lesson {lid}: {part} differs: old {str(a)[:300]} / new {str(b)[:300]}')
    want = {c['id'] for c in l['challenges'] if not c.get('auto')}
    if not want <= set(json.loads(got['new']['saved'].get(f'bf-lesson-{lid}-done', '[]'))):
        errors.append(f'{w}px lesson {lid}: listed answers rejected')
    # carry-over: the current app's localStorage, opened on the new site
    ctx = browser.new_context(viewport={'width': w, 'height': 900})
    page = ctx.new_page()
    watch(page, lambda: f'{w}px lesson {lid} (carried over)')
    page.goto(base + '/about/')
    page.evaluate('kv => Object.entries(kv).forEach(([k, v]) => localStorage.setItem(k, v))', got['old']['saved'])
    page.goto(f'{base}/lessons/{lid}/')
    ready_lesson(page)
    if lesson_state(page) != got['reloaded']:
        errors.append(f"{w}px lesson {lid}: saved progress shows differently: old {str(got['reloaded'])[:300]} / new {str(lesson_state(page))[:300]}")
    page.goto(base + '/lessons/')
    shows = page.locator(f'[data-lesson="{lid}"]').inner_text()
    if shows != got['reloaded']['count']:
        errors.append(f"{w}px /lessons/: {lid} card says {shows!r}, not {got['reloaded']['count']!r}")
    ctx.close()


def lesson_worker(jobs):
    """Runs in its own thread, so it needs its own Playwright and browser."""
    with sync_playwright() as p:
        browser = p.chromium.launch()
        for w, l in jobs:
            try:
                check_lesson(browser, w, l)
            except Exception as e:
                errors.append(f"{w}px lesson {l['id']}: {str(e).splitlines()[0]}")
        browser.close()


WORKERS = 4
lesson_jobs = [(w, l) for l in cat['lessons'] for w in (1280, 390)]
with ThreadPoolExecutor(WORKERS) as pool:
    list(pool.map(lesson_worker, [lesson_jobs[i::WORKERS] for i in range(WORKERS)]))

with sync_playwright() as p:
    browser = p.chromium.launch()
    for w in (1280, 390, 360):
        ctx = browser.new_context(viewport={'width': w, 'height': 900}, color_scheme='dark')
        page = ctx.new_page()
        cur = {'r': ''}
        watch(page, lambda: f"{w}px {cur['r']}")
        for route in routes:
            cur['r'] = route
            page.goto(base + route)
            page.wait_for_load_state('networkidle')
            if page.evaluate('document.documentElement.scrollWidth > window.innerWidth'):
                errors.append(f'{w}px {route}: horizontal overflow')
            if not page.evaluate('document.fonts.ready.then(() => document.fonts.check(\'600 20px "Space Grotesk"\') && document.fonts.check(\'16px Inter\'))'):
                errors.append(f'{w}px {route}: Space Grotesk or Inter did not load')
        ctx.close()

    # theme and language switches, persisted across page loads (system scheme: light, to tell system from dark)
    ctx = browser.new_context(viewport={'width': 390, 'height': 900}, color_scheme='light')
    page = ctx.new_page()
    cur = {'r': 'switches'}
    watch(page, lambda: cur['r'])
    check = lambda ok, msg: ok or errors.append(f'switches: {msg}')
    page.goto(base + '/')
    check(page.evaluate('document.documentElement.dataset.bfTheme') in (None, 'dark'), 'default theme is not dark')
    check(not bg_light(page), 'default background is not dark')
    gear = page.locator('[data-act=settings]')
    gear.click()
    check(gear.get_attribute('aria-expanded') == 'true', 'gear does not open the settings panel')
    page.locator('[data-theme-set=light]').click()
    check(page.evaluate('document.documentElement.dataset.bfTheme') == 'light', 'light does not set data-bf-theme')
    check(page.evaluate("localStorage.getItem('bf-theme')") == '"light"', 'light is not saved as bf-theme')
    check(bg_light(page), 'light theme background is dark')
    check(page.locator('[data-theme-set=light]').get_attribute('aria-pressed') == 'true', 'light button not pressed')
    page.keyboard.press('Escape')
    check(gear.get_attribute('aria-expanded') == 'false', 'Escape does not close the settings panel')

    page.goto(base + f'/{r}/')
    check(page.evaluate('document.documentElement.dataset.bfTheme') == 'light', 'light theme lost on the next page')
    check(bg_light(page), 'light theme background lost on the next page')
    gear.click()
    page.locator('[data-theme-set=system]').click()
    check(page.evaluate('document.documentElement.dataset.bfTheme') == 'system', 'system does not set data-bf-theme')
    check(bg_light(page), 'system theme does not follow a light OS scheme')
    page.locator('[data-lang=pt]').click()
    check(page.evaluate('document.documentElement.lang') == 'pt-BR', 'Português does not set lang=pt-BR')
    check('projeto comunitário' in page.locator('[data-i18n=foot]').inner_text(), 'footer is not in Portuguese')
    check(page.locator('[data-i18n=lessons]').first.inner_text() == 'Lições', 'nav is not in Portuguese')
    check(page.evaluate("localStorage.getItem('bf-lang')") == '"pt"', 'pt is not saved as bf-lang')

    check('Simulados' in page.locator('[data-i18n=mockExams]').first.inner_text(), 'track page headings are not in Portuguese')

    page.goto(base + '/about/')
    check(page.locator('[data-lang-block=pt]').is_visible() and not page.locator('[data-lang-block=en]').is_visible(),
          'About does not show the Portuguese text')
    check(page.evaluate('document.documentElement.lang') == 'pt-BR', 'Portuguese lost on the next page')
    check('projeto comunitário' in page.locator('[data-i18n=foot]').inner_text(), 'Portuguese footer lost on the next page')
    check(page.evaluate('document.documentElement.dataset.bfTheme') == 'system', 'system theme lost on the next page')
    gear.click()
    page.locator('[data-lang=en]').click()
    page.locator('[data-theme-set=dark]').click()
    check('Not affiliated' in page.locator('[data-i18n=foot]').inner_text(), 'footer does not switch back to English')
    check(not bg_light(page), 'dark theme background is light under a light OS scheme')
    ctx.close()

    # filters (home vendor, lessons platform) apply and persist across reloads; docs search finds sections
    ctx = browser.new_context(viewport={'width': 1280, 'height': 900})
    page = ctx.new_page()
    cur = {'r': 'filters'}
    watch(page, lambda: cur['r'])
    check = lambda ok, msg: ok or errors.append(f'filters: {msg}')
    vend = cat['vendors'][0]['id']
    page.goto(base + '/')
    check(page.locator('[data-filters=home]').is_visible(), 'home filter toolbar not shown with JavaScript on')
    page.locator(f'[data-vf="{vend}"]').click()
    shown = lambda: page.evaluate("[...document.querySelectorAll('.vend')].filter(v => v.style.display !== 'none').map(v => v.dataset.v)")
    check(shown() == [vend], f'vendor filter shows {shown()}')
    page.reload()
    check(shown() == [vend] and page.locator(f'[data-vf="{vend}"]').get_attribute('aria-pressed') == 'true', 'vendor filter not kept after reload')
    page.locator('#hs').fill(ready['code'].lower())
    check(page.locator(f'.tcard[data-t="{r}"]').is_visible(), 'search by code hides the matching card')
    lp = cat['lessons'][0]['platform']
    page.goto(base + '/lessons/')
    page.locator(f'[data-lf="{lp}"]').click()
    page.reload()
    vis = page.evaluate("[...document.querySelectorAll('#lres .lcard')].filter(c => !c.hidden).map(c => c.dataset.p)")
    check(vis and set(vis) == {lp}, f'lessons platform filter not kept after reload: {set(vis)}')
    sec = docs[0]['sections'][0]
    page.goto(base + '/docs/')
    page.locator('#ds').fill(sec['title'])
    page.locator(f'#dhits a[href="/docs/{docs[0]["id"]}/#{sec["id"]}"]').wait_for(timeout=5000)
    ctx.close()

    # lesson page: strings switch language live, storage blocked still runs, a missing script is reported on the page
    l = cat['lessons'][0]
    q = next(c['id'] for c in l['challenges'] if not c.get('auto'))
    ctx = browser.new_context(viewport={'width': 390, 'height': 900})
    page = ctx.new_page()
    watch(page, lambda: 'lesson language')
    page.goto(f"{base}/lessons/{l['id']}/")
    ready_lesson(page)
    page.fill(f'[data-in="{q}"]', 'zzz')
    page.click(f'[data-chk="{q}"]')
    page.click('[data-act=settings]')
    page.click('[data-lang=pt]')
    if 'Ainda não' not in page.inner_text(f'[data-fb="{q}"]') or 'objetivos' not in page.inner_text('#chcount'):
        errors.append('lesson language: feedback or count not in Portuguese after the switch')
    ctx.close()
    ctx = browser.new_context(viewport={'width': 390, 'height': 900})
    ctx.add_init_script("Object.defineProperty(window, 'localStorage', {get() { throw new DOMException('blocked', 'SecurityError') }})")
    page = ctx.new_page()
    watch(page, lambda: 'lesson with storage blocked')
    page.goto(f"{base}/lessons/{l['id']}/")
    ready_lesson(page)
    ctx.close()
    ctx = browser.new_context(viewport={'width': 390, 'height': 900})
    page = ctx.new_page()
    page.route(f"**/lessons/{l['id']}.js", lambda route: route.abort())
    page.goto(f"{base}/lessons/{l['id']}/")
    try:
        page.get_by_text("Couldn't load this page").wait_for(timeout=5000)
    except Exception:
        errors.append('lesson with its script missing: no message on the page')
    ctx.close()

    # JavaScript off: content is in the HTML, filter toolbars stay hidden, nothing overflows at 360px
    ctx = browser.new_context(viewport={'width': 360, 'height': 900}, java_script_enabled=False)
    page = ctx.new_page()
    for route, needle in (('/', ready['code']), (f'/{r}/', ready['exams'][0]['title']), (f"/docs/{docs[0]['id']}/", sec['title']),
                          ('/docs/', docs[0]['title']), ('/lessons/', cat['lessons'][0]['title']), ('/about/', 'About Badgefier'),
                          (f"/lessons/{cat['lessons'][0]['id']}/", cat['lessons'][0]['challenges'][0]['text'])):
        page.goto(base + route)
        if not page.get_by_text(needle, exact=False).first.is_visible():
            errors.append(f'no-JS {route}: {needle!r} not visible')
        if any(x.is_visible() for x in page.locator('.lab, .ans, .objnote, .how').all()):
            errors.append(f'no-JS {route}: simulation, answer boxes or their instructions visible')
        if page.locator('[data-filters]').count() and page.locator('[data-filters]').first.is_visible():
            errors.append(f'no-JS {route}: filter toolbar visible without JavaScript')
        if page.evaluate('document.documentElement.scrollWidth > window.innerWidth'):
            errors.append(f'no-JS 360px {route}: horizontal overflow')
    ctx.close()
    browser.close()

srv.shutdown()
old_srv.shutdown()
for e in errors:
    print('FAIL', e)
print(f'web smoke: {len(routes)} routes x 3 widths + switches, filters, {len(cat["lessons"])} lessons x 2 widths, no-JS,', 'FAILED' if errors else 'ok')
sys.exit(1 if errors else 0)
