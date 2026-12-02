"""Build the Quanta website.

Pages live in _build/pages/*.html (just the content inside <main>). The shared
shell, nav, footer, styles and script are in _build/parts/ and _build/site.css.
Run:  python3 _build/build.py

Fonts, marks and the favicon are embedded in every page, so each page also
works when opened on its own. Output goes to the site folder (one level up).
"""
import base64
import pathlib
import re

# ---------- facts to keep current (one place) ----------
SITE = 'https://quantasoftware.github.io/'          # Quanta Software's GitHub organization (github.com/quantasoftware)
ORG = 'https://github.com/quantasoftware'
REPO = ORG + '/quantasoftware.github.io'              # this website's repository: issues and the security policy
KOLAPATA_APK = ORG + '/kolapata/releases/latest'     # Kolapata's APK, attached to each GitHub release
VERSION = '2.0 early preview'                       # the desktop .deb on the releases page
VERSION_BN = '2.0 আর্লি প্রিভিউ'
NOINDEX = True                                      # pre-launch: set False on launch day

HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE.parent
SRC = HERE / 'src'
PARTS = HERE / 'parts'


def uri(name, mime):
    return f"data:{mime};base64," + base64.b64encode((SRC / name).read_bytes()).decode()


def svg(d, extra=''):
    return f'<svg viewBox="0 0 24 24" aria-hidden="true"{extra}>{d}</svg>'


# Exciton's logo, v128 "The logo, matte" from the Exciton design file: thick matte arcs from azure to indigo,
# lit from the upper left, and a matte red sphere. Colours come from CSS (--exa/--exb/--exc/--exsh) so the
# light and dark versions match the design; ids are numbered per page by write().
_EXARC = ('M20.191,56.100 A40,40 0 0 1 93.922,38.803 L81.032,46.858 A24.8,24.8 0 0 0 35.509,56.100 Z '
          'M93.922,81.197 A40,40 0 0 1 20.191,63.900 L35.509,63.900 A24.8,24.8 0 0 0 81.032,73.142 Z')
EXMARK = ('<svg class="exmark" viewBox="15.556 15.556 88.889 88.889" aria-hidden="true"><defs>'
          '<linearGradient id="exh__N__" gradientUnits="userSpaceOnUse" x1="20" y1="0" x2="100" y2="0">'
          '<stop offset="0" style="stop-color:var(--exa)"/><stop offset=".5" style="stop-color:var(--exb)"/>'
          '<stop offset="1" style="stop-color:var(--exc)"/></linearGradient>'
          '<linearGradient id="exv__N__" gradientUnits="userSpaceOnUse" x1="0" y1="56" x2="0" y2="100">'
          '<stop offset="0" stop-color="#000" stop-opacity="0"/><stop offset="1" style="stop-color:#000;stop-opacity:var(--exsh)"/></linearGradient>'
          '<radialGradient id="ext__N__" gradientUnits="userSpaceOnUse" cx="60" cy="60" r="40"><stop offset=".62" stop-color="#000" stop-opacity=".16"/>'
          '<stop offset=".81" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".10"/></radialGradient>'
          '<radialGradient id="exl__N__" gradientUnits="userSpaceOnUse" cx="36" cy="32" r="44"><stop offset="0" stop-color="#fff" stop-opacity=".16"/>'
          '<stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>'
          '<radialGradient id="exs__N__" gradientUnits="userSpaceOnUse" cx="52.4" cy="51.64" r="24.32"><stop offset="0" stop-color="#FF5A66"/>'
          '<stop offset=".46" stop-color="#E61B2F"/><stop offset=".93" stop-color="#A10216"/><stop offset="1" stop-color="#85010C"/></radialGradient></defs>'
          + ''.join(f'<path d="{_EXARC}" fill="url(#ex{g}__N__)"/>' for g in 'hvtl')
          + '<circle cx="60" cy="60" r="15.2" fill="url(#exs__N__)"/></svg>')

# Lucide icons (lucide.dev, ISC licence), copied into _build/lucide/ so the build needs no network.
# Every icon on the site comes from here, by Lucide name.
LUCIDE = HERE / 'lucide'


def lucide(name):
    t = (LUCIDE / f'{name}.svg').read_text()
    return re.sub(r'\s+', ' ', t[t.index('>', t.index('<svg')) + 1:t.rindex('</svg>')]).strip()


