"""Hand-drawn icons for materials: metals, ores and minerals, rods and wire, cloth and fibres, bricks and
ceramics, plates, food, hides, papers and books, early tools. One drawing per id; every one is drawn as
the thing its name says, and metals are told apart by the form they are traded in, not by tint alone."""
from pixel import (BLACK, BLUE, BRASS, BRICK, CLAY, CLOTH, COPPER, DARK, DARKWOOD, FIRE, GLASS, GOLD, GREEN,
                   IRON, LEATHER, PAPER, RED, SILICON, STEEL, STONE, WHITE, WOOD, icon, mix, ramp)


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


def band(c, x0, y0, x1, y1, cols, off=(0, 1)):
    """A thick line: one line per colour, each shifted by off."""
    for i, col in enumerate(cols):
        c.line(x0 + i * off[0], y0 + i * off[1], x1 + i * off[0], y1 + i * off[1], col)


FLINT = ramp('#5E6670'); BONE = ramp('#E6DCC0'); MEAT = ramp('#B8473E'); FUR = ramp('#8A6240')
LINEN = ramp('#D9CDA8'); TIN = ramp('#D0D4D2'); LEAD = ramp('#6C7482'); ZINC = ramp('#B4C2CC')
ALU = ramp('#C8CED6'); BRONZE = ramp('#B8863A'); WIRON = ramp('#6A6E78')


# ---------------------------------------------------------------- ores and minerals

@icon('fireclay')
def fireclay(c):
    """A kneaded lump of pale clay with a thumb print pressed in it."""
    A = ramp((222, 212, 192))
    G(c, ['', '', '', '',
          '.....3344.......',
          '...334444332....',
          '..33444333322...',
          '.3344332233221..',
          '.3343211123221..',
          '.3333211223221..',
          '.3332222232211..',
          '.2333333322211..',
          '.2223332222110..',
          '..22222221110...',
          '...211111100....'], A)
    c.outline()


@icon('native_copper')
def native_copper(c):
    """A branching mass of native copper, green where it has weathered."""
    A = ramp((210, 110, 60)); P = ramp('#5FA88A')
    G(c, ['',
          '.......4........',
          '..4...433...4...',
          '.433..332..433..',
          '..332.3322.332..',
          '..b3223322332...',
          '...3333332321...',
          '.4.23333b2221...',
          '.332223322211.3.',
          '..3322c3222133..',
          '...222332b1221..',
          '..33.122221.....',
          '.332..12210.....',
          '..2....110......'], A, P)
    c.outline()


@icon('zinc_ore')
def zinc_ore(c):
    """Sphalerite: a tan rock set with resinous honey-brown crystals."""
    A = ramp((150, 120, 80)); B = ramp('#8A4A1A')
    G(c, ['', '',
          '....######......',
          '...##ee######...',
          '..##edcb#####...',
          '.###dcba##ee##..',
          '.###cba##edcb#..',
          '.####a###dcba##.',
          '.##ee####cba###.',
          '.#edcb####a####.',
          '.#dcba#######...',
          '..cba#######....',
          '...a#####.......'], A, B)
    c.outline()


@icon('lodestone')
def lodestone(c):
    """A black magnetic stone with iron filings standing on end at its pole."""
    A = ramp((62, 62, 72)); F = ramp('#9AA0AC')
    G(c, ['', '', '',
          '....#####....b..',
          '..###33###.b.c..',
          '.###33#####bc.c.',
          '.##33##44##cbc..',
          '.#######4###ccd.',
          '.###1#######bc..',
          '.##11######cb.c.',
          '..#1#######b.c..',
          '...#######...b..',
          '.....####.......'], A, F)
    c.outline()


@icon('amber')
def amber(c):
    """A translucent drop of amber with an insect caught in it."""
    A = ramp((230, 150, 40))
    G(c, ['',
          '.......3........',
          '......343.......',
          '......3432......',
          '.....344322.....',
          '....34443222....',
          '...3444332221...',
          '...344332K221...',
          '..3443322KK211..',
          '..34332222K211..',
          '..3332222332110.',
          '..2322223443110.',
          '...22222344110..',
          '....2111111100..',
          '......10000.....'], A, K=(70, 36, 10))
    c.outline()


@icon('cinnabar')
def cinnabar(c):
    """Blood-red cinnabar crystals on a pale matrix."""
    A = ramp((200, 40, 40)); M = ramp('#B8B0A4')
    G(c, ['', '',
          '......4.........',
          '.....433...4....',
          '....43322.432...',
          '....33221.3321..',
          '..m.32211432210.',
          '.mnm32214332210.',
          '.mmlm2113322110.',
          '.mlllmm132211l..',
          '.llllmlll211ll..',
          '..kllllmllllk...',
          '...kkllllkkk....'], A, None, M)
    c.outline()


@icon('graphite')
def graphite(c):
    """Flaky grey graphite: thin plates stacked like slate, with a greasy shine."""
    A = ramp((70, 70, 78))
    G(c, ['', '', '',
          '....44433.......',
          '...4333332222...',
          '..332222444432..',
          '.3222244333322..',
          '.22113333222211.',
          '.2113222221111..',
          '..11222244332...',
          '..01111333221...',
          '...00011122110..',
          '.....0000111....'], A)
    c.outline()


@icon('manganese_ore')
def manganese_ore(c):
    """Pyrolusite: black, grape-like bumps."""
    A = ramp('#3A3040')
    c.ball(10, 9.5, 4, 3.8, A)
    c.ball(4.8, 10.2, 3.6, 3.2, A)
    c.ball(6.5, 5.5, 3.3, 3.1, A)
    c.ball(11.5, 4.5, 2.2, 2.1, A)
    for x, y in ((5, 4), (3, 9), (8, 7), (11, 3)):
        c.set(x, y, (200, 190, 205))
    c.outline()


@icon('platinum')
def platinum(c):
    """Platinum nuggets: heavy, rounded, white grains."""
    A = ramp((196, 198, 208))
    G(c, ['', '', '',
          '....4443........',
          '..444333322.....',
          '.4443333222.....',
          '.4333312221.....',
          '.333332221.443..',
          '..3322211.43321.',
          '...22111..33221.',
          '.443......22110.',
          '.3321......110..',
          '..210...........'], A)
    c.outline()


@icon('bitumen')
def bitumen(c):
    """A sagging mound of glossy black bitumen."""
    A = ramp((44, 38, 36)); W = (170, 160, 150)
    G(c, ['', '', '',
          '....######......',
          '...#WWW####.....',
          '..#WW#######....',
          '..#W#########...',
          '..###########...',
          '.#####WW######..',
          '.####W########..',
          '.##############.',
          '.##############.',
          '..###.######.#..',
          '......####......'], A, W=W)
    c.outline()


@icon('chromite')
def chromite(c):
    """Black chromite grains in green serpentine."""
    A = ramp('#5E7A5A'); K = ramp((44, 44, 50))
    G(c, ['', '',
          '....######......',
          '...##kk#####....',
          '..##kolk##kk##..',
          '.###kllk#kolk#..',
          '.####kk##kllk##.',
          '.##kk#####kk###.',
          '.#kolk####kk###.',
          '.#kllk###kolk#..',
          '..#kk####kllk#..',
          '..########kk#...',
          '....#######.....'], A, None, K)
    c.outline()


@icon('nickel_ore')
def nickel_ore(c):
    """Dark rock veined with bronze-yellow pentlandite, stained apple green."""
    A = ramp('#5A5648'); B = ramp((196, 176, 96)); Gn = (126, 190, 110)
    G(c, ['', '',
          '.....#####......',
          '...####c####....',
          '..###cdc#####...',
          '..##edc###cc##..',
          '.##dc####cdc##..',
          '.#cc###Gcde####.',
          '.###GG#ccc###c#.',
          '.##GG#cc####dc#.',
          '..####c###cdc#..',
          '...#########....',
          '.....#####......'], A, B, G=Gn)
    c.outline()


@icon('phosphate_rock')
def phosphate_rock(c):
    """Bedded cream phosphate rock: a blocky piece with dark seams and pale nodules."""
    A = ramp((200, 190, 160))
    G(c, ['', '',
          '....#######.....',
          '..###44#####....',
          '.####44###44##..',
          '.11111###11111..',
          '.###1111111###..',
          '.#44########44#.',
          '.#44###44#####..',
          '..1111111##111..',
          '..####11111###..',
          '...###44####....',
          '....######......'], A)
    c.outline()


@icon('arsenic_ore')
def arsenic_ore(c):
    """Arsenopyrite: silver-white wedge crystals with a stain of yellow orpiment."""
    A = ramp((180, 180, 175)); Y = ramp('#E0B020')
    G(c, ['',
          '.......44.......',
          '..4...4432......',
          '.443..4332..43..',
          '.4332.3332.4432.',
          '.3332.3322.3332.',
          '..3322332243321.',
          '..c322322133221.',
          '.dcc32221322210.',
          '.dccb221122211..',
          '..cbb1111111b...',
          '...bba1100aa....'], A, Y)
    c.outline()


@icon('rare_earth_ore')
def rare_earth_ore(c):
    """Monazite: a sandy brown lump with red-brown crystals and pink and green grains."""
    A = ramp((190, 150, 110)); B = ramp('#9A4A2A')
    G(c, ['', '',
          '......####......',
          '....###ee###....',
          '...##edd######..',
          '..###dc##PP###..',
          '.#####c##PP##c#.',
          '.#GG####d###dc#.',
          '.#GG###ded##c##.',
          '.#####cdc#####..',
          '..####cc##PP##..',
          '...#######PP#...',
          '.....######.....'], A, B, P=(226, 150, 170), G=(140, 196, 130))
    c.outline()


