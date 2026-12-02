"""The QR code of the "Get Kolapata on your phone" card: Kolapata's install section on this site.
Run again if SITE changes (launch day):  python3 _build/make_qr.py   (needs: pip install qrcode)"""
import pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import qrcode, qrcode.image.svg
SITE = re.search(r"^SITE = '([^']+)'", (pathlib.Path(__file__).parent / 'build.py').read_text(), re.M).group(1)
url = SITE + 'kolapata.html#download'
img = qrcode.make(url, image_factory=qrcode.image.svg.SvgPathImage, box_size=10, border=0,
                  error_correction=qrcode.constants.ERROR_CORRECT_M)
svg = img.to_string(encoding='unicode')
out = pathlib.Path(__file__).parent / 'src' / 'qr-kolapata.svg'
out.write_text(svg)
print(url, '->', out, len(svg), 'bytes')
