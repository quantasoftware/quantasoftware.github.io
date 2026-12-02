"""Trace one screen of the Quanta for Android design file into a drawn screen for the site.

    QUANTA_DESIGN=~/Downloads/quanta_android/Quanta-v46.html \
        python3 _build/trace/trace.py <button-number> <art-name> [javascript to run first ...]

<button-number> is the screen's position among the design file's buttons (its screen list);
`python3 _build/trace/trace.py list` prints them. The result goes to _build/parts/art/<art-name>.html,
already shrunk (optimize.py) and with full-screen backdrop blurs flattened (flatblur.py).
The design's own render of the screen is saved as /tmp/<art-name>-proto.png for comparing.
Needs Playwright for Python.

Screens used on the site (v46): android-read 119, android-shield 139, android-shield-off 139 plus
"document.querySelector('.v14bigsw').click()", android-blocked 142, android-siteinfo 130,
android-delete 140, android-private 136, android-tabs 382, pdf-viewer 224, pdf-highlight 240,
pdf-home 244 (pdf-home-marked and pdf-home-scan: 244 plus the row edits noted in FACTS.md),
scan-camera 212, scan-camera-found 213, scan-review 215, exciton-sheet 371, exciton-ask 160,
exciton-answer 158. Numbers change when the design file gains screens: check with `list`.
"""
import base64, os, pathlib, subprocess, sys, tempfile
from playwright.sync_api import sync_playwright

HERE = pathlib.Path(__file__).resolve().parent
ART = HERE.parent / 'parts' / 'art'
DESIGN = pathlib.Path(os.path.expanduser(os.environ.get('QUANTA_DESIGN', 'Quanta-v46.html'))).resolve()
FONT = HERE.parent / 'src' / 'geist-%d.woff2'
CSS = ''.join("@font-face{font-family:Geist;font-weight:%d;src:url(data:font/woff2;base64,%s)}"
              % (w, base64.b64encode(open(str(FONT) % w, 'rb').read()).decode()) for w in (400, 600))
# design notes drawn over some screens, and prototype-only captions: not part of the app
HIDE_NOTES = "document.querySelectorAll('.x29nt,.snote').forEach(e=>e.remove())"


def open_design(p):
    page = p.chromium.launch().new_page(viewport={'width': 1600, 'height': 1000})
    page.route('**/*', lambda r: r.abort() if r.request.url.startswith('http') else r.continue_())
    page.goto(DESIGN.as_uri())
    page.add_style_tag(content=CSS)          # the site's Geist, so text wraps as it will on the site
    page.evaluate('document.fonts.ready')
    page.wait_for_timeout(800)
    return page


if len(sys.argv) > 1 and sys.argv[1] == 'list':
    with sync_playwright() as p:
        pg = open_design(p)
        for i, t in enumerate(pg.evaluate("[...document.querySelectorAll('button')].map(b=>b.textContent.trim().slice(0,70))")):
            print(i, t)
    sys.exit()

idx, name, acts = int(sys.argv[1]), sys.argv[2], [HIDE_NOTES] + sys.argv[3:]
with sync_playwright() as p:
    pg = open_design(p)
    pg.locator('button').nth(idx).evaluate('e=>{e.scrollIntoView();e.click()}')
    pg.wait_for_timeout(1000)
    for a in acts:
        pg.evaluate(a)
        pg.wait_for_timeout(900)
    pg.add_style_tag(content='*,*::before,*::after{animation-play-state:paused!important;transition:none!important}')
    pg.wait_for_timeout(200)
    pg.locator('main.phone').screenshot(path=f'/tmp/{name}-proto.png')
    res = pg.evaluate((HERE / 'trace.js').read_text())

raw = tempfile.NamedTemporaryFile('w', suffix='.html', delete=False)
raw.write(f'<div class="ph"><div class="scr v46s" style="background:{res["bg"]}"><div class="v46">{res["html"]}</div></div></div>\n')
raw.close()
out = ART / f'{name}.html'
subprocess.run([sys.executable, str(HERE / 'optimize.py'), raw.name, str(out)], check=True)
subprocess.run([sys.executable, str(HERE / 'flatblur.py'), str(out)], check=True)
print(out, out.stat().st_size // 1024, 'KB')