@icon('lithium_ore')
def lithium_ore(c):
    """Spodumene: long lilac blades, striated along their length."""
    A = ramp((214, 176, 210))
    G(c, ['',
          '..........44....',
          '.........4332...',
          '........43321...',
          '.......43321.4..',
          '......43321.432.',
          '.....43321.4321.',
          '....43321.43321.',
          '...43321.43321..',
          '..43321.43321...',
          '..3321.43321....',
          '..221.43321.....',
          '.....43321......',
          '.....3321.......',
          '.....221........'], A)
    c.outline()


@icon('flint_flakes')
def flint_flakes(c):
    """Three sharp flakes of dark flint, each with a ridge down it."""
    G(c, ['',
          '......4.........',
          '.....442........',
          '.....4421...4...',
          '....44321..442..',
          '....44321..4421.',
          '...443321.44321.',
          '...443210.44321.',
          '..4433210443210.',
          '..443321.443210.',
          '..43321..43210..',
          '...221....210...',
          '.....44443......',
          '...4433332210...',
          '.....222110.....'], FLINT)
    c.outline()


@icon('charcoal')
def charcoal(c):
    """A stick of charcoal, cracked across into blocks."""
    A = ramp('#3A383C')
    G(c, ['', '',
          '.........####...',
          '.......##3#0##..',
          '.....##33#0###..',
          '...##33#0##0##..',
          '..#33##0###0#...',
          '.#3##0###00##...',
          '.###0###0###....',
          '.##0###0##......',
          '..####0#........',
          '...###..........'], A, oy=1)
    c.outline()


@icon('slag')
def slag(c):
    """Glassy furnace slag, full of gas holes."""
    A = ramp('#565048'); B = ramp('#5E8478')
    G(c, ['', '', '',
          '....######......',
          '..###00###dd#...',
          '.####00##dc###..',
          '.#dd#####c#00#..',
          '.#dc###0###00##.',
          '.##c##000#####..',
          '..####00##dc#...',
          '..#00#####c##...',
          '...0#######.....'], A, B)
    c.outline()


@icon('pitch')
def pitch(c):
    """A wooden bucket of black pitch with a stirring stick."""
    A = ramp((40, 34, 34))
    band(c, 9, 1, 11, 1, [WOOD[3]]); band(c, 10, 1, 8, 6, [WOOD[3], WOOD[1]], (1, 0))
    c.rect(3, 6, 12, 13, WOOD[2])
    c.vline(3, 6, 13, WOOD[4]); c.vline(4, 6, 13, WOOD[3]); c.vline(11, 6, 13, WOOD[1]); c.vline(12, 6, 13, WOOD[0])
    c.vline(6, 7, 13, WOOD[1]); c.vline(9, 7, 13, WOOD[1])
    c.hline(3, 12, 8, IRON[2]); c.hline(3, 12, 12, IRON[2]); c.set(3, 8, IRON[4]); c.set(3, 12, IRON[4])
    c.rect(3, 5, 12, 6, A[2]); c.hline(4, 11, 4, A[2]); c.hline(4, 7, 5, (150, 140, 135))
    c.rect(11, 7, 12, 9, A[2]); c.set(12, 10, A[2])
    c.outline()


@icon('dung')
def dung(c):
    """Dried dung cakes stacked for the fire, flecked with straw."""
    A = ramp('#6E5434'); S = (206, 180, 100)
    for cy, x0, x1 in ((11, 2, 13), (8, 3, 12), (5, 4, 11)):
        c.rect(x0, cy - 1, x1, cy + 1, A[2])
        c.hline(x0 + 1, x1 - 1, cy - 2, A[3]); c.hline(x0 + 1, x1 - 3, cy - 2, A[4])
        c.hline(x0, x1, cy + 1, A[0]); c.vline(x1, cy - 1, cy + 1, A[1])
    c.hline(5, 6, 5, S); c.hline(8, 9, 8, S); c.hline(4, 5, 11, S); c.hline(10, 11, 10, S)
    c.outline()


@icon('animal_fat')
def animal_fat(c):
    """A lump of white suet with a streak of flesh."""
    A = ramp('#EFE4BC'); P = ramp('#D98E84')
    G(c, ['', '', '',
          '.....###..##....',
          '...###########..',
          '..####3#####3##.',
          '.####cc########.',
          '.###cdc###1####.',
          '.##cc####11###..',
          '.#######cc####..',
          '..####1#cdc##...',
          '...##########...',
          '.....####.##....'], A, P)
    c.outline()


@icon('hide_glue')
def hide_glue(c):
    """A glue pot of amber hide glue, with the brush standing in it."""
    A = ramp('#B8742A'); P = ramp('#5A5450')
    band(c, 10, 1, 7, 6, [WOOD[4], WOOD[2]], (1, 0))
    c.ball(7.5, 10, 5.4, 4.2, P)
    c.rect(3, 6, 12, 7, P[2]); c.hline(3, 12, 6, P[4])
    c.rect(4, 6, 11, 7, A[2]); c.hline(4, 8, 6, A[4]); c.hline(9, 11, 7, A[1])
    c.rect(6, 5, 8, 6, WOOD[0])
    c.vline(11, 8, 10, A[3]); c.set(11, 11, A[2])
    c.outline()


def torus(c, cx, cy, rx, ry, hole, R):
    """A ring of round section (a coil, a hank) lit from the top left; hole is the inner radius as a fraction."""
    for y in range(16):
        for x in range(16):
            nx, ny = (x - cx) / rx, (y - cy) / ry
            d = (nx * nx + ny * ny) ** .5
            if hole < d <= 1:
                t = (d - hole) / (1 - hole)
                light = (-.6 * nx - .8 * ny) / d * (1 if t > .5 else -1)
                c.set(x, y, R[4 if light > .6 and t > .5 else 3 if light > .25 else 1 if light < -.6 else 2])


# ---------------------------------------------------------------- early tools and things from the hunt

@icon('hand_axe')
def hand_axe(c):
    """A teardrop biface, flaked on both sides."""
    A = ramp('#8A7F72')
    G(c, ['',
          '.......4........',
          '......432.......',
          '......4321......',
          '.....43322......',
          '.....433221.....',
          '....4334221.....',
          '....4343321.....',
          '...443322321....',
          '...433232221....',
          '...4332322110...',
          '...3323222110...',
          '...332222211....',
          '....3222111.....',
          '.....21110......'], A)
    c.outline()


@icon('clay_tablet')
def clay_tablet(c):
    """A clay tablet pressed with rows of wedge marks."""
    T = ramp('#C9A476')
    c.rect(3, 1, 12, 14, T[2]); c.rect(2, 2, 13, 13, T[2])
    c.hline(3, 12, 1, T[4]); c.vline(2, 2, 13, T[3]); c.hline(3, 12, 14, T[0]); c.vline(13, 2, 13, T[1])
    for y, xs in ((3, (4, 5, 7, 9, 10)), (5, (4, 6, 7, 9, 11)), (7, (5, 6, 8, 10, 11)), (9, (4, 5, 7, 8, 10)), (11, (4, 6, 8, 9))):
        for x in xs:
            c.set(x, y, T[0]); c.set(x, y + 1, T[3])
    c.outline()


@icon('fire_drill')
def fire_drill(c):
    """A bow drill: the spindle standing on its hearth board under a hand stone, the bow and its cord across it, an ember at the foot."""
    c.rect(1, 12, 14, 13, WOOD[2]); c.hline(1, 14, 12, WOOD[4]); c.hline(1, 14, 13, WOOD[1])
    c.hline(3, 12, 5, DARKWOOD[3]); c.hline(3, 12, 6, DARKWOOD[1])
    c.rect(1, 6, 2, 7, DARKWOOD[2]); c.rect(13, 6, 14, 7, DARKWOOD[1]); c.set(1, 8, DARKWOOD[2]); c.set(14, 8, DARKWOOD[1])
    c.hline(2, 13, 9, LINEN[4])
    c.rect(7, 3, 8, 11, WOOD[2]); c.vline(7, 3, 11, WOOD[4])
    c.hline(6, 9, 9, LINEN[4]); c.hline(6, 9, 8, LINEN[2])
    c.rect(6, 1, 9, 2, STONE[2]); c.hline(6, 9, 1, STONE[4])
    c.rect(5, 11, 10, 11, FIRE[2]); c.rect(7, 11, 8, 11, FIRE[4])
    c.outline()


@icon('hoe')
def hoe(c):
    """A wooden hoe with a stone blade lashed across its head."""
    band(c, 2, 14, 10, 3, [WOOD[3], WOOD[1]], (1, 0))
    G(c, ['',
          '.........ee33...',
          '.........ee333..',
          '..........e3332.',
          '...........3322.',
          '...........3321.',
          '...........3221.',
          '...........2210.',
          '............10..'], STONE, LINEN)
    c.outline()


@icon('quern')
def quern(c):
    """A saddle quern: a dished slab with the dark rubbing stone on it and meal under the stone."""
    S = ramp('#A39C90'); R = ramp('#6A625A')
    G(c, ['', '', '',
          '....cddddc......',
          '...cdeedccb.....',
          '...bccccbba.....',
          '....aaaaaa......',
          '.34.EEEEEEE..43.',
          '.3333EEEEE33332.',
          '.33333333333322.',
          '.23333333322221.',
          '..222222222211..',
          '...1111111110...'], S, R, E=(236, 226, 192))
    c.outline()


@icon('spindle')
def spindle(c):
    """A drop spindle: the shaft, a round whorl low down, a cop of spun thread above it."""
    c.rect(7, 1, 8, 14, WOOD[2]); c.vline(7, 1, 14, WOOD[4])
    c.ball(7.5, 6.5, 3.4, 3.8, LINEN)
    for y in (4, 6, 8):
        c.hline(5, 10, y, LINEN[1])
    c.rect(3, 11, 12, 12, STONE[2]); c.hline(3, 11, 11, STONE[4]); c.hline(4, 12, 12, STONE[1])
    c.outline()


