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
SITE = 'https://quantasoftware.github.io/'
REPO = ORG + '/quantasoftware.github.io'
VERSION = '2.0 early preview'                       # the desktop .deb on the releases page
VERSION_BN = '2.0 আর্লি প্রিভিউ'
NOINDEX = True                                      # pre-launch: set False on launch day
BANGLA = False                                      # Bangla pages are kept in _build/pages/bn/ but not built until reviewed

HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE.parent
SRC = HERE / 'src'
PARTS = HERE / 'parts'


def uri(name, mime):
    return f"data:{mime};base64," + base64.b64encode((SRC / name).read_bytes()).decode()


def svg(d, extra=''):
    return f'<svg viewBox="0 0 24 24" aria-hidden="true"{extra}>{d}</svg>'


EXMARK = ('<svg class="exmark" viewBox="0 0 24 24" aria-hidden="true"><path class="arcs" d="M2.335 7.181A10.800 10.800 0 0 1 21.665 7.181'
          'L19.868 8.077A8.792 8.792 0 0 0 4.132 8.077ZM22.049 15.958A10.800 10.800 0 0 1 1.951 15.958L3.820 15.222A8.792 8.792 0 0 0 20.180 15.222Z"/>'
          '<circle class="core" cx="12" cy="12" r="4.405"/></svg>')

