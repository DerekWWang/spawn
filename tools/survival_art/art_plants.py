"""World sprites for the survival plants: wild stands, field crops, bushes and beach shells.

Each is shown in the world as two crossed planes, so the background stays clear, the plant is rooted on the
bottom row around columns 7-8, and nothing is outlined: form comes from a dark shade of the plant's own green
on the right and under side. Crops are revealed from the bottom up as they grow.
"""
from pixel import WHITE, ramp, tile

GRASS = ramp('#74A83E')      # yellow-green: grasses, young growth
LEAF = ramp('#4F9440')       # ordinary leaf green
DEEP = ramp('#2F7240')       # dark glossy evergreen
BLUEG = ramp('#5C9C8C')      # glaucous blue-green
STRAW = ramp('#D0B050')
CREAM = ramp('#E6D9A8')
YELLOW = ramp('#E8C830')
REDR = ramp('#C8322E')
BARK = ramp('#7A5636')
SETS = ('01234', 'abcde', 'ABCDE', 'vwxyz')


def K(*ramps, **single):
    """A grid key: the first ramp answers to 0-4, the second to a-e, the third to A-E, the fourth to v-z."""
    key = {}
    for chars, R in zip(SETS, ramps):
        for ch, col in zip(chars, R or ()):
            key[ch] = col
    key.update(single)
    return key


def G(c, rows, key):
    assert len(rows) == 16, len(rows)
    for i, r in enumerate(rows):
        assert len(r) == 16, (i, r, len(r))
    c.grid(rows, key)


def berry(c, x, y, R):
    c.set(x, y, R[3]); c.set(x + 1, y, R[2]); c.set(x, y + 1, R[2]); c.set(x + 1, y + 1, R[0])


def dashes(c, R, rows, step=4):
    """Small-leaf texture on a shaded mass: short light dashes in a brick pattern, a dark pixel under each."""
    for n, y in enumerate(rows):
        for x in range((n % 2) * 2, 16, step):
            if c.get(x, y) is not None and c.get(x + 1, y) is not None and c.get(x, y - 1) is not None:
                c.set(x, y, R[3]); c.set(x + 1, y, R[3])
                if c.get(x + 1, y + 1) is not None:
                    c.set(x + 1, y + 1, R[1])


# ---- grasses and grains --------------------------------------------------------------------------------------

@tile('wild_wheat')
def wild_wheat(c):
    """Three bearded ears on thin straws, long awns standing up from each."""
    G(c, [
        "......d..d......",
        ".d..d.d..d.d..d.",
        ".d..d..dc..d..d.",
        "..dc...cb...dc..",
        "..cb...dc...cb..",
        "..dc...cb...dc..",
        "..cb...dc...cb..",
        "..dc...cb...dc..",
        "...2a..2a..2a...",
        "...21..21..21...",
        "....2..21..2....",
        ".3..21.21.21..3.",
        "..3.21.21.21.3..",
        "..32.2121.2.23..",
        "...3221211232...",
        "......2211......",
    ], K(GRASS, STRAW))


@tile('wild_rice')
def wild_rice(c):
    """Tall reedy stems out of the water, the heavy panicles nodding over to both sides."""
    G(c, [
        "................",
        "...333....3332..",
        "..3...3..2....2.",
        ".cd...3..2...dcb",
        "dcb...3..2...cdc",
        "cdc...3..2...dcb",
        ".dc...3..2...cb.",
        ".cb....2.2....c.",
        "..b....2.1...b..",
        "..3....2.1...2..",
        "..32...2.1..21..",
        "...32..2121.21..",
        "...32..21.221...",
        "....32.21.21....",
        "....3221121.....",
        ".....32211......",
    ], K(GRASS, ramp('#C8A458')))


@tile('wild_maize')
def wild_maize(c):
    """One stout stalk, broad arching leaves, a tassel on top and a cob in its husk."""
    G(c, [
        "......c.cc.c....",
        ".......ccb......",
        ".......cb.......",
        ".......21.......",
        ".3333..21..3332.",
        "344433.21.343221",
        "3..34432134321.1",
        ".....3321321....",
        ".......21cc.....",
        ".......2yzxh....",
        "..333..2yzxwh.3.",
        ".34443.2yzxwh321",
        "34.34432.yxw321.",
        "3...33321.3321..",
        "......3211......",
        ".......21.......",
    ], K(LEAF, STRAW, None, ramp('#E2BC34'), h=GRASS[3]))


