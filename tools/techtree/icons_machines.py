"""Machines, devices, works and buildings: one hand-drawn 16x16 icon each (see pixel.py for the rules)."""
import math

from pixel import (BLACK, BLUE, BRASS, BRICK, CLOTH, CONCRETE, COPPER, DARK, DARKWOOD, FIRE, GLASS, GOLD, GREEN, IRON,
                   LEATHER, PAPER, PCB, RED, RUBBER, STEEL, STONE, WHITE, WOOD, icon, ramp)

WATER = ramp('#3F7FBF')
SAND = ramp('#C9B487')
HIDE = ramp('#7E4630')
ASPHALT = ramp('#4B4B52')
BEIGE = ramp('#CFC6AE')
MERCURY = ramp('#B9C0CC')
RUST = ramp('#8C4A34')


def key(*ramps, **extra):
    """Character key for Canvas.grid: 'abcde' are the five shades of the first ramp (dark to light), 'fghij' the
    second, 'klmno' the third, 'pqrst' the fourth; extra single capitals map to colours."""
    k = {}
    for R, letters in zip(ramps, ('abcde', 'fghij', 'klmno', 'pqrst')):
        for ch, col in zip(letters, R):
            k[ch] = col
    k.update(extra)
    return k


# ---- early works: wood, stone, leather, wrought iron ---------------------------------------------------------

@icon('bellows')
def bellows(c):
    """Two boards hinged at the nozzle, pleated leather between, seen from the side."""
    c.grid(["............dd..",
            "..........ddcce.",
            "........ddcchcc.",
            "......ddcchgh...",
            "....ddcchghgh...",
            "..ddcchghghgh...",
            "mmcchghghghgh...",
            "nmlhghghghghg...",
            "mlkgfgfgfgfgf...",
            ".kccccccccccccc.",
            "..bbbbbbbbbbbbb."], key(WOOD, HIDE, IRON), oy=3)
    c.outline()


@icon('soap')
def soap(c):
    c.grid(["..........nn....",
            ".........n.on...",
            ".........n..n.oo",
            "..........nn..oo",
            "...eeeeeeeeee...",
            "..eddddddddddd..",
            ".eddddddddddddc.",
            ".dccccccccccccb.",
            ".dccbbbbbbbcccb.",
            ".dccbcccccdcccb.",
            ".dccbcccccdcccb.",
            ".dccdddddddcccb.",
            ".cbbbbbbbbbbbba.",
            "..aaaaaaaaaaaa.."], key(ramp('#E3D08F'), GLASS, GLASS), oy=1)
    c.outline()


@icon('riding_tack')
def riding_tack(c):
    """A saddle from the side: low pommel, dished seat, high cantle; the lighter flap set forward, the stirrup on its leather."""
    c.grid(["............ddd.",
            "...........dcccb",
            "..dd......dccccb",
            ".dccdd..ddcccccb",
            ".dccccddccccccb.",
            ".bcccccccccccb..",
            "..bbcccccccbb...",
            "..jiiiiiihbb....",
            "..jiiiiiihg.....",
            "..jiiaiiihg.....",
            "..jiiaiiihg.....",
            "...hhahhgg......",
            "....nam.........",
            "...n...m........",
            "...mlllk........"], key(HIDE, ramp('#B98A52'), STEEL), oy=1)
    c.outline()


@icon('arsenic')
def arsenic(c):
    """Grey kidney-shaped lumps of the native metal, tarnished, with a streak of yellow orpiment."""
    A = ramp('#7E858C')
    c.ball(10.5, 9.5, 4.2, 4.2, A)
    c.ball(7, 5.5, 3.6, 3.4, A)
    c.ball(4.5, 10.5, 3.6, 3.4, A)
    c.rect(8, 12, 10, 12, '#D9B83A'); c.rect(9, 11, 11, 11, '#EBD25A')
    c.outline()


@icon('fortified_wall')
def fortified_wall(c):
    S = STONE
    c.rect(1, 3, 6, 14, S[2]); c.rect(1, 1, 2, 2, S[2]); c.rect(5, 1, 6, 2, S[2])       # the tower and its merlons
    c.rect(7, 7, 14, 14, S[2]); c.rect(8, 5, 9, 6, S[2]); c.rect(12, 5, 13, 6, S[2])    # the curtain wall
    for y in (5, 8, 11):
        c.hline(2, 5, y, S[1])
    for y in (9, 12):
        c.hline(7, 13, y, S[1])
    for x, y in ((3, 4), (4, 7), (3, 10), (4, 13), (9, 8), (12, 8), (8, 11), (13, 11), (12, 13)):
        c.set(x, y, S[1])
    c.vline(1, 1, 14, S[3]); c.set(1, 1, S[4]); c.vline(5, 1, 2, S[3]); c.vline(6, 1, 14, S[1])
    c.hline(7, 13, 7, S[3]); c.vline(8, 5, 6, S[3]); c.vline(12, 5, 6, S[3]); c.vline(14, 7, 14, S[0])
    c.vline(3, 6, 7, BLACK[0])                                                          # an arrow slit
    c.rect(10, 12, 11, 14, DARKWOOD[1]); c.hline(10, 11, 11, S[0])                      # the postern
    c.outline()


