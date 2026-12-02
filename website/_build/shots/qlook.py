"""Port of ~/quanta/src/design.ts look() with Quanta's own (Phosphor) icons, for the website harness."""
import base64, re, os
from config import QUI, ICON_THEME_TS
PALETTE = {
 'light': {"bg-1": "#EEEBF8", "bg-2": "#E4E7F8", "bg-3": "#EFE7F4", "base": "#EAE9F7",
    "surface": "#FFFFFF", "fill": "rgb(21 18 29 / .05)", "edge": "rgb(21 18 29 / .09)",
    "ink": "#15121D", "soft": "#565169", "faint": "#817B94",
    "hover": "rgb(21 18 29 / .05)", "press": "rgb(21 18 29 / .10)",
    "shadow-1": "0 1px 1px rgb(21 18 29 / .04), 0 8px 24px rgb(21 18 29 / .08)",
    "glass": "rgb(255 255 255 / .94)", "glass-edge": "rgb(21 18 29 / .09)",
    "shadow-glass": "0 1px 0 rgb(255 255 255 / .8) inset, 0 16px 40px rgb(30 24 60 / .20), 0 4px 12px rgb(30 24 60 / .08)",
    "shadow-note": "0 1px 0 rgb(255 255 255 / .8) inset, 0 3px 8px rgb(30 24 60 / .16)",
    "danger": "#E5484D", "danger-press": "#C33D41"},
 'dark': {"bg-1": "#120F1D", "bg-2": "#0B0D18", "bg-3": "#140E1B", "base": "#0E0D19",
    "surface": "#17141F", "fill": "rgb(255 255 255 / .06)", "edge": "rgb(255 255 255 / .08)",
    "ink": "#F2EFF8", "soft": "#B9B2CA", "faint": "#8E879F",
    "hover": "rgb(255 255 255 / .06)", "press": "rgb(255 255 255 / .12)",
    "shadow-1": "0 1px 1px rgb(0 0 0 / .3), 0 8px 24px rgb(0 0 0 / .35)",
    "glass": "rgb(30 26 44 / .96)", "glass-edge": "rgb(255 255 255 / .08)",
    "shadow-glass": "0 1px 0 rgb(255 255 255 / .08) inset, 0 16px 40px rgb(0 0 0 / .55), 0 4px 12px rgb(0 0 0 / .3)",
    "shadow-note": "0 1px 0 rgb(255 255 255 / .08) inset, 0 3px 8px rgb(0 0 0 / .45)",
    "danger": "#E5484D", "danger-press": "#C33D41"}}
SHAPE = {"r-xs": "6px", "r-sm": "11px", "r-md": "12px", "r-lg": "16px", "r-xl": "20px", "r-pill": "999px",
  "sp-1": "2px", "sp-2": "4px", "sp-3": "6px", "sp-4": "8px", "sp-5": "10px", "sp-6": "12px", "sp-7": "16px", "sp-8": "20px"}
TYPE = {"fs-xs": 11, "fs-sm": 12, "fs-md": 13, "fs-menu": 13.5, "fs-lg": 14}
M = dict(strip=48, tab=34, toolbar=50, field=38, button=34, inset=8, row=38, bmbar=32)
ACCENT = '#3B63F0'
def _icons():
    src = open(ICON_THEME_TS).read()
    body = re.search(r'export const ICONS[^{]*\{(.*?)\n\};', src, re.S).group(1)
    out = {}
    for k, f in re.findall(r'"?([\w-]+)"?\s*:\s*\[\s*(?:"[^"]*"|null)\s*,\s*"([^"]+)"\s*\]', body):
        p = f'{QUI}/icons/phosphor/{f}.svg'
        if os.path.exists(p):
            out[k] = 'data:image/svg+xml;base64,' + base64.b64encode(open(p, 'rb').read()).decode()
    return out
ICONS = _icons()
FILL_KEYS = ["menu", "download", "camera", "star", "sidebar", "split", "search", "lock", "shield", "general", "appearance",
  "reading", "keyboard", "performance", "about", "bookmark", "folder", "queue", "recent", "calendar"]
def look(scheme):
    v = {}
    for k, x in PALETTE[scheme].items(): v['--' + k] = x
    for k, x in SHAPE.items(): v['--' + k] = x
    v['--accent'] = ACCENT
    v['--font-ui'] = '"Geist", system-ui, sans-serif'
    v['--font-mono'] = 'ui-monospace, "Geist Mono", monospace'
    v['--text-scale'] = '1'; v['--font-weight'] = '400'
    v['--icon-size'] = '16px'; v['--icon-size-bar'] = '18px'
    for k, x in TYPE.items(): v['--' + k] = f'{x}px'
    v.update({'--strip-h': '48px', '--tab-h': '34px', '--toolbar-h': '50px', '--bmbar-h': '0px', '--field-h': '38px',
              '--btn': '34px', '--inset': '8px', '--sidebar-w': '262px', '--row-h': '38px'})
    for k, u in ICONS.items(): v['--icon-' + k] = f'url("{u}")'
    for k in FILL_KEYS:
        if k in ICONS: v['--icon-fill-' + k] = f'url("{ICONS[k]}")'
    return dict(scheme=scheme, density='default', accent=ACCENT, active='filled', icons=dict(theme='', fromTheme=[]),
                fonts=dict(ui='Geist', mono='Geist Mono', scale=1), vars=v)