# ---- flax ----------------------------------------------------------------------------------------------------

FLAXBLUE = ramp('#5C8CE0')


@tile('wild_flax')
def wild_flax(c):
    G(c, [
        "................",
        ".......DC.......",
        "..DC...CB...DC..",
        "..CB....2...CB..",
        "...2...32...1...",
        "...23...2..31...",
        "..32....23..1...",
        "...2...32..31...",
        "...23...2...13..",
        "....2...23..1...",
        "...32..32..31...",
        "....23..2..1....",
        "....2..32.31....",
        ".....2..2.1.....",
        ".....23.213.....",
        "......2221......",
    ], K(GRASS, None, FLAXBLUE))


@tile('flax_crop')
def flax_crop(c):
    G(c, [
        "....DC....DC....",
        ".DC.CB.DC.CB.DC.",
        ".CB..2.CB..1.CB.",
        "..2.32..2.31..1.",
        ".32..23.23.1.31.",
        "..23.2.32.31..13",
        "..2.32..2..13.1.",
        ".32..2..23.1.31.",
        "..2..23.2.31..1.",
        "..23.2.32..1.31.",
        "..2.32..2..13.1.",
        "..2..2..23.1..1.",
        "...2.23.2.31.1..",
        "...2..2.2.1..1..",
        "....2.2.2.1.1...",
        ".....222211.....",
    ], K(GRASS, None, FLAXBLUE))


# ---- yarrow and carrot: the white umbels ---------------------------------------------------------------------------

@tile('wild_yarrow')
def wild_yarrow(c):
    """Flat white plates of flowers on stiff stems, feathery leaves up the lower stem."""
    G(c, [
        "................",
        ".....zzyzz......",
        "....zyzzyzyx....",
        ".....xyxxyx.....",
        ".zzyz.3.21.zzyz.",
        "zyzzyx.321.yzyyx",
        ".xyxx...21..xyx.",
        "..3.2...21..2.1.",
        "...32..321..21..",
        "....32.3213.1...",
        "..3.3323212321..",
        "...3.3.21.2.1...",
        "..3.33321232.1..",
        "...3.3.21.2.2...",
        "....333212221...",
        ".......21.......",
    ], K(LEAF, None, None, WHITE))


@tile('yarrow_crop')
def yarrow_crop(c):
    G(c, [
        ".....zzyzz......",
        "....zyzzyzyx....",
        ".zzy.xyxxyx.zzy.",
        "zyzzyx.21.zyzzyx",
        "yzyyxx.21.yzyyxx",
        ".xyxx..21..xyxx.",
        "..32.zzyzz..21..",
        "..32zyzzyzyx21..",
        "..32.xyxxyx.21..",
        ".3.32..21..21.1.",
        "..3332.21.2121..",
        ".3.3323212321.1.",
        "..33.3.21.2.21..",
        ".3.33321232121..",
        "...3.3221221....",
        "......3211......",
    ], K(LEAF, None, None, WHITE))


@tile('wild_carrot')
def wild_carrot(c):
    """One wide lacy umbel with its dark middle floret, on a bare stem over ferny leaves."""
    G(c, [
        "................",
        "....z.zyz.z.....",
        "..z.zyzyzyz.y...",
        ".zyz.zyPzy.yzx..",
        "..y.zyxyxyx.x...",
        "...x.y.x.x.x....",
        "....2.2.1.1.....",
        ".....22211......",
        ".......21.......",
        ".......21.......",
        ".3.3...21...3.3.",
        "..3.3..21..3.2..",
        ".3.3.3.21.3.2.2.",
        "..3.3.3212.2.2..",
        "...3.3.21.2.2...",
        "......3211......",
    ], K(LEAF, None, None, WHITE, P='#6A2848'))


# ---- roots and vines -----------------------------------------------------------------------------------------------

