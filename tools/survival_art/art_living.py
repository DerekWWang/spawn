"""Hand-drawn icons for everyday life: foraged plants, seeds, leaves and roots, coffee and tea at each stage,
fibres, yarn, cloth and clothing, pottery, medicines, ornaments and art. One drawing per id. Seeds are told
apart by the form of the seed and a hint of the plant, garments are drawn front-on, and wool is drawn thicker
and warmer than bast fibre."""
from pixel import (CLAY, DARKWOOD, GLASS, GOLD, GREEN, STONE, WHITE, WOOD, icon, mix, ramp)


def G(c, rows, A, B=None, C=None, D=None, ox=0, oy=0, flip=False, **extra):
    """Stamp a character grid. '0'-'4' index ramp A, 'a'-'e' ramp B, 'k'-'o' ramp C, 'v'-'z' ramp D, capitals
    come from extra. '#' is ramp A shaded by where the shape's edge lies (light top left, dark bottom right)."""
    key = {}
    for chars, R in (('01234', A), ('abcde', B), ('klmno', C), ('vwxyz', D)):
        if R:
            for ch, col in zip(chars, R):
                key[ch] = col
    key.update(extra)
    if flip:
        w = max(len(r) for r in rows)
        rows = [r.ljust(w, '.')[::-1] for r in rows]

    def solid(x, y):
        return 0 <= y < len(rows) and 0 <= x < len(rows[y]) and rows[y][x] not in '. '
    for y, row in enumerate(rows):
        for x, ch in enumerate(row):
            if ch in '. ':
                continue
            if ch == '#':
                u, l, d, r = not solid(x, y - 1), not solid(x - 1, y), not solid(x, y + 1), not solid(x + 1, y)
                d2, r2 = not solid(x, y + 2), not solid(x + 2, y)
                col = (A[4] if u and l else A[0] if d or r else A[3] if u or l
                       else A[1] if d2 or r2 or not solid(x + 1, y + 1) else A[2])
            else:
                col = key[ch]
            c.set(ox + x, oy + y, col)


def band(c, x0, y0, x1, y1, cols, off=(0, 1)):
    """A thick line: one line per colour, each shifted by off."""
    for i, col in enumerate(cols):
        c.line(x0 + i * off[0], y0 + i * off[1], x1 + i * off[0], y1 + i * off[1], col)


def bumpy(c, cx, cy, rx, ry, R):
    """A ball built of drupelets: shaded like a ball, with every other pixel a shade darker."""
    for y in range(16):
        for x in range(16):
            nx, ny = (x - cx) / rx, (y - cy) / ry
            if nx * nx + ny * ny <= 1:
                light = -.6 * nx - .8 * ny
                i = 4 if light > .7 else 3 if light > .25 else 2 if light > -.3 else 1 if light > -.75 else 0
                if (x + y) % 2:
                    i = max(0, i - 1)
                c.set(x, y, R[i])


LEAF = ramp('#5E9A3E'); DKLEAF = ramp('#3F7A3A'); STRAW = ramp('#D4B46A'); BAST = ramp('#C9B98A')
LINEN = ramp('#D8CCA6'); WOOLC = ramp('#8A6E52'); TERRA = ramp('#C4683E'); TWIG = ramp('#7A5634')
CREAM = ramp('#EDE3C4'); BEAN = ramp('#6A3E22'); SOIL = ramp('#5A4030')


# ---------------------------------------------------------------- foraged food and seeds

@icon('blackberries')
def blackberries(c):
    """Two ripe blackberries, all drupelets, under a green calyx."""
    B = ramp('#4B2C66')
    bumpy(c, 10.5, 10, 3.6, 4.2, B)
    bumpy(c, 5.5, 9, 4.2, 5, B)
    G(c, ['....3..3........',
          '..4334.3...33...',
          '...3223...3223..',
          '....22.....22...'], LEAF, oy=1, ox=1)
    c.set(4, 6, WHITE[4]); c.set(9, 8, WHITE[3])
    c.outline()


@icon('bramble_seeds')
def bramble_seeds(c):
    """One blackberry and the pale pips washed out of it."""
    B = ramp('#4B2C66'); S = ramp('#C8A46A')
    bumpy(c, 5, 6, 3.6, 4, B)
    G(c, ['.3.33', '4322.'], LEAF, ox=3, oy=1)
    c.set(4, 4, WHITE[4])
    pip = ['.34.', '3321', '.21.']
    G(c, pip, S, ox=9, oy=5)
    G(c, pip, S, ox=11, oy=9)
    G(c, pip, S, ox=6, oy=11)
    G(c, pip, S, ox=2, oy=12, flip=True)
    c.outline()


@icon('wild_berries')
def wild_berries(c):
    """A sprig of wild berries, red and one blue-black, hanging from a twig with two toothed leaves."""
    R = ramp('#D8342E'); B = ramp('#3E4A94')
    c.line(8, 1, 8, 4, TWIG[2]); c.line(8, 4, 4, 7, TWIG[2]); c.line(8, 4, 12, 7, TWIG[2]); c.line(8, 4, 8, 9, TWIG[1])
    G(c, ['..33.',
          '.3432',
          '34322',
          '.221.'], LEAF, ox=1, oy=1)
    G(c, ['.33..',
          '2343.',
          '22343',
          '.122.'], DKLEAF, ox=10, oy=1)
    c.ball(3.5, 9.5, 2.6, 2.6, R); c.ball(12, 9.5, 2.6, 2.6, R); c.ball(7.8, 11.8, 2.8, 2.8, B)
    c.set(3, 8, WHITE[4]); c.set(11, 8, WHITE[4]); c.set(7, 10, WHITE[4])
    c.set(4, 11, R[0]); c.set(13, 11, R[0]); c.set(9, 13, B[0])
    c.outline()


@icon('wild_plants')
def wild_plants(c):
    """A pulled wild green: toothed leaves and a yellow flower on a pale tap root."""
    R = ramp('#D9C7A0'); Y = ramp('#F0C830')
    G(c, ['......yzy.......',
          '.....yzzyx......',
          '......yxx.......',
          '.3.....2.....3..',
          '.33....2....33..',
          '3.343..2..343.3.',
          '.3343..2..3432..',
          '..3343.2.34321..',
          '.3.33432343213..',
          '..33.3322221.32.',
          '...33322222121..',
          '......dcb.......',
          '......dcb.......',
          '......dcb.a.....',
          '.......cba......',
          '.......b........'], LEAF, R, D=Y)
    c.outline()


@icon('fallen_sticks')
def fallen_sticks(c):
    """Three dead sticks lying across each other, bark grey-brown, the snapped ends pale."""
    T = ramp('#8A6A4A'); P = ramp('#E0CCA4')
    band(c, 2, 4, 13, 11, (T[1], T[0]))
    band(c, 4, 13, 14, 6, (T[3], T[2]))
    band(c, 1, 11, 12, 1, (T[4], T[2], T[1]))
    c.line(8, 4, 10, 4, T[2]); c.set(11, 3, T[3])
    c.set(1, 11, P[3]); c.set(1, 12, P[2]); c.set(1, 13, P[1]); c.set(14, 6, P[3]); c.set(14, 7, P[2]); c.set(2, 4, P[2])
    c.outline()


@icon('fertilized_egg')
def fertilized_egg(c):
    """A warm brown egg bedded in a straw nest, ready to be sat on."""
    E = ramp('#D9A878')
    c.ellipse(7.5, 11.5, 7, 3, STRAW[1])
    c.ball(7.5, 6.5, 4, 5.2, E)
    c.set(6, 4, WHITE[4]); c.set(9, 7, E[1]); c.set(7, 9, E[1])
    G(c, ['3.............2.',
          '23..........3.21',
          '3243......32321.',
          '.3232433423212..',
          '..23232323211...',
          '....1212111.....'], STRAW, oy=9)
    c.outline()


