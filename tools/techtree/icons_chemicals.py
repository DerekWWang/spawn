"""Chemicals, fuels, gases, powders and medicines, and the things that were misfiled among them.

Each id gets its own drawing: the container is chosen by what the stuff is and when it was made
(clay and wood early, glass and wicker for acids, steel drums and cans for fuels, cylinders for
gases, sacks and jars for powders), so that no two are mere recolours of each other.
"""
from pixel import (BLACK, BLUE, BRASS, BRICK, CLAY, CLOTH, CONCRETE, COPPER, DARK, DARKWOOD, FIRE, GLASS, GOLD, GREEN,
                   IRON, LEATHER, PAPER, PCB, RED, RUBBER, STEEL, STONE, WHITE, WOOD, icon, mix, ramp)

SNOW = [(132, 140, 160), (176, 182, 196), (214, 218, 222), (240, 240, 236), (255, 255, 255)]   # whites need hard shadows to show their form
YELLOW = ramp('#E2B93A')
AMBER = ramp('#B8742A')
BROWNGLASS = ramp('#8A4E22')
WATER = ramp('#4E9AD8')
WICKER = ramp('#B08A4E')
CORK = ramp('#B98E5E')


def pal(*ramps, **extra):
    """Key for Canvas.grid: the first ramp is '01234' (dark to light), then 'abcde', 'ABCDE', 'vwxyz', 'VWXYZ'."""
    key = {}
    for chars, R in zip(('01234', 'abcde', 'ABCDE', 'vwxyz', 'VWXYZ'), ramps):
        for ch, col in zip(chars, R):
            key[ch] = col
    key.update(extra)
    return key


def spans(*parts):
    """A side-on profile as {y: (x0, x1)} from (y0, y1, x0, x1) pieces."""
    d = {}
    for y0, y1, x0, x1 in parts:
        for y in range(y0, y1 + 1):
            d[y] = (x0, x1)
    return d


def solid(c, sp, R):
    """An opaque turned body (pot, drum, cylinder): shaded across each row like an upright cylinder."""
    for y, (x0, x1) in sp.items():
        w = x1 - x0
        for x in range(x0, x1 + 1):
            t = (x - x0) / w if w else .5
            c.set(x, y, R[3 if t < .2 else 4 if t < .35 else 2 if t < .65 else 1 if t < .9 else 0])


def glass(c, sp, G=GLASS):
    """An empty glass body: pale inside, a brighter left wall, a darker right wall."""
    for y, (x0, x1) in sp.items():
        for x in range(x0, x1 + 1):
            c.set(x, y, G[4] if x == x0 else G[2] if x == x1 else G[3])


def liquid(c, sp, top, L, inset=1, surface=True):
    """Fills a profile with liquid from row `top` down, leaving `inset` pixels of wall each side."""
    last = max(sp)
    for y, (x0, x1) in sp.items():
        if y < top:
            continue
        a, b = x0 + inset, x1 - inset
        if y == last and inset:
            continue
        for x in range(a, b + 1):
            t = (x - a) / (b - a) if b > a else .5
            c.set(x, y, L[4] if (surface and y == top) else L[3] if t < .3 else L[2] if t < .72 else L[1])