@tile('wild_potato')
def wild_potato(c):
    """A low rounded bush of dark crinkled leaves with a few pale star flowers standing over it."""
    R = DEEP
    for cx, cy, rx, ry in ((7.5, 9, 3.6, 3.2), (3.5, 11, 3.4, 3), (11.5, 11, 3.4, 3), (6, 13, 3.2, 2.4), (10, 13, 3.2, 2.4)):
        c.ball(cx, cy, rx, ry, R)
    for x, y in ((0, 10), (15, 10), (5, 7), (10, 7), (3, 14), (12, 14), (7, 12), (8, 15), (7, 15)):
        c.set(x, y, None)                               # notches between the leaves
    c.dots(((4, 12), (11, 12), (8, 10), (6, 14), (9, 14)), R[0])
    c.rect(7, 14, 8, 15, LEAF[1]); c.set(7, 14, LEAF[2]); c.set(7, 15, LEAF[2])
    pale = ramp('#E8E0F0')
    for x, y in ((5, 5), (10, 4), (12, 8)):
        c.dots(((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)), pale[3])
        c.set(x + 1, y, pale[1]); c.set(x, y + 1, pale[1]); c.set(x, y, YELLOW[2])
    c.set(5, 7, LEAF[2]); c.set(10, 6, LEAF[2])


@tile('wild_beetroot')
def wild_beetroot(c):
    """Upright glossy leaves on crimson stalks, a crimson rib down each, the red crown of the root at the ground."""
    G(c, [
        "................",
        ".......3........",
        "......33R.......",
        ".....343R2......",
        ".33..34R22...33.",
        "3432.33R21..3R22",
        "34R2.3R3R1.33R21",
        "33R21.3R21.3R221",
        ".3R21.3R21.2R21.",
        ".32R1..R1..R211.",
        "..2R1..R..R21...",
        "...R...R..R.....",
        "...SR..R.RS.....",
        "....SR.R.R......",
        ".....RRRRR......",
        "......SRRS......",
    ], K(LEAF, R='#B8284C', S='#7A1838'))


@tile('wild_pumpkin')
def wild_pumpkin(c):
    """A vine with big lobed leaves and a yellow trumpet flower, one small ribbed orange fruit on the ground."""
    G(c, [
        "................",
        "................",
        "................",
        "................",
        "....YY..........",
        "...YyYX...33....",
        "....YX2..3443...",
        "..33..2.344332..",
        ".3443.2.3433221.",
        "34433222.32221..",
        "3433221.2..1....",
        ".32221..2.2dc...",
        "..211...2dcdcbb.",
        ".......2.dcdcba.",
        "......22.cdcbba.",
        "......21..cbba..",
    ], K(LEAF, ramp('#E08A28'), Y='#F0D040', y='#F8EC90', X='#C8A020'))


@tile('wild_melon')
def wild_melon(c):
    """A vine with deeply cut leaves, a small yellow flower and one striped melon on the ground."""
    G(c, [
        "................",
        "................",
        "................",
        "................",
        "..........YY....",
        "...3.3...YyYX...",
        "..343432.2YX....",
        "...34322.2..3.3.",
        "..3433212..34342",
        "...32.21.2223221",
        "..........234321",
        "..yxwx..2..2.21.",
        ".yxwxwxw2.......",
        ".xxwxwxw2.......",
        ".xwwxwxv22......",
        "..wvwvv.21......",
    ], K(ramp('#5C9A50'), Y='#F0D040', y='#F8EC90', X='#C8A020', x='#7CC060', w='#2E7038', v='#1E5030'))


@tile('wild_garlic')
def wild_garlic(c):
    """Ramsons: two broad lance leaves and a loose head of white stars on a bare stalk."""
    G(c, [
        ".......z........",
        "....z.zgz.z.....",
        "...zgy.y.zgy....",
        "....y.3.2.y.....",
        ".....3..2.......",
        "......322.......",
        ".33....2.....22.",
        "3443...2....3321",
        "34433..2...33221",
        ".34432.2..33221.",
        "..34322.2.33211.",
        "..3432232332211.",
        "...34322332211..",
        "....343233221...",
        ".....3322321....",
        "......32221.....",
    ], K(LEAF, None, None, WHITE, g='#C8E090'))


# ---- peas ----------------------------------------------------------------------------------------------------------

POD = ramp('#C8DC6C')


@tile('wild_peas')
def wild_peas(c):
    """A scrambling vine: paired leaflets, curled tendrils, a purple flower and a couple of pods."""
    G(c, [
        "...33.....3.....",
        "..3..3...3.3....",
        ".....3.....3....",
        "....3.....3.....",
        ".3443.2..2.FF...",
        ".3221..22.FfFE..",
        ".......2...EE...",
        ".......2.3443...",
        "..d.3443.2221...",
        ".dc.322122......",
        ".dc....2........",
        ".dc....2..3443..",
        ".cb.34432.2221..",
        "..b.3221221.....",
        ".......21.......",
        ".......21.......",
    ], K(LEAF, POD, F='#B060C0', f='#E0A0E8', E='#7A3890'))


