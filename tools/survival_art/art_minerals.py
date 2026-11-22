"""Survival icons: minerals, ores at each stage of dressing, metal ingots and pigs, and bulk chemicals.

Minerals are drawn in their real habit and colour. A crushed ore is a heap of angular fragments, the
roasted ore is the same heap burnt dark with fire still in its crevices. Ingots differ in form, not
only in tint, and every chemical has its own container.
"""
from pixel import (BRASS, CLOTH, DARK, FIRE, GLASS, IRON, PAPER, RED, STEEL, STONE, WHITE, WOOD,
                   icon, mix, ramp)

SNOW = [(132, 140, 160), (176, 182, 196), (214, 218, 222), (240, 240, 236), (255, 255, 255)]
ICE = [(104, 124, 156), (160, 180, 204), (206, 222, 234), (234, 242, 248), (255, 255, 255)]
LIME = [(146, 140, 138), (190, 184, 174), (226, 221, 208), (245, 242, 232), (255, 255, 255)]
LEAD = ramp('#667080')
TINW = [(112, 110, 104), (160, 160, 152), (206, 208, 200), (232, 234, 226), (255, 255, 250)]
SILV = [(84, 92, 120), (138, 148, 174), (194, 202, 216), (230, 235, 242), (255, 255, 255)]
ALU = [(96, 108, 128), (150, 162, 180), (198, 208, 220), (226, 233, 240), (250, 252, 255)]
YELLOW = ramp('#E2B93A')
CORK = ramp('#B98E5E')
BROWNGLASS = ramp('#8A4E22')
EARTH = ramp('#7A5638')
SOOT = [(14, 12, 16), (32, 28, 32), (54, 48, 52), (86, 78, 80), (130, 122, 122)]


def G(c, rows, A, B=None, C=None, D=None, ox=0, oy=0, **extra):
    """Stamp a character grid. '0'-'4' index ramp A, 'a'-'e' ramp B, 'k'-'o' ramp C, 'v'-'z' ramp D, capitals
    come from extra. '#' is ramp A shaded by where the shape's edge lies (light top left, dark bottom right)."""
    key = {}
    for chars, R in (('01234', A), ('abcde', B), ('klmno', C), ('vwxyz', D)):
        if R:
            for ch, col in zip(chars, R):
                key[ch] = col
    key.update(extra)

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


def spans(*parts):
    """A side-on profile as {y: (x0, x1)} from (y0, y1, x0, x1) pieces."""
    d = {}
    for y0, y1, x0, x1 in parts:
        for y in range(y0, y1 + 1):
            d[y] = (x0, x1)
    return d


def solid(c, sp, R):
    """An opaque turned body: shaded across each row like an upright cylinder."""
    for y, (x0, x1) in sp.items():
        w = x1 - x0
        for x in range(x0, x1 + 1):
            t = (x - x0) / w if w else .5
            c.set(x, y, R[3 if t < .2 else 4 if t < .35 else 2 if t < .65 else 1 if t < .9 else 0])


def glass(c, sp, R=GLASS):
    """An empty glass body: pale inside, a brighter left wall, a darker right wall."""
    for y, (x0, x1) in sp.items():
        for x in range(x0, x1 + 1):
            c.set(x, y, R[4] if x == x0 else R[2] if x == x1 else R[3])


def liquid(c, sp, top, L, inset=1, surface=True):
    """Fills a profile with liquid from row `top` down, leaving `inset` pixels of wall each side."""
    last = max(sp)
    for y, (x0, x1) in sp.items():
        if y < top or (y == last and inset):
            continue
        a, b = x0 + inset, x1 - inset
        for x in range(a, b + 1):
            t = (x - a) / (b - a) if b > a else .5
            c.set(x, y, L[4] if (surface and y == top) else L[3] if t < .3 else L[2] if t < .72 else L[1])


def cube(c, x, y, w, h, d, R):
    """A crystal cube: front face w x h with its top left corner at (x, y), a bright top d deep, a dark right side."""
    c.rect(x, y, x + w - 1, y + h - 1, R[2])
    c.vline(x, y, y + h - 1, R[3])
    c.hline(x, x + w - 1, y + h - 1, R[1])
    for i in range(1, d + 1):
        c.hline(x + i, x + w - 1 + i, y - i, R[4] if i < d or d == 1 else R[3])
        c.vline(x + w - 1 + i, y - i + 1, y + h - 1 - i, R[1] if i < d else R[0])
    c.hline(x, x + w - 1, y, R[3])
    c.set(x, y, R[4])


FRAGS = {
    'a': ['.43.', '3321', '.210'],
    'b': ['43.', '321', '.10'],
    'c': ['432', '210'],
    'd': ['.433.', '33221', '.2110'],
    'e': ['42', '10'],
    'f': ['.4.', '332', '210'],
    'g': ['..443.', '.44332', '333221', '.22110'],
    'h': ['.44..', '43321', '33221', '.2110'],
}

CONE = [('f', 6, 3, 0), ('b', 4, 6, 1), ('a', 7, 6, 0), ('a', 2, 9, 0), ('c', 6, 9, 2), ('d', 8, 9, 1),
        ('d', 1, 12, 1), ('a', 5, 12, 0), ('b', 9, 12, 2), ('a', 11, 12, 0)]
LOW = [('g', 5, 4, 0), ('h', 1, 7, 1), ('g', 9, 7, 0), ('d', 5, 8, 2), ('d', 1, 11, 0), ('g', 5, 11, 1),
       ('h', 10, 11, 2)]
