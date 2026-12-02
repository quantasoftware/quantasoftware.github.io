"""Where the apps are, and the little web server the tools read them through.

QUANTA_DIR (default ~/quanta) and EXCITON_DIR (default ~/exciton-app): the working trees whose own UI code is
drawn. Nothing is copied into this repository; the pictures are."""
import os, pathlib, subprocess, sys, tempfile, threading, functools, http.server, json, shutil
HERE = pathlib.Path(__file__).resolve().parent
QUANTA = pathlib.Path(os.environ.get('QUANTA_DIR', '~/quanta')).expanduser()
EXCITON = pathlib.Path(os.environ.get('EXCITON_DIR', '~/exciton-app')).expanduser()
OUT = HERE / 'out'            # full-size PNGs (not committed)
SITE_SHOTS = HERE.parent.parent / 'assets' / 'shots'
PORT = int(os.environ.get('SHOTS_PORT', '8765'))
BASE = f'http://127.0.0.1:{PORT}'
for need in (QUANTA / 'ui' / 'index.html', QUANTA / 'dashboard' / 'newtab.html', EXCITON / 'panel' / 'index.html', EXCITON / 'src' / 'core' / 'tokens.ts'):
    if not need.exists():
        sys.exit(f'Missing {need}: set QUANTA_DIR / EXCITON_DIR')
# Served root: qh/ui, qh/dashboard (Quanta), xh/panel (Exciton), as links.
ROOT = pathlib.Path(tempfile.mkdtemp(prefix='quanta-shots-'))
(ROOT / 'qh').mkdir(); (ROOT / 'xh').mkdir()
(ROOT / 'qh' / 'ui').symlink_to(QUANTA / 'ui'); (ROOT / 'qh' / 'dashboard').symlink_to(QUANTA / 'dashboard')
(ROOT / 'xh' / 'panel').symlink_to(EXCITON / 'panel')
QUI = str(QUANTA / 'ui')
ICON_THEME_TS = str(QUANTA / 'src' / 'icon-theme.ts')
def _serve():
    class Quiet(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a): pass
    h = functools.partial(Quiet, directory=str(ROOT))
    http.server.ThreadingHTTPServer(('127.0.0.1', PORT), h).serve_forever()
threading.Thread(target=_serve, daemon=True).start()
# Exciton's colour tokens (src/core/tokens.ts), compiled once with esbuild (npx fetches it if needed).
XTOKENS = ROOT / 'xtokens.js'
subprocess.run(['npx', '--yes', 'esbuild@0.24', str(EXCITON / 'src' / 'core' / 'tokens.ts'), '--format=iife', '--global-name=XT',
                f'--outfile={XTOKENS}', '--log-level=warning'], check=True)
def xlook(scheme, accent='#3b63f0'):
    js = f"eval(require('fs').readFileSync({json.dumps(str(XTOKENS))},'utf8'));process.stdout.write(JSON.stringify({{scheme:'{scheme}',vars:XT.lookVars('{scheme}','{accent}',{{family:'\"Geist\"',scale:1}})}}))"
    return json.loads(subprocess.check_output(['node', '-e', js]))
