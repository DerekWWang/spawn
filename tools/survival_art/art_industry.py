"""Hand-drawn icons for industry and electronics: workstations shown as items, prime movers and electrical
machines, plate, rail and wheels, wire kinds, rubber, and the silicon chain from furnace lump to circuit board.
One drawing per id. Wafers are drawn face on with their flat down, and each process stage adds a film colour
or a layer of structure so the chain reads in order."""
import math

from pixel import (BLACK, BLUE, BRASS, BRICK, CLAY, CLOTH, COPPER, DARK, FIRE, GLASS, GOLD, IRON, LEATHER, PCB, RED,
                   STEEL, STONE, WHITE, WOOD, icon, mix, ramp)

TAR = ramp('#54402F')
PAINT = ramp('#3F7A5A')        # engine green
MAGNET = ramp('#B8403A')
MOTOR = ramp('#4F7FA6')
PLATE = ramp('#6E747E')        # wrought iron, grey and scaled
RUST = ramp('#9A5636')
TIN = ramp('#B9BEC4')
MGSI = ramp('#59607A')
POLY = ramp('#AEB6C4')
MIRROR = ramp('#8A93A6')
AMBER = ramp('#C8914A')
RUB = ramp('#3E3E46')
BAKELITE = ramp('#6A3F2A')
PHOSPHOR = ramp('#7FA88A')
CERAMIC = ramp('#D9D4CC')
EMBER = (255, 214, 96)


def key(*ramps, **extra):
    """Character key for Canvas.grid: 'abcde' are the five shades of the first ramp (dark to light), 'fghij' the
    second, 'klmno' the third, 'pqrst' the fourth; extra single capitals map to colours."""
    k = {}
    for R, letters in zip(ramps, ('abcde', 'fghij', 'klmno', 'pqrst')):
        for ch, col in zip(letters, R):
            k[ch] = col
    k.update(extra)
    return k


# ---- workstations as items -----------------------------------------------------------------------------------

@icon('anvil')
def anvil(c):
    """A flat-topped boulder dressed as an anvil, bedded on a log stump."""
    c.grid(["..eeeeeeeeeee...",
            ".eddddddddddddb.",
            ".ddcccccccccccb.",
            ".dcccbcccccbcba.",
            "..ccccccbccbba..",
            "...bbbbbbbbba...",
            "....jiiiiihg....",
            "....ihihhghg....",
            "....ihihhghf....",
            "....ihihhghf....",
            "...jihihhghgf...",
            "...hggggggfff..."], key(STONE, WOOD), oy=3)
    c.outline()


@icon('bloomery')
def bloomery(c):
    """A small shaft furnace of clay and stone: glowing throat, tapping arch at the foot."""
    c.grid([".....dAAAAb.....",
            ".....dGFFGb.....",
            "....edccccba....",
            "....dccccccb....",
            "....dcccbccb....",
            "...edccccccba...",
            "...dccbccccbb...",
            "...dccccccccb...",
            "..edcccAAAccba..",
            "..dccAAGFGAcbb..",
            "..dccAGFHFAccb..",
            ".jidcAFHHFAcbgf.",
            ".ihhhhhhhhhggff.",
            ".hgggggggggffff."], key(CLAY, STONE, A=(52, 30, 28), F=FIRE[2], G=FIRE[1], H=EMBER), oy=1)
    c.outline()


@icon('forge')
def forge(c):
    """An open smith's hearth: a brick table, a bed of coals, flame."""
    c.grid([".......H........",
            "......HIH..H....",
            ".....GHIIH.HG...",
            "..AAGAGHIHGAGAA.",
            ".jAGAAGAGGAAGAg.",
            ".jiiiiiiiiiiiig.",
            ".dcdccdccdccdcb.",
            ".dbbbbbbbbbbbbb.",
            ".dccdccdccdccdb.",
            ".dbbbbbbbbbbbba.",
            ".dcdccAAAAccdcb.",
            ".dbbbAAAAAAbbba.",
            ".cbbbAAAAAAbbaa."], key(BRICK, STONE, A=(46, 36, 38), G=FIRE[1], H=FIRE[2], I=EMBER), oy=2)
    c.outline()


@icon('loom')
def loom(c):
    """An upright frame loom: warp threads, heddle rod, a strip of woven cloth at the foot."""
    c.grid([".eddddddddddddc.",
            ".dccccccccccccb.",
            ".dcjhjhjhjhjhcb.",
            ".dcjhjhjhjhjhcb.",
            ".dcjhjhjhjhjhcb.",
            ".dddddddddddddb.",
            ".dcjhjhjhjhjhcb.",
            ".dcjhjhjhjhjhcb.",
            ".dcjjjjjjjjjjcb.",
            ".dcmmmmmmmmmmcb.",
            ".dciiiiiiiiiicb.",
            ".dccccccccccccb.",
            ".dc..........cb.",
            ".cb..........ba."], key(WOOD, CLOTH, RED), oy=1)
    c.outline()