@icon('spoiled_food')
def spoiled_food(c):
    """A heel of bread gone to mould: grey-green fur and white spots on a slumped brown crust."""
    A = ramp('#8E6B3E'); M = ramp('#6F9A78')
    G(c, ['', '', '',
          '....######......',
          '..####cc#####...',
          '.###cdccb######.',
          '.##cccEcb#cc###.',
          '.###bcbb#cdEc##.',
          '.#####b###ccb##.',
          '.##cc#######b##.',
          '.#cEcb########..',
          '..#bb########...',
          '...########.....'], A, M, E=WHITE[3])
    c.outline()


@icon('fruit_tree')
def fruit_tree(c):
    """An apple whip: a slim stem in a ball of soil, a few leaves and one early apple."""
    R = ramp('#D23A30')
    c.line(7, 12, 8, 3, TWIG[2]); c.line(8, 7, 11, 5, TWIG[1])
    G(c, ['......343.......',
          '.....34322......',
          '..33..221.......',
          '.3432......33...',
          '.2321.....3432..',
          '..11.......221..',
          '....33..........',
          '...3432.........',
          '...2221.........'], LEAF, oy=1)
    c.ball(11.5, 9, 1.9, 1.9, R); c.set(11, 8, WHITE[4]); c.set(12, 6, TWIG[1])
    c.ball(7.5, 12.5, 3.6, 2.4, SOIL)
    c.set(5, 12, SOIL[4]); c.set(9, 13, SOIL[3])
    c.outline()


@icon('maize')
def maize(c):
    """An ear of maize standing in its peeled-back husk, rows of yellow kernels."""
    Y = ramp('#EDBE2E')
    for y in range(1, 13):
        for x in range(4, 12):
            if ((x - 7.5) / 3.1) ** 2 + ((y - 6.5) / 6.2) ** 2 <= 1:
                i = 4 if x < 6 else 3 if x < 8 else 2 if x < 10 else 1
                if y % 2 == 0:
                    i = max(0, i - 1)
                if x % 2 == 0 and y % 2:
                    i = max(0, i - 1)
                c.set(x, y, Y[i])
    G(c, ['.4..........3...',
          '.34........32...',
          '.343......322...',
          '..342....3221...',
          '..3432..32221...',
          '...34323222.....',
          '....332221......',
          '.....2211.......',
          '......21........'], LEAF, oy=6)
    c.outline()


@icon('maize_seeds')
def maize_seeds(c):
    """Loose maize kernels: yellow wedges with a pale point where they sat on the cob."""
    Y = ramp('#EDB52A'); W = ramp('#F2E6B8')
    k = ['.344.', '34332', '33321', '.321.', '.ab..']
    k2 = ['..33.', 'a3432', 'b3321', '.221.']
    G(c, k, Y, W, ox=1, oy=2)
    G(c, k, Y, W, ox=9, oy=1, flip=True)
    G(c, k2, Y, W, ox=5, oy=6)
    G(c, k, Y, W, ox=10, oy=9)
    G(c, k2, Y, W, ox=1, oy=10, flip=True)
    c.outline()


@icon('fiber_seeds')
def fiber_seeds(c):
    """Grey-brown bast-plant seeds, ridged ovals, beside the seeding tip of the stalk."""
    S = ramp('#8C8468')
    c.line(3, 14, 5, 2, LEAF[1])
    G(c, ['...33.',
          '..3432',
          '.b.32.',
          'cb3...',
          '.3432.',
          '..32b.',
          '.b..cb',
          'cb....'], LEAF, STRAW, ox=2, oy=1)
    s = ['.34.', '3421', '3321', '.10.']
    G(c, s, S, ox=9, oy=2)
    G(c, s, S, ox=7, oy=7)
    G(c, s, S, ox=11, oy=10)
    c.outline()


@icon('flax_seeds')
def flax_seeds(c):
    """Glossy brown flax seeds, flat teardrops, with the blue flower they come from."""
    S = ramp('#8A4E22'); F = ramp('#5C86D8')
    G(c, ['.34..',
          '3423.',
          '32E32',
          '.2321',
          '..21.'], F, ox=1, oy=1, E=GOLD[3])
    t = ['.343.', '34321', '.210.']
    G(c, t, S, ox=8, oy=3)
    G(c, t, S, ox=3, oy=8, flip=True)
    G(c, t, S, ox=10, oy=8)
    G(c, t, S, ox=6, oy=12, flip=True)
    c.set(10, 3, WHITE[4]); c.set(12, 8, WHITE[4]); c.set(6, 8, WHITE[4])
    c.outline()


@icon('medicinal_seeds')
def medicinal_seeds(c):
    """A dried seed capsule on its stalk, crowned, with the fine dark seed shaken out beside it."""
    P = ramp('#A8A878'); S = ramp('#4A4450')
    c.line(6, 9, 4, 14, P[1])
    c.ball(6.5, 6, 3.6, 3.6, P)
    c.hline(4, 9, 2, P[1]); c.hline(5, 8, 1, P[3]); c.set(4, 1, P[2]); c.set(9, 1, P[1])
    c.vline(7, 4, 8, P[1])
    G(c, ['...23...',
          '.232132.',
          '21321211'], S, ox=8, oy=11)
    c.outline()


@icon('pea_seeds')
def pea_seeds(c):
    """A dry pod split open, straw-coloured and papery, with three hard seed peas lying in it."""
    P = ramp('#A9C24E'); H = ramp('#C8A468')
    c.ellipse(7.5, 8.5, 7.4, 3.4, H[0])
    for cx in (3.5, 7.5, 11.5):
        c.ball(cx, 8, 1.9, 1.9, P)
    for y in range(10, 14):
        for x in range(16):
            if ((x - 7.5) / 7.4) ** 2 + ((y - 8.5) / 4.6) ** 2 <= 1:
                c.set(x, y, H[3] if y == 10 else H[2] if y == 11 else H[1])
    c.hline(2, 6, 10, H[4])
    c.set(0, 6, H[3]); c.set(15, 6, H[2]); c.set(0, 7, H[2]); c.set(15, 7, H[1])
    c.outline()


@icon('peas')
def peas(c):
    """A plump fresh pod, bumped where each pea sits, and two shelled peas."""
    P = ramp('#62B040')
    c.line(13, 2, 14, 1, DKLEAF[1]); c.line(2, 13, 1, 14, P[1])
    for cx, cy in ((3.5, 11.5), (6, 9.5), (8.5, 7.5), (11, 5.5)):
        c.ball(cx, cy, 2.3, 2.3, P)
    c.set(12, 3, DKLEAF[2]); c.set(13, 3, DKLEAF[2]); c.set(12, 4, DKLEAF[3])
    c.ball(11.5, 12, 1.7, 1.7, P); c.ball(14, 9.5, 1.3, 1.3, P)
    c.outline()


@icon('rice_grain')
def rice_grain(c):
    """Husked rice: long pale grains lying loose."""
    W = ramp('#E8E2CC')
    g = ['.3443.', '32221.']
    v = ['.3', '34', '42', '42', '21', '1.']
    d = ['...34', '..342', '.342.', '321..']
    G(c, g, W, ox=1, oy=3)
    G(c, d, W, ox=8, oy=1)
    G(c, v, W, ox=6, oy=5)
    G(c, g, W, ox=9, oy=7)
    G(c, d, W, ox=1, oy=8, flip=True)
    G(c, g, W, ox=4, oy=12)
    G(c, v, W, ox=13, oy=9)
    c.outline()


@icon('rice_seeds')
def rice_seeds(c):
    """A nodding head of seed rice: golden grains in their husks hanging from a bent stalk."""
    Y = ramp('#D9A93A')
    c.line(3, 14, 5, 6, LEAF[2]); c.line(5, 6, 8, 2, LEAF[2]); c.line(8, 2, 11, 2, LEAF[3]); c.line(11, 2, 13, 5, LEAF[2])
    c.line(3, 14, 1, 9, LEAF[1]); c.set(1, 8, LEAF[3])
    g = ['34', '32', '21']
    for x, y in ((6, 6), (9, 4), (12, 6), (7, 10), (10, 8), (13, 10), (10, 12)):
        G(c, g, Y, ox=x, oy=y)
    c.outline()