GRAVEL = [(k, x, y, n) for k, x, y, n in (
    ('c', 6, 5, 0), ('e', 9, 5, 2),
    ('e', 4, 7, 1), ('c', 6, 7, 0), ('b', 9, 6, 1), ('e', 11, 8, 0),
    ('c', 2, 9, 0), ('e', 5, 9, 2), ('c', 7, 9, 1), ('c', 10, 10, 0),
    ('e', 1, 11, 1), ('c', 3, 11, 0), ('e', 6, 11, 0), ('c', 8, 11, 2), ('e', 11, 12, 1), ('e', 13, 11, 0),
    ('c', 1, 13, 0), ('e', 4, 13, 1), ('c', 6, 13, 0), ('e', 9, 13, 0), ('c', 11, 13, 1))]


def heap(c, places, ramps, fill):
    """Fragments stamped back to front; what shows between them is filled with `fill` (a colour or two to alternate)."""
    for kind, x, y, n in places:
        R = ramps[n % len(ramps)]
        for j, row in enumerate(FRAGS[kind]):
            for i, ch in enumerate(row):
                if ch != '.':
                    c.set(x + i, y + j, R[int(ch)])
    fills = fill if isinstance(fill, list) else [fill]
    for y in range(16):
        xs = [x for x in range(16) if c.get(x, y) is not None]
        if xs:
            for x in range(min(xs), max(xs) + 1):
                if c.get(x, y) is None:
                    c.set(x, y, fills[(x + y) % len(fills)])


# ---------------------------------------------------------------- minerals

@icon('alum')
def alum(c):
    """Clear octahedra of alum: one large, one small."""
    A = [(110, 116, 158), (164, 170, 204), (210, 216, 234), (238, 241, 248), (255, 255, 255)]
    G(c, ['',
          '......43........',
          '.....4432.......',
          '....443322......',
          '...44433222.....',
          '..4444332222....',
          '.444443322222...',
          '.333332211111...',
          '..3333221111....',
          '...33322111.43..',
          '....332211.4432.',
          '.....3221.33221.',
          '......21...321..',
          '............1...'], A, oy=1)
    c.outline()


@icon('bauxite')
def bauxite(c):
    """A red-brown earthy lump studded with pale round pisoliths."""
    A = ramp((170, 82, 54)); B = ramp((226, 196, 150))
    G(c, ['', '',
          '.....######.....',
          '...##dc######...',
          '..###cb###dc##..',
          '.#########cb###.',
          '.##dc##dc######.',
          '.##cb##cb###dc#.',
          '.###########cb#.',
          '.#dc###dc######.',
          '.#cb###cb##dc##.',
          '..#########cb#..',
          '...####dc####...',
          '.....##cb##.....'], A, B, oy=1)
    c.outline()


@icon('borax')
def borax(c):
    """A sheet of white playa crust, cracked into plates, with the dried mud showing under its edge."""
    M = ramp((176, 146, 104))
    G(c, ['', '', '',
          '....4444..44....',
          '..4444044444444.',
          '.44444044440444.',
          '.44400044004444.',
          '.4404444044443..',
          '.33044444044433.',
          '.00334400044330.',
          '.33303330333332.',
          '.c3330330333ccb.',
          '.bccc333333cbba.',
          '...bbbbbbbbba...'], SNOW, M)
    c.outline()


@icon('boron_oxide')
def boron_oxide(c):
    """Colourless boric glass, broken into sharp shards."""
    A = [(86, 120, 150), (140, 178, 200), (190, 222, 232), (226, 242, 246), (255, 255, 255)]
    G(c, ['',
          '.........4......',
          '........43......',
          '...4....432.....',
          '...43..4432.....',
          '...432.4432..4..',
          '..4432.44321.43.',
          '..44321443214432',
          '.443214433214321',
          '.443214332144321',
          '.433214322143321',
          '.33221332213221.',
          '..2211221112211.',
          '...111.111.111..'], A, oy=1, ox=-1)
    c.outline()


@icon('cassiterite')
def cassiterite(c):
    """Squat black-brown tin-stone crystals with a hard bright lustre, on a little white quartz."""
    A = [(14, 10, 12), (38, 27, 25), (66, 46, 38), (106, 80, 64), (244, 236, 222)]
    G(c, ['',
          '......3.........',
          '.....4321.......',
          '....343211......',
          '...34332110.....',
          '..3443221100....',
          '..34332211003...',
          '..343322110421..',
          '..3433221134210.',
          '..3433221132210.',
          '..3332221122110.',
          '.dd32221c12211c.',
          '.dcdd21dcc2110c.',
          '..ccbbcccbbccb..'], A, SNOW, oy=1)
    c.outline()


@icon('cryolite')
def cryolite(c):
    """Ice stone: a waxy white cleavage block with a few brown specks of siderite in it."""
    c.poly([(2, 7), (3, 13), (8, 14), (8, 8)], ICE[3])
    c.poly([(8, 8), (8, 14), (13, 12), (14, 6)], ICE[1])
    c.poly([(5, 2), (10, 2), (14, 6), (8, 8), (2, 7)], ICE[4])
    c.line(2, 7, 8, 8, ICE[4]); c.line(8, 8, 8, 14, ICE[2]); c.line(8, 8, 14, 6, ICE[3])
    c.line(4, 12, 7, 13, ICE[2]); c.line(9, 13, 13, 12, ICE[0]); c.line(13, 8, 13, 11, ICE[0])
    c.line(5, 3, 9, 3, ICE[3]); c.line(4, 9, 6, 9, ICE[4])
    S = ramp((150, 92, 44))
    c.dots([(5, 11), (6, 11)], S[2]); c.set(6, 12, S[1]); c.dots([(10, 10), (11, 10)], S[1]); c.set(9, 5, S[3]); c.set(10, 5, S[2])
    c.outline()