@tile('pea_crop')
def pea_crop(c):
    """Field peas: even leaf pairs up the stem, white flowers, fat pale pods hanging on both sides."""
    G(c, [
        "...3......3.....",
        "..3.3....3.3....",
        "....3.zz...3....",
        "..343.zy.3432...",
        ".34322.2.32221..",
        ".2221d.21.d221..",
        "....dc.21.dc....",
        ".343dc.21.dc343.",
        "3432cb3213cb3221",
        "2221.b.21.b.221.",
        "....zz.21.......",
        "..d.zy.21..343..",
        ".dc343.21.34321.",
        ".cb3221213221...",
        "..b.21.21.21....",
        ".......21.......",
    ], K(LEAF, POD, None, WHITE))


# ---- dye plants ----------------------------------------------------------------------------------------------------

@tile('wild_woad')
def wild_woad(c):
    """A loose cloud of tiny yellow flowers on branching stems over long blue-green leaves."""
    for cx, cy, rx, ry in ((7.5, 2.5, 3.6, 2.6), (3, 4.5, 3, 2.2), (12, 4.5, 3, 2.2)):
        c.ball(cx, cy, rx, ry, YELLOW)
    for x, y in ((5, 1), (10, 1), (6, 5), (9, 5), (1, 6), (14, 6), (3, 3), (12, 3)):
        c.set(x, y, None)
    G(c, [
        "................",
        "................",
        "................",
        "................",
        "................",
        "................",
        "................",
        "...3...21...2...",
        "....3..21..2....",
        ".33..3.21.2..22.",
        "3443..321.2.3221",
        ".3443.3211.3221.",
        "..3432321.3221..",
        "...343321.221...",
        "....3432132.....",
        "......3211......",
    ], K(BLUEG))


@tile('wild_weld')
def wild_weld(c):
    """Tall slim tapering spikes of pale yellow-green, narrow wavy leaves below."""
    G(c, [
        ".......c........",
        ".......d........",
        "...c...dc...c...",
        "...d...cb...d...",
        "...dc..dc..dc...",
        "...cb..cb..cb...",
        "...dc..dc..dc...",
        "...cb..cb..cb...",
        "...dc..dc..dc...",
        "...cb..2b..cb...",
        ".3..2..21..2..2.",
        "..3.21.21.21.2..",
        ".3.3.2.21.2.2.2.",
        "..3.32.21.22.2..",
        "...3.32212.21...",
        "......3211......",
    ], K(LEAF, ramp('#C8D048')))


@tile('wild_madder')
def wild_madder(c):
    """Weak square stems with a whorl of leaves at every joint, tiny yellow flowers, the red root showing."""
    G(c, [
        "....Y...........",
        "...YyY.....Y....",
        "....2.....YyY...",
        "..3.3.3....1....",
        "...323...2.2.2..",
        "....2.....212...",
        "....2......1....",
        "..3.3.3....1....",
        "...323...2.2.2..",
        "....2.....212...",
        "....2......1....",
        "..3.3.3...1.....",
        "...323...1......",
        ".....2..1.......",
        "......RrRS......",
        ".....R.RrS.S....",
    ], K(LEAF, Y='#E8C830', y='#F8EC90', R='#B43428', r='#D85A40', S='#7A1E20'))


@tile('wild_indigo')
def wild_indigo(c):
    """A small shrub: drooping feather leaves of paired leaflets, upright pink flower spikes above them."""
    pink = {'F': '#E070A8', 'f': '#F4A8CC', 'E': '#A83C78'}
    c.vline(7, 5, 15, BARK[2]); c.vline(8, 5, 15, BARK[1])
    c.line(6, 8, 4, 6, LEAF[1]); c.line(9, 8, 11, 6, LEAF[0])
    for x, top in ((3, 1), (7, 0), (11, 1)):
        for n, y in enumerate(range(top, top + 5)):
            c.set(x, y, pink['f' if n % 2 == 0 else 'F']); c.set(x + 1, y, pink['F' if n % 2 == 0 else 'E'])
        c.set(x + 1, top, None)
    for pts, R in ((((6, 9), (5, 9), (4, 10), (3, 10), (2, 11), (1, 11), (0, 12)), 0),
                   (((9, 9), (10, 9), (11, 10), (12, 10), (13, 11), (14, 11), (15, 12)), -1),
                   (((6, 12), (5, 12), (4, 13), (3, 13), (2, 14), (1, 14)), 0),
                   (((9, 12), (10, 12), (11, 13), (12, 13), (13, 14), (14, 14)), -1)):
        for n, (x, y) in enumerate(pts):
            c.set(x, y, LEAF[2 + R])
            if n % 2:
                c.set(x, y - 1, LEAF[3 + R]); c.set(x, y + 1, LEAF[1 + R])