@icon('stone_axe')
def stone_axe(c):
    """A stone axe head lashed into a wooden haft."""
    band(c, 3, 14, 10, 2, [WOOD[3], WOOD[1]], (1, 0))
    G(c, ['', '',
          '....4443........',
          '...433333..33...',
          '..43333322e322..',
          '..433322eee221..',
          '..33322ee2210...',
          '...2221.........',
          '....11..........'], FLINT, LINEN)
    c.outline()


@icon('wooden_spear')
def wooden_spear(c):
    """A wooden spear, its point hardened black in the fire."""
    band(c, 1, 13, 11, 3, [WOOD[4], WOOD[1]])
    c.line(11, 3, 14, 1, BLACK[2]); c.line(11, 4, 13, 2, BLACK[1]); c.line(10, 4, 10, 5, DARKWOOD[1])
    c.line(4, 10, 5, 11, LINEN[2]); c.line(5, 9, 6, 10, LINEN[2])
    c.outline()


@icon('carcass')
def carcass(c):
    """A dressed carcass hung by the hind legs from a pole: red meat and the white of the ribs."""
    G(c, ['',
          '.nmmmmmmmmmmmml.',
          '.....e....e.....',
          '....33....33....',
          '....33....32....',
          '....333..332....',
          '...33333333321..',
          '...3ddd3ddd321..',
          '...33333333321..',
          '...3ddd3ddd321..',
          '....333333321...',
          '....3dd3dd321...',
          '.....3333221....',
          '......32221.....'], MEAT, BONE, WOOD)
    c.outline()


@icon('thread')
def thread(c):
    """A wound ball of spun thread with its end trailing."""
    c.ball(7, 7.5, 5.4, 5.4, LINEN)
    for y in range(16):
        for x in range(16):
            if c.get(x, y) is not None and ((x - y) % 3 == 0 if x + y < 15 else (x + y) % 3 == 0):
                c.set(x, y, mix(c.get(x, y), LINEN[0], .35))
    c.line(10, 12, 12, 13, LINEN[3]); c.line(12, 13, 14, 12, LINEN[3])
    c.outline()


@icon('timber')
def timber(c):
    """A felled log: bark along it, growth rings on the sawn end."""
    c.cyl_h(4, 5, 14, 11, DARKWOOD)
    for x, y in ((7, 6), (11, 8), (8, 10), (13, 6)):
        c.hline(x, x + 1, y, DARKWOOD[0])
    c.rect(9, 3, 10, 4, DARKWOOD[2]); c.set(9, 3, WOOD[3])
    c.ellipse(3.5, 8, 2.6, 3.6, WOOD[3])
    c.ellipse(3.5, 8, 1.6, 2.4, WOOD[4]); c.rect(3, 8, 4, 8, WOOD[1])
    c.vline(1, 7, 9, WOOD[2])
    c.outline()


@icon('bone')
def bone(c):
    """A long bone with a knuckle at each end."""
    band(c, 4, 10, 10, 4, [BONE[3], BONE[2], BONE[1]])
    c.ball(2.6, 10.4, 1.7, 1.7, BONE); c.ball(4.6, 12.6, 1.7, 1.7, BONE)
    c.ball(10.6, 2.6, 1.7, 1.7, BONE); c.ball(12.6, 4.6, 1.7, 1.7, BONE)
    c.outline()


@icon('hide')
def hide(c):
    """A raw hide spread flat, hair side up: neck, four legs and tail."""
    G(c, ['',
          '......####......',
          '..##..####..##..',
          '.##############.',
          '..############..',
          '...####11####...',
          '...###1111###...',
          '...####11####...',
          '...###1111###...',
          '..#####11#####..',
          '.##############.',
          '.###.######.###.',
          '.##...####...##.',
          '.......##.......'], FUR)
    c.outline()


@icon('leather')
def leather(c):
    """A roll of tanned leather tied with a thong."""
    L = ramp('#B5733A')
    c.cyl_h(2, 5, 12, 11, L)
    c.ellipse(12, 8, 2, 3.4, L[1])
    c.vline(12, 6, 10, L[3]); c.set(13, 8, L[3]); c.set(12, 8, L[0])
    c.vline(5, 5, 11, DARKWOOD[0]); c.vline(8, 5, 11, DARKWOOD[0])
    c.rect(2, 12, 9, 12, L[1]); c.hline(2, 7, 13, L[3])
    c.outline()


@icon('preserved_food')
def preserved_food(c):
    """A salted ham, hung by the shank."""
    A = ramp('#A8503C')
    G(c, ['',
          '..........ed....',
          '.........edc....',
          '........ddc.....',
          '......3332......',
          '....333333322...',
          '...33444333322..',
          '..3344WW3333221.',
          '..3344333WW3221.',
          '..3333333332221.',
          '..23WW333322211.',
          '...22333222211..',
          '....222221110...',
          '......11100.....'], A, BONE, W=(244, 240, 232))
    c.outline()


@icon('sinew')
def sinew(c):
    """A bundle of dried sinew strands bound at the head, splaying into loose fibres."""
    A = ramp('#DDB8A0')
    G(c, ['',
          '......443.......',
          '.....44332......',
          '.....bbbba......',
          '.....43432......',
          '....4343232.....',
          '....4343232.....',
          '...43433232.....',
          '...434.32322....',
          '...43.43.232....',
          '..43..43..232...',
          '..43..43..23.2..',
          '..4...43...3.2..',
          '..4...4....3..2.'], A, DARKWOOD)
    c.outline()


@icon('bone_needle')
def bone_needle(c):
    """A bone needle with a thread through its eye."""
    T = ramp('#9A3A2E')
    c.line(13, 3, 14, 5, T[2]); c.line(14, 5, 12, 8, T[2]); c.line(12, 8, 9, 9, T[2]); c.line(9, 9, 9, 12, T[2]); c.line(9, 12, 12, 13, T[2])
    c.line(2, 13, 11, 4, BONE[3]); c.line(7, 9, 12, 4, BONE[1]); c.line(11, 3, 12, 2, BONE[4]); c.line(12, 3, 13, 2, BONE[2])
    c.set(12, 3, DARK[0])
    c.outline()


@icon('clay_pot')
def clay_pot(c):
    """A round-bellied fired pot with a flared rim and a scratched band."""
    P = ramp('#B8693E')
    c.ball(7.5, 9, 5.6, 4.8, P)
    c.rect(5, 3, 10, 5, P[2]); c.vline(5, 3, 5, P[3]); c.vline(10, 3, 5, P[1])
    c.rect(4, 2, 11, 2, P[3]); c.hline(5, 10, 1, P[4]); c.hline(6, 9, 2, P[0])
    for x in range(3, 13):
        c.set(x, 8 + (x % 2), P[0])
    c.hline(5, 10, 13, P[0])
    c.outline()


@icon('cloth')
def cloth(c):
    """Woven cloth folded in a pile, a blue border stripe running through the folds."""
    B = ramp('#4A6FA8')
    G(c, ['', '', '',
          '..44444444444...',
          '.4333333cb3332..',
          '.3333333cb3321..',
          '.2222222b02210..',
          '.4333333cb3332..',
          '.3333333cb3321..',
          '.2222222b02210..',
          '.4333333cb3332..',
          '.3333333cb3321..',
          '.2222222b02210..',
          '..11111111100...'], LINEN, B)
    c.outline()


@icon('sickle')
def sickle(c):
    """A sickle: a toothed crescent blade on a wooden grip."""
    G(c, ['',
          '.....44443......',
          '...443333332....',
          '..433.1.1.332...',
          '.43........322..',
          '.3........1.32..',
          '............321.',
          '...........1321.',
          '...........3221.',
          '..........3221..',
          '.........cb21...',
          '........dcb.....',
          '.......dcb......',
          '......dcb.......',
          '.....dcb........'], FLINT, WOOD)
    c.outline()


@icon('grain')
def grain(c):
    """A sheaf of wheat bound round the middle."""
    A = ramp('#D9B04A')
    G(c, ['',
          '..4..4..4..4.4..',
          '.434.43.434.434.',
          '.33443343344332.',
          '.23243343243221.',
          '..323433432432..',
          '...3243343243...',
          '....32333323....',
          '....bbbbbbba....',
          '....32322323....',
          '...3232232232...',
          '..323223223221..',
          '..323223223221..',
          '..2.2.2..2.2.1..'], A, DARKWOOD)
    c.outline()


@icon('brick')
def brick(c):
    """A fired brick with the frog pressed in its top."""
    c.iso_box(1, 7, 11, 6, 3, BRICK)
    c.hline(5, 11, 5, BRICK[1]); c.hline(6, 11, 5, BRICK[0]); c.set(12, 5, BRICK[4])
    c.hline(1, 11, 12, BRICK[1])
    c.outline()


@icon('crucible')
def crucible(c):
    """A small clay crucible with a pouring lip, molten metal glowing in it."""
    A = ramp('#B4A892')
    G(c, ['', '',
          '.34bcddddcb21...',
          '..4bbcddcbb21...',
          '..43bbbbbb221...',
          '..43333333221...',
          '...433333221....',
          '...433333221....',
          '...433333221....',
          '....4333221.....',
          '....4332221.....',
          '....3322211.....',
          '....2221110.....',
          '.....11100......'], A, FIRE, ox=1)
    c.outline()