@icon('fluorite')
def fluorite(c):
    """Fluorspar cubes: a big purple one zoned with green, a green one grown into its corner."""
    P = ramp((150, 96, 200)); V = ramp((86, 190, 130))
    cube(c, 1, 6, 8, 8, 3, P)
    c.hline(2, 8, 10, V[2]); c.hline(2, 8, 11, V[3]); c.set(1, 10, V[3]); c.set(1, 11, V[4])
    c.vline(9, 9, 10, V[1]); c.vline(10, 8, 9, V[1]); c.vline(11, 7, 8, V[0])
    c.set(3, 8, WHITE[4]); c.set(2, 7, WHITE[4]); c.set(3, 7, P[4])
    cube(c, 8, 10, 5, 4, 2, V)
    c.set(9, 11, WHITE[4])
    c.outline()


@icon('galena')
def galena(c):
    """Lead glance: bright lead-grey cubes stepped one on another."""
    A = [(38, 42, 60), (82, 90, 112), (136, 146, 166), (194, 204, 218), (248, 251, 255)]
    cube(c, 1, 8, 7, 6, 3, A)
    cube(c, 4, 4, 4, 3, 2, A)
    cube(c, 9, 10, 4, 4, 2, A)
    c.hline(2, 5, 11, A[1]); c.vline(5, 11, 13, A[1])       # a cleavage step on the big face
    c.rect(2, 12, 4, 13, A[3]); c.hline(2, 4, 13, A[2])
    c.set(2, 9, A[4]); c.set(3, 9, A[4]); c.set(10, 11, A[4])
    c.outline()


@icon('hematite')
def hematite(c):
    """Kidney ore: swelling red-black lobes with a dull shine."""
    A = [(44, 14, 20), (96, 30, 32), (146, 52, 44), (196, 100, 82), (244, 200, 180)]
    c.ball(9.5, 5.5, 3.2, 3, A)
    c.ball(4.5, 6.5, 3.4, 3.2, A)
    c.ball(11, 10, 3.6, 3.6, A)
    c.ball(6, 10.5, 4.6, 3.6, A)
    c.hline(3, 12, 14, A[0]); c.hline(2, 3, 13, A[0])
    c.set(3, 5, WHITE[4]); c.set(8, 4, WHITE[4]); c.set(4, 9, A[4])
    c.outline()


@icon('malachite')
def malachite(c):
    """A sawn and polished lump: light and dark green bands ringing two eyes."""
    A = [(10, 62, 52), (22, 104, 76), (44, 150, 100), (104, 196, 140), (190, 236, 196)]
    seq = [4, 3, 1, 2, 0, 3, 1, 2, 0]
    for y in range(16):
        for x in range(16):
            a = ((x - 5.5) / 4.8) ** 2 + ((y - 7.5) / 5.4) ** 2
            b = ((x - 10.5) / 3.9) ** 2 + ((y - 9.8) / 3.9) ** 2
            if a <= 1 or b <= 1:
                d1 = ((x - 5) ** 2 + (y - 7) ** 2) ** .5
                d2 = ((x - 11) ** 2 + (y - 10) ** 2) ** .5 + 1.5
                c.set(x, y, A[seq[int(min(d1, d2) * 1.25)]])
    c.set(3, 4, WHITE[4]); c.set(4, 3, WHITE[4])
    c.outline()


@icon('murex')
def murex(c):
    """A spiny dye whelk: knobbed spire, thorns on the whorl, a long canal, purple at the mouth."""
    A = ramp((214, 188, 150)); P = ramp((132, 58, 150))
    G(c, ['........3.......',
          '.......432......',
          '......43321.....',
          '...4.4433221.3..',
          '...3443332212...',
          '.4..4333aa221...',
          '.3443332ba2213..',
          '...43332baa212..',
          '.4.43332bba21...',
          '.34433322ba213..',
          '...4333221a1.2..',
          '....433221......',
          '.....43221......',
          '......4321......',
          '......321.......'], A, P, oy=0)
    c.outline()


@icon('pearl')
def pearl(c):
    """A pearl lying in half an oyster shell."""
    N = [(104, 100, 130), (160, 162, 190), (204, 212, 228), (232, 238, 242), (255, 255, 255)]
    S = ramp((96, 86, 74)); A = [(150, 126, 160), (198, 180, 204), (234, 222, 232), (250, 246, 246), (255, 255, 255)]
    G(c, ['', '', '',
          '.....mmmmmm.....',
          '...mm433334mm...',
          '..m4332222334m..',
          '.m433zzzz22334l.',
          '.m32zzzyyx2233l.',
          '.m32zzyyxw1233l.',
          '.l33yyxxwv1233l.',
          '.l433xwwv11334k.',
          '..l43311112343k.',
          '...llk4444kkk...',
          '.....kkkkkk.....'], N, None, S, A, oy=1)
    c.set(6, 8, WHITE[4])
    c.outline()


@icon('pyrite')
def pyrite(c):
    """Fool's gold: brassy cubes with striped faces."""
    A = [(92, 66, 20), (150, 114, 34), (206, 168, 62), (236, 208, 110), (255, 246, 190)]
    cube(c, 1, 5, 9, 9, 3, A)
    for y in (7, 9, 11):
        c.hline(3, 8, y, A[1])
    c.vline(11, 5, 10, A[0])
    c.line(4, 3, 10, 3, A[3])
    cube(c, 9, 10, 4, 4, 2, A)
    c.vline(10, 11, 13, A[1]); c.vline(12, 11, 13, A[1])
    c.set(2, 6, WHITE[4]); c.set(3, 6, WHITE[4]); c.set(2, 7, WHITE[4])
    c.outline()