@icon('trough')
def trough(c):
    """A plank trough on two feet, half water, half grain."""
    c.grid(["....ddddddddddd.",
            "...dWWWWWcYYYZc.",
            "..dWXXWWcYZYYcb.",
            ".eddddddddddcbb.",
            ".dccccccccccbba.",
            ".dcbccccbcccbb..",
            ".cbbbbbbbbbbba..",
            "..cb......cb....",
            "..ba......ba...."], key(WOOD, W=(70, 132, 196), X=(150, 200, 235), Y=(214, 176, 84), Z=(240, 214, 130)),
           oy=4)
    c.outline()


# ---- prime movers and electrical machines ---------------------------------------------------------------------

@icon('boiler')
def boiler(c):
    """A Lancashire boiler: riveted shell, end plate with its two furnace flues, steam dome, brick setting."""
    c.grid([".........jj.....",
            "........jihg....",
            "...dddddddddd...",
            "..dccdeeaeeaeec.",
            ".dcccddeadeadcc.",
            ".dcccdccaccaccb.",
            ".dKKcKKcaccaccb.",
            ".cKFcKFbabbabbb.",
            ".cccccbbabbabba.",
            "..cbbbbbabbabb..",
            "...bbbaaaaaaa...",
            "..nmnmnmnmnmnm..",
            "..mlmlmlmlmlml.."], key(ramp('#7A808A'), BRASS, BRICK, K=(40, 28, 30), F=FIRE[2]), oy=1)
    c.outline()


@icon('steam_engine')
def steam_engine(c):
    """A horizontal mill engine: lagged cylinder, connecting rod, a big spoked flywheel, on a brick bed."""
    cx, cy = 9, 7
    for y in range(16):
        for x in range(16):
            d = math.hypot(x - cx, y - cy)
            s = (x - cx) + (y - cy)
            if 4.4 < d <= 5.5:
                c.set(x, y, IRON[4 if s < -5 else 3 if s < -1 else 2 if s < 4 else 1])
            elif d <= 4.4:
                c.set(x, y, (46, 46, 58))               # the dark between the spokes
    c.hline(5, 13, 7, IRON[3]); c.vline(9, 3, 11, IRON[2])       # four spokes
    c.rect(8, 6, 10, 8, IRON[1]); c.set(9, 7, BRASS[3])
    c.cyl_h(1, 8, 5, 11, PAINT)                         # the cylinder
    c.vline(1, 8, 11, BRASS[2]); c.vline(5, 8, 11, BRASS[2]); c.set(1, 8, BRASS[4]); c.set(5, 8, BRASS[4])
    c.rect(2, 6, 4, 7, PAINT[1]); c.hline(2, 4, 6, PAINT[3]); c.vline(3, 3, 5, BRASS[2]); c.set(3, 3, BRASS[4])
    c.line(6, 10, 11, 9, STEEL[4]); c.set(11, 9, BRASS[3])   # piston rod to the crank pin
    c.rect(1, 12, 14, 13, BRICK[2]); c.hline(1, 14, 12, BRICK[3]); c.hline(1, 14, 14, BRICK[0])
    for x in range(2, 15, 3):
        c.set(x, 13, BRICK[1])
    c.outline()


@icon('combustion_engine')
def combustion_engine(c):
    """An inline four: plugs, rocker cover, finned head, block with exhaust stubs, sump and a flywheel."""
    c.grid(["....W..W..W..W..",
            "....o..o..o..o..",
            "...sssssssssss..",
            "...rqqqqqqqqqp..",
            "..eeeeeeeeeeeee.",
            "..dbdbdbdbdbdbb.",
            ".mddddddddddddb.",
            "nmlcckcckcckccb.",
            "nmlcckcckcckcba.",
            "mlkccccccccccba.",
            ".lkbbbbbbbbbbb..",
            "...baaaaaaaab...",
            "....aaaaaaaa...."], key(IRON, DARK, STEEL, RED, W=(236, 236, 228)), oy=1)
    c.outline()


@icon('dynamo')
def dynamo(c):
    """A bipolar dynamo: a red horseshoe field magnet with wound limbs, the armature and brass commutator
    turning between its pole pieces, on a wooden bed."""
    c.grid(["..eddddddddddb..",
            "..dccccccccccb..",
            ".jihg......jihg.",
            ".ihgf......ihgf.",
            ".jihg......jihg.",
            ".ihgf......ihgf.",
            ".jihg.onnm.jihg.",
            "..dcaonnnmlacb..",
            "..dcanmttmlaca..",
            "..dcanmsrmkaba..",
            "..dcaammlkaaba..",
            "..cbb.akka.bba..",
            ".UUUUUUUUUUUUUT.",
            ".TSSSSSSSSSSSSS."], key(MAGNET, PAINT, COPPER, BRASS, U=WOOD[3], T=WOOD[2], S=WOOD[1]), oy=1)
    c.outline()


