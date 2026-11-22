"""Solid block faces of the survival half: ores, building stone, the works blocks and the machines.

Every block here shows one tile on all six faces, and the machines are several blocks of the same tile, so
each face is the thing's characteristic surface with one compact motif held inside a margin: it repeats
against copies of itself and still says what it is. Ores follow the tech tree's language (tools/techtree/
textures.py ore_block): host rock in flat patches, mineral grains lit on the upper left and sunk a pixel
into the rock, and each mineral has its own habit and layout.
"""
import math
import random

from pixel import (BLACK, BRASS, BRICK, CLAY, COPPER, DARK, DARKWOOD, FIRE, GLASS, GOLD, GREEN, IRON, PCB, RED,
                   SILICON, STEEL, STONE, WHITE, WOOD, mix, ramp, tile)

HOT = (255, 244, 190)
PLATE = ramp('#5A606B')
ENAMEL = ramp('#C4CACC')
CREAM = ramp('#CDC6AE')
TIMBER = ramp('#7A5532')
PALEWOOD = ramp('#C29A60')
SOOT = ramp('#2A2624')


# ---- helpers ---------------------------------------------------------------------------------------------

def patches(c, R, seed, cx=4, cy=4, levels=(1, 2, 2, 2, 3)):
    """Soft blotches in flat shades: value noise on a coarse lattice, wrapped so the tile repeats."""
    rnd = random.Random(seed)
    nx, ny = 16 // cx, 16 // cy
    lat = [[rnd.random() for _ in range(nx)] for _ in range(ny)]
    for y in range(16):
        for x in range(16):
            fx, fy = x / cx, y / cy
            x0, y0 = int(fx) % nx, int(fy) % ny
            tx, ty = fx - int(fx), fy - int(fy)
            tx, ty = tx * tx * (3 - 2 * tx), ty * ty * (3 - 2 * ty)
            v = (lat[y0][x0] * (1 - tx) + lat[y0][(x0 + 1) % nx] * tx) * (1 - ty) \
                + (lat[(y0 + 1) % ny][x0] * (1 - tx) + lat[(y0 + 1) % ny][(x0 + 1) % nx] * tx) * ty
            c.set(x, y, R[levels[min(len(levels) - 1, int(v * len(levels)))]])


def stamp(c, x, y, rows, key, pit=None):
    """A grain from a character grid; with pit, the rock below and right of it is darkened so it sits in."""
    cells = [(x + i, y + j, ch) for j, row in enumerate(rows) for i, ch in enumerate(row) if ch not in '. ']
    if pit is not None:
        for px, py, _ in cells:
            c.set((px + 1) % 16, py % 16, pit)
            c.set(px % 16, (py + 1) % 16, pit)
    for px, py, ch in cells:
        c.set(px % 16, py % 16, key[ch])


def gkey(S):
    return {'h': S[4], 'l': S[3], 'b': S[2], 's': S[1], 'd': S[0]}


def cube(c, x, y, n, S, pit=None, m=None):
    """A square crystal face n pixels across, lit top and left."""
    m = n if m is None else m
    rows = []
    for j in range(m):
        row = ''
        for i in range(n):
            row += 'h' if (i == 0 and j == 0) else 'l' if (j == 0 or i == 0) else 's' if (j == m - 1 or i == n - 1) else 'b'
        rows.append(row)
    stamp(c, x, y, rows, gkey(S), pit)


def disc(c, cx, cy, r, R, flat=2):
    """A flat round plate with a lit upper-left rim and a shaded lower-right rim."""
    for y in range(16):
        for x in range(16):
            d = math.hypot(x - cx, y - cy)
            if d <= r:
                s = (x - cx) + (y - cy)
                edge = d > r - 1
                c.set(x, y, R[flat] if not edge else R[4] if s < -r * .6 else R[3] if s < 0 else R[0] if s > r * .6 else R[1])


def plate(c, R=PLATE, rivets=True):
    """One iron plate: lit top and left edges, dark bottom and right, a rivet in each corner."""
    c.rect(0, 0, 15, 15, R[2])
    c.hline(0, 15, 0, R[3]); c.vline(0, 0, 15, R[3])
    c.hline(0, 15, 15, R[1]); c.vline(15, 0, 15, R[1])
    c.set(0, 0, R[4]); c.set(15, 15, R[0])
    if rivets:
        for x, y in ((2, 2), (13, 2), (2, 13), (13, 13)):
            rivet(c, x, y, R)


def rivet(c, x, y, R):
    c.set(x, y, R[4]); c.set(x, y + 1, R[0])


def panel(c, R=ENAMEL):
    """A smooth enamelled or painted casing panel with a fine joint round it."""
    c.rect(0, 0, 15, 15, R[2])
    c.hline(0, 15, 0, R[3]); c.vline(0, 0, 15, R[3])
    c.hline(0, 15, 15, R[1]); c.vline(15, 0, 15, R[1])


def planks(c, R=TIMBER, vertical=False):
    """Four boards, a seam under each and one butt joint apiece."""
    for i in range(4):
        a = i * 4
        for k, shade in enumerate((R[3], R[2], R[2], R[0])):
            if vertical:
                c.vline(a + k, 0, 15, shade)
            else:
                c.hline(0, 15, a + k, shade)
        j = 4 if i % 2 == 0 else 12
        if vertical:
            c.hline(a, a + 2, j, R[1])
        else:
            c.vline(j, a, a + 2, R[1])