@icon('tea_seeds')
def tea_seeds(c):
    """A tea capsule split in three, a round brown seed in each cell."""
    H = ramp('#7E7A42'); S = ramp('#70401F')
    for cx, cy in ((4.5, 5.5), (10.5, 5.5), (7.5, 10.5)):
        c.ball(cx, cy, 3.9, 3.9, H)
    for cx, cy in ((4.5, 5.5), (10.5, 5.5), (7.5, 10.5)):
        c.ball(cx, cy, 2.4, 2.4, S)
    c.set(4, 4, WHITE[4]); c.set(10, 4, WHITE[4]); c.set(7, 9, WHITE[4])
    c.outline()


@icon('yarrow_seeds')
def yarrow_seeds(c):
    """A dry yarrow head, flat-topped and brown, shedding its thin seeds."""
    H = ramp('#A07C4A'); S = ramp('#D8C8A0')
    c.line(7, 14, 7, 7, H[1])
    for x in (2, 5, 9, 12):
        c.line(7, 8, x, 5, H[1])
    for x, y in ((1, 3), (4, 2), (7, 3), (10, 2), (13, 3)):
        G(c, ['34.', '321', '.1.'], H, ox=x - 1, oy=y)
    G(c, ['3.', '32', '.2'], S, ox=11, oy=10)
    G(c, ['.3', '32', '2.'], S, ox=2, oy=11)
    c.outline()


# ---------------------------------------------------------------- leaves, roots and herbs

def quill(c, x0, y0, x1, R, L):
    """One curled quill of bark lying on its side, four pixels thick, the scroll showing at its left end."""
    c.cyl_h(x0 + 1, y0, x1, y0 + 3, R)
    c.hline(x0 + 4, x1 - 2, y0 + 2, R[0])
    c.set(x0, y0 + 1, L[3]); c.set(x0, y0 + 2, L[2]); c.set(x0 + 1, y0, L[3]); c.set(x0 + 1, y0 + 3, L[1])
    c.set(x0 + 1, y0 + 1, R[0]); c.set(x0 + 1, y0 + 2, R[0]); c.set(x0 + 2, y0 + 1, L[2]); c.set(x0 + 2, y0 + 2, R[0])
    c.set(x1, y0, R[1]); c.set(x1, y0 + 3, R[0])


@icon('cinchona_bark')
def cinchona_bark(c):
    """Fever bark: three rust-red quills, curled as they dried, stacked like logs."""
    R = ramp('#A8583A'); L = ramp('#D8A070'); K = ramp('#9A9080')
    quill(c, 1, 9, 10, R, L)
    quill(c, 5, 10, 14, R, L)
    quill(c, 3, 4, 13, R, L)
    c.set(7, 4, K[3]); c.set(8, 4, K[3]); c.set(11, 4, K[2]); c.set(5, 9, K[3])
    c.outline()


@icon('indigo_leaves')
def indigo_leaves(c):
    """A pinnate indigo leaf: paired oval leaflets up a thin stalk, dark blue-green."""
    A = ramp('#2F8A74'); S = ramp('#8AA85A')
    c.line(7, 15, 8, 3, S[1])
    for y in (13, 9, 5):
        leaf(c, 7, y, 1, y - 3, 1.5, A, power=1)
        leaf(c, 8, y, 14, y - 3, 1.5, A, power=1)
    leaf(c, 8, 3, 9, 0, 1.2, A, power=1)
    c.outline()


@icon('madder_root')
def madder_root(c):
    """A crown of madder with its long red roots, the red of the dye vat."""
    R = ramp('#B8402E')
    G(c, ['.......ab.......',
          '......bcb.......',
          '......333.......',
          '.....34321......',
          '.....343321.....',
          '....332.3321....',
          '...332..32.321..',
          '..332...32..321.',
          '.332...332...32.',
          '.32....32....321',
          '332...332.....21',
          '32....32.......1',
          '2....321........',
          '.....21.........',
          '.....1..........'], R, LEAF)
    c.outline()


@icon('meadowsweet')
def meadowsweet(c):
    """Meadowsweet: frothy cream flower heads on a red stalk over a dark toothed leaf."""
    S = ramp('#A8503A')
    c.line(8, 6, 7, 14, S[2]); c.line(8, 7, 4, 5, S[1]); c.line(8, 7, 12, 6, S[1])
    bumpy(c, 3.5, 4, 2.6, 2.4, CREAM)
    bumpy(c, 12, 4.5, 2.6, 2.4, CREAM)
    bumpy(c, 7.5, 3, 3.2, 2.8, CREAM)
    G(c, ['.33..........33.',
          '3432.......3432.',
          '.3432.....34321.',
          '..2221...32221..',
          '....1.....11....'], DKLEAF, oy=9)
    c.line(7, 12, 4, 11, DKLEAF[1]); c.line(8, 12, 10, 11, DKLEAF[1])
    c.outline()


@icon('medicinal_leaves')
def medicinal_leaves(c):
    """A tied bunch of grey-green healing leaves, sage-soft, each with its midrib."""
    A = ramp('#8FAA7C')
    G(c, ['......3443......',
          '.33...3413...33.',
          '3443..3413..3443',
          '34143.3413.34132',
          '34143.3413.34132',
          '.34143341334131.',
          '.34414341341321.',
          '..344143131321..',
          '...3441313221...',
          '....33211221....',
          '......abba......',
          '......1ba1......',
          '.....21.21......',
          '.....1...1......'], A, STRAW)
    c.outline()


@icon('ramsons')
def ramsons(c):
    """Ramsons: two broad lance leaves from a white base, and a head of white star flowers."""
    A = ramp('#4FA046'); W = ramp('#F0F0E6')
    G(c, ['.....d.d.d......',
          '......dYd.......',
          '.....d.d.d......',
          '.33....2.....33.',
          '.343...2....343.',
          '.3443..2...3442.',
          '.34432.2..34432.',
          '..34432.2.34322.',
          '..3443222344321.',
          '...34432234432..',
          '...3443223432...',
          '....34322322....',
          '.....332221.....',
          '......dcb.......',
          '......cba.......'], A, W, Y=GOLD[3])
    c.line(2, 5, 6, 11, A[3]); c.line(13, 5, 9, 11, A[1])
    c.outline()


@icon('sphagnum')
def sphagnum(c):
    """A cushion of bog moss: pale green star heads packed together, rusty where it has dried."""
    M = ramp('#A6C25A'); P = ramp('#C07A5A')
    mask = ['', '', '',
            '....#..#...#....',
            '...###########..',
            '..#############.',
            '.###############',
            '.###############',
            '################',
            '################',
            '.###############',
            '.##############.',
            '..############..',
            '...##########...']
    for y, row in enumerate(mask):
        for x, ch in enumerate(row):
            if ch != '#':
                continue
            T = P if (x > 9 and 6 < y < 11) or (x < 5 and y > 9) else M
            a, b = x % 4, y % 4
            if b >= 2:
                a = (a + 2) % 4
                b -= 2
            dim = 1 if y > 10 or x > 12 else 0
            if (a, b) == (1, 1):
                col = T[4 - dim]
            elif (a, b) in ((0, 1), (2, 1), (1, 0)):
                col = T[3 - dim]
            else:
                col = T[1 - dim]
            c.set(x, y, col)
    c.outline()