ICON_NAMES = {
    # feature cards
    'sleep': 'moon', 'tabs': 'layers', 'shield': 'shield-check', 'popup': 'app-window', 'palette': 'palette',
    'undo': 'undo-2', 'grid': 'layout-grid', 'private': 'glasses', 'bars': 'smartphone', 'lock': 'lock',
    'link': 'link', 'trash': 'trash-2', 'access': 'accessibility', 'find': 'search', 'book': 'book-open',
    'pen': 'pen-line', 'sign': 'signature', 'pages': 'files', 'merge': 'merge', 'compress': 'shrink',
    'image': 'image', 'home': 'house', 'corners': 'scan', 'kinds': 'copy', 'crop': 'crop', 'text': 'scan-text',
    'save': 'download', 'phone': 'smartphone', 'chip': 'cpu', 'eye': 'eye', 'quote': 'message-square-quote',
    'nosave': 'ghost', 'bulb': 'lightbulb', 'mic': 'mic', 'hand': 'hand', 'engine': 'globe',
    # inside the drawn app screens
    'back': 'arrow-left', 'dots': 'ellipsis-vertical', 'plus': 'plus', 'share': 'share-2', 'bookmark': 'bookmark',
    'x': 'x', 'chev': 'chevron-right', 'chevl': 'chevron-left', 'chevd': 'chevron-down', 'chevu': 'chevron-up',
    'highlight': 'highlighter', 'underline': 'underline', 'strike': 'strikethrough', 'comment': 'message-square',
    'gallery': 'images', 'flashoff': 'zap-off', 'retake': 'camera', 'rotate': 'rotate-cw', 'filter': 'blend',
    'send': 'arrow-up', 'history': 'history', 'gear': 'settings', 'doc': 'file-text', 'folder': 'folder-open',
    'docplus': 'file-plus-2', 'organise': 'file-stack', 'check': 'check', 'block': 'ban', 'ext': 'external-link',
    'tabsq': 'square', 'reader': 'book-open-text', 'pagesicon': 'copy', 'cookie': 'cookie', 'pin': 'map-pin',
    'mono': 'square', 'quit': 'log-out', 'image2': 'image', 'star': 'star', 'sig': 'signature', 'textedit': 'type',
    'grid4': 'layout-grid', 'lockfill': 'lock', 'menu': 'menu', 'ghost': 'ghost', 'talk': 'audio-lines',
    'camera': 'camera', 'pencil': 'square-pen', 'globe': 'globe', 'sparkles': 'sparkles', 'monitor': 'monitor',
    'help': 'circle-help', 'bug': 'bug', 'lifebuoy': 'life-buoy', 'news': 'newspaper', 'rocket': 'rocket',
    'clock': 'clock', 'scanline': 'scan-line', 'filelock': 'file-lock-2', 'arrowr': 'arrow-right', 'badge': 'badge-check',
    'sliders': 'sliders-horizontal', 'filepen': 'file-pen', 'shieldplain': 'shield', 'sun': 'sun', 'moonicon': 'moon',
    'play': 'play', 'calc': 'calculator', 'copy': 'copy', 'thumbsup': 'thumbs-up', 'refresh': 'refresh-cw', 'shareios': 'share',
}
ICONS = {k: lucide(v) for k, v in ICON_NAMES.items()}

YES = svg(lucide('check'))
NO = svg(lucide('x'))
CLOCK = svg(lucide('clock'))
STROKED = ' fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"'
ARROW = svg(lucide('arrow-right'), STROKED)
DOWNLOAD_ICON = svg(lucide('download'), STROKED)

VALUES = {
    '{{F400}}': uri('geist-400.woff2', 'font/woff2'),
    '{{F600}}': uri('geist-600.woff2', 'font/woff2'),
    '{{LOGO_SM}}': uri('logo-64.webp', 'image/webp'),
    '{{FAVICON}}': uri('favicon-32.png', 'image/png'),
    '{{M_QUANTA}}': uri('mark-quanta.webp', 'image/webp'),
    '{{M_PDF}}': uri('mark-pdf.webp', 'image/webp'),
    '{{M_PDF_D}}': uri('mark-pdfDark.webp', 'image/webp'),
    '{{M_SCAN}}': uri('mark-scan.webp', 'image/webp'),
    '{{M_SCAN_D}}': uri('mark-scanDark.webp', 'image/webp'),
    '{{M_KOLAPATA}}': uri('mark-kolapata.webp', 'image/webp'),
    '{{S_KOLAPATA}}': uri('mark-kolapata-sm.webp', 'image/webp'),
    '{{S_QUANTA}}': uri('mark-quanta-sm.webp', 'image/webp'),
    '{{S_PDF}}': uri('mark-pdf-sm.webp', 'image/webp'),
    '{{S_PDF_D}}': uri('mark-pdfDark-sm.webp', 'image/webp'),
    '{{S_SCAN}}': uri('mark-scan-sm.webp', 'image/webp'),
    '{{S_SCAN_D}}': uri('mark-scanDark-sm.webp', 'image/webp'),
    '{{EXMARK}}': EXMARK,
    '{{EXORB}}': uri('exciton-orb.webp', 'image/webp'),
    # Kolapata's screens, captured in English from its design canvas (prototype v6)
    **{'{{KP_' + f.stem + '}}': uri('kp/' + f.name, 'image/webp') for f in sorted((HERE / 'src' / 'kp').glob('*.webp'))},
    '{{CHEV}}': svg(lucide('chevron-down'), STROKED),
    '{{IC_moon}}': svg(lucide('moon'), ' class="icon-moon"' + STROKED.replace('2.2', '2')),
    '{{IC_sun}}': svg(lucide('sun'), ' class="icon-sun"' + STROKED.replace('2.2', '2')),
    '{{IC_menu}}': svg(lucide('menu'), STROKED.replace('2.2', '2')),
    '{{Y}}': YES, '{{N}}': NO, '{{CLOCK}}': CLOCK, '{{ARROW}}': ARROW, '{{DL}}': DOWNLOAD_ICON,
    '{{SITE}}': SITE, '{{REPO}}': REPO, '{{ORG}}': ORG, '{{KOLAPATA_APK}}': KOLAPATA_APK, '{{VERSION}}': VERSION, '{{VERSION_BN}}': VERSION_BN,
}
VALUES.update({'{{I_' + k + '}}': svg(v) for k, v in ICONS.items()})
# Real screens of Quanta for Linux and Exciton (assets/shots/<name>-light|dark.webp): rendered from the apps' own
# UI code (~/quanta ui/, dashboard/; ~/exciton-app panel/) by tools kept outside this repository. {{SHOT_<name>}}
# becomes both pictures; the one for the site's current scheme shows (site.css .qshot), the other never loads.
for f in sorted((HERE.parent / 'assets' / 'shots').glob('*-light.webp')):
    n = f.name[:-len('-light.webp')]
    VALUES['{{SHOTURI_' + n + '}}'] = 'data:image/webp;base64,' + base64.b64encode(f.read_bytes()).decode()   # link previews only
    VALUES['{{SHOT_' + n + '}}'] = (f'<span class="qshot"><img class="l" src="assets/shots/{n}-light.webp" alt="" width="1600" height="975" loading="lazy" decoding="async">'
                                   f'<img class="d" src="assets/shots/{n}-dark.webp" alt="" width="1600" height="975" loading="lazy" decoding="async"></span>')