@icon('electric_motor')
def electric_motor(c):
    """A finned induction motor in blue enamel: fan cowl, terminal box, feet and a steel shaft."""
    c.cyl_h(3, 4, 12, 11, MOTOR)
    for x in (5, 7, 9, 11):
        c.vline(x, 4, 11, MOTOR[1]); c.set(x, 6, MOTOR[2])
    c.rect(1, 4, 3, 11, DARK[2]); c.vline(1, 5, 10, DARK[3]); c.hline(1, 3, 4, DARK[3]); c.hline(1, 3, 11, DARK[0])
    c.set(1, 4, None); c.set(1, 11, None)
    c.hline(2, 3, 6, DARK[0]); c.hline(2, 3, 8, DARK[0])
    c.cyl_h(13, 7, 14, 8, STEEL)
    c.rect(3, 12, 5, 13, DARK[1]); c.rect(9, 12, 11, 13, DARK[1]); c.hline(3, 5, 12, DARK[2]); c.hline(9, 11, 12, DARK[2])
    c.rect(6, 2, 9, 3, MOTOR[1]); c.hline(6, 9, 2, MOTOR[3]); c.set(7, 3, BRASS[3])
    c.outline()


@icon('transformer')
def transformer(c):
    """A core-type transformer: laminated iron yokes, a winding on each limb, porcelain bushings."""
    K = ramp('#70757F')
    c.grid(["...oo......oo...",
            "..onnm....onnm..",
            "...nm......nm...",
            "..eddddddddddb..",
            "..dbcbcbcbcbca..",
            ".jiiihg..jiiihg.",
            ".ihhhgf..ihhhgf.",
            ".jiiihg..jiiihg.",
            ".ihhhgf..ihhhgf.",
            ".jiiihg..jiiihg.",
            ".ihhhgf..ihhhgf.",
            "..dbcbcbcbcbca..",
            "..cbbbbbbbbbba..",
            ".bba........bba."], key(K, COPPER, WHITE), oy=1)
    c.rect(7, 6, 8, 11, K[0])
    c.outline()


@icon('vacuum_tube')
def vacuum_tube(c):
    """A triode valve: glass envelope, grey anode with the heater glowing through it, bakelite base and pins."""
    c.grid([".......ee.......",
            "......edcd......",
            ".....edccdc.....",
            "....edjjjjdc....",
            "....ecihhgcc....",
            "....ecihFgdc....",
            "....ecihFgdc....",
            "....ecihFgdc....",
            "....ecihFgdc....",
            "....eccggccc....",
            "....dccccccb....",
            "....onnnnmml....",
            "....nmmmmllk....",
            ".....j.jj.j.....",
            ".....h.hh.h....."], key(GLASS, IRON, BAKELITE, F=FIRE[3]))
    c.set(5, 3, WHITE[4]); c.set(5, 4, WHITE[4])
    c.outline()


@icon('display_tube')
def display_tube(c):
    """A cathode ray tube: the bulged phosphor face, the dark funnel, the glass neck with its gun and pins."""
    c.grid(["..eee...........",
            ".ejjid..........",
            ".ejiihmm........",
            "ejjiihmlmm......",
            "ejiiihmlllmm....",
            "ejiiihnmlllmdd..",
            "ejiihhnmllllecdT",
            "eiiihhmmllllddcT",
            "eiihhhmllllkccb.",
            "eihhhgmlllkk....",
            ".ihhggmlkk......",
            ".ehggglkk.......",
            "..ddd..........."], key(GLASS, PHOSPHOR, DARK, T=BRASS[2]), oy=1)
    c.set(2, 3, WHITE[4]); c.set(2, 4, WHITE[4]); c.set(1, 5, WHITE[4])
    c.set(13, 8, COPPER[3])
    c.outline()


# ---- plate, fastenings, parts, running gear -----------------------------------------------------------------

@icon('iron_plate')
def iron_plate(c):
    """A thick hammered plate of wrought iron, grey with scale."""
    c.grid(["......dddddddde.",
            ".....dcccbcccdb.",
            "....dccccccccba.",
            "...dcbcccccbcba.",
            "..dcccccbccccba.",
            ".eddddddddddcba.",
            ".dccccccccccba..",
            ".cbbbbbbbbbbba..",
            ".baaaaaaaaaaa..."], key(PLATE), oy=4)
    c.dots(((7, 6), (4, 8)), RUST[1])
    c.outline()


@icon('steel_plate')
def steel_plate(c):
    """Two bright rolled sheets, one lying on the other, the mill shine running across them."""
    S = STEEL
    for ox, oy, L, top in ((2, 4, 8, False), (1, 2, 9, True)):
        for r in range(6):
            x0 = ox + 5 - r
            c.hline(x0, x0 + L - 1, oy + r, S[3] if top else S[2])
            if top:
                c.set(x0 + 2, oy + r, S[4]); c.set(x0 + 3, oy + r, S[4]); c.set(x0 + 6, oy + r, S[2])
            c.set(x0, oy + r, S[4]); c.set(x0 + L - 1, oy + r, S[1])
        if top:
            c.hline(ox + 5, ox + 5 + L - 1, oy, S[4])
        c.hline(ox, ox + L - 1, oy + 6, S[1] if top else S[0])
    c.outline()