@icon('mortar_and_pestle')
def mortar_and_pestle(c):
    """A stone mortar with the pestle leaning in it."""
    G(c, ['',
          '...........de...',
          '..........dcb...',
          '.........dcb....',
          '........dcb.....',
          '.4444444cb44443.',
          '.4311111b111121.',
          '.43333333333221.',
          '..433333333221..',
          '..333333332221..',
          '...3333322221...',
          '....22222211....',
          '...3222222110...',
          '...2111111100...'], STONE, WOOD)
    c.outline()


@icon('bread')
def bread(c):
    """A round loaf, slashed across the crust."""
    A = ramp('#C4853C'); F = (240, 220, 170)
    c.ball(7.5, 9.5, 6.4, 4.6, A)
    c.rect(1, 13, 14, 15, None); c.hline(3, 12, 13, A[0])
    for x in (3, 6, 9):
        c.line(x, 9, x + 2, 6, F); c.line(x + 1, 9, x + 3, 6, A[1])
    c.outline()


@icon('horses')
def horses(c):
    """A horse standing in profile."""
    A = ramp('#8E5A30'); K = ramp('#3A2A20')
    G(c, ['',
          '...........kl...',
          '..........k333..',
          '.........kk3332.',
          '.........k33.22.',
          '..k.33333332....',
          '.kk3333333332...',
          '.k.3333333332...',
          '.k.3332222332...',
          '.k.22.....22....',
          '...2......21....',
          '...2.1....2.1...',
          '...2.1....2.1...',
          '...k.k....k.k...'], A, None, K)
    c.outline()


@icon('draft_ox')
def draft_ox(c):
    """The head of an ox under the yoke beam: wide horns, pale face, dark muzzle."""
    A = ramp('#C8B898')
    G(c, ['',
          '.e............e.',
          '.dd..........dd.',
          '..dd.444444.dd..',
          '...dd333333cc...',
          '.YYY33333333YYY.',
          '.yyy3K3333K3yyy.',
          '....33333332....',
          '....33333322....',
          '.....333322.....',
          '.....PPPPPp.....',
          '.....PKPPKp.....',
          '......pppp......'], A, BONE, Y=WOOD[3], y=WOOD[1], P=(206, 150, 140), p=(160, 104, 100), K=(34, 28, 28), oy=1)
    c.outline()


@icon('porcelain')
def porcelain(c):
    """A white porcelain vase painted in cobalt blue."""
    W = ramp('#EEF0F2')
    c.ball(7.5, 9, 4.9, 4.6, W)
    c.rect(6, 2, 9, 4, W[2]); c.vline(6, 2, 4, W[4]); c.vline(9, 2, 4, W[1])
    c.hline(5, 10, 1, W[3]); c.hline(6, 9, 14, W[1]); c.hline(5, 10, 13, W[1])
    c.hline(6, 9, 3, BLUE[2]); c.hline(4, 11, 12, BLUE[2]); c.hline(4, 11, 6, BLUE[2])
    for x, y in ((5, 9), (6, 8), (7, 9), (8, 10), (9, 9), (10, 8), (7, 10), (6, 10)):
        c.set(x, y, BLUE[2])
    c.outline()


@icon('casting_mold')
def casting_mold(c):
    """An open stone mould cut with the shape of an axe head and its pouring gate."""
    M = ramp('#A8987E')
    c.rect(2, 2, 13, 11, M[2]); c.hline(2, 13, 2, M[4]); c.vline(2, 2, 11, M[3]); c.vline(13, 3, 11, M[1])
    c.rect(2, 12, 13, 13, M[1]); c.hline(2, 13, 13, M[0])
    c.rect(7, 2, 8, 4, M[0]); c.rect(6, 5, 9, 6, M[0]); c.rect(5, 7, 10, 8, M[0]); c.rect(4, 9, 11, 9, M[0])
    c.vline(8, 2, 4, COPPER[1]); c.vline(9, 5, 6, COPPER[1]); c.vline(10, 7, 8, COPPER[1]); c.hline(5, 11, 9, COPPER[1])
    c.outline()


@icon('wound_dressings')
def wound_dressings(c):
    """A rolled linen bandage with its end trailing, and a sprig of healing herb laid on it."""
    W = ramp('#E8E2D0')
    c.rect(4, 12, 14, 13, W[2]); c.hline(4, 14, 12, W[4]); c.hline(5, 14, 13, W[1])
    roll(c, 4.5, 8, 3.2, 4.6, 6, W, W[0])
    c.line(10, 6, 13, 2, GREEN[1]); c.rect(12, 4, 13, 5, GREEN[3]); c.rect(10, 3, 11, 4, GREEN[2]); c.set(13, 2, GREEN[3])
    c.outline()


@icon('paper')
def paper(c):
    """A few sheets of paper, the top one with a corner turned up."""
    c.rect(5, 1, 13, 12, PAPER[1])
    c.rect(4, 2, 12, 13, PAPER[2])
    c.rect(2, 3, 10, 14, PAPER[3]); c.vline(2, 3, 14, PAPER[4]); c.hline(2, 10, 3, PAPER[4])
    c.rect(8, 12, 10, 14, PAPER[1]); c.set(8, 12, PAPER[4]); c.set(10, 14, None); c.set(9, 14, None); c.set(10, 13, None)
    c.outline()


@icon('treatise')
def treatise(c):
    """A scroll opened between its two rolls, lines of writing across it."""
    P = ramp('#D9C590')
    c.rect(4, 3, 11, 12, P[3])
    for y in (4, 6, 8, 10):
        c.hline(5, 10 - (y % 4 == 0), y, DARKWOOD[1])
    c.cyl_v(1, 2, 3, 13, P); c.cyl_v(12, 2, 14, 13, P)
    c.set(2, 1, DARKWOOD[2]); c.set(13, 1, DARKWOOD[2]); c.set(2, 14, DARKWOOD[2]); c.set(13, 14, DARKWOOD[2])
    c.outline()


# ---------------------------------------------------------------- metals, each in the form it is traded in

def trap(c, x0, y0, w, R):
    """A cast ingot seen end on or side on: a trapezoid five pixels high, its top face showing."""
    c.hline(x0 + 2, x0 + w - 3, y0, R[4])
    c.hline(x0 + 1, x0 + w - 2, y0 + 1, R[3])
    c.hline(x0 + 1, x0 + w - 2, y0 + 2, R[2]); c.set(x0 + 1, y0 + 2, R[4]); c.set(x0 + w - 2, y0 + 2, R[1])
    c.hline(x0, x0 + w - 1, y0 + 3, R[2]); c.set(x0, y0 + 3, R[3]); c.hline(x0 + w - 2, x0 + w - 1, y0 + 3, R[1])
    c.hline(x0, x0 + w - 1, y0 + 4, R[1]); c.set(x0 + w - 1, y0 + 4, R[0])