@tile('wild_meadowsweet')
def wild_meadowsweet(c):
    """Frothy cream heads on tall red-tinged stems, dark toothed leaves below."""
    for cx, cy, rx, ry in ((7.5, 2.5, 3.4, 2.7), (3, 5, 2.8, 2.4), (12, 5, 2.8, 2.4)):
        c.ball(cx, cy, rx, ry, CREAM)
    for x, y in ((4, 2), (11, 2), (7, 5), (0, 5), (15, 5), (2, 7), (13, 7), (5, 0), (10, 0)):
        c.set(x, y, None)
    c.dots(((6, 0), (9, 0), (1, 3), (14, 3), (5, 6), (10, 6)), CREAM[3])
    G(c, [
        "................",
        "................",
        "................",
        "................",
        "................",
        "................",
        ".......r........",
        "...r...r....s...",
        "....r..r...s....",
        ".33..r.r..s..22.",
        "3432..rr.s..3221",
        ".3.32..rs..32.1.",
        "33432..r...32211",
        ".3.321.r..321.1.",
        "..3321.rs.3221..",
        ".......rs.......",
    ], K(DEEP, r='#A85040', s='#74302C'))


# ---- moss ----------------------------------------------------------------------------------------------------------

@tile('wild_sphagnum')
def wild_sphagnum(c):
    """A low wet cushion of bog moss: rounded hummocks, pale starry tips, a blush of red."""
    R = ramp('#86A83C')
    c.rect(0, 13, 15, 15, R[1])
    for cx, cy, rx, ry in ((2.5, 12.5, 3, 2.6), (12.5, 12.6, 3.2, 2.6), (7.5, 11.6, 3.8, 3.4)):
        c.ball(cx, cy, rx, ry, R)
    c.hline(0, 15, 15, R[0]); c.hline(1, 5, 14, R[1]); c.hline(10, 15, 14, R[1])
    c.dots(((0, 14), (5, 14), (10, 14), (15, 14)), R[0])
    c.dots(((2, 10), (7, 8), (12, 10), (5, 10), (9, 10), (1, 12), (14, 12)), R[4])
    red = ramp('#B8604C')
    c.dots(((8, 11), (9, 11), (3, 12), (12, 12), (13, 12)), red[2]); c.dots(((8, 12), (13, 13)), red[1])


# ---- shrubs and the fever-bark tree ----------------------------------------------------------------------------------

@tile('wild_cinchona')
def wild_cinchona(c):
    """A sapling: slim trunk, a crown of large glossy leaves, pink flower clusters at the branch ends."""
    c.rect(7, 9, 8, 15, BARK[2]); c.vline(8, 9, 15, BARK[1]); c.set(7, 10, BARK[3]); c.set(7, 13, BARK[3])
    c.line(7, 10, 4, 8, BARK[1]); c.line(8, 10, 11, 8, BARK[1])
    for cx, cy, rx, ry in ((7.5, 4, 4, 3.6), (3.5, 6.5, 3.2, 2.8), (11.5, 6.5, 3.2, 2.8)):
        c.ball(cx, cy, rx, ry, DEEP)
    for x, y in ((0, 6), (15, 6), (7, 8), (8, 8), (4, 2), (11, 2), (3, 9), (12, 9)):
        c.set(x, y, None)
    for x, y in ((5, 3), (8, 2), (2, 6), (10, 5), (6, 6)):   # leaf glints: a light stroke with the midrib dark under it
        c.set(x, y, DEEP[4]); c.set(x + 1, y, DEEP[3]); c.set(x + 1, y + 1, DEEP[0])
    pink = ramp('#E078A0')
    for x, y in ((7, 0), (1, 4), (13, 4)):
        c.set(x, y, pink[3]); c.set(x + 1, y, pink[2]); c.set(x, y + 1, pink[2]); c.set(x + 1, y + 1, pink[1])
        c.set(x + 1, y - 1, pink[4]) if y else None


