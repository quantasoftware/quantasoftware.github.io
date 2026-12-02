import sys, json, base64, subprocess, io
sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parent))
from config import OUT, SITE_SHOTS, BASE, QUANTA, HERE as HERE_, xlook
from qharness import render, base_state, page_rect
from scene_common import *
import qlook
from playwright.sync_api import sync_playwright
from PIL import Image
W, H = 1280, 780

def thumb(html, css, scheme='light'):
    # A tab's picture, as window.ts takes it: the page's top, 278 x 118 at the card's ratio, JPEG.
    r = page_rect(W, H)
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport=dict(width=r['width'], height=int(r['width']*118/278)), device_scale_factor=1)
        pg.set_content(f'<style>body{{margin:0}}{css}</style><div id="__page" style="height:100vh;overflow:hidden">{html}</div>')
        png = pg.screenshot(); b.close()
    im = Image.open(io.BytesIO(png)).convert('RGB').resize((556, 236), Image.LANCZOS)
    buf = io.BytesIO(); im.save(buf, 'JPEG', quality=80)
    return 'data:image/jpeg;base64,' + base64.b64encode(buf.getvalue()).decode()

def reading_state(**kw):
    tabs = tabs_reading(asleep=('arxiv',))
    return base_state(tabs=tabs, groups=GROUPS, url='https://en.wikipedia.org/wiki/Exciton', **kw)

def card_overlay(tab_id, card):
    def f(pg):
        r = pg.evaluate(f'(() => {{ const e = document.querySelector(\'#tabs .tab[data-id="{tab_id}"]\'); const b = e.getBoundingClientRect(); return {{x:b.x, y:b.y, w:b.width, h:b.height}}; }})()')
        ml, mt = 18, 4
        cx, cy = r['x'], r['y'] + r['h'] + 6
        return dict(rect=dict(x=round(cx - ml), y=round(cy - mt), w=300 + 18 + 18, h=210 + 4 + 32),
                    calls=[['onMode', ['card']], ['onCard', [dict(card, left=ml, top=mt)]]])
    return f

def site_overlay(perms, then=None, own=False):
    def f(pg):
        r = pg.evaluate('(() => { const b = document.getElementById("lockchip").getBoundingClientRect(); return {x:b.x, y:b.y, w:b.width, h:b.height}; })()')
        d = dict(host='en.wikipedia.org', secure=True, image=ICONS['wiki'], letter='W', perms=perms,
                 zoom=dict(percent=100, isDefault=True), clear='idle', neverUnload=False)
        at = dict(left=r['x'], top=r['y'] + r['h'] + 6, width=W, height=H, first=False)
        return dict(calls=[['onMode', ['site']], ['onSite', [d, at]]], then=then)
    return f

def perms(location='ask'):
    C = {'camera': ['ask', 'allow', 'block'], 'microphone': ['ask', 'allow', 'block'], 'location': ['ask', 'allow', 'block'],
         'notifications': ['ask', 'allow', 'block'], 'popups': ['allow', 'block']}
    WORDS = {'ask': 'Ask', 'allow': 'Allowed', 'block': 'Blocked'}
    rows = [('camera', 'Camera', 'camera-video', 'ask'), ('microphone', 'Microphone', 'microphone', 'ask'),
            ('location', 'Location', 'location', location), ('notifications', 'Notifications', 'bell', 'block'),
            ('popups', 'Pop-ups', 'popup', 'block')]
    return [dict(key=k, label=l, icon=i, value=v, choices=[dict(value=c, label=WORDS[c]) for c in C[k]]) for k, l, i, v in rows]

def xconf(scheme):
    look = xlook(scheme)
    page = dict(url='https://en.wikipedia.org/wiki/Exciton', title='Exciton — Wikipedia', site='en.wikipedia.org', readable=True, line='', tiles=[], tabs=[])
    return dict(look=look, page=page)