@icon('salt')
def salt(c):
    """Rock salt: a pinkish hopper cube, its face sunk in steps."""
    A = [(150, 106, 118), (208, 158, 160), (242, 208, 200), (251, 234, 228), (255, 255, 255)]
    cube(c, 2, 5, 10, 9, 3, A)
    c.rect(4, 7, 9, 11, A[1]); c.hline(4, 9, 11, A[3]); c.vline(9, 7, 11, A[3])
    c.rect(5, 8, 8, 10, A[2]); c.hline(5, 8, 8, A[1]); c.vline(5, 8, 10, A[1])
    c.rect(6, 9, 7, 9, A[0])
    c.set(3, 6, WHITE[4])
    c.outline()


@icon('sulfur')
def sulfur(c):
    """Sharp yellow double-pointed brimstone crystals on a scrap of pale rock."""
    A = [(150, 98, 10), (206, 156, 16), (242, 208, 36), (252, 232, 100), (255, 250, 200)]
    G(c, ['.......4........',
          '......432.......',
          '..4...4321......',
          '.432.4432211.4..',
          '.43214432210432.',
          '.43214332210432.',
          '.3321.3221104321',
          '.3221.2211.33210',
          '.d21dd.11cd3221.',
          '.ddcddccccdc21c.',
          '..cccbcccbbccb..',
          '....bbbbbbbb....'], A, STONE, oy=2, ox=-1)
    c.outline()


@icon('topaz')
def topaz(c):
    """A golden topaz crystal: a striped prism with a wedge top, a small one at its foot."""
    A = [(140, 62, 10), (204, 110, 20), (240, 160, 40), (252, 204, 100), (255, 244, 200)]
    G(c, ['.....4..........',
          '.....443........',
          '....34432.......',
          '....3443221.....',
          '....34432211....',
          '....34432211....',
          '....23321100....',
          '....34432211....',
          '....34432211....',
          '.43.34432211....',
          '4432344322113...',
          '4432233211003...',
          '4332344322113...',
          '.322.3322111....'], A, oy=1, ox=2)
    c.outline()


@icon('wolframite')
def wolframite(c):
    """Black bladed wolfram crystals fanning out of white vein quartz."""
    A = [(10, 9, 14), (34, 30, 38), (62, 56, 64), (116, 108, 116), (216, 210, 218)]
    G(c, ['',
          '......42........',
          '..42..321..42...',
          '..321.321..321..',
          '..321.3210.3210.',
          '...3214321.3210.',
          '...32143213210..',
          '....3213213210..',
          '....321321321...',
          '....32132132....',
          '.dd.3213213.dd..',
          '.ddcd32132cddcc.',
          '.cccbbcccbbccb..'], A, SNOW, oy=1)
    c.outline()


@icon('loose_stone')
def loose_stone(c):
    """One water-worn cobble."""
    A = ramp((150, 148, 140))
    c.ball(7.5, 9, 6.4, 4.6, A)
    c.line(4, 8, 7, 10, A[1]); c.line(7, 10, 9, 10, A[1])
    c.dots([(10, 7), (5, 11), (11, 10)], A[3]); c.dots([(8, 7), (3, 9)], A[1])
    c.outline()


@icon('loose_stones')
def loose_stones(c):
    """A handful of stones: three cobbles of different rock."""
    A = ramp((150, 148, 140)); B = ramp((168, 150, 124)); D = ramp((108, 112, 122))
    c.ball(8, 5.5, 3.6, 3, B)
    c.ball(4.5, 10.5, 3.8, 3.2, A)
    c.ball(11, 11, 3.6, 2.8, D)
    c.set(5, 11, A[1]); c.set(11, 10, D[3])
    c.outline()


@icon('coke')
def coke(c):
    """A silvery grey lump of coke, full of holes."""
    A = [(22, 22, 28), (58, 60, 68), (98, 102, 110), (146, 150, 158), (204, 208, 214)]
    G(c, ['', '',
          '......####......',
          '...#########....',
          '..###0####0###..',
          '.####4###0#####.',
          '.#0#####4###0##.',
          '.###0#########..',
          '..####0###0###..',
          '.###0####4###0#.',
          '.######0######..',
          '..##0#####0##...',
          '...#####0###....',
          '.....####.......'], A)
    c.outline()


@icon('oil_sand')
def oil_sand(c):
    """A sticky black clod of tar sand, grains showing, bitumen oozing from under it."""
    A = [(8, 8, 12), (30, 26, 26), (58, 48, 42), (96, 80, 66), (190, 196, 210)]
    S = ramp((196, 160, 104))
    G(c, ['', '', '', '',
          '....######......',
          '..####c######...',
          '.###4#####c###..',
          '.#c######4####..',
          '.#####c#####c##.',
          '.##4#######4###.',
          '.#####c########.',
          '..############0.',
          '.00000########00',
          '..0004000000000.'], A, S)
    c.outline()


# ---------------------------------------------------------------- ores: crushed, roasted

@icon('crushed_copper')
def crushed_copper(c):
    """A cone of broken copper ore: green malachite, a little blue azurite, brown rock."""
    heap(c, CONE, [ramp((52, 160, 108)), ramp((140, 104, 72)), ramp((58, 96, 190))], (30, 62, 50))
    c.outline()


@icon('roasted_copper')
def roasted_copper(c):
    """The same cone after the roasting stall: burnt black and red, fire still in the cracks."""
    heap(c, CONE, [SOOT, ramp((122, 52, 44)), ramp((70, 60, 66))], [FIRE[1], FIRE[3]])
    c.outline()


@icon('crushed_iron')
def crushed_iron(c):
    """A low heap of big rusty lumps of ironstone."""
    heap(c, LOW, [ramp((168, 92, 48)), ramp((196, 136, 60)), ramp((136, 60, 44))], (70, 34, 26))
    c.outline()