# small line icons for the feature cards (24px grid, drawn with the card's colour)
ICONS = {
    'sleep': '<path d="M20 14.5A8 8 0 0 1 9.5 4a8 8 0 1 0 10.5 10.5z"/>',
    'tabs': '<path d="M3 9h7l2-3h9v13H3z"/><path d="M3 9v10"/>',
    'shield': '<path d="M12 3l8 3v6c0 5-3.5 8.5-8 9.5-4.5-1-8-4.5-8-9.5V6z"/><path d="M8.5 12l2.5 2.5 4.5-5"/>',
    'popup': '<rect x="3" y="4" width="18" height="16" rx="3"/><path d="M3 9h18M10 13l4 4M14 13l-4 4"/>',
    'palette': '<path d="M12 3a9 9 0 1 0 0 18c1.2 0 2-.8 2-2 0-1.4-1.2-1.6-1.2-3s1-2 2.4-2H18a3 3 0 0 0 3-3c0-4.4-4-8-9-8z"/><circle cx="7.5" cy="11" r="1"/><circle cx="10" cy="7" r="1"/><circle cx="15" cy="7" r="1"/>',
    'undo': '<path d="M9 14L4 9l5-5"/><path d="M4 9h10a6 6 0 0 1 0 12h-3"/>',
    'grid': '<rect x="3.5" y="3.5" width="7" height="7" rx="2"/><rect x="13.5" y="3.5" width="7" height="7" rx="2"/><rect x="3.5" y="13.5" width="7" height="7" rx="2"/><rect x="13.5" y="13.5" width="7" height="7" rx="2"/>',
    'private': '<path d="M3 13c0-4 4-6.5 9-6.5s9 2.5 9 6.5"/><circle cx="8" cy="15.5" r="3"/><circle cx="16" cy="15.5" r="3"/><path d="M11 15.5h2"/>',
    'bars': '<rect x="5" y="2.5" width="14" height="19" rx="3"/><path d="M8 6h8M8 18h8"/>',
    'lock': '<rect x="5" y="10.5" width="14" height="10" rx="2.5"/><path d="M8 10.5V8a4 4 0 0 1 8 0v2.5"/>',
    'link': '<path d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1"/><path d="M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1"/>',
    'trash': '<path d="M4 7h16M9 7V4.5h6V7M6 7l1 13h10l1-13"/>',
    'access': '<circle cx="12" cy="4.5" r="1.8"/><path d="M5 8.5l7 1.5 7-1.5M12 10v4.5l-3 6M12 14.5l3 6"/>',
    'find': '<circle cx="11" cy="11" r="6.5"/><path d="M20 20l-4.3-4.3"/>',
    'book': '<path d="M4 5.5c3-1.5 5.5-1.5 8 0v14c-2.5-1.5-5-1.5-8 0z"/><path d="M12 5.5c2.5-1.5 5-1.5 8 0v14c-3-1.5-5.5-1.5-8 0"/>',
    'pen': '<path d="M14.5 4.5l5 5L9 20H4v-5z"/><path d="M12.5 6.5l5 5"/>',
    'sign': '<path d="M3 19c2-3 4-9 6-9s-1 8 1.5 8 3-5 5-5 1 3 2.5 3H21"/>',
    'pages': '<rect x="4" y="3.5" width="10" height="13" rx="2"/><path d="M10 7.5h8.5a1.5 1.5 0 0 1 1.5 1.5v10a1.5 1.5 0 0 1-1.5 1.5H11a1.5 1.5 0 0 1-1.5-1.5"/>',
    'merge': '<path d="M6 3v5a6 6 0 0 0 6 6 6 6 0 0 0 6-6V3M12 14v7M8.5 17.5L12 21l3.5-3.5"/>',
    'compress': '<path d="M8 3v5H3M16 3v5h5M8 21v-5H3M16 21v-5h5"/>',
    'image': '<rect x="3.5" y="4.5" width="17" height="15" rx="3"/><circle cx="9" cy="10" r="1.8"/><path d="M20 16l-5-5-8 8"/>',
    'home': '<path d="M4 10.5L12 4l8 6.5V20H4z"/><path d="M10 20v-5h4v5"/>',
    'corners': '<path d="M4 9V5.5A1.5 1.5 0 0 1 5.5 4H9M15 4h3.5A1.5 1.5 0 0 1 20 5.5V9M20 15v3.5a1.5 1.5 0 0 1-1.5 1.5H15M9 20H5.5A1.5 1.5 0 0 1 4 18.5V15"/><rect x="8.5" y="8.5" width="7" height="7" rx="1.5"/>',
    'kinds': '<rect x="3.5" y="5" width="7.5" height="10" rx="1.5"/><rect x="13" y="5" width="7.5" height="10" rx="1.5"/><path d="M6 19h12"/>',
    'crop': '<path d="M7 3v13a1 1 0 0 0 1 1h13"/><path d="M3 7h13a1 1 0 0 1 1 1v13"/>',
    'text': '<path d="M5 6V4.5h14V6M12 4.5v15M9 19.5h6"/>',
    'save': '<path d="M12 4v11M7.5 10.5L12 15l4.5-4.5M5 19.5h14"/>',
    'phone': '<rect x="6" y="2.5" width="12" height="19" rx="3"/><path d="M11 18h2"/>',
    'chip': '<rect x="6.5" y="6.5" width="11" height="11" rx="2"/><path d="M9.5 3v3.5M14.5 3v3.5M9.5 17.5V21M14.5 17.5V21M3 9.5h3.5M3 14.5h3.5M17.5 9.5H21M17.5 14.5H21"/>',
    'eye': '<path d="M2.5 12S6 5.5 12 5.5 21.5 12 21.5 12 18 18.5 12 18.5 2.5 12 2.5 12z"/><circle cx="12" cy="12" r="2.8"/>',
    'quote': '<path d="M5 5.5h14v10H11l-4 3.5v-3.5H5z"/><path d="M9 10h6"/>',
    'nosave': '<path d="M4 4l16 16"/><path d="M8 4.5h8.5L19.5 7.5V16M19 19.5H5V5"/>',
    'bulb': '<path d="M9 18h6M10 21h4"/><path d="M12 3a6 6 0 0 0-3.5 10.9c.6.5 1 1.2 1 2V16h5v-.1c0-.8.4-1.5 1-2A6 6 0 0 0 12 3z"/>',
    'mic': '<rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5.5 11a6.5 6.5 0 0 0 13 0M12 17.5V21"/>',
    'hand': '<path d="M8 11V5.5a1.5 1.5 0 0 1 3 0V11M11 10V4a1.5 1.5 0 0 1 3 0v6M14 10V5.5a1.5 1.5 0 0 1 3 0V13c0 4-2.5 7.5-6.5 7.5-2.5 0-4-1.5-5.5-3.5l-2-3a1.5 1.5 0 0 1 2.5-1.7L8 14"/>',
    'engine': '<circle cx="12" cy="12" r="8.5"/><path d="M3.5 12h17M12 3.5c2.5 2.5 3.5 5.5 3.5 8.5s-1 6-3.5 8.5M12 3.5C9.5 6 8.5 9 8.5 12s1 6 3.5 8.5"/>',
}

