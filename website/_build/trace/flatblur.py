"""Swap a full-screen backdrop blur for a filter blur on the layers under it (no mirrored edges when scaled)."""
import re, sys
def top_nodes(h):
    i, depth, start, out = 0, 0, 0, []
    tok = re.compile(r'<(/?)(x-b|svg)\b[^>]*?(/?)>')
    for m in tok.finditer(h):
        closing, tag = m.group(1), m.group(2)
        if not closing:
            if depth == 0: start = m.start()
            depth += 1
        else:
            depth -= 1
            if depth == 0: out.append(h[start:m.end()])
    return out
for path in sys.argv[1:]:
    s = open(path).read()
    pre, rest = s.split('<div class="v46">', 1)
    inner, post = rest.rsplit('</div></div></div>', 1)
    nodes = top_nodes(inner)
    assert ''.join(nodes) == inner, path
    k = next((i for i, n in enumerate(nodes) if re.match(r'<x-b style="left:0;top:0;width:390px;height:844px;[^"]*backdrop-filter:blur\(([\d.]+)px\)', n)), None)
    if k is None: continue
    px = re.match(r'<x-b style="[^"]*backdrop-filter:blur\(([\d.]+)px\)', nodes[k]).group(1)
    nodes[k] = re.sub(r';-?(webkit-)?backdrop-filter:blur\([\d.]+px\)', '', nodes[k])
    under = '<x-b style="left:0;top:0;width:390px;height:844px;filter:blur(%spx)">%s</x-b>' % (px, ''.join(nodes[:k]))
    open(path, 'w').write(pre + '<div class="v46">' + under + ''.join(nodes[k:]) + '</div></div></div>' + post)
    print('flattened', path, px)