@icon('metal_rivet')
def metal_rivet(c):
    """Two rivets standing on their shanks: a domed head, a plain round shank."""
    c.grid(["..ddddd.........",
            ".deeeddc........",
            "deedddccb.......",
            "dddccccbb..ddd..",
            ".bbdcbbb..deddc.",
            "...dcb....dcccb.",
            "...dcb.....dcb..",
            "...dcb.....dcb..",
            "...dcb.....dcb..",
            "...dcb.....cbb..",
            "...dcb..........",
            "...cbb.........."], key(IRON), ox=1, oy=2)
    c.outline()


@icon('metal_scrap')
def metal_scrap(c):
    """A heap of offcuts: a punched strip, a rusty bent sheet, a bar end standing out of the pile."""
    c.grid(["..........dd....",
            "....ee...dccb...",
            "...edcc.dccb....",
            "..edchhcdcb.....",
            "..dcihhgcb.ee...",
            ".edciihgfbedcc..",
            ".dcchhggfedcccb.",
            "edccbggffdcAcbb.",
            "dccbbbffbccccbb.",
            "dcAcbbbbbbAcbba.",
            ".bbbbaaaaaaaaa.."], key(IRON, RUST, A=(40, 40, 50)), oy=2)
    c.outline()


@icon('machine_parts')
def machine_parts(c):
    """Rough machine parts: a cast iron gear wheel and a hexagon-headed bolt."""
    c.gear(5.5, 6.5, 5, IRON, teeth=8, hole=1.4)
    c.grid(["eed",
            "dcb",
            "cba",
            ".db",
            ".ca",
            ".db",
            ".ca",
            ".db",
            ".ca",
            ".db",
            ".ba"], key(BRASS), ox=12, oy=3)
    c.outline()


@icon('precision_parts')
def precision_parts(c):
    """Fine work: a ball bearing in its races and a small brass pinion."""
    c.gear(4.5, 4.5, 4, BRASS, teeth=6, hole=1.1)
    cx, cy = 9.5, 9.5
    for y in range(16):
        for x in range(16):
            d = math.hypot(x - cx, y - cy)
            s = (x - cx) + (y - cy)
            if d <= 5:
                if d > 3.6:
                    c.set(x, y, STEEL[4 if s < -4 else 3 if s < 0 else 2 if s < 4 else 1])
                elif d > 2.3:
                    c.set(x, y, DARK[1])
                elif d > 1.0:
                    c.set(x, y, STEEL[3 if s < 0 else 1])
                else:
                    c.set(x, y, DARK[0])
    for k in range(8):                                  # the balls
        a = math.pi * k / 4 + .39
        c.set(cx + math.cos(a) * 3, cy + math.sin(a) * 3, WHITE[4])
    c.outline()