YES = svg('<path d="M5 12.5l4.5 4.5L19 7.5"/>')
NO = svg('<path d="M7 7l10 10M17 7L7 17"/>')
CLOCK = svg('<circle cx="12" cy="12" r="8.5"/><path d="M12 7.5V12l3 2"/>')
ARROW = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" '
         'stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>')
DOWNLOAD_ICON = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" '
                 'stroke-linejoin="round" aria-hidden="true"><path d="M12 3v12M7 10l5 5 5-5M5 21h14"/></svg>')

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
    '{{S_QUANTA}}': uri('mark-quanta-sm.webp', 'image/webp'),
    '{{S_PDF}}': uri('mark-pdf-sm.webp', 'image/webp'),
    '{{S_PDF_D}}': uri('mark-pdfDark-sm.webp', 'image/webp'),
    '{{S_SCAN}}': uri('mark-scan-sm.webp', 'image/webp'),
    '{{S_SCAN_D}}': uri('mark-scanDark-sm.webp', 'image/webp'),
    '{{EXMARK}}': EXMARK,
    '{{CHEV}}': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 9l6 6 6-6"/></svg>',
    '{{Y}}': YES, '{{N}}': NO, '{{CLOCK}}': CLOCK, '{{ARROW}}': ARROW, '{{DL}}': DOWNLOAD_ICON,
    '{{SITE}}': SITE, '{{REPO}}': REPO, '{{VERSION}}': VERSION, '{{VERSION_BN}}': VERSION_BN,
}
# extra icons used inside the drawn app screens (24px grid, outline)
ICONS.update({
    'back': '<path d="M19 12H5M11 6l-6 6 6 6"/>',
    'dots': '<circle cx="12" cy="5" r="1.2"/><circle cx="12" cy="12" r="1.2"/><circle cx="12" cy="19" r="1.2"/>',
    'plus': '<path d="M12 5v14M5 12h14"/>',
    'share': '<circle cx="18" cy="5.5" r="2.5"/><circle cx="6" cy="12" r="2.5"/><circle cx="18" cy="18.5" r="2.5"/><path d="M8.2 10.8l7.6-4M8.2 13.2l7.6 4"/>',
    'bookmark': '<path d="M6.5 3.5h11v17l-5.5-4-5.5 4z"/>',
    'x': '<path d="M6 6l12 12M18 6L6 18"/>',
    'chev': '<path d="M9 6l6 6-6 6"/>',
    'chevl': '<path d="M15 6l-6 6 6 6"/>',
    'chevd': '<path d="M6 9l6 6 6-6"/>',
    'chevu': '<path d="M6 15l6-6 6 6"/>',
    'highlight': '<path d="M14 4l6 6-8 8H6v-6z"/><path d="M4 21h16"/>',
    'underline': '<path d="M7 4v7a5 5 0 0 0 10 0V4M5 20h14"/>',
    'strike': '<path d="M16.5 6.5C15.5 5 14 4.5 12 4.5c-2.6 0-4.5 1.4-4.5 3.4 0 1.7 1.2 2.6 3.2 3.1M4 12h16M8 16.5c.8 1.6 2.4 3 4.5 3 2.7 0 4.5-1.5 4.5-3.6"/>',
    'comment': '<path d="M5 5.5h14v10H11l-4 3.5v-3.5H5z"/><path d="M9 9.5h6M9 12.5h4"/>',
    'gallery': '<rect x="3.5" y="4.5" width="17" height="15" rx="3"/><circle cx="9" cy="10" r="1.8"/><path d="M20 16l-5-5-8 8"/>',
    'flashoff': '<path d="M13 3L5 13h6l-1 8 4.5-5.5M15.5 12.5L19 9h-5M3 3l18 18"/>',
    'retake': '<rect x="3.5" y="6.5" width="17" height="13" rx="3"/><path d="M8.5 6.5l1.5-2.5h4l1.5 2.5"/><circle cx="12" cy="13" r="3.5"/>',
    'rotate': '<path d="M20 12a8 8 0 1 1-2.3-5.7M20 4v5h-5"/>',
    'filter': '<circle cx="12" cy="12" r="8.5"/><path d="M12 3.5v17M12 7.5l4.5 4.5M12 12.5l4.5 4.5"/>',
    'send': '<path d="M12 19V5M6 11l6-6 6 6"/>',
    'history': '<path d="M3.5 12a8.5 8.5 0 1 0 2.5-6M3.5 4.5v4h4"/><path d="M12 7.5V12l3 2"/>',
    'gear': '<circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.6 1.6 0 0 0 .3 1.8l.1.1a2 2 0 1 1-2.8 2.8l-.1-.1a1.6 1.6 0 0 0-1.8-.3 1.6 1.6 0 0 0-1 1.5V21a2 2 0 0 1-4 0v-.1a1.6 1.6 0 0 0-1-1.5 1.6 1.6 0 0 0-1.8.3l-.1.1a2 2 0 1 1-2.8-2.8l.1-.1a1.6 1.6 0 0 0 .3-1.8 1.6 1.6 0 0 0-1.5-1H3a2 2 0 0 1 0-4h.1a1.6 1.6 0 0 0 1.5-1 1.6 1.6 0 0 0-.3-1.8l-.1-.1a2 2 0 1 1 2.8-2.8l.1.1a1.6 1.6 0 0 0 1.8.3H9a1.6 1.6 0 0 0 1-1.5V3a2 2 0 0 1 4 0v.1a1.6 1.6 0 0 0 1 1.5 1.6 1.6 0 0 0 1.8-.3l.1-.1a2 2 0 1 1 2.8 2.8l-.1.1a1.6 1.6 0 0 0-.3 1.8V9a1.6 1.6 0 0 0 1.5 1H21a2 2 0 0 1 0 4h-.1a1.6 1.6 0 0 0-1.5 1z"/>',
    'doc': '<path d="M6 3.5h8l4 4v13H6z"/><path d="M14 3.5v4h4M9 12h6M9 15.5h6"/>',
    'folder': '<path d="M3.5 7a2 2 0 0 1 2-2H10l2 2.5h6.5a2 2 0 0 1 2 2V17a2 2 0 0 1-2 2h-13a2 2 0 0 1-2-2z"/>',
    'docplus': '<path d="M6 3.5h8l4 4v13H6z"/><path d="M12 10.5v6M9 13.5h6"/>',
    'organise': '<rect x="3.5" y="3.5" width="7" height="9" rx="1.5"/><rect x="13.5" y="3.5" width="7" height="9" rx="1.5"/><path d="M7 16v4.5M17 16v4.5M4.5 18.5L7 21l2.5-2.5M14.5 18.5L17 21l2.5-2.5"/>',
    'check': '<path d="M5 12.5l4.5 4.5L19 7.5"/>',
    'block': '<circle cx="12" cy="12" r="8.5"/><path d="M6 6l12 12"/>',
    'ext': '<path d="M14 4.5h5.5V10M19.5 4.5L11 13M17 14v4.5a1.5 1.5 0 0 1-1.5 1.5h-10A1.5 1.5 0 0 1 4 18.5v-10A1.5 1.5 0 0 1 5.5 7H10"/>',
    'tabsq': '<rect x="5" y="5" width="14" height="14" rx="3"/>',
    'reader': '<path d="M5 5.5h14M5 9.5h14M5 13.5h9M5 17.5h11"/>',
    'pagesicon': '<rect x="7" y="3.5" width="12" height="15" rx="2"/><path d="M4.5 7v12a2 2 0 0 0 2 2h9"/>',
    'cookie': '<path d="M20.5 12.5A8.5 8.5 0 1 1 11.5 3.5a3 3 0 0 0 3.5 3.5 3 3 0 0 0 5.5 5.5z"/><circle cx="9" cy="10" r=".8"/><circle cx="14" cy="15" r=".8"/><circle cx="9" cy="15.5" r=".8"/>',
    'pin': '<path d="M12 21s7-6.2 7-11.5a7 7 0 0 0-14 0C5 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
    'mono': '<path d="M5 5h14v14H5z"/>',
    'quit': '<rect x="3.5" y="5" width="11" height="14" rx="2"/><path d="M18 9l3 3-3 3M21 12h-9"/>',
    'image2': '<rect x="3.5" y="4.5" width="17" height="15" rx="3"/><path d="M20 16l-5-5-8 8"/>',
    'star': '<path d="M12 3.5l2.6 5.3 5.9.9-4.3 4.1 1 5.8L12 16.9l-5.2 2.7 1-5.8L3.5 9.7l5.9-.9z"/>',
    'sig': '<path d="M3 17c2-3 4-9 6-9s-1 8 1.5 8 3-5 5-5 1 3 2.5 3H21"/>',
    'textedit': '<path d="M4 7V5h11v2M9.5 5v12M7 17h5M15 14l4-4 2 2-4 4h-2z"/>',
    'grid4': '<rect x="4" y="4" width="7" height="7" rx="1.5"/><rect x="13" y="4" width="7" height="7" rx="1.5"/><rect x="4" y="13" width="7" height="7" rx="1.5"/><rect x="13" y="13" width="7" height="7" rx="1.5"/>',
    'lockfill': '<rect x="5" y="10.5" width="14" height="10" rx="2.5"/><path d="M8 10.5V8a4 4 0 0 1 8 0v2.5"/>',
})
VALUES.update({'{{I_' + k + '}}': svg(v) for k, v in ICONS.items()})
# drawn app screens: _build/parts/art/<name>.html becomes {{ART_<name>}}
for art in sorted((HERE / 'parts' / 'art').glob('*.html')):
    VALUES['{{ART_' + art.stem + '}}'] = art.read_text().rstrip()


