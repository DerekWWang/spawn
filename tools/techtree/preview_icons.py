"""Contact sheet of hand-drawn icons and block faces, to look at before writing them into the mod.

    python tools/techtree/preview_icons.py icons_machines out.png     one tech-tree module (tools/techtree/icons_*.py)
    python tools/techtree/preview_icons.py art_tools out.png          one survival module (tools/survival_art/art_*.py)
    python tools/techtree/preview_icons.py all out.png                every tech-tree drawing

Each drawing is shown eight times its size on a mid grey and, beside it, at true size on the three inventory greys.
A block face is also shown repeated three by three, to judge how it tiles.
"""
import importlib
import os
import sys

from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(os.path.dirname(HERE), 'survival_art'))
import pixel  # noqa: E402

which, out = sys.argv[1], sys.argv[2]
if which == 'all':
    pixel.load_all()
else:
    importlib.import_module(which)
entries = [(k, pixel.draw(pixel.ICONS, k)) for k in pixel.ICONS] + [(k + ' tile', pixel.draw(pixel.TILES, k)) for k in pixel.TILES]
entries += [(k + ' front', pixel.draw(pixel.FRONTS, k, False)) for k in pixel.FRONTS] + [(k + ' lit', pixel.draw(pixel.FRONTS, k, True)) for k in pixel.FRONTS]
S, W, H, COLS = 8, 16 * 8 + 28, 16 * 8 + 16, 8
rows = (len(entries) + COLS - 1) // COLS
sheet = Image.new('RGB', (COLS * W, rows * H), (58, 58, 66))
d = ImageDraw.Draw(sheet)
for i, (name, img) in enumerate(entries):
    x, y = (i % COLS) * W, (i // COLS) * H
    d.rectangle([x + 2, y + 2, x + 16 * S + 1, y + 16 * S + 1], fill=(110, 110, 118))
    big = img.resize((16 * S, 16 * S), Image.NEAREST)
    sheet.paste(big, (x + 2, y + 2), big)
    for j, bg in enumerate(((139, 139, 139), (198, 198, 198), (40, 40, 48))):
        d.rectangle([x + 16 * S + 5, y + 4 + j * 22, x + 16 * S + 24, y + 23 + j * 22], fill=bg)
        sheet.paste(img, (x + 16 * S + 7, y + 6 + j * 22), img)
    if name.endswith(' tile'):
        nine = Image.new('RGBA', (48, 48), (0, 0, 0, 0))
        for a in range(3):
            for b in range(3):
                nine.paste(img, (a * 16, b * 16), img)
        nine = nine.resize((24, 24), Image.NEAREST)
        sheet.paste(nine, (x + 16 * S + 3, y + 74), nine)
    d.text((x + 3, y + 16 * S + 3), name[:26], fill=(235, 235, 235))
sheet.save(out)
print(len(entries), 'drawings ->', out)