def roll(c, cx, cy, rx, ry, w, R, core=None):
    """A coil or roll lying on its side, its round end towards the viewer on the left, w pixels of body to the right."""
    for y in range(16):
        for x in range(16):
            for dx in range(1, w + 1):
                if ((x - cx - dx) / rx) ** 2 + ((y - cy) / ry) ** 2 <= 1:
                    t = (y - cy + ry) / (2 * ry)
                    c.set(x, y, R[3 if t < .15 else 4 if t < .3 else 2 if t < .6 else 1 if t < .85 else 0])
                    break
    c.ellipse(cx, cy, rx, ry, R[3])
    for y in range(16):
        for x in range(16):
            d = (((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2) ** .5
            if d <= 1 and int(d * 4.2) % 2 == 1:
                c.set(x, y, R[1])
            if d <= .3:
                c.set(x, y, core or R[0])


@icon('copper')
def copper(c):
    """An oxhide ingot: a slab of smelted copper with four ears to carry it by."""
    G(c, ['', '',
          '.44.........33..',
          '.4433.....33322.',
          '..4333333333221.',
          '...33333333322..',
          '...33322333221..',
          '...33333333221..',
          '...33332233221..',
          '..333333333322..',
          '.33322222222221.',
          '.3221.....12210.',
          '.21..........10.'], COPPER, oy=1)
    c.outline()


@icon('gold')
def gold(c):
    """Three gold bars stacked."""
    trap(c, 4, 3, 8, GOLD)
    trap(c, 1, 8, 7, GOLD)
    trap(c, 8, 8, 7, GOLD)
    c.set(6, 4, WHITE[4]); c.set(3, 9, WHITE[4]); c.set(10, 9, WHITE[4])
    c.outline()


@icon('tin')
def tin(c):
    """Two white tin ingots lying side by side, the front one stamped."""
    trap(c, 4, 3, 11, TIN)
    trap(c, 1, 9, 12, TIN)
    c.rect(5, 11, 7, 12, TIN[0]); c.set(6, 11, TIN[2])
    c.set(3, 10, WHITE[4]); c.set(6, 4, WHITE[4])
    c.outline()


@icon('wrought_iron')
def wrought_iron(c):
    """A bundle of wrought-iron merchant bars tied with wire."""
    for x0, y0, x1, y1 in ((1, 8, 8, 1), (3, 11, 12, 2), (6, 13, 14, 5)):
        band(c, x0, y0, x1, y1, [WIRON[4], WIRON[2], WIRON[0]])
    c.line(4, 6, 10, 12, COPPER[1]); c.line(5, 6, 10, 11, COPPER[3])
    c.outline()


@icon('bronze')
def bronze(c):
    """A bun ingot of bronze: a thick round cake with a flat top, a touch of green at the rim."""
    c.ellipse(7.5, 10, 6.5, 3.4, BRONZE[1])
    for x in range(1, 15):
        if c.get(x, 10) is not None:
            c.vline(x, 7, 10, BRONZE[3 if x < 4 else 2 if x < 9 else 1 if x < 12 else 0])
    c.hline(4, 11, 13, BRONZE[0])
    c.ellipse(7.5, 6.6, 6.5, 3.2, BRONZE[3])
    c.ellipse(7.5, 6.6, 5, 2.2, BRONZE[2])
    c.hline(4, 8, 4, BRONZE[4]); c.hline(2, 4, 5, BRONZE[4]); c.hline(5, 7, 6, BRONZE[4])
    c.rect(8, 7, 9, 7, BRONZE[0]); c.rect(11, 6, 12, 6, (110, 170, 140))
    c.outline()


@icon('blister_steel')
def blister_steel(c):
    """A bar of blister steel, its skin raised in blisters by the cementing."""
    A = ramp('#5E6878')
    G(c, ['', '', '', '',
          '.....3333333333.',
          '....33432334322.',
          '...334323343322.',
          '..3333333333221.',
          '.33433234332210.',
          '.2222222222210..',
          '.111111111110...',
          '.00000000000....'], A)
    c.outline()


@icon('brass')
def brass(c):
    """A long yellow brass ingot, sharp edged, with the founder's stamp sunk in its top."""
    G(c, ['', '', '', '',
          '...44444444444..',
          '..433311113332..',
          '.43331111333321.',
          '.44444444444421.',
          '.32222222222211.',
          '.32222222222110.',
          '.22222222221100.',
          '..11111111110...'], BRASS)
    c.hline(3, 5, 8, WHITE[4])
    c.outline()


@icon('lead')
def lead(c):
    """A lead pig: a long heavy loaf with the smelter's mark cast into it."""
    c.cyl_h(1, 5, 14, 11, LEAD)
    for x, y in ((1, 5), (14, 5), (1, 6), (14, 6)):
        c.set(x, y, None)
    c.hline(1, 14, 12, LEAD[0])
    c.rect(4, 7, 11, 9, LEAD[1])
    for x in (5, 7, 8, 10):
        c.vline(x, 7, 9, LEAD[3])
    c.set(7, 8, LEAD[1]); c.set(10, 9, LEAD[1])
    c.outline()


@icon('crucible_steel')
def crucible_steel(c):
    """A tall tapered ingot of cast steel, a shrink hollow in its top."""
    A = ramp('#8E9CB0')
    G(c, ['',
          '.....444443.....',
          '....43100332....',
          '....44444421....',
          '....32222211....',
          '....32222211....',
          '...332222211....',
          '...3222222110...',
          '...3222222110...',
          '...3222222110...',
          '..33222222110...',
          '..322222222110..',
          '..222222221100..',
          '...111111100....'], A)
    c.vline(5, 5, 11, A[4])
    c.outline()


@icon('zinc')
def zinc(c):
    """Slabs of spelter stacked askew, their tops spangled with crystal."""
    for x0, y0 in ((3, 2), (1, 6), (2, 10)):
        c.hline(x0 + 1, x0 + 11, y0, ZINC[4]); c.hline(x0, x0 + 10, y0 + 1, ZINC[3])
        c.hline(x0, x0 + 10, y0 + 2, ZINC[1]); c.hline(x0, x0 + 10, y0 + 3, ZINC[0])
        c.set(x0 + 11, y0 + 1, ZINC[1]); c.set(x0 + 11, y0 + 2, ZINC[0])
        for dx in (2, 5, 8):
            c.hline(x0 + dx, x0 + dx + 1, y0 + 1, ZINC[2]); c.set(x0 + dx + 2, y0, ZINC[2])
    c.outline()


@icon('zinc_residue')
def zinc_residue(c):
    """A heap of grey retort residue with clinker in it and a white bloom of oxide."""
    A = ramp('#6E6A62'); B = ramp('#C4D0D4')
    G(c, ['', '', '',
          '.......##.......',
          '......####......',
          '.....##c###.....',
          '....###cd###....',
          '...##0######c...',
          '..###00###cd##..',
          '..###########0#.',
          '.##c###0######0.',
          '.#cd##00#######.',
          '..############..'], A, B)
    c.outline()


@icon('mild_steel')
def mild_steel(c):
    """A length of rolled steel joist: an I-beam seen from its end."""
    G(c, ['',
          '.....44444444...',
          '....333333331...',
          '...333333331....',
          '..333333331.....',
          '.444444441......',
          '.22222222.......',
          '....32111.......',
          '....321113331...',
          '....321133331...',
          '...332133331....',
          '..3332333331....',
          '.444444441......',
          '.22222222.......'], STEEL, ox=1)
    c.outline()


@icon('aluminium')
def aluminium(c):
    """Three round aluminium billets piled, their sawn ends turned to the viewer."""
    G(c, ['',
          '.....4444.11....',
          '....433332110...',
          '....432232110...',
          '....432232110...',
          '....433332110...',
          '.....333311.....',
          '.4444.11.4444.1.',
          '43333214333321 .',
          '432232143223211.',
          '432232143223211.',
          '433332143333211.',
          '.33331..33331 1.',
          '..111....1111...'], ALU)
    c.outline()


@icon('electrolytic_copper')
def electrolytic_copper(c):
    """A cathode sheet of refined copper hanging by its two loops from the bus bar."""
    A = ramp('#E08858')
    c.rect(1, 1, 14, 2, DARK[2]); c.hline(1, 14, 1, DARK[4])
    c.rect(4, 3, 5, 4, A[1]); c.rect(10, 3, 11, 4, A[1])
    c.rect(3, 5, 12, 14, A[2]); c.vline(3, 5, 14, A[4]); c.hline(3, 12, 5, A[3]); c.vline(12, 5, 14, A[1]); c.hline(3, 12, 14, A[0])
    c.line(5, 10, 8, 7, A[4]); c.line(6, 12, 10, 8, A[3])
    c.rect(9, 12, 10, 12, A[1]); c.set(5, 13, A[1])
    c.outline()


@icon('ferrochrome')
def ferrochrome(c):
    """Broken lumps of ferrochrome: bright, angular, steel blue."""
    A = ramp('#93A0B6')
    G(c, ['', '',
          '.......44.......',
          '......4432......',
          '.....443321.....',
          '..44.433221.44..',
          '.4432.3210.4432.',
          '.43321....44332.',
          '.3321.444.433210',
          '..210443321.210.',
          '....44333221....',
          '....43332210....',
          '.....322110.....'], A)
    c.set(15, 8, None)
    c.outline()


@icon('gallium')
def gallium(c):
    """Gallium sealed in a glass ampoule: it has melted in the warmth and lies as a bright liquid mirror, with a bead clinging above."""
    A = ramp('#B4BCCE')
    G(c, ['',
          '.......dd.......',
          '.......dc.......',
          '.......dc.......',
          '......eddc......',
          '.....edddcb.....',
          '.....eddd4b.....',
          '.....edddcb.....',
          '.....e4444b.....',
          '.....4W3332.....',
          '.....4W3322.....',
          '.....433221.....',
          '.....332211.....',
          '......2211......'], A, GLASS, W=WHITE[4], ox=0)
    c.vline(4, 6, 12, GLASS[4]); c.vline(11, 6, 12, GLASS[1]); c.hline(5, 10, 14, GLASS[1])
    c.set(4, 5, None); c.set(11, 5, None)
    c.outline()


@icon('magnesium')
def magnesium(c):
    """A coil of magnesium ribbon, its free end burning with a white flare."""
    A = ramp('#A6ACB2')
    torus(c, 6, 9.5, 5, 4.2, .4, A)
    c.ring(6, 9.5, 3.4, 2.9, A[0])
    c.line(10, 7, 12, 4, A[3])
    for x, y in ((12, 2), (11, 2), (13, 2), (12, 1), (12, 3)):
        c.set(x, y, (255, 255, 255))
    for x, y in ((10, 2), (14, 2), (12, 0), (11, 1), (13, 3), (13, 1), (11, 3)):
        c.set(x, y, (190, 224, 255))
    c.outline()


@icon('nickel')
def nickel(c):
    """Nickel pellets heaped up: small bright balls."""
    A = ramp('#B6B4A0')
    for cx, cy in ((7.5, 4.4), (5.3, 8), (9.7, 8), (3.2, 11.6), (7.5, 11.6), (11.8, 11.6)):
        c.ball(cx, cy, 2.2, 2.2, A)
    c.outline()


@icon('duralumin')
def duralumin(c):
    """A riveted panel of duralumin sheet."""
    A = ramp('#AEB8C6')
    G(c, ['', '',
          '....44444444444.',
          '....30303030332.',
          '...433333333332.',
          '...303333333021.',
          '..4333333333321.',
          '..3033333330210.',
          '.4333333333321..',
          '.3030303030321..',
          '.333333333322...',
          '.22222222221....'], A, oy=1)
    c.outline()


@icon('high_speed_steel')
def high_speed_steel(c):
    """A square tool bit of high-speed steel, ground to a cutting point, straw temper colour behind the edge."""
    A = ramp('#7E8896')
    band(c, 2, 11, 9, 4, [A[4], A[3], A[1], A[0]])
    c.line(10, 3, 13, 1, A[4]); c.line(10, 4, 13, 2, WHITE[4]); c.line(10, 5, 12, 3, A[3]); c.line(10, 6, 11, 5, A[1])
    c.line(9, 4, 9, 7, (206, 170, 90)); c.line(8, 5, 8, 8, (150, 110, 150))
    c.outline()


@icon('stainless_steel')
def stainless_steel(c):
    """A coil of bright stainless strip."""
    A = ramp('#C4CCD6')
    roll(c, 5.5, 8, 4.6, 6.2, 5, A, DARK[0])
    c.hline(8, 13, 5, WHITE[4])
    c.outline()


@icon('titanium')
def titanium(c):
    """A round titanium billet standing on end, banded straw, purple and blue where it was heated."""
    A = ramp('#8C929C')
    c.cyl_v(3, 5, 12, 12, A)
    c.ellipse(7.5, 12.5, 4.6, 1.6, A[1]); c.hline(5, 10, 14, A[0])
    for y, col in ((7, (206, 172, 96)), (8, (150, 96, 170)), (9, (72, 120, 200))):
        for x in range(3, 13):
            c.set(x, y, mix(c.get(x, y), col, .7))
    c.ellipse(7.5, 4.5, 4.6, 2, A[3]); c.ellipse(7.5, 4.5, 3, 1.1, A[4]); c.hline(7, 8, 4, A[2])
    c.outline()


@icon('superalloy')
def superalloy(c):
    """A turbine blade blank: a twisted aerofoil standing on its fir-tree root."""
    A = ramp('#A39C8C')
    G(c, ['',
          '.........43.....',
          '........432.....',
          '.......4332.....',
          '......43322.....',
          '......43321.....',
          '.....433221.....',
          '.....43322......',
          '.....433221.....',
          '.....433221.....',
          '...4444444421...',
          '....3222211.....',
          '...332222110....',
          '....3222110.....',
          '...332222110....'], A)
    c.outline()


@icon('germanium')
def germanium(c):
    """A brittle grey lump of germanium, broken in bright curved facets."""
    A = ramp('#8A8E86')
    G(c, ['', '',
          '.....44443......',
          '....4444333.....',
          '...44433332221..',
          '..444333322211..',
          '..3333322222110.',
          '.33334442221110.',
          '.33224443221110.',
          '.2222333222110..',
          '..22223322110...',
          '...111122100....',
          '.....11100......'], A)
    c.outline()


@icon('ultra_pure_germanium')
def ultra_pure_germanium(c):
    """A germanium bar in its boat with the heater ring round it and the molten zone glowing: zone refining."""
    A = ramp('#8A8E86')
    c.rect(1, 9, 14, 11, GLASS[2]); c.hline(1, 14, 11, GLASS[1]); c.hline(2, 13, 12, GLASS[0]); c.set(1, 9, GLASS[4]); c.set(14, 9, GLASS[4])
    c.cyl_h(2, 6, 13, 9, A)
    c.rect(7, 6, 8, 9, FIRE[3]); c.rect(7, 7, 8, 8, FIRE[4])
    c.vline(6, 3, 12, COPPER[2]); c.vline(9, 3, 12, COPPER[2]); c.hline(6, 9, 3, COPPER[4]); c.hline(6, 9, 13, COPPER[0])
    c.outline()


@icon('silicon_ingot')
def silicon_ingot(c):
    """A pulled silicon boule: the thin seed neck, the shoulder, the long dark mirror-bright body."""
    c.cyl_v(4, 6, 11, 12, SILICON)
    c.rect(7, 1, 8, 3, SILICON[2]); c.set(7, 1, SILICON[4])
    c.hline(6, 9, 4, SILICON[3]); c.hline(5, 10, 5, SILICON[3]); c.hline(8, 10, 5, SILICON[1]); c.set(9, 4, SILICON[1])
    c.hline(5, 10, 13, SILICON[1]); c.hline(6, 9, 14, SILICON[0])
    c.vline(6, 6, 12, WHITE[4])
    c.outline()


@icon('silicon_carbide')
def silicon_carbide(c):
    """Carborundum: a spray of black blades with an oil-film sheen of blue, purple and green."""
    K = ramp('#30343E'); B = ramp('#3F6AC8'); P = ramp('#8A4AC0'); Gn = ramp('#3FA890')
    G(c, ['',
          '......e.........',
          '.....edc....y...',
          '....edcc1..yxw..',
          '...edccb1.yxxw1.',
          '..eddcbb1.xxww1.',
          '..ddccb1.yxwww0.',
          '.mnddcb1yxxww10.',
          '.mmncb1nmxww1m0.',
          '.lmmn1nnmmw1ml0.',
          '..llmmmmmmmml0..',
          '...00lllll00....'], K, B, P, Gn, oy=1)
    c.outline()


# ---------------------------------------------------------------- stone, glass, plates and things made of them

@icon('cut_stone')
def cut_stone(c):
    """A squared block of pale building stone, its face left rough inside a chiselled margin."""
    L = ramp('#CFC6AE')
    c.iso_box(2, 6, 9, 8, 3, L)
    c.rect(4, 8, 8, 11, L[1])
    for x, y in ((4, 8), (6, 9), (8, 10), (5, 11), (7, 8), (5, 10)):
        c.set(x, y, L[3])
    c.hline(2, 10, 13, L[1])
    c.outline()


@icon('blowpipe')
def blowpipe(c):
    """A glassblower's iron: a long tube with a wooden mouthpiece and a glowing gather of glass on the end."""
    band(c, 3, 2, 10, 9, [IRON[4], IRON[1]], (0, 1))
    c.line(1, 1, 3, 3, WOOD[3]); c.line(1, 2, 2, 3, WOOD[1])
    c.ball(11.4, 11.4, 2.9, 2.9, FIRE)
    c.set(10, 10, (255, 244, 200))
    c.outline()


@icon('draw_plate')
def draw_plate(c):
    """A steel draw plate: rows of holes from coarse to fine, a copper wire pulled through one."""
    c.box(1, 5, 14, 11, STEEL)
    c.rect(3, 6, 4, 7, DARK[0]); c.rect(6, 6, 7, 7, DARK[0])
    for x in (9, 11, 13):
        c.set(x, 7, DARK[0])
    for x in (3, 5, 7, 9, 11, 13):
        c.set(x, 9, DARK[0])
    c.line(9, 7, 13, 1, COPPER[3]); c.line(10, 7, 14, 1, COPPER[1])
    c.line(8, 9, 5, 14, COPPER[4])
    c.outline()


@icon('movable_type')
def movable_type(c):
    """One sort of printer's type: a metal body with the raised letter on its face and the nick in its side."""
    T = ramp('#9CA0A8')
    c.iso_box(2, 6, 8, 8, 4, T)
    c.rect(3, 7, 8, 12, T[0])
    for x, y in ((5, 7), (6, 7), (4, 8), (7, 8), (4, 9), (7, 9), (4, 10), (5, 10), (6, 10), (7, 10), (4, 11), (7, 11), (4, 12), (7, 12)):
        c.set(x, y, WHITE[4])
    c.vline(12, 6, 7, T[0]); c.vline(11, 7, 8, T[0])
    c.outline()


@icon('seed_drill')
def seed_drill(c):
    """A seed drill: the seed box over a spoked wheel, a coulter cutting the furrow, handles behind."""
    c.line(1, 1, 5, 5, WOOD[3]); c.line(1, 2, 4, 5, WOOD[1])
    c.rect(4, 3, 11, 6, WOOD[2]); c.hline(4, 11, 3, WOOD[4]); c.hline(4, 11, 6, WOOD[1]); c.hline(5, 10, 2, GOLD[3])
    c.line(4, 7, 2, 12, IRON[2]); c.line(5, 7, 3, 12, IRON[0]); c.rect(1, 13, 3, 13, IRON[1])
    c.ring(10, 10, 4.3, 3.1, DARKWOOD[2])
    c.line(7, 10, 13, 10, WOOD[3]); c.line(10, 7, 10, 13, WOOD[3]); c.line(8, 8, 12, 12, WOOD[1]); c.line(12, 8, 8, 12, WOOD[1])
    c.rect(10, 10, 10, 10, IRON[4])
    c.outline()


@icon('glass_plate')
def glass_plate(c):
    """A pane of plate glass leaning, pale and clear with a green edge and streaks of reflection."""
    for y in range(2, 14):
        x0 = 2 + (13 - y) // 4
        c.hline(x0, x0 + 9, y, GLASS[2]); c.set(x0, y, GLASS[4]); c.set(x0 + 9, y, (110, 170, 140))
    c.hline(4, 13, 2, GLASS[4]); c.hline(2, 11, 13, (110, 170, 140))
    c.line(5, 9, 9, 4, WHITE[4]); c.line(6, 9, 10, 4, GLASS[3]); c.line(7, 12, 10, 8, WHITE[4])
    c.outline()


@icon('printed_books')
def printed_books(c):
    """Three bound books in a pile: coloured covers, pale page edges."""
    for x0, y0, x1, R in ((1, 10, 13, RED), (3, 6, 14, BLUE), (2, 2, 12, GREEN)):
        c.rect(x0, y0, x1, y0 + 3, R[2]); c.hline(x0, x1, y0, R[3]); c.hline(x0, x1, y0 + 3, R[0])
        c.rect(x0 + 3, y0 + 1, x1, y0 + 2, PAPER[3]); c.hline(x0 + 3, x1, y0 + 2, PAPER[1])
        c.vline(x0, y0, y0 + 3, R[4]); c.vline(x0 + 2, y0 + 1, y0 + 2, GOLD[3])
    c.outline()


@icon('surface_plate')
def surface_plate(c):
    """A cast-iron surface plate on its feet, the top scraped dead flat and bright."""
    A = ramp('#585E68')
    c.iso_box(1, 7, 11, 4, 3, A)
    for i in range(1, 4):
        for x in range(1 + i, 12 + i):
            c.set(x, 7 - i, STEEL[4] if (x + i) % 3 else STEEL[2])
    c.hline(1, 11, 7, STEEL[3])
    c.rect(2, 11, 3, 12, A[1]); c.rect(9, 11, 10, 12, A[1]); c.rect(12, 9, 13, 10, A[0])
    c.rect(5, 8, 7, 9, A[1]); c.hline(5, 7, 8, A[0])
    c.outline()


@icon('hybrid_seed')
def hybrid_seed(c):
    """A seed bag with its printed label, a few yellow kernels spilt at its foot."""
    B = ramp('#C4A06C')
    G(c, ['',
          '...44444444.....',
          '...33333333.....',
          '..4333333332....',
          '..43WWWWWW32....',
          '..43WGGWWW32....',
          '..43WWGGWW32....',
          '..43WGGWWW32....',
          '..43WWWWWW321...',
          '..43333333221...',
          '..33333333221.ed',
          '..3333333222ded.',
          '..222222221dcdcb',
          '...111111100cbb.'], B, GOLD, W=(240, 236, 220), G=GREEN[2])
    c.set(15, 10, None); c.set(15, 12, None)
    c.hline(4, 9, 2, DARKWOOD[1])
    c.outline()


@icon('survey_maps')
def survey_maps(c):
    """A surveyed map: contour rings round a hill, a blue river, a red survey station, one corner rolled."""
    c.rect(2, 2, 13, 13, PAPER[3]); c.hline(2, 13, 2, PAPER[4]); c.hline(2, 13, 13, PAPER[1]); c.vline(13, 2, 13, PAPER[1])
    c.ring(6.5, 7.5, 3.6, 2.9, (170, 120, 70)); c.ring(6.5, 7.5, 1.9, 1.2, (170, 120, 70))
    c.line(11, 3, 10, 6, BLUE[3]); c.line(10, 6, 12, 9, BLUE[3]); c.line(12, 9, 11, 12, BLUE[3])
    c.rect(6, 7, 7, 8, RED[2]); c.set(6, 7, RED[4])
    c.cyl_h(1, 13, 13, 14, PAPER); c.set(1, 13, PAPER[1])
    c.outline()


@icon('photographic_plate')
def photographic_plate(c):
    """A glass negative: a dark plate with a pale ghost of a sitter on it."""
    E = ramp('#3C3632'); S = (196, 188, 172)
    c.rect(3, 1, 12, 14, GLASS[2]); c.vline(3, 1, 14, GLASS[4]); c.hline(3, 12, 1, GLASS[4]); c.vline(12, 1, 14, GLASS[1])
    c.rect(4, 2, 11, 13, E[2]); c.rect(4, 2, 11, 3, E[3])
    c.rect(7, 4, 8, 4, S); c.rect(6, 5, 9, 7, S); c.rect(7, 8, 8, 8, S); c.rect(5, 9, 10, 13, S); c.rect(4, 11, 11, 13, S)
    c.set(6, 6, E[3]); c.set(9, 6, E[3]); c.rect(7, 10, 8, 13, E[4])
    c.line(4, 6, 6, 2, GLASS[4])
    c.outline()


@icon('tinplate')
def tinplate(c):
    """Sheets of tinplate lying in a pile, mirror bright, the top corner curled."""
    for k, R in ((2, 0), (1, 1), (0, 3)):
        for i in range(8):
            y, x0 = 4 + i + k, 8 - i
            c.hline(x0, x0 + 7, y, TIN[R])
    for i in range(8):
        y, x0 = 4 + i, 8 - i
        c.set(x0 + 2, y, WHITE[4]); c.set(x0 + 3, y, TIN[4]); c.set(x0 + 6, y, TIN[4]); c.set(x0 + 7, y, TIN[2])
    c.rect(13, 3, 14, 4, TIN[4]); c.set(14, 5, TIN[1]); c.set(15, 4, None)
    c.outline()


@icon('fused_quartz_ware')
def fused_quartz_ware(c):
    """A clear fused-quartz crucible, still glowing at the bottom from the furnace."""
    Q = ramp('#D6E6EE')
    c.rect(4, 3, 11, 12, Q[3]); c.vline(4, 3, 12, Q[4]); c.vline(11, 3, 12, Q[1]); c.hline(5, 10, 13, Q[1])
    c.hline(4, 11, 2, Q[4]); c.hline(5, 10, 3, Q[1]); c.set(3, 2, Q[4]); c.set(12, 2, Q[2])
    c.rect(5, 10, 10, 12, mix(FIRE[3], Q[3], .35)); c.rect(5, 12, 10, 12, FIRE[2]); c.hline(6, 9, 13, FIRE[1])
    c.vline(6, 5, 8, WHITE[4]); c.set(9, 5, WHITE[4])
    c.outline()


@icon('technical_ceramic')
def technical_ceramic(c):
    """Sintered ceramic parts: a white three-cornered cutting insert with its clamp hole, and a ceramic bearing ball."""
    W = ramp('#ECE6D8')
    G(c, ['',
          '.......4........',
          '......443.......',
          '.....44332......',
          '.....433321.....',
          '....4433321.....',
          '....4330032.....',
          '...44330032.....',
          '...433333321....',
          '..4433333321....',
          '..433333333 ....',
          '.22222222221....',
          '.11111111110....'], W)
    c.ball(12, 11, 2.6, 2.6, W)
    c.outline()


@icon('crystal_oscillator')
def crystal_oscillator(c):
    """A quartz crystal in its metal can: a rounded tin box on a flange with two wire legs."""
    c.rect(3, 2, 12, 9, STEEL[2]); c.rect(4, 1, 11, 1, STEEL[4]); c.vline(3, 2, 9, STEEL[4]); c.hline(4, 11, 2, STEEL[3])
    c.vline(12, 2, 9, STEEL[1]); c.vline(11, 3, 9, STEEL[1])
    c.hline(2, 13, 10, STEEL[1]); c.set(2, 10, STEEL[3])
    c.hline(5, 9, 5, DARK[1]); c.hline(5, 7, 7, DARK[1])
    c.vline(5, 11, 14, BRASS[3]); c.vline(10, 11, 14, BRASS[3])
    c.outline()


# ---------------------------------------------------------------- fibres, cloth, wire and cable

@icon('glass_fibre')
def glass_fibre(c):
    """A wound cake of glass filament, white with a green cast, its loose end fraying into separate fibres."""
    A = ramp('#DCEBDD')
    c.cyl_v(2, 4, 10, 12, A)
    for y in range(5, 13, 2):
        for x in range(2, 11):
            if (x + y) % 2:
                c.set(x, y, A[1])
    c.ellipse(6, 12.4, 4.2, 1.4, A[1])
    c.ellipse(6, 3.8, 4.2, 1.8, A[4]); c.rect(5, 3, 7, 4, A[0])
    c.line(10, 6, 14, 3, A[4]); c.line(10, 7, 14, 6, A[3]); c.line(10, 8, 14, 9, A[4])
    c.outline()


@icon('synthetic_fibre')
def synthetic_fibre(c):
    """A cone of machine-spun synthetic yarn on its cardboard tube."""
    A = ramp('#58C2CE')
    G(c, ['',
          '......ed........',
          '......dc........',
          '.....4332.......',
          '.....43321......',
          '....4433221.....',
          '....4333221.....',
          '...443332211....',
          '...433332211....',
          '..44333322211...',
          '..43333322211...',
          '.4433333222110..',
          '.4333333222110..',
          '..22222221110...'], A, WOOD, ox=1)
    for y in range(3, 13):
        for x in range(16):
            if c.get(x, y) is not None and (x + 2 * y) % 4 == 0:
                c.set(x, y, mix(c.get(x, y), A[0], .4))
    c.outline()


@icon('carbon_fibre')
def carbon_fibre(c):
    """A square of woven carbon cloth: black twill with a satin sheen, one corner folded back, tows fraying at the edge."""
    K = ramp('#30323A')
    for y in range(3, 13):
        for x in range(2, 13):
            c.set(x, y, K[3] if (x + y) % 4 < 2 else K[1])
    c.rect(10, 3, 12, 5, None); c.rect(10, 6, 12, 6, K[4]); c.vline(9, 3, 6, K[4]); c.set(10, 5, K[4]); c.set(10, 4, K[2]); c.set(11, 5, K[2])
    for x in (3, 6, 9, 12):
        c.set(x, 13, K[2])
    for y in (4, 7, 10):
        c.set(1, y, K[2])
    c.outline()


@icon('carbon_fibre_composite')
def carbon_fibre_composite(c):
    """A cured carbon-fibre panel: a stiff glossy plate with the chequered weave under the resin and a drilled corner."""
    K = ramp('#30323A')
    for y in range(2, 13):
        x0 = 1 + (12 - y) // 3
        for x in range(x0, x0 + 11):
            c.set(x, y, K[3] if (x // 2 + y // 2) % 2 else K[1])
        c.set(x0, y, K[4])
    c.hline(5, 14, 2, K[4])
    c.hline(1, 11, 13, K[0]); c.hline(1, 11, 14, K[2])
    c.line(4, 10, 9, 4, WHITE[4]); c.line(5, 10, 10, 4, K[4])
    c.set(12, 4, K[0]); c.set(3, 11, K[0])
    c.outline()


@icon('fibreglass_composite')
def fibreglass_composite(c):
    """A corrugated fibreglass sheet: translucent green, ridged, the fibres showing in it."""
    A = ramp('#8CBE7C')
    for x in range(1, 15):
        d = (0, 0, 1, 1)[x % 4]
        for y in range(3 + d, 13 + d):
            c.set(x, y, A[(4, 3, 1, 2)[x % 4]])
        c.set(x, 3 + d, A[4]); c.set(x, 12 + d, A[0])
    for x, y in ((3, 6), (7, 9), (11, 5), (5, 11), (10, 10)):
        c.hline(x, x + 1, y, WHITE[3])
    c.outline()


@icon('optical_fibre')
def optical_fibre(c):
    """A bundle of optical fibres splaying from its jacket, each tip a point of light."""
    band(c, 1, 13, 5, 9, [BLACK[4], BLACK[2], BLACK[1]])
    for pts in (((6, 9), (5, 5), (3, 2)), ((6, 9), (8, 5), (8, 1)), ((7, 9), (11, 6), (13, 3)), ((7, 11), (11, 10), (14, 8))):
        c.line(*pts[0], *pts[1], GLASS[2]); c.line(*pts[1], *pts[2], GLASS[3])
        c.set(*pts[2], (255, 255, 255))
    for x, y in ((3, 3), (8, 2), (12, 4), (13, 8)):
        c.set(x, y, (120, 226, 255))
    c.outline()


@icon('steel_wire_rope')
def steel_wire_rope(c):
    """A coil of steel wire rope, the lay of its strands showing, one end standing free."""
    torus(c, 7, 9, 6, 5, .45, STEEL)
    for y in range(16):
        for x in range(16):
            if c.get(x, y) is not None and (x + y) % 2 == 0:
                c.set(x, y, mix(c.get(x, y), DARK[0], .45))
    c.line(11, 5, 14, 2, STEEL[3]); c.line(12, 5, 14, 3, DARK[1]); c.set(14, 1, STEEL[4])
    c.outline()


@icon('tungsten_wire')
def tungsten_wire(c):
    """A small reel of fine dark tungsten wire, the end wound into a lamp filament."""
    W = ramp('#5C606E')
    c.cyl_v(3, 5, 9, 11, W)
    for y in (6, 8, 10):
        c.hline(3, 9, y, W[0])
    c.rect(2, 3, 10, 4, BRASS[2]); c.hline(2, 10, 3, BRASS[4]); c.rect(2, 12, 10, 13, BRASS[2]); c.hline(2, 10, 13, BRASS[0])
    for i, x in enumerate(range(10, 15)):
        c.set(x, 8 - (i % 2), W[4]); c.set(x, 9 - (i % 2), W[1])
    c.outline()


@icon('resistance_wire')
def resistance_wire(c):
    """A heating coil: resistance wire wound on a ceramic rod between two terminals, glowing red in the middle."""
    c.rect(1, 7, 14, 9, WHITE[2]); c.hline(1, 14, 7, WHITE[4]); c.hline(1, 14, 9, WHITE[0])
    heat = [IRON[2], RED[1], FIRE[1], FIRE[3], FIRE[4], FIRE[3], FIRE[1], RED[1], IRON[2]]
    for i, x in enumerate(range(3, 13)):
        if i % 2 == 0:
            c.line(x, 11, x + 1, 5, heat[min(i * len(heat) // 10, len(heat) - 1)])
    c.rect(1, 5, 2, 11, BRASS[2]); c.vline(1, 5, 11, BRASS[4]); c.rect(13, 5, 14, 11, BRASS[2]); c.vline(14, 5, 11, BRASS[0])
    c.outline()


@icon('network_cable')
def network_cable(c):
    """A coiled blue network cable ending in a clear plug with gold contacts."""
    torus(c, 6, 9.5, 5.2, 4.4, .5, BLUE)
    c.ring(6, 9.5, 4.0, 3.5, BLUE[0])
    c.line(10, 7, 11, 5, BLUE[2])
    c.rect(10, 1, 14, 4, GLASS[3]); c.hline(10, 14, 1, GLASS[4]); c.vline(14, 1, 4, GLASS[1])
    for x in (11, 13):
        c.set(x, 1, GOLD[2]); c.set(x, 2, GOLD[2])
    c.set(12, 4, GLASS[0])
    c.outline()


@icon('submarine_telegraph_cable')
def submarine_telegraph_cable(c):
    """A cut length of submarine cable: tarred outside, a ring of iron armour wires, gutta-percha, a copper heart."""
    K = ramp('#3A322C')
    band(c, 1, 9, 8, 4, [K[4], K[3], K[2], K[2], K[1], K[0]])
    for x in (2, 4, 6):
        c.line(x, 13 - x // 2, x + 1, 9 - x // 2, K[4])
    c.ellipse(10.5, 6.5, 4, 4, K[2])
    c.ring(10.5, 6.5, 3.2, 2.2, STEEL[1])
    for x, y in ((10, 4), (12, 4), (13, 6), (13, 8), (11, 9), (9, 9), (8, 7), (8, 5)):
        c.set(x, y, STEEL[4])
    c.ellipse(10.5, 6.5, 2, 2, (112, 78, 44))
    c.rect(10, 6, 11, 7, COPPER[3]); c.set(10, 6, COPPER[4])
    c.outline()


# ---------------------------------------------------------------- made things filed among the metals

@icon('graphite_electrode')
def graphite_electrode(c):
    """A furnace electrode: a thick grey graphite cylinder with the threaded nipple that joins it to the next."""
    A = ramp('#5A5C64')
    c.cyl_h(1, 4, 10, 12, A)
    c.cyl_h(11, 6, 14, 10, A)
    for x in (11, 13):
        c.vline(x, 6, 10, A[0])
    c.vline(1, 5, 11, A[1]); c.vline(10, 4, 12, A[1])
    c.outline()


@icon('steel_bridge')
def steel_bridge(c):
    """A riveted steel truss bridge on two stone piers."""
    A = ramp('#9A4E3C')
    c.line(1, 10, 4, 4, A[2]); c.line(4, 4, 11, 4, A[3]); c.line(11, 4, 14, 10, A[1])
    for x in (4, 7, 8, 11):
        c.vline(x, 5, 10, A[2])
    c.line(4, 5, 7, 10, A[1]); c.line(11, 5, 8, 10, A[1])
    c.rect(0, 10, 15, 11, A[2]); c.hline(0, 15, 10, A[4]); c.hline(0, 15, 11, A[0])
    c.rect(1, 12, 3, 14, STONE[2]); c.vline(1, 12, 14, STONE[4]); c.rect(12, 12, 14, 14, STONE[2]); c.vline(14, 12, 14, STONE[0])
    c.hline(5, 10, 14, BLUE[3])
    c.outline()


@icon('steel_pipe')
def steel_pipe(c):
    """Two lengths of steel pipe, one on the other, their open ends showing the bore."""
    for y0 in (2, 8):
        x0 = 1 if y0 == 8 else 3
        c.cyl_h(x0 + 2, y0, x0 + 11, y0 + 5, STEEL)
        c.rect(x0, y0 + 1, x0 + 3, y0 + 4, STEEL[3]); c.rect(x0 + 1, y0, x0 + 2, y0 + 5, STEEL[3])
        c.set(x0 + 1, y0, STEEL[4]); c.set(x0, y0 + 1, STEEL[4])
        c.rect(x0 + 1, y0 + 1, x0 + 2, y0 + 4, DARK[0]); c.set(x0 + 2, y0 + 4, DARK[2])
        c.vline(x0 + 11, y0, y0 + 5, STEEL[1])
    c.outline()


@icon('canned_food')
def canned_food(c):
    """A soldered tin can with a paper label."""
    c.cyl_v(3, 3, 12, 13, TIN)
    c.ellipse(7.5, 3, 4.6, 1.7, TIN[3]); c.hline(5, 10, 3, TIN[1]); c.hline(5, 10, 2, TIN[4])
    for y in range(6, 12):
        for x in range(3, 13):
            col = (236, 228, 200) if y in (8, 9) and 5 <= x <= 10 else RED[2]
            c.set(x, y, mix(col, c.get(x, y), .3))
    c.hline(3, 12, 13, TIN[0]); c.hline(4, 11, 14, TIN[1])
    c.outline()


@icon('metallic_cartridge')
def metallic_cartridge(c):
    """Two brass cartridges, each with its rim and its lead bullet."""
    for x0, y0 in ((2, 1), (9, 3)):
        c.rect(x0 + 1, y0, x0 + 2, y0, LEAD[3])
        c.cyl_v(x0, y0 + 1, x0 + 3, y0 + 3, LEAD)
        c.cyl_v(x0, y0 + 4, x0 + 3, y0 + 10, BRASS)
        c.hline(x0, x0 + 3, y0 + 4, BRASS[0])
        c.hline(x0 - 1, x0 + 4, y0 + 11, BRASS[1]); c.set(x0 - 1, y0 + 11, BRASS[4])
    c.outline()


@icon('repeating_rifle')
def repeating_rifle(c):
    """A lever-action repeating rifle: walnut stock, brass receiver, a long barrel over its magazine tube, the lever loop beneath."""
    G(c, ['', '', '',
          '.............nn.',
          '..........nnnll.',
          '.......nnnlllk..',
          '.....eednllkk...',
          '...44dccbk......',
          '.44333cbk.k.....',
          '.433322.kk......',
          '.33221..........',
          '..211...........'], DARKWOOD, BRASS, DARK, oy=1)
    c.outline()


@icon('soldering_iron')
def soldering_iron(c):
    """A soldering iron: wooden handle, steel shank, a pointed copper bit, the flex trailing from the handle."""
    c.line(1, 13, 2, 15, BLACK[2]); c.line(2, 15, 5, 14, BLACK[2]); c.line(5, 14, 7, 15, BLACK[2])
    band(c, 1, 11, 5, 7, [WOOD[4], WOOD[2], WOOD[1]])
    band(c, 6, 7, 9, 4, [STEEL[4], STEEL[1]])
    band(c, 10, 3, 12, 1, [COPPER[4], COPPER[2], COPPER[1]])
    c.set(13, 1, COPPER[3]); c.set(14, 0, COPPER[4]); c.set(13, 2, COPPER[1])
    c.outline()


@icon('copper_foil')
def copper_foil(c):
    """A roll of thin copper foil, a length of it pulled out flat and mirror bright."""
    A = ramp('#E08858')
    for i in range(4):
        c.hline(5 - i, 14 - i, 11 + i, A[(4, 3, 3, 2)[i]])
    c.line(7, 11, 5, 14, WHITE[4]); c.line(11, 11, 9, 14, A[4]); c.hline(2, 11, 14, A[1])
    roll(c, 4.5, 6, 2.8, 4, 8, A, DARK[0])
    c.outline()