@icon('steel_rail')
def steel_rail(c):
    """A length of flat-bottomed rail running away to the left, its head, web and foot showing at the cut end."""
    prof = [".#####.",
            ".#####.",
            "...#...",
            "...#...",
            "...#...",
            "#######",
            "#######"]
    S = STEEL
    side = {0: S[4], 1: S[2], 2: DARK[0], 3: DARK[1], 4: DARK[2], 5: S[4], 6: S[1]}
    for i in range(7, 0, -1):
        for y, row in enumerate(prof):
            for x, ch in enumerate(row):
                if ch == '#':
                    c.set(8 + x - i, 7 + y - i // 2, side[y])
    for y, row in enumerate(prof):
        for x, ch in enumerate(row):
            if ch == '#':
                c.set(8 + x, 7 + y, S[3] if y < 2 else S[1] if y < 5 else S[2])
    c.hline(9, 13, 7, S[4]); c.hline(8, 14, 13, S[1]); c.set(13, 8, S[2])
    c.outline()


@icon('sleeper')
def sleeper(c):
    """A tarred timber sleeper with its two cast iron rail chairs."""
    c.grid(["....eddddddddde.",
            "...dcjjccccjjcd.",
            "..dcchgccchgccb.",
            ".eddddddddddcbb.",
            ".dccbcccccccbba.",
            ".dcccccbccccba..",
            ".cbbcbbbbbbcba..",
            ".baaaaaaaaaaa..."], key(TAR, IRON), oy=4)
    c.outline()


@icon('wooden_wheel')
def wooden_wheel(c):
    """A cart wheel: eight spokes, wooden felloes, an iron tyre shrunk on, an iron-bound nave."""
    cx = cy = 7.5
    for k in range(8):
        a = math.pi * k / 4
        c.line(cx, cy, cx + math.cos(a) * 5.5, cy + math.sin(a) * 5.5, WOOD[3] if k in (4, 5, 6) else WOOD[2] if k in (3, 7) else WOOD[1])
    for y in range(16):
        for x in range(16):
            d = math.hypot(x - cx, y - cy)
            s = (x - cx) + (y - cy)
            if 6.2 < d <= 7.3:
                c.set(x, y, IRON[4 if s < -7 else 3 if s < -2 else 2 if s < 5 else 1])
            elif 4.9 < d <= 6.2:
                c.set(x, y, WOOD[3 if s < -3 else 2 if s < 4 else 1])
            elif d <= 1.6:
                c.set(x, y, WOOD[1] if d > .8 else IRON[3])
    c.outline()


@icon('rubber_tyre')
def rubber_tyre(c):
    """A solid rubber tyre standing on edge, turned so the tread shows."""
    for y in range(16):
        for x in range(16):
            back = ((x - 9.5) / 4.6) ** 2 + ((y - 7.5) / 6.6) ** 2
            f = ((x - 6) / 4.6) ** 2 + ((y - 7.5) / 6.6) ** 2
            hole = ((x - 6) / 2.2) ** 2 + ((y - 7.5) / 3.6) ** 2
            if f <= 1 and hole > 1:
                s = (x - 6) + (y - 7.5) * .7
                c.set(x, y, RUB[4 if s < -4.6 else 3 if s < -2 else 2])
            elif f <= 1:
                if ((x - 8.5) / 2.2) ** 2 + ((y - 7.5) / 3.6) ** 2 > 1:
                    c.set(x, y, RUB[0])                 # the far wall seen through the bore
            elif back <= 1:
                c.set(x, y, RUB[1] if y % 2 else RUB[0])   # the tread
    c.outline()


@icon('vehicle_frame')
def vehicle_frame(c):
    """A riveted ladder chassis seen from above and to one side: two long rails, cross-members, spring hangers."""
    F = ramp('#5E6878')
    for k in range(4):                                  # cross-members
        x, y = 2 + k * 3, 10 - k * 3
        c.line(x, y, x + 4, y + 3, F[1]); c.line(x + 1, y, x + 5, y + 3, F[2])
    for ox, oy in ((0, 0), (4, 3)):                     # the rails
        c.line(1 + ox, 10 + oy, 11 + ox, 0 + oy, F[4])
        c.line(1 + ox, 11 + oy, 11 + ox, 1 + oy, F[2])
        c.line(2 + ox, 11 + oy, 11 + ox, 2 + oy, F[0])
    c.outline()


@icon('harness')
def harness(c):
    """A horse collar: stuffed leather, brass hames up the sides with their tips standing above."""
    c.grid([".....r....r.....",
            ".....qddddq.....",
            "....rdccccbq....",
            "...rdcc..cbbq...",
            "...rdc....cbq...",
            "..rdcc....cbbq..",
            "..rdc......cbq..",
            "..rdc......cbq..",
            "..rdc......cbq..",
            "..rddc....cbbq..",
            "...rdcc..cbbq...",
            "....qdccccbq....",
            ".....qbbbbq.....",
            "......qqqq......"], key(LEATHER, IRON, IRON, BRASS), oy=1)
    c.outline()


# ---- wire, solder, small components --------------------------------------------------------------------------

@icon('fine_wire')
def fine_wire(c):
    """Hair-fine aluminium bond wire on a small anodised spool, a loose end curling off."""
    c.grid(["...ddddddddd....",
            "..deeeeeeeedc...",
            "..cddddddddcb...",
            "...bbbbbbbbb....",
            "....jijijih.....",
            "....jijijih.....",
            "....ihihihg.....",
            "....jijijih.....",
            "....ihihihg.j...",
            "...ddddddddd.j..",
            "..dccccccccdcj..",
            "..cbbbbbbbbbbj..",
            "...aaaaaaaaaj..."], key(BLUE, TIN), oy=1)
    c.outline()


@icon('insulated_wire')
def insulated_wire(c):
    """A wooden reel of wire in a red jacket, the bared copper end hanging free."""
    c.grid(["..ee........ee..",
            ".edcb......edcb.",
            ".dccjijijijidcb.",
            ".dccihihihihdcb.",
            ".dccjijijijidcb.",
            ".dccihihihihdcb.",
            ".dccihihihihdcb.",
            ".dccihghghghdcb.",
            ".dccgfgfgfgfdcb.",
            ".dcb...h...dcba.",
            "..bb...ih...ba..",
            "........ih......",
            ".........hNO...."], key(WOOD, RED, N=COPPER[2], O=COPPER[4]), oy=1)
    c.outline()


@icon('solder')
def solder(c):
    """A reel of solder wire seen end on: a pale flange with its bore, bright wire wound behind, a loose end."""
    L = ramp('#D6CDB6')
    c.cyl_h(6, 3, 12, 12, TIN)                          # the winding
    for x in (8, 10):
        c.vline(x, 3, 12, TIN[1])
    for y in range(16):                                 # far flange, then near flange
        for x in range(16):
            if ((x - 11.5) / 3) ** 2 + ((y - 7.5) / 6.4) ** 2 <= 1 and x > 12:
                c.set(x, y, L[1])
    for y in range(16):
        for x in range(16):
            f = ((x - 5) / 4.2) ** 2 + ((y - 7.5) / 6.4) ** 2
            if f <= 1:
                s = (x - 5) + (y - 7.5) * .7
                c.set(x, y, L[4] if s < -3.5 else L[3] if s < 1 else L[2])
    c.rect(4, 6, 5, 9, (40, 40, 48)); c.set(6, 7, (40, 40, 48)); c.set(6, 8, (40, 40, 48))
    c.rect(3, 11, 6, 11, RED[2])                        # the maker's label
    c.line(11, 13, 13, 14, TIN[3]); c.set(14, 13, TIN[4])
    c.outline()


@icon('passive_components')
def passive_components(c):
    """A banded resistor on its leads, an electrolytic can and a ceramic disc capacitor."""
    T = ramp('#D2B48A')
    c.hline(0, 14, 3, STEEL[3])
    c.grid(["eddddddd",
            "dRcVcKcb",
            "dRcVcKcb",
            "cRbVbKba",
            "baaaaaaa"], key(T, R=RED[2], V=(120, 70, 170), K=GOLD[3]), ox=3, oy=1)
    c.cyl_v(2, 7, 6, 12, BLUE); c.hline(2, 6, 7, STEEL[3]); c.vline(5, 8, 12, WHITE[3])
    c.vline(3, 13, 14, STEEL[2]); c.vline(5, 13, 14, STEEL[2])
    O = ramp('#D9822E')
    c.ball(11.5, 9.5, 2.6, 2.6, O)
    c.vline(10, 12, 14, STEEL[2]); c.vline(13, 12, 14, STEEL[2])
    c.outline()


# ---- rubber ----------------------------------------------------------------------------------------------------

@icon('raw_rubber')
def raw_rubber(c):
    """Ribbed smoked sheet: amber slabs of raw rubber folded over one another."""
    c.grid(["....eeeeeeeeeee.",
            "...edcdcdcdcdcc.",
            "..edcdcdcdcdccb.",
            ".edcdcdcdcdccbb.",
            ".dccccccccccbba.",
            ".cbbbbbbbbbbbae.",
            "..edcdcdcdcdcdc.",
            ".edcdcdcdcdcdcb.",
            ".dccccccccccbba.",
            ".cbbbbbbbbbbba..",
            "..aaaaaaaaaaa..."], key(AMBER), oy=2)
    c.outline()


@icon('rubber')
def rubber(c):
    """Two thick slabs of black vulcanised rubber, the small one lying on the large."""
    c.grid([".....eddddddd...",
            "....dcccccccdb..",
            "...eddddddddbb..",
            "...cbbbbbbbbba..",
            "..edddddddddddd.",
            ".dcccccccccccdb.",
            "edddddddddddcbb.",
            "cbbbbbbbbbbbbba.",
            "cbbbbbbbbbbbba..",
            "baaaaaaaaaaaa..."], key(RUB), oy=3)
    c.outline()


# ---- the silicon chain ---------------------------------------------------------------------------------------

@icon('metallurgical_silicon')
def metallurgical_silicon(c):
    """A broken furnace lump: dark, glittering, blue-grey fracture faces."""
    c.grid(["......ddd.......",
            "....ddeedcc.....",
            "...deedccccb....",
            "..deddcccbbbb...",
            "..dddccbbcccba..",
            ".dddccbbdddcbba.",
            ".dccbbbddccbbba.",
            ".ccbbbdccbbbbaa.",
            ".cbbacccbbbaaa..",
            "..baabbbbbaaa...",
            "...aaaaaaaa....."], key(MGSI), oy=3)
    c.set(5, 5, WHITE[4]); c.set(9, 8, MGSI[4])
    c.outline()


@icon('polysilicon')
def polysilicon(c):
    """Bright chunks of broken polysilicon rod, piled."""
    P = POLY
    c.grid(["......dee.......",
            ".....deedc......",
            ".....ddccb......",
            "..ee.dccbb.de...",
            ".deed.bbb.deed..",
            ".dedcc...ddedcb.",
            ".ddccbdeedddccb.",
            ".dccbbeeddcccbb.",
            "..cbbdeddccbbb..",
            "...bbddcccbba...",
            ".....dccbbb.....",
            "......bbb......."], key(P), oy=2)
    c.set(7, 3, WHITE[4]); c.set(2, 6, WHITE[4]); c.set(7, 9, WHITE[4])
    c.outline()


@icon('silicon_boule')
def silicon_boule(c):
    """A pulled single crystal: thin seed neck, a pointed shoulder, a long mirror-grey cylinder."""
    M = MIRROR
    c.vline(7, 0, 1, M[3]); c.vline(8, 0, 1, M[1])
    c.cyl_v(6, 2, 9, 2, M); c.cyl_v(5, 3, 10, 3, M)
    c.cyl_v(4, 4, 11, 13, M)
    c.cyl_v(5, 14, 10, 14, M)
    c.hline(4, 11, 4, M[3]); c.set(6, 4, M[4]); c.set(11, 4, M[1])
    c.outline()


def wafer(c, R, shine=True):
    """A wafer face on, its flat at the bottom; returns the pixels it covers."""
    px = []
    for y in range(1, 14):
        for x in range(16):
            dx, dy = x - 7.5, y - 8
            if dx * dx + dy * dy <= 6.7 ** 2:
                d = math.hypot(dx, dy)
                c.set(x, y, R[3] if d > 5.6 and dx + dy < -3 else R[1] if d > 5.6 and dx + dy > 3 else R[2])
                px.append((x, y))
    if shine:
        for x, y in px:
            if x + y in (10, 11) and math.hypot(x - 7.5, y - 8) < 5.6:
                c.set(x, y, R[4] if x + y == 10 else R[3])
    return px


def dies(px):
    """The die sites on a wafer: (x, y, column, row) for each pixel that is not a scribe street."""
    return [(x, y, (x - 2) // 3, (y - 2) // 3) for x, y in px if (x - 2) % 3 and (y - 2) % 3 and math.hypot(x - 7.5, y - 8) < 6]


@icon('silicon_wafer')
def silicon_wafer(c):
    """A bare polished wafer: mirror grey, nothing on it."""
    wafer(c, MIRROR)
    c.outline()


@icon('wafer_oxidised')
def wafer_oxidised(c):
    """The same wafer under its first oxide: an even blue-violet film."""
    wafer(c, ramp('#6C5FD6'))
    c.outline()


@icon('wafer_diffused')
def wafer_diffused(c):
    """Windows opened and doped: a magenta film with a scatter of pale wells."""
    R = ramp('#B4569E')
    px = wafer(c, R, shine=False)
    for x, y, i, j in dies(px):
        if (i + j) % 2 == 0:
            c.set(x, y, R[4] if (x - 2) % 3 == 1 and (y - 2) % 3 == 1 else R[3])
    c.outline()


@icon('wafer_gated')
def wafer_gated(c):
    """Thin gate oxide grown: a green-teal film with the scribe streets ruled across it."""
    R = ramp('#35A894')
    px = wafer(c, R, shine=False)
    for x, y in px:
        if math.hypot(x - 7.5, y - 8) < 6 and ((x - 2) % 3 == 0 or (y - 2) % 3 == 0):
            c.set(x, y, R[0])
    for x, y, i, j in dies(px):
        if (x - 2) % 3 == 1 and (y - 2) % 3 == 1:
            c.set(x, y, R[3])
    c.outline()


@icon('wafer_contacted')
def wafer_contacted(c):
    """Contact holes etched: a deep blue wafer, ruled into dies, a bright speck of bare silicon in each."""
    R = ramp('#3558B0')
    px = wafer(c, R, shine=False)
    for x, y in px:
        if math.hypot(x - 7.5, y - 8) < 6 and ((x - 2) % 3 == 0 or (y - 2) % 3 == 0):
            c.set(x, y, R[0])
    for x, y, i, j in dies(px):
        if (x - 2) % 3 == 2 and (y - 2) % 3 == 1:
            c.set(x, y, (240, 200, 110))
        elif (x - 2) % 3 == 1 and (y - 2) % 3 == 2:
            c.set(x, y, R[4])
    c.outline()


@icon('patterned_wafer')
def patterned_wafer(c):
    """The finished wafer: every die carrying its aluminium wiring, bright on dark streets."""
    R = ramp('#2B3350')
    px = wafer(c, R, shine=False)
    hue = ((226, 230, 238), (236, 196, 92), (150, 214, 226), (226, 150, 196))
    for x, y, i, j in dies(px):
        a, b = (x - 2) % 3, (y - 2) % 3
        c.set(x, y, hue[0] if a == 1 and b == 1 else hue[1 + (i + 2 * j) % 3] if a != b else (150, 156, 170))
    c.outline()


@icon('photomask')
def photomask(c):
    """A square glass plate carrying the chrome pattern for one layer."""
    G = GLASS
    c.rect(1, 1, 14, 14, G[3])
    c.hline(1, 14, 1, G[4]); c.vline(1, 1, 14, G[4]); c.hline(1, 14, 14, G[1]); c.vline(14, 1, 14, G[1])
    K = (44, 48, 66)
    for by in (3, 8):
        for bx in (3, 8):
            c.rect(bx, by, bx + 3, by + 3, K)
            c.set(bx + 1, by + 1, G[4]); c.set(bx + 2, by + 2, G[3]); c.set(bx + 3, by, G[3])
    c.hline(3, 11, 12, K); c.set(5, 12, G[3]); c.set(8, 12, G[3])
    c.set(12, 2, WHITE[4]); c.set(13, 3, WHITE[4]); c.set(2, 12, G[2]); c.set(2, 13, G[2])
    c.outline()


@icon('silicon_die')
def silicon_die(c):
    """One die sawn from the wafer: a thick little square, bond pads round its edge, blocks of circuit inside."""
    c.grid(["eeeeeeeeeeee",
            "eGcGcGcGcGcb",
            "ecddddiiiiGb",
            "eGddddiiiicb",
            "ecddddhhhhGb",
            "eGoooodhdhcb",
            "ecnnnnhdhdGb",
            "eGoooodhdhcb",
            "ecnnnnhdhdGb",
            "eGcGcGcGcGcb",
            "cbbbbbbbbbbb",
            "baaaaaaaaaaa"], key(ramp('#5A6690'), ramp('#7A62C0'), ramp('#3C8FA8'), G=GOLD[3]), ox=2, oy=2)
    c.outline()


@icon('chip_package')
def chip_package(c):
    """An empty ceramic package: white alumina body, gold-plated die well and seal ring, two rows of pins."""
    c.grid(["..r.r.r.r.r.r...",
            "..q.q.q.q.q.q...",
            ".eeeeeeeeeeeee..",
            ".edddddddddddc..",
            ".edsrrrrrrrqdc..",
            ".edrAAAAAAAqdc..",
            ".edrAABBBAAqdc..",
            ".edrAABBBAAqdc..",
            ".edrAAAAAAApdc..",
            ".edqqqqqqqppdc..",
            ".dccccccccccbb..",
            ".cbbbbbbbbbbba..",
            "..r.r.r.r.r.r...",
            "..q.q.q.q.q.q..."], key(CERAMIC, BLACK, BLACK, GOLD, A=(70, 56, 40), B=(110, 90, 50)), ox=1, oy=1)
    c.outline()


@icon('chip')
def chip(c):
    """A finished logic chip: black moulded body, pin-one notch, white marking, tinned legs splayed both sides."""
    c.grid(["..j.j.j.j.j.j...",
            "..i.i.i.i.i.i...",
            ".eeeeeeeeeeeee..",
            ".edddddddddddb..",
            ".accccccccccca..",
            ".aacWWWcWWcccb..",
            ".acccccccccccb..",
            ".dcWcccccccccb..",
            ".cbbbbbbbbbbba..",
            "..i.i.i.i.i.i...",
            "..h.h.h.h.h.h..."], key(BLACK, TIN, W=(200, 200, 196)), ox=1, oy=3)
    c.outline()


@icon('circuit_board')
def circuit_board(c):
    """A populated board: green laminate, gold tracks, a black chip, a few parts, an edge connector."""
    c.grid([".eeeeeeeeeeeeee.",
            ".edddddddddddcb.",
            ".edTTTTdKKKKdTb.",
            ".edTddddKLKKdTb.",
            ".edTdRRdKKKKdTb.",
            ".edTddddTTTTdTb.",
            ".edTTTddddTddTb.",
            ".edBBTdWWdTddcb.",
            ".edBBTddddTTTcb.",
            ".edddddddddddcb.",
            ".cbbbbbbbbbbbba.",
            "...bTcTcTcTcb...",
            "...aTbTbTbTba..."], key(PCB, T=GOLD[3], K=BLACK[1], L=BLACK[4], R=RED[2], B=BLUE[3], W=WHITE[3]), oy=1)
    c.outline()


@icon('lens')
def lens(c):
    """A ground glass lens, turned a little so its thick edge shows: clear, with a window-shaped glint."""
    G = GLASS
    for y in range(16):
        for x in range(16):
            f = ((x - 7) / 5.6) ** 2 + ((y - 7.5) / 6.6) ** 2
            b = ((x - 8.6) / 5.6) ** 2 + ((y - 7.5) / 6.6) ** 2
            if f <= 1:
                s = (x - 7) * .7 + (y - 7.5)
                c.set(x, y, G[2] if f > .78 else G[4] if s < -3.5 else G[3] if s < 3 else G[2])
            elif b <= 1:
                c.set(x, y, G[1] if y < 12 else G[0])
    c.rect(4, 4, 5, 6, WHITE[4]); c.set(6, 3, WHITE[4]); c.set(10, 11, WHITE[4]); c.set(9, 12, WHITE[4])
    c.outline()


@icon('cleanroom_suit')
def cleanroom_suit(c):
    """A cleanroom coverall: hood and face mask, one-piece white suit, blue gloves and overboots."""
    c.grid(["......eeee......",
            ".....eeeedc.....",
            ".....eGGGGc.....",
            ".....eGHGGc.....",
            ".....dddccc.....",
            "....eeeddddc....",
            "...eeedddddcc...",
            "..eedeedddcdcb..",
            "..edcedddccdcb..",
            "..dc.eddccc.cb..",
            "..BB.eddccc.BA..",
            ".....edd.ccb....",
            ".....edc.dcb....",
            ".....edc.dcb....",
            ".....BBA.BBA...."], key(WHITE, G=(60, 84, 120), H=(150, 190, 225), B=BLUE[3], A=BLUE[1]), oy=1)
    c.outline()
