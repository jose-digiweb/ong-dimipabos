#!/usr/bin/env python3
"""Exports the browser tab icon and the phone icon from the drawings in .impeccable/brand/icones/*.svg.
Usage: python3 .impeccable/tools/icones.py   (needs Google Chrome and ImageMagick)
Each size is drawn by the browser at its own size, never scaled down from a larger picture."""
import os, struct, subprocess, tempfile
D = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'brand', 'icones'))
CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
# drawing, size, file, keeps the see-through corners
OUT = [('icone-separador-16', 16, 'favicon-16.png', 1), ('icone-separador-32', 32, 'favicon-32.png', 1),
       ('icone-separador', 48, 'favicon-48.png', 1), ('icone-separador', 512, 'favicon-512.png', 1),
       ('icone-app', 180, 'apple-touch-180.png', 0), ('icone-app', 192, 'icone-app-192.png', 0), ('icone-app', 512, 'icone-app-512.png', 0),
       ('icone-app-android', 512, 'icone-app-android-512.png', 0)]   # the whole sun inside the 80% circle Android never cuts
with tempfile.TemporaryDirectory() as t:
    x, html, pos = 0, '', []
    for svg, s, name, _ in OUT:
        html += f'<img src="file://{D}/{svg}.svg" width="{s}" height="{s}" style="position:absolute;top:0;left:{x}px">'; pos.append(x); x += s + 16
    open(t + '/i.html', 'w').write('<!doctype html><body style="margin:0;background:transparent">' + html)
    subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--allow-file-access-from-files', '--default-background-color=00000000',
                    f'--user-data-dir={t}/u', f'--window-size={x},512', '--force-device-scale-factor=1', '--virtual-time-budget=4000',
                    f'--screenshot={t}/i.png', f'file://{t}/i.html'], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    for (svg, s, name, alpha), px in zip(OUT, pos):
        subprocess.run(['magick', t + '/i.png', '-crop', f'{s}x{s}+{px}+0', '+repage'] + ([] if alpha else ['-alpha', 'off']) + ['-strip', f'{D}/{name}'], check=True)
# favicon.ico, written here: ImageMagick stores the 16 px one with hard edges
head, body = struct.pack('<HHH', 0, 1, 3), b''
for s in (16, 32, 48):
    px = subprocess.run(['magick', f'{D}/favicon-{s}.png', '-flip', '-depth', '8', 'bgra:-'], check=True, stdout=subprocess.PIPE).stdout
    bmp = struct.pack('<IiiHHIIiiII', 40, s, s * 2, 1, 32, 0, 0, 0, 0, 0, 0) + px + bytes((s + 31) // 32 * 4 * s)
    head += struct.pack('<BBBBHHII', s, s, 0, 0, 1, 32, len(bmp), 6 + 16 * 3 + len(body)); body += bmp
open(D + '/favicon.ico', 'wb').write(head + body)
print('done', D)