def x_events():
    page = dict(url='https://en.wikipedia.org/wiki/Exciton', title='Exciton — Wikipedia', site='en.wikipedia.org', readable=True)
    src = dict(page, passages=[
        dict(n=1, section='Frenkel and Wannier–Mott excitons', text='In materials with a small dielectric constant, such as organic molecular crystals, the pair stays tightly bound on a single molecule.'),
        dict(n=2, section='Frenkel and Wannier–Mott excitons', text='In semiconductors the attraction is screened, the pair spreads over many lattice sites, and the binding energy is much smaller.')])
    q = 'How do Frenkel and Wannier–Mott excitons differ?'
    a = ('Mainly in how far apart the electron and the hole sit [1].\n\n'
         'A Frenkel exciton stays on one molecule and is tightly bound. A Wannier–Mott exciton spreads over many lattice sites, because the crystal screens the attraction [2].\n\n'
         '| | Frenkel | Wannier–Mott |\n|---|---|---|\n| Size | one molecule | many sites |\n| Binding | 0.1–1 eV | a few meV |')
    g = dict(conversation='c1', generation=1)
    return [dict(g, type='started', question=q, provider='ollama', model='qwen3:4b', local=True, sources=src),
            dict(g, type='delta', text=a), dict(g, type='done', truncated=False)]

def scenes(which):
    ax = thumb(ARXIV_HTML, ARXIV_CSS)
    for sc in ['light', 'dark']:
        if 'read' in which:
            render(f'{OUT}/q-read-{sc}.png', sc, W, H, reading_state(), ICONS, WIKI_HTML, WIKI_CSS,
                   overlay=card_overlay(2, dict(title='Benchmarking density functionals for the excited states of cyclophanes', host='arxiv.org',
                                                icon=ICONS['arxiv'], picture=ax, asleep=True, letter='A')))
        if 'lock' in which:
            st = reading_state(site=dict(kind='secure', open=True, waiting=False))
            render(f'{OUT}/q-lock-{sc}.png', sc, W, H, st, ICONS, WIKI_HTML, WIKI_CSS, overlay=site_overlay(perms()))
        if 'choose' in which:
            st = reading_state(site=dict(kind='secure', open=True, waiting=False))
            def open_loc(fr):
                fr.locator('.schoice[data-perm="location"]').click()
            render(f'{OUT}/q-choose-{sc}.png', sc, W, H, st, ICONS, WIKI_HTML, WIKI_CSS, overlay=site_overlay(perms(), then=open_loc))
        if 'ask' in which:
            tabs = [dict(t, active=False) for t in tabs_reading(asleep=('arxiv',))]
            tabs.append(dict(id=9, title='OpenStreetMap', icon='osm', pinned=False, group='', active=True, loading=False, waiting=False, asleep=False))
            st = base_state(tabs=tabs, groups=GROUPS, url='https://www.openstreetmap.org/#map=15/23.7461/90.3742', site=dict(kind='secure', open=False, waiting=True))
            icons = dict(ICONS, osm=letter_icon('O', '#7EBC6F'))
            def quiet(pg):
                r = pg.evaluate('(() => { const b = document.getElementById("lockchip").getBoundingClientRect(); return {x:b.x, y:b.y, w:b.width, h:b.height}; })()')
                d = dict(kind='ask', title='www.openstreetmap.org', sub='wants to', image=icons['osm'], letter='O',
                         rows=[dict(key='location', label='Know your location', icon='location')])
                return dict(rect=dict(x=round(r['x'] - 6 - 40), y=round(r['y'] + r['h'] + 6 - 24), w=520, h=360),
                            calls=[['onMode', ['quiet']], ['onQuiet', [d]]])
            render(f'{OUT}/q-ask-{sc}.png', sc, W, H, st, icons, OSM_HTML, OSM_CSS, overlay=quiet)
        if 'exciton' in which:
            st = reading_state(excitonOpen=True)
            render(f'{OUT}/q-exciton-{sc}.png', sc, W, H, st, ICONS, WIKI_HTML, WIKI_CSS, xpanel=dict(conf=xconf(sc), events=x_events()))
        if 'newtab' in which:
            tabs = [dict(t, active=False) for t in tabs_reading(asleep=('arxiv',))]
            tabs.append(dict(id=9, title='New tab', icon='quanta', pinned=False, group='', active=True, loading=False, waiting=False, asleep=False))
            st = base_state(tabs=tabs, groups=GROUPS, url='', canBack=False, canBookmark=False, site=dict(kind='own', open=False, waiting=False))
            icons = dict(ICONS, quanta='data:image/png;base64,' + base64.b64encode(open(QUANTA / 'dashboard' / 'quanta-mark.png','rb').read()).decode())
            html = '<iframe src="' + BASE + '/qh/dashboard/newtab.html" style="border:0;width:100%;height:100%;display:block"></iframe>'
            render(f'{OUT}/q-newtab-{sc}.png', sc, W, H, st, icons, html, '#__page{background:#000}')

