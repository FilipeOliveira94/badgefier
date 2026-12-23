"""Render the link-preview images (1200x630) into site/og/.

    python3 tools/og_images.py            # after python3 build.py (reads site/data/catalog.json)

Writes:
  site/og.png                  home page, and any page without its own image
  site/og/vendor-<id>.jpg      one per vendor, used by that vendor's track pages
  site/og/docs.jpg             every doc and lesson page

Colours come from the BR map in web/src/lib/brands.ts, so the images match the site.
Brand colours only: no vendor logos. Needs requirements-dev.txt (Playwright).
Re-run and commit the images when a vendor, its ready tracks or a theme changes.
"""
import html, json, os, re, sys
from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, 'site')
FONTS = 'file://' + os.path.join(SITE, 'fonts')
esc = html.escape


def brand_colours():
    src = open(os.path.join(ROOT, 'web', 'src', 'lib', 'brands.ts'), encoding='utf-8').read()
    BR = {k: re.findall(r'#[0-9a-f]{6}', v) for k, v in re.findall(r"(\w+): \[((?:'#[0-9a-f]{6}'(?:, )?){5})\]", src)}
    if 'hub' not in BR:
        sys.exit('BR colour map not found in web/src/lib/brands.ts')
    return BR


CSS = '''
@font-face{font-family:SG;font-weight:600;src:url(%(f)s/space-grotesk-latin-600-normal.woff2)}
@font-face{font-family:IN;font-weight:400;src:url(%(f)s/inter-latin-400-normal.woff2)}
@font-face{font-family:IN;font-weight:500;src:url(%(f)s/inter-latin-500-normal.woff2)}
@font-face{font-family:JB;src:url(%(f)s/jetbrains-mono-latin-400-normal.woff2)}
*{box-sizing:border-box;margin:0}
body{width:1200px;height:630px;background:var(--bg);color:var(--ink);font-family:IN;position:relative;overflow:hidden}
.bar{position:absolute;inset:0 0 auto 0;height:10px;background:var(--acc)}
.wrap{position:absolute;left:80px;top:78px;right:80px}
.brand{display:flex;align-items:center;gap:18px}
.mark{width:64px;height:64px;border-radius:17px;background:var(--acc);position:relative;overflow:hidden}
.mark:before{content:"";position:absolute;right:0;top:0;width:18px;height:100%%;background:rgba(0,0,0,.32)}
.mark:after{content:"";position:absolute;left:0;bottom:0;height:18px;width:100%%;background:rgba(0,0,0,.32)}
.name{font:600 52px SG;letter-spacing:-.5px}
.url{position:absolute;right:80px;top:96px;font:22px JB;color:var(--mute)}
.kicker{font:500 26px IN;color:var(--mute);margin-top:54px}
.code{font:600 112px/1 SG;color:var(--acc);letter-spacing:-2px;margin-top:10px}
.title{font:600 48px/1.12 SG;margin-top:14px;max-width:1040px}
h1{font:600 64px/1.08 SG;margin-top:58px;letter-spacing:-1px;max-width:980px}
h1 b{color:var(--acc);font-weight:600}
p{font:400 28px/1.4 IN;color:var(--mute);margin-top:22px;max-width:960px}
.foot{position:absolute;left:80px;right:80px;bottom:62px;display:flex;gap:14px;flex-wrap:wrap;align-items:center}
.chip{font:500 22px IN;padding:10px 18px;border-radius:999px;border:2px solid var(--c,var(--line));display:flex;align-items:center;gap:10px}
.chip i{width:12px;height:12px;border-radius:50%%;background:var(--c,var(--acc))}
.foot[style] .chip{font-size:20px;padding:8px 14px}
.chip.on{background:var(--acc);border-color:var(--acc);color:var(--bg)}
'''


def page(b, inner):
    vars_ = f'--bg:{b[0]};--line:{b[1]};--acc:{b[2]};--ink:{b[3]};--mute:{b[4]}'
    return (f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS % {"f": FONTS}}</style></head>'
            f'<body style="{vars_}"><div class="bar"></div><div class="url">badgefier.com</div>{inner}</body></html>')