# "Get Kolapata on your phone" (as firefox.com's corner card): a QR code to Kolapata's install section, for people
# reading on a computer. The QR is made by _build/make_qr.py from SITE. Shown on wide screens only.
_qr = (HERE / 'src' / 'qr-kolapata.svg').read_text()
_qr = re.sub(r'<svg[^>]*>', '<svg viewBox="0 0 33 33" xmlns="http://www.w3.org/2000/svg" aria-hidden="true" shape-rendering="crispEdges">', _qr, count=1)
VALUES['{{PHONECARD}}'] = (
    '<aside class="phonecard" id="phonecard" aria-label="Get Kolapata on your phone"><details open>'
    '<summary><span class="pc-ic">{{I_phone}}</span><span class="pc-t">Get Kolapata on your phone</span><span class="pc-tg" aria-hidden="true"></span></summary>'
    '<div class="pc-body"><div class="pc-qr">' + _qr + '</div>'
    '<p>Point your phone\'s camera here to install Kolapata.</p></div></details></aside>')
# drawn app screens: _build/parts/art/<name>.html becomes {{ART_<name>}}
# every phone gets Android's status bar: the time, signal, Wi-Fi and battery
SBAR = ('<div class="sbar" aria-hidden="true"><span>9:30</span><span class="sbi">'
        + ''.join(svg(lucide(n)) for n in ('signal', 'wifi', 'battery-full')) + '</span></div>')
for art in sorted((HERE / 'parts' / 'art').glob('*.html')):
    t = art.read_text().rstrip()
    t = re.sub(r'(<div class="scr[^"]*">)', lambda m: m.group(1) + SBAR, t, count=1)
    VALUES['{{ART_' + art.stem + '}}'] = t


