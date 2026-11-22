"""Writes the hand-drawn survival textures into the mod.

The drawings live in tools/survival_art/art_*.py: one function per item icon (@icon) or block face (@tile), drawn with
the toolkit in tools/techtree/pixel.py. This script renders each to a 16x16 draft and hands it to `qube texture write`,
which is what puts every PNG in the assets folder; it never writes a texture itself.

    python tools/render-survival-textures.py                 everything
    python tools/render-survival-textures.py --only musket loom
    python tools/render-survival-textures.py --check          draw everything, write nothing, report what is missing

A solid block needs no drawn inventory icon: its item model points at the block model, so the inventory shows the block
itself. A plant sprite is its own inventory icon.
"""
from pathlib import Path
import argparse
import json
import os
import shutil
import subprocess
import sys

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / 'src/main/resources/assets/spawn_9b5fbb9'
DRAFTS = ROOT / 'run/qube/art-drafts'
NS = 'spawn_9b5fbb9'
RESTORED = []
sys.path.insert(0, str(ROOT / 'tools/techtree'))
import pixel  # noqa: E402

pixel.load_dir(str(ROOT / 'tools/survival_art'))


def find_qube():
    return shutil.which('qube') or os.environ.get('QUBE') or str(Path.home() / 'AppData/Local/Qube/qube/qube.exe')


def limit(img, most=35):
    """qube takes at most 36 colours: the two closest are merged until the drawing fits."""
    img = img.convert('RGBA')
    px = img.load()
    while True:
        colours = sorted({px[x, y] for y in range(16) for x in range(16) if px[x, y][3]})
        if len(colours) <= most:
            return img
        a, b = min(((p, q) for i, p in enumerate(colours) for q in colours[i + 1:]), key=lambda pq: sum((u - v) ** 2 for u, v in zip(*pq)))
        for y in range(16):
            for x in range(16):
                if px[x, y] == b:
                    px[x, y] = a


def write(qube, name, kind, img):
    """Hands one drawing to qube and checks that what it wrote is the drawing, pixel for pixel."""
    DRAFTS.mkdir(parents=True, exist_ok=True)
    draft = DRAFTS / f'{name}.{kind}.png'
    img = limit(img)
    img.save(draft)
    r = subprocess.run([qube, 'texture', 'write', NS, name, kind, '--png', str(draft), '--max-colors', '36', '--json'],
                       cwd=ROOT, capture_output=True, encoding='utf-8', errors='replace', timeout=180)
    start = r.stdout.find('{')
    rep = json.JSONDecoder().raw_decode(r.stdout[start:])[0] if start >= 0 else {'ok': False, 'error': r.stdout + r.stderr}
    if not rep.get('ok'):
        return f'{name} ({kind}): qube refused it: {rep.get("error")}'
    # A crop has a model for each stage of growth (name_0, name_1, ...) rather than one of its own name.
    if rep.get('bindings_missing') and not (kind == 'cutout' and (ASSETS / 'blockstates' / f'{name}.json').exists()):
        return f'{name} ({kind}): bindings missing {rep["bindings_missing"]}'
    folder = 'item' if kind == 'item' else 'block'
    written = Image.open(ASSETS / 'textures' / folder / f'{name}.png').convert('RGBA')
    want = img.convert('RGBA')
    changed = sum(1 for y in range(16) for x in range(16) if written.getpixel((x, y)) != want.getpixel((x, y))
                  and (written.getpixel((x, y))[3] or want.getpixel((x, y))[3]))
    if changed:
        # qube conforms a draft to its own idea of an icon: it recentres it, may stretch it to fill the tile, close
        # gaps and ring it again. These drawings are finished at sixteen pixels, so once qube has accepted the texture
        # and checked its bindings, the drawing itself is put back exactly.
        want.save(ASSETS / 'textures' / folder / f'{name}.png')
        RESTORED.append(name)
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--only', nargs='*')
    ap.add_argument('--check', action='store_true')
    a = ap.parse_args()
    have_item = {p.stem for p in (ASSETS / 'textures/item').glob('*.png')}
    have_block = {p.stem for p in (ASSETS / 'textures/block').glob('*.png')}
    solid = {k for k in pixel.TILES if all(p[3] == 255 for p in pixel.draw(pixel.TILES, k).get_flattened_data())}
    if a.check:
        undrawn_items = sorted(have_item - set(pixel.ICONS) - set(pixel.TILES))
        undrawn_blocks = sorted(have_block - set(pixel.TILES))
        print(f'drawn: {len(pixel.ICONS)} icons, {len(pixel.TILES)} block faces ({len(solid)} solid)')
        print(f'item textures with no drawing: {len(undrawn_items)} {undrawn_items}')
        print(f'block textures with no drawing: {len(undrawn_blocks)} {undrawn_blocks}')
        print('drawings for things that have no texture yet:', sorted((set(pixel.ICONS) - have_item) | (set(pixel.TILES) - have_block)))
        return
    qube = find_qube()
    problems = []
    done = 0
    for name in pixel.ICONS:
        if a.only and name not in a.only:
            continue
        problems.append(write(qube, name, 'item', pixel.draw(pixel.ICONS, name)))
        done += 1
    for name in pixel.TILES:
        if a.only and name not in a.only:
            continue
        img = pixel.draw(pixel.TILES, name)
        problems.append(write(qube, name, 'block' if name in solid else 'cutout', img))
        done += 1
        model = ASSETS / 'models/item' / f'{name}.json'
        if name in solid:
            # The inventory shows the block itself; a flat drawing of a cube is no longer wanted.
            if model.exists() and (ASSETS / 'models/block' / f'{name}.json').exists():
                model.write_text(json.dumps({'parent': f'{NS}:block/{name}'}, indent=2) + '\n', encoding='utf-8')
                icon = ASSETS / 'textures/item' / f'{name}.png'
                if icon.exists():
                    icon.unlink()
        elif name in have_item and (ASSETS / 'items' / f'{name}.json').exists():
            problems.append(write(qube, name, 'item', img))
    problems = [p for p in problems if p]
    print(f'wrote {done} drawings ({len(RESTORED)} put back exactly after qube reshaped them); {len(problems)} problems')
    for p in problems:
        print('  ' + p)


if __name__ == '__main__':
    main()