@icon('tea_leaves')
def tea_leaves(c):
    """Two leaves and a bud: the fresh pluck, glossy bright green."""
    A = ramp('#58B040')
    c.line(3, 14, 8, 7, A[1]); c.line(4, 14, 9, 7, A[2])
    leaf(c, 8, 6, 11, 0, 1.3, A, rib=A[2])
    leaf(c, 6, 10, 1, 2, 2.6, A, rib=A[1])
    leaf(c, 8, 9, 15, 6, 2.6, A, rib=A[1])
    c.set(2, 5, WHITE[4]); c.set(11, 6, WHITE[4])
    c.outline()


@icon('weld')
def weld(c):
    """Weld: tall yellow-green flower spikes over narrow leaves, the yellow of the dye vat."""
    Y = ramp('#D8D43A'); S = ramp('#7FA83E')
    for x, y0 in ((3, 3), (7, 0), (11, 2)):
        for y in range(y0, 10):
            c.set(x, y, Y[4] if (y + x) % 2 else Y[2]); c.set(x + 1, y, Y[3] if (y + x) % 2 == 0 else S[2])
        c.set(x + 1, y0, None)
    c.line(3, 10, 7, 14, S[1]); c.line(8, 10, 7, 14, S[2]); c.line(12, 10, 8, 14, S[1]); c.vline(7, 10, 15, S[1])
    G(c, ['3.............3.',
          '33...........32.',
          '.33.........32..',
          '..32.......21...'], S, oy=10)
    c.outline()


@icon('woad_leaves')
def woad_leaves(c):
    """Broad woad leaves, blue-green with a pale midrib, the blue of the dye vat."""
    A = ramp('#3A9A92'); W = ramp('#BFE0C8')
    leaf(c, 5, 15, 15, 9, 2.4, [mix(x, (0, 30, 40), .25) for x in A], rib=W[1], power=.7)
    leaf(c, 0, 14, 12, 0, 3.7, A, rib=W[3], power=.7)
    c.outline()


@icon('yarrow_leaves')
def yarrow_leaves(c):
    """Yarrow: feathery fronds, each rib fringed with fine leaflets."""
    A = ramp('#86B070')
    leaf(c, 9, 15, 14, 3, 2.6, A, rib=A[4], stripes=10, power=.6)
    leaf(c, 3, 15, 6, 0, 3.4, A, rib=A[4], stripes=13, power=.6)
    c.outline()


# ---------------------------------------------------------------- coffee and tea

@icon('coffee_cherries')
def coffee_cherries(c):
    """Coffee cherries crowded along a twig under one glossy leaf, ripe red and one still turning."""
    R = ramp('#C4282C'); O = ramp('#E08A2E')
    c.line(1, 3, 13, 2, TWIG[2])
    G(c, ['.3333...',
          '3444332.',
          '.3443221',
          '..222211',
          '.....110'], DKLEAF, ox=8, oy=3)
    c.line(9, 4, 14, 7, DKLEAF[4])
    c.ball(3, 6, 2.4, 2.6, R); c.ball(7.5, 6.5, 2.4, 2.6, O); c.ball(5, 10.5, 2.6, 2.8, R); c.ball(10, 11, 2.6, 2.8, R)
    c.set(2, 5, WHITE[4]); c.set(7, 5, WHITE[4]); c.set(4, 9, WHITE[4]); c.set(9, 10, WHITE[4])
    c.outline()


BEAN_V = ['.343.', '34132', '34132', '32121', '.210.']
BEAN_H = ['.3443.', '341112', '332221', '.2110.']


@icon('green_coffee')
def green_coffee(c):
    """Raw coffee beans, pale grey-green, each with its crease."""
    A = ramp('#A4B27E')
    V = ['.343.', '34032', '34032', '32021', '.210.']
    H = ['.3443.', '340002', '332221', '.2110.']
    G(c, V, A, ox=1, oy=1)
    G(c, H, A, ox=8, oy=2)
    G(c, H, A, ox=4, oy=7, flip=True)
    G(c, V, A, ox=11, oy=8)
    G(c, H, A, ox=1, oy=11)
    c.outline()


@icon('roasted_coffee')
def roasted_coffee(c):
    """A heap of roasted beans, dark brown and oily."""
    A = ramp('#6E4024'); D = [mix(x, (0, 0, 0), .2) for x in A]
    c.ellipse(7.5, 11, 6.5, 3, A[0])
    c.ellipse(7.5, 7, 4, 3.5, A[0])
    G(c, BEAN_H, D, ox=5, oy=2)
    G(c, BEAN_V, A, ox=2, oy=6)
    G(c, BEAN_V, D, ox=10, oy=5, flip=True)
    G(c, BEAN_H, A, ox=5, oy=6)
    G(c, BEAN_H, A, ox=0, oy=10)
    G(c, BEAN_H, D, ox=10, oy=10, flip=True)
    G(c, BEAN_V, A, ox=6, oy=10)
    c.set(6, 3, WHITE[3]); c.set(6, 7, WHITE[3]); c.set(1, 11, WHITE[3])
    c.outline()


def steam(c, x, y):
    S = (236, 236, 240)
    c.dots(((x, y), (x + 1, y - 1), (x, y - 2), (x + 3, y - 1), (x + 4, y - 2), (x + 3, y - 3)), S)


@icon('coffee')
def coffee(c):
    """A cream stoneware mug with a handle, full of black coffee, steaming."""
    K = ramp('#3A2416')
    G(c, ['', '', '', '',
          '..333333333.....',
          '.3aaaaaaaaa2....',
          '.34baaaaab21222.',
          '.3433222221..12.',
          '.3433222221..12.',
          '.3433222221.12..',
          '.343322222112...',
          '..33322221......',
          '..33222211......',
          '...2221110......'], CREAM, K)
    c.hline(3, 5, 6, K[3])
    c.outline()
    steam(c, 4, 3)


@icon('tea')
def tea(c):
    """A wide handleless bowl of amber tea on a saucer, steaming."""
    A = ramp('#8FB49E'); T = ramp('#C8862E')
    G(c, ['', '', '', '', '', '',
          '.33333333333333.',
          '34ccccddcccccc21',
          '.34bcccccccb221.',
          '.3443322222211..',
          '..34332222211...',
          '...332222211....',
          '....3222110.....',
          '.33332211112221.',
          '..222222211110..'], A, T)
    c.outline()
    steam(c, 5, 5)


@icon('dried_tea')
def dried_tea(c):
    """Dried tea: a heap of dark twisted leaf, wiry and curled, on a square of cloth."""
    A = ramp('#4E5A34')
    G(c, ['.33333333333333.',
          '3444433333322221',
          '.22222222211110.'], CREAM, oy=12)
    c.ellipse(7.5, 10.5, 6, 2.6, A[0])
    c.ellipse(7.5, 7.5, 4, 3.5, A[0])
    for x0, y0, x1, y1, i in ((5, 5, 8, 4, 3), (8, 6, 10, 8, 2), (4, 8, 6, 6, 4), (6, 9, 9, 10, 3), (10, 10, 12, 9, 2),
                              (2, 11, 4, 10, 3), (9, 12, 12, 12, 1), (5, 12, 7, 11, 2), (7, 7, 7, 8, 1)):
        c.line(x0, y0, x1, y1, A[i])
    c.line(9, 3, 10, 2, A[2]); c.line(11, 6, 12, 5, A[1])
    c.outline()


def leaf(c, x0, y0, x1, y1, w, R, rib=None, stripes=0, power=.8):
    """A leaf blade from stalk end (x0, y0) to tip (x1, y1), w pixels to each side at its widest: lit on its
    upper left half, dark on the other, with a midrib. With stripes it is cut into that many leaflets."""
    import math
    ax, ay = x1 - x0, y1 - y0
    n = math.hypot(ax, ay)
    ux, uy = ax / n, ay / n
    px, py = -uy, ux
    lit = 1 if px * -.6 + py * -.8 > 0 else -1
    for y in range(16):
        for x in range(16):
            t = ((x - x0) * ux + (y - y0) * uy) / n
            if not 0 <= t <= 1:
                continue
            d = (x - x0) * px + (y - y0) * py
            hw = w * math.sin(math.pi * t ** power) + .35
            k = int(t * stripes) % 2 if stripes else 0
            if k:
                hw -= 1
            if abs(d) > hw:
                continue
            if abs(d) < .5:
                col = rib if rib else R[2]
            elif d * lit > 0:
                col = R[4] if abs(d) > hw - 1 and not k else R[3]
            else:
                col = R[1] if abs(d) > hw - 1 else R[2]
            if k and abs(d) >= .5:
                col = R[1] if d * lit > 0 else R[0]
            c.set(x, y, col)


