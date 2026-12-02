"""Shrink traced art: hex colours, short font stacks, no zero units. optimize.py in.html out.html"""
import re, sys
s = open(sys.argv[1]).read()
def hx(m):
    r, g, b = (int(round(float(v))) for v in m.group(1, 2, 3))
    return '#%02x%02x%02x' % (r, g, b)
s = re.sub(r'rgb\((\d+(?:\.\d+)?), (\d+(?:\.\d+)?), (\d+(?:\.\d+)?)\)', hx, s)
def srgb(m):
    r, g, b = (float(v) for v in m.group(1, 2, 3)); a = m.group(4)
    r, g, b = (int(round(v * 255)) for v in (r, g, b))
    if a is None or float(a) >= 1: return '#%02x%02x%02x' % (r, g, b)
    return 'rgba(%d,%d,%d,%s)' % (r, g, b, ('%.3f' % float(a)).rstrip('0').rstrip('.'))
s = re.sub(r'color\(srgb ([\d.e-]+) ([\d.e-]+) ([\d.e-]+)(?: / ([\d.e-]+))?\)', srgb, s)
s = re.sub(r'rgba\((\d+), (\d+), (\d+), ([\d.]+)\)', lambda m: 'rgba(%s,%s,%s,%s)' % m.group(1, 2, 3, 4), s)
s = s.replace('Geist,sans-serif', 'Geist')
s = re.sub(r'(?<![\d.])0px', '0', s)
s = s.replace(';text-wrap:nowrap', '')
s = re.sub(r'(\d+\.\d{2})\d+px', r'\1px', s)
# the Quanta mark used as a mask: use the site's own small mark
s = re.sub(r'data:image/png;base64,[A-Za-z0-9+/=]{20000,}', '{{S_QUANTA}}', s)
open(sys.argv[2], 'w').write(s)