@tile('wild_coffee')
def wild_coffee(c):
    """A lanky understorey shrub: opposite pairs of pointed glossy leaves, red cherries tight against the stem."""
    G(c, [
        ".......33.......",
        "......3432......",
        "......3221......",
        ".3333..ab..3332.",
        "344332.ab.343221",
        ".22211DCbDC2211.",
        "......CAbCA.....",
        ".......ab.......",
        ".3333..ab..3332.",
        "344332.ab.343221",
        ".22211DCbDC2211.",
        "......CAbCA.....",
        ".......ab.......",
        "..333..ab..332..",
        ".34432.ab.34321.",
        "..221..ab..211..",
    ], K(DEEP, BARK, REDR))


@tile('coffee_bush')
def coffee_bush(c):
    """The tended shrub: the same leaves and cherries, closer tiers, heavy with fruit."""
    G(c, [
        "......3443......",
        ".333.332221.332.",
        "344332DCbDC43221",
        "22211.CAbCA.2211",
        ".DC.333ab333.DC.",
        ".CA34432b34432CA",
        "333.221DCb221.33",
        "34432.DCACA.3432",
        "2221DCCAbDC.2221",
        "..33CA.abCA33...",
        ".3443.33b33.3432",
        ".222134423442221",
        "..DC.221b221DC..",
        "..CA...ab...CA..",
        ".......ab.......",
        ".......ab.......",
    ], K(DEEP, BARK, REDR))


TEA = ramp('#3F8444')
FLUSH = ramp('#8CC050')


@tile('wild_tea')
def wild_tea(c):
    """An untended tea tree: a twiggy little shrub of small dark leaves, a few white camellia flowers."""
    c.rect(7, 11, 8, 15, BARK[2]); c.vline(8, 11, 15, BARK[1])
    c.line(7, 12, 4, 9, BARK[1]); c.line(8, 11, 11, 8, BARK[1])
    for cx, cy, rx, ry in ((7.5, 3.5, 3.2, 3), (3.5, 7.5, 3.2, 2.8), (11.5, 6.5, 3.4, 3), (7.5, 8, 2.6, 2.4)):
        c.ball(cx, cy, rx, ry, TEA)
    for x, y in ((7, 10), (0, 7), (15, 6), (5, 5), (10, 3)):
        c.set(x, y, None)
    dashes(c, TEA, (2, 4, 6, 8))
    for x, y in ((4, 7), (11, 5)):
        c.set(x, y, WHITE[4]); c.set(x + 1, y, WHITE[3]); c.set(x, y + 1, WHITE[3]); c.set(x + 1, y + 1, YELLOW[2])


@tile('tea_bush')
def tea_bush(c):
    """A plucked tea bush: a dense flat-topped dome of small leaves, the new flush pale on top."""
    c.rect(7, 13, 8, 15, BARK[2]); c.vline(8, 13, 15, BARK[1])
    c.line(6, 14, 4, 12, BARK[1]); c.line(9, 14, 11, 12, BARK[1])
    for cx, cy, rx, ry in ((7.5, 8.5, 7.6, 5.2), (3, 10, 3, 3), (12, 10, 3, 3)):
        c.ball(cx, cy, rx, ry, TEA)
    for y in range(0, 4):
        c.hline(0, 15, y, None)                         # the plucking table: cut flat
    for x in range(2, 14):
        if c.get(x, 4) is not None:
            c.set(x, 4, FLUSH[3] if x % 3 else FLUSH[2])
    for x in range(1, 15):
        if c.get(x, 5) is not None and x % 4 in (0, 1):
            c.set(x, 5, FLUSH[2])
    c.dots(((3, 3), (6, 3), (7, 3), (10, 3), (12, 3)), FLUSH[4])
    dashes(c, TEA, (7, 9, 11))
    for x, y in ((0, 9), (15, 9), (5, 13), (10, 13)):
        c.set(x, y, None)


# ---- brambles ------------------------------------------------------------------------------------------------------

CANE = ramp('#8A5A4C')
BLACKB = [(24, 18, 34), (34, 26, 48), (46, 36, 64), (112, 98, 148), (150, 140, 180)]