@icon('roasted_iron')
def roasted_iron(c):
    """The heap calcined: purple-black lumps with a red glow between them."""
    heap(c, LOW, [ramp((88, 50, 62)), SOOT, ramp((116, 44, 40))], [FIRE[1], FIRE[3]])
    c.outline()


@icon('crushed_tin')
def crushed_tin(c):
    """Tin ore stamped small: a mound of black-brown gravel with white quartz in it."""
    heap(c, GRAVEL, [ramp((74, 54, 46)), ramp((120, 92, 70)), SNOW], (26, 20, 20))
    c.outline()


@icon('roasted_tin')
def roasted_tin(c):
    """The gravel burnt: sooty, ash-grey, embers through it."""
    heap(c, GRAVEL, [SOOT, ramp((96, 52, 40)), ramp((150, 146, 140))], [FIRE[1], FIRE[3], (26, 20, 20)])
    c.outline()


# ---------------------------------------------------------------- metal

@icon('iron_bloom')
def iron_bloom(c):
    """A spongy bloom fresh from the bloomery: glowing iron under a black crust of slag."""
    S = ramp((70, 54, 52))
    G(c, ['....bb.........',
          '..bc33b..cb....',
          '.b3443cbb43b...',
          'bc34a2344433cb.',
          'c344223a4a323b.',
          'b3432443b2233a.',
          'b3443a34423a2a.',
          '.b3423344a232a.',
          '.ab22a33223b2a.',
          '..ab3322a2222a.',
          '.aab2a2222b1a..',
          '..aaab1211aa...',
          '.....aaaaa.....'], FIRE, S, ox=1, oy=1)
    c.outline()


@icon('pig_iron')
def pig_iron(c):
    """Pigs still on the sow: a runner of rough cast iron with three pigs branching from it."""
    A = [(26, 24, 30), (58, 54, 58), (92, 86, 88), (132, 124, 122), (176, 168, 164)]
    R = ramp((150, 84, 48))
    G(c, ['..43334333433.',
          '.4333233323321',
          '43222212221221',
          '3322c212221c21',
          '32222212c21211',
          '32c22212221210',
          '.2111101110110',
          '..00000000000.'], A, R, ox=1, oy=5)
    c.outline()


@icon('lead_ingot')
def lead_ingot(c):
    """A dull blue-grey pig of lead with a lifting lug cast on each end."""
    A = LEAD
    G(c, ['...4444444433.',
          '..333333333321',
          '44333333333221',
          '33222222222100',
          '21222222222100',
          '..22111111210.',
          '..22222222110.',
          '..11111111000.',
          '...000000000..'], A, ox=1, oy=5)
    c.outline()


@icon('tin_ingot')
def tin_ingot(c):
    """A bright slab of block tin lying aslant, the smelter's round stamp struck in it."""
    A = TINW
    G(c, ['',
          '..444...........',
          '.4444443........',
          '.34444444.......',
          '.2334411443.....',
          '..223414414443..',
          '...2234114444431',
          '.....22344444321',
          '......2233443210',
          '........22332110',
          '..........22110.',
          '...........110..'], A, ox=-0, oy=2)
    c.outline()


@icon('silver')
def silver(c):
    """A small bar of fine silver, hallmarked, with a glint off its corner."""
    A = SILV
    G(c, ['', '', '', '',
          '....444444444...',
          '...4444444443...',
          '...34444444432..',
          '..33333333332l..',
          '..33311113332ll.',
          '.333311113333lk.',
          '.3333333333332k.',
          '.2222222222221k.',
          '..11111111111k..'], A, None, SILV)
    c.outline()


@icon('aluminium_ingot')
def aluminium_ingot(c):
    """Three light, white ingots stacked, seen end on."""
    A = ALU

    def one(x, y):
        G(c, ['..3444444',
              '.33444441',
              '332222210',
              '322222100'], A, ox=x, oy=y)
    one(3, 3)
    one(0, 8)
    one(7, 8)
    c.hline(1, 14, 12, A[0])
    c.outline()


@icon('steel_ingot')
def steel_ingot(c):
    """A steel ingot stood on end as it left the mould: tall, square, tapering, with scale on its skin."""
    A = ramp((112, 126, 146)); R = ramp((160, 88, 50))
    G(c, ['.....444441.....',
          '....44444411....',
          '....33322211....',
          '....33322210....',
          '....333c2210....',
          '...333322210....',
          '...3333222110...',
          '...3333222110...',
          '...33c3222110...',
          '..333332221110..',
          '..333332221110..',
          '..3333322c1110..',
          '..333332221110..',
          '..222221111000..'], A, R, oy=1)
    c.outline()


@icon('tungsten')
def tungsten(c):
    """Heavy sintered tungsten bars: dark gunmetal rods piled three high."""
    A = [(26, 28, 38), (60, 64, 78), (98, 104, 120), (150, 158, 172), (226, 232, 240)]

    def rod(x, y, w):
        c.cyl_h(x + 1, y, x + w, y + 3, A)
        c.rect(x, y, x + 1, y + 3, A[2]); c.rect(x, y + 1, x, y + 2, A[3]); c.set(x + 1, y + 1, A[1]); c.set(x + 1, y + 2, A[1])
    rod(4, 3, 9)
    rod(1, 8, 9)
    rod(5, 10, 9)
    c.outline()


# ---------------------------------------------------------------- powders, earths, salts