# ---------- pages: (file, title, description, social title) per language ----------
PAGES = {
    'en': [
        ('index.html', 'Quanta — the independent browser, with PDF, Scan and Exciton built in',
         'Quanta is a free, independent browser for Linux, with Android coming soon. Nothing about you leaves your device, '
         'and PDF tools, a document scanner and the Exciton assistant are built right in.',
         "Quanta — browse freely, keep what's yours"),
        ('linux.html', 'Quanta for Linux — made for your desktop',
         'Quanta 2.0 for Ubuntu and other Debian-based systems: tabs that rest, your rules for every site, pop-ups only '
         'when you click, and a look that follows GNOME.', 'Quanta for Linux'),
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
        ('download.html', 'Download Quanta — find the Quanta that fits you',
         'Get Quanta for Linux today. Quanta for Android is coming soon, with Quanta PDF, Quanta Scan and Exciton '
         'built in.', 'Download Quanta'),
        ('whats-new.html', "What's new in Quanta",
         'The highlights of each Quanta release, in plain words.', "What's new in Quanta"),
        ('help.html', 'Quanta help — how can we help?',
         'Common tasks for Quanta for Linux, Quanta for Android and Quanta PDF, and answers to general questions.',
         'Quanta help'),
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
if not BANGLA:
    PAGES = {'en': PAGES['en']}

# ---------- link-preview images per product (assets/og-<key>[.bn].png) ----------
# JPEG, so previews stay small enough for WhatsApp and Messenger.
# Regenerate after changing these or the drawn screens:  QUANTA_OG=1 python3 _build/build.py
OG = {
    'linux': dict(bg='#0B1030', glow='rgba(67,97,238,.55)', glow2='rgba(123,63,242,.40)', mark='<img src="{{M_QUANTA}}" alt="">',
                  art='<div class="dkw" style="--s:.7">{{ART_desk-tabs}}</div>', desk=True,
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
               about='The independent browser, with PDF, Scan and Exciton built in. Free software, made in the open.',
               language='Language', products='Products', helpcol='Help', helpcentre='Help centre',
               requirements='System requirements', bug='Report a bug', security='Report a security issue',
               project='Project', whatsnew="What's new", source='Source code', licence='Licence',
               privacy='Privacy notice', copyright='&copy; 2026 the Quanta contributors. Free software under GPL-3.0.',
               nocookies='This site sets no cookies and runs no analytics.',
               why='Why Quanta', resources='Resources', menu='Menu',
               m_linux='Available now for Ubuntu and Debian', m_android='Private by default, coming soon',
               m_pdf='Read, mark up and sign PDFs', m_scan='Paper in, clean PDF out', m_exciton='An assistant that answers to you',
               m_download='Find the Quanta that fits you',
               w_privacy='Privacy by design', w_privacy_d='Nothing about you leaves your device',
               w_builtin='Built in', w_builtin_d='PDF, Scan and Exciton inside Quanta',
               w_compare='Compare', w_compare_d='Quanta next to Firefox, Chrome and Brave',
               r_help_d='Common tasks and answers', r_new_d='Highlights of each release',
               r_privacy_d='What the apps and this site collect', r_source_d='Quanta is free and open source'),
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
               m_pdf='PDF পড়ুন, দাগ দিন, সই করুন', m_scan='কাগজ থেকে পরিষ্কার PDF', m_exciton='যে সহকারী আপনার কথা শোনে',
               m_download='আপনার জন্য ঠিক যে Quanta',
               w_privacy='নকশাতেই গোপনীয়তা', w_privacy_d='আপনার কোনো তথ্য ডিভাইসের বাইরে যায় না',
               w_builtin='ভেতরেই সব', w_builtin_d='Quanta-র ভেতরেই PDF, Scan আর Exciton',
               w_compare='তুলনা', w_compare_d='Firefox, Chrome আর Brave-এর পাশে Quanta',
               r_help_d='সাধারণ কাজ আর উত্তর', r_new_d='প্রতিটি রিলিজের মূল কথা',
               r_privacy_d='অ্যাপ আর এই সাইট কী সংগ্রহ করে', r_source_d='Quanta ফ্রি ও ওপেন সোর্স'),
}
LINK_KEYS = ['index', 'linux', 'android', 'pdf', 'scan', 'exciton', 'download', 'whatsnew', 'help', 'privacy']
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


available = {lang: {f for f, *_ in pages} for lang, pages in PAGES.items()}

layout = (PARTS / 'layout.html').read_text()
nav = (PARTS / 'nav.html').read_text()
footer = (PARTS / 'footer.html').read_text()
if len(PAGES) == 1:
    footer = re.sub(r'\s*<nav class="langs".*?</nav>', '', footer, flags=re.S)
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
    out = OUT / path
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text)
    print(f"{path:16} {len(text) // 1024:4} KB")