# ---------- pages: (file, title, description, social title) per language ----------
PAGES = {
    'en': [
        ('index.html', 'Quanta — the independent browser, with PDF, Scan and Exciton built in',
         'Quanta is an independent browser for Linux and Android, both coming soon. Nothing about you leaves your device, '
         'and PDF tools, a document scanner and the Exciton assistant are built right in.',
         "Quanta — browse freely, keep what's yours"),
        ('linux.html', 'Quanta for Linux — made for your desktop, coming soon',
         'Quanta 2.0 for Ubuntu and other Debian-based systems: tabs that rest, your rules for every site, pop-ups only '
         'when you click, and a look that follows GNOME. Coming soon.', 'Quanta for Linux'),
        ('android.html', 'Quanta for Android — private by default, coming soon',
         'Quanta for Android blocks ads and trackers with Quanta Shield, keeps private tabs private and comes with '
         'Quanta PDF built in. In testing now.', 'Quanta for Android'),
        ('pdf.html', 'Quanta PDF — read, mark up, sign and organise PDFs',
         'Quanta PDF comes built into Quanta for Android: highlight, comment, draw, fill and sign, organise, combine, '
         'split, make smaller and lock PDFs.', 'Quanta PDF'),
        ('scan.html', 'Quanta Scan — paper in, clean PDF out',
         'Quanta Scan turns paper into searchable PDFs with your phone camera, with nothing uploaded. In development.',
         'Quanta Scan'),
        ('exciton.html', 'Exciton — the assistant that answers to you',
         'Exciton is the assistant inside Quanta: private answers on your own computer, or online with your own '
         'choice of model. It reads a page only when you ask. In development.', 'Exciton'),
        ('download.html', 'Download — Quanta Software',
         'Download Kolapata for Android. Quanta for Linux and Quanta for Android are coming soon, with Quanta PDF, '
         'Quanta Scan and Exciton built in.', 'Download from Quanta Software'),
        ('kolapata.html', 'Kolapata — the mess account, clear to everyone',
         'Kolapata keeps a shared mess\'s meals, bazar, deposits and costs in one place, so every member sees the same '
         'numbers. In Bangla and English, for Android.', 'Kolapata'),
        ('whats-new.html', "What's new in Quanta",
         'The highlights of each Quanta release, in plain words.', "What's new in Quanta"),
        ('help.html', 'Quanta help — how can we help?',
         'Common tasks for Quanta for Linux, Quanta for Android, Quanta PDF and Kolapata, and answers to general questions.',
         'Quanta help'),
        ('privacy.html', 'Privacy notice — Quanta', 'What Quanta and this website collect: nothing about you.', 'Quanta privacy notice'),
        ('404.html', 'Page not found — Quanta', 'That page does not exist.', 'Page not found'),
    ],
    'bn': [
        ('index.html', 'Quanta — স্বাধীন ব্রাউজার, PDF, Scan আর Exciton ভেতরেই',
         'Quanta হলো Linux-এর জন্য একটি ফ্রি, স্বাধীন ব্রাউজার, শিগগিরই আসছে Android-এ। আপনার কোনো তথ্য আপনার '
         'ডিভাইসের বাইরে যায় না, আর PDF টুল, ডকুমেন্ট স্ক্যানার ও Exciton সহকারী থাকে ভেতরেই।',
         'Quanta — মুক্তভাবে ব্রাউজ করুন'),
        ('linux.html', 'Linux-এর জন্য Quanta — আপনার ডেস্কটপের জন্যই তৈরি',
         'Ubuntu আর অন্য Debian-ভিত্তিক সিস্টেমের জন্য Quanta 2.0: বিশ্রাম নেওয়া ট্যাব, প্রতিটি সাইটের জন্য আপনার নিয়ম, '
         'পপ-আপ শুধু ক্লিক করলে, আর GNOME-এর সঙ্গে মিলে যাওয়া চেহারা।', 'Linux-এর জন্য Quanta'),
        ('android.html', 'Android-এর জন্য Quanta — শুরু থেকেই প্রাইভেট, শিগগিরই আসছে',
         'Quanta for Android, Quanta Shield দিয়ে আটকায় বিজ্ঞাপন আর ট্র্যাকার, প্রাইভেট ট্যাব রাখে প্রাইভেট, আর ভেতরেই থাকে '
         'Quanta PDF। এখন পরীক্ষা চলছে।', 'Android-এর জন্য Quanta'),
        ('pdf.html', 'Quanta PDF — PDF পড়ুন, দাগ দিন, সই করুন, সাজান',
         'Quanta PDF আসছে Quanta for Android-এর ভেতরেই: হাইলাইট, মন্তব্য, আঁকা, পূরণ ও সই, পাতা সাজানো, জোড়া, ভাগ, '
         'ছোট করা আর PDF লক করা।', 'Quanta PDF'),
        ('scan.html', 'Quanta Scan — কাগজ ঢুকবে, পরিষ্কার PDF বেরোবে',
         'Quanta Scan ফোনের ক্যামেরা দিয়ে কাগজকে বানায় খোঁজা যায় এমন PDF, কিছুই আপলোড হয় না। তৈরি হচ্ছে।', 'Quanta Scan'),
        ('exciton.html', 'Exciton — যে সহকারী চলে আপনার কথায়',
         'Exciton হলো Quanta-র ভেতরের সহকারী: প্রাইভেট উত্তর আপনার নিজের কম্পিউটারে, বা অনলাইনে আপনার বেছে নেওয়া মডেলে। '
         'পেজ পড়ে শুধু আপনি বললে। তৈরি হচ্ছে।', 'Exciton'),
        ('download.html', 'Quanta ডাউনলোড — আপনার জন্য ঠিক যে Quanta',
         'আজই Linux-এ Quanta নিন। Quanta for Android শিগগিরই আসছে, ভেতরেই থাকবে Quanta PDF, Quanta Scan আর Exciton।',
         'Quanta ডাউনলোড'),
        ('whats-new.html', 'Quanta-তে নতুন কী',
         'প্রতিটি Quanta রিলিজের মূল কথা, সহজ ভাষায়।', 'Quanta-তে নতুন কী'),
        ('help.html', 'Quanta সাহায্য — কীভাবে সাহায্য করতে পারি?',
         'Quanta for Linux, Quanta for Android আর Quanta PDF-এর সাধারণ কাজ, আর সাধারণ প্রশ্নের উত্তর।', 'Quanta সাহায্য'),
    ],
}
LANG_NAMES = {'en': 'English', 'bn': 'বাংলা'}
# GitHub Pages serves 404.html for any missing address, at any depth, so its links must start from the
# site's root. Opened from disk the page keeps its plain relative links.
BASE_404 = ('\n  <script>if (/^https?:$/.test(location.protocol)) document.write(\'<base hr\' + \'ef="'
            + SITE.split('github.io', 1)[1] + '">\');</script>')

