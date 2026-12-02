"""Exciton's latest logo (v128 "The logo, matte": matte arcs, azure to indigo, and a ruby sphere), as the site
draws it (EXMARK in ../build.py). The desktop apps still draw the older mark (two thin arcs and a blue core,
board E1); the website shows the latest, so each rendered screen gets this one in its place."""
import pathlib, re
_src = (pathlib.Path(__file__).resolve().parent.parent / 'build.py').read_text()
_ns = {}
exec(re.search(r'^_EXARC = \(.*?\)\n', _src, re.S | re.M).group(0), _ns)
exec(re.search(r"^EXMARK = \(.*?</svg>'\)\n", _src, re.S | re.M).group(0), _ns)
COLOURS = {'light': '--exa:#0A86FF;--exb:#0446F2;--exc:#1A08C4;--exsh:.36',
           'dark': '--exa:#00AAFF;--exb:#0462FD;--exc:#1B06D1;--exsh:.16'}

def svg(scheme, n):
    s = _ns['EXMARK'].replace('__N__', f'lm{n}')
    return s.replace('<svg class="exmark"', f'<svg class="exmark" style="{COLOURS[scheme]}"', 1)

# Put the latest logo in place of each old mark matched by `selector`, the same size and place.
JS = '''([sel, html]) => { let n = 0; for (const old of document.querySelectorAll(sel)) {
  const r = old.getBoundingClientRect(); const t = document.createElement('template');
  t.innerHTML = html.replaceAll('lmX', 'lmX' + (n++)); const s = t.content.firstChild;
  s.setAttribute('width', r.width); s.setAttribute('height', r.height);
  s.style.width = r.width + 'px'; s.style.height = r.height + 'px'; s.style.flex = 'none'; s.style.display = 'block';
  old.replaceWith(s); } return n; }'''

def swap(frame, scheme, selector):
    return frame.evaluate(JS, [selector, svg(scheme, 'X')])