def label(c, x0, y0, x1, y1, band=None, paper=PAPER):
    c.rect(x0, y0, x1, y1, paper[3])
    c.vline(x1, y0, y1, paper[1])
    if band is not None:
        c.hline(x0, x1, (y0 + y1) // 2, band)


# ---- raw and early ---------------------------------------------------------------------------------------

@icon('niter')
def niter(c):
    """White needle crystals grown on a crust of earth."""
    c.grid([
        '................',
        '.......4........',
        '......43........',
        '..4...432..4....',
        '.43...432.43....',
        '.432.4432.432...',
        '.432.44324432...',
        '..4324432432....',
        '..4324432432.4..',
        '..43244324324...',
        '.b4324324432cb..',
        'bcc43243243ccba.',
        'bcccc4324cccbba.',
        '.bbcccccccbbaa..',
        '..aabbbbbbaa....',
    ], pal(SNOW, ramp('#8A7458')))
    c.outline()


@icon('rubber_latex')
def rubber_latex(c):
    """A tin cup hung on the trunk under the slanting cut, milk-white latex running down into it."""
    bark = ramp('#7A5E44')
    c.grid([
        '.bcdcba.........',
        '.44dcba.........',
        '.b344ba.........',
        '.bcd344.........',
        '.bcdc34.........',
        '.bcdcb4.........',
        '.bcdcb4CCCCCCCC.',
        '.bcdcbD44444443A',
        '.bcdcbD43333332A',
        '.bcdcbaDCCCCBBA.',
        '.bcdcbaDCCCBBA..',
        '.bcdcba.CBBBA...',
        '.bcdcba.........',
        '.bccdba.........',
    ], pal(SNOW, bark, STEEL), oy=1)
    c.outline()


@icon('natural_gas')
def natural_gas(c):
    """A blue gas flame on a burner."""
    c.grid([
        '................',
        '.......1........',
        '.......12.......',
        '......122.......',
        '......1232......',
        '.....12332......',
        '.....123321.....',
        '....1233321.....',
        '....12344321....',
        '....12344321....',
        '....12344321....',
        '.....123321.....',
        '....c.1221.a....',
        '...dcccbbbbaa...',
        '...cbbbbbbba0...',
    ], pal(BLUE, BRASS, **{'1': '#2E5BD0', '2': '#4C96F0', '3': '#9ADCF8', '4': '#F4FCFF', '0': BRASS[0]}))
    c.outline()


@icon('titanium_ore')
def titanium_ore(c):
    """A heavy black lump of ilmenite with rusty rutile streaks and a metallic glint."""
    c.grid([
        '................',
        '................',
        '.....44332......',
        '...4443322211...',
        '..443332222111..',
        '.4433r3222r1110.',
        '.433332221111r0.',
        '.4333r22s11rr00.',
        '.33322221rr1100.',
        '.3322s2211r1000.',
        '.32222111110000.',
        '..2r21111r0000..',
        '...21111000.....',
    ], pal(ramp('#5E5056'), r='#A8563A', s='#C9CCD6'), oy=1)
    c.outline()


@icon('wood_tar')
def wood_tar(c):
    """A clay pot of black tar that has run down over the lip."""
    tar = ramp('#2A2220')
    solid(c, spans((3, 3, 3, 12), (4, 5, 4, 11), (6, 6, 3, 12), (7, 7, 2, 13), (8, 12, 1, 14), (13, 13, 2, 13), (14, 14, 4, 11)), CLAY)
    c.hline(4, 11, 3, tar[1]); c.hline(5, 9, 3, tar[3])        # the tar standing in the mouth
    c.rect(5, 4, 6, 9, tar[1]); c.vline(5, 4, 8, tar[3]); c.set(6, 10, tar[1])          # a thick run
    c.rect(9, 4, 9, 7, tar[1]); c.set(12, 4, tar[1]); c.vline(12, 5, 6, tar[1])
    c.outline()


@icon('potash')
def potash(c):
    """An iron boiling pot with the grey-white salt left in it."""
    ash = ramp('#D6D2C6')
    c.ball(7.5, 8.5, 6.5, 5.5, DARK)
    c.rect(0, 0, 15, 5, None)
    c.hline(1, 14, 6, IRON[3]); c.hline(1, 3, 6, IRON[4])     # the rim
    c.ball(7.5, 5.5, 5, 2.6, ash); c.hline(3, 12, 6, ash[1])
    c.dots([(5, 4), (9, 5)], ash[1])
    c.rect(3, 14, 4, 14, DARK[1]); c.rect(11, 14, 12, 14, DARK[1])  # feet
    c.dots([(0, 7), (15, 7)], IRON[2])                            # lugs
    c.outline()


@icon('flour')
def flour(c):
    """An open cloth sack, its neck rolled back on white flour."""
    c.grid([
        '................',
        '.....344443.....',
        '....34444432....',
        '...b344443322b..',
        '..bdccbbbbccdcb.',
        '..adddcccccccba.',
        '..bdddcccccccb..',
        '.bdddccccccccba.',
        '.bddccAcAccccba.',
        '.bddcccAcccccba.',
        '.bddccAcAcccbba.',
        '.bddcccAccccbba.',
        '.bbdccccccccbaa.',
        '..bbccccccbbaa..',
        '...aabbbbbaa....',
    ], pal(SNOW, CLOTH, A=WOOD[2], B=WOOD[3]))
    c.outline()


@icon('glycerol')
def glycerol(c):
    """A squat square-shouldered bottle with a glass ball stopper, thick colourless syrup inside."""
    syrup = ramp('#DCE4D0')
    sp = spans((6, 6, 4, 11), (7, 14, 3, 12))
    glass(c, sp)
    liquid(c, sp, 8, syrup)
    glass(c, spans((4, 5, 6, 9)))
    c.ball(7.5, 2, 2, 1.6, GLASS)                         # the stopper
    label(c, 5, 10, 10, 12, BRASS[2])
    c.vline(4, 8, 9, WHITE[4])
    c.outline()


@icon('potassium_nitrate')
def potassium_nitrate(c):
    """A wide glass jar under a tied parchment cover, packed with refined white crystals."""
    sp = spans((4, 14, 3, 12))
    glass(c, sp)
    c.grid([
        '44134413',
        '43124312',
        '11441144',
        '44134312',
        '43114413',
        '14414312',
        '44314411',
        '43124312',
    ], pal(SNOW), ox=4, oy=6)
    c.rect(2, 2, 13, 3, PAPER[2]); c.hline(2, 13, 2, PAPER[4]); c.hline(3, 12, 4, CORK[1])   # the cover and its string
    c.vline(13, 2, 3, PAPER[1])
    c.outline()


@icon('beer')
def beer(c):
    """A staved wooden tankard running over with foam."""
    foam = ramp('#F2E8C8')
    c.cyl_v(3, 5, 10, 14, WOOD)
    c.vline(5, 5, 14, WOOD[1]); c.vline(8, 5, 14, WOOD[0])
    c.hline(3, 10, 7, IRON[2]); c.hline(3, 10, 12, IRON[2]); c.set(4, 7, IRON[4]); c.set(4, 12, IRON[4])
    c.hline(11, 12, 7, WOOD[2]); c.vline(13, 8, 10, WOOD[1]); c.hline(11, 12, 11, WOOD[1])       # handle
    c.ball(5, 3.5, 2.8, 2.2, foam); c.ball(8.8, 3.2, 2.6, 2.4, foam)
    c.rect(3, 4, 10, 5, foam[3]); c.hline(4, 9, 5, foam[2])
    c.rect(3, 6, 3, 8, foam[3]); c.set(10, 6, foam[2])       # foam running down
    c.outline()


@icon('herbal_remedies')
def herbal_remedies(c):
    """A stone mortar and pestle with fresh leaves in it."""
    leaf = ramp('#5AA048')
    c.grid([
        '..........43....',
        '.........432....',
        '........432.....',
        '...BC..432.CB...',
        '..BCDC432.CDCA..',
        '..ACDC32BCDCA...',
        '.4443333333322..',
        '.3444333332221..',
        '.2344333322211..',
        '..23433322211...',
        '..22333222110...',
        '...222221110....',
        '....3222110.....',
        '...443322110....',
        '...332221100....',
    ], pal(STONE, WOOD, leaf))
    c.outline()


@icon('ink')
def ink(c):
    """A squat inkwell with a quill standing in it."""
    well = ramp('#3A4270')
    c.grid([
        '............34..',
        '...........344..',
        '..........3443..',
        '.........34432..',
        '.........3443...',
        '........3432....',
        '........C32.....',
        '.......C........',
        '....bcabcb......',
        '....bc00cb......',
        '..bbcccccbba....',
        '.bcddcccccbba...',
        '.bcdcccccccba...',
        '.bccccccccbba...',
        '.abbbbbbbbbaa...',
    ], pal(SNOW, well, CORK, **{'0': '#14142A'}))
    c.outline()


@icon('slaked_lime')
def slaked_lime(c):
    """A coopered bucket heaped with wet white lime putty."""
    c.grid([
        '......B..B......',
        '.....B....B.....',
        '....B.4444.B....',
        '...B44444433B...',
        '..b4444433332b..',
        '..c3344333322a..',
        '..dCCCCCCCCCCa..',
        '..dccbcbcbbaba..',
        '..dccbcbcbbaba..',
        '...dcbcbcbbab...',
        '...dcbcbcbbab...',
        '...CCCCCCCCCC...',
        '...dcbcbcbaab...',
        '....bbbbbaaa....',
    ], pal(SNOW, WOOD, IRON), oy=1)
    c.outline()


@icon('mortar')
def mortar(c):
    """A trowel loaded with wet grey mortar."""
    mud = ramp('#A39E92')
    c.grid([
        '............cd..',
        '...........cdc..',
        '..........bcb...',
        '.........bcb....',
        '.........3a.....',
        '.....DCC.23.....',
        '....DDCCB32.....',
        '...4DCCBBA32....',
        '..443CBBA3322...',
        '.44333BA33221...',
        '.4333333332210..',
        '..3333322221100.',
        '....2222111000..',
        '.......11000....',
    ], pal(STEEL, WOOD, mud), oy=1)
    c.outline()


@icon('black_powder')
def black_powder(c):
    """A small powder keg, head knocked out, with powder spilled at its foot."""
    powder = ramp('#3A3838')
    solid(c, spans((3, 3, 4, 11), (4, 5, 3, 12), (6, 10, 2, 13), (11, 12, 3, 12), (13, 13, 4, 11)), WOOD)
    for x in (5, 8, 10):
        c.vline(x, 3, 13, WOOD[1])
    c.hline(3, 12, 5, IRON[2]); c.hline(3, 12, 11, IRON[2]); c.set(4, 5, IRON[4]); c.set(4, 11, IRON[4])
    c.hline(5, 10, 3, powder[1]); c.hline(6, 8, 3, powder[3])                   # the open head
    c.grid(['........dd..', '......ccdcc.', '....bccdccbb'], pal(WOOD, ramp('#55555C')), ox=3, oy=12)
    c.outline()


@icon('rocket_rudimentary')
def rocket_rudimentary(c):
    """A fire arrow: a red paper tube with a pointed cap lashed to a long bamboo stick, fuse alight."""
    c.grid([
        '............34..',
        '...........3432.',
        '..........34321.',
        '.........C4321..',
        '........BC321...',
        '.......3BCC1....',
        '......3432b.....',
        '.....34321c.....',
        '.....3321.cb....',
        '....F.21...cb...',
        '...FY.......c...',
        '..FYF.......cb..',
        '...F.........c..',
        '.............cb.',
    ], pal(RED, ramp('#C8B060'), PAPER, F=FIRE[2], Y=FIRE[4]), oy=1)
    c.outline()


# ---- the age of glass, wicker and iron ---------------------------------------------------------------------

@icon('acetic_acid')
def acetic_acid(c):
    """A carboy sunk in a wicker basket: only the glass shoulders and neck show, with pale vinegar acid inside."""
    acid = ramp('#E6DDB0')
    c.ball(7.5, 7, 5, 4, GLASS)
    for y in range(5, 8):
        for x in range(3, 13):
            if c.get(x, y) is not None:
                c.set(x, y, acid[3 if x < 7 else 2 if x < 11 else 1])
    c.rect(6, 2, 9, 3, GLASS[3]); c.vline(6, 2, 3, GLASS[4]); c.vline(9, 2, 3, GLASS[2])
    c.hline(6, 9, 1, CORK[2]); c.set(6, 1, CORK[4])
    solid(c, spans((7, 7, 1, 14), (8, 13, 2, 13), (14, 14, 3, 12)), WICKER)
    for y in range(8, 15):                                 # the weave
        for x in range(2, 14):
            if c.get(x, y) is not None and (x + y) % 2 == 0 and y != 7:
                c.set(x, y, mix(c.get(x, y), WICKER[0], .45))
    c.hline(1, 14, 7, WICKER[3]); c.hline(1, 5, 7, WICKER[4]); c.hline(2, 13, 11, WICKER[1])
    c.set(4, 5, WHITE[4])
    c.outline()


@icon('ethanol')
def ethanol(c):
    """A stoneware spirit jug: brown glazed top, cream body, a finger loop at the neck, three crosses on the front."""
    cream = ramp('#D9CBA6')
    brown = ramp('#8A5630')
    solid(c, spans((8, 13, 2, 12), (14, 14, 3, 11)), cream)
    solid(c, spans((3, 4, 6, 8), (5, 5, 5, 9), (6, 6, 4, 10), (7, 7, 3, 11)), brown)
    c.hline(6, 8, 2, brown[3]); c.hline(6, 8, 1, CORK[2]); c.set(6, 1, CORK[4])
    c.hline(10, 11, 3, brown[2]); c.vline(12, 4, 5, brown[1]); c.set(11, 6, brown[1])     # the loop handle
    c.dots([(5, 10), (7, 10), (9, 10), (6, 11), (8, 11), (5, 12), (7, 12), (9, 12)], brown[1])
    c.outline()


@icon('mercury')
def mercury(c):
    """Quicksilver: bright beads rolling in a shallow earthenware dish."""
    dish = ramp('#A8644A')
    quick = [(70, 78, 98), (120, 130, 150), (176, 186, 200), (224, 230, 238), (255, 255, 255)]
    c.grid([
        '....dddddddd....',
        '..ddccccccccdd..',
        '.dcckkkkk43kccd.',
        'dcckk344kk21kccb',
        'dckk34432kkkkkcb',
        'dckk33321k43kkcb',
        'dcckk221kk21kccb',
        '.bckkkkkkkkkkcb.',
        '.bbcckkkkkkccba.',
        '..abbccccccbba..',
        '....aabbbbaa....',
    ], pal(quick, dish, k=dish[0]), oy=3)
    c.outline()


@icon('ammonia')
def ammonia(c):
    """A squat, fat pressure bottle on a foot ring, with a guard collar round its valve."""
    body = ramp('#8C98A8')
    solid(c, spans((5, 5, 4, 11), (6, 12, 2, 13), (13, 13, 3, 12)), body)
    solid(c, spans((4, 4, 5, 10), (5, 6, 3, 12)), YELLOW)       # the shoulder
    c.hline(2, 13, 7, YELLOW[1])
    c.hline(4, 11, 14, DARK[1])                                 # foot ring
    c.rect(7, 2, 8, 3, BRASS[2]); c.set(7, 2, BRASS[4]); c.hline(9, 10, 2, BRASS[1])   # the valve
    c.vline(4, 1, 3, DARK[2]); c.vline(11, 1, 3, DARK[1]); c.hline(4, 6, 1, DARK[3])       # the collar
    c.rect(5, 9, 10, 11, WHITE[3]); c.hline(6, 9, 10, BLACK[1])
    c.outline()


@icon('coal_gas')
def coal_gas(c):
    """A gasholder: a riveted iron bell risen out of its tank, inside a frame of lattice guide columns."""
    bell = ramp('#6F8A7C')
    solid(c, spans((3, 3, 5, 10), (4, 4, 4, 11), (5, 13, 3, 12)), bell)
    c.hline(3, 12, 9, bell[0]); c.hline(3, 12, 10, bell[4])    # the lift joint
    for x in (5, 8, 10):
        c.dots([(x, 6), (x, 8), (x, 11), (x, 13)], bell[0])
    for x0 in (0, 14):                                          # lattice columns
        for y in range(1, 15):
            c.set(x0 + (y % 2), y, IRON[3] if x0 == 0 else IRON[1])
            c.set(x0 + 1 - (y % 2), y, DARK[1])
    c.hline(0, 15, 1, IRON[2]); c.hline(0, 7, 1, IRON[4])
    c.hline(0, 15, 14, STONE[1]); c.hline(0, 7, 14, STONE[3])
    c.outline()


@icon('corned_powder')
def corned_powder(c):
    """A powder horn tipped out on a heap of coarse black grains."""
    horn = ramp('#D4C296')
    grain = ramp('#55555C')
    c.grid([
        '..........cddBA.',
        '.......ccdddcBA.',
        '.....ccddddccBA.',
        '...bccdddccbbBA.',
        '..bccdccbbb..A..',
        '.bccbbb.........',
        '.ybb............',
        'yx...2.2........',
        '....2.3.2.......',
        '...232323.2.....',
        '..23132313232...',
        '.2313231323122..',
    ], pal(grain, horn, WOOD, BRASS), oy=2)
    c.outline()


@icon('laudanum')
def laudanum(c):
    """A small brown medicine bottle with a red-banded label, beside the poppy head it came from."""
    pod = ramp('#8FA07A')
    solid(c, spans((3, 3, 2, 6), (4, 4, 3, 5), (5, 5, 2, 6), (6, 14, 1, 7)), BROWNGLASS)
    c.rect(3, 1, 5, 2, CORK[2]); c.vline(3, 1, 2, CORK[4])
    c.rect(2, 8, 6, 12, PAPER[3]); c.hline(2, 6, 10, RED[2]); c.vline(6, 8, 12, PAPER[1])
    c.ball(11.5, 9, 2.7, 2.7, pod)
    c.hline(10, 13, 5, pod[1]); c.hline(11, 12, 6, pod[2]); c.dots([(10, 5), (12, 5)], pod[3])
    c.vline(11, 12, 14, pod[1]); c.vline(12, 12, 14, pod[0])
    c.outline()


@icon('glassware')
def glassware(c):
    """Blown laboratory glass: a conical flask and a lipped beaker, empty and shining."""
    fl = spans((2, 5, 4, 6), (6, 7, 3, 7), (8, 9, 2, 8), (10, 11, 1, 9), (12, 14, 0, 10))
    fl = {y: (max(1, a), min(9, b)) for y, (a, b) in fl.items()}
    glass(c, fl)
    c.hline(3, 7, 1, GLASS[2]); c.hline(3, 5, 1, GLASS[4])
    c.vline(3, 9, 12, WHITE[4]); c.set(5, 3, WHITE[4])
    c.hline(1, 9, 14, GLASS[1])
    bk = spans((8, 14, 10, 14))
    glass(c, bk)
    c.hline(10, 15, 7, GLASS[2]); c.hline(10, 12, 7, GLASS[4])
    c.hline(10, 14, 14, GLASS[1])
    c.dots([(13, 9), (13, 11), (13, 13)], WHITE[4]); c.vline(11, 9, 12, WHITE[4])
    c.outline()


@icon('sodium_sulfate')
def sodium_sulfate(c):
    """Salt cake: a white heap with a wooden scoop stuck in it."""
    c.grid([
        '...........cd...',
        '..........cdb...',
        '.........cdb....',
        '.......dcdb.....',
        '......dccbb.....',
        '.....4dcbba.....',
        '....4443bb32....',
        '...444433332....',
        '..44443333322...',
        '.4443433313221..',
        '.44333132322211.',
        '4433333322212110',
        '.33322222211110.',
    ], pal(SNOW, WOOD), oy=2)
    c.outline()


@icon('sodium_hydroxide')
def sodium_hydroxide(c):
    """A tin of caustic soda, lid off, white pellets heaped in it and a corrosive warning on the label."""
    solid(c, spans((5, 14, 3, 12)), IRON)
    c.hline(3, 12, 5, IRON[4]); c.hline(3, 12, 14, IRON[0])
    c.ball(7.5, 4, 4.4, 2.6, SNOW)
    c.dots([(6, 3), (9, 4), (7, 5), (4, 4)], SNOW[1])
    c.rect(4, 8, 11, 12, YELLOW[2]); c.vline(11, 8, 12, YELLOW[1]); c.hline(4, 11, 8, YELLOW[3])
    c.grid(['..00..', '.0000.', '..00..'], pal(BLACK), ox=5, oy=9)
    c.outline()


@icon('smallpox_vaccine')
def smallpox_vaccine(c):
    """A vaccinator's lancet with a drop of lymph on its point, and the little corked tube the lymph is kept in."""
    shell = ramp('#7A4A2A')
    lymph = ramp('#E0C86A')
    c.grid([
        '.............R..',
        '............4R..',
        '...........432..',
        '..........4321..',
        '.........4321...',
        '........4321....',
        '.......cb21.....',
        '......cdb.......',
        '.....cdb...CC...',
        '....cdb...yxxw..',
        '...cdb....zxxw..',
        '..cdb.....zxxw..',
        '.cdb......zxxw..',
        '.bb........ww...',
    ], pal(STEEL, shell, CORK, lymph, R=RED[2]), oy=1)
    c.set(11, 10, GLASS[4]); c.set(11, 9, GLASS[4])
    c.outline()


@icon('hydrogen')
def hydrogen(c):
    """A tall slim red cylinder under a screwed dome cap, flame mark on its label."""
    solid(c, spans((4, 4, 5, 10), (5, 14, 4, 11)), RED)
    solid(c, spans((1, 1, 6, 9), (2, 3, 5, 10)), DARK)          # the cap
    c.hline(6, 8, 1, DARK[4])
    c.rect(5, 7, 10, 11, WHITE[3]); c.vline(10, 7, 11, WHITE[1])
    c.grid(['.F..', 'FYF.', 'FYF.'], {'F': FIRE[1], 'Y': FIRE[3]}, ox=6, oy=8)
    c.hline(4, 11, 14, RED[0])
    c.outline()


@icon('cement')
def cement(c):
    """A full paper sack of Portland cement, stitched at the ends, a little grey dust leaking from one corner."""
    kraft = ramp('#C4AA78')
    c.grid([
        '..cddddddddddc..',
        '.ccdeeddddddccb.',
        '.cdeedddddddccb.',
        '.cRRRRRRRRRRRRb.',
        '.cddddddddddccb.',
        '.cd000d0000dccb.',
        '.cdddddddddcccb.',
        '.cRRRRRRRRRRRRb.',
        '.cddddddddccccb.',
        '.bccccccccccbba.',
        '..bbbbbbbbbbb122',
        '...........12211',
    ], pal(CONCRETE, kraft, R=BLUE[1]), oy=2)
    c.dots([(1, 3), (1, 11), (14, 3)], kraft[0])
    c.outline()


@icon('lead_acid_battery')
def lead_acid_battery(c):
    """A black-cased battery: six filler caps in a row and two lead posts, marked plus and minus."""
    case = ramp('#40444E')
    lead = ramp('#9AA0AA')
    c.box(1, 6, 14, 14, case)
    c.rect(1, 5, 14, 6, case[3]); c.hline(1, 14, 5, case[4]); c.hline(1, 14, 7, case[0])
    for x in (4, 6, 8, 10):
        c.set(x, 5, YELLOW[3]); c.set(x, 4, YELLOW[2])
    c.rect(1, 2, 2, 4, lead[2]); c.vline(1, 2, 4, lead[4]); c.rect(13, 2, 14, 4, lead[2]); c.vline(14, 2, 4, lead[0])
    c.hline(3, 5, 10, RED[3]); c.vline(4, 9, 11, RED[3])           # plus
    c.hline(10, 12, 10, WATER[3])                                   # minus
    c.vline(7, 8, 13, case[1]); c.vline(8, 8, 13, case[3])
    c.outline()


@icon('quinine')
def quinine(c):
    """A tall green tonic bottle, corked, with a paper label: bitter bark extract against the fever."""
    green = ramp('#3F8A5C')
    solid(c, spans((2, 2, 6, 9), (3, 4, 7, 8), (5, 5, 6, 9), (6, 6, 5, 10), (7, 14, 4, 11)), green)
    c.rect(7, 0, 8, 1, CORK[2]); c.set(7, 0, CORK[4])
    c.rect(5, 9, 10, 12, PAPER[3]); c.vline(10, 9, 12, PAPER[1])
    c.hline(6, 9, 10, RED[2]); c.hline(6, 8, 11, PAPER[1])
    c.vline(5, 6, 7, WHITE[4])
    c.outline()


@icon('silver_nitrate')
def silver_nitrate(c):
    """Lunar caustic: a wide brown jar that keeps the light out, flat glass stopper, the moon of silver on its label."""
    solid(c, spans((5, 5, 5, 10), (6, 6, 3, 12), (7, 14, 2, 13)), BROWNGLASS)
    c.rect(4, 3, 11, 4, GLASS[3]); c.hline(4, 11, 3, GLASS[4]); c.vline(11, 3, 4, GLASS[2])
    c.rect(6, 1, 9, 2, GLASS[3]); c.hline(6, 9, 1, GLASS[4])
    c.rect(4, 8, 11, 13, WHITE[3]); c.vline(11, 8, 13, WHITE[1])
    c.grid(['.00.', '0...', '0...', '.00.'], {'0': IRON[0]}, ox=6, oy=9)
    c.outline()


# ---- coal tar, the laboratory and the oil refinery ---------------------------------------------------------

@icon('coal_tar_aromatics')
def coal_tar_aromatics(c):
    """A glass retort, its swan neck running down to the right, a brown-gold distillate in the bulb."""
    oil = ramp('#B07A2C')
    c.ball(5.5, 9, 4.6, 4.6, GLASS)
    for y in range(9, 14):
        for x in range(1, 11):
            if c.get(x, y) is not None and ((x - 5.5) / 3.7) ** 2 + ((y - 9) / 3.7) ** 2 <= 1:
                c.set(x, y, oil[4] if y == 9 else oil[3 if x < 5 else 2 if x < 8 else 1])
    c.grid([
        '...4433.........',
        '..443..333......',
        '.........3322...',
        '...........2222.',
        '.............221',
        '..............21',
    ], pal(GLASS), oy=3)
    c.rect(4, 2, 5, 3, CORK[2]); c.set(4, 2, CORK[4])            # the tubulure and its stopper
    c.set(3, 7, WHITE[4]); c.set(3, 8, WHITE[4])
    c.outline()


@icon('diethyl_ether')
def diethyl_ether(c):
    """A sealed ether tin: a plain round can with a cone top and a little screw cap, green label, white band."""
    tin = ramp('#B9B4A4')
    solid(c, spans((5, 5, 4, 11), (6, 14, 3, 12)), tin)
    solid(c, spans((4, 4, 5, 10), (3, 3, 6, 9)), tin)
    c.rect(7, 1, 8, 2, BRASS[2]); c.set(7, 1, BRASS[4])
    c.hline(3, 12, 6, tin[1]); c.hline(3, 12, 14, tin[0])
    for y in range(8, 13):
        for x in range(3, 13):
            c.set(x, y, GREEN[3 if x < 5 else 2 if x < 10 else 1])
    c.hline(3, 12, 10, WHITE[3]); c.hline(10, 12, 10, WHITE[1])
    c.outline()


@icon('formaldehyde')
def formaldehyde(c):
    """A specimen jar: a pale fish hanging in yellowish formalin under a broad lid."""
    formalin = ramp('#D8CC8A')
    sp = spans((3, 14, 3, 12))
    glass(c, sp)
    liquid(c, sp, 4, formalin)
    c.rect(2, 1, 13, 2, DARK[2]); c.hline(2, 13, 1, DARK[4]); c.vline(13, 1, 2, DARK[0])
    c.grid([
        '..444...',
        '.44443..',
        '4404433.',
        '.444332.',
        '..4332..',
        '...32...',
        '..3223..',
        '.33..22.',
    ], pal(ramp('#E8B8A8'), **{'0': BLACK[1]}), ox=4, oy=5)
    c.vline(4, 5, 7, WHITE[4])
    c.outline()


@icon('nitroglycerin')
def nitroglycerin(c):
    """A stout corked bottle of pale oil, carried upright in a straw-packed box, marked with a red danger diamond."""
    oil = ramp('#E8DC8C')
    straw = ramp('#D8B85A')
    sp = spans((3, 4, 6, 9), (5, 5, 5, 10), (6, 11, 4, 11))
    glass(c, sp)
    liquid(c, sp, 6, oil, inset=1)
    c.rect(6, 1, 9, 2, CORK[2]); c.hline(6, 9, 1, CORK[4])
    c.grid(['.RR.', 'RRRR', 'RRRR', '.RR.'], {'R': RED[2]}, ox=6, oy=7)
    c.set(7, 8, RED[4])
    c.box(1, 11, 14, 14, WOOD)
    c.hline(2, 13, 10, straw[2]); c.dots([(3, 9), (2, 10), (6, 10), (12, 9), (10, 10), (13, 10)], straw[4]); c.dots([(3, 10), (12, 10)], straw[1])
    c.vline(5, 12, 13, WOOD[1]); c.vline(10, 12, 13, WOOD[1])
    c.outline()


@icon('phenol')
def phenol(c):
    """Carbolic acid in a cobalt-blue ribbed poison bottle, a death's head on its label."""
    cobalt = ramp('#2E4FB8')
    solid(c, spans((3, 4, 6, 9), (5, 5, 4, 11), (6, 14, 3, 12)), cobalt)
    for x in (4, 6, 8, 10):                                # the warning ribs you can feel in the dark
        c.vline(x, 6, 14, cobalt[4 if x < 7 else 2])
        c.vline(x + 1, 6, 14, cobalt[1 if x < 9 else 0])
    c.rect(6, 1, 9, 2, CORK[2]); c.hline(6, 9, 1, CORK[4])
    c.grid([
        '.4444.',
        '404404',
        '444444',
        '.4004.',
        '.4444.',
    ], pal(SNOW, **{'0': BLACK[0]}), ox=5, oy=8)
    c.outline()


@icon('aspirin')
def aspirin(c):
    """Two plain white tablets, each scored across the middle."""
    k = pal(SNOW)
    c.grid([
        '..3344..',
        '.344444.',
        '34444443',
        '34444443',
        '21111112',
        '34444443',
        '.344443.',
        '.123321.',
        '..1111..',
    ], k, ox=1, oy=5)
    c.grid([
        '.3344.',
        '344443',
        '211112',
        '344443',
        '.2332.',
        '.1111.',
    ], k, ox=9, oy=2)
    c.outline()


@icon('synthetic_dyes')
def synthetic_dyes(c):
    """Three corked jars of aniline colour: mauve, magenta and green."""
    def jar(x, y, colour):
        R = ramp(colour)
        c.rect(x, y + 1, x + 5, y + 6, R[2])
        c.vline(x, y + 1, y + 6, R[4]); c.vline(x + 1, y + 1, y + 6, R[3]); c.vline(x + 5, y + 1, y + 6, R[0]); c.vline(x + 4, y + 2, y + 6, R[1])
        c.hline(x, x + 5, y + 1, GLASS[3]); c.set(x, y + 1, GLASS[4])
        c.rect(x + 1, y - 1, x + 4, y, CORK[2]); c.hline(x + 1, x + 3, y - 1, CORK[4])
    jar(1, 2, '#8A4FC8')
    jar(9, 2, '#D83A8C')
    jar(5, 8, '#2FA86A')
    c.outline()


@icon('water_turbine')
def water_turbine(c):
    """A turbine runner seen down the shaft: curved steel buckets between a hub and a shroud ring."""
    import math
    for y in range(16):
        for x in range(16):
            dx, dy = x - 7.5, y - 7.5
            d = math.hypot(dx, dy)
            lit = dx + dy < 0
            if d <= 1.6:
                c.set(x, y, BRASS[4] if lit else BRASS[1])
            elif d <= 6.2:
                a = (math.atan2(dy, dx) - d * .5) % (2 * math.pi / 6) / (2 * math.pi / 6)
                c.set(x, y, (STEEL[4] if lit else STEEL[2]) if a < .5 else '#1C2946')
            elif d <= 7.3:
                c.set(x, y, IRON[4] if dx + dy < -5 else IRON[3] if lit else IRON[1] if dx + dy < 6 else IRON[0])
    c.outline()


@icon('deep_water_port')
def deep_water_port(c):
    """A red quay crane swinging a crate out over deep blue water from a stone wharf."""
    c.grid([
        '.....dd.........',
        '....dedccccccc..',
        '...dd.cc....k...',
        '..deeddcb...k...',
        '..deGGdcb...k...',
        '..dddccbb..DDDD.',
        '..d..bb.b..CCCB.',
        '..d..b..b..CBBB.',
        '.dd..b..bb......',
        '3433333332......',
        '2322232221yxyyxy',
        '2222322221xxyxxx',
        '2232223221xwxxwx',
        '1111111110wwwwww',
    ], pal(STONE, ramp('#D8642C'), WOOD, WATER, k=IRON[1], G=GLASS[3]), oy=1)
    c.outline()


@icon('oxygen')
def oxygen(c):
    """A tall slim cylinder, white shouldered, with a handwheel valve and no cap."""
    body = ramp('#3A5FA8')
    solid(c, spans((6, 14, 5, 10)), body)
    solid(c, spans((3, 3, 6, 9), (4, 5, 5, 10)), SNOW)
    c.rect(7, 1, 8, 2, BRASS[2]); c.set(7, 1, BRASS[4])
    c.hline(5, 10, 0, DARK[2]); c.hline(5, 7, 0, DARK[4])     # the handwheel
    c.hline(9, 11, 2, BRASS[1])                                # the outlet
    c.hline(5, 10, 14, body[0])
    c.outline()


@icon('bayer_liquor')
def bayer_liquor(c):
    """An open steel settling tank brim full of hot caustic liquor, stained red by the bauxite mud."""
    mud = ramp('#A8452E')
    solid(c, spans((5, 13, 1, 14)), STEEL)
    c.ellipse(7.5, 5, 6.6, 2.6, STEEL[1])
    c.ellipse(7.5, 5, 5.6, 1.8, mud[2])
    c.hline(4, 8, 4, mud[4]); c.hline(5, 11, 6, mud[1])
    c.hline(1, 14, 9, STEEL[0]); c.hline(1, 14, 10, STEEL[3])            # a stiffening ring
    c.hline(1, 14, 13, IRON[0])
    c.vline(4, 7, 8, mud[1]); c.set(4, 9, mud[2])                        # a dribble down the side
    c.rect(2, 14, 3, 14, IRON[0]); c.rect(12, 14, 13, 14, IRON[0])
    c.grid(['.4.', '4..', '.4.'], pal(SNOW), ox=9, oy=0)             # steam
    c.outline()


@icon('diesel_fuel')
def diesel_fuel(c):
    """A yellow steel drum standing on end, two rolling hoops, a black fuel drop stencilled on it."""
    solid(c, spans((2, 14, 3, 12)), YELLOW)
    for y in (5, 10):
        c.hline(3, 12, y, YELLOW[4]); c.hline(3, 12, y + 1, YELLOW[0])
    c.hline(3, 12, 2, YELLOW[4]); c.hline(3, 12, 14, YELLOW[0])
    c.rect(5, 1, 6, 1, DARK[2])                                 # the bung
    c.grid(['.0.', '.0.', '000', '000'], pal(BLACK), ox=7, oy=6)
    c.outline()


@icon('fertilizer')
def fertilizer(c):
    """A stitched green bag standing upright with a sprouting plant printed on it, a few granules spilled beside."""
    gran = ramp('#E8C8B8')
    c.grid([
        '..b.c.c.c.cb....',
        '..cdddddddcb....',
        '..bbbbbbbbbb....',
        '..cdddccccbb....',
        '.cddd4c4cccba...',
        '.cdd444444cba...',
        '.cdd44B4B4cba...',
        '.cdd444B44cba...',
        '.cdd444B44cba...',
        '.cdd444444cba...',
        '.cdddccccccba...',
        '.cddccccccbba.CD',
        '.cdccccccbbbaCDB',
        '.bbbbbbbbbbaCDBC',
    ], pal(SNOW, GREEN, gran, B=GREEN[1]), oy=1)
    c.outline()


@icon('gasoline')
def gasoline(c):
    """A red jerrycan: three-bar handle, a spout cap at the corner, a cross pressed into its side."""
    c.box(2, 4, 13, 14, RED)
    c.rect(3, 5, 12, 13, RED[2]); c.vline(3, 5, 13, RED[3])
    c.line(4, 6, 11, 12, RED[1]); c.line(11, 6, 4, 12, RED[1])
    c.line(4, 5, 11, 11, RED[4]); c.set(11, 5, RED[4])
    c.hline(3, 8, 1, RED[3]); c.vline(3, 2, 3, RED[2]); c.vline(8, 2, 3, RED[1]); c.hline(4, 7, 2, None)     # the handle
    c.hline(3, 8, 3, RED[1])
    c.rect(10, 2, 13, 3, DARK[2]); c.hline(10, 12, 2, DARK[4]); c.set(13, 3, DARK[0])        # the cap
    c.outline()


@icon('kerosene')
def kerosene(c):
    """A blue lamp-oil can: round body, cone top, a long thin pouring spout and a wire bail, a flame on the front."""
    solid(c, spans((7, 14, 2, 10)), BLUE)
    solid(c, spans((6, 6, 3, 9), (5, 5, 4, 8)), BLUE)
    c.rect(5, 4, 7, 4, BRASS[2]); c.set(5, 4, BRASS[4])
    c.hline(2, 10, 7, BLUE[4]); c.hline(2, 10, 14, BLUE[0])
    c.line(11, 10, 14, 4, IRON[3]); c.line(11, 11, 14, 5, IRON[1]); c.set(11, 12, IRON[1])   # the spout
    c.dots([(2, 5), (2, 4), (3, 3), (4, 2), (5, 1), (6, 1), (7, 1), (8, 2), (9, 3), (10, 4), (10, 5)], IRON[2])   # the bail
    c.grid(['.F.', 'FYF', 'FYF', '.F.'], {'F': FIRE[2], 'Y': FIRE[4]}, ox=5, oy=9)
    c.outline()


@icon('lithium_carbonate')
def lithium_carbonate(c):
    """A bulk bag of white powder: a woven cube slung from four lifting loops."""
    bag = ramp('#DCD8CC')
    c.grid([
        '..D..D....D..C..',
        '..D..D....D..C..',
        '..CD.D....D.DC..',
        '.eeeddddddddccb.',
        '.edddddddddcccb.',
        '.eddddddddccccb.',
        '.eddd0000dcccba.',
        '.eddd4444dcccba.',
        '.eddd4004dcccba.',
        '.eddd4444dcccba.',
        '.edddddddccccba.',
        '.eddddddcccccba.',
        '.dccccccccccbba.',
        '..bbbbbbbbbbba..',
    ], pal(SNOW, bag, ramp('#4E9AE8')), oy=1)
    c.outline()


@icon('lubricating_oil')
def lubricating_oil(c):
    """An oil can: a squat copper pot with a cone top, a long thin steel spout and a finger loop, a drop at the tip."""
    oil = ramp('#C89A2C')
    c.grid([
        '.............43.',
        '............43.Y',
        '...........43..y',
        '..........43....',
        '.........43.....',
        '....cd..43......',
        '...cddc32.......',
        '..cdddccb.......',
        '.deeddccbbbb....',
        '.deddcccba..b...',
        '.deddcccba..b...',
        '.deddcccba..a...',
        '.dddccccbaaa....',
        '.bbbbbbbaa......',
    ], pal(STEEL, COPPER, Y=oil[3], y=oil[2]), oy=1)
    c.outline()


@icon('naphtha')
def naphtha(c):
    """An olive drum laid on a wooden cradle with a brass tap in its head, dripping light spirit."""
    olive = ramp('#7E8A4A')
    c.cyl_h(1, 3, 12, 11, olive)
    for x in (4, 9):
        c.vline(x, 3, 11, olive[1]); c.vline(x + 1, 3, 11, olive[3])
    c.vline(12, 3, 11, olive[0]); c.vline(1, 3, 11, olive[3])
    c.rect(13, 9, 14, 10, BRASS[2]); c.set(13, 9, BRASS[4]); c.set(14, 8, BRASS[1]); c.set(14, 11, BRASS[1])
    c.set(14, 13, GLASS[4]); c.set(14, 14, GLASS[3])
    c.rect(2, 12, 3, 14, WOOD[2]); c.rect(9, 12, 10, 14, WOOD[1]); c.hline(1, 11, 13, WOOD[2]); c.hline(1, 4, 13, WOOD[3])
    c.outline()


@icon('smokeless_powder')
def smokeless_powder(c):
    """An open brass cartridge case with the grey-green sticks of smokeless powder it is charged with tipped out beside it."""
    grain = ramp('#7C8468')
    solid(c, spans((1, 3, 4, 7), (4, 4, 3, 8), (5, 12, 2, 9), (14, 14, 1, 10)), BRASS)
    c.hline(2, 9, 13, BRASS[0]); c.hline(3, 8, 13, BRASS[1])                     # the extractor groove
    c.hline(4, 7, 1, BLACK[0]); c.hline(5, 6, 1, grain[1])                        # the open mouth
    c.grid([
        '...c....',
        '..cdb.c.',
        '.bcdcbdb',
        '.cdcbcdb',
        'bcdccbcb',
        '.bbabba.',
    ], pal(BRASS, grain), ox=8, oy=9)
    c.hline(9, 10, 14, BRASS[0])
    c.outline()


@icon('high_octane_gasoline')
def high_octane_gasoline(c):
    """A filling-station pump: a tall red cabinet with a round dial, a lit globe on top and a hose on its hook."""
    c.grid([
        '.....DEE........',
        '....DEEED.......',
        '....CDDDC.......',
        '...cdddddcb.....',
        '...de444dcb.kk..',
        '...d44044cb...k.',
        '...d44404cb...k.',
        '...de444ccb...k.',
        '...ddddcccbkk.k.',
        '...ddddcccb.k.k.',
        '...ddddcccb.kkk.',
        '...dddccccb.....',
        '..3333333322....',
        '..2222222211....',
    ], pal(IRON, RED, ramp('#F4E8B0'), k=RUBBER[2], **{'0': BLACK[0]}), oy=1)
    c.outline()


@icon('petrochemical_feedstock')
def petrochemical_feedstock(c):
    """A pressure sphere on its ring of legs: where a cracker's light gases are stored."""
    tank = ramp('#C9CED6')
    for x in (3, 7, 12):
        c.vline(x, 9, 14, DARK[2])
    c.vline(8, 9, 14, DARK[1])
    c.line(3, 14, 7, 11, DARK[1]); c.line(8, 11, 12, 14, DARK[1])
    c.ball(7.5, 6.5, 6.4, 5.8, tank)
    c.hline(2, 13, 7, tank[1]); c.hline(2, 6, 7, tank[2])       # the equator weld
    c.rect(7, 0, 8, 0, RED[2])                                    # relief valve
    c.rect(9, 9, 12, 10, YELLOW[3]); c.hline(10, 11, 9, BLACK[0]); c.hline(9, 12, 10, YELLOW[1])    # a hazard plate
    c.hline(2, 13, 15, STONE[1])
    c.outline()


@icon('diesel_generator')
def diesel_generator(c):
    """A generator set: a yellow housing on a skid, louvres at the engine end, an exhaust stack, a lightning flash."""
    c.box(1, 5, 14, 12, YELLOW)
    for y in (7, 9):
        c.hline(2, 5, y, YELLOW[0]); c.hline(2, 5, y + 1, YELLOW[3])
    c.rect(11, 6, 13, 8, DARK[1]); c.set(11, 7, GREEN[3]); c.set(13, 7, RED[3])        # control panel
    c.grid(['..0', '.0.', '000', '.0.', '0..'], pal(BLACK), ox=7, oy=6)
    c.rect(3, 2, 4, 4, IRON[2]); c.vline(3, 2, 4, IRON[4]); c.hline(2, 5, 1, IRON[1])   # the stack and its rain cap
    c.rect(1, 13, 14, 13, DARK[1]); c.rect(2, 14, 4, 14, DARK[0]); c.rect(11, 14, 13, 14, DARK[0])
    c.outline()


@icon('insulin')
def insulin(c):
    """A little rubber-stoppered vial with an orange cap, and the fine orange-capped syringe that goes with it."""
    clear = ramp('#DCE8EC')
    orange = ramp('#F08A2C')
    sp = spans((6, 14, 1, 7))
    glass(c, sp)
    liquid(c, sp, 7, clear)
    c.rect(2, 2, 6, 3, orange[2]); c.hline(2, 6, 2, orange[4]); c.vline(6, 2, 3, orange[1])
    c.rect(3, 4, 5, 5, IRON[3]); c.set(5, 5, IRON[1])
    c.rect(2, 9, 6, 12, WHITE[3]); c.hline(2, 6, 10, orange[2]); c.vline(6, 9, 12, WHITE[1])
    c.hline(10, 14, 1, WHITE[2]); c.vline(12, 2, 3, WHITE[1])                     # plunger
    c.hline(10, 14, 4, WHITE[3])
    c.rect(11, 5, 13, 10, GLASS[3]); c.vline(11, 5, 10, GLASS[4]); c.vline(13, 5, 10, GLASS[2])
    c.dots([(12, 6), (12, 8)], BLACK[1])
    c.rect(11, 11, 13, 12, orange[2]); c.rect(12, 13, 12, 14, orange[2]); c.set(11, 11, orange[4])
    c.outline()


@icon('organic_solvents')
def organic_solvents(c):
    """A tinplate solvent can: tall and flat, a wire handle on the shoulder and a small screw cap at the corner."""
    tin = ramp('#B4BAC2')
    orange = ramp('#E0702C')
    c.box(2, 4, 13, 14, tin)
    c.rect(3, 7, 12, 12, orange[2]); c.hline(3, 12, 7, orange[3]); c.vline(12, 7, 12, orange[1])
    c.grid(['.F..', 'FYF.', 'FYF.', '.F..'], {'F': BLACK[1], 'Y': WHITE[3]}, ox=6, oy=8)
    c.rect(3, 2, 5, 3, DARK[2]); c.hline(3, 5, 2, DARK[4])                         # the cap
    c.hline(8, 11, 1, IRON[2]); c.vline(7, 2, 3, IRON[2]); c.vline(12, 2, 3, IRON[1])   # the handle
    c.outline()


@icon('vaccines')
def vaccines(c):
    """A filled hypodermic syringe held point down, a bead at the needle's tip."""
    dose = ramp('#58B8D8')
    c.grid([
        '............aab.',
        '.............ba.',
        '...........ab.a.',
        '..........ab....',
        '.......b.4b.....',
        '........b34.....',
        '.......4yx3b....',
        '......4yxw3.b...',
        '.....4yxw3......',
        '....4yxw3.......',
        '....3xw3........',
        '...2333.........',
        '..2.............',
        '.2..............',
    ], pal(GLASS, IRON, WHITE, dose), oy=0)
    c.set(0, 14, dose[3]); c.set(0, 15, dose[2])
    c.outline()


@icon('argon')
def argon(c):
    """A welder's shielding gas: a grey cylinder with a dark green shoulder, a regulator and gauge on the valve, a hose hanging."""
    body = ramp('#A4AAB4')
    green = ramp('#2E6E4E')
    solid(c, spans((7, 14, 2, 9)), body)
    solid(c, spans((5, 5, 3, 8), (6, 7, 2, 9)), green)
    c.rect(5, 3, 6, 4, BRASS[2]); c.set(5, 3, BRASS[4])
    c.rect(7, 3, 9, 3, BRASS[2])
    c.rect(9, 0, 13, 4, BRASS[1]); c.rect(10, 1, 12, 3, WHITE[3]); c.set(11, 2, BLACK[0]); c.set(12, 1, RED[2])
    c.hline(9, 13, 0, BRASS[3])
    c.dots([(13, 5), (13, 6), (13, 7), (13, 8), (12, 9), (12, 10), (12, 11), (13, 12), (14, 13), (14, 14)], RUBBER[1])
    c.hline(2, 9, 14, body[0])
    c.outline()


@icon('calcium_carbide')
def calcium_carbide(c):
    """Grey lumps of carbide, one of them wetted and burning with a white acetylene flame."""
    rock = ramp('#8C8E94')
    c.grid([
        '......Y.........',
        '.....YWY........',
        '.....YWWY.......',
        '......YWY.......',
        '....4443Y.......',
        '...4443322......',
        '..44333222.443..',
        '..433322214433..',
        '.44332221443322.',
        '4443.2114333221.',
        '44332.1433222110',
        '4333221.32221110',
        '.3222110.221110.',
        '..21110...1100..',
    ], pal(rock, Y=FIRE[3], W='#FFFBE0'), oy=1)
    c.outline()


@icon('chlorine')
def chlorine(c):
    """A stout yellow cylinder under a heavy cap, a skull on its label, a wisp of green gas at the valve."""
    gas = ramp('#B8D45A')
    solid(c, spans((5, 5, 3, 9), (6, 14, 2, 10)), YELLOW)
    solid(c, spans((2, 4, 4, 8)), DARK)
    c.hline(5, 7, 2, DARK[4])
    c.grid([
        '.444.',
        '40404',
        '44444',
        '.404.',
    ], pal(SNOW, **{'0': BLACK[0]}), ox=4, oy=8)
    c.hline(2, 10, 14, YELLOW[0])
    c.grid([
        '..dd.',
        '.dedc',
        'ddccc',
        '.cc..',
        'c....',
    ], pal(SNOW, gas), ox=10, oy=1)
    c.outline()


@icon('nitrogen')
def nitrogen(c):
    """Liquid nitrogen in its dewar: a wide silver flask with two handles, cold vapour spilling from the neck."""
    c.ball(7.5, 10, 5.6, 4.6, STEEL)
    c.rect(6, 4, 9, 6, STEEL[2]); c.vline(6, 4, 6, STEEL[4]); c.vline(9, 4, 6, STEEL[1])
    c.hline(5, 10, 4, IRON[2]); c.hline(5, 7, 4, IRON[4])
    c.hline(3, 12, 10, BLUE[2]); c.hline(3, 5, 10, BLUE[4]); c.hline(11, 12, 10, BLUE[1])
    c.dots([(1, 8), (1, 9), (14, 8), (14, 9)], IRON[1])
    c.grid([
        '..44.4..',
        '.444444.',
        '4434434.',
        '.3..3..3',
    ], pal(SNOW), ox=4, oy=0)
    c.hline(4, 11, 15, IRON[0])
    c.outline()


@icon('rare_gases')
def rare_gases(c):
    """Three discharge tubes alight, each rare gas with its own colour: neon red, argon violet, xenon blue-white."""
    for x0, cols in ((1, ('#D03A1C', '#FF7A3A', '#FFE0B0')), (6, ('#6A38C8', '#A878F8', '#EADCFF')), (11, ('#2A8AD0', '#7AD0F8', '#F0FCFF'))):
        c.rect(x0, 2, x0 + 3, 13, GLASS[3])
        c.vline(x0, 2, 13, GLASS[4]); c.vline(x0 + 3, 2, 13, GLASS[2])
        c.vline(x0 + 1, 3, 12, cols[2]); c.vline(x0 + 2, 3, 12, cols[1])
        c.rect(x0 + 1, 6, x0 + 2, 9, cols[2]); c.vline(x0, 6, 9, cols[1]); c.vline(x0 + 3, 6, 9, cols[0])
        c.rect(x0, 1, x0 + 3, 1, IRON[3]); c.rect(x0, 14, x0 + 3, 14, IRON[1]); c.set(x0 + 3, 1, IRON[1])
    c.outline()


@icon('bleach')
def bleach(c):
    """A white plastic jug with a moulded handle and a blue cap, a blue label round its middle."""
    jug = ramp('#E6E6E0')
    c.grid([
        '...CDC..........',
        '...CCB..........',
        '...343..........',
        '..3443321.......',
        '.344433.321.....',
        '.34443...321....',
        '.34443.1..21....',
        '.344433321210...',
        '.CDDDCCCCCCB0...',
        '.CDD4CC4CCCB0...',
        '.CDDDCCCCCCB0...',
        '.3444333332210..',
        '.3444333332210..',
        '.2333222221100..',
    ], pal(SNOW, IRON, BLUE), ox=1, oy=1)
    c.outline()


@icon('clean_water_supply')
def clean_water_supply(c):
    """Piped water: a brass tap on its pipe, a clear drop falling from the spout."""
    c.grid([
        '.....bccccb.....',
        '........c.......',
        '.......bcb......',
        '11cddddddddc....',
        '21deeddddcccb...',
        '21cbbbbbcdccb...',
        '11.......dcb....',
        '.........dcb....',
        '........bcccb...',
        '................',
        '..........y.....',
        '.........zyx....',
        '.........yxw....',
        '..........w.....',
    ], pal(IRON, BRASS, WHITE, WATER), oy=1)
    c.outline()


@icon('epoxy_resin')
def epoxy_resin(c):
    """Two-part epoxy in a double syringe: amber resin in one barrel, blue hardener in the other, one plunger, one nozzle."""
    resin = ramp('#D89A3A')
    hard = ramp('#5A8AD8')
    c.hline(2, 12, 0, DARK[3]); c.hline(2, 12, 1, DARK[1])                     # the shared plunger
    c.vline(4, 2, 3, DARK[2]); c.vline(10, 2, 3, DARK[1])
    c.hline(1, 13, 4, WHITE[3]); c.hline(8, 13, 4, WHITE[1])                   # finger flange
    for x0, L in ((2, resin), (8, hard)):
        c.rect(x0, 5, x0 + 4, 11, L[2])
        c.vline(x0, 5, 11, GLASS[4]); c.vline(x0 + 1, 5, 11, L[3]); c.vline(x0 + 4, 5, 11, L[0]); c.vline(x0 + 3, 5, 11, L[1])
        c.hline(x0 + 1, x0 + 3, 5, L[4])
    c.rect(4, 12, 10, 12, WHITE[2]); c.rect(6, 13, 8, 13, WHITE[2]); c.rect(7, 14, 7, 15, WHITE[1])
    c.set(4, 12, WHITE[4]); c.set(6, 13, WHITE[4])
    c.outline()


@icon('etchant')
def etchant(c):
    """An etching tray of brown ferric chloride with a copper-clad board lying in it."""
    tray = ramp('#D8DCE0')
    bath = ramp('#B4641E')
    c.grid([
        '..eeeeeeeeeeee..',
        '.edCCCCCCCCCCdc.',
        '.eCDDCCCCCCCBdc.',
        '.dCD4444444CBcc.',
        'edCC4x4xx44CBBcb',
        'edCC44x4x44BBBcb',
        'dCCC4xx4444BBBcb',
        'dCCCC111111BBAca',
        'dCCCCCBBBBBBAAca',
        'dccccccccccccbba',
        '.bbbbbbbbbbbbba.',
    ], pal(PCB, tray, bath, COPPER), oy=3)
    c.outline()


@icon('fluoropolymer')
def fluoropolymer(c):
    """A roll of white PTFE tape on its blue spool, a tail pulled free."""
    c.ball(7, 7.5, 6.4, 6.4, SNOW)
    c.ring(7, 7.5, 3.6, 1.6, BLUE[2])
    for x, y in ((4, 5), (5, 5), (4, 6), (5, 4), (6, 4)):
        c.set(x, y, BLUE[4])
    for x, y in ((9, 10), (10, 9), (10, 8), (8, 10)):
        c.set(x, y, BLUE[0])
    c.ellipse(7, 7.5, 1.6, 1.6, None)
    c.ring(7, 7.5, 5.0, 4.4, SNOW[1])                           # the turns of tape
    c.grid(['4432', '.4432', '..443', '...43'], pal(SNOW), ox=10, oy=11)
    c.outline()


@icon('insecticide')
def insecticide(c):
    """A hand sprayer: pump tube, a tin reservoir slung under the nozzle, a puff of mist, and a dead fly."""
    c.grid([
        'A...............',
        'A.ccccccccccd.4.',
        'ABdeeddddddccb.4',
        'A.bbbbbbbbbbbb4.',
        '........CDDCB...',
        '.......CDEDCCB..',
        '.......CDDDCCB..',
        '.......CDDCCBB..',
        '........BBBBA...',
        '..0.0...........',
        '.00000..........',
        '..0.0...........',
    ], pal(BLACK, YELLOW, RED, **{'4': SNOW[4]}), oy=2)
    c.set(1, 12, GLASS[3]); c.set(5, 12, GLASS[3])
    c.outline()


@icon('isocyanate')
def isocyanate(c):
    """A sealed maroon steel pail with a wire bail, a warning diamond on its side."""
    pail = ramp('#8A2E3A')
    solid(c, spans((4, 5, 1, 14), (6, 10, 2, 13), (11, 14, 3, 12)), pail)
    c.hline(1, 14, 4, pail[4]); c.hline(1, 14, 5, pail[0])
    c.dots([(1, 3), (1, 2), (2, 1), (3, 0), (12, 0), (13, 1), (14, 2), (14, 3)], IRON[2]); c.hline(4, 11, 0, IRON[3])
    c.grid([
        '...Y...',
        '..Y0Y..',
        '.YY0YY.',
        'YYY0YYY',
        '.YYYYY.',
        '..Y0Y..',
        '...Y...',
    ], {'Y': YELLOW[3], '0': BLACK[0]}, ox=4, oy=7)
    c.hline(3, 12, 14, pail[0])
    c.outline()


@icon('mercury_vapor_lamp')
def mercury_vapor_lamp(c):
    """A mercury-vapour lamp: an egg-shaped bulb with the small arc tube burning blue-green inside, on a screw cap."""
    glow = ['#3E8EA0', '#6CC4C8', '#A8ECE4', '#D8FCF4', '#FFFFFF']
    c.ball(7.5, 6, 4.6, 5.6, glow)
    c.rect(6, 10, 9, 11, glow[1]); c.vline(6, 10, 11, glow[2])
    c.rect(7, 3, 8, 8, '#FFFFFF'); c.vline(6, 4, 7, '#C8FFF0'); c.vline(9, 4, 7, '#8CE8E0')
    c.set(7, 2, IRON[1]); c.set(8, 9, IRON[1]); c.set(7, 9, IRON[2])
    solid(c, spans((12, 14, 5, 10)), BRASS)
    c.hline(5, 10, 13, BRASS[0])
    c.rect(7, 15, 8, 15, DARK[1])
    c.outline()


@icon('polyol')
def polyol(c):
    """A caged tote: a white plastic tank of syrupy polyol inside a steel grid, sitting on a pallet."""
    syrup = ramp('#D8B878')
    c.rect(1, 3, 14, 11, SNOW[3])
    c.rect(2, 6, 13, 11, syrup[2]); c.hline(2, 13, 6, syrup[4]); c.rect(10, 7, 13, 11, syrup[1])
    for x in (1, 5, 10, 14):
        c.vline(x, 3, 11, IRON[3 if x < 6 else 1])
    for y in (3, 7, 11):
        c.hline(1, 14, y, IRON[4 if y == 3 else 2 if y == 7 else 0])
    c.rect(6, 1, 9, 2, BLACK[2]); c.hline(6, 9, 1, BLACK[4])                     # the filler cap
    c.rect(7, 11, 8, 11, RED[2])                                                  # the drain valve
    c.rect(1, 12, 14, 12, WOOD[3]); c.rect(1, 14, 14, 14, WOOD[1])
    for x in (1, 2, 7, 8, 13, 14):
        c.set(x, 13, WOOD[2])
    c.outline()


@icon('silicone')
def silicone(c):
    """A sealant cartridge with its tapered nozzle, a bead of white silicone squeezed from the tip."""
    tube = ramp('#D4D8DC')
    for y in range(16):
        for x in range(16):
            a, b = x - y, x + y
            if -9 <= a <= 3 and 12 <= b <= 18:
                R = BLUE if -5 <= a <= 0 else tube
                c.set(x, y, DARK[1] if a <= -8 else R[4 if b == 12 else 3 if b <= 14 else 2 if b <= 16 else 1 if b == 17 else 0])
            elif 4 <= a <= 6 and 13 <= b <= 17:
                c.set(x, y, RED[3 if b <= 14 else 2 if b <= 16 else 1])
            elif 7 <= a <= 9 and 14 <= b <= 16:
                c.set(x, y, RED[3 if b == 14 else 2 if b == 15 else 1])
    c.dots([(13, 3), (14, 2), (14, 1), (13, 0)], SNOW[4]); c.set(13, 1, SNOW[2])
    c.outline()


@icon('sulfa_drugs')
def sulfa_drugs(c):
    """A brown pill bottle with a white screw cap and a chemist's label, two tablets shaken out beside it."""
    solid(c, spans((4, 4, 3, 8), (5, 14, 2, 9)), AMBER)
    c.rect(3, 1, 8, 3, SNOW[3]); c.hline(3, 8, 1, SNOW[4]); c.vline(8, 1, 3, SNOW[1])
    c.dots([(4, 2), (6, 2), (4, 3), (6, 3)], SNOW[1])
    c.rect(3, 7, 8, 12, PAPER[3]); c.vline(8, 7, 12, PAPER[1])
    c.hline(4, 7, 8, BLUE[2]); c.hline(4, 6, 10, IRON[1]); c.hline(4, 7, 11, IRON[1])
    k = pal(SNOW)
    c.grid(['.34.', '3443', '2112', '.22.'], k, ox=11, oy=7)
    c.grid(['.344.', '34443', '21112', '.222.'], k, ox=10, oy=11)
    c.outline()


@icon('thermoplastic')
def thermoplastic(c):
    """Moulding granules: a heap of little plastic pellets in mixed colours."""
    c.grid([
        '.......ed.......',
        '......DCed......',
        '.....edEDyx.....',
        '....yxedDCed....',
        '...edDCyxedyx...',
        '..DCedyxDCedDC..',
        '.edyxDCedyxDCed.',
        'yxDCedyxedDCyxDC',
        '.cbwvcbBAcbwvBA.',
    ], pal(SNOW, ramp('#3A8AE0'), ramp('#E84A3A'), ramp('#F0C02C')), oy=5)
    c.outline()


@icon('trichlorosilane')
def trichlorosilane(c):
    """A polished stainless supply canister: two valves under a guard ring, and a four-colour hazard diamond."""
    solid(c, spans((6, 6, 3, 12), (7, 14, 2, 13)), STEEL)
    c.hline(2, 13, 7, STEEL[4]); c.hline(2, 13, 14, STEEL[0]); c.hline(2, 13, 13, STEEL[1])
    c.hline(2, 13, 2, IRON[2]); c.hline(2, 7, 2, IRON[4]); c.vline(2, 3, 5, IRON[3]); c.vline(13, 3, 5, IRON[1])   # the guard ring
    c.rect(5, 4, 6, 5, BLUE[2]); c.hline(4, 7, 3, BLUE[3])
    c.rect(9, 4, 10, 5, RED[2]); c.hline(8, 11, 3, RED[3])
    c.grid([
        '..RR..',
        '.BRRY.',
        'BBWWYY',
        '.BWWY.',
        '..WW..',
    ], {'R': RED[2], 'B': BLUE[2], 'Y': YELLOW[3], 'W': SNOW[4]}, ox=5, oy=8)
    c.outline()


@icon('polyurethane')
def polyurethane(c):
    """A cut block of yellow polyurethane foam, full of bubbles."""
    foam = ramp('#E6CC62')
    c.iso_box(1, 6, 11, 9, 3, foam)
    c.dots([(3, 8), (6, 9), (9, 8), (4, 11), (8, 12), (2, 13), (6, 13), (10, 11), (5, 4), (9, 4), (7, 5), (12, 4)], foam[1])
    c.dots([(3, 9), (6, 10), (9, 9), (4, 12), (8, 13), (10, 12)], foam[4])
    c.dots([(13, 7), (13, 10), (12, 12)], foam[0])
    c.hline(1, 11, 14, foam[1])
    c.outline()


@icon('process_gases')
def process_gases(c):
    """A fab's gas cabinet: a vented steel cupboard with a window on the cylinders inside and an exhaust duct on top."""
    cab = ramp('#D8C878')
    c.box(1, 3, 14, 14, cab)
    c.rect(3, 5, 9, 12, BLACK[1])
    solid(c, spans((7, 12, 4, 5)), RED); solid(c, spans((7, 12, 7, 8)), GREEN)
    c.rect(4, 6, 5, 6, BRASS[3]); c.rect(7, 6, 8, 6, BRASS[3]); c.hline(4, 8, 5, IRON[3])
    c.vline(6, 5, 12, BLACK[1])
    c.rect(11, 5, 12, 6, YELLOW[3]); c.set(12, 6, BLACK[0]); c.set(11, 5, BLACK[0])          # hazard plate
    c.vline(11, 8, 10, cab[0])                                                           # the handle
    c.hline(11, 13, 12, cab[1]); c.hline(11, 13, 13, cab[0])                             # louvres
    c.rect(9, 0, 12, 2, IRON[2]); c.vline(9, 0, 2, IRON[4]); c.vline(12, 0, 2, IRON[0])     # the exhaust duct
    c.outline()


@icon('carbide_tooling')
def carbide_tooling(c):
    """A carbide end mill, its fluted cutting end gold with coating, and a three-cornered insert beside it."""
    for y in range(16):
        for x in range(16):
            a, b = x - y, x + y
            if 11 <= b <= 15 and -9 <= a <= 11:
                if a >= 2:
                    c.set(x, y, STEEL[4 if b == 11 else 3 if b == 12 else 2 if b <= 14 else 1])
                elif (2 * a + b) % 8 < 2:
                    c.set(x, y, GOLD[0])
                else:
                    c.set(x, y, GOLD[4 if b <= 12 else 3 if b == 13 else 2 if b == 14 else 1])
    c.grid([
        '..34..',
        '..33..',
        '.3322.',
        '.3012.',
        '332221',
        '222111',
    ], pal(GOLD), ox=9, oy=9)
    c.outline()


@icon('penicillin')
def penicillin(c):
    """A culture plate: the blue-green mould that kills the pale colonies around it."""
    agar = ramp('#E0CC8A')
    mould = ramp('#3F9A8A')
    c.ball(7.5, 7.5, 7, 7, GLASS)
    c.ellipse(7.5, 7.5, 5.8, 5.8, agar[2])
    for x, y in ((3, 6), (4, 9), (3, 8)):
        c.set(x, y, agar[3])
    c.ball(6.5, 7, 3, 2.8, mould)
    c.dots([(4, 6), (5, 4), (8, 4), (9, 6), (9, 9), (6, 10), (4, 9)], SNOW[3])    # the white fringe of the mould
    c.dots([(11, 10), (12, 8), (10, 12), (7, 12), (11, 4)], SNOW[4]); c.dots([(12, 9), (11, 11), (8, 12)], agar[4])
    c.outline()


@icon('ultrapure_water')
def ultrapure_water(c):
    """A laboratory wash bottle of ultrapure water: soft plastic, blue cap, a bent delivery tube."""
    soft = ramp('#E0ECF0')
    sp = spans((6, 6, 4, 9), (7, 14, 3, 10))
    glass(c, sp, soft)
    liquid(c, sp, 9, WATER)
    c.rect(5, 4, 8, 5, BLUE[2]); c.hline(5, 8, 4, BLUE[4]); c.vline(8, 4, 5, BLUE[1])
    c.vline(6, 1, 3, soft[3]); c.hline(7, 8, 0, soft[3]); c.dots([(9, 1), (10, 1), (11, 2), (12, 2), (13, 3)], soft[3])
    c.set(6, 0, soft[4])
    c.set(14, 5, WATER[3]); c.set(14, 6, WATER[2])
    c.outline()


@icon('recombinant_medicines')
def recombinant_medicines(c):
    """A two-colour capsule in front of the twisted ladder of DNA it was engineered from."""
    c.grid([
        '.B....R.........',
        '.BwwwwR.........',
        '..B..R..........',
        '...BR...........',
        '...RB...........',
        '..R..B..........',
        '.RwwwwB.........',
        '.R....B.........',
        '.RwwwwB.........',
        '..R..B..........',
        '...RB...........',
        '...BR...........',
        '..B..R..........',
        '.BwwwwR.........',
    ], {'B': '#4E9AE8', 'R': '#E8546A', 'w': SNOW[2]}, oy=1)
    cap = ramp('#8A4FC8')
    c.grid([
        '..dddd3333..',
        '.deddc34443.',
        'deddcc344432',
        'ddccbb333322',
        '.cbbba22221.',
        '..baaa1111..',
    ], pal(SNOW, cap), ox=4, oy=7)
    c.outline()


@icon('dopant_chemicals')
def dopant_chemicals(c):
    """Sealed glass ampoules of dopant source, drawn out to a point and snapped at the coloured ring."""
    def ampoule(x, top, colour):
        L = ramp(colour)
        c.set(x + 1, top, GLASS[4]); c.set(x + 2, top + 1, GLASS[3]); c.set(x + 1, top + 1, GLASS[4])
        c.rect(x + 1, top + 2, x + 2, top + 3, GLASS[3]); c.vline(x + 1, top + 2, top + 3, GLASS[4])
        c.hline(x + 1, x + 2, top + 4, L[0])                     # the score ring
        c.rect(x, top + 5, x + 3, 14, GLASS[3]); c.vline(x, top + 5, 14, GLASS[4]); c.vline(x + 3, top + 5, 14, GLASS[2])
        c.rect(x, top + 7, x + 3, 14, L[2]); c.vline(x, top + 7, 14, L[4]); c.vline(x + 3, top + 7, 14, L[0]); c.vline(x + 2, top + 8, 14, L[1])
        c.hline(x, x + 3, top + 7, L[4])
    ampoule(2, 1, '#9A4FD0')
    ampoule(9, 3, '#E0902C')
    c.outline()


@icon('fibre_optic_link')
def fibre_optic_link(c):
    """A coiled yellow optical fibre lead with a blue plug on its end, light shining from the ferrule."""
    for y in range(16):
        for x in range(16):
            dx, dy = x - 6.5, y - 10
            outer = (dx / 6.6) ** 2 + (dy / 4.6) ** 2
            inner = (dx / 4.2) ** 2 + (dy / 2.4) ** 2
            if .68 < outer <= 1 or .45 < inner <= 1:
                c.set(x, y, YELLOW[4 if dx + dy < -4 else 3 if dx + dy < 1 else 2 if dx + dy < 5 else 1])
    c.dots([(12, 7), (12, 6)], YELLOW[2])
    c.rect(11, 2, 13, 5, BLUE[2]); c.vline(11, 2, 5, BLUE[4]); c.vline(13, 2, 5, BLUE[1])
    c.set(12, 1, SNOW[4])
    c.dots([(10, 0), (14, 0)], '#9AE8FF'); c.set(12, 0, '#FFFFFF')
    c.outline()


# END