# ---------------------------------------------------------------- fibre, yarn and cloth

@icon('plant_fiber')
def plant_fiber(c):
    """Fresh bast fibre: a loose rope of green-tan strips just peeled from the stalk, frayed at both ends."""
    A = ramp('#A9B26E')
    band(c, 1, 11, 10, 2, (A[4], A[3], A[2], A[3], A[1], A[0]), off=(1, 0))
    c.line(1, 11, 0, 14, A[3]); c.line(3, 12, 2, 15, A[2]); c.line(5, 12, 6, 15, A[1])
    c.line(11, 1, 12, 0, A[4]); c.line(14, 2, 15, 0, A[2]); c.line(15, 3, 15, 5, A[1])
    c.outline()


@icon('dried_fiber')
def dried_fiber(c):
    """Dried bast fibre: a straw-grey sheaf of straight strands bound round the middle with twine."""
    A = ramp('#BFAE86'); T = ramp('#7A5A38')
    rows = ['#..............#',
            '##....####....##',
            '################',
            '################',
            '################',
            '################',
            '##....####....##',
            '#..............#']
    for y, row in enumerate(rows):
        for x, ch in enumerate(row):
            if ch == '#':
                c.set(x, y + 4, A[(4, 3, 2, 4, 2, 3, 1, 0)[y] if (x + y) % 5 else (2, 2, 1, 2, 1, 1, 0, 0)[y]])
    c.rect(7, 5, 8, 10, T[2]); c.vline(7, 5, 10, T[3]); c.set(7, 5, T[4]); c.set(8, 10, T[0])
    c.outline()


@icon('flax_fiber')
def flax_fiber(c):
    """Flax fibre: a combed hank, pale gold and silky, looped and tied at the head and hanging in a tail."""
    A = ramp('#E2CC84'); T = ramp('#8A6A40')
    G(c, ['.......33.......',
          '......3..2......',
          '......3..2......',
          '.......ab.......',
          '......3421......',
          '.....342321.....',
          '.....3423210....',
          '....34232310....',
          '....34234210....',
          '....3423421.....',
          '.....342321.....',
          '.....3423210....',
          '......342310....',
          '......34.210....',
          '.....3...2.1....'], A, T, ox=1)
    c.outline()


@icon('cordage')
def cordage(c):
    """A coil of two-ply plant cordage, the lay of the twist showing, one end hanging free."""
    import math
    A = ramp('#B8935A')
    for y in range(16):
        for x in range(16):
            dx, dy = x - 7.5, (y - 7.5) * 1.15
            d = math.hypot(dx, dy)
            if 2.2 < d <= 6.9:
                a = math.atan2(dy, dx)
                tw = int((a * 9 / math.pi + d * .9) % 2)
                lit = -(dx * .6 + dy * .8) / 7
                i = 3 if lit > .25 else 2 if lit > -.35 else 1
                if abs(d - 4.6) < .5:
                    i = 0
                elif tw:
                    i = min(4, i + 1)
                c.set(x, y, A[i])
    band(c, 11, 12, 14, 14, (A[3], A[1]))
    c.set(15, 14, A[4])
    c.outline()


@icon('yarn')
def yarn(c):
    """A ball of undyed wool yarn, wound in crossing layers, the end trailing."""
    A = ramp('#DDD0B4')
    c.ball(7, 7.5, 6, 6, A)
    for y in range(16):
        for x in range(16):
            if c.get(x, y) is None:
                continue
            i = A.index(c.get(x, y))
            if (x + y < 15 and (x - y) % 3 == 0) or (x + y >= 15 and (x + y) % 3 == 0):
                c.set(x, y, A[max(0, i - 2)])
    c.line(10, 13, 13, 14, A[2]); c.line(13, 14, 15, 12, A[3])
    c.outline()


@icon('dyed_yarn')
def dyed_yarn(c):
    """Three twisted skeins of dyed yarn: madder red, woad blue, weld yellow."""
    for k, col in enumerate(('#C23A30', '#3F68B8', '#DDBE30')):
        A = ramp(col)
        for y in range(1, 15):
            for x in range(4):
                if (y in (1, 14) and x in (0, 3)):
                    continue
                i = (3, 4, 2, 1)[(x + y) % 4]
                if x == 3:
                    i = max(0, i - 1)
                c.set(1 + k * 5 + x, y, A[i])
        c.hline(1 + k * 5, 4 + k * 5, 4, A[0]); c.hline(1 + k * 5, 4 + k * 5, 11, A[0])
    c.outline()


@icon('fiber_cloth')
def fiber_cloth(c):
    """Bast-fibre cloth: a folded length of coarse tan linen, the open weave showing on top."""
    A = LINEN
    c.iso_box(1, 7, 11, 6, 3, A)
    for y in range(4, 7):
        for x in range(2, 15):
            if c.get(x, y) is not None and (x + y) % 2:
                c.set(x, y, A[1] if y > 4 else A[2])
    c.hline(1, 11, 9, A[0]); c.hline(1, 11, 11, A[0])
    c.hline(1, 11, 8, A[3]); c.hline(1, 11, 10, A[3]); c.hline(1, 11, 12, A[1])
    c.set(1, 9, A[2]); c.set(1, 11, A[2])
    c.outline()


@icon('wool_cloth')
def wool_cloth(c):
    """Wool cloth: a thick bolt rolled up and strapped, slate-grey twill, the turns of the roll showing at its end."""
    A = ramp('#73869C'); L = ramp('#C9D2DA'); S = ramp('#7A5234')
    c.cyl_h(5, 3, 13, 12, A)
    c.set(13, 3, None); c.set(13, 12, None); c.vline(14, 5, 10, A[1])
    for y in range(3, 13):
        for x in range(5, 15):
            p = c.get(x, y)
            if p is not None and (x + y) % 3 == 0:
                c.set(x, y, A[max(0, A.index(p) - 1)])
    c.vline(10, 3, 12, S[2]); c.vline(11, 3, 12, S[1]); c.set(10, 4, S[4]); c.set(10, 5, S[3])
    c.ellipse(4.5, 7.5, 3.4, 4.8, L[2])
    G(c, ['..3443.',
          '.341132',
          '3414413',
          '3141141',
          '3141141',
          '3144141',
          '3411141',
          '.344412',
          '..2221.'], L, ox=1, oy=3)
    c.set(8, 5, A[0]); c.set(8, 6, A[0]); c.set(8, 9, A[0]); c.set(8, 10, A[0])
    c.outline()


@icon('clean_cloth')
def clean_cloth(c):
    """A clean dressing cloth: boiled white linen folded square, one corner turned back."""
    A = ramp('#E9ECEA'); B = ramp('#A8C8DC')
    G(c, ['', '',
          '.44444444444....',
          '.444444444432...',
          '.4444444444322..',
          '.44444444443222.',
          '.444444444433321',
          '.cccccccccccccc1',
          '.333333333333221',
          '.333333333322221',
          '.333333332222221',
          '.222222222222211',
          '.111111111111110',
          '.222222222222210'], A, B)
    c.outline()


# ---------------------------------------------------------------- clothing