@icon('quicklime')
def quicklime(c):
    """Burnt lime as it is drawn from the kiln: a pile of chalk-white lumps."""
    L = [(112, 108, 120), (170, 164, 162), (224, 219, 206), (245, 242, 232), (255, 255, 255)]
    G(c, ['', '',
          '.....#####......',
          '....#######.....',
          '....########....',
          '.....######.....',
          '..####.##.####..',
          '.######..######.',
          '.######.#######.',
          '.#####.########.',
          '..###.#####.###.',
          '.###.#######.##.',
          '.####.#####.###.',
          '..###..###..##..'], L)
    c.outline()


@icon('alumina')
def alumina(c):
    """Fine white alumina poured in a smooth cone on a board."""
    G(c, ['', '',
          '.......43.......',
          '......4432......',
          '......4432......',
          '.....443322.....',
          '.....4433221....',
          '....44333221....',
          '...4443332211...',
          '...44433322211..',
          '..444333322211..',
          '.44443333222111.',
          'bddddddddddddcba',
          '.aabbbbbbbbbbaa.'], SNOW, WOOD, oy=1)
    c.outline()


@icon('soda_ash')
def soda_ash(c):
    """An open sack of soda ash, its top rolled down, a blue band woven round it."""
    B = ramp((62, 110, 190))
    G(c, ['',
          '......4444......',
          '....44444433....',
          '...cd444433bb...',
          '..cdddccccbbba..',
          '..cddccccccbba..',
          '..cdcccccccbba..',
          '..nnmmmmmmmllk..',
          '..mmmllllllkkk..',
          '..cdcccccccbba..',
          '..cdcccccccbba..',
          '..cccccccccbba..',
          '..bcccccccbbaa..',
          '...bbbbbbbbaa...'], SNOW, CLOTH, B, oy=1)
    c.outline()


@icon('caustic_soda')
def caustic_soda(c):
    """An open iron drum of caustic soda flakes with a yellow warning band."""
    solid(c, spans((4, 14, 3, 12)), IRON)
    c.hline(3, 12, 4, IRON[4]); c.hline(3, 12, 14, IRON[0])
    c.rect(3, 8, 12, 10, YELLOW[2]); c.vline(3, 8, 10, YELLOW[3]); c.vline(12, 8, 10, YELLOW[1])
    for x in (5, 8, 11):
        c.line(x, 8, x - 2, 10, (30, 30, 34))
    G(c, ['...4444...',
          '.44444333.',
          '4444433332'], SNOW, ox=3, oy=1)
    c.outline()


@icon('saltpeter')
def saltpeter(c):
    """Saltpetre crystallised in an iron pan: a brush of white needles."""
    G(c, ['....4.....4.....',
          '....43...43..4..',
          '.4..43..432.43..',
          '.43.432.432.432.',
          '..43432.43243...',
          '..434324432432..',
          '...4343243243...',
          '.cc43432432432c.',
          '.dccccccccccccb.',
          '.cbbbbbbbbbbbba.',
          '..baaaaaaaaaa0..',
          '...0000000000...'], SNOW, DARK, oy=2)
    c.outline()


@icon('wood_ash')
def wood_ash(c):
    """A mound of grey hearth ash with a charred stick end left in it."""
    A = ramp((170, 166, 160)); K = [(14, 12, 14), (34, 30, 32), (60, 54, 54), (96, 88, 86), (140, 134, 130)]
    G(c, ['', '',
          '............ml..',
          '...........mlk..',
          '..........mlk...',
          '......334mlk....',
          '....33444lk3....',
          '...33444k43322..',
          '..3344433332221.',
          '.33443k33322221.',
          '.334333323k2211.',
          '.33k33332222211.',
          '.22222k22221111.',
          '..222222211110..'], A, None, K, oy=1)
    c.outline()


@icon('niter_earth')
def niter_earth(c):
    """A clod of stable-floor earth, white with the salt that has crept out of it."""
    G(c, ['', '', '',
          '.....eeee.......',
          '...eeedeeeee....',
          '..eedc#eedc#ee..',
          '.#ec#e###e##de#.',
          '.####e######e##.',
          '.##1###########.',
          '.#######1######.',
          '.####1######1##.',
          '..############..',
          '...##########...'], EARTH, SNOW, oy=1)
    c.outline()


@icon('red_ochre')
def red_ochre(c):
    """Red ochre ground to powder on a flat stone, a raw lump beside the heap."""
    A = [(92, 22, 18), (146, 40, 26), (196, 66, 36), (226, 110, 66), (246, 170, 120)]
    G(c, ['', '', '', '',
          '.....4334.......',
          '....43333322....',
          '...4333332221...',
          '..43333322221.43',
          '..33333222211332',
          '.ccdddddddddccc1',
          'cdddddddddcccccb',
          'bbbbbbbbbbbbbbba',
          '.aaaaaaaaaaaaaa.'], A, STONE, ox=0, oy=1)
    c.outline()


# ---------------------------------------------------------------- acids and spirits in glass

@icon('sulfuric_acid')
def sulfuric_acid(c):
    """Oil of vitriol in a great round glass carboy, two thirds full of heavy yellow acid."""
    acid = ramp('#D9C84A')
    sp = spans((2, 2, 5, 10), (3, 4, 6, 9), (5, 5, 4, 11), (6, 6, 3, 12), (7, 12, 2, 13), (13, 13, 3, 12), (14, 14, 4, 11))
    glass(c, sp)
    liquid(c, sp, 8, acid)
    c.hline(6, 9, 1, CORK[2]); c.set(6, 1, CORK[4]); c.set(9, 1, CORK[1])
    c.set(4, 6, WHITE[4]); c.set(3, 7, WHITE[4]); c.set(4, 10, acid[4]); c.set(4, 11, acid[4])
    c.outline()