def bramble(c, canes, leaves, black, red):
    for n, pts in enumerate(canes):
        c.dots(pts, CANE[2 if n == 0 else 1])
    for x, y in leaves:
        c.dots(((x, y), (x + 1, y)), LEAF[3]); c.set(x + 2, y, LEAF[2])
        c.dots(((x, y + 1), (x + 1, y + 1)), LEAF[2]); c.set(x + 2, y + 1, LEAF[0])
    for x, y in black:
        berry(c, x, y, BLACKB)
    for x, y in red:
        berry(c, x, y, REDR)


RCANE = ((8, 15), (8, 14), (9, 13), (9, 12), (9, 11), (10, 10), (10, 9), (10, 8), (10, 7), (11, 6), (11, 5), (11, 4),
         (12, 3), (12, 2), (13, 1), (14, 1), (15, 2), (15, 3))
LCANE = ((7, 15), (7, 14), (7, 13), (6, 12), (6, 11), (6, 10), (5, 9), (5, 8), (5, 7), (4, 6), (4, 5), (3, 4), (2, 3),
         (1, 3), (0, 4), (0, 5))


@tile('wild_bramble')
def wild_bramble(c):
    """Two arching thorny canes, leaves in threes, black ripe berries and red unripe ones."""
    bramble(c, (LCANE, RCANE), ((1, 1), (1, 7), (2, 11), (6, 7), (8, 3), (12, 6), (11, 10)),
            ((0, 6), (13, 8), (7, 9)), ((14, 4), (3, 9)))
    c.dots(((3, 6), (6, 9), (12, 4), (11, 8), (14, 0)), CANE[3])      # thorns


@tile('bramble_crop')
def bramble_crop(c):
    """The planted blackberry: three even canes, thick with leaf and fruit."""
    mirror = tuple((15 - x, y) for x, y in RCANE)
    mid = tuple((7, y) for y in range(3, 14))
    bramble(c, (mirror, RCANE, mid), ((6, 1), (1, 6), (12, 6), (2, 10), (11, 10), (4, 3), (9, 3), (6, 6), (5, 12), (8, 12)),
            ((14, 4), (1, 8), (13, 8), (8, 8), (3, 12)), ((0, 4), (5, 9), (11, 12)))


# ---- shells on the beach -------------------------------------------------------------------------------------------

@tile('seashells')
def seashells(c):
    """A pink scallop, a ribbed cockle and a little white clam lying on the sand."""
    G(c, [
        "................",
        "................",
        "................",
        "................",
        "................",
        "................",
        "................",
        ".......zyz......",
        "......zyzyx.....",
        "..434.wxyxwv....",
        ".43432.vwv..cdc.",
        "4342423....dcdcb",
        "4342423....dcbcb",
        ".342321....cbcba",
        "..3221......bab.",
        ".3211.0.........",
    ], K(ramp('#E89888'), ramp('#C89C68'), None, WHITE))


@tile('murex_shells')
def murex_shells(c):
    """Two spiny dye whelks: a knobbed body, a pointed spire, the long canal, a purple-stained mouth."""
    G(c, [
        "................",
        "................",
        "................",
        "................",
        ".........d.d.d..",
        "........dcdcdcd.",
        "....abaacPPcccdc",
        "........bPQbbbb.",
        "..d..d..da.a.a..",
        ".dccdccdc.......",
        "dcccbccccbb.....",
        "ccbcbcPPPbaaab..",
        ".bcbbbPQQbb.....",
        "..bbabbabb......",
        "..a..a..a.......",
        "................",
    ], K(None, ramp('#D8B48C'), P='#8A34A0', Q='#4A1860'))


@tile('pearl_oysters')
def pearl_oysters(c):
    """Rough grey oysters, one gaping with a pearl on its mother-of-pearl."""
    G(c, [
        "................",
        "................",
        "................",
        "................",
        "................",
        "...3443322......",
        "..342332221.....",
        ".34233222211....",
        ".3xyyyyxxxw1....",
        ".2wxPPxwwww0....",
        "32xyPqyyxxw10.33",
        "3423xxxxww211342",
        "322322212111.321",
        ".2211111000..210",
        "..0000000.....0.",
        "................",
    ], K(ramp('#7C7C80'), None, None, ramp('#B4A4CC'), P='#FFFFFF', q='#D8D0E8', w='#6C5C88'))
