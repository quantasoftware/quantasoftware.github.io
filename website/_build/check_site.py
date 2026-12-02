"""Check the built site: links, ids, sideways scroll on phones, contrast (WCAG AA) and script errors.

Run after building:  python3 _build/check_site.py
Needs Playwright for Python (pip install playwright; playwright install chromium).
"""
import collections, pathlib, re, sys
from playwright.sync_api import sync_playwright
ROOT = pathlib.Path(__file__).resolve().parent.parent      # the site folder
SITE = ROOT.as_uri() + "/"
PAGES = [str(f.relative_to(ROOT)) for f in sorted(ROOT.glob("*.html")) + sorted(ROOT.glob("bn/*.html"))]
def lum(rgb):
    c=[v/255 for v in rgb]; c=[x/12.92 if x<=0.04045 else ((x+0.055)/1.055)**2.4 for x in c]
    return 0.2126*c[0]+0.7152*c[1]+0.0722*c[2]
def ratio(a,b):
    la,lb=lum(a),lum(b); return (max(la,lb)+0.05)/(min(la,lb)+0.05)
def parse(c):
    if not c.startswith('rgb'): return None
    parts=c[c.index('(')+1:c.index(')')].replace('/',',').split(',')
    try: return tuple(int(float(x)) for x in parts[:3])
    except Exception: return None
JS = """() => {const out=[];const bgOf=(el)=>{let e=el;while(e){const c=getComputedStyle(e).backgroundColor;if(c&&c!=='rgba(0, 0, 0, 0)'){const m=c.match(/[\\d.]+/g);if(!m||m.length<4||parseFloat(m[3])>0.6)return c;}e=e.parentElement;}return getComputedStyle(document.body).backgroundColor;};
document.querySelectorAll('p,li,h1,h2,h3,a,span,code,figcaption,strong,b,th,td,summary,dt,dd,caption,button').forEach(el=>{
 if(el.closest('.gradient-text'))return;
 const t=el.textContent.trim();if(!t||(el.children.length>0&&!['A','BUTTON','SUMMARY'].includes(el.tagName)))return;
 const cs=getComputedStyle(el);if(cs.visibility==='hidden'||el.closest('[hidden]')||!el.getClientRects().length)return;
 out.push([t.slice(0,30),cs.color,bgOf(el),parseFloat(cs.fontSize),cs.fontWeight]);});return out;}"""

# ---------- links and ids (no browser needed) ----------
total = 0
for f in [ROOT / p for p in PAGES]:
    t = f.read_text()
    dup = [k for k, v in collections.Counter(re.findall(r'\sid="([^"]+)"', t)).items() if v > 1]
    if dup:
        total += 1; print("duplicate ids", f.name, dup)
    for path, frag in re.findall(r'href="([^"#:]*)(#[^"]*)?"', t):
        if not path and not frag:
            continue
        target = (f.parent / path) if path else f
        if path.endswith('/') or path in ('./', '../'):
            target = target / 'index.html'
        if not target.exists() or (len(frag) > 1 and f'id="{frag[1:]}"' not in target.read_text()):
            total += 1; print("broken link", f.relative_to(ROOT), path + frag)

with sync_playwright() as p:
    b=p.chromium.launch()
    for page in PAGES:
        for m in ["dark","light"]:
            pg=b.new_page(color_scheme=m, viewport={"width":1366,"height":768})
            errs=[]; pg.on("pageerror", lambda e: errs.append(str(e)))
            pg.goto(SITE+page); pg.wait_for_timeout(700)
            pg.evaluate("document.querySelectorAll('details').forEach(d=>d.open=true); const d=document.getElementById('dock'); if(d){d.hidden=false;d.classList.add('show')}")
            fails=[]
            for t,fg,bg,size,w in pg.evaluate(JS):
                a,bb=parse(fg),parse(bg)
                if not a or not bb: continue
                r=ratio(a,bb); need=3.0 if (size>=24 or (size>=18.66 and int(w)>=700)) else 4.5
                if r<need: fails.append((round(r,2),round(size),t))
            total += len(errs) + len(fails)
            print(f"{page:17} {m:5} js errors {len(errs)}  contrast failures {len(fails)} {sorted(fails)[:4]}")
            pg.close()

    # ---------- no sideways scroll at phone width ----------
    pg = b.new_page(viewport={"width": 390, "height": 844})
    for page in PAGES:
        pg.goto(SITE + page)
        over = pg.evaluate("document.documentElement.scrollWidth - innerWidth")
        if over > 0:
            total += 1; print("sideways scroll on a phone", page, over, "px")
    b.close()
print("all checks passed" if total == 0 else f"{total} problems")
sys.exit(1 if total else 0)