ALL = ['read', 'lock', 'choose', 'ask', 'newtab', 'xapp']

def to_site():
    # 1600 px wide WebP, as the site uses them (about 40-100 KB each).
    from PIL import Image
    SITE_SHOTS.mkdir(parents=True, exist_ok=True)
    for f in sorted(OUT.glob('q-*.png')):
        im = Image.open(f).convert('RGB')
        im = im.resize((1600, round(1600 * im.height / im.width)), Image.LANCZOS)
        im.save(SITE_SHOTS / (f.stem + '.webp'), 'WEBP', quality=84, method=6)
        print('assets/shots/' + f.stem + '.webp')

# ---- Exciton on its own (its own window: the chats rail, its mesh, Exciton Blue) ----
def xapp(sc):
    from playwright.sync_api import sync_playwright
    look = xlook(sc, '#0259FE')
    chat = lambda i, t: dict(id=i, title=t, project=None)
    chats = dict(sidebar=dict(
        projects=[dict(project=dict(id='p1', name='Thesis'), chats=[chat('p1a', 'Bridge length and through-space coupling'), chat('p1b', 'TD-DFT functionals for cyclophanes')])],
        websites=[dict(site='en.wikipedia.org', chats=[chat('c1', 'How do Frenkel and Wannier–Mott excitons differ?')])],
        loose=[dict(day='Yesterday', chats=[chat('l1', 'Plot the absorption spectra CSV'), chat('l2', 'Summarise this paper in three lines')])],
        suggestion=None), home=None)
    conf = dict(look=look, host='standalone', chats=chats, page=None)
    with sync_playwright() as p:
        b = p.chromium.launch()
        ctx = b.new_context(viewport=dict(width=1280, height=780), device_scale_factor=2, color_scheme=sc)
        ctx.add_init_script(__import__('qharness').STUB.split('(() => {\n  const cb')[0])   # the fixed clock only
        ctx.add_init_script('window.__XCONF=' + json.dumps(conf) + ';\n' + open(HERE_ / 'xfake.js').read())
        pg = ctx.new_page()
        pg.goto(BASE + '/xh/panel/index.html'); pg.wait_for_timeout(900)
        for ev in x_events():
            pg.evaluate('(e) => __xfire("onEvent", e)', ev)
        pg.wait_for_timeout(900)
        pg.evaluate('() => document.activeElement && document.activeElement.blur()')
        import latest_mark; latest_mark.swap(pg, sc, 'svg.xm'); pg.wait_for_timeout(100)
        pg.screenshot(path=f'{OUT}/q-xapp-{sc}.png'); b.close()


if __name__ == '__main__':
    OUT.mkdir(exist_ok=True)
    which = sys.argv[1:] or ALL
    scenes(which)
    if 'xapp' in which:
        for sc in ['light', 'dark']: xapp(sc)
    to_site()
