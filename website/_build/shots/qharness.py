"""Render the real Quanta (Electron) window UI with stubbed IPC. Used to make the website's desktop pictures."""
import json, base64, sys
sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parent))
from config import BASE, HERE
import latest_mark
import qlook
from playwright.sync_api import sync_playwright

STUB = r"""
(() => {
  const T = new Date(2026, 11, 3, 9, 41, 0).getTime(); const D = Date;
  class FD extends D { constructor(...a) { if (a.length === 0) super(T); else super(...a); } static now() { return T; } }
  window.Date = FD;
})();
(() => {
  const cb = {}; window.__cb = cb;
  const mk = () => new Proxy({}, { get: (_, k) => {
      if (typeof k === 'string' && k.startsWith('on')) return (f) => { (cb[k] = cb[k] || []).push(f); };
      return () => {}; } });
  window.quanta = mk(); window.quantaOverlay = mk();
  window.__fire = (name, ...a) => (cb[name] || []).forEach((f) => f(...a));
})();
"""

def letter_icon(letter, bg, fg='#fff', shape='rounded'):
    r = 7 if shape == 'rounded' else 16
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="32" height="32"><rect width="32" height="32" rx="{r}" fill="{bg}"/>'
           f'<text x="16" y="22.5" text-anchor="middle" font-family="Georgia,serif" font-size="19" font-weight="700" fill="{fg}">{letter}</text></svg>')
    return 'data:image/svg+xml;base64,' + base64.b64encode(svg.encode()).decode()

def base_state(**kw):
    s = dict(tabs=[], url='', canBack=True, canForward=False, loading=False, engine='ddg', engines=[], scopes=[],
             engineMenu=False, framed=False, private=False, maximized=True, appMenu=False,
             toolbar=dict(home=False, star=True, downloads=True, sidebar=False, split=False, order=[], exciton=True),
             excitonOpen=False, vertical=False, split=None,
             downloads=dict(active=0, progress=0, unseen=0, warn=0), toolbarShot=False, fullscreen=False,
             find=dict(open=False, text='', matchCase=False, active=0, matches=0, searched=False),
             bookmarked=False, canBookmark=True, groups=[], groupOpen='', allTabs=False,
             site=dict(kind='secure', open=False, waiting=False), keys={}, panels=dict(downloads=False, shot=False))
    s.update(kw); return s

def page_rect(w, h):
    m = qlook.M; top = m['strip'] + m['toolbar']; left = m['inset']
    return dict(x=left + 1, y=top + 1, width=w - left - m['inset'] - 2, height=h - top - m['inset'] - 2)

def render(out, scheme, w, h, state, icons, page_html='', page_css='', overlay=None, extra_css='', dpr=2, after=None, xpanel=None):
    with sync_playwright() as p:
        b = p.chromium.launch()
        ctx = b.new_context(viewport=dict(width=w, height=h), device_scale_factor=dpr, color_scheme=scheme)
        ctx.add_init_script(STUB)
        if xpanel:
            ctx.add_init_script('window.__XCONF=' + json.dumps(xpanel['conf']) + ';\n' + open(HERE / 'xfake.js').read())
        pg = ctx.new_page()
        pg.goto(BASE + '/qh/ui/index.html')
        L = qlook.look(scheme)
        pg.evaluate('([l, icons, s]) => { __fire("onLook", l); for (const [k, d] of Object.entries(icons)) __fire("onIcon", k, d, false); __fire("onState", s); }',
                    [L, icons, state])
        r = page_rect(w, h)
        if xpanel:
            pg.evaluate('() => document.documentElement.style.setProperty("--exciton-w", "428px")')
            r = dict(r, width=r['width'] - 428)
        pg.evaluate('''([r, html, css, extra]) => {
            const st = document.createElement('style'); st.textContent = css + "\\n" + extra; document.head.append(st);
            const v = document.createElement('div'); v.id = '__page';
            Object.assign(v.style, {position:'fixed', left:r.x+'px', top:r.y+'px', width:r.width+'px', height:r.height+'px',
              borderRadius:'15px', overflow:'hidden', zIndex: 0});
            v.innerHTML = html; document.body.append(v);
        }''', [r, page_html, page_css, extra_css])
        if xpanel:
            top = qlook.M['strip'] + qlook.M['toolbar']
            pg.evaluate('''([x, y, w, h, base]) => { const f = document.createElement('iframe'); f.id='__xp'; f.src=base + '/xh/panel/index.html';
                Object.assign(f.style, {position:'fixed', left:x+'px', top:y+'px', width:w+'px', height:h+'px', border:0, background:'transparent', zIndex: 40, colorScheme:'normal'});
                document.body.append(f); }''', [w - 8 - 420, top, 420, h - top - 8, BASE])
            pg.wait_for_timeout(900)
            xf = [f for f in pg.frames if '/xh/panel/' in f.url][0]
            xf.add_style_tag(content=':root,html,body{color-scheme:normal!important;background:transparent!important}')
            for ev in xpanel.get('events', []):
                xf.evaluate('(e) => __xfire("onEvent", e)', ev)
            xf.wait_for_timeout(600)
        if callable(overlay): overlay = overlay(pg)
        if overlay:
            # The overlay is its own transparent view over the window: an iframe here, with the same stub.
            pg.evaluate('''(o) => { const f = document.createElement('iframe'); f.id='__ov'; f.src='overlay.html';
                Object.assign(f.style, {position:'fixed', left:(o.x??0)+'px', top:(o.y??0)+'px', width:(o.w??innerWidth)+'px', height:(o.h??innerHeight)+'px', border:0, background:'transparent', zIndex: 50, colorScheme:'normal'});
                f.setAttribute('allowtransparency','true'); document.body.append(f); }''', overlay.get('rect', {}))
            pg.wait_for_timeout(400)
            fr = pg.frame_locator('#__ov')
            frame = [f for f in pg.frames if f.url.endswith('overlay.html')][0]
            frame.evaluate('([l]) => { __fire("onLook", l); }', [L])
            frame.add_style_tag(content=':root,html,body{color-scheme:normal!important;background:transparent!important}')
            for call in overlay['calls']:
                frame.evaluate('([n, a]) => __fire(n, ...a)', [call[0], call[1]])
            if overlay.get('css'):
                frame.add_style_tag(content=overlay['css'])
            if overlay.get('then'):
                overlay['then'](frame)
            pg.wait_for_timeout(300)
        pg.wait_for_timeout(500)
        # The latest Exciton logo in place of the toolbar's older mark (and the panel's, when it is open).
        latest_mark.swap(pg, scheme, '#excitonbtn svg.xmark')
        for f in pg.frames:
            if '/xh/panel/' in f.url: latest_mark.swap(f, scheme, 'svg.xm')
        pg.wait_for_timeout(100)
        if after: after(pg)
        pg.screenshot(path=out)
        b.close()