@icon('paved_road')
def paved_road(c):
    """A cut slab of a Roman road: flagstones on top, the gravel and the rubble footing showing in the cut."""
    S, G = STONE, ramp('#A88F68')
    for i in range(6):
        y, x0 = 3 + i, 5 - i
        for x in range(x0, x0 + 11):
            joint = (x - x0 + (i // 2 % 2) * 2) % 4 == 3
            c.set(x, y, S[1] if joint else S[4] if i % 2 == 0 else S[3])
    for x in range(0, 11):
        c.vline(x, 9, 10, S[0] if x % 4 == 3 else S[2])
        c.vline(x, 11, 12, G[1] if x % 3 == 1 else G[2])
        c.vline(x, 13, 14, S[0] if x % 5 == 4 else S[1])
    c.hline(0, 10, 9, S[3]); c.set(3, 9, S[0]); c.set(7, 9, S[0]); c.hline(0, 10, 11, G[3])
    for i in range(1, 6):
        x = 10 + i
        c.vline(x, 9 - i, 10 - i, S[1]); c.vline(x, 11 - i, 12 - i, G[0]); c.vline(x, 13 - i, 14 - i, S[0])
    c.outline()


@icon('stone_bridge')
def stone_bridge(c):
    c.grid([".....eeeeee.....",
            "..eeeddddddeee..",
            "eeddddddddddddee",
            "dccccccccccccccb",
            "dcb...cccc...ccb",
            "db.....cc.....cb",
            "dc.....cc.....cb",
            "dc.....cb.....cb",
            "cbWWWWWcbWWWWWcb",
            "WXWWXWWWWXWWWXWW",
            ".WWWWXWWWWWXWWW."], key(STONE, W=WATER[2], X=WATER[4]), oy=3)
    c.outline()


@icon('suction_pump')
def suction_pump(c):
    """The village pump: an iron barrel, a spout, and a long lever handle."""
    c.grid(["......nnn.......",
            ".....onmlk......",
            "......nmlkmmmm..",
            "......nmlk...ml.",
            "......nmlk....l.",
            ".....onmlk....l.",
            ".nnnnonmlk....l.",
            ".mlllonmlk....l.",
            ".ml...nmlk....k.",
            ".kk...nmlk......",
            "......nmlk......",
            ".W....nmlk......",
            ".W..onnmllk.....",
            "...onmmmlllk....",
            "...kkkkkkkkk...."], key(IRON, IRON, IRON, W=WATER[3]), oy=1)
    c.outline()


@icon('aqueduct')
def aqueduct(c):
    c.grid(["WXWWWWXWWWWXWWWW",
            "eeeeeeeeeeeeeeed",
            "dccccccccccccccb",
            "d..c..c..c..c..b",
            "d..c..c..c..c..b",
            "dddddddddddddddb",
            "dc..ccc..ccc..cb",
            "d....c....c....b",
            "d....c....c....b",
            "d....c....c....b",
            "d....c....c....b",
            "d....c....c....b",
            "d....c....c....b",
            "d....b....b....b",
            "c....b....b....a"], key(SAND, W=WATER[2], X=WATER[4]), oy=1)
    c.outline()


@icon('glass')
def glass(c):
    """A pane of window glass, its cut edge green."""
    G, E = GLASS, ramp('#5FA89A')
    c.rect(2, 1, 12, 13, G[3]); c.rect(3, 2, 11, 12, G[4])
    c.vline(13, 2, 14, E[1]); c.hline(3, 13, 14, E[1]); c.vline(12, 1, 13, G[2]); c.hline(2, 12, 13, G[2])
    c.vline(2, 1, 13, WHITE[4]); c.hline(2, 12, 1, WHITE[4])
    c.line(4, 6, 7, 3, WHITE[4]); c.line(5, 10, 10, 5, G[2]); c.line(6, 10, 10, 6, WHITE[4]); c.line(9, 11, 11, 9, G[2])
    c.outline()


@icon('litharge')
def litharge(c):
    """Orange-yellow scales of lead oxide heaped in a bone-ash cupel."""
    c.grid(["......eed.......",
            ".....eddcc......",
            "....eddcdcb.....",
            "...eddcddccb....",
            "..oddcdccdcbbm..",
            ".onnnnnnnnnnmml.",
            ".nmmmmmmmmmmllk.",
            "..mlllllllllkk..",
            "...kkkkkkkkkk..."], key(ramp('#E39A2C'), STONE, ramp('#B9B2A2')), oy=4)
    c.outline()


@icon('optical_glass')
def optical_glass(c):
    """A prism: white light in, colours out."""
    G = GLASS
    c.poly([(7, 2), (2, 13), (12, 13)], G[3])
    c.line(7, 2, 2, 13, WHITE[4]); c.line(8, 4, 12, 13, G[1]); c.hline(3, 12, 13, G[1])
    c.line(7, 6, 5, 11, G[4]); c.line(8, 7, 9, 11, G[2])
    c.hline(0, 3, 9, WHITE[4])
    c.hline(12, 15, 9, RED[3]); c.hline(12, 15, 10, '#E8D040'); c.hline(13, 15, 11, BLUE[3])
    c.outline()


@icon('air_pump')
def air_pump(c):
    """A glass receiver on a plate, the brass barrel under it, and the rack handle: a wooden-framed vacuum pump."""
    c.ball(7.5, 4.5, 4.4, 4.6, GLASS)
    c.set(5, 2, WHITE[4]); c.set(5, 3, WHITE[4])
    c.rect(2, 9, 13, 10, WOOD[2]); c.hline(2, 13, 9, WOOD[4]); c.hline(2, 13, 10, WOOD[1])
    c.rect(2, 11, 3, 15, WOOD[2]); c.vline(2, 11, 15, WOOD[3]); c.rect(12, 11, 13, 15, WOOD[1])
    c.cyl_v(6, 11, 9, 15, BRASS)
    c.hline(10, 11, 13, IRON[2]); c.hline(14, 15, 13, IRON[3]); c.vline(15, 11, 13, DARKWOOD[2])
    c.outline()


@icon('canal')
def canal(c):
    """A cut straight to the horizon between stone banks, a barge on it."""
    W = WATER
    for y in range(1, 16):
        hw = 1.4 + (y - 1) * .34
        xl = int(round(7.5 - hw)); xr = 15 - xl
        g = 1 if y < 6 else 2
        c.hline(xl - 1 - g, xl - 2, y, GREEN[3]); c.hline(xr + 2, xr + 1 + g, y, GREEN[1])
        c.set(xl - 1, y, STONE[4]); c.set(xr + 1, y, STONE[1])
        c.hline(xl, xr, y, W[2]); c.set(xl, y, W[1])
    c.hline(8, 9, 4, W[4]); c.hline(4, 5, 12, W[4]); c.hline(10, 12, 14, W[4]); c.hline(9, 10, 6, W[4])
    c.rect(6, 8, 9, 12, DARKWOOD[2]); c.hline(7, 8, 7, DARKWOOD[2]); c.vline(6, 8, 12, DARKWOOD[4]); c.vline(9, 8, 12, DARKWOOD[0])
    c.rect(7, 9, 8, 11, RED[2]); c.hline(7, 8, 9, RED[4])
    c.outline()


@icon('reclaimed_farmland')
def reclaimed_farmland(c):
    """A polder plot: drained ground under crop, cut by its drainage ditches."""
    E, W, Y = ramp('#6A4A30'), WATER, ramp('#C9A648')

    def inside(x, y, dy):
        return abs((x - 7.5) / 8) + abs((y - 6.5 - dy) / 4.6) <= 1
    for y in range(16):
        for x in range(16):
            if inside(x, y, 3) or inside(x, y, 2) or inside(x, y, 1):
                c.set(x, y, E[2] if x < 8 else E[1])
    for y in range(16):
        for x in range(16):
            if inside(x, y, 0):
                u, v = (x - 7.5) / 8, (y - 6.5) / 4.6
                a, b = u + v, u - v
                if abs(b) < .15 or abs(a + .1) < .14:
                    c.set(x, y, W[3] if abs(b) < .15 else W[2])
                elif b > 0:
                    c.set(x, y, GREEN[3] if int((a + 2) * 4.5) % 2 else GREEN[2])
                else:
                    c.set(x, y, Y[3] if int((a + 2) * 4.5) % 2 else Y[2])
    c.outline()


@icon('asphalt_road')
def asphalt_road(c):
    A = ASPHALT
    for y in range(1, 16):
        hw = 1.6 + (y - 1) * .39
        xl = int(round(7.5 - hw)); xr = 15 - xl
        c.hline(xl, xr, y, A[2])
        if y > 8:
            c.hline(xl + 2, xl + 3, y, A[3])
        c.set(xl, y, CONCRETE[4]); c.set(xr, y, CONCRETE[1])
    for y in (3, 4, 7, 8, 9, 12, 13, 14):
        c.hline(7, 8, y, '#F1E9C8')
    c.outline()


@icon('diagnostic_instruments')
def diagnostic_instruments(c):
    """A binaural stethoscope."""
    c.grid(["..n.......n.....",
            ".m.........m....",
            ".m.........m....",
            ".m.........l....",
            "..m.......l.....",
            "...m.....l......",
            "....m...l.......",
            ".....dcc........",
            "......c....nnn..",
            "......c...nmmml.",
            "......c...nmoll.",
            "......cc..mlllk.",
            ".......cc..ckk..",
            "........cccc...."], key(ramp('#5A4A44'), RUBBER, STEEL), ox=1, oy=1)
    c.outline()


@icon('high_vacuum_pump')
def high_vacuum_pump(c):
    """A mercury fall pump on a retort stand: funnel, fall tube with its slugs of mercury, the bulb being emptied, the catch flask."""
    c.grid([".edddddddc...n..",
            "..ejjjjic....m..",
            "...ejjic.....m..",
            "....eic.mmmmmm..",
            "....ed.......m..",
            "....ei..edc..m..",
            "....edddedcb.m..",
            "....ei..dcb..m..",
            "....ed.......m..",
            "....ei.mmmmmmm..",
            "...edic......m..",
            "..eddidc.....m..",
            ".edjjjjic....l..",
            ".djjjjiihb...l..",
            ".qssssssssssssr.",
            ".pqqqqqqqqqqqqp."], key(GLASS, MERCURY, IRON, DARKWOOD))
    c.outline()


@icon('mechanical_calculator')
def mechanical_calculator(c):
    """A pinwheel calculator: a black case, the result windows, the setting slots with brass levers, a crank."""
    B = BLACK
    c.rect(1, 4, 12, 13, B[2]); c.hline(1, 12, 4, B[4]); c.vline(1, 4, 13, B[3]); c.hline(1, 12, 13, B[0]); c.vline(12, 5, 13, B[1])
    c.rect(3, 5, 10, 6, PAPER[3])
    for x in (4, 6, 8, 10):
        c.vline(x, 5, 6, PAPER[1])
    for x, y in ((3, 9), (5, 11), (7, 8), (9, 10)):
        c.vline(x, 8, 12, B[0]); c.set(x, y, BRASS[4]); c.set(x + 1, y, BRASS[2])
    c.rect(13, 9, 14, 9, IRON[2]); c.vline(14, 5, 9, IRON[3]); c.rect(13, 2, 15, 4, WOOD[2]); c.hline(13, 15, 2, WOOD[4])
    c.rect(2, 14, 3, 14, BRASS[1]); c.rect(10, 14, 11, 14, BRASS[1])
    c.outline()


@icon('sewer_system')
def sewer_system(c):
    """The mouth of a brick culvert, a trickle running out of it."""
    B, S = BRICK, ramp('#6E8A52')
    c.rect(1, 1, 14, 14, B[2])
    for y in range(1, 15):
        if y % 3 == 0:
            c.hline(1, 14, y, B[0])
        else:
            for x in range(1 + (y // 3 % 2) * 2, 15, 4):
                c.set(x, y, B[1])
    c.hline(1, 14, 1, B[4]); c.vline(1, 1, 14, B[3]); c.vline(14, 1, 14, B[1])
    for y in range(16):
        for x in range(16):
            if (x - 7.5) ** 2 + (y - 7.5) ** 2 <= 5.6 ** 2:
                c.set(x, y, STONE[4] if x + y < 12 else STONE[1] if x + y > 18 else STONE[3])
    c.ellipse(7.5, 7.5, 3.9, 3.9, '#17141C')
    c.rect(5, 10, 10, 10, S[1]); c.rect(6, 11, 9, 11, S[2]); c.rect(6, 12, 9, 15, S[2]); c.vline(7, 11, 15, S[4]); c.vline(9, 12, 15, S[1])
    c.outline()


# ---- the electrical age ---------------------------------------------------------------------------------------------

@icon('dynamite')
def dynamite(c):
    for x0 in (2, 6, 10):
        c.cyl_v(x0, 5, x0 + 3, 14, RED)
        c.hline(x0, x0 + 3, 4, CLOTH[2]); c.set(x0, 4, CLOTH[4])
    c.rect(2, 8, 13, 10, PAPER[2]); c.hline(2, 13, 8, PAPER[4]); c.hline(2, 13, 10, PAPER[0]); c.vline(13, 8, 10, PAPER[0])
    c.dots([(8, 3), (8, 2), (9, 1), (10, 1)], BLACK[1])
    c.dots([(11, 1), (13, 1), (12, 0), (12, 2)], FIRE[3]); c.set(12, 1, '#FFF6C0')
    c.outline()


@icon('electromagnet')
def electromagnet(c):
    """A horseshoe of soft iron with a copper winding on each leg."""
    c.grid(["....onnnnnnm....",
            "..onnmmmmmmmml..",
            "..nmmlkkkkmmlk..",
            "..nml......mlk..",
            ".hiihg....hiihg.",
            ".ghhgf....ghhgf.",
            ".hiihg....hiihg.",
            ".ghhgf....ghhgf.",
            ".hiihg....hiihg.",
            ".ghhgf....ghhgf.",
            ".hiihg....hiihg.",
            "..nml......mlk..",
            "..nml......mlk..",
            "..mlk......lkk.."], key(COPPER, COPPER, IRON), oy=1)
    c.outline()


@icon('reinforced_concrete')
def reinforced_concrete(c):
    """A cast block with the bar cage standing out of its top."""
    C = CONCRETE
    c.iso_box(1, 9, 10, 6, 3, C)
    c.dots([(3, 11), (7, 13), (5, 12), (8, 11), (2, 13)], C[1])
    for x in (4, 7, 10):
        c.vline(x, 1, 7, RUST[2]); c.set(x, 1, RUST[4])
    c.hline(3, 11, 3, RUST[3]); c.hline(3, 11, 5, RUST[1])
    c.outline()


@icon('relay')
def relay(c):
    """A telegraph relay: a copper coil lying between its cheeks on a wooden base, the armature, brass terminals."""
    c.rect(1, 12, 14, 14, WOOD[2]); c.hline(1, 14, 12, WOOD[4]); c.hline(1, 14, 14, WOOD[0])
    c.cyl_h(4, 5, 9, 10, COPPER)
    for x in (5, 7, 9):
        c.vline(x, 7, 10, COPPER[1]); c.vline(x, 5, 5, COPPER[2])
    c.rect(3, 4, 3, 11, BLACK[2]); c.set(3, 4, BLACK[4]); c.rect(10, 4, 10, 11, BLACK[2]); c.set(10, 4, BLACK[4])
    c.rect(11, 7, 11, 8, IRON[3])
    c.rect(12, 3, 12, 11, STEEL[3]); c.set(12, 3, STEEL[4]); c.set(12, 11, STEEL[1])
    c.rect(14, 2, 14, 11, BRASS[2]); c.set(14, 2, BRASS[4]); c.set(13, 4, BRASS[4])
    c.rect(1, 8, 2, 11, BRASS[2]); c.hline(1, 2, 8, BRASS[4]); c.hline(1, 2, 10, BRASS[0])
    c.outline()


@icon('autoclave')
def autoclave(c):
    """An upright pressure vessel: a bolted lid, a gauge and a safety valve, on legs."""
    S = COPPER
    c.cyl_v(3, 6, 12, 13, S)
    c.hline(4, 11, 14, S[0])
    c.hline(3, 12, 10, S[1])
    c.rect(2, 4, 13, 5, IRON[2]); c.hline(2, 13, 4, IRON[4]); c.hline(2, 13, 5, IRON[1])
    for x in (3, 6, 9, 12):
        c.set(x, 4, DARK[0])
    c.cyl_v(4, 3, 11, 3, S); c.hline(6, 9, 2, S[3])
    c.rect(9, 0, 11, 2, WHITE[3]); c.set(10, 1, RED[2])
    c.rect(5, 0, 5, 1, BRASS[3])
    c.rect(3, 14, 4, 15, DARK[1]); c.rect(11, 14, 12, 15, DARK[1])
    c.outline()


@icon('resistor')
def resistor(c):
    B = ramp('#C49A5E')
    c.cyl_h(4, 5, 11, 10, B)
    c.cyl_h(3, 4, 4, 11, B); c.cyl_h(11, 4, 12, 11, B)
    for x, col in ((6, RED), (8, ramp('#7A3FA0')), (10, ramp('#3A66B8'))):
        c.vline(x, 5, 10, col[2]); c.set(x, 6, col[4]); c.set(x, 10, col[0])
    c.hline(1, 2, 7, STEEL[3]); c.hline(13, 14, 7, STEEL[3]); c.vline(1, 8, 14, STEEL[3]); c.vline(14, 8, 14, STEEL[1])
    c.outline()


@icon('suspension_bridge')
def suspension_bridge(c):
    T = ramp('#B5482F')
    c.rect(0, 14, 15, 15, WATER[2]); c.hline(1, 3, 14, WATER[4]); c.hline(7, 9, 15, WATER[4]); c.hline(12, 14, 14, WATER[4])
    pts = [(0, 5), (2, 1), (3, 1), (4, 3), (5, 5), (6, 6), (7, 7), (8, 7), (9, 6), (10, 5), (11, 3), (12, 1), (13, 1), (15, 5)]
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        c.line(x0, y0, x1, y1, T[3])
    c.rect(0, 10, 15, 11, T[2]); c.hline(0, 15, 10, T[4]); c.hline(0, 15, 11, T[0])
    for x in (2, 12):
        c.rect(x, 0, x + 1, 12, T[2]); c.vline(x, 0, 12, T[3]); c.vline(x + 1, 0, 12, T[1])
        c.rect(x - 1, 12, x + 2, 13, CONCRETE[2]); c.hline(x - 1, x + 2, 12, CONCRETE[4])
    c.outline()


@icon('telegraph_line')
def telegraph_line(c):
    c.rect(7, 1, 8, 15, WOOD[2]); c.vline(7, 1, 15, WOOD[4]); c.vline(8, 1, 15, WOOD[1])
    c.rect(3, 3, 12, 4, DARKWOOD[2]); c.hline(3, 12, 3, DARKWOOD[4])
    c.rect(4, 8, 11, 9, DARKWOOD[2]); c.hline(4, 11, 8, DARKWOOD[4])
    for x in (3, 5, 10, 12):
        c.vline(x, 1, 2, GLASS[3])
    for x in (4, 11):
        c.vline(x, 6, 7, GLASS[3])
    c.outline()
    w = (38, 36, 46)                                    # the wires go on after the outline so they stay one pixel thin
    c.line(2, 1, 0, 2, w); c.line(13, 1, 15, 2, w); c.line(4, 1, 4, 1, w); c.line(11, 1, 11, 1, w)
    c.line(3, 6, 0, 8, w); c.line(12, 6, 15, 8, w)


@icon('telephone')
def telephone(c):
    """A candlestick telephone: brass stem and foot, black mouthpiece, the receiver on its hook."""
    c.grid([".......ddd......",
            "......dcccb.....",
            "..dd..dccbb.....",
            ".dccb..jib......",
            ".dcbbihjig......",
            ".dcb...jig......",
            ".dcb...jig......",
            ".dcb...jig......",
            ".dcb...jig......",
            "edccb..jig......",
            "dcccb..jig......",
            ".bbb..jjigg.....",
            "....jjiihhgg....",
            "...jiiihhhggf...",
            "...gggggggggf..."], key(ramp('#3E3E48'), BRASS), ox=1, oy=1)
    c.outline()


@icon('compressor')
def compressor(c):
    """A red air receiver lying on its side, the motor and the finned pump head mounted on top."""
    c.cyl_h(1, 8, 14, 13, RED)
    for x, y in ((1, 8), (1, 13), (14, 8), (14, 13)):
        c.set(x, y, None)
    c.vline(4, 8, 13, RED[1]); c.vline(11, 8, 13, RED[1])
    c.cyl_h(2, 4, 6, 7, STEEL); c.vline(2, 4, 7, DARK[2])
    c.rect(9, 2, 12, 7, DARK[2]); c.hline(9, 12, 2, DARK[4]); c.hline(9, 12, 4, DARK[4]); c.hline(9, 12, 6, DARK[4]); c.vline(12, 2, 7, DARK[0])
    c.rect(7, 5, 8, 6, BLACK[1])
    c.vline(13, 5, 7, COPPER[2]); c.set(13, 4, COPPER[3])
    c.rect(2, 14, 4, 15, BLACK[2]); c.set(2, 14, BLACK[4]); c.rect(11, 14, 12, 15, DARK[1])
    c.outline()


@icon('culture_plates')
def culture_plates(c):
    """A Petri dish of amber agar streaked with colonies."""
    A = ramp('#D9B25E')
    c.ellipse(7.5, 8.6, 7, 5.6, GLASS[1])
    c.ellipse(7.5, 7.6, 7, 5.2, GLASS[4])
    c.ellipse(7.5, 7.8, 6, 4.2, A[2])
    c.hline(4, 9, 4, A[3]); c.hline(3, 6, 5, A[3])
    for x0, y0, x1, y1 in ((3, 7, 4, 8), (6, 6, 7, 6), (9, 5, 10, 6), (6, 9, 8, 10), (10, 8, 11, 9)):
        c.rect(x0, y0, x1, y1, '#F6F0DC')
    c.set(7, 10, '#C9BE9A'); c.set(11, 9, '#C9BE9A'); c.set(4, 8, '#C9BE9A')
    c.outline()


@icon('elevator')
def elevator(c):
    """A lift car in its guide rails, hung from the sheave, the lattice gate closed."""
    c.vline(1, 0, 15, IRON[3]); c.vline(14, 0, 15, IRON[1])
    c.rect(6, 0, 9, 2, IRON[2]); c.hline(6, 9, 0, IRON[4]); c.rect(7, 1, 8, 1, DARK[0])
    c.vline(7, 3, 4, BLACK[1]); c.vline(8, 3, 4, BLACK[3])
    c.box(3, 5, 12, 14, WOOD)
    c.rect(5, 7, 10, 13, '#F5DC8C')
    for x in (5, 7, 9):
        c.vline(x, 7, 13, BRASS[1])
    c.hline(5, 10, 10, BRASS[1])
    c.rect(7, 6, 8, 6, RED[3])
    c.outline()


@icon('steam_turbine')
def steam_turbine(c):
    """The rotor out of its casing: rows of blades growing along the shaft, between two bearing pedestals."""
    P = ramp('#3E5A78')
    c.cyl_h(0, 7, 15, 8, STEEL)
    for x, h in ((3, 2), (5, 3), (7, 4), (9, 5), (11, 6)):
        c.cyl_h(x, 8 - h, x, 7 + h, STEEL)
        c.cyl_h(x + 1, 9 - h, x + 1, 6 + h, DARK)
    c.rect(0, 6, 1, 14, P[2]); c.vline(0, 6, 14, P[4]); c.rect(14, 6, 15, 14, P[1]); c.vline(14, 6, 14, P[3])
    c.rect(0, 7, 1, 8, BRASS[2]); c.rect(14, 7, 15, 8, BRASS[2])
    c.outline()


@icon('telephone_network')
def telephone_network(c):
    """An exchange switchboard: a field of jacks, and the cords plugged across it."""
    c.box(1, 1, 14, 14, DARKWOOD)
    c.rect(2, 2, 13, 8, BLACK[1])
    for y in (3, 5, 7):
        for x in (3, 5, 7, 9, 11):
            c.set(x, y, BRASS[2])
    c.set(7, 3, '#FFE27A'); c.set(11, 7, '#FFE27A')
    c.rect(1, 10, 14, 11, WOOD[2]); c.hline(1, 14, 10, WOOD[4])
    c.dots([(4, 9), (4, 8), (4, 7), (5, 6), (5, 5)], RED[3])
    c.dots([(10, 9), (10, 8), (10, 7), (10, 6), (9, 5)], GREEN[3])
    c.dots([(7, 9), (8, 8), (8, 7), (9, 6), (10, 5), (11, 4), (11, 3)], '#E8E0C8')
    c.rect(3, 12, 4, 13, BRASS[2]); c.rect(7, 12, 8, 13, BRASS[2]); c.rect(11, 12, 12, 13, BRASS[2])
    c.outline()


@icon('wind_tunnel')
def wind_tunnel(c):
    """A bell-mouthed duct narrowing to a glazed working section with a model in it, the fan at the far end."""
    S = STEEL
    c.poly([(0, 2), (5, 5), (10, 5), (15, 2), (15, 12), (10, 9), (5, 9), (0, 12)], S[2])
    c.line(0, 2, 5, 5, S[4]); c.hline(5, 10, 5, S[4]); c.line(10, 5, 15, 2, S[4])
    c.line(0, 12, 5, 9, S[0]); c.hline(5, 10, 9, S[0]); c.line(10, 9, 15, 12, S[0])
    c.line(1, 10, 4, 8, S[1]); c.line(11, 8, 14, 10, S[1])
    c.vline(3, 5, 9, S[1]); c.vline(12, 5, 9, S[1])
    c.rect(6, 6, 9, 8, GLASS[4]); c.hline(6, 9, 7, RED[2]); c.set(8, 6, RED[2])
    c.vline(0, 3, 11, DARK[1]); c.vline(15, 3, 11, DARK[0]); c.vline(14, 5, 9, DARK[2])
    c.vline(5, 10, 14, IRON[3]); c.vline(10, 10, 14, IRON[1]); c.hline(4, 6, 14, IRON[2]); c.hline(9, 11, 14, IRON[1])
    c.outline()


@icon('high_rise_building')
def high_rise_building(c):
    B, G = ramp('#C6B592'), ramp('#35506E')
    c.rect(3, 3, 9, 15, B[3]); c.rect(10, 3, 12, 15, B[1])
    c.rect(5, 1, 8, 2, B[3]); c.rect(9, 1, 10, 2, B[1]); c.vline(7, 0, 0, STEEL[3])
    c.hline(3, 9, 3, B[4]); c.hline(5, 8, 1, B[4]); c.vline(3, 3, 15, B[4])
    for y in range(5, 15, 2):
        for x in (4, 6, 8):
            c.set(x, y, G[2])
        c.set(11, y, G[0])
    c.set(6, 7, '#FFE27A'); c.set(4, 11, '#FFE27A'); c.set(8, 9, '#FFE27A')
    c.rect(6, 14, 6, 15, DARKWOOD[1])
    c.outline()


@icon('pneumatic_drill')
def pneumatic_drill(c):
    """A rock drill: T handle, barrel, chisel steel, and the stub of its air hose."""
    c.rect(3, 1, 10, 2, BLACK[2]); c.hline(3, 10, 1, BLACK[4])
    c.rect(6, 3, 7, 3, STEEL[1])
    c.cyl_v(5, 4, 8, 10, STEEL); c.hline(5, 8, 6, DARK[1]); c.hline(5, 8, 9, DARK[1])
    c.rect(5, 11, 8, 11, DARK[2]); c.set(5, 11, DARK[4])
    c.rect(6, 12, 7, 14, IRON[2]); c.vline(6, 12, 14, IRON[4]); c.set(6, 15, IRON[2])
    c.dots([(9, 5), (10, 5), (11, 6), (12, 7), (13, 8), (14, 8), (15, 7)], ramp('#9A3F2C')[2])
    c.outline()


@icon('railway')
def railway(c):
    """Rails and sleepers on their ballast, running away to the horizon."""
    rows = []
    for y in range(1, 16):
        hw = 1.5 + (y - 1) / 14 * 4.5
        xl = int(round(7.5 - hw)); rows.append((y, xl, 15 - xl))
        c.hline(xl - 2, 15 - xl + 2, y, STONE[1] if y % 2 else STONE[2])
    for y, xl, xr in rows:
        if y in (2, 4, 7, 10, 11, 14, 15):
            c.hline(xl - 1, xr + 1, y, DARKWOOD[1] if y in (11, 15) else DARKWOOD[3])
    for y, xl, xr in rows:
        c.set(xl, y, STEEL[4]); c.set(xr, y, STEEL[3])
    c.outline()


@icon('refrigeration_unit')
def refrigeration_unit(c):
    """A cabinet refrigerator on legs with its coil-wrapped compressor drum on top."""
    W = WHITE
    c.rect(3, 5, 12, 13, W[2]); c.rect(3, 5, 9, 13, W[3]); c.vline(3, 5, 13, W[4]); c.hline(3, 12, 5, W[4])
    c.vline(12, 5, 13, W[0]); c.hline(3, 12, 13, W[1]); c.vline(10, 6, 12, W[1])
    c.vline(9, 8, 10, DARK[2]); c.set(4, 7, STEEL[1]); c.set(4, 11, STEEL[1])
    c.rect(3, 14, 4, 15, W[1]); c.rect(11, 14, 12, 15, W[0])
    c.cyl_v(5, 1, 10, 4, W); c.hline(5, 10, 2, DARK[3]); c.hline(5, 10, 4, DARK[3]); c.hline(6, 9, 0, W[3])
    c.outline()


@icon('internal_combustion_engine')
def internal_combustion_engine(c):
    """A four-cylinder engine: plugs along the head, a painted block, the exhaust manifold, the sump and the flywheel."""
    P = ramp('#3F6B4C')
    c.box(2, 6, 10, 12, P)
    c.rect(2, 4, 10, 5, IRON[2]); c.hline(2, 10, 4, IRON[4]); c.hline(2, 10, 5, IRON[1])
    for x in (3, 5, 7, 9):
        c.vline(x, 2, 3, WHITE[3]); c.set(x, 1, DARK[1])
        c.set(x, 8, RUST[2])
    c.hline(0, 9, 9, RUST[3]); c.hline(0, 9, 10, RUST[1]); c.vline(0, 9, 12, RUST[2])
    c.rect(3, 13, 9, 14, DARK[1]); c.hline(3, 9, 13, DARK[3])
    c.ellipse(13, 8.5, 2.4, 5, DARK[2]); c.vline(11, 6, 11, DARK[4]); c.vline(15, 6, 11, DARK[0])
    c.rect(12, 8, 13, 9, STEEL[3]); c.set(12, 8, STEEL[4])
    c.outline()


@icon('tunnel')
def tunnel(c):
    """A stone portal in a green hillside, the rails coming out of the dark."""
    G = GREEN
    for y in range(1, 15):
        for x in range(16):
            if ((x - 7.5) / 7.9) ** 2 + ((y - 14) / 12.5) ** 2 <= 1:
                c.set(x, y, G[3] if x + y < 11 else G[1] if x - y > 2 else G[2])
    c.ellipse(7.5, 9.5, 4.7, 5, STONE[3]); c.rect(3, 9, 12, 14, STONE[3])
    c.vline(12, 9, 14, STONE[1]); c.vline(3, 9, 14, STONE[4]); c.set(7, 5, STONE[1]); c.set(8, 5, STONE[1]); c.set(4, 8, STONE[1]); c.set(11, 8, STONE[1])
    c.ellipse(7.5, 10, 3.1, 3.6, '#15131A'); c.rect(5, 10, 10, 14, '#15131A')
    c.hline(5, 10, 14, STONE[0]); c.vline(6, 12, 14, STEEL[2]); c.vline(9, 12, 14, STEEL[2])
    c.outline()


@icon('arc_welder')
def arc_welder(c):
    """A welding set on wheels, and the electrode in its holder striking an arc."""
    c.box(1, 4, 9, 12, BLUE)
    c.hline(3, 7, 2, DARK[3]); c.set(3, 3, DARK[2]); c.set(7, 3, DARK[2])
    for y in (6, 8, 10):
        c.hline(2, 4, y, BLUE[0])
    c.rect(6, 6, 8, 8, WHITE[3]); c.set(7, 7, BLACK[1])
    c.set(6, 10, BRASS[3]); c.set(8, 10, BRASS[3])
    c.rect(1, 13, 3, 14, BLACK[2]); c.rect(7, 13, 9, 14, BLACK[2])
    c.dots([(10, 5), (11, 4), (11, 3)], BLACK[1])
    c.rect(12, 1, 14, 4, RED[2]); c.vline(12, 1, 4, RED[4]); c.vline(14, 1, 4, RED[0])
    c.vline(13, 5, 10, STEEL[3])
    c.dots([(12, 12), (14, 12), (13, 13), (11, 13), (15, 13)], '#8FD8FF'); c.set(13, 11, '#FFFFFF'); c.set(13, 12, '#FFFFFF')
    c.outline()


@icon('rare_earth_magnet')
def rare_earth_magnet(c):
    """A stack of bright nickel-plated discs, steel balls clinging to it."""
    N = ramp('#C4CAD4')
    c.cyl_v(3, 4, 11, 12, N)
    c.ellipse(7, 12.4, 4.4, 1.6, N[1]); c.hline(4, 6, 13, N[2])
    c.ellipse(7, 3.6, 4.4, 1.8, N[4]); c.hline(5, 9, 5, N[3])
    c.hline(3, 11, 7, N[0]); c.hline(3, 11, 10, N[0])
    c.ball(13.4, 5.5, 1.9, 1.9, STEEL); c.ball(13.4, 10, 1.9, 1.9, STEEL)
    c.outline()


@icon('aero_engine')
def aero_engine(c):
    """A radial engine from the front: finned cylinders round the crankcase, the propeller across it."""
    for y in range(16):
        for x in range(16):
            dx, dy = x - 7.5, y - 7.5
            r = math.hypot(dx, dy)
            if 2.2 < r <= 7.3:
                a = math.atan2(dy, dx)
                for k in range(6):
                    ak = math.pi / 6 + k * math.pi / 3
                    if abs((a - ak + math.pi) % (2 * math.pi) - math.pi) * r < 1.3:
                        c.set(x, y, IRON[3] if r > 6.2 else DARK[3] if int(r) % 2 else DARK[1])
    c.ball(7.5, 7.5, 3.2, 3.2, STEEL)
    c.hline(0, 6, 7, WOOD[4]); c.hline(1, 6, 8, WOOD[2]); c.hline(9, 14, 7, WOOD[3]); c.hline(9, 15, 8, WOOD[1])
    c.rect(7, 7, 8, 8, BRASS[2]); c.set(7, 7, BRASS[4])
    c.outline()


@icon('capacitor')
def capacitor(c):
    """A can capacitor: a blue sleeve with its polarity stripe, two legs."""
    B = ramp('#2D4F9A')
    c.cyl_v(4, 2, 11, 10, B)
    c.hline(5, 10, 1, STEEL[4]); c.hline(4, 11, 2, STEEL[2]); c.hline(6, 9, 2, STEEL[1])
    c.rect(8, 3, 9, 10, WHITE[2]); c.hline(8, 9, 5, B[0]); c.hline(8, 9, 8, B[0])
    c.hline(4, 11, 10, BLACK[2])
    c.vline(6, 11, 15, STEEL[3]); c.vline(9, 11, 14, STEEL[2])
    c.outline()


@icon('welding_torch')
def welding_torch(c):
    """An oxy-fuel torch: knurled brass handle, the two gas valves and hoses, a copper neck, a blue flame."""
    c.grid(["..............XX",
            ".............XWX",
            "............iWX.",
            "...........ih...",
            "..........ihg...",
            ".........ihg....",
            "........ihg.....",
            ".RR.GG.ihg......",
            ".RQ.GH.dc.......",
            "Reddddddcb......",
            "Kdcbcbcbcb......",
            "Gcbbbbbbba......"], key(BRASS, COPPER, R=RED[2], Q=RED[0], G=GREEN[2], H=GREEN[0], K=BLACK[0], X='#4E9CFF', W='#DDF2FF'), oy=2)
    c.outline()


@icon('cooling_assembly')
def cooling_assembly(c):
    """A fan clipped over a finned aluminium heat sink on its copper base."""
    A = ramp('#B8BEC8')
    for x in range(1, 15):
        c.vline(x, 10, 14, A[4] if x % 2 == 1 else A[0])
    c.rect(4, 15, 11, 15, COPPER[2])
    c.rect(3, 0, 12, 9, BLACK[2]); c.hline(3, 12, 0, BLACK[4]); c.vline(3, 0, 9, BLACK[3]); c.hline(3, 12, 9, BLACK[0])
    for y in range(1, 9):
        for x in range(4, 12):
            dx, dy = x - 7.5, y - 4.5
            r = math.hypot(dx, dy)
            if r <= 4.1:
                blade = (math.atan2(dy, dx) + r * .45) % (math.pi / 2) < .8
                c.set(x, y, A[3] if r < 1.2 else A[2] if blade else '#15151B')
    c.outline()


@icon('hypodermic_syringe')
def hypodermic_syringe(c):
    L = ramp('#E8C85A')
    for y in range(16):
        for x in range(16):
            s, t = x + y, x - y
            if 14 <= s <= 16 and -4 <= t <= 6:
                c.set(x, y, (L[2] if t <= 2 else BLACK[2] if t <= 4 else GLASS[4]) if s == 15 else WHITE[4] if s == 14 else GLASS[1])
            elif 12 <= s <= 18 and 7 <= t <= 8:
                c.set(x, y, STEEL[3])
            elif s == 15 and 9 <= t <= 11:
                c.set(x, y, STEEL[2])
            elif 13 <= s <= 17 and 12 <= t <= 13:
                c.set(x, y, STEEL[3])
            elif s == 15 and t == -5:
                c.set(x, y, BRASS[2])
            elif s == 15 and -13 <= t <= -6:
                c.set(x, y, STEEL[4])
    c.outline()


@icon('reduction_camera')
def reduction_camera(c):
    """A process camera on its bench: lit copyboard, lens, long bellows, plate back."""
    c.rect(0, 12, 15, 13, STEEL[2]); c.hline(0, 15, 12, STEEL[4]); c.hline(0, 15, 13, STEEL[0])
    c.rect(1, 14, 2, 15, DARK[1]); c.rect(13, 14, 14, 15, DARK[1])
    c.rect(0, 2, 1, 11, WHITE[3]); c.vline(1, 3, 10, '#FFF2B0'); c.rect(1, 5, 1, 6, BLACK[1]); c.set(1, 8, BLACK[1])
    c.box(11, 3, 14, 11, DARK)
    for i, x in enumerate(range(6, 11)):
        h = int(round(1 + i * .8))
        c.vline(x, 7 - h, 7 + h, BLACK[3] if i % 2 == 0 else BLACK[0])
    c.rect(4, 6, 5, 8, BRASS[2]); c.vline(4, 6, 8, BRASS[4]); c.set(3, 7, GLASS[3])
    c.vline(5, 9, 11, DARK[2])
    c.outline()


@icon('wood_pulp')
def wood_pulp(c):
    """A wired bale of pulp sheets."""
    P = ramp('#D6C29A')
    c.iso_box(1, 6, 10, 8, 3, P)
    for y in (8, 10, 12):
        c.hline(1, 10, y, P[1])
        for i in range(1, 4):
            c.set(10 + i, y - i, P[0])
    for x in (3, 8):
        c.vline(x, 6, 13, IRON[1])
        for i in range(1, 4):
            c.set(x + i, 6 - i, IRON[2])
    c.outline()


@icon('oscilloscope')
def oscilloscope(c):
    c.box(1, 3, 14, 13, BEIGE)
    c.hline(4, 11, 1, DARK[2]); c.set(4, 2, DARK[2]); c.set(11, 2, DARK[2])
    c.rect(2, 4, 9, 12, DARK[0]); c.rect(3, 5, 8, 11, '#0E3320')
    c.dots([(3, 8), (4, 6), (5, 6), (6, 8), (7, 10), (8, 10)], '#6CFF7A'); c.dots([(4, 7), (6, 9), (5, 7), (8, 9)], '#2FA84A')
    c.rect(11, 5, 12, 6, BLACK[2]); c.set(11, 5, BLACK[4]); c.rect(11, 8, 12, 9, BLACK[2]); c.set(11, 8, BLACK[4])
    c.set(11, 11, RED[3]); c.set(12, 11, BRASS[3])
    c.rect(2, 14, 3, 14, BLACK[1]); c.rect(12, 14, 13, 14, BLACK[1])
    c.outline()


@icon('radio_set')
def radio_set(c):
    """A cathedral wireless set: an arched wooden cabinet, the speaker cloth, a lit dial and two knobs."""
    W = WOOD
    for y in range(1, 15):
        for x in range(1, 15):
            if y >= 7 or ((x - 7.5) / 6.6) ** 2 + ((y - 7) / 6.2) ** 2 <= 1:
                c.set(x, y, W[3] if x + y < 9 else W[1] if x > 12 or y == 14 else W[2])
    for y in range(3, 9):
        for x in range(4, 12):
            if y >= 6 or ((x - 7.5) / 3.6) ** 2 + ((y - 6) / 3.2) ** 2 <= 1:
                c.set(x, y, DARKWOOD[0] if x % 2 == 0 else CLOTH[1])
    c.rect(6, 10, 9, 11, '#F6DC8A'); c.hline(6, 9, 10, '#FFF4C4'); c.set(8, 11, RED[2])
    c.rect(3, 11, 4, 12, BLACK[2]); c.set(3, 11, BLACK[4]); c.rect(11, 11, 12, 12, BLACK[2]); c.set(11, 11, BLACK[4])
    c.outline()


@icon('relay_computer')
def relay_computer(c):
    """An open frame racked full of relays."""
    c.box(1, 1, 13, 13, STEEL)
    c.rect(2, 2, 12, 12, '#1C1C24')
    for y0 in (2, 5, 8, 11):
        for x0 in (2, 5, 8, 11):
            c.hline(x0, x0 + 1, y0, PAPER[3]); c.set(x0, y0 + 1, COPPER[3]); c.set(x0 + 1, y0 + 1, COPPER[1])
    c.rect(1, 14, 2, 15, STEEL[1]); c.rect(12, 14, 13, 15, STEEL[0])
    c.vline(15, 3, 11, PAPER[3]); c.dots([(15, 4), (15, 7), (15, 9)], PAPER[0])
    c.outline()


@icon('x_ray_machine')
def x_ray_machine(c):
    """A fluoroscope screen showing a chest, on its stand, the tube glowing above."""
    F, bone = ramp('#22304E'), '#DDE8F4'
    c.box(1, 3, 10, 14, DARK)
    c.rect(2, 4, 9, 13, F[1])
    c.rect(5, 5, 6, 12, bone)
    for y in (6, 8, 10):
        c.hline(3, 8, y, bone)
    c.dots([(3, 7), (8, 7), (3, 9), (8, 9), (3, 11), (8, 11)], '#9FB2CC')
    c.cyl_v(12, 5, 13, 13, STEEL); c.rect(11, 8, 11, 9, IRON[1]); c.rect(10, 14, 15, 15, DARK[2]); c.hline(10, 15, 14, DARK[4])
    c.ball(12.5, 2.2, 2.3, 2.3, ramp('#A8E6B0')); c.set(12, 4, BRASS[2]); c.set(13, 4, BRASS[1])
    c.outline()


@icon('electronic_computer')
def electronic_computer(c):
    """A cabinet of glowing valves over a panel of lamps and switches."""
    c.box(1, 1, 14, 14, DARK)
    c.rect(2, 2, 13, 9, '#17171E')
    for y0 in (2, 6):
        for x0 in (2, 5, 8, 11):
            c.rect(x0, y0, x0 + 1, y0 + 1, GLASS[3]); c.set(x0, y0, WHITE[4])
            c.set(x0, y0 + 1, FIRE[4]); c.set(x0 + 1, y0 + 1, FIRE[2]); c.hline(x0, x0 + 1, y0 + 2, BRASS[1])
    c.rect(2, 10, 13, 13, BLACK[1])
    for x, col in ((3, RED[3]), (5, '#FFD860'), (7, RED[3]), (9, '#FFD860'), (11, GREEN[3])):
        c.set(x, 11, col)
    c.hline(3, 12, 13, STEEL[1])
    c.outline()


@icon('inertial_guidance')
def inertial_guidance(c):
    """A gyroscope in its gimbals."""
    for y in range(16):
        for x in range(16):
            dx, dy = x - 7.5, y - 7
            r = math.hypot(dx, dy)
            if 5.3 < r <= 6.8:
                c.set(x, y, STEEL[4] if dx + dy < -4 else STEEL[1] if dx + dy > 4 else STEEL[2])
            e = (dx / 3.1) ** 2 + (dy / 5.3) ** 2
            if .5 < e <= 1 and abs(dx) > 1:
                c.set(x, y, BRASS[3] if dx < 0 else BRASS[1])
    c.rect(7, 1, 8, 12, IRON[1]); c.vline(7, 1, 12, IRON[3])
    c.ellipse(7.5, 7, 4.4, 1.7, GOLD[2]); c.hline(4, 10, 6, GOLD[4]); c.hline(5, 11, 8, GOLD[0]); c.rect(7, 6, 8, 6, WHITE[4])
    c.rect(7, 13, 8, 14, DARK[2]); c.rect(4, 15, 11, 15, DARK[1]); c.hline(5, 10, 14, DARK[3])
    c.outline()


@icon('laser')
def laser(c):
    """A gas laser tube on its mounts, the plasma glowing in its window, a red beam leaving it."""
    B = ramp('#3A4252')
    c.cyl_h(1, 4, 10, 9, B); c.vline(1, 4, 9, STEEL[2]); c.vline(10, 4, 9, STEEL[2]); c.set(1, 5, STEEL[4]); c.set(10, 5, STEEL[4])
    c.hline(3, 8, 7, '#FF6A7A'); c.hline(3, 8, 6, '#FFB0B8')
    c.hline(11, 15, 7, '#FF3838'); c.hline(11, 14, 6, '#FF9A90')
    c.rect(2, 10, 3, 12, DARK[2]); c.rect(8, 10, 9, 12, DARK[2])
    c.rect(1, 13, 10, 14, IRON[2]); c.hline(1, 10, 13, IRON[4]); c.hline(1, 10, 14, IRON[0])
    c.outline()


@icon('radar')
def radar(c):
    """A dish aerial on its mount, tilted to the sky."""
    q = .7071
    c.poly([(6, 9), (8, 9), (10, 15), (3, 15)], IRON[2])
    c.line(6, 9, 3, 15, IRON[4]); c.line(8, 10, 10, 15, IRON[0]); c.line(5, 12, 8, 14, IRON[0]); c.hline(3, 10, 15, DARK[1])
    for y in range(16):
        for x in range(16):
            dx, dy = x - 7, y - 6
            u, v = dx * q + dy * q, dx * q - dy * q
            if (u / 6.6) ** 2 + (v / 2.5) ** 2 <= 1:
                c.set(x, y, WHITE[4] if (u / 6.6) ** 2 + (v / 2.5) ** 2 > .72 and v > -.5 else STEEL[1] if v < -.4 else STEEL[2] if u > 0 else STEEL[3])
            elif (u / 6.6) ** 2 + ((v + 1.4) / 3.4) ** 2 <= 1 and v < 0:
                c.set(x, y, WHITE[2] if u < 2 else WHITE[1])
    c.dots([(8, 5), (9, 4), (10, 3)], DARK[1]); c.rect(11, 1, 12, 2, RED[2]); c.set(11, 1, RED[4])
    c.outline()


@icon('turbine_blades')
def turbine_blades(c):
    """A cast turbine blade: a twisted aerofoil with a square tip, standing on its platform and fir-tree root."""
    c.grid(["................",
            "......eeddcb....",
            "......eddccb....",
            ".....eddccb.....",
            ".....edcccb.....",
            "....eddccbb.....",
            "....edcccb......",
            "....edcccb......",
            "....eddccbb.....",
            ".....edcccb.....",
            ".....eddccbb....",
            "..oonnnnnnnnmm..",
            "..mmllllllllkk..",
            "....mlllllk.....",
            "...mmllllkkk....",
            "....mlllkk......"], key(ramp('#C2BBA8'), IRON, ramp('#8E8C86')))
    c.outline()


@icon('jet_engine')
def jet_engine(c):
    """A turbojet: the intake and its spinner, the casing, the tapering jet pipe and its flame."""
    S = STEEL
    for x in range(3, 14):
        h = 5.5 if x <= 8 else 5.5 - (x - 8) * .55
        y0, y1 = int(round(7.5 - h)), int(round(7.5 + h))
        c.cyl_h(x, y0, x, y1, DARK if x >= 12 else S)
    c.vline(6, 2, 13, S[1]); c.vline(9, 3, 12, S[1])
    c.ellipse(3, 7.5, 2.9, 5.7, S[3]); c.ellipse(3, 7.5, 1.9, 4.5, '#1A1A22')
    c.vline(1, 5, 10, S[4])
    c.rect(3, 7, 4, 8, S[4]); c.dots([(3, 5), (2, 6), (3, 10), (4, 9)], DARK[3])
    c.rect(14, 6, 14, 9, FIRE[2]); c.rect(15, 7, 15, 8, FIRE[4])
    c.outline()


@icon('hepa_filter')
def hepa_filter(c):
    """A deep-pleat filter cell: white media folded in a metal frame."""
    c.iso_box(1, 4, 11, 11, 3, STEEL)
    for x in range(2, 11):
        c.vline(x, 5, 13, WHITE[4] if x % 2 == 0 else ramp('#B9BCC4')[1])
    c.hline(2, 10, 9, STEEL[1])
    c.vline(1, 4, 14, STEEL[3]); c.hline(1, 11, 14, STEEL[1]); c.vline(11, 4, 14, STEEL[1])
    c.outline()


@icon('hard_disk_drive')
def hard_disk_drive(c):
    """A drive with its lid off: the mirror platter, the head arm, the board."""
    C = ramp('#444852')
    c.box(2, 0, 13, 15, C)
    for y in range(16):
        for x in range(16):
            dx, dy = x - 7.5, y - 5.5
            r = math.hypot(dx, dy)
            if r <= 4.8:
                a = math.atan2(dy, dx)
                d = min(abs((a - k + math.pi) % (2 * math.pi) - math.pi) for k in (-math.pi / 4, 3 * math.pi / 4))
                c.set(x, y, C[0] if r < 1.1 else WHITE[4] if d < .35 else MERCURY[3] if d < .9 else MERCURY[1] if r > 4 else MERCURY[2])
    c.rect(10, 11, 12, 13, IRON[3]); c.set(11, 12, BLACK[0]); c.set(10, 11, IRON[4])
    c.dots([(10, 10), (9, 9), (9, 8), (8, 7)], WHITE[4]); c.dots([(10, 9), (9, 7)], STEEL[1])
    c.rect(3, 12, 7, 13, PCB[2]); c.hline(3, 7, 12, PCB[3]); c.hline(3, 7, 14, GOLD[2])
    c.outline()


@icon('minicomputer')
def minicomputer(c):
    """A rack-mounted minicomputer: the lamp field and the row of coloured switch paddles, a drive slot, vents."""
    K, M = ramp('#D6D0BE'), ramp('#A8326E')
    c.rect(3, 0, 12, 15, K[2]); c.vline(3, 0, 15, K[4]); c.vline(12, 0, 15, K[0]); c.hline(3, 12, 0, K[4])
    c.rect(4, 1, 11, 2, M[2]); c.hline(5, 7, 1, WHITE[4])
    c.rect(4, 3, 11, 6, '#17171E')
    for x, y in ((5, 4), (7, 4), (10, 4), (6, 5), (9, 5)):
        c.set(x, y, RED[3])
    for x, y in ((6, 4), (9, 4), (5, 5), (8, 5), (10, 5)):
        c.set(x, y, RED[0])
    for x in range(4, 12):
        col = M if (x - 4) // 2 % 2 == 0 else WHITE
        c.set(x, 7, col[3]); c.set(x, 8, col[1])
    c.rect(5, 10, 10, 10, BLACK[1])
    c.hline(4, 11, 12, K[0]); c.hline(4, 11, 14, K[0])
    c.outline()


@icon('power_supply_unit')
def power_supply_unit(c):
    """A cased supply: the fan grille on its face, the bundle of coloured leads to a plug."""
    c.iso_box(1, 6, 8, 8, 3, STEEL)
    c.ellipse(4.5, 9.5, 3, 3, DARK[0]); c.ring(4.5, 9.5, 2.3, 1.3, STEEL[1]); c.rect(4, 9, 5, 10, STEEL[3])
    c.hline(12, 14, 6, BLACK[2])
    c.vline(12, 6, 10, '#E8C83A'); c.vline(13, 6, 10, RED[2]); c.vline(14, 6, 10, BLACK[2])
    c.rect(12, 11, 14, 13, WHITE[3]); c.hline(12, 14, 11, WHITE[4]); c.dots([(12, 12), (14, 12)], DARK[0])
    c.outline()


@icon('wind_turbine')
def wind_turbine(c):
    W = WHITE
    c.hline(4, 11, 15, GREEN[2])
    c.vline(7, 7, 14, W[3]); c.vline(8, 7, 14, W[1]); c.set(6, 14, W[2]); c.set(9, 14, W[0])
    c.vline(7, 0, 5, W[4]); c.vline(8, 2, 5, W[2])
    c.line(6, 7, 1, 10, W[4]); c.line(6, 8, 3, 10, W[2])
    c.line(9, 7, 14, 10, W[3]); c.line(9, 8, 12, 10, W[1])
    c.rect(7, 6, 8, 7, W[2]); c.set(7, 6, STEEL[1])
    c.outline()


@icon('ct_scanner')
def ct_scanner(c):
    """The gantry ring and the couch running into its bore."""
    W, P = WHITE, ramp('#5E8FC9')
    c.rect(2, 1, 13, 10, W[2]); c.hline(3, 12, 0, W[4]); c.hline(3, 12, 11, W[0]); c.vline(2, 1, 10, W[4]); c.vline(13, 1, 10, W[0])
    c.rect(3, 1, 8, 5, W[3])
    c.ellipse(7.5, 5.5, 4, 4, P[2]); c.ellipse(7.5, 5.5, 3.2, 3.2, '#1A2030')
    c.rect(6, 6, 9, 8, P[3]); c.rect(5, 9, 10, 12, P[3]); c.hline(6, 9, 6, P[4]); c.vline(10, 9, 12, P[1])
    c.rect(5, 13, 10, 13, W[1]); c.rect(6, 14, 9, 15, STEEL[1])
    c.outline()


@icon('reticle')
def reticle(c):
    """A photomask: a square of quartz, the chip patterns in chrome at its centre."""
    Q, CR, V = ramp('#C4DCEA'), ramp('#727A8E'), ramp('#7A5AB0')
    c.rect(1, 1, 14, 14, Q[3]); c.hline(1, 14, 1, WHITE[4]); c.vline(1, 1, 14, WHITE[4]); c.hline(1, 14, 14, Q[1]); c.vline(14, 1, 14, Q[1])
    c.rect(3, 3, 12, 12, CR[1])
    for x0, y0 in ((4, 4), (8, 4), (4, 8), (8, 8)):
        c.rect(x0, y0, x0 + 3, y0 + 3, V[2])
        c.hline(x0, x0 + 2, y0 + 1, GOLD[3]); c.vline(x0 + 2, y0 + 1, y0 + 3, GOLD[3]); c.set(x0, y0 + 3, V[4])
    c.hline(4, 11, 7, CR[0]); c.vline(7, 4, 11, CR[0])
    c.set(2, 2, WHITE[4])
    c.outline()


@icon('workstation')
def workstation(c):
    """A desktop workstation: big screen, slim system unit, keyboard."""
    c.box(3, 1, 12, 9, BEIGE)
    c.rect(4, 2, 11, 7, '#1B2740')
    c.rect(5, 3, 8, 5, WHITE[3]); c.hline(5, 8, 3, BLUE[3]); c.rect(8, 5, 10, 6, '#9FC4FF'); c.hline(8, 10, 5, BLUE[3])
    c.set(11, 8, '#6CFF7A')
    c.rect(6, 10, 9, 10, BEIGE[1])
    c.rect(2, 11, 13, 12, BEIGE[2]); c.hline(2, 13, 11, BEIGE[4]); c.hline(9, 12, 12, DARK[1])
    c.rect(1, 14, 14, 15, BEIGE[3]); c.hline(1, 14, 15, BEIGE[1])
    for x in range(2, 14, 2):
        c.set(x, 14, BEIGE[1])
    c.outline()


@icon('dna_sequencer')
def dna_sequencer(c):
    """A bench instrument, its screen showing the four-colour trace of the bases."""
    T = ramp('#2E7FB8')
    c.box(1, 3, 14, 13, WHITE)
    c.rect(1, 3, 14, 4, T[2]); c.hline(1, 14, 3, T[4])
    c.rect(2, 6, 9, 12, '#141A26')
    for x, h, col in ((3, 3, '#4CD964'), (4, 5, '#4C8CFF'), (5, 2, '#FFD84C'), (6, 4, '#FF5C5C'), (7, 6, '#4CD964'), (8, 3, '#4C8CFF')):
        c.vline(x, 12 - h, 11, col)
    c.rect(11, 6, 12, 8, DARK[1]); c.set(11, 6, DARK[3]); c.set(11, 11, '#6CFF7A'); c.set(12, 11, WHITE[0])
    c.rect(2, 14, 3, 14, DARK[1]); c.rect(12, 14, 13, 14, DARK[1])
    c.outline()


@icon('data_center')
def data_center(c):
    """A row of server racks, their lamps blinking."""
    leds = ('#5CFF7A', '#5CC8FF', '#5CFF7A', '#FFC84C', '#5CFF7A')
    c.hline(0, 15, 15, CONCRETE[2])
    for i, x0 in enumerate((1, 6, 11)):
        c.rect(x0, 2, x0 + 3, 14, BLACK[2]); c.vline(x0, 2, 14, BLACK[4]); c.vline(x0 + 3, 2, 14, BLACK[0]); c.hline(x0, x0 + 3, 2, DARK[4])
        for j, y in enumerate(range(4, 14, 2)):
            c.set(x0 + 1, y, leds[(i * 2 + j) % 5]); c.set(x0 + 2, y, DARK[1])
    c.outline()