BRAND = '<div class="brand"><div class="mark"></div><div class="name">Badgefier</div></div>'


def home(BR, vendors):
    chips = ''.join(f'<span class="chip" style="--c:{BR[v["theme"]][2]}"><i></i>{esc(v["name"])}</span>' for v in vendors)
    return page(BR['hub'], f'<div class="wrap">{BRAND}<h1>Practice for cloud and data certifications, <b>built together</b>.</h1>'
                f'<p>Free mock exams with full review, study packs from your mistakes and spaced repetition. Open source, no account.</p></div>'
                f'<div class="foot">{chips}</div>')


def vendor(BR, v, theme, tracks):
    b = BR.get(theme, BR['hub'])
    ready = [t for t in tracks if t.get('status') == 'ready' and t.get('exams')]
    chips = ''.join(f'<span class="chip on">{esc(t["code"])}</span>' for t in ready)
    chips += f'<span class="chip">{len(tracks)} certifications</span><span class="chip">Free</span>'
    return page(b, f'<div class="wrap">{BRAND}<div class="kicker">Certification practice</div>'
                f'<div class="code" style="font-size:104px">{esc(v["name"])}</div>'
                f'<p>Mock exams with full review, study packs from your mistakes and spaced repetition. Built together, open source.</p></div>'
                f'<div class="foot">{chips}</div>')


def docs(BR, platforms):
    short = {'microsoft-fabric': 'Fabric', 'azure': 'Azure', 'power-bi': 'Power BI', 'anthropic': 'Claude'}
    chips = ''.join(f'<span class="chip" style="--c:{BR.get(p["theme"], BR["hub"])[2]}"><i></i>{esc(short.get(p["id"], p["name"]))}</span>'
                    for p in platforms if p['id'] not in ('general', 'power-bi'))
    return page(BR['hub'], f'<div class="wrap">{BRAND}<h1>Docs and <b>interactive lessons</b> for certification study.</h1>'
                f'<p>Study notes with key points, written for the exams and linked to the official docs.</p></div>'
                f'<div class="foot" style="gap:10px">{chips}</div>')


def main():
    cat_path = os.path.join(SITE, 'data', 'catalog.json')
    if not os.path.exists(cat_path):
        sys.exit('run python3 build.py first')
    cat = json.load(open(cat_path, encoding='utf-8'))
    BR = brand_colours()
    vtheme = {}
    for t in cat['tracks']:
        vtheme.setdefault(t['vendor'], t['theme'])
    vtheme.update({'microsoft': 'azure'})  # the vendor-wide colour; DP-700 tracks keep Fabric's
    vendors = [{'name': v['name'], 'theme': vtheme.get(v['id'], 'hub')} for v in cat['vendors']]
    os.makedirs(os.path.join(SITE, 'og'), exist_ok=True)
    jobs = [('og.png', home(BR, vendors))]
    jobs += [(f'og/vendor-{v["id"]}.jpg', vendor(BR, v, vtheme.get(v['id'], 'hub'), [t for t in cat['tracks'] if t['vendor'] == v['id']]))
             for v in cat['vendors']]
    jobs.append(('og/docs.jpg', docs(BR, cat['platforms'])))
    tmp = os.path.join(SITE, 'og', '_render.html')
    with sync_playwright() as pw:
        br = pw.chromium.launch()
        pg = br.new_page(viewport={'width': 1200, 'height': 630})
        for name, doc in jobs:
            open(tmp, 'w', encoding='utf-8').write(doc)
            pg.goto('file://' + tmp)
            pg.evaluate('document.fonts.ready')
            out = os.path.join(SITE, name)
            if name.endswith('.png'):
                pg.screenshot(path=out)
            else:
                pg.screenshot(path=out, type='jpeg', quality=86)
        br.close()
    os.remove(tmp)
    print(f'{len(jobs)} images: site/og.png and site/og/')


if __name__ == '__main__':
    main()