# ---------- link-preview images per product (assets/og-<key>[.bn].png) ----------
# JPEG, so previews stay small enough for WhatsApp and Messenger.
# Regenerate after changing these or the drawn screens:  QUANTA_OG=1 python3 _build/build.py
OG = {
    'linux': dict(bg='#0B1030', glow='rgba(67,97,238,.55)', glow2='rgba(123,63,242,.40)', mark='<img src="{{M_QUANTA}}" alt="">',
                  art='<div class="dkw" style="--s:.7"><img src="{{SHOTURI_q-read}}" alt="" style="display:block;width:630px;border-radius:12px;box-shadow:0 30px 60px -20px rgba(0,0,0,.6)"></div>', desk=True,
                  en=('Quanta for Linux', 'Made for your Linux desktop.',
                      'Tabs that rest, your rules for every site, and a look that follows GNOME.'),
                  bn=('Quanta for Linux', 'আপনার Linux ডেস্কটপের জন্যই তৈরি।',
                      'বিশ্রাম নেওয়া ট্যাব, প্রতিটি সাইটের জন্য আপনার নিয়ম, আর GNOME-এর সঙ্গে মিলে যাওয়া চেহারা।')),
    'android': dict(bg='#0B1030', glow='rgba(67,97,238,.55)', glow2='rgba(123,63,242,.40)', mark='<img src="{{M_QUANTA}}" alt="">',
                    art='<div class="phw" style="--s:.74">{{ART_android-read}}</div>',
                    en=('Quanta for Android', 'Private by default, made for one hand.',
                        'Quanta Shield, private tabs and Quanta PDF built in. Coming soon.'),
                    bn=('Quanta for Android', 'শুরু থেকেই প্রাইভেট, এক হাতে চালানোর মতো।',
                        'Quanta Shield, প্রাইভেট ট্যাব আর ভেতরেই Quanta PDF। শিগগিরই আসছে।')),
    'pdf': dict(bg='#2A0A12', glow='rgba(210,52,59,.50)', glow2='rgba(242,100,90,.28)', mark='<img src="{{M_PDF_D}}" alt="">',
                art='<div class="phw" style="--s:.74">{{ART_pdf-highlight}}</div>',
                en=('Quanta PDF', 'Everything you do with a PDF, in one place.',
                    'Read, mark up, sign and organise. Built into Quanta for Android.'),
                bn=('Quanta PDF', 'PDF নিয়ে যা যা করেন, সব এক জায়গায়।',
                    'পড়ুন, দাগ দিন, সই করুন, পাতা সাজান। আসছে Quanta for Android-এর ভেতরেই।')),
    'scan': dict(bg='#03252C', glow='rgba(14,143,160,.55)', glow2='rgba(31,193,196,.28)', mark='<img src="{{M_SCAN_D}}" alt="">',
                 art='<div class="phw" style="--s:.74">{{ART_scan-camera-found}}</div>',
                 en=('Quanta Scan', 'Paper in, clean PDF out.',
                     'Finds the page, takes the photo and makes a searchable PDF. Nothing is uploaded.'),
                 bn=('Quanta Scan', 'কাগজ ঢুকবে, পরিষ্কার PDF বেরোবে।',
                     'পাতা খুঁজে নেয়, ছবি তোলে, বানায় খোঁজা যায় এমন PDF। কিছুই আপলোড হয় না।')),
    'kolapata': dict(bg='#08301F', glow='rgba(22,141,100,.55)', glow2='rgba(143,217,179,.25)', mark='<img src="{{M_KOLAPATA}}" alt="" style="border-radius:18px">',
                     art='<div class="phw" style="--s:.74">{{ART_kp-home}}</div>',
                     en=('Kolapata · from Quanta Software', 'The mess account, clear to everyone.',
                         'Meals, bazar, deposits and costs for a shared mess, in Bangla and English.'),
                     bn=('Kolapata', 'মেসের হিসাব, সবার কাছে পরিষ্কার।', 'মিল, বাজার, জমা আর খরচ, এক জায়গায়।')),
    'exciton': dict(bg='#02183B', glow='rgba(3,90,254,.55)', glow2='rgba(61,123,255,.25)', mark='{{EXMARK}}',
                    art='<div class="phw" style="--s:.74">{{ART_exciton-answer}}</div>',
                    en=("Exciton, Quanta's assistant", 'An assistant that answers to you.',
                        'Private answers on your own device, with sources you can check.'),
                    bn=('Exciton, Quanta-র সহকারী', 'যে সহকারী চলে আপনার কথায়।',
                        'প্রাইভেট উত্তর আপনার নিজের ডিভাইসেই, যাচাই করা যায় এমন উৎসসহ।')),
}


def og_file(key, lang):
    if key not in OG:
        return 'og-image.png'
    return f'og-{key}{"" if lang == "en" else "." + lang}.jpg'

