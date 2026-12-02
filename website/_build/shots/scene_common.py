import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from qharness import letter_icon, base_state
ICONS = {
  'yt': letter_icon('▶', '#FF0033'), 'arxiv': letter_icon('a', '#B31B1B'), 'wiki': letter_icon('W', '#FFFFFF', '#202122'),
  'pa': letter_icon('প', '#1A56DB'), 'ds': letter_icon('D', '#0F7A63'), 'gh': letter_icon('G', '#24292F'),
  'mail': letter_icon('M', '#C5221F'),
}
def tabs_reading(active='wiki', asleep=('pa',)):
    T = [
      dict(id=1, title='YouTube', icon='yt', pinned=True, group=''),
      dict(id=2, title='DFT benchmarks for excited states — arXiv', icon='arxiv', pinned=False, group='g1'),
      dict(id=3, title='Exciton — Wikipedia', icon='wiki', pinned=False, group='g1'),
      dict(id=4, title='প্রথম আলো', icon='pa', pinned=False, group='g2'),
      dict(id=5, title='The Daily Star', icon='ds', pinned=False, group='g2'),
    ]
    out = []
    for t in T:
        out.append(dict(t, active=(t['icon'] == active), loading=False, waiting=False, asleep=(t['icon'] in asleep)))
    return out
GROUPS = [dict(id='g1', title='Thesis', color='green', collapsed=False, count=2),
          dict(id='g2', title='Reading', color='orange', collapsed=False, count=2)]
WIKI_CSS = '''
#__page { background: #fff; color: #202122; font-family: "Geist", system-ui, sans-serif; }
#__page .wk { display: grid; grid-template-columns: 1fr; padding: 34px 64px; }
#__page .wk-top { display:flex; align-items:center; gap:12px; padding:14px 64px; border-bottom:1px solid #eaecf0; font-size:13px; color:#54595d }
#__page .wk-top b { font-family: Georgia, "Linux Libertine", serif; font-size: 19px; color:#202122; font-weight: 500; letter-spacing:.01em }
#__page .wk-top .s { margin-left:auto; width: 300px; height: 30px; border:1px solid #a2a9b1; border-radius:2px; display:flex; align-items:center; padding:0 10px; color:#72777d }
#__page h1 { font-family: Georgia, "Linux Libertine", serif; font-weight: 400; font-size: 30px; margin: 0 0 4px; border-bottom: 1px solid #a2a9b1; padding-bottom: 6px }
#__page .from { font-size: 12.5px; color: #54595d; margin: 6px 0 14px }
#__page h2 { font-family: Georgia, "Linux Libertine", serif; font-weight: 400; font-size: 21px; margin: 20px 0 8px; border-bottom: 1px solid #a2a9b1; padding-bottom: 4px }
#__page p { font-size: 14px; line-height: 1.6; margin: 0 0 10px; max-width: 680px }
#__page a { color: #3366cc; text-decoration: none }
#__page .ib { float: right; width: 230px; margin: 0 0 12px 24px; border: 1px solid #a2a9b1; background: #f8f9fa; font-size: 12px; padding: 8px }
#__page .ib .fig { height: 130px; border-radius: 2px; background: radial-gradient(circle at 40% 45%, #ffd27a 0 10%, transparent 11%), radial-gradient(circle at 62% 55%, #7aa7ff 0 8%, transparent 9%), radial-gradient(circle at 50% 50%, #1b2340, #0c1020); position: relative }
#__page .ib .fig::after { content:""; position:absolute; left:38%; top:43%; width:26%; height:16%; border:1.5px dashed rgba(255,255,255,.55); border-radius: 50% }
#__page .ib .cap { margin-top: 6px; color: #202122; line-height: 1.4 }
'''
WIKI_HTML = '''<div class="wk-top"><b>Wikipedia</b><span>The Free Encyclopedia</span><span class="s">Search Wikipedia</span></div>
<div class="wk"><div>
<h1>Exciton</h1><div class="from">From Wikipedia, the free encyclopedia</div>
<div class="ib"><div class="fig"></div><div class="cap">An electron and a hole held together by their mutual attraction.</div></div>
<p>An <b>exciton</b> is a bound state of an <a>electron</a> and an <a>electron hole</a> which are attracted to each other by the electrostatic <a>Coulomb force</a>. It is an electrically neutral <a>quasiparticle</a> that exists in insulators, semiconductors and some liquids.</p>
<p>An exciton can move through a material and carry energy without carrying net electric charge, which is why excitons matter in <a>solar cells</a>, <a>light-emitting diodes</a> and photosynthesis.</p>
<h2>Frenkel and Wannier–Mott excitons</h2>
<p>In materials with a small dielectric constant, such as organic molecular crystals, the pair stays tightly bound on a single molecule: a <a>Frenkel exciton</a>. In semiconductors the attraction is screened, the pair spreads over many lattice sites, and the binding energy is much smaller.</p>
<h2>Charge-transfer excitons</h2>
<p>When the electron and the hole sit on neighbouring molecules, the exciton lies between the two limits; such states are common in donor–acceptor blends.</p>
</div></div>'''