def knit(c, R, step=2):
    """Flecks a filled garment with lighter stitches so it reads as thick knitted or felted wool."""
    for y in range(16):
        for x in range(16):
            p = c.get(x, y)
            if p in R[1:4] and (x + 2 * y) % 4 == 0:
                c.set(x, y, R[min(4, R.index(p) + 1)])


@icon('fiber_shirt')
def fiber_shirt(c):
    """A thin bast-fibre shirt: short sleeves, a laced slit at the neck, pale tan linen."""
    A = LINEN; T = ramp('#8A6A40')
    G(c, ['',
          '...###....###...',
          '.#####....#####.',
          '######0..0######',
          '#######00#######',
          '################',
          '###.########.###',
          '.##.########.##.',
          '....########....',
          '....########....',
          '....########....',
          '....########....',
          '....########....',
          '....########....'], A)
    c.vline(7, 5, 7, A[0]); c.set(8, 5, T[2]); c.set(7, 6, T[2]); c.set(8, 7, T[2])
    c.hline(5, 10, 12, A[1])
    c.vline(6, 9, 11, A[3])
    c.outline()


@icon('wool_shirt')
def wool_shirt(c):
    """A thick wool shirt: long sleeves, a rolled collar and ribbed cuffs and hem, warm russet."""
    A = ramp('#A0623C'); K = ramp('#E0D2B4')
    G(c, ['',
          '....##mnnm##....',
          '..####lmml####..',
          '.######ll######.',
          '################',
          '################',
          '################',
          '###.########.###',
          '###.########.###',
          '###.########.###',
          '###.########.###',
          'nml.########.nml',
          '....########....',
          '....nmnmnmml....'], A, C=K)
    knit(c, A)
    c.outline()


@icon('fiber_jacket')
def fiber_jacket(c):
    """A bast-fibre jacket: long loose sleeves, open down the front and held by one tie."""
    A = ramp('#C9B88C'); T = ramp('#8A6A40'); I = ramp('#7A6A4A')
    G(c, ['',
          '...###a..a###...',
          '.#####a..a#####.',
          '######aa.a######',
          '#######aa#######',
          '#######aa#######',
          '###.###aa###.###',
          '###.###aa###.###',
          '###.###aa###.###',
          '###.###aa###.###',
          '###.###aa###.###',
          '###.###aa###.###',
          '....###aa###....',
          '....###aa###....'], A, I)
    c.set(8, 3, I[0])
    c.hline(6, 9, 7, T[2]); c.set(7, 8, T[3]); c.set(8, 8, T[1]); c.set(6, 7, T[4])
    c.outline()


@icon('wool_jacket')
def wool_jacket(c):
    """A heavy wool jacket: fleece collar and cuffs, wooden toggles, dark madder red, cut wide."""
    A = ramp('#8A3A30'); K = ramp('#E4D8BC'); I = ramp('#3A2020')
    G(c, ['.....nn..nn.....',
          '...#nnma.mnn#...',
          '.###nmla.lmn###.',
          '####mlaa.alm####',
          '######a.a.######',
          '#######aa#######',
          '###.###aE###.###',
          '###.###aa###.###',
          '###.###aa###.###',
          '###.###aE###.###',
          '###.###aa###.###',
          'nml.###aa###.nml',
          '...####aa####...',
          '...####aa####...',
          '...####aa####...'], A, I, K, E=WOOD[3])
    c.set(8, 4, I[1]); c.set(7, 4, A[2]); c.set(9, 4, A[1])
    knit(c, A)
    c.outline()


@icon('fiber_pants')
def fiber_pants(c):
    """Thin bast-fibre trousers: straight narrow legs and a drawstring waist."""
    A = LINEN; T = ramp('#8A6A40')
    G(c, ['',
          '...##########...',
          '...##########...',
          '...##########...',
          '...##########...',
          '...####00####...',
          '...####..####...',
          '...####..####...',
          '...####..####...',
          '...####..####...',
          '...####..####...',
          '...####..####...',
          '...####..####...',
          '...####..####...',
          '...####..####...'], A)
    c.hline(4, 11, 2, A[1]); c.set(7, 2, T[2]); c.set(8, 2, T[2]); c.set(7, 3, T[3]); c.set(8, 4, T[1])
    c.vline(5, 6, 13, A[3]); c.vline(10, 6, 13, A[3])
    c.outline()


@icon('wool_pants')
def wool_pants(c):
    """Thick wool trousers: wide legs, a leather belt and turned-up cuffs, grey-brown."""
    A = ramp('#7E6A5A'); K = ramp('#D8CCB4'); L = ramp('#5A3A22')
    G(c, ['',
          '..bbbbbbEEbbbb..',
          '..############..',
          '.##############.',
          '.##############.',
          '.##############.',
          '.######00######.',
          '.######..######.',
          '.######..######.',
          '.######..######.',
          '.######..######.',
          '.######..######.',
          '.######..######.',
          '.nmmmml..nmmmml.',
          '.mmllll..mmllll.'], A, L, K, E=GOLD[3])
    c.hline(2, 13, 1, L[2]); c.set(2, 1, L[4]); c.set(7, 1, GOLD[3]); c.set(8, 1, GOLD[1])
    knit(c, A)
    c.outline()


@icon('fiber_shoes')
def fiber_shoes(c):
    """A pair of bast shoes: low slippers plaited from straw-coloured strips."""
    A = ramp('#D0AE62'); S = ramp('#7A5A34')
    shoe = ['.3333......',
            '3aaa33.....',
            '3########..',
            '3#########.',
            '.##########',
            'bbbbbbbbbbb']
    for ox, oy in ((5, 2), (0, 8)):
        G(c, shoe, A, S, ox=ox, oy=oy)
        for y in range(2, 5):
            for x in range(1, 11):
                p = c.get(ox + x, oy + y)
                if p in A[1:] and (x + y) % 2 == 0:
                    c.set(ox + x, oy + y, A[1])
    c.outline()


@icon('wool_shoes')
def wool_shoes(c):
    """A pair of felted wool boots: thick grey ankle boots with a cream turned-down top."""
    A = ramp('#8A7C70'); K = ramp('#E0D4B8'); S = ramp('#4A3A2E')
    boot = ['.nnnn...',
            '.nmml...',
            '.####...',
            '.####...',
            '.#####..',
            '.#######',
            '.#######',
            'aaaaaaaa']
    G(c, boot, A, S, K, ox=7, oy=1)
    G(c, boot, A, S, K, ox=0, oy=6)
    knit(c, A)
    c.outline()


# ---------------------------------------------------------------- pottery

def pot(c, y0, prof, R):
    """A turned pot seen from the side: prof gives its half-width on each row from y0 down."""
    for i, hw in enumerate(prof):
        for x in range(8 - hw, 8 + hw):
            t = (x - 7.5) / max(hw, 1)
            c.set(x, y0 + i, R[3 if t < -.6 else 4 if t < -.25 else 2 if t < .3 else 1 if t < .7 else 0])


@icon('unfired_pot')
def unfired_pot(c):
    """An unfired jar: damp grey-brown clay, wide-mouthed, the coils and finger marks still on it."""
    A = ramp('#8C7C6C')
    pot(c, 3, (5, 4, 5, 6, 7, 7, 7, 6, 5, 4, 4), A)
    c.hline(4, 11, 3, A[0]); c.hline(3, 12, 3, A[3]); c.hline(4, 11, 3, A[0]); c.set(3, 3, A[4])
    for y in (6, 8, 10):
        for x in range(1, 15):
            p = c.get(x, y)
            if p is not None:
                c.set(x, y, A[max(0, A.index(p) - 1)])
    c.outline()