# ---------- interface strings (nav, footer, shell) ----------
STRINGS = {
    'en': dict(nav_label='Main', help='Help', theme='Switch colour theme', to_light='Switch to light theme',
               to_dark='Switch to dark theme', download='Download', skip='Skip to content',
               about='Quanta Software makes the Quanta browser, with PDF, Scan and Exciton built in, and Kolapata for shared messes.',
               language='Language', products='Products', helpcol='Help', helpcentre='Help centre',
               requirements='System requirements', bug='Report a bug', security='Report a security issue',
               project='Project', whatsnew="What's new", source='GitHub', licence='Licence',
               privacy='Privacy notice', copyright='&copy; 2026 Quanta Software.',
               nocookies='This site sets no cookies and runs no analytics.',
               why='Why Quanta', resources='Resources', menu='Menu',
               m_linux='For Ubuntu and Debian, coming soon', m_android='Private by default, coming soon',
               m_pdf='Read, mark up and sign PDFs', m_scan='Paper in, clean PDF out', m_exciton='An assistant that answers to you',
               m_download='Kolapata now, Quanta coming soon', m_kolapata='The mess account, clear to everyone',
               w_privacy='Privacy by design', w_privacy_d='Nothing about you leaves your device',
               w_builtin='Built in', w_builtin_d='PDF, Scan and Exciton inside Quanta',
               w_compare='Compare', w_compare_d='Quanta next to Firefox, Chrome and Brave',
               r_help_d='Common tasks and answers', r_new_d='Highlights of each release',
               r_privacy_d='What the apps and this site collect', r_source_d='Quanta Software on GitHub'),
    'bn': dict(nav_label='প্রধান মেনু', help='সাহায্য', theme='রঙের থিম বদলান', to_light='হালকা থিমে যান',
               to_dark='গাঢ় থিমে যান', download='ডাউনলোড', skip='মূল লেখায় যান',
               about='স্বাধীন ব্রাউজার — PDF, Scan আর Exciton ভেতরেই। ফ্রি সফটওয়্যার, খোলাখুলিভাবে তৈরি।',
               language='ভাষা', products='পণ্য', helpcol='সাহায্য', helpcentre='সাহায্য কেন্দ্র',
               requirements='সিস্টেমের চাহিদা', bug='বাগ রিপোর্ট করুন', security='নিরাপত্তা সমস্যা জানান',
               project='প্রকল্প', whatsnew='নতুন কী', source='সোর্স কোড', licence='লাইসেন্স',
               privacy='গোপনীয়তা নোটিশ', copyright='&copy; ২০২৬ Quanta-র অবদানকারীরা। GPL-3.0 লাইসেন্সের ফ্রি সফটওয়্যার।',
               nocookies='এই সাইট কোনো কুকি রাখে না, কোনো অ্যানালিটিক্সও চালায় না।',
               why='কেন Quanta', resources='রিসোর্স', menu='মেনু',
               m_linux='এখনই Ubuntu ও Debian-এর জন্য', m_android='শুরু থেকেই প্রাইভেট, শিগগিরই আসছে',
               m_pdf='PDF পড়ুন, দাগ দিন, সই করুন', m_scan='কাগজ থেকে পরিষ্কার PDF', m_kolapata='মেসের হিসাব, সবার কাছে পরিষ্কার', m_exciton='যে সহকারী আপনার কথা শোনে',
               m_download='আপনার জন্য ঠিক যে Quanta',
               w_privacy='নকশাতেই গোপনীয়তা', w_privacy_d='আপনার কোনো তথ্য ডিভাইসের বাইরে যায় না',
               w_builtin='ভেতরেই সব', w_builtin_d='Quanta-র ভেতরেই PDF, Scan আর Exciton',
               w_compare='তুলনা', w_compare_d='Firefox, Chrome আর Brave-এর পাশে Quanta',
               r_help_d='সাধারণ কাজ আর উত্তর', r_new_d='প্রতিটি রিলিজের মূল কথা',
               r_privacy_d='অ্যাপ আর এই সাইট কী সংগ্রহ করে', r_source_d='Quanta ফ্রি ও ওপেন সোর্স'),
}
LINK_KEYS = ['index', 'linux', 'android', 'pdf', 'scan', 'exciton', 'kolapata', 'download', 'whatsnew', 'help', 'privacy']
FILE_OF = {'index': 'index.html', 'whatsnew': 'whats-new.html', 'privacy': 'privacy.html'}


def file_of(key):
    return FILE_OF.get(key, key + '.html')


def href(from_lang, to_lang, file):
    """Relative link from a page in from_lang to file in to_lang ('en' lives at the root, others in /<lang>/)."""
    up = '' if from_lang == 'en' else '../'
    folder = '' if to_lang == 'en' else to_lang + '/'
    if from_lang == to_lang:
        return './' if file == 'index.html' else file
    return up + folder + ('' if file == 'index.html' else file) or './'


def page_url(lang, file):
    return SITE + ('' if lang == 'en' else lang + '/') + ('' if file == 'index.html' else file)


# The site is English only for now. The Bangla pages stay in _build/pages/bn/ for later:
# add 'bn' here to publish them again (the footer's language switch comes back with them).
BUILD_LANGS = ['en']
PAGES = {k: v for k, v in PAGES.items() if k in BUILD_LANGS}
available = {lang: {f for f, *_ in pages} for lang, pages in PAGES.items()}

layout = (PARTS / 'layout.html').read_text()
nav = (PARTS / 'nav.html').read_text()
footer = (PARTS / 'footer.html').read_text()
css = (HERE / 'site.css').read_text()
js = (PARTS / 'site.js').read_text()
jsonld = '  <script type="application/ld+json">\n' + (PARTS / 'jsonld.json').read_text() + '  </script>'


def part(name, lang):
    localised = PARTS / name.replace('.html', f'.{lang}.html')
    return (localised if lang != 'en' and localised.exists() else PARTS / name).read_text()