def bricks(c, R, mortar, seed):
    """Stretcher bond: bricks eight by three, each its own shade, lit along the top."""
    rnd = random.Random(seed)
    shades = {}
    for y in range(16):
        row = y // 4
        for x in range(16):
            ox = (x + (row % 2) * 4) % 16
            if y % 4 == 3 or ox % 8 == 7:
                c.set(x, y, mortar)
                continue
            shade = shades.setdefault((row, ox // 8), rnd.choice((2, 2, 2, 1, 3)))
            c.set(x, y, R[min(4, shade + 1)] if y % 4 == 0 else R[shade])


def port(c, cx, cy, r, R, inner):
    """A round bolted frame with something seen through it."""
    disc(c, cx, cy, r, R)
    for y in range(16):
        for x in range(16):
            if math.hypot(x - cx, y - cy) <= r - 1:
                c.set(x, y, inner)


# ---- ores ------------------------------------------------------------------------------------------------

@tile('bauxite_ore')
def bauxite_ore(c):
    """Red earthy laterite crowded with round ochre pisoliths."""
    H = ramp('#9A4B30')
    patches(c, H, 11, levels=(1, 2, 2, 3))
    K = gkey(ramp('#D9A960'))
    big = ['.lh.', 'lbbs', 'bbss', '.sd.']
    mid = ['.h.', 'lbs', '.s.']
    for x, y in ((1, 1), (9, 6), (3, 10)):
        stamp(c, x, y, big, K, H[0])
    for x, y in ((7, 1), (12, 1), (4, 6), (13, 11), (8, 12)):
        stamp(c, x, y, mid, K, H[0])
    for x, y in ((0, 7), (11, 15)):
        stamp(c, x, y, ['lb', 'bs'], K, H[0])


@tile('borax_ore')
def borax_ore(c):
    """A tan playa crust carrying beds of white blocky crystals."""
    H = ramp('#C2A878')
    patches(c, H, 5, cx=8, cy=4, levels=(1, 2, 2, 3))
    S = ramp('#E9EEF2')
    K = {'h': (255, 255, 255), 'l': S[3], 'b': S[2], 's': S[1], 'd': S[0]}
    stamp(c, 1, 2, ['.hl..hl.', 'hlbshlbb', 'lbsdlbss', '.sd..sd.'], K, H[0])
    stamp(c, 8, 8, ['hl..hl.', 'lbshlbs', 'bsdlbsd', '....sd.'], K, H[0])
    stamp(c, 2, 12, ['hl.', 'lbs', '.sd'], K, H[0])
    stamp(c, 12, 2, ['hl', 'bs'], K, H[0])


def granite(c, R, seed):
    patches(c, R, seed, cx=2, cy=2, levels=(1, 2, 2, 3, 2))


@tile('cassiterite_ore')
def cassiterite_ore(c):
    """Pink granite with squat black-brown bipyramids, each with an adamantine glint."""
    H = ramp('#B79A8C')
    granite(c, H, 3)
    S = ramp('#4A3226')
    K = {'h': (236, 214, 190), 'l': S[3], 'b': S[2], 's': S[1], 'd': S[0]}
    shape = ['.ll.', 'lhbs', 'lbss', '.sd.', '.d..']
    small = ['.l.', 'lhs', 'bsd', '.d.']
    for x, y in ((1, 1), (10, 2), (5, 8)):
        stamp(c, x, y, shape, K, H[0])
    for x, y in ((12, 10), (1, 11)):
        stamp(c, x, y, small, K, H[0])


@tile('fluorite_ore')
def fluorite_ore(c):
    """Grey rock with purple cubes, some grown through one another."""
    H = ramp('#7F7F84')
    patches(c, H, 21)
    S = ramp('#8A52C8')
    cube(c, 1, 1, 4, S, H[0])
    cube(c, 4, 3, 3, S, H[0])
    cube(c, 10, 2, 3, S, H[0])
    cube(c, 9, 9, 4, S, H[0])
    cube(c, 3, 10, 3, S, H[0])
    cube(c, 13, 13, 2, S, H[0])


@tile('galena_ore')
def galena_ore(c):
    """Dark rock with a stepped vein of bright lead-grey cleavage cubes."""
    H = ramp('#6A6A70')
    patches(c, H, 8)
    S = ramp('#8690A6')
    S = [S[0], S[1], S[2], S[3], (240, 244, 250)]
    for x, y, n in ((0, 1, 3), (2, 3, 3), (5, 5, 4), (8, 8, 3), (10, 10, 3), (13, 12, 2)):
        cube(c, x, y, n, S, H[0])
    cube(c, 11, 2, 2, S, H[0])
    cube(c, 2, 12, 2, S, H[0])


@tile('hematite_ore')
def hematite_ore(c):
    """Rust-stained rock with kidney ore: clustered red-brown bosses with a steely shine."""
    H = ramp('#75625E')
    patches(c, H, 14)
    S = ramp('#9C3B2C')
    S = [S[0], S[1], S[2], S[3], (214, 190, 196)]
    for cx, cy, r in ((3, 3.5, 2.6), (6.5, 4.5, 2.2), (11.5, 9.5, 2.8), (8.5, 11.5, 2.2), (2.5, 12, 1.8), (13, 2.5, 1.6)):
        c.ellipse(cx + .6, cy + .6, r, r, H[0])
        c.ball(cx, cy, r, r, S)


@tile('malachite_ore')
def malachite_ore(c):
    """Pale limestone with banded green malachite: light and dark rings round each boss."""
    H = ramp('#C9BFA0')
    patches(c, H, 6, cx=8, cy=4, levels=(1, 2, 2, 3))
    S = ramp('#2FA46A')
    for cx, cy, rx, ry in ((4.5, 4.5, 3.6, 3.2), (11, 11, 3.6, 3.0)):
        c.ellipse(cx + .7, cy + .7, rx, ry, H[0])
        c.ellipse(cx, cy, rx, ry, S[1])
        c.ellipse(cx, cy, rx - 1, ry - 1, S[3])
        c.ellipse(cx, cy, rx - 2, ry - 2, S[1])
        c.set(cx - .5, cy - .5, S[4])
    for x, y in ((11, 2), (2, 11)):
        stamp(c, x, y, ['.s.', 'sls', '.s.'], gkey(S), H[0])


@tile('pyrite_ore')
def pyrite_ore(c):
    """Grey rock sown with many small brassy cubes."""
    H = ramp('#77787A')
    patches(c, H, 30)
    S = ramp('#D4B24A')
    S = [S[0], S[1], S[2], S[3], (255, 248, 200)]
    for x, y, n in ((1, 1, 3), (6, 2, 2), (11, 1, 2), (13, 5, 2), (3, 6, 2), (8, 6, 3), (1, 10, 2), (5, 11, 2),
                    (11, 10, 3), (8, 13, 2), (14, 14, 1)):
        cube(c, x, y, n, S, H[0])


@tile('tin_ore')
def tin_ore(c):
    """Stone crossed by a string of tin-white grains running up to the right."""
    H = ramp('#7C7C7E')
    patches(c, H, 17)
    S = ramp('#C9CED6')
    K = gkey([S[0], S[1], S[2], S[3], (255, 255, 255)])
    pit = (64, 46, 36)
    for x, y in ((0, 12), (5, 10), (8, 4), (12, 1)):
        stamp(c, x, y, ['..hl', 'hlbs', 'bss.'], K, pit)
    for x, y in ((10, 11), (2, 3), (14, 8)):
        stamp(c, x, y, ['hl', 'bs'], K, pit)


@tile('topaz_ore')
def topaz_ore(c):
    """Pale granite with upright golden prisms, chisel-topped."""
    H = ramp('#A9A098')
    granite(c, H, 9)
    S = ramp('#F0A630')
    K = {'h': (255, 244, 196), 'l': S[3], 'b': S[2], 's': S[1], 'd': S[0]}
    tall = ['.h', 'hl', 'lb', 'lb', 'bs', 'sd']
    short = ['.h', 'hl', 'lb', 'bs']
    for x, y in ((2, 1), (10, 3), (6, 8)):
        stamp(c, x, y, tall, K, H[0])
    for x, y in ((13, 10), (1, 10)):
        stamp(c, x, y, short, K, H[0])


@tile('wolframite_ore')
def wolframite_ore(c):
    """Milky vein quartz shot through with black blades."""
    H = ramp('#C2BEB8')
    patches(c, H, 4, levels=(1, 2, 2, 3, 3))
    S = ramp('#34302E')
    for x0, y0, x1, y1 in ((1, 5, 6, 0), (8, 6, 14, 2), (2, 13, 8, 8), (10, 14, 14, 9), (1, 8, 3, 10)):
        c.line(x0 + 1, y0 + 1, x1 + 1, y1 + 1, H[0])
        c.line(x0, y0 + 1, x1, y1 + 1, S[1])
        c.line(x0, y0, x1, y1, S[3])
        c.set(x1, y1, (190, 196, 206))


@tile('rock_salt')
def rock_salt(c):
    """Red marl holding big pale pink halite cubes."""
    H = ramp('#B4825E')
    patches(c, H, 12, cx=8, cy=4, levels=(1, 2, 2, 3))
    S = ramp('#EBC8C0')
    S = [S[0], S[1], S[2], S[3], (255, 255, 255)]
    cube(c, 1, 1, 6, S, H[0], 5)
    cube(c, 9, 3, 5, S, H[0], 4)
    cube(c, 6, 9, 6, S, H[0], 5)
    cube(c, 1, 9, 3, S, H[0])
    cube(c, 13, 11, 2, S, H[0])


@tile('tar_sand')
def tar_sand(c):
    """Sand with black lenses of bitumen lying along the bedding, glossy on top."""
    H = ramp('#D0B276')
    patches(c, H, 7, cx=8, cy=4, levels=(1, 2, 2, 3))
    S = ramp('#2E2622')
    K = {'h': (150, 130, 110), 'l': S[3], 'b': S[2], 's': S[1], 'd': S[0]}
    stamp(c, 1, 2, ['.lhhll...', 'lbbbbbbl.', '.sbbbbbbs', '...sddd..'], K)
    stamp(c, 7, 8, ['..lhll..', 'lbbbbbbl', 'sbbbbbbs', '.sdd....'], K)
    stamp(c, 0, 12, ['.lhl.', 'bbbbs', '.sd..'], K)
    stamp(c, 12, 3, ['lhl', 'sbs'], K)
    stamp(c, 3, 8, ['lh', 'sd'], K)


# ---- building stone --------------------------------------------------------------------------------------

@tile('limestone')
def limestone(c):
    """Pale and bedded: long soft bands, bedding partings, one shell."""
    R = ramp('#D0C8AC')
    patches(c, R, 2, cx=8, cy=4, levels=(2, 2, 3, 2))
    c.hline(0, 6, 4, R[1]); c.hline(7, 9, 5, R[1]); c.hline(13, 15, 4, R[1])
    c.hline(4, 13, 10, R[1]); c.hline(14, 15, 11, R[1]); c.hline(0, 2, 11, R[1])
    c.hline(0, 6, 5, R[3]); c.hline(4, 13, 11, R[3])
    c.dots([(10, 1), (11, 0), (12, 1)], R[0]); c.set(11, 1, R[4])
    c.dots([(3, 13), (4, 14), (5, 13)], R[0]); c.set(4, 13, R[4])


def veins(c, V, paths):
    for x0, y0, steps, shade in paths:
        x, y = x0, y0
        for dx, dy in steps:
            c.set(x % 16, y % 16, V[shade])
            x += dx; y += dy


@tile('marble')
def marble(c):
    """White, with grey veins wandering down across the face and joining."""
    R = ramp('#DEDEDA')
    patches(c, R, 19, cx=8, cy=8, levels=(2, 3, 3, 4))
    V = ramp('#9AA0AA')
    main = [(1, 1), (1, 0), (1, 1), (0, 1), (1, 1), (1, 0), (1, 1), (1, 1), (0, 1), (1, 1), (1, 0), (1, 1), (1, 1),
            (1, 0), (1, 1), (0, 1), (1, 1), (1, 0), (1, 1), (1, 1), (1, 0), (1, 1), (0, 1)]
    branch = [(1, -1), (1, 0), (1, -1), (1, -1), (1, 0), (1, -1), (0, -1), (1, -1)]
    fine = [(-1, 1), (0, 1), (-1, 1), (-1, 1), (0, 1), (-1, 1)]
    veins(c, V, [(0, 2, main, 2), (5, 7, branch, 3), (13, 1, fine, 3), (4, 11, fine, 3)])


@tile('polished_marble')
def polished_marble(c):
    """A honed slab: even white, one faint vein, a sheen across the corner and a fine joint."""
    R = ramp('#E6E6E4')
    c.rect(0, 0, 15, 15, R[3])
    patches(c, [R[3], R[3], R[3], R[4], R[4]], 23, cx=8, cy=8, levels=(2, 3, 3))
    V = ramp('#B4B8C0')
    veins(c, V, [(2, 14, [(1, -1), (1, 0), (1, -1), (1, -1), (1, 0), (1, -1), (1, -1), (1, 0), (1, -1), (1, -1), (1, 0)], 3)])
    veins(c, V, [(9, 12, [(1, 0), (1, 1), (1, 0), (1, 1)], 4)])
    white = (255, 255, 255)
    c.line(2, 6, 6, 2, white); c.line(2, 8, 8, 2, white); c.line(11, 13, 13, 11, white)
    c.hline(0, 15, 15, R[1]); c.vline(15, 0, 15, R[1])
    c.hline(0, 14, 0, white); c.vline(0, 0, 14, white)


@tile('marble_column')
def marble_column(c):
    """Flutes: a lit arris, then the hollow going from shadow back to light, four pixels a flute."""
    R = ramp('#DCDCD8')
    for x in range(16):
        c.vline(x, 0, 15, ((255, 255, 255), R[1], mix(R[1], R[2], .6), R[3])[x % 4])
    for x in range(16):
        if x % 4 != 1:
            c.set(x, 15, mix(c.get(x, 15), R[0], .35))


@tile('mosaic')
def mosaic(c):
    """Tesserae two pixels square: a lozenge of black, blue and red on cream, red squares at the corners."""
    cols = {'W': ramp('#E2D6B4'), 'K': ramp('#3A3A40'), 'B': ramp('#3F6FB4'), 'T': ramp('#B4523A')}
    rows = ['TWWKKWWT',
            'WWKBBKWW',
            'WKBWWBKW',
            'KBWTTWBK',
            'KBWTTWBK',
            'WKBWWBKW',
            'WWKBBKWW',
            'TWWKKWWT']
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            R = cols[ch]
            x, y = i * 2, j * 2
            c.rect(x, y, x + 1, y + 1, R[2])
            c.set(x, y, R[3]); c.set(x + 1, y + 1, R[1])


# ---- plain building and lining blocks ----------------------------------------------------------------------

@tile('chimney')
def chimney(c):
    """Sooty red brick in stretcher bond, bound with an iron strap."""
    bricks(c, ramp('#9C4A3A'), (96, 84, 76), 4)
    c.hline(0, 15, 8, IRON[3]); c.hline(0, 15, 9, IRON[2]); c.hline(0, 15, 10, IRON[0])
    c.set(11, 8, IRON[4]); c.set(11, 9, IRON[0]); c.set(12, 9, IRON[4])


@tile('firebrick')
def firebrick(c):
    """Pale yellow refractory brick, tight joints."""
    R = ramp('#DCC88C')
    bricks(c, R, (164, 150, 116), 9)
    for row in range(4):
        y = row * 4 + 2
        for x in range(16):
            if c.get(x, y) != (164, 150, 116):
                c.set(x, y, mix(c.get(x, y), R[1], .45))


@tile('lead_chamber')
def lead_chamber(c):
    """Dull blue-grey lead sheet, a burned seam running down and a lap across."""
    R = ramp('#6C727E')
    patches(c, R, 13, cx=8, cy=8, levels=(2, 2, 2, 1, 2, 2))
    c.hline(0, 15, 11, R[3]); c.hline(0, 15, 12, R[0])
    for y in range(16):
        c.set(5, y, R[4] if y % 3 == 0 else R[3])
        c.set(6, y, R[0] if y % 3 == 2 else R[1])
    c.hline(1, 3, 2, R[3]); c.hline(9, 13, 5, R[3]); c.hline(10, 12, 14, R[3])


@tile('cleanroom_panel')
def cleanroom_panel(c):
    """White enamel panel: a flush seam all round and a flush fastener in each corner."""
    R = ramp('#E3E8EA')
    c.rect(0, 0, 15, 15, R[3])
    c.hline(0, 15, 0, (255, 255, 255)); c.vline(0, 0, 15, (255, 255, 255))
    c.hline(0, 15, 15, R[1]); c.vline(15, 0, 15, R[1])
    c.hline(1, 14, 14, R[2]); c.vline(14, 1, 14, R[2])
    for x, y in ((2, 2), (12, 2), (2, 12), (12, 12)):
        c.set(x, y, R[1])
    c.line(3, 7, 7, 3, R[4]); c.line(4, 9, 9, 4, R[4])


@tile('filter_unit')
def filter_unit(c):
    """A louvred filter face in a white frame, with a running lamp."""
    R = ramp('#DDE2E4')
    L = ramp('#8CA4B8')
    c.rect(0, 0, 15, 15, R[2])
    c.hline(0, 15, 0, R[4]); c.vline(0, 0, 15, R[4]); c.hline(0, 15, 15, R[0]); c.vline(15, 0, 15, R[0])
    c.rect(2, 2, 13, 11, L[0])
    for y in range(2, 12, 2):
        c.hline(2, 13, y, L[4]); c.hline(2, 13, y + 1, L[1])
    c.vline(2, 2, 11, L[0]); c.vline(13, 2, 11, L[2])
    c.hline(2, 13, 12, R[4])
    c.hline(2, 6, 13, R[1])
    c.set(12, 13, (110, 232, 120)); c.set(10, 13, R[0])


@tile('power_cable')
def power_cable(c):
    """A galvanised duct with a lid seam, and an armoured cable entering through a gland: three copper cores."""
    R = ramp('#7E8690')
    c.rect(0, 0, 15, 15, R[2])
    c.hline(0, 15, 0, R[3]); c.hline(0, 15, 15, R[0])
    c.hline(0, 15, 2, R[1]); c.hline(0, 15, 3, R[3])
    c.hline(0, 15, 12, R[1]); c.hline(0, 15, 13, R[3])
    for x in (1, 14):
        c.set(x, 1, R[4]); c.set(x, 14, R[4])
    disc(c, 7.5, 7.5, 4.2, BRASS)
    for y in range(16):
        for x in range(16):
            if math.hypot(x - 7.5, y - 7.5) <= 3.0:
                c.set(x, y, BLACK[1] if (x - 7.5) + (y - 7.5) < 0 else BLACK[0])
    c.rect(7, 6, 8, 6, COPPER[3]); c.set(6, 8, COPPER[3]); c.set(9, 8, COPPER[3])
    c.set(7, 6, COPPER[4]); c.set(6, 9, COPPER[1]); c.set(9, 9, COPPER[1])
    c.rect(6, 8, 6, 8, COPPER[4])


# ---- machines: the characteristic surface and one motif ---------------------------------------------------

@tile('arc_furnace')
def arc_furnace(c):
    """Steel shell, two hoop straps, and a sight port glowing white-orange."""
    R = ramp('#565C68')
    c.rect(0, 0, 15, 15, R[2])
    for y in (1, 13):
        c.hline(0, 15, y, R[3]); c.hline(0, 15, y + 1, R[0])
        for x in (2, 7, 12):
            c.set(x, y, R[4])
    c.ellipse(7.5, 7.5, 4.6, 4.6, mix(R[2], FIRE[1], .35))
    disc(c, 7.5, 7.5, 3.7, DARK)
    c.ellipse(7.5, 7.5, 2.6, 2.6, FIRE[1])
    c.ellipse(7.5, 7.5, 2.0, 2.0, FIRE[3])
    c.rect(7, 7, 8, 8, HOT)


@tile('steam_boiler')
def steam_boiler(c):
    """Dark riveted boiler plate: a lap seam down and across, and a brass-cocked gauge glass half full."""
    R = ramp('#4C515C')
    c.rect(0, 0, 15, 15, R[2])
    c.vline(4, 0, 15, R[3]); c.vline(5, 0, 15, R[0])
    c.hline(0, 15, 12, R[3]); c.hline(0, 15, 13, R[0])
    c.set(4, 12, R[4])
    for y in (1, 4, 7, 10):
        rivet(c, 2, y, R)
    for x in (2, 7, 10, 13):
        rivet(c, x, 14, R)
    c.hline(8, 12, 2, BRASS[3]); c.hline(8, 12, 9, BRASS[2])
    c.set(8, 2, BRASS[4]); c.set(12, 2, BRASS[1]); c.set(12, 9, BRASS[0])
    c.set(13, 2, BRASS[1]); c.set(13, 9, BRASS[1])
    c.rect(10, 3, 11, 5, GLASS[4]); c.vline(11, 3, 5, GLASS[3])
    c.rect(10, 6, 11, 8, ramp('#3F8FD0')[2]); c.vline(11, 6, 8, ramp('#3F8FD0')[1])
    c.vline(9, 3, 8, R[0])


@tile('stationary_engine')
def stationary_engine(c):
    """Green-painted cast iron, a brass-bound inspection cover bolted on, an oil cup beside it."""
    R = ramp('#3C6B48')
    c.rect(0, 0, 15, 15, R[2])
    c.hline(0, 15, 0, R[3]); c.hline(0, 15, 15, R[0]); c.hline(0, 15, 14, R[1])
    disc(c, 6.5, 7.5, 5.2, BRASS)
    disc(c, 6.5, 7.5, 4.0, [R[4], R[3], R[2], R[1], R[0]], flat=3)
    c.rect(6, 7, 7, 8, STEEL[2]); c.set(6, 7, STEEL[4]); c.set(7, 8, STEEL[0])
    for x, y in ((6, 3), (10, 7), (3, 8), (7, 12)):
        c.set(x, y, BRASS[0])
    c.rect(12, 3, 14, 4, BRASS[2]); c.hline(12, 14, 2, BRASS[4]); c.set(14, 4, BRASS[0]); c.set(14, 3, BRASS[1])
    c.set(13, 5, BRASS[1]); c.set(13, 6, BRASS[0])


@tile('generator')
def generator(c):
    """A dark blue-grey frame: cooling slots with copper windings behind, and a brass nameplate."""
    R = ramp('#414C60')
    panel(c, R)
    for y in (2, 4, 6, 8):
        c.hline(2, 13, y, SOOT[0]); c.hline(2, 13, y + 1, R[3])
        c.set(2, y, R[0]); c.set(13, y, R[0])
    for x, y in ((4, 2), (10, 4), (6, 6), (11, 8)):
        c.set(x, y, COPPER[2]); c.set(x + 1, y, COPPER[0])
    c.box(4, 11, 11, 13, BRASS)
    c.hline(6, 9, 12, BRASS[0])
    c.set(5, 12, BRASS[4]); c.set(10, 12, BRASS[4])


@tile('distillation_column')
def distillation_column(c):
    """A banded steel shell: flange rings top and bottom, a bolted manway, a copper pipe flange."""
    R = ramp('#8A94A0')
    for x in range(16):
        c.vline(x, 0, 15, R[(3, 3, 3, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 1, 1, 1)[x]])
    c.hline(0, 15, 0, R[4]); c.hline(0, 15, 1, R[1]); c.hline(0, 15, 14, R[4]); c.hline(0, 15, 15, R[0])
    for x in (1, 5, 9, 13):
        c.set(x, 1, R[0]); c.set(x, 14, R[0])
    disc(c, 5.5, 7.5, 4.2, DARK)
    disc(c, 5.5, 7.5, 3.2, R, flat=3)
    c.hline(4, 7, 7, R[0]); c.hline(4, 7, 8, R[4])
    disc(c, 12, 7.5, 2.3, COPPER)
    c.rect(12, 7, 12, 8, SOOT[0])


@tile('electrolytic_cell')
def electrolytic_cell(c):
    """A copper busbar over the bath, plates hanging from it into green liquor, the lined tank wall below."""
    L = ramp('#3C8F86')
    T = ramp('#6C727A')
    c.cyl_h(0, 0, 15, 2, COPPER)
    c.rect(0, 3, 15, 4, SOOT[1])
    c.rect(0, 5, 15, 10, L[1])
    c.hline(0, 15, 5, L[4]); c.hline(0, 15, 6, L[2])
    for i, x in enumerate((1, 5, 9, 13)):
        P = DARK if i % 2 == 0 else COPPER
        c.vline(x, 3, 9, P[3]); c.vline(x + 1, 3, 9, P[1])
        c.set(x, 3, P[4])
        c.set(x, 9, mix(P[2], L[1], .5)); c.set(x + 1, 9, mix(P[0], L[1], .5))
    c.rect(0, 11, 15, 15, T[2])
    c.hline(0, 15, 11, T[4]); c.hline(0, 15, 15, T[0])
    for x in (2, 7, 12):
        rivet(c, x, 13, T)


@tile('crystal_puller')
def crystal_puller(c):
    """A steel vessel with a tall port: the seed rod, the grey ingot, and the melt glowing under it."""
    R = ramp('#98A0AA')
    plate(c, R)
    c.rect(4, 2, 11, 13, DARK[1])
    c.hline(4, 11, 2, DARK[3]); c.vline(4, 2, 13, DARK[3]); c.hline(4, 11, 13, DARK[0]); c.vline(11, 2, 13, DARK[0])
    c.rect(5, 3, 10, 12, (30, 22, 26))
    c.vline(7, 3, 4, STEEL[3]); c.vline(8, 3, 4, STEEL[1])
    c.rect(7, 5, 8, 5, SILICON[3])
    c.cyl_v(6, 6, 9, 9, SILICON)
    c.hline(5, 10, 10, FIRE[1]); c.hline(5, 10, 11, FIRE[3]); c.hline(5, 10, 12, FIRE[2])
    c.hline(6, 9, 10, FIRE[3]); c.hline(6, 9, 11, HOT)


@tile('diffusion_furnace')
def diffusion_furnace(c):
    """A cream cabinet: three tube mouths glowing one above another, a controller beside each."""
    R = CREAM
    panel(c, R)
    for cy in (2.5, 7.5, 12.5):
        disc(c, 4.5, cy, 2.3, DARK)
        y = int(cy)
        c.rect(4, y, 5, y + 1, FIRE[3]); c.set(4, y, HOT); c.set(5, y + 1, FIRE[2])
        c.rect(9, y, 13, y + 1, DARK[1]); c.hline(9, 13, y, DARK[0])
        c.set(10, y + 1, FIRE[3]); c.set(12, y + 1, (110, 232, 120))
        c.hline(9, 13, y + 2, R[4])


@tile('bottle_machine')
def bottle_machine(c):
    """Grey-green cast iron with an open mould: a green glass bottle standing in the cavity, still hot at the foot."""
    R = ramp('#66746E')
    plate(c, R)
    c.rect(4, 1, 11, 14, SOOT[1])
    c.vline(4, 1, 14, R[0]); c.hline(4, 11, 1, R[0]); c.vline(11, 1, 14, R[4]); c.hline(4, 11, 14, R[4])
    G = ramp('#58B07C')
    c.rect(7, 2, 8, 5, G[2]); c.hline(6, 9, 2, G[3])
    c.rect(6, 6, 9, 6, G[2])
    c.rect(5, 7, 10, 12, G[2])
    c.vline(6, 7, 11, G[4]); c.set(7, 3, G[4]); c.vline(10, 7, 12, G[0]); c.vline(9, 7, 12, G[1])
    c.hline(5, 10, 13, FIRE[2]); c.hline(6, 9, 13, FIRE[4]); c.hline(5, 10, 12, mix(G[2], FIRE[3], .5))


@tile('lithography_stepper')
def lithography_stepper(c):
    """Cream enamel, an amber safelight window with the alignment cross, the wafer stage under it."""
    R = ramp('#D4D0C0')
    panel(c, R)
    A = ramp('#E6B030')
    c.rect(2, 2, 10, 10, DARK[1]); c.hline(2, 10, 2, DARK[0]); c.vline(2, 2, 10, DARK[0])
    c.rect(3, 3, 9, 9, A[2]); c.hline(3, 9, 3, A[1]); c.line(4, 8, 8, 4, A[3])
    c.vline(6, 4, 8, SOOT[0]); c.hline(4, 8, 6, SOOT[0]); c.set(6, 6, A[4])
    c.dots([(3, 3), (9, 3), (3, 9), (9, 9)], SOOT[1])
    c.box(2, 12, 10, 13, STEEL)
    c.hline(4, 8, 12, ramp('#8A52C8')[3])
    c.set(13, 3, (110, 232, 120)); c.set(13, 5, RED[2]); c.rect(12, 8, 13, 9, DARK[2]); c.set(12, 8, DARK[4])
    c.rect(12, 12, 13, 13, DARK[1])


@tile('vacuum_pump')
def vacuum_pump(c):
    """A blue finned casting with a vacuum gauge: brass rim, white dial, a red needle over a dark scale arc."""
    R = ramp('#4A6C8E')
    panel(c, R)
    for y in (11, 13):
        c.hline(2, 13, y, R[0]); c.hline(2, 13, y + 1, R[3])
    disc(c, 7.5, 5.5, 4.4, BRASS)
    c.ellipse(7.5, 5.5, 3.3, 3.3, WHITE[3])
    c.hline(6, 9, 3, DARK[2]); c.set(5, 4, DARK[2]); c.set(10, 4, DARK[2])
    c.line(7, 7, 10, 5, RED[2]); c.set(7, 7, DARK[0])
    c.hline(6, 9, 8, WHITE[1])


@tile('water_purifier')
def water_purifier(c):
    """White enamel carrying two blue resin columns, steel-capped and piped together."""
    R = ramp('#D6DCDE')
    panel(c, R)
    B = ramp('#3C8ED2')
    for x0 in (2, 9):
        c.cyl_v(x0, 3, x0 + 4, 12, B)
        c.hline(x0 - 1, x0 + 5, 2, STEEL[3]); c.hline(x0 - 1, x0 + 5, 13, STEEL[1])
        c.set(x0 - 1, 2, STEEL[4]); c.set(x0 + 5, 13, STEEL[0])
        c.hline(x0, x0 + 4, 6, B[4])
    c.rect(7, 7, 8, 8, STEEL[2]); c.hline(7, 8, 7, STEEL[4]); c.hline(7, 8, 9, R[0])


@tile('wire_bonder')
def wire_bonder(c):
    """A spool of gold wire, the capillary coming down, and loops of wire stitched onto a chip."""
    R = ENAMEL
    panel(c, R)
    disc(c, 4.5, 4.5, 3.3, GOLD)
    c.rect(4, 4, 5, 5, DARK[1])
    c.hline(8, 13, 2, DARK[2]); c.hline(8, 13, 3, DARK[0]); c.set(8, 2, DARK[4])
    c.vline(11, 4, 8, STEEL[3]); c.vline(12, 4, 7, STEEL[1]); c.set(11, 9, STEEL[1])
    c.line(7, 6, 10, 8, GOLD[3])
    c.rect(3, 11, 12, 13, BLACK[1]); c.hline(3, 12, 11, BLACK[3]); c.hline(3, 12, 13, BLACK[0])
    for x in (4, 7, 10):
        c.set(x, 12, GOLD[3])
    c.dots([(5, 10), (6, 10), (8, 10), (9, 10)], GOLD[4])
    c.dots([(4, 11), (7, 11), (10, 11), (11, 10)], GOLD[2])


@tile('hydraulic_riveter')
def hydraulic_riveter(c):
    """Plate with the riveter's C-yoke: the ram coming down on a rivet glowing between the dies."""
    R = ramp('#70767F')
    plate(c, R)
    Y = ramp('#2F3640')
    c.rect(3, 2, 12, 4, Y[2]); c.rect(3, 2, 5, 13, Y[2]); c.rect(3, 11, 12, 13, Y[2])
    c.hline(3, 12, 2, Y[4]); c.vline(3, 2, 13, Y[4]); c.hline(6, 12, 11, Y[3])
    c.hline(4, 12, 13, Y[0]); c.vline(12, 2, 4, Y[0]); c.vline(12, 11, 13, Y[0]); c.hline(6, 12, 4, Y[0]); c.vline(5, 5, 10, Y[1])
    c.rect(9, 5, 11, 6, STEEL[2]); c.vline(9, 5, 6, STEEL[4]); c.vline(11, 5, 6, STEEL[0])
    c.rect(9, 10, 11, 10, STEEL[1]); c.set(9, 10, STEEL[3])
    c.rect(9, 8, 11, 8, FIRE[3]); c.set(10, 8, HOT); c.set(10, 7, FIRE[2]); c.set(10, 9, FIRE[1])


@tile('chain_hoist')
def chain_hoist(c):
    """Plate with a hoist hung on it: the sheave block, a fall of chain, the hook."""
    R = PLATE
    plate(c, R)
    disc(c, 7.5, 3.5, 2.9, BRASS)
    c.rect(7, 3, 8, 4, DARK[0]); c.set(7, 3, DARK[3])
    for y in range(7, 10):
        c.set(7, y, STEEL[4] if y % 2 else STEEL[1]); c.set(8, y, STEEL[1] if y % 2 else STEEL[4])
    K = gkey(STEEL)
    hook = ['...hl.', '...hb.', 'h...ls', 'hl..bs', '.bbbs.']
    stamp(c, 5, 10, hook, {k: R[0] for k in K})
    stamp(c, 4, 9, hook, K, R[0])


@tile('overhead_crane')
def overhead_crane(c):
    """A crane girder in yellow paint: riveted flanges top and bottom, lattice bracing between."""
    Y = ramp('#E0AE28')
    c.rect(0, 0, 15, 15, (38, 40, 48))
    c.rect(0, 3, 15, 12, (46, 48, 58))
    for y0 in (0, 13):
        c.hline(0, 15, y0, Y[4]); c.hline(0, 15, y0 + 1, Y[2]); c.hline(0, 15, y0 + 2, Y[0])
        for x in (1, 5, 9, 13):
            c.set(x, y0 + 1, Y[0])
    for x in range(16):
        t = x if x < 8 else 15 - x
        y = 11 - round(t * 8 / 7)
        y = max(3, min(11, y))
        c.set(x, y, Y[3] if x < 8 else Y[1]); c.set(x, y + 1, Y[2] if x < 8 else Y[0])
    c.vline(7, 3, 4, Y[3]); c.vline(8, 3, 4, Y[1])


@tile('roller_table')
def roller_table(c):
    """Steel rollers lying across between two bearing rails."""
    for i in range(4):
        y = i * 4
        c.hline(0, 15, y, STEEL[4]); c.hline(0, 15, y + 1, STEEL[2]); c.hline(0, 15, y + 2, STEEL[0])
        c.hline(0, 15, y + 3, SOOT[0])
        c.hline(4, 6, y, (255, 255, 255))
    for x0 in (0, 14):
        c.vline(x0, 0, 15, DARK[3] if x0 == 0 else DARK[2]); c.vline(x0 + 1, 0, 15, DARK[2] if x0 == 0 else DARK[0])
    for i in range(4):
        c.set(1, i * 4 + 1, BRASS[3]); c.set(14, i * 4 + 1, BRASS[3])


@tile('screw_jacks')
def screw_jacks(c):
    """Timber packing with a pair of screw jacks stood on it: bell base, square thread, bearing head."""
    planks(c, TIMBER)
    for x in (2, 9):
        c.ellipse(x + 2.4, 14.2, 2.6, 1, TIMBER[0])
        c.rect(x, 12, x + 4, 13, IRON[1]); c.hline(x, x + 4, 12, IRON[2]); c.set(x, 12, IRON[4]); c.set(x + 4, 13, IRON[0])
        c.rect(x + 1, 8, x + 3, 11, IRON[2]); c.vline(x + 1, 8, 11, IRON[4]); c.vline(x + 3, 8, 11, IRON[0])
        for y in range(3, 8):
            c.set(x + 2, y, STEEL[4] if y % 2 else STEEL[1])
        c.hline(x + 1, x + 3, 2, STEEL[3]); c.set(x + 3, 2, STEEL[1])
        c.hline(x, x + 4, 7, DARK[1]); c.set(x, 7, DARK[4])


@tile('sheerlegs')
def sheerlegs(c):
    """Two spars lashed at the head, a tackle hanging between them."""
    planks(c, ramp('#5C4028'), vertical=True)
    P = PALEWOOD
    for i in range(12):
        y = 13 - i
        xl = 2 + round(i * 4 / 11)
        xr = 13 - round(i * 4 / 11)
        c.set(xl, y, P[3]); c.set(xl + 1, y, P[1])
        c.set(xr, y, P[1]); c.set(xr - 1, y, P[3])
    c.rect(6, 2, 9, 3, ramp('#D8C9A4')[2]); c.hline(6, 9, 2, ramp('#D8C9A4')[4]); c.set(9, 3, ramp('#D8C9A4')[0])
    c.vline(7, 4, 7, ramp('#D8C9A4')[3]); c.vline(8, 4, 7, ramp('#D8C9A4')[1])
    c.rect(7, 8, 8, 9, IRON[2]); c.set(7, 8, IRON[4]); c.set(8, 9, IRON[0])
    stamp(c, 6, 10, ['.hl.', 'h.ls', '.bs.'], gkey(STEEL))
    c.hline(1, 4, 14, P[0]); c.hline(11, 14, 14, P[0])


@tile('francis_turbine')
def francis_turbine(c):
    """A riveted scroll case in blue-grey paint: the guide-vane ring, the vanes all set at one slant, the shaft."""
    R = ramp('#4E6470')
    plate(c, R, rivets=False)
    for i in (2, 6, 9, 13):
        c.set(i, 1, R[4]); c.set(i, 14, R[4])
    for i in (5, 10):
        c.set(1, i, R[4]); c.set(14, i, R[4])
    c.ellipse(8.1, 8.1, 6, 6, R[0])
    disc(c, 7.5, 7.5, 5.9, STEEL)
    for y in range(16):
        for x in range(16):
            d = math.hypot(x - 7.5, y - 7.5)
            if 2.3 < d <= 4.8:
                a = (math.atan2(y - 7.5, x - 7.5) + d * .5) / (2 * math.pi) * 6
                c.set(x, y, STEEL[4] if a % 1 < .34 else SOOT[1])
    disc(c, 7.5, 7.5, 2.3, BRASS)
    c.rect(7, 7, 8, 8, DARK[0]); c.set(7, 7, DARK[3])


@tile('wind_rotor')
def wind_rotor(c):
    """Oak with the cast hub of the wheel bolted through it: six bolts round the boss and the shaft end."""
    planks(c, ramp('#8A6238'))
    H = ramp('#4E545C')
    c.ellipse(8.2, 8.2, 6.6, 6.6, DARKWOOD[0])
    disc(c, 7.5, 7.5, 6.4, H)
    for x, y in ((7, 2), (11, 5), (11, 10), (8, 12), (3, 10), (3, 5)):
        c.set(x, y, STEEL[4]); c.set(x, y + 1, H[0])
    c.ball(7.5, 7.5, 2.9, 2.9, ramp('#7A828C'))
    c.rect(7, 7, 8, 8, SOOT[0]); c.set(7, 7, STEEL[2])


@tile('wind_rotor_blade')
def wind_rotor_blade(c):
    """Sail boards nailed across a spar, a gap between each board."""
    P = PALEWOOD
    for i in range(4):
        y = i * 4
        c.hline(0, 15, y, P[3]); c.hline(0, 15, y + 1, P[2]); c.hline(0, 15, y + 2, P[1]); c.hline(0, 15, y + 3, DARKWOOD[0])
        c.hline(11 if i % 2 else 1, 14 if i % 2 else 3, y + 1, P[3])
    S = ramp('#74502E')
    c.vline(5, 0, 15, S[4]); c.vline(6, 0, 15, S[2]); c.vline(7, 0, 15, S[1]); c.vline(8, 0, 15, S[0])
    for i in range(4):
        c.set(6, i * 4 + 1, IRON[4])


# ---- works: one block each, a material and the emblem of the trade ------------------------------------------

@tile('workshop')
def workshop(c):
    """Bench planks with a hammer and a chisel crossed."""
    planks(c, ramp('#A0743E'))
    sh = ramp('#A0743E')[0]
    c.line(4, 13, 11, 6, sh); c.line(12, 13, 5, 6, sh)
    # chisel: handle low right, blade to the upper left
    c.line(12, 12, 9, 9, PALEWOOD[3]); c.line(13, 12, 10, 9, PALEWOOD[1]); c.set(13, 13, PALEWOOD[0])
    c.line(8, 8, 4, 4, STEEL[4]); c.line(9, 8, 5, 4, STEEL[1]); c.set(3, 3, STEEL[4]); c.set(4, 3, STEEL[2])
    # hammer: handle low left, head upper right
    c.line(3, 12, 10, 5, PALEWOOD[4]); c.line(3, 13, 10, 6, PALEWOOD[1])
    c.rect(9, 2, 13, 5, IRON[2]); c.hline(9, 13, 2, IRON[4]); c.vline(9, 2, 5, IRON[3]); c.hline(9, 13, 5, IRON[0]); c.vline(13, 2, 5, IRON[0])
    c.rect(10, 3, 12, 4, IRON[2])


@tile('assembly_yard')
def assembly_yard(c):
    """Staging timbers and a great crane hook on its red block."""
    planks(c, ramp('#6A4A2C'), vertical=True)
    c.vline(7, 0, 1, STEEL[3]); c.vline(8, 0, 1, STEEL[0])
    c.box(4, 2, 11, 5, RED)
    disc(c, 7.5, 3.5, 1.6, STEEL)
    c.rect(7, 6, 8, 8, STEEL[2]); c.vline(7, 6, 8, STEEL[4]); c.vline(8, 6, 8, STEEL[1])
    K = gkey(STEEL)
    stamp(c, 3, 8, ['....hl...',
                    '....hbs..',
                    'hl...lbs.',
                    'hb...lbs.',
                    'lbs.lbbs.',
                    '.bbbbbs..',
                    '..sssd...'], K)


@tile('foundry')
def foundry(c):
    """Sooty brick, and a ladle tipped to pour a white-hot stream into a mould."""
    bricks(c, ramp('#70443A'), (58, 48, 46), 6)
    L = ramp('#3A3E48')
    c.poly([(2, 4), (9, 4), (8, 9), (3, 9)], L[2])
    c.vline(2, 4, 5, L[4]); c.line(2, 5, 3, 9, L[3]); c.line(9, 5, 8, 9, L[0]); c.hline(3, 8, 9, L[0])
    c.hline(2, 10, 3, FIRE[3]); c.hline(3, 8, 3, HOT); c.hline(2, 9, 2, L[4]); c.set(1, 2, L[3]); c.set(10, 2, L[1])
    c.vline(5, 0, 1, L[3]); c.vline(6, 0, 1, L[1])
    c.vline(11, 3, 11, HOT); c.vline(12, 4, 11, FIRE[3]); c.set(11, 3, FIRE[4])
    c.rect(8, 12, 14, 14, CLAY[1]); c.hline(8, 14, 12, CLAY[3]); c.hline(8, 14, 14, CLAY[0])
    c.rect(10, 12, 13, 12, FIRE[3]); c.rect(11, 12, 12, 12, HOT)


@tile('chemical_works')
def chemical_works(c):
    """Glazed tile and a glass retort, its bulb half full of yellow-green liquor, its neck running down to the right."""
    T = ramp('#B4C2BC')
    c.rect(0, 0, 15, 15, T[2])
    for a in (0, 8):
        c.hline(0, 15, a, T[3]); c.vline(a, 0, 15, T[3]); c.hline(0, 15, a + 7, T[1]); c.vline(a + 7, 0, 15, T[1])
    G = ramp('#A6D4DE')
    Q = ramp('#B4C83C')
    c.ellipse(6, 9.6, 4.6, 4.6, T[0])
    c.line(6, 3, 13, 7, T[0]); c.line(7, 5, 13, 8, T[0])
    c.line(5, 3, 13, 6, G[4]); c.line(6, 4, 13, 7, G[2]); c.set(14, 7, G[1]); c.set(14, 8, G[1])
    c.ellipse(5.5, 9, 4.2, 4.2, G[1])
    c.ellipse(5.5, 9, 3.3, 3.3, G[3])
    for y in range(9, 14):
        for x in range(16):
            if math.hypot(x - 5.5, y - 9) <= 3.3:
                c.set(x, y, Q[3] if y == 9 else Q[2] if x < 7 else Q[1])
    c.set(4, 7, (255, 255, 255)); c.set(3, 8, (255, 255, 255))
    c.set(14, 10, Q[3]); c.set(14, 12, Q[2])


@tile('machine_shop')
def machine_shop(c):
    """Plate with a cut steel gear on it."""
    plate(c, ramp('#4E5560'))
    D = ramp('#4E5560')
    for y in range(16):
        for x in range(16):
            if math.hypot(x - 8.6, y - 8.6) <= 6.2:
                c.set(x, y, D[0])
    c.gear(8, 8, 6, STEEL, teeth=8, hole=1.6)
    c.ring(8, 8, 3.2, 2.4, STEEL[1])


@tile('electronics_works')
def electronics_works(c):
    """A green board with gold tracks running to a black chip on its legs."""
    R = PCB
    c.rect(0, 0, 15, 15, R[2])
    c.hline(0, 15, 0, R[3]); c.vline(0, 0, 15, R[3]); c.hline(0, 15, 15, R[0]); c.vline(15, 0, 15, R[0])
    for y in (5, 7, 9, 11):
        c.hline(2, 13, y, STEEL[3])
        c.set(2, y, GOLD[3]); c.set(13, y, GOLD[3])
    c.rect(4, 4, 11, 12, R[0])
    c.rect(4, 3, 11, 11, BLACK[1]); c.hline(4, 11, 3, BLACK[3]); c.vline(4, 3, 11, BLACK[3]); c.hline(4, 11, 11, BLACK[0]); c.vline(11, 3, 11, BLACK[0])
    c.rect(6, 5, 9, 9, BLACK[2]); c.set(6, 5, WHITE[3])
    c.vline(2, 2, 4, GOLD[2]); c.hline(2, 3, 2, GOLD[2]); c.vline(13, 12, 13, GOLD[2]); c.hline(9, 13, 13, GOLD[2])
    c.set(7, 1, GOLD[3]); c.set(7, 2, GOLD[1])


@tile('power_station')
def power_station(c):
    """A slate switchboard: two meters, the lightning mark between them, a row of copper knife switches."""
    R = ramp('#3A424C')
    panel(c, R)
    for x0 in (1, 11):
        c.rect(x0, 2, x0 + 3, 5, WHITE[3]); c.hline(x0, x0 + 3, 2, BRASS[3]); c.hline(x0, x0 + 3, 6, BRASS[1])
        c.hline(x0, x0 + 3, 5, WHITE[1]); c.set(x0 + 1, 4, RED[2]); c.set(x0 + 2, 3, RED[2])
    Y = ramp('#F2C832')
    stamp(c, 6, 1, ['..hl', '.hl.', 'hlbs', '.hl.', 'hl..', 'l...'], gkey(Y), R[0])
    c.hline(1, 14, 9, R[0])
    for x in (2, 7, 12):
        c.vline(x, 11, 13, COPPER[3]); c.vline(x + 1, 11, 13, COPPER[1])
        c.rect(x, 10, x + 1, 10, SOOT[0]); c.set(x, 10, DARK[4])
        c.set(x, 14, BRASS[1]); c.set(x + 1, 14, BRASS[0])


@tile('powder_mill')
def powder_mill(c):
    """Pale boards and a powder keg: staves, iron hoops, and a black heap spilled beside it."""
    planks(c, ramp('#B08A52'), vertical=True)
    B = ramp('#6E4828')
    sh = ramp('#B08A52')[0]
    c.ellipse(7.2, 14, 5.2, 1.2, sh)
    for y in range(2, 14):
        w = 3 if y in (2, 13) else 4 if y in (3, 4, 11, 12) else 5
        x0, x1 = 6 - w + 1, 6 + w
        for x in range(x0, x1 + 1):
            t = (x - x0) / (x1 - x0)
            c.set(x, y, B[3] if t < .2 else B[4] if t < .35 else B[2] if t < .7 else B[1] if t < .9 else B[0])
    c.vline(5, 3, 12, B[1]); c.vline(8, 3, 12, B[1])
    for y in (4, 11):
        w = 4
        c.hline(3, 10, y, IRON[2]); c.set(3, y, IRON[3]); c.set(4, y, IRON[4]); c.set(10, y, IRON[0]); c.set(9, y, IRON[1])
    c.hline(4, 9, 2, B[4])
    c.rect(6, 7, 7, 8, SOOT[0])
    c.poly([(10, 14), (12, 12), (13, 12), (15, 14)], SOOT[1]); c.set(12, 12, SOOT[3]); c.hline(10, 15, 14, SOOT[0])


@tile('niter_bed')
def niter_bed(c):
    """Dark earth between the boards of the bed, a low heap of it, and white nitre crusting along the heap's top."""
    E = ramp('#4E3A2A')
    patches(c, E, 15, levels=(1, 1, 2, 2))
    W = ramp('#8A6238')
    c.hline(0, 15, 0, W[3]); c.hline(0, 15, 1, W[1]); c.hline(0, 15, 14, W[3]); c.hline(0, 15, 15, W[0])
    c.set(4, 0, W[1]); c.set(4, 1, W[0]); c.set(11, 14, W[1]); c.set(11, 15, W[0])
    M = ramp('#806044')
    tops = {}
    for x in range(1, 15):
        top = 7 + round(abs((x - 7.5) / 6.5) ** 2.6 * 5)
        tops[x] = top
        for y in range(top, 14):
            c.set(x, y, M[3] if y == top else M[2] if x + (y - top) < 12 else M[1])
    N = (244, 246, 244)
    G = (196, 204, 212)
    for x in (3, 4, 6, 7, 8, 10, 11, 13):
        c.set(x, tops[x] - 1, N); c.set(x, tops[x], G)
    c.set(7, 5, N); c.set(4, tops[4] - 2, N); c.set(11, tops[11] - 2, N)
    c.hline(5, 6, 10, G); c.hline(9, 10, 11, G); c.hline(3, 4, 12, G)


@tile('kiln')
def kiln(c):
    """Clay-daubed wall with the arched firing mouth: brick arch, dark throat, fire low inside."""
    R = CLAY
    patches(c, R, 16, cx=8, cy=8, levels=(2, 2, 3))
    c.hline(0, 15, 0, R[3]); c.hline(0, 15, 15, R[1])
    c.line(1, 3, 2, 5, R[1]); c.line(13, 2, 14, 4, R[1])
    A = BRICK
    for y in range(3, 15):
        for x in range(2, 14):
            d = math.hypot(x - 7.5, (y - 9.5) * (1 if y < 9.5 else 0))
            if d <= 5.6:
                c.set(x, y, A[3] if (x - 7.5) + (y - 9.5) < -3 else A[2] if x < 11 else A[1])
            if d <= 3.6:
                c.set(x, y, SOOT[0])
    for x, y in ((3, 7), (5, 5), (10, 5), (12, 7), (7, 4), (3, 11), (12, 11)):
        c.set(x, y, A[0])
    c.hline(4, 11, 14, FIRE[1]); c.hline(4, 11, 13, FIRE[2]); c.hline(5, 10, 13, FIRE[3]); c.hline(5, 10, 12, FIRE[1])
    c.hline(6, 9, 12, FIRE[3]); c.hline(7, 8, 13, HOT); c.set(7, 11, FIRE[2]); c.set(9, 11, FIRE[1])


@tile('computer')
def computer(c):
    """A beige case: green text on a dark tube, a drive slot and a power lamp under it."""
    R = ramp('#C8C0A8')
    panel(c, R)
    c.rect(2, 2, 13, 10, R[0]); c.hline(2, 13, 10, R[4]); c.vline(13, 2, 10, R[3])
    c.rect(3, 3, 12, 9, (14, 30, 22))
    G = (96, 232, 120)
    c.hline(4, 9, 4, G); c.hline(4, 7, 6, G); c.hline(4, 10, 8, (60, 160, 84)); c.set(9, 6, (200, 255, 210))
    c.hline(8, 13, 12, DARK[0]); c.hline(8, 13, 13, R[4])
    c.set(2, 12, G); c.hline(4, 5, 12, R[1]); c.hline(4, 5, 13, R[1])


@tile('server')
def server(c):
    """A black rack: four units, vent slots on the left of each, lamps on the right."""
    R = ramp('#30343C')
    lamps = [((96, 232, 120), (96, 232, 120)), ((96, 232, 120), (240, 180, 50)), ((90, 170, 250), (96, 232, 120)),
             ((96, 232, 120), (40, 70, 48))]
    for i in range(4):
        y = i * 4
        c.hline(0, 15, y, R[3]); c.hline(0, 15, y + 1, R[2]); c.hline(0, 15, y + 2, R[2]); c.hline(0, 15, y + 3, (10, 10, 14))
        for x in (3, 5, 7):
            c.vline(x, y + 1, y + 2, R[0])
        c.set(11, y + 1, lamps[i][0]); c.set(13, y + 1, lamps[i][1])
        c.hline(10, 13, y + 2, R[1])
    c.vline(0, 0, 15, STEEL[1]); c.vline(15, 0, 15, STEEL[0])
    for y in (1, 5, 9, 13):
        c.set(0, y, STEEL[4]); c.set(15, y, STEEL[2])