@icon('fired_pot')
def fired_pot(c):
    """A fired clay jar: hard terracotta, narrow neck, rolled rim and two lugs."""
    A = TERRA
    pot(c, 1, (4, 3, 2, 3, 5, 6, 6, 6, 6, 6, 5, 4, 3, 3), A)
    c.hline(5, 10, 1, A[0]); c.set(4, 1, A[4]); c.set(11, 1, A[1])
    c.rect(0, 6, 1, 8, A[2]); c.set(0, 6, A[4]); c.set(1, 7, A[0])
    c.rect(14, 6, 15, 8, A[1]); c.set(14, 7, A[0])
    c.set(5, 6, WHITE[4]); c.set(5, 7, A[4])
    c.outline()


@icon('painted_pot')
def painted_pot(c):
    """A painted jar: cream slip banded in red and black, a zigzag round the belly."""
    A = ramp('#E6D6B0'); R = ramp('#B8402E'); K = ramp('#3A3030')
    prof = (3, 2, 2, 4, 5, 6, 6, 6, 6, 5, 4, 3, 2, 3)
    pot(c, 1, prof, A)
    c.hline(6, 9, 1, K[1])
    for i, hw in enumerate(prof):
        y = 1 + i
        for x in range(8 - hw, 8 + hw):
            sh = 0 if x > 10 else 1
            if y in (3, 12):
                c.set(x, y, K[2 - sh])
            elif y in (5, 9):
                c.set(x, y, R[2 - sh])
            elif y in (6, 7, 8) and (x + (y if y != 8 else 6)) % 2 == 0:
                c.set(x, y, K[2 - sh] if y == 7 else R[2 - sh])
            elif y == 14:
                c.set(x, y, R[1 - sh])
    c.outline()


@icon('pot_lid')
def pot_lid(c):
    """A clay jar lid: a shallow terracotta dome with a knob to lift it by."""
    A = TERRA
    c.ball(7.5, 12, 7.4, 5, A)
    c.rect(0, 13, 15, 15, None)
    c.hline(1, 14, 12, A[1]); c.hline(1, 14, 13, A[0]); c.hline(1, 5, 12, A[2])
    c.rect(7, 6, 8, 7, A[1]); c.set(7, 6, A[2])
    c.ball(7.5, 4, 2.4, 1.9, A)
    c.outline()


@icon('ceramic_shard')
def ceramic_shard(c):
    """A pottery sherd: a broken piece of a painted rim, the pale break showing its thickness."""
    A = TERRA; K = ramp('#E6D6B0'); B = ramp('#3A3030')
    G(c, ['', '',
          '..3444444333....',
          '.34333333332221.',
          '.33333333322221.',
          'mnnnnnnnnnmmmml.',
          '.nEnEnEnEmEmEml.',
          '.mmmmmmmmmlllk..',
          '.333333322221a..',
          '..3333322221a...',
          '..33332221aa....',
          '...332221a......',
          '....3221a.......',
          '.....21a........',
          '......a.........'], A, ramp('#E8B08A'), K, E=B[2])
    c.outline()


# ---------------------------------------------------------------- medicines

@icon('bandage')
def bandage(c):
    """A cloth bandage rolled up tight, the turns showing, with a length unrolled."""
    A = ramp('#E8E0CC')
    G(c, ['', '',
          '....33333.......',
          '...3444443......',
          '..344111443.....',
          '..3414441432....',
          '..3414141432....',
          '..3414411432....',
          '..3441114322....',
          '..3344443221....',
          '...3333322133333',
          '....222221344442',
          '..........222221'], A, ox=-1, oy=1)
    c.set(14, 13, A[1]); c.set(12, 13, A[1])
    c.outline()


@icon('antiseptic')
def antiseptic(c):
    """Antiseptic: a squat blue-glass bottle, corked, with a plain label."""
    B = ramp('#4E86C8')
    c.ball(7.5, 10, 5.6, 4.6, B)
    c.rect(0, 14, 15, 15, None); c.hline(4, 11, 13, B[0])
    c.rect(6, 3, 9, 5, B[2]); c.vline(6, 3, 5, B[4]); c.vline(9, 3, 5, B[1])
    c.hline(5, 10, 3, B[3]); c.set(10, 3, B[1])
    c.rect(6, 1, 9, 2, WOOD[2]); c.hline(6, 8, 1, WOOD[4]); c.vline(9, 1, 2, WOOD[1])
    c.rect(5, 9, 10, 11, CREAM[3]); c.hline(5, 10, 11, CREAM[1]); c.hline(6, 9, 10, B[1])
    c.set(3, 8, WHITE[4]); c.set(4, 7, WHITE[4])
    c.outline()


@icon('painkiller')
def painkiller(c):
    """An analgesic: a folded paper of powder and two pressed white tablets, each scored across."""
    P = ramp('#D8C29A'); W = ramp('#F0F0EA'); S = ramp('#B04A3A')
    G(c, ['..3444444433....',
          '.34443333332....',
          '.3444333a3322...',
          '.3443aaaaa222...',
          '.34333a3a3221...',
          '.3333332222210..',
          '..2222222111....'], P, S, oy=1)
    G(c, ['.3443.',
          '344432',
          '111110',
          '333221',
          '.2210.'], W, ox=1, oy=9)
    G(c, ['.3443.',
          '344432',
          '111110',
          '333221',
          '.2210.'], W, ox=9, oy=8)
    c.outline()


@icon('febrifuge')
def febrifuge(c):
    """Fever-bark draught: a tall corked phial of bitter red-brown liquor with a tag on a string."""
    L = ramp('#A8482E')
    c.cyl_v(5, 4, 10, 13, GLASS)
    c.set(5, 13, None); c.set(10, 13, None)
    for y in range(6, 14):
        for x in range(6, 10):
            if c.get(x, y) is not None:
                c.set(x, y, L[3 if x == 6 else 2 if x < 9 else 1])
    c.hline(6, 9, 6, L[4]); c.hline(6, 9, 13, L[0])
    c.rect(6, 3, 9, 3, GLASS[1]); c.hline(5, 10, 3, GLASS[3])
    c.rect(6, 1, 9, 2, WOOD[2]); c.hline(6, 8, 1, WOOD[4]); c.vline(9, 1, 2, WOOD[1])
    c.set(5, 5, WHITE[4]); c.set(5, 6, WHITE[4]); c.set(5, 7, WHITE[4])
    c.line(11, 4, 13, 6, DARKWOOD[1]); c.rect(12, 7, 14, 9, CREAM[3]); c.hline(12, 14, 9, CREAM[1]); c.set(13, 8, L[2])
    c.outline()


@icon('antitoxin')
def antitoxin(c):
    """Antitoxin: a glass syringe charged with straw-yellow serum, steel needle and plunger."""
    S = ramp('#E0D060'); M = ramp('#A9B2BE')
    c.line(0, 15, 4, 11, M[3])
    band(c, 3, 11, 9, 5, (GLASS[4], S[3], S[2], GLASS[1]), off=(1, 0))
    c.line(4, 12, 6, 12, M[1]); c.set(3, 12, M[2])
    c.line(8, 3, 13, 8, M[2]); c.line(8, 4, 12, 8, M[1])
    band(c, 11, 4, 13, 2, (M[3], M[1]), off=(1, 0))
    c.line(11, 0, 15, 4, M[4]); c.line(12, 0, 15, 3, M[2])
    c.outline()


@icon('antibiotic')
def antibiotic(c):
    """An antibiotic: an amber glass pill bottle with a white cap and label, one capsule beside it."""
    A = ramp('#B8742E'); W = ramp('#ECECE6'); R = ramp('#C83A34')
    c.cyl_v(2, 5, 9, 14, A)
    c.rect(3, 4, 8, 4, A[1]); c.set(3, 4, A[3])
    c.rect(3, 1, 8, 3, W[2]); c.hline(3, 8, 1, W[4]); c.vline(8, 2, 3, W[0]); c.hline(3, 7, 3, W[1])
    c.rect(2, 8, 9, 11, W[3]); c.vline(9, 8, 11, W[1]); c.vline(8, 8, 11, W[2]); c.hline(3, 6, 9, R[2]); c.hline(3, 5, 10, W[1])
    c.set(3, 6, WHITE[4])
    G(c, ['.34a.',
          '344ba',
          '.32b.'], W, R, ox=11, oy=11)
    c.cyl_h(11, 11, 15, 13, W)
    c.cyl_h(13, 11, 15, 13, R)
    c.set(11, 11, None); c.set(11, 13, None); c.set(15, 11, None); c.set(15, 13, None)
    c.outline()