@icon('hydrochloric_acid')
def hydrochloric_acid(c):
    """Spirit of salt: a tall shouldered bottle with a flat glass stopper, pale green acid, a banded label."""
    acid = ramp('#B4D67E'); V = ramp((60, 150, 90))
    sp = spans((1, 1, 5, 10), (2, 2, 7, 8), (3, 4, 6, 9), (5, 5, 5, 10), (6, 14, 4, 11))
    glass(c, sp)
    liquid(c, sp, 7, acid)
    c.rect(5, 9, 10, 12, PAPER[3]); c.hline(5, 10, 10, V[2]); c.hline(5, 10, 11, V[2]); c.vline(10, 9, 12, PAPER[1])
    c.set(5, 6, WHITE[4])
    c.outline()


@icon('nitric_acid')
def nitric_acid(c):
    """Aqua fortis in a conical flask with a ball stopper: orange acid, brown fumes standing over it."""
    acid = ramp('#E0862A')
    sp = spans((1, 2, 6, 9), (3, 5, 7, 8), (6, 6, 6, 9), (7, 7, 5, 10), (8, 9, 4, 11), (10, 11, 3, 12), (12, 14, 2, 13))
    glass(c, sp)
    fume = mix(GLASS[3], (176, 92, 40), .5)
    for y in range(6, 10):
        x0, x1 = sp[y]
        c.hline(x0 + 1, x1 - 1, y, fume)
    c.rect(7, 3, 8, 5, mix(GLASS[3], (176, 92, 40), .3))
    liquid(c, sp, 10, acid)
    c.set(7, 1, WHITE[4]); c.set(4, 10, acid[4]); c.set(3, 12, acid[4])
    c.outline()


@icon('hydrofluoric_acid')
def hydrofluoric_acid(c):
    """A lead bottle, because the acid eats glass: dull grey, screw capped, a death's head on a red band."""
    solid(c, spans((2, 3, 6, 9), (4, 4, 7, 8), (5, 5, 4, 11), (6, 13, 3, 12), (14, 14, 4, 11)), LEAD)
    c.hline(6, 9, 2, LEAD[4])
    c.rect(3, 8, 12, 12, RED[2]); c.vline(3, 8, 12, RED[3]); c.vline(12, 8, 12, RED[0]); c.vline(11, 8, 12, RED[1])
    K = (40, 16, 20)
    G(c, ['.WWW.',
          'WKWKW',
          'WWWWW',
          '.WKW.'], RED, W=WHITE[4], K=K, ox=5, oy=8)
    c.outline()


@icon('methanol')
def methanol(c):
    """Wood spirit in a long-necked round flask, corked."""
    L = ramp('#D8D2B0')
    c.ball(7.5, 10.5, 4.6, 4, GLASS)
    for y in range(9, 15):
        for x in range(3, 13):
            if c.get(x, y) is not None and ((x - 7.5) / 3.7) ** 2 + ((y - 10.5) / 3.2) ** 2 <= 1:
                c.set(x, y, L[3 if x < 6 else 2 if x < 10 else 1])
    c.hline(5, 10, 9, L[4])
    c.rect(7, 2, 8, 6, GLASS[3]); c.vline(7, 2, 6, GLASS[4]); c.hline(6, 9, 2, GLASS[3]); c.set(6, 2, GLASS[4])
    c.rect(7, 1, 8, 1, CORK[2])
    c.set(5, 8, WHITE[4]); c.set(4, 9, WHITE[4])
    c.outline()


@icon('fuel_alcohol')
def fuel_alcohol(c):
    """Burning spirit in a glass jug with a finger ring at the neck, dyed violet, a flame on the label."""
    L = ramp('#8478D8')
    sp = spans((2, 5, 6, 8), (6, 6, 5, 9), (7, 7, 4, 10), (8, 13, 3, 11), (14, 14, 4, 10))
    glass(c, sp)
    liquid(c, sp, 8, L)
    c.hline(6, 8, 1, CORK[2]); c.set(6, 1, CORK[4])
    c.dots([(9, 3), (10, 3), (11, 4), (11, 5), (10, 6)], GLASS[2]); c.set(10, 3, GLASS[4])
    c.rect(5, 10, 9, 13, PAPER[3])
    c.dots([(7, 10), (7, 11), (6, 12), (8, 12)], FIRE[2]); c.set(7, 12, FIRE[4]); c.set(7, 13, FIRE[1])
    c.set(4, 8, WHITE[4])
    c.outline()


@icon('photoresist')
def photoresist(c):
    """A small brown glass bottle with a wide black cap, kept from the light, yellow label."""
    solid(c, spans((6, 6, 5, 10), (7, 14, 4, 11)), BROWNGLASS)
    solid(c, spans((3, 5, 5, 10)), DARK)
    c.hline(5, 10, 3, DARK[3])
    c.rect(5, 9, 10, 12, YELLOW[3]); c.hline(5, 10, 11, RED[2]); c.vline(10, 9, 12, YELLOW[1])
    c.set(5, 7, BROWNGLASS[4])
    c.outline()


@icon('phosphorus')
def phosphorus(c):
    """Sticks of white phosphorus kept under water in a lidded jar."""
    Wt = ramp('#9CCDE6'); P = ramp('#F0E6A0')
    sp = spans((4, 14, 3, 12))
    glass(c, sp)
    liquid(c, sp, 6, Wt)
    solid(c, spans((2, 3, 3, 12)), IRON)
    for x in (5, 8, 10):
        c.vline(x, 8, 13, P[3]); c.vline(x + 1, 8, 13, P[1] if x != 8 else P[2]); c.set(x, 8, P[4])
    c.vline(8, 7, 7, P[3])
    c.outline()


# ---------------------------------------------------------------- oils and tars