def fill(html):
    # a few passes, since drawn screens contain icon placeholders of their own
    for _ in range(3):
        before = html
        for key, value in VALUES.items():
            html = html.replace(key, value)
        if html == before:
            break
    left = re.findall(r'\{\{[\w-]+\}\}', html)
    assert not left, f"unfilled placeholders: {sorted(set(left))}"
    return html


def dedupe_images(html):
    """Embed each decorative image once per page: images used more than once become
    small spans that share one CSS background, instead of repeating the data."""
    imgs = re.findall(r'<img ([^>]*?)src="(data:image/[^"]+)"([^>]*)>', html)
    counts = {}
    for _, u, _ in imgs:
        counts[u] = counts.get(u, 0) + 1
    shared = [u for u, n in counts.items() if n > 1]
    if not shared:
        return html
    rules = []
    for i, u in enumerate(shared):
        rules.append(f'.du{i}{{background-image:url("{u}")}}')
        def repl(m, i=i, u=u):
            attrs = m.group(1) + m.group(3)
            if m.group(2) != u or 'alt=""' not in attrs:
                return m.group(0)
            cls = re.search(r'class="([^"]*)"', attrs)
            w = re.search(r'width="(\d+)"', attrs); h = re.search(r'height="(\d+)"', attrs)
            size = f' style="width:{w.group(1)}px;height:{h.group(1)}px"' if w and h else ''
            return f'<span class="du du{i}{(" " + cls.group(1)) if cls else ""}"{size} aria-hidden="true"></span>'
        html = re.sub(r'<img ([^>]*?)src="(data:image/[^"]+)"([^>]*)>', repl, html)
    css = '.du{display:inline-block;background:center/contain no-repeat;vertical-align:middle;flex:none}' + ''.join(rules)
    return html.replace('</style>', css + '\n  </style>', 1)


def write(path, text):
    if path.endswith('.html'):
        text = dedupe_images(text)
        n = iter(range(1, 10_000))
        text = re.sub(r'<svg class="exmark".*?</svg>', lambda m: m.group(0).replace('__N__', str(next(n))), text, flags=re.S)
    out = OUT / path
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text)
    print(f"{path:16} {len(text) // 1024:4} KB")


for lang, pages in PAGES.items():
    T = STRINGS[lang]
    R = '' if lang == 'en' else '../'
    for name, title, desc, og in pages:
        key = 'whatsnew' if name == 'whats-new.html' else name[:-5]
        # links: same-language page when it exists, otherwise the English one
        links = {}
        for k in LINK_KEYS:
            f = file_of(k)
            links['{{L_' + k + '}}'] = href(lang, lang if f in available[lang] else 'en', f)
        # language switch and alternates
        lang_links, alternates = [], []
        for other in PAGES:
            target = other if name in available[other] else other
            f = name if name in available[other] else 'index.html'
            cur = ' aria-current="true"' if other == lang else ''
            lang_links.append(f'<a href="{href(lang, other, f)}" lang="{other}" hreflang="{other}"{cur}>{LANG_NAMES[other]}</a>')
            if name in available[other]:
                alternates.append(f'  <link rel="alternate" hreflang="{other}" href="{page_url(other, name)}">')
        if len(alternates) > 1:
            alternates.append(f'  <link rel="alternate" hreflang="x-default" href="{page_url("en", name)}">')
        else:
            alternates = []

        page_nav = nav
        for k in ['linux', 'android', 'pdf', 'scan', 'exciton', 'kolapata', 'download', 'help', 'whatsnew']:
            page_nav = page_nav.replace('{{CUR_' + k + '}}', ' aria-current="page"' if k == key else '')
        src = HERE / 'pages' / ('' if lang == 'en' else lang) / name
        if lang != 'en':
            # a translation must keep the English page's structure: same ids, same drawn screens
            shape = lambda t: (sorted(re.findall(r'\sid="([^"]+)"', t)), sorted(re.findall(r'\{\{ART_[\w-]+\}\}', t)))
            assert shape(src.read_text()) == shape((HERE / 'pages' / name).read_text()), \
                f'{lang}/{name} no longer matches the English page: update the translation'
        content = (src.read_text()
                   .replace('{{INSTALL}}', part('install.html', lang))
                   .replace('{{FAQ}}', part('faq.html', lang)))
        html = (layout
                .replace('{{NOINDEX}}', ('  <meta name="robots" content="noindex, nofollow">' if NOINDEX else '')
                          + (BASE_404 if name == '404.html' else ''))
                .replace('{{LANG}}', lang).replace('{{KEY}}', key).replace('{{ALTERNATES}}', '\n'.join(alternates))
                .replace('{{TITLE}}', title).replace('{{DESC}}', desc).replace('{{OG_TITLE}}', og)
                .replace('{{CANON}}', page_url(lang, name)).replace('{{OG_IMG}}', og_file(key, lang))
                .replace('{{JSONLD}}', jsonld if (name == 'index.html' and lang == 'en') else '')
                .replace('{{CSS}}', css).replace('{{NAV}}', page_nav).replace('{{FOOTER}}', footer)
                .replace('{{JS}}', js).replace('{{CONTENT}}', content)
                .replace('{{LANGS_NAV}}', '' if len(PAGES) < 2 else
                          '          <nav class="langs" aria-label="{{T_language}}">\n            ' + svg(lucide('globe'), STROKED.replace('2.2', '1.9'))
                          + '\n            ' + '\n            '.join(lang_links) + '\n          </nav>\n'))
        for k, v in links.items():
            html = html.replace(k, v)
        for k, v in T.items():
            html = html.replace('{{T_' + k + '}}', v)
        html = html.replace('{{R}}', R)
        write(('' if lang == 'en' else lang + '/') + name, fill(html))