if not BANGLA:
    import shutil
    shutil.rmtree(OUT / 'bn', ignore_errors=True)
    for old in (OUT / 'assets').glob('og-*.bn.jpg'):
        old.unlink()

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
        for k in ['linux', 'android', 'pdf', 'scan', 'exciton', 'download', 'help', 'whatsnew']:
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
                .replace('{{NOINDEX}}', '  <meta name="robots" content="noindex, nofollow">' if NOINDEX else '')
                .replace('{{LANG}}', lang).replace('{{KEY}}', key).replace('{{ALTERNATES}}', '\n'.join(alternates))
                .replace('{{TITLE}}', title).replace('{{DESC}}', desc).replace('{{OG_TITLE}}', og)
                .replace('{{CANON}}', page_url(lang, name)).replace('{{OG_IMG}}', og_file(key, lang))
                .replace('{{JSONLD}}', jsonld if (name == 'index.html' and lang == 'en') else '')
                .replace('{{CSS}}', css).replace('{{NAV}}', page_nav).replace('{{FOOTER}}', footer)
                .replace('{{JS}}', js).replace('{{CONTENT}}', content)
                .replace('{{LANG_LINKS}}', '\n            '.join(lang_links)))
        for k, v in links.items():
            html = html.replace(k, v)
        for k, v in T.items():
            html = html.replace('{{T_' + k + '}}', v)
        html = html.replace('{{R}}', R)
        write(('' if lang == 'en' else lang + '/') + name, fill(html))

# ---------- privacy and 404 share the simple text shell ----------
shell = (HERE / 'page_template.html').read_text()
if not NOINDEX:
    shell = shell.replace('  <meta name="robots" content="noindex, nofollow">\n', '')


def text_page(name, title, desc, body, meta):
    html = shell.replace('{{TITLE}}', title).replace('{{DESC}}', desc).replace('{{BODY}}', body).replace('{{META}}', meta)
    write(name, fill(html))


text_page('privacy.html', 'Privacy notice', 'What Quanta and this website collect: nothing about you.',
          (HERE / 'pages' / 'privacy.body.html').read_text(),
          f'Last updated October 2026. Questions or corrections: <a href="{REPO}/issues">open an issue on GitHub</a>.')
text_page('404.html', 'Page not found', 'That page does not exist.', (HERE / 'pages' / '404.body.html').read_text(),
          f'If a link on this site sent you here, please <a href="{REPO}/issues">report it</a>.')

# ---------- crawler files ----------
urls = [page_url(lang, f) for lang, pages in PAGES.items() for f, *_ in pages] + [SITE + 'privacy.html']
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
      .m .exmark .arcs{fill:#E3E9F7}.m .exmark .core{fill:#3D7BFF}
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