@icon('crude_oil')
def crude_oil(c):
    """A wooden barrel of crude, black with what has slopped over its head."""
    Wd = ramp((92, 66, 48)); O = [(6, 6, 10), (20, 20, 26), (36, 36, 44), (70, 72, 86), (190, 200, 220)]
    sp = spans((2, 2, 5, 10), (3, 4, 4, 11), (5, 10, 3, 12), (11, 12, 4, 11), (13, 14, 5, 10))
    sp = spans((2, 3, 4, 11), (4, 11, 3, 12), (12, 14, 4, 11))
    solid(c, sp, Wd)
    for x in (5, 7, 10):
        c.vline(x, 3, 14, Wd[1])
    c.hline(4, 11, 4, IRON[2]); c.hline(3, 12, 5, IRON[2]); c.set(4, 5, IRON[4]); c.hline(3, 12, 11, IRON[2]); c.set(4, 11, IRON[4]); c.hline(4, 11, 12, IRON[1])
    c.hline(4, 11, 2, O[2]); c.hline(5, 10, 1, O[1]); c.hline(6, 8, 1, O[3]); c.set(6, 2, O[4])
    c.vline(6, 3, 8, O[1]); c.vline(9, 3, 6, O[1]); c.set(6, 9, O[2]); c.vline(11, 3, 4, O[1])
    c.outline()


@icon('coal_tar')
def coal_tar(c):
    """An iron pail of coal tar with its bail handle up and tar run down the side."""
    O = [(6, 6, 10), (20, 20, 26), (36, 36, 44), (70, 72, 86), (190, 200, 220)]
    solid(c, spans((6, 7, 2, 13), (8, 10, 3, 12), (11, 14, 4, 11)), IRON)
    c.hline(2, 13, 6, IRON[4]); c.hline(4, 11, 12, IRON[0])
    c.hline(3, 12, 4, O[1]); c.hline(2, 13, 5, O[2]); c.hline(4, 7, 4, O[3]); c.set(4, 4, O[4])
    c.vline(9, 6, 10, O[1]); c.vline(10, 6, 8, O[1]); c.set(9, 11, O[2]); c.vline(5, 6, 7, O[1])
    c.line(9, 4, 13, 0, WOOD[2]); c.line(10, 4, 14, 0, WOOD[1]); c.dots([(9, 4), (10, 4), (10, 3)], O[1])
    c.outline()


@icon('petrol')
def petrol(c):
    """A red two-gallon petrol can: brass screw cap, carrying handle, a pressed panel with a flame."""
    c.box(2, 5, 13, 14, RED)
    c.rect(3, 4, 12, 4, RED[3]); c.set(3, 4, RED[4])
    c.rect(4, 7, 11, 12, RED[1]); c.rect(4, 7, 10, 11, RED[2]); c.hline(4, 11, 7, RED[0]); c.vline(4, 7, 12, RED[0])
    c.dots([(7, 8), (8, 9), (7, 9), (6, 10), (7, 10), (8, 10), (7, 11), (8, 11), (6, 11)], YELLOW[3]); c.set(7, 11, WHITE[4]); c.set(7, 10, YELLOW[4])
    c.rect(10, 2, 12, 3, BRASS[2]); c.hline(10, 12, 2, BRASS[4]); c.set(12, 3, BRASS[1])
    c.hline(4, 7, 2, DARK[2]); c.set(3, 3, DARK[2]); c.set(8, 3, DARK[1])
    c.outline()


@icon('lubricant')
def lubricant(c):
    """A thumb oiler: a green enamelled can with a long brass spout and a drop of oil at its tip."""
    E = ramp((62, 122, 96)); O = ramp('#C89A2A')
    solid(c, spans((8, 8, 4, 7), (9, 9, 3, 8), (10, 13, 2, 9), (14, 14, 1, 10)), E)
    c.hline(1, 10, 14, E[1]); c.hline(2, 9, 10, E[1])
    c.line(6, 7, 12, 2, BRASS[2]); c.line(5, 7, 11, 2, BRASS[4]); c.set(13, 2, BRASS[1]); c.set(13, 1, BRASS[2])
    c.set(13, 4, O[3]); c.set(13, 5, O[2])
    c.dots([(10, 11), (11, 11), (12, 12), (11, 13), (10, 13)], STEEL[1])
    c.outline()


@icon('phenolic_resin')
def phenolic_resin(c):
    """A cast block of phenolic resin: mottled brown-amber, hard and glossy."""
    A = [(74, 30, 12), (128, 58, 18), (176, 92, 28), (214, 136, 52), (250, 214, 150)]
    cube(c, 1, 7, 10, 6, 3, A)
    c.dots([(4, 9), (5, 9), (6, 10), (3, 11), (8, 11), (9, 10)], A[1])
    c.line(3, 8, 2, 9, WHITE[4]); c.line(5, 8, 3, 10, A[4])
    c.line(5, 5, 9, 5, WHITE[4])
    c.outline()


@icon('fermented_mash')
def fermented_mash(c):
    """A low wooden tub of working mash, brown and frothing."""
    M = ramp((168, 126, 70)); F = ramp((232, 216, 176))
    G(c, ['', '', '',
          '....eed.ee......',
          '..deemmdeemmd...',
          '.dmmeemmmmeedm..',
          'cdllmmlemmllkkb.',
          'cdccbcbcbcbbaba.',
          'cKKKKKKKKKKKKJa.',
          '.dccbcbcbcbbaba.',
          '.dccbcbcbcbbab..',
          '.KKKKKKKKKKKKJ..',
          '.cccbcbcbcbbaa..',
          '..bbbbbbbbbaa...'], None, WOOD, M, None, ox=1, oy=1, K=IRON[2], J=IRON[0], e=F[3], d=F[2], m=M[2], l=M[1], k=M[0])
    c.outline()