# ---------- crawler files ----------
urls = [page_url(lang, f) for lang, pages in PAGES.items() for f, *_ in pages if f != '404.html']
write('sitemap.xml', '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
      + ''.join(f'  <url><loc>{u}</loc></url>\n' for u in urls) + '</urlset>\n')
write('robots.txt', ("User-agent: *\nDisallow: /\n" if NOINDEX else f"User-agent: *\nAllow: /\nSitemap: {SITE}sitemap.xml\n"))

# ---------- private art board for checking the drawn screens (not shipped) ----------
import os
if os.environ.get('QUANTA_ARTBOARD'):
    arts = sorted((HERE / 'parts' / 'art').glob('*.html'))
    cells = ''.join(f'<figure style="margin:0;display:grid;gap:8px;justify-items:center"><div class="phw s55">{{{{ART_{a.stem}}}}}</div><figcaption style="font:13px Geist">{a.stem}</figcaption></figure>' for a in arts if 'desk' not in a.stem)
    desks = ''.join(f'<figure style="margin:0;display:grid;gap:8px"><div style="width:720px">{{{{ART_{a.stem}}}}}</div><figcaption style="font:13px Geist">{a.stem}</figcaption></figure>' for a in arts if 'desk' in a.stem)
    board = (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><style>{css}</style></head>'
             f'<body style="background:#ccc;padding:24px"><div style="display:flex;flex-wrap:wrap;gap:24px">{cells}</div>'
             f'<div style="display:flex;flex-wrap:wrap;gap:24px;margin-top:24px">{desks}</div></body></html>')
    out = HERE.parent.parent / '_artboard.html'
    out.write_text(fill(board.replace('{{R}}', '')))
    print('artboard written to', out)

# ---------- link-preview images (only with QUANTA_OG=1; needs Playwright) ----------
if os.environ.get('QUANTA_OG'):
    from playwright.sync_api import sync_playwright
    og_css = '''
      html,body{margin:0;width:1200px;height:630px;overflow:hidden}
      body{position:relative;background:var(--bg);color:#F4F5FF;font-family:"Geist","Noto Sans Bengali",sans-serif}
      body::before{content:"";position:absolute;inset:0;background:radial-gradient(70% 75% at 8% 0%,var(--g1),transparent 70%),radial-gradient(50% 60% at 96% 30%,var(--g2),transparent 70%)}
      .c{position:absolute;left:80px;top:76px;width:620px}
      .m img,.m .exmark{width:76px;height:76px;display:block}
      .m .exmark{--exa:#00AAFF;--exb:#0462FD;--exc:#1B06D1;--exsh:.16}
      .e{margin:30px 0 0;font-size:21px;font-weight:600;color:rgba(244,245,255,.72)}
      h1{margin:12px 0 0;font-size:58px;line-height:1.06;font-weight:600;letter-spacing:-.04em;text-wrap:balance}
      .l{margin:22px 0 0;font-size:24px;line-height:1.4;color:rgba(244,245,255,.78);max-width:560px}
      :lang(bn) h1{font-size:52px;line-height:1.3;letter-spacing:0}
      :lang(bn) .l{line-height:1.6}
      .b{position:absolute;left:80px;bottom:58px;display:flex;align-items:center;gap:12px;font-size:24px;font-weight:600}
      .b img{width:36px;height:36px}
      .a{position:absolute;right:88px;top:58px}
      .a.desk{right:-96px;top:150px}
      .a .ph,.a .dk{box-shadow:0 30px 80px rgba(0,0,0,.45)}
    '''
    assets = OUT / 'assets'
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={'width': 1200, 'height': 630})
        for key, o in OG.items():
            for lang in PAGES:
                e, t, l = o[lang]
                doc = (f'<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><style>{css}{og_css}</style></head>'
                       f'<body style="--bg:{o["bg"]};--g1:{o["glow"]};--g2:{o["glow2"]}">'
                       f'<div class="c"><div class="m">{o["mark"]}</div><p class="e">{e}</p><h1>{t}</h1><p class="l">{l}</p></div>'
                       f'<div class="b"><img src="{{{{S_QUANTA}}}}" alt="">Quanta</div>'
                       f'<div class="a{" desk" if o.get("desk") else ""}">{o["art"]}</div></body></html>')
                page.set_content(fill(doc.replace('{{R}}', '')))
                page.evaluate('document.fonts.ready')
                page.wait_for_timeout(150)
                out = assets / og_file(key, lang)
                page.screenshot(path=str(out), type='jpeg', quality=90)
                print('og image', out.name, out.stat().st_size // 1024, 'KB')
        browser.close()