# ---------------------------------------------------------------- ornaments and art

@icon('amber_pendant')
def amber_pendant(c):
    """An amber pendant: a honey-gold drop in a small bezel on a leather thong."""
    A = ramp('#E8902A'); L = ramp('#7A5234')
    c.line(3, 0, 7, 7, L[2]); c.line(12, 0, 8, 7, L[1])
    c.rect(7, 7, 8, 8, GOLD[2]); c.set(7, 7, GOLD[4]); c.set(8, 8, GOLD[1])
    G(c, ['...33...',
          '..3443..',
          '.344332.',
          '.3443221',
          '.3433221',
          '..33221.',
          '...211..'], A, ox=4, oy=8)
    c.set(6, 10, WHITE[4]); c.set(9, 12, A[0])
    c.outline()


@icon('lapis_amulet')
def lapis_amulet(c):
    """A lapis amulet: a deep blue tablet flecked with gold, framed in gold on a fine chain."""
    B = ramp('#2E52B4')
    for i in range(6):
        c.set(2 + i, i, GOLD[3 if i % 2 else 1]); c.set(13 - i, i, GOLD[2 if i % 2 else 1])
    c.box(3, 6, 12, 14, GOLD)
    c.set(3, 6, None); c.set(12, 6, None); c.set(3, 14, None); c.set(12, 14, None)
    c.rect(5, 8, 10, 12, B[2]); c.hline(5, 10, 8, B[3]); c.vline(5, 8, 12, B[3]); c.hline(6, 10, 12, B[1]); c.vline(10, 9, 12, B[1])
    c.set(5, 8, B[4]); c.set(7, 10, GOLD[4]); c.set(9, 9, GOLD[3]); c.set(8, 11, B[4]); c.set(6, 11, GOLD[3])
    c.outline()


@icon('malachite_beads')
def malachite_beads(c):
    """Malachite beads: a ring of big banded green beads on a cord."""
    import math
    A = ramp('#2FA06C')
    for k in range(8):
        a = math.pi * 2 * k / 8 + math.pi / 8
        cx, cy = 7.5 + math.cos(a) * 5.6, 7.5 + math.sin(a) * 5.6
        G(c, ['.34.', '3431', '3212', '.10.'], A, ox=round(cx - 1.5), oy=round(cy - 1.5))
    c.outline()


@icon('shell_beads')
def shell_beads(c):
    """Shell beads: a string of white and pink shell discs with a ribbed scallop hanging from it."""
    import math
    W = ramp('#F0E8DC'); P = ramp('#E89A94'); L = ramp('#7A5234')
    for k in range(11):
        a = math.pi * (1.5 + (k - 5) * .17)
        x, y = round(7 + math.cos(a) * 6), round(6.5 - math.sin(a) * -6)
        R = P if k % 2 else W
        c.set(x, y, R[3]); c.set(x + 1, y, R[2]); c.set(x, y + 1, R[2]); c.set(x + 1, y + 1, R[1])
    c.outline()
    c2 = ['..aa...',
          '.34343.',
          '3434342',
          '3424241',
          '.32421.',
          '..221..']
    G(c, c2, P, L, ox=4, oy=9)
    c.outline()


@icon('pearl_necklace')
def pearl_necklace(c):
    """A pearl necklace: a hanging strand of round white pearls, largest at the centre, on a gold clasp."""
    W = ramp('#F2EEE8'); S = ramp('#B8B4C8')
    for x, y, r in ((2, 2, 1.1), (2, 5, 1.1), (3, 8, 1.2), (5, 11, 1.4), (7.5, 12.5, 1.9), (10, 11, 1.4), (12, 8, 1.2),
                    (13, 5, 1.1), (13, 2, 1.1)):
        c.ball(x, y, r, r, [S[1], S[2], W[2], W[3], W[4]])
    c.rect(2, 0, 2, 0, GOLD[3]); c.rect(13, 0, 13, 0, GOLD[2])
    c.outline()


@icon('topaz_ring')
def topaz_ring(c):
    """A topaz ring: a silver band with a cut golden topaz held in claws."""
    M = ramp('#C4C8D2'); T = ramp('#F0AA2A')
    for y in range(16):
        for x in range(16):
            d = ((x - 7.5) ** 2 + (y - 10) ** 2) ** .5
            if 2.7 < d <= 4.9:
                c.set(x, y, M[4 if x + y < 14 else 3 if x + y < 17 else 2 if x + y < 21 else 1])
    G(c, ['..344..',
          '.34432.',
          '3443221',
          '.33221.',
          'a.221.a'], T, M, ox=4, oy=1)
    c.set(6, 2, WHITE[4]); c.set(6, 3, WHITE[4])
    c.outline()


@icon('stone_figurine')
def stone_figurine(c):
    """A stone figurine: a small carved woman, round-headed and broad-hipped, arms folded."""
    A = STONE
    G(c, ['......###.......',
          '.....#####......',
          '......###.......',
          '.....#####......',
          '....#######.....',
          '...#########....',
          '...#########....',
          '....#######.....',
          '...#########....',
          '..###########...',
          '..###########...',
          '...#########....',
          '....###.###.....',
          '....###.###.....',
          '.....##.##......'], A)
    c.hline(5, 9, 6, A[1]); c.set(4, 5, A[1]); c.set(10, 5, A[0]); c.set(7, 9, A[0]); c.set(6, 4, A[4]); c.set(8, 4, A[1])
    c.outline()


@icon('wooden_toy')
def wooden_toy(c):
    """A carved wooden toy: a little horse on a wheeled board."""
    A = WOOD; D = DARKWOOD
    G(c, ['...........##...',
          '..........####..',
          '.........a#####.',
          '.........a##.##.',
          '........a###....',
          '...#########....',
          '..##########....',
          '.a##########....',
          '.a.########.....',
          '.a.###..###.....',
          '...##....##.....',
          '...##....##.....',
          '..bbbbbbbbbbb...',
          '..cb.....cb.....',
          '..ba.....ba.....'], A, D)
    c.set(12, 2, D[0])
    c.hline(2, 12, 12, D[2]); c.hline(2, 11, 12, D[3]); c.rect(3, 13, 4, 14, D[1]); c.rect(10, 13, 11, 14, D[1])
    c.set(2, 13, None); c.set(2, 14, None); c.set(9, 13, None); c.set(9, 14, None)
    c.set(3, 13, D[3]); c.set(10, 13, D[3])
    c.outline()


@icon('tapestry')
def tapestry(c):
    """A tapestry hung from a rod: a red border round a woven scene of sun, sky and hills, fringed below."""
    R = ramp('#B03A32'); B = ramp('#3F68B8'); H = ramp('#4E9A52')
    c.hline(0, 15, 1, DARKWOOD[2]); c.set(0, 1, DARKWOOD[4]); c.set(15, 1, DARKWOOD[0])
    c.rect(2, 2, 13, 12, R[2]); c.vline(2, 2, 12, R[3]); c.vline(13, 2, 12, R[1]); c.hline(2, 13, 12, R[1])
    for x in range(3, 13, 2):
        c.set(x, 3, GOLD[3]); c.set(x, 11, GOLD[2])
    G(c, ['33333333',
          '33de3333',
          '33dd3322',
          'l3333mll',
          'mml3mmml',
          'mmmmllll'], B, GOLD, H, ox=4, oy=4)
    for x in range(2, 14, 2):
        c.vline(x, 13, 14, GOLD[2]); c.set(x, 13, GOLD[3])
    c.outline()