ARXIV_CSS = '''
#__page { background:#fff; color:#1f1f1f; font-family: "Geist", system-ui, sans-serif }
#__page .ax-top { background:#b31b1b; color:#fff; padding:14px 48px; font: 600 18px Georgia, serif; letter-spacing:.01em }
#__page .ax { padding: 26px 48px; max-width: 860px }
#__page .ax .cat { font-size:12.5px; color:#555; margin-bottom: 12px }
#__page .ax h1 { font: 600 25px/1.3 Georgia, serif; margin: 0 0 10px }
#__page .ax .au { color:#2155a5; font-size: 14px; margin-bottom: 18px }
#__page .ax .abs { font-size: 14px; line-height: 1.65; border-left: 3px solid #ddd; padding-left: 14px; color:#333 }
#__page .ax .abs b { color:#111 }
'''
ARXIV_HTML = '''<div class="ax-top">arXiv</div><div class="ax"><div class="cat">Physics › Chemical Physics</div>
<h1>Benchmarking density functionals for the excited states of cyclophanes</h1>
<div class="au">R. Hasan, S. Ahmed, T. Rahman</div>
<div class="abs"><b>Abstract:</b> We compare twelve exchange–correlation functionals against coupled-cluster reference energies for the lowest singlet and triplet excited states of [2.2]- and [3.3]paracyclophane derivatives, and show how bridge length changes the through-space coupling between the two rings.</div></div>'''

OSM_CSS = '''
#__page { background:#f2efe9; font-family: "Geist", system-ui, sans-serif }
#__page .om-top { position:absolute; left:0; right:0; top:0; height:52px; background:#fff; display:flex; align-items:center; gap:14px; padding:0 18px; border-bottom:1px solid #ddd; z-index:2; font-size:14px; color:#333 }
#__page .om-top b { font-size:17px; color:#222; font-weight:600 }
#__page .om-top .lg { width:28px; height:28px; border-radius:50%; background: radial-gradient(circle at 35% 35%, #9ed27c, #5c9e3c); border:2px solid #2e6f9e }
#__page .om-top .s { margin-left: 24px; width: 300px; height: 32px; border:1px solid #ccc; border-radius: 6px; display:flex; align-items:center; padding: 0 10px; color:#777 }
#__page .om-top .r { margin-left:auto; display:flex; gap:10px }
#__page .om-top .r span { padding:6px 12px; border:1px solid #ccc; border-radius:6px }
#__page svg.map { position:absolute; inset:52px 0 0 0; width:100%; height:calc(100% - 52px) }
#__page .ctl { position:absolute; right:14px; top:68px; display:flex; flex-direction:column; gap:1px; z-index:2 }
#__page .ctl i { width:32px; height:32px; background:#fff; display:grid; place-items:center; font-style:normal; font-size:18px; color:#333; box-shadow:0 1px 3px rgba(0,0,0,.25) }
'''
def _osm_svg():
    import random
    random.seed(7)
    s = ['<svg class="map" viewBox="0 0 1200 700" preserveAspectRatio="xMidYMid slice" xmlns="http://www.w3.org/2000/svg">',
         '<rect width="1200" height="700" fill="#f2efe9"/>',
         '<path d="M-20 520 C 180 470, 320 560, 520 520 S 860 430, 1220 470 L1220 720 L-20 720Z" fill="#aad3df"/>',
         '<path d="M 640 80 C 700 60, 780 90, 800 150 S 760 260, 690 250 S 600 140, 640 80Z" fill="#aad3df"/>',
         '<rect x="140" y="140" width="170" height="120" rx="6" fill="#c8facc"/>', '<rect x="880" y="230" width="140" height="110" rx="6" fill="#c8facc"/>',
         '<rect x="420" y="300" width="110" height="80" rx="4" fill="#dddde8"/>']
    for i in range(70):
        x, y = random.randint(0, 1150), random.randint(20, 460); w, h = random.randint(20, 60), random.randint(14, 40)
        s.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#d9d0c9" stroke="#c4b6ab" stroke-width=".6"/>')
    roads = ['M-10 300 C 300 290, 600 330, 1210 280', 'M 380 -10 C 360 200, 420 400, 400 520', 'M 820 -10 C 840 160, 780 330, 860 470',
             'M -10 120 C 400 140, 700 60, 1210 110', 'M 120 -10 L 260 470', 'M 1000 -10 C 960 200, 1080 330, 1050 460']
    for d in roads[:3]: s.append(f'<path d="{d}" fill="none" stroke="#d4a84a" stroke-width="13"/><path d="{d}" fill="none" stroke="#fcd6a4" stroke-width="10"/>')
    for d in roads[3:]: s.append(f'<path d="{d}" fill="none" stroke="#c9bfb4" stroke-width="9"/><path d="{d}" fill="none" stroke="#fff" stroke-width="7"/>')
    s.append('<text x="470" y="292" font-size="15" fill="#555" font-family="Geist, sans-serif">Dhanmondi</text>')
    s.append('<text x="900" y="215" font-size="14" fill="#2f6b3a" font-family="Geist, sans-serif">Ramna Park</text>')
    s.append('</svg>')
    return ''.join(s)
OSM_HTML = ('<div class="om-top"><span class="lg"></span><b>OpenStreetMap</b><span class="s">Search</span>'
            '<span class="r"><span>Log In</span><span>Sign Up</span></span></div>' + _osm_svg() +
            '<div class="ctl"><i>+</i><i>−</i><i>➤</i></div>')
