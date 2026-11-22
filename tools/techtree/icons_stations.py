"""Front faces of the station blocks: one hand-drawn 16x16 tile per station, each filling all 256 pixels.

A front is a wall of the station's own material (stone courses, brick, planks, riveted plate, painted
steel, enamelled panel, cleanroom panel, concrete, earth) carrying one feature that says what the station
is. `lit` is True while the station is formed and running: something physical changes (a fire burns, a
wheel has turned, a gate is up, a lamp is on); unlit is the same thing cold and idle.
"""
import math

from pixel import (BLUE, BRASS, BRICK, CLAY, CLOTH, CONCRETE, COPPER, DARK, DARKWOOD, FIRE, GLASS, GOLD, GREEN,
                   IRON, LEATHER, PAPER, RED, SILICON, STEEL, STONE, WHITE, WOOD, front, mix, ramp)

SOOT = ramp('#2A2422')
TIMBER = ramp('#6F4B2B')
PALEWOOD = ramp('#C8A064')
PLATE = ramp('#5E646F')
PAINT = ramp('#58708A')
ENAMEL = ramp('#BFC8CE')
ASHLAR = ramp('#B6B1A2')
EARTH = ramp('#7A5A3C')
GRASS = ramp('#6FA044')
WATER = ramp('#3F7FC8')
HOT = (255, 244, 190)
LAMP_ON = (120, 240, 110)
LAMP_OFF = (52, 84, 58)


# ---- backgrounds: one per casing family ------------------------------------------------------------------

def masonry(c, R=STONE):
    """Coursed blocks four pixels high, joints staggered."""
    c.rect(0, 0, 15, 15, R[2])
    for y in range(0, 16, 4):
        c.hline(0, 15, y, R[3])
        c.hline(0, 15, y + 3, R[0])
        for x in range((y // 4 % 2) * 4 + 3, 16, 8):
            c.vline(x, y, y + 2, R[1])


def clay_bg(c, R=CLAY):
    """Smooth daubed clay with a few drying cracks."""
    c.rect(0, 0, 15, 15, R[2])
    c.hline(0, 15, 0, R[3]); c.hline(0, 15, 15, R[1])
    c.line(2, 2, 4, 4, R[1]); c.line(12, 1, 13, 3, R[1]); c.line(1, 12, 3, 13, R[1])
    c.hline(5, 9, 1, R[3]); c.hline(11, 14, 6, R[3])


def timber_bg(c, R=TIMBER, vertical=False):
    """Four quiet planks: a soft seam under each and one butt joint."""
    for i in range(4):
        a = i * 4
        for k, shade in enumerate((R[2], R[2], R[2], R[1])):
            if vertical:
                c.vline(a + k, 0, 15, shade)
            else:
                c.hline(0, 15, a + k, shade)
        j = 5 if i % 2 == 0 else 11
        if vertical:
            c.hline(a, a + 2, j, R[1])
        else:
            c.vline(j, a, a + 2, R[1])


def plate_bg(c, R=PLATE):
    """Riveted iron plate."""
    c.rect(0, 0, 15, 15, R[2])
    c.hline(0, 15, 0, R[3]); c.vline(0, 0, 15, R[3])
    c.hline(0, 15, 15, R[0]); c.vline(15, 0, 15, R[0])
    for x in (1, 5, 10, 14):
        c.set(x, 1, R[4]); c.set(x, 14, R[4])
    for y in (5, 10):
        c.set(1, y, R[4]); c.set(14, y, R[4])


def painted_bg(c, R=PAINT):
    """Painted corrugated steel cladding over a hazard-striped kerb."""
    for x in range(16):
        c.vline(x, 0, 13, R[3] if x % 4 == 0 else R[1] if x % 4 == 3 else R[2])
    for x in range(16):
        for y in (14, 15):
            c.set(x, y, GOLD[2] if (x + y) % 4 < 2 else DARK[0])


def enamel_bg(c, R=ENAMEL):
    """A pale enamelled equipment panel on a dark plinth."""
    c.rect(0, 0, 15, 13, R[2])
    c.hline(0, 15, 0, R[4]); c.vline(0, 0, 13, R[3]); c.vline(15, 0, 13, R[1])
    c.hline(0, 15, 13, R[0])
    c.hline(0, 15, 14, DARK[2]); c.hline(0, 15, 15, DARK[0])


def cleanroom_bg(c, R=WHITE):
    """White wall panels, eight pixels square, with fine seams."""
    c.rect(0, 0, 15, 15, R[3])
    for a in (0, 8):
        c.hline(0, 15, a, R[4]); c.vline(a, 0, 15, R[4])
        c.hline(0, 15, a + 7, R[1]); c.vline(a + 7, 0, 15, R[1])


def concrete_bg(c, R=CONCRETE):
    """Board-marked concrete with tie holes."""
    c.rect(0, 0, 15, 15, R[2])
    for y in (5, 11):
        c.hline(0, 15, y, R[1]); c.hline(0, 15, y + 1, R[3])
    for y in (2, 8, 14):
        c.set(3, y, R[0]); c.set(12, y, R[0])


def lamp(c, x, y, lit, on=LAMP_ON, off=LAMP_OFF):
    c.set(x, y, on if lit else off)


def fire(c, x0, y0, x1, y1):
    """A fire filling an opening: dark red at the top, orange, a hot core low in the middle."""
    c.rect(x0, y0, x1, y1, FIRE[1])
    c.rect(x0, y0 + 1, x1, y1, FIRE[2])
    if x1 - x0 >= 3:
        c.rect(x0 + 1, y0 + 2, x1 - 1, y1, FIRE[3])
        c.rect(x0 + (x1 - x0) // 2, y0 + 3, x1 - (x1 - x0) // 2, y1, HOT)
    else:
        c.rect(x0, y0 + 2, x1, y1, FIRE[4])


# ---- fire and masonry: hearth, furnaces, ovens --------------------------------------------------------------

@front('hearth')
def hearth(c, lit):
    """A ring of rounded field stones round the pit, logs in it, flames when lit."""
    masonry(c)
    rock = ramp('#BDB09A')
    c.ellipse(7.5, 15.5, 8.2, 10.6, STONE[0])
    for y in range(16):
        for x in range(16):
            nx, ny = (x - 7.5) / 7.4, (y - 15.5) / 9.8
            ix, iy = (x - 7.5) / 4.4, (y - 15.5) / 6.4
            d = nx * nx + ny * ny
            if d <= 1:
                if ix * ix + iy * iy <= 1:
                    c.set(x, y, SOOT[0])
                    continue
                t = math.atan2((15.5 - y) / 9.8, (x - 7.5) / 7.4) / math.pi * 5
                f = t - int(t)
                c.set(x, y, rock[0] if f < .13 else (rock[4] if x < 8 else rock[3]) if d > .62 else (rock[2] if x < 8 else rock[1]))
    c.rect(4, 14, 11, 15, DARKWOOD[1]); c.hline(4, 11, 14, DARKWOOD[3])
    c.set(4, 15, PALEWOOD[2]); c.set(11, 15, PALEWOOD[1])
    if lit:
        c.poly([(5, 13), (5, 11), (6, 12), (7, 9), (8, 11), (9, 10), (10, 12), (10, 13)], FIRE[2])
        c.set(7, 9, FIRE[1]); c.set(9, 10, FIRE[1]); c.set(5, 11, FIRE[1])
        c.rect(6, 13, 9, 13, FIRE[4]); c.rect(7, 11, 8, 13, HOT)
        c.hline(5, 10, 14, FIRE[3])
    else:
        c.hline(5, 10, 13, STONE[1]); c.hline(6, 8, 12, STONE[0])


@front('smelting_furnace')
def smelting_furnace(c, lit):
    """A clay shaft furnace: the round tapping hole and a leather bellows blowing into it."""
    clay_bg(c)
    c.ellipse(10, 9.5, 4.2, 4.2, CLAY[0])
    c.ellipse(10, 9.5, 3.4, 3.4, CLAY[4])
    c.ellipse(10.2, 9.7, 3.1, 3.1, CLAY[1])
    c.ellipse(10, 9.5, 2.5, 2.5, SOOT[0])
    if lit:
        c.ellipse(10, 9.5, 2.5, 2.5, FIRE[1])
        c.ellipse(10, 10, 2.1, 2, FIRE[3])
        c.rect(9, 10, 11, 11, HOT)
        c.vline(10, 13, 15, FIRE[3]); c.vline(11, 14, 15, FIRE[1])
    else:
        c.hline(9, 11, 11, STONE[1]); c.set(10, 10, STONE[0])
        c.vline(10, 14, 15, STONE[1])
    c.poly([(0, 7), (4, 9), (4, 10), (0, 12)], LEATHER[2])       # the bellows
    c.line(0, 7, 4, 9, WOOD[3]); c.line(0, 12, 4, 10, WOOD[0])
    c.vline(1, 9, 10, LEATHER[0]); c.vline(3, 9, 10, LEATHER[0])
    c.hline(5, 6, 9, IRON[3]); c.hline(5, 6, 10, IRON[0])


@front('glass_furnace')
def glass_furnace(c, lit):
    """Brick with two arched working holes over a stone sill; a blowpipe with its gather leans in."""
    masonry(c, BRICK)
    for x0 in (2, 9):
        c.rect(x0 - 1, 6, x0 + 5, 11, CLAY[3]); c.hline(x0, x0 + 4, 4, CLAY[4]); c.hline(x0 - 1, x0 + 5, 5, CLAY[3])
        c.vline(x0 + 5, 6, 11, CLAY[1]); c.set(x0 + 5, 5, CLAY[1])
        c.rect(x0, 6, x0 + 4, 11, SOOT[0]); c.hline(x0 + 1, x0 + 3, 5, SOOT[0])
        if lit:
            c.rect(x0, 6, x0 + 4, 11, FIRE[2]); c.hline(x0 + 1, x0 + 3, 5, FIRE[1])
            c.rect(x0 + 1, 7, x0 + 3, 11, FIRE[4]); c.rect(x0 + 1, 9, x0 + 3, 11, HOT)
        else:
            c.hline(x0 + 1, x0 + 3, 10, CLAY[0]); c.hline(x0, x0 + 4, 11, CLAY[1])
    c.hline(0, 15, 12, STONE[4]); c.hline(0, 15, 13, STONE[1])
    c.line(0, 15, 5, 10, IRON[3])
    gather = FIRE if lit else ramp('#8FC7B4')
    c.rect(5, 8, 6, 9, gather[3]); c.set(5, 8, gather[4]); c.set(6, 9, gather[1])


@front('coke_oven')
def coke_oven(c, lit):
    """The beehive's arched mouth, shut by iron doors: the draught slots and the seam glow when it is coking."""
    masonry(c, BRICK)
    for y in range(2, 16):
        for x in range(16):
            out = y >= 8 and 1 <= x <= 13 or ((x - 7) / 6.3) ** 2 + ((y - 8) / 5.3) ** 2 <= 1
            door = y >= 8 and 3 <= x <= 11 or ((x - 7) / 4.3) ** 2 + ((y - 8) / 3.6) ** 2 <= 1
            if door:
                c.set(x, y, DARK[3] if x == 3 or x == 8 else DARK[1] if x == 11 or x == 6 else DARK[2])
            elif out:
                c.set(x, y, CLAY[4] if x + y < 9 else CLAY[1] if x > 11 else CLAY[3])
    for x, y in ((1, 10), (1, 13), (12, 10), (12, 13)):
        c.hline(x, x + 1, y, CLAY[0])
    c.vline(7, 3, 4, CLAY[0]); c.set(3, 5, CLAY[0]); c.set(11, 5, CLAY[0])
    c.vline(7, 5, 15, FIRE[2] if lit else DARK[0])
    c.hline(4, 6, 9, IRON[3]); c.hline(8, 10, 9, IRON[3])                # strap hinges
    for x in (4, 9):
        c.hline(x, x + 1, 12, HOT if lit else SOOT[0])
        c.hline(x, x + 1, 13, FIRE[2] if lit else SOOT[0])
    c.hline(3, 11, 15, FIRE[1] if lit else DARK[0])


@front('still')
def still(c, lit):
    """A copper pot and helm on a brick firebox; the swan neck runs over to the worm tub, which drips into a bottle."""
    plate_bg(c)
    c.ball(5, 7.5, 4.6, 4.4, COPPER)
    c.rect(4, 2, 6, 3, COPPER[2]); c.vline(4, 2, 3, COPPER[4]); c.vline(6, 2, 3, COPPER[1])
    c.hline(3, 7, 1, COPPER[3]); c.set(3, 1, COPPER[4]); c.hline(8, 12, 1, COPPER[2]); c.set(13, 1, COPPER[1])
    c.vline(13, 2, 4, COPPER[2])
    c.rect(11, 5, 15, 10, PALEWOOD[2]); c.hline(11, 15, 5, PALEWOOD[4]); c.vline(13, 6, 10, PALEWOOD[1]); c.vline(15, 5, 10, PALEWOOD[0])
    c.hline(11, 15, 6, IRON[1]); c.hline(11, 15, 9, IRON[1])
    c.set(12, 11, COPPER[2])
    c.rect(11, 13, 13, 15, GLASS[1]); c.vline(11, 13, 15, GLASS[4])
    if lit:
        c.set(12, 12, WHITE[4]); c.rect(12, 14, 13, 15, (226, 190, 96))
    c.rect(0, 11, 9, 15, BRICK[2]); c.hline(0, 9, 11, BRICK[4]); c.hline(0, 9, 13, BRICK[0]); c.vline(9, 11, 15, BRICK[0])
    c.set(1, 12, BRICK[0]); c.vline(1, 14, 15, BRICK[0])
    c.rect(3, 12, 7, 15, IRON[0]); c.rect(4, 13, 6, 15, SOOT[0])
    if lit:
        c.rect(4, 13, 6, 15, FIRE[2]); c.vline(5, 14, 15, HOT); c.set(4, 15, FIRE[4]); c.set(6, 15, FIRE[4])


# ---- timber: benches, presses, wheels ------------------------------------------------------------------------

@front('workbench')
def workbench(c, lit):
    """A stout bench against a plank wall: a saw hung up, a vice on the corner, a board being worked, a candle."""
    timber_bg(c, vertical=True)
    c.rect(0, 8, 15, 9, PALEWOOD[2]); c.hline(0, 15, 8, PALEWOOD[4]); c.hline(0, 15, 10, PALEWOOD[0])
    c.rect(3, 11, 12, 15, TIMBER[0])
    for x0 in (1, 13):
        c.rect(x0, 11, x0 + 1, 15, PALEWOOD[2]); c.vline(x0, 11, 15, PALEWOOD[3]); c.vline(x0 + 1, 11, 15, PALEWOOD[1])
    c.hline(3, 12, 13, PALEWOOD[1])
    c.hline(2, 9, 2, STEEL[4]); c.hline(3, 9, 3, STEEL[3]); c.hline(5, 9, 4, STEEL[2])       # the saw
    c.dots([(2, 3), (4, 4), (6, 5), (8, 5)], STEEL[0])
    c.rect(10, 1, 12, 5, DARKWOOD[0]); c.set(11, 3, TIMBER[2]); c.vline(10, 1, 5, DARKWOOD[2])
    c.rect(1, 6, 3, 7, IRON[2]); c.hline(1, 3, 6, IRON[4]); c.set(2, 7, IRON[0])               # the vice
    c.hline(5, 10, 7, PALEWOOD[3]); c.set(11, 7, PALEWOOD[4])                                  # a board and a shaving
    c.vline(14, 6, 7, PAPER[2])                                                                # the candle
    if lit:
        c.set(14, 5, HOT); c.set(14, 4, FIRE[3])
        for x, y in ((13, 5), (15, 5), (13, 4), (15, 4), (14, 3)):
            c.set(x, y, mix(c.get(x, y), FIRE[4], .45))
    else:
        c.set(14, 5, SOOT[0])


@front('lathe')
def lathe(c, lit):
    """A pole lathe: two wooden poppets on a bed, a pale baluster turning between the centres, the cord running up."""
    timber_bg(c)
    work = ramp('#EAD09A')
    c.rect(0, 10, 15, 11, PALEWOOD[2]); c.hline(0, 15, 10, PALEWOOD[4]); c.hline(0, 15, 12, TIMBER[0])
    c.rect(1, 13, 2, 15, PALEWOOD[1]); c.rect(13, 13, 14, 15, PALEWOOD[1])
    c.box(0, 3, 3, 9, WOOD); c.box(12, 3, 15, 9, WOOD)
    c.vline(7, 0, 3, CLOTH[4])
    c.rect(4, 6, 11, 7, work[2])
    for x in (5, 6, 9, 10):
        c.vline(x, 4, 8, work[2]); c.set(x, 4, work[4]); c.set(x, 5, work[3]); c.set(x, 8, work[0])
    c.hline(7, 8, 6, work[3]); c.hline(7, 8, 7, work[1]); c.set(4, 6, IRON[1]); c.set(11, 6, IRON[1]); c.set(4, 7, IRON[0]); c.set(11, 7, IRON[0])
    c.line(9, 9, 12, 12, STEEL[4]); c.line(12, 12, 14, 14, DARKWOOD[0])
    if lit:
        c.hline(5, 10, 5, WHITE[4]); c.hline(5, 10, 6, work[4])
        c.dots([(6, 9), (8, 9), (5, 12), (8, 13)], work[4])


@front('screw_press')
def screw_press(c, lit):
    """Two posts and a head beam, an iron screw bearing a platen down on a slatted basket of fruit."""
    timber_bg(c)
    juice = ramp('#8E2F62')
    for x0 in (1, 12):
        c.rect(x0, 0, x0 + 2, 15, PALEWOOD[2]); c.vline(x0, 0, 15, PALEWOOD[4]); c.vline(x0 + 2, 0, 15, PALEWOOD[0])
    c.rect(1, 1, 14, 3, PALEWOOD[3]); c.hline(1, 14, 1, PALEWOOD[4]); c.hline(1, 14, 3, PALEWOOD[0])
    p = 9 if lit else 6
    for y in range(4, p):
        c.hline(7, 8, y, IRON[4] if y % 2 == 0 else IRON[1])
    c.hline(4, 11, 4, IRON[0]); c.set(4, 4, IRON[3])
    c.rect(4, p, 11, p + 1, PALEWOOD[3]); c.hline(4, 11, p + 1, DARKWOOD[0])
    for x in range(4, 12):
        c.vline(x, 10 if not lit else 11, 13, DARKWOOD[3] if x % 2 == 0 else DARKWOOD[1])
    c.hline(4, 11, 12, IRON[1])
    if not lit:
        c.hline(4, 11, 9, juice[3]); c.dots([(5, 9), (8, 9), (10, 9)], juice[1]); c.hline(5, 10, 8, juice[2])
    c.rect(3, 14, 12, 15, PALEWOOD[1]); c.hline(3, 12, 14, PALEWOOD[3])
    if lit:
        c.hline(4, 11, 14, juice[2]); c.dots([(5, 13), (8, 13), (10, 13)], juice[3]); c.vline(7, 15, 15, juice[3])


@front('printing_press')
def printing_press(c, lit):
    """A hand press: frame, short screw and bar, a dark platen over the stone bed where the sheet lies."""
    timber_bg(c)
    for x0 in (1, 13):
        c.rect(x0, 0, x0 + 1, 15, PALEWOOD[2]); c.vline(x0, 0, 15, PALEWOOD[4]); c.vline(x0 + 1, 0, 15, PALEWOOD[0])
    c.rect(1, 0, 14, 1, PALEWOOD[3]); c.hline(1, 14, 2, PALEWOOD[0])
    c.vline(7, 3, 5, IRON[4]); c.vline(8, 3, 5, IRON[1])
    c.line(8, 4, 12, 6, IRON[0]); c.set(12, 6, PALEWOOD[4])
    p = 7 if lit else 6
    c.rect(4, p, 11, p + 1, DARK[1]); c.hline(4, 11, p, DARK[3])
    if lit:
        c.vline(7, 6, 6, IRON[4]); c.vline(8, 6, 6, IRON[1])
    c.rect(3, 9, 12, 13, PAPER[3]); c.vline(12, 9, 13, PAPER[1]); c.hline(3, 12, 9, PAPER[4] if not lit else PAPER[3])
    if lit:
        for y in (10, 12):
            c.hline(4, 11, y, DARK[0])
        c.hline(4, 8, 11, DARK[1]); c.set(4, 10, RED[2])
    c.rect(2, 14, 13, 15, STONE[2]); c.hline(2, 13, 14, STONE[4]); c.hline(2, 13, 15, STONE[0])


@front('shipyard')
def shipyard(c, lit):
    """A hull on the stocks, bow sweeping up to the right: ribs still bare above the planking, fully planked when at work."""
    timber_bg(c)
    top = [4, 5, 6, 6, 6, 6, 6, 6, 6, 6, 6, 5, 5, 4, 3, 2]
    bot = [7, 9, 10, 11, 11, 11, 11, 11, 11, 11, 11, 10, 9, 8, 6, 3]
    for x in range(16):
        for y in range(top[x], bot[x] + 1):
            d = y - top[x]
            if not lit and d < 3:
                c.set(x, y, PALEWOOD[4] if x % 2 == 0 else DARKWOOD[0])
            else:
                c.set(x, y, PALEWOOD[0] if y == bot[x] else PALEWOOD[3] if y % 2 == 0 else PALEWOOD[2])
        c.set(x, top[x], PALEWOOD[4])
    c.hline(3, 10, 12, DARKWOOD[0])
    c.rect(4, 13, 5, 14, STONE[2]); c.rect(9, 13, 10, 14, STONE[2])
    c.line(1, 11, 0, 14, PALEWOOD[1]); c.line(13, 10, 15, 14, PALEWOOD[1])
    c.hline(0, 15, 15, DARKWOOD[0])
    if lit:
        c.vline(7, 1, 5, DARKWOOD[0]); c.rect(8, 1, 10, 2, RED[2])


@front('infirmary')
def infirmary(c, lit):
    """A white linen banner with a red cross hung on the plank wall, and a lantern beside it."""
    timber_bg(c, vertical=True)
    c.hline(1, 11, 1, DARKWOOD[0])
    c.rect(2, 2, 10, 13, WHITE[3]); c.vline(10, 2, 13, WHITE[1]); c.vline(2, 2, 13, WHITE[4])
    c.hline(2, 10, 14, WHITE[1]); c.rect(5, 13, 7, 14, TIMBER[0]); c.set(6, 12, TIMBER[0]); c.set(6, 15, TIMBER[0])
    c.rect(5, 4, 7, 10, RED[2]); c.rect(3, 6, 9, 8, RED[2])
    c.vline(7, 4, 5, RED[1]); c.vline(7, 9, 10, RED[1]); c.hline(3, 9, 8, RED[1]); c.vline(9, 6, 8, RED[1])
    c.hline(12, 14, 3, IRON[0]); c.vline(13, 1, 2, IRON[0])
    c.rect(12, 4, 14, 7, FIRE[4] if lit else SOOT[1]); c.hline(12, 14, 8, IRON[0])
    if lit:
        c.rect(13, 5, 13, 6, HOT)
    else:
        c.vline(13, 5, 6, SOOT[3])


def _wheel(c, turn, R):
    cx = cy = 7.5
    c.ellipse(cx, cy, 6.3, 6.3, TIMBER[0])
    for y in range(16):
        for x in range(16):
            d = math.hypot(x - cx, y - cy)
            if 4.7 < d <= 6.3:
                c.set(x, y, R[4] if (x - cx) + (y - cy) < -4 else R[3] if (x - cx) + (y - cy) < 2 else R[1])
    for k in range(8):
        a = turn + k * math.pi / 4
        ca, sa = math.cos(a), math.sin(a)
        if k < 4:
            c.line(cx - ca * 4.7, cy - sa * 4.7, cx + ca * 4.7, cy + sa * 4.7, R[3] if k % 2 == 0 else R[2])
        for r in (6.8, 7.4, 8.0):
            c.set(cx + ca * r, cy + sa * r, R[4])
    c.rect(7, 7, 8, 8, IRON[1]); c.set(7, 7, IRON[4])


@front('water_wheel')
def water_wheel(c, lit):
    """A paddle wheel with its foot in the race: it has turned and throws foam when running."""
    timber_bg(c)
    c.rect(0, 13, 15, 15, WATER[1])
    _wheel(c, math.pi / 8 if lit else 0, ramp('#E0BC7C'))
    for x in range(16):
        c.set(x, 14, WATER[2]); c.set(x, 15, WATER[1])
        if c.get(x, 13) in (TIMBER[0], WATER[1]):
            c.set(x, 13, WATER[3])
    if lit:
        c.dots([(1, 13), (2, 12), (13, 13), (14, 12), (5, 14), (10, 14)], WHITE[4])
        c.hline(0, 3, 15, WATER[3]); c.hline(8, 11, 15, WATER[3])
    else:
        c.hline(2, 5, 15, WATER[0]); c.hline(10, 13, 15, WATER[0])


def _sails(c, turn):
    cx = cy = 7.5
    for k in range(4):
        a = turn + k * math.pi / 2
        ca, sa = math.cos(a), math.sin(a)
        r = 2.6
        while r <= 9.5:
            w = .8
            while w <= 3.0:
                c.set(cx + ca * r - sa * w, cy + sa * r + ca * w, CLOTH[4] if w < 2.2 else CLOTH[1])
                w += .3
            r += .3
        r = 0
        while r <= 10:
            c.set(cx + ca * r, cy + sa * r, DARKWOOD[0])
            r += .3
    c.rect(7, 7, 8, 8, IRON[1]); c.set(7, 7, IRON[4])


@front('windmill')
def windmill(c, lit):
    """Four cloth sails on the stone tower: standing square when idle, swung round when the wind has them."""
    masonry(c)
    _sails(c, math.pi / 4 if lit else 0)


# ---- iron: machine tools, mills and converters ---------------------------------------------------------------

MG = ramp('#3F6E58')          # machine green
BRONZE = ramp('#B58C48')
RUST = ramp('#8A6048')


@front('boring_mill')
def boring_mill(c, lit):
    """A bronze cylinder seen end on, clamped to the bed, the boring bar and its cutter in the bore."""
    plate_bg(c)
    c.rect(0, 13, 15, 15, DARK[1]); c.hline(0, 15, 13, DARK[3])
    c.ball(7.5, 7, 6.4, 6.4, BRONZE)
    for k in range(6):
        a = k * math.pi / 3 + math.pi / 6
        c.set(7.5 + math.cos(a) * 5, 7 + math.sin(a) * 5, BRONZE[0])
    c.ellipse(7.5, 7, 3.6, 3.6, BRONZE[0])
    c.ellipse(7.5, 7, 3, 3, SOOT[0])
    if lit:
        c.ring(7.5, 7, 3.6, 2.9, BRONZE[4])
        c.hline(9, 10, 7, STEEL[3]); c.hline(9, 10, 6, STEEL[1])
        c.dots([(4, 13), (7, 12), (10, 13), (12, 12)], BRONZE[4])
    else:
        c.vline(7, 4, 5, STEEL[3]); c.vline(8, 4, 5, STEEL[1])
    c.rect(7, 6, 8, 7, STEEL[2]); c.set(7, 6, STEEL[4]); c.set(8, 7, STEEL[0])


@front('engine_lathe')
def engine_lathe(c, lit):
    """A green iron lathe: headstock and chuck, a steel bar between centres, the carriage, a belt from the line shaft."""
    plate_bg(c)
    c.rect(0, 10, 15, 11, MG[2]); c.hline(0, 15, 10, STEEL[4]); c.hline(0, 15, 12, MG[0])
    c.rect(1, 13, 3, 15, MG[1]); c.rect(12, 13, 14, 15, MG[1]); c.vline(1, 13, 15, MG[2]); c.vline(12, 13, 15, MG[2])
    c.box(0, 3, 4, 9, MG)
    for x in (1, 3):
        c.vline(x, 0, 2, LEATHER[2])
    c.set(1, 1 if lit else 0, LEATHER[4]); c.set(3, 0 if lit else 2, LEATHER[4])
    c.rect(2, 5, 3, 6, BRASS[2]); c.set(2, 5, BRASS[4])
    c.rect(5, 4, 6, 9, STEEL[2]); c.vline(5, 4, 9, STEEL[4]); c.hline(5, 6, 9, STEEL[0])
    c.rect(7, 6, 11, 7, STEEL[3]); c.hline(7, 11, 7, STEEL[1])
    c.box(12, 5, 15, 9, MG); c.set(15, 7, BRASS[3])
    c.rect(8, 8, 10, 9, MG[3]); c.set(9, 8, DARK[0])
    c.rect(7, 12, 10, 13, MG[2]); c.rect(8, 12, 9, 13, BRASS[2]); c.set(8, 12, BRASS[4])
    if lit:
        c.hline(7, 11, 6, WHITE[4])
        c.dots([(10, 8), (11, 9), (11, 5)], HOT); c.dots([(11, 8), (12, 4), (10, 4)], FIRE[3])


@front('milling_machine')
def milling_machine(c, lit):
    """A column-and-knee mill from the side: overarm, arbor and toothed cutter over the work on a slotted table."""
    plate_bg(c)
    M = ramp('#4F8A6C')
    c.rect(2, 14, 14, 15, M[0]); c.hline(2, 14, 14, M[1])
    c.rect(10, 0, 14, 13, M[2]); c.vline(10, 0, 13, M[3]); c.vline(14, 0, 13, M[0])
    c.rect(1, 0, 9, 1, M[3]); c.hline(1, 9, 0, M[4]); c.hline(1, 9, 2, M[0])
    c.rect(1, 2, 2, 5, M[2]); c.vline(2, 2, 5, M[0])
    c.hline(3, 9, 5, STEEL[4])
    c.ellipse(6, 5.5, 2.3, 2.3, STEEL[1])
    c.dots([(6, 3), (4, 4), (8, 4), (3, 6), (8, 7), (5, 8), (9, 5)] if not lit else [(5, 3), (3, 5), (8, 3), (4, 7), (9, 6), (7, 8), (6, 3)], STEEL[4])
    c.rect(5, 5, 6, 6, STEEL[3]); c.set(6, 6, DARK[0])
    c.rect(4, 8, 9, 9, BRASS[2]); c.hline(4, 9, 8, BRASS[4]); c.hline(5, 7, 8, STEEL[1])
    c.rect(1, 10, 10, 11, M[3]); c.hline(1, 10, 10, M[4]); c.hline(1, 10, 11, M[1])
    c.dots([(3, 11), (6, 11), (9, 11)], M[0])
    c.rect(5, 12, 9, 13, M[2]); c.rect(3, 12, 4, 13, BRASS[2]); c.set(3, 12, BRASS[4])
    c.set(12, 3, LAMP_ON if lit else M[0])
    if lit:
        c.dots([(3, 8), (2, 7), (3, 9), (2, 9)], BRASS[4]); c.dots([(4, 7), (8, 8)], HOT)


@front('bessemer_converter')
def bessemer_converter(c, lit):
    """The pear-shaped vessel on its trunnions, its nose leaning to the right: a jet of flame and sparks from the mouth in the blow."""
    plate_bg(c)
    for x0 in (0, 14):
        c.rect(x0, 9, x0 + 1, 15, STEEL[1]); c.vline(x0, 9, 15, STEEL[3])
    c.ball(7.5, 9.6, 5.2, 4.9, RUST)
    for y, x0 in ((5, 4), (4, 5), (3, 6), (2, 7), (1, 8)):
        c.hline(x0, 11, y, RUST[2]); c.set(x0, y, RUST[4]); c.set(x0 + 1, y, RUST[3]); c.set(11, y, RUST[0]); c.set(10, y, RUST[1])
    c.hline(8, 11, 1, SOOT[0]); c.hline(9, 10, 2, SOOT[0])
    c.hline(3, 12, 9, RUST[0]); c.hline(3, 12, 10, RUST[3])
    c.dots([(4, 10), (7, 10), (10, 10)], RUST[0])
    c.hline(0, 2, 9, IRON[4]); c.hline(13, 15, 9, IRON[4]); c.hline(0, 2, 10, IRON[1]); c.hline(13, 15, 10, IRON[1])
    if lit:
        c.hline(8, 11, 1, HOT); c.hline(9, 10, 2, FIRE[4]); c.hline(9, 12, 0, HOT)
        c.dots([(12, 1), (13, 0), (13, 1)], FIRE[4]); c.dots([(14, 0), (14, 1), (15, 0), (13, 2), (8, 0)], FIRE[2])
        c.dots([(15, 2), (14, 4), (6, 0), (13, 5), (5, 1)], HOT)


@front('rolling_mill')
def rolling_mill(c, lit):
    """Two steel rolls in a green housing with the screw-down above: a white-hot bar passes through when rolling."""
    plate_bg(c)
    c.rect(0, 14, 15, 15, DARK[1]); c.hline(0, 15, 14, DARK[3])
    c.rect(4, 3, 11, 13, SOOT[0])
    c.cyl_h(3, 4, 12, 7, STEEL); c.cyl_h(3, 9, 12, 12, STEEL)
    for x0 in (1, 12):
        c.rect(x0, 1, x0 + 2, 13, MG[2]); c.vline(x0, 1, 13, MG[3]); c.vline(x0 + 2, 1, 13, MG[0])
    c.rect(1, 1, 14, 2, MG[3]); c.hline(1, 14, 1, MG[4]); c.hline(1, 14, 3, MG[0])
    c.hline(5, 10, 0, BRASS[3]); c.set(5, 0, BRASS[4]); c.vline(7, 1, 3, STEEL[4]); c.vline(8, 1, 3, STEEL[1])
    if lit:
        c.hline(0, 15, 8, FIRE[3]); c.hline(3, 12, 8, HOT)
        for x in range(4, 12):
            c.set(x, 7, mix(STEEL[2], FIRE[3], .6)); c.set(x, 9, mix(STEEL[3], FIRE[3], .6))
    else:
        c.hline(4, 11, 8, SOOT[0])


@front('paper_machine')
def paper_machine(c, lit):
    """The dry end: two steel drying cylinders and a great reel of paper on its stand; the web runs over when working."""
    plate_bg(c)
    c.rect(0, 13, 15, 15, MG[1]); c.hline(0, 15, 13, MG[3])
    c.line(9, 8, 6, 13, MG[3]); c.line(10, 8, 13, 13, MG[1])
    for cy in (4.5, 10):
        c.ball(2.5, cy, 2.5, 2.5, STEEL)
    c.ball(9.5, 7, 5.3, 5.3, PAPER)
    c.ring(9.5, 7, 3.3, 2.6, PAPER[1])
    c.rect(9, 6, 10, 7, DARKWOOD[1]); c.set(9, 6, DARKWOOD[3])
    if lit:
        c.hline(0, 9, 1, PAPER[4]); c.hline(0, 5, 2, PAPER[1])
        c.vline(5, 3, 12, PAPER[3]); c.hline(0, 4, 12, PAPER[3])
        c.dots([(1, 0), (3, 7), (1, 7)], WHITE[4])


@front('cnc_machining_centre')
def cnc_machining_centre(c, lit):
    """An enclosed machine: a window on the spindle and the work, a control panel with its screen to the right."""
    plate_bg(c)
    c.rect(0, 1, 15, 13, ENAMEL[3]); c.hline(0, 15, 1, ENAMEL[4]); c.hline(0, 15, 13, ENAMEL[0])
    c.hline(0, 15, 11, FIRE[2]); c.hline(0, 15, 12, ENAMEL[1])
    c.rect(1, 3, 9, 10, DARK[0])
    c.rect(2, 4, 8, 9, (176, 220, 232) if lit else DARK[1])
    c.rect(4, 4, 6, 5, STEEL[2]); c.hline(4, 6, 4, STEEL[4]); c.vline(5, 6, 7, STEEL[0] if lit else STEEL[3])
    c.rect(3, 8, 7, 9, BRASS[2]); c.hline(3, 7, 8, BRASS[4])
    if lit:
        c.dots([(3, 6), (7, 6), (4, 7), (6, 7)], WATER[3])
    c.vline(10, 5, 8, DARK[1])
    c.rect(11, 3, 14, 6, DARK[0]); c.rect(12, 4, 13, 5, (110, 230, 200) if lit else DARK[1])
    c.set(12, 8, RED[2]); lamp(c, 14, 8, lit)
    c.hline(12, 14, 10, DARK[2])


# ---- mines and wells --------------------------------------------------------------------------------------------

@front('shaft_mine')
def shaft_mine(c, lit):
    """A timbered shaft mouth under a hand windlass: the bucket comes up loaded by lantern light when working."""
    timber_bg(c)
    c.rect(4, 8, 11, 15, SOOT[0])
    for x0 in (2, 12):
        c.rect(x0, 1, x0 + 1, 15, PALEWOOD[2]); c.vline(x0, 1, 15, PALEWOOD[4]); c.vline(x0 + 1, 1, 15, PALEWOOD[0])
    c.hline(2, 13, 7, PALEWOOD[3]); c.hline(4, 11, 8, DARKWOOD[0])
    c.cyl_h(4, 2, 11, 5, PALEWOOD)
    c.cyl_h(6, 2, 9, 5, CLOTH); c.vline(7, 2, 5, CLOTH[0])
    c.vline(14, 3, 5, IRON[0]); c.set(15, 5, IRON[0])
    by = 10 if lit else 12
    c.vline(8, 6, by - 1, CLOTH[2])
    c.rect(6, by, 9, by + 1, WOOD[2]); c.hline(6, 9, by, IRON[3]); c.hline(6, 9, by + 1, WOOD[0])
    if lit:
        c.hline(6, 9, by - 1, STONE[2]); c.set(7, by - 1, GOLD[4]); c.set(9, by - 1, STONE[0])
        c.set(5, 8, IRON[0]); c.set(5, 9, HOT); c.set(5, 10, FIRE[3]); c.set(4, 9, FIRE[1]); c.set(4, 10, FIRE[0])


def _sheave(c, cx, cy, turn, R):
    for k in range(2):
        a = turn + k * math.pi / 2
        c.line(cx - math.cos(a) * 2.8, cy - math.sin(a) * 2.8, cx + math.cos(a) * 2.8, cy + math.sin(a) * 2.8, R[2])
    for y in range(16):
        for x in range(16):
            d = math.hypot(x - cx, y - cy)
            if 2.5 < d <= 3.7:
                c.set(x, y, R[4] if (x - cx) + (y - cy) < -1 else R[1])
    c.set(cx, cy, R[4])


@front('deep_mine')
def deep_mine(c, lit):
    """A steel headframe from the side: the winding sheave on its tower, the backstay raking away, the red cage and its lamp below."""
    plate_bg(c)
    L = ramp('#CDD2DA')
    c.line(8, 7, 2, 14, L[1]); c.line(7, 7, 1, 14, L[3])
    c.hline(5, 8, 11, L[2])
    c.vline(9, 7, 14, L[3]); c.vline(13, 7, 14, L[1])
    c.hline(8, 14, 7, L[4]); c.hline(10, 12, 11, L[1])
    c.ellipse(11, 3.5, 3.6, 3.6, SOOT[1])
    _sheave(c, 11, 3.5, math.pi / 4 if lit else 0, L)
    c.vline(11, 7, 11, DARK[0])
    c.rect(10, 12, 12, 14, RED[2]); c.hline(10, 12, 12, RED[4]); c.vline(12, 13, 14, RED[1])
    c.set(11, 13, HOT if lit else DARK[0])
    c.hline(0, 15, 15, DARK[0])


def _derrick_edge(y):
    h = 1.2 + (y - 1) * 5.6 / 14
    return int(round(7.5 - h)), int(round(7.5 + h))


@front('drilling_rig')
def drilling_rig(c, lit):
    """A red-and-white lattice derrick over the drill string, crown block on top, the travelling block running down."""
    plate_bg(c)
    edge = _derrick_edge
    for y in range(1, 14):
        col = (RED, WHITE)[((y - 1) // 4) % 2]
        xl, xr = edge(y)
        t = ((y - 1) % 4) / 3
        if (y - 1) % 4 == 0:
            c.hline(xl, xr, y, col[2])
        elif ((y - 1) // 4) % 2 == 0:
            c.set(xl + (xr - xl) * t, y, col[2])
        else:
            c.set(xr - (xr - xl) * t, y, col[2])
        c.set(xl, y, col[4] if col is WHITE else col[3]); c.set(xr, y, col[2])
    c.vline(7, 2, 13, STEEL[4]); c.vline(8, 2, 13, STEEL[0])
    c.rect(6, 0, 9, 1, DARK[0]); c.hline(7, 8, 0, (255, 80, 60) if lit else RED[0])
    b = 9 if lit else 3
    c.rect(6, b, 9, b + 1, GOLD[2]); c.hline(6, 9, b, GOLD[4]); c.hline(6, 9, b + 1, GOLD[0])
    c.rect(1, 14, 14, 15, DARK[1]); c.hline(1, 14, 14, DARK[3])
    c.hline(6, 9, 14, BRASS[4] if lit else BRASS[1])
    if lit:
        c.hline(6, 9, 15, BRASS[2])


# ---- concrete and earth: water works, the cold store, the farm --------------------------------------------------------

@front('dam')
def dam(c, lit):
    """A steel sluice gate in its guides in the dam wall, screw hoist above: raised, with the water bursting under."""
    concrete_bg(c)
    G = ramp('#3F6480')
    c.rect(3, 0, 12, 15, SOOT[0])
    c.vline(3, 0, 15, STEEL[4]); c.vline(12, 0, 15, STEEL[1])
    g = 1 if lit else 7
    c.vline(7, 0, g, STEEL[4]); c.vline(8, 0, g, STEEL[0])
    c.hline(5, 10, 0, RED[2]); c.set(5, 0, RED[4])
    c.rect(4, g, 11, g + 8, G[2]); c.hline(4, 11, g, G[4]); c.vline(4, g, g + 8, G[3]); c.vline(11, g, g + 8, G[0])
    for y in (g + 3, g + 6):
        c.hline(4, 11, y, G[0]); c.hline(4, 11, y + 1, G[3])
    if lit:
        c.rect(4, 10, 11, 15, WATER[2]); c.hline(4, 11, 10, WATER[0])
        for x, y in ((5, 11), (7, 12), (8, 11), (10, 12)):
            c.vline(x, y, 15, WHITE[4])
        c.dots([(4, 15), (6, 15), (9, 15), (11, 15), (6, 14), (9, 14)], WHITE[3])
    else:
        c.hline(4, 11, 15, G[0])


@front('cold_store')
def cold_store(c, lit):
    """A heavy insulated door with strap hinges and a lever latch, set in concrete: rimed with frost when it is cold."""
    concrete_bg(c)
    ice = (214, 240, 255)
    c.rect(2, 0, 13, 15, DARK[0])
    c.rect(3, 1, 12, 15, STEEL[2]); c.hline(3, 12, 1, STEEL[4]); c.vline(3, 1, 15, STEEL[3]); c.vline(12, 1, 15, STEEL[0])
    c.rect(5, 3, 10, 13, STEEL[3]); c.hline(5, 10, 13, STEEL[1]); c.vline(10, 3, 13, STEEL[1]); c.hline(5, 10, 3, STEEL[4])
    for y in (3, 12):
        c.hline(2, 5, y, DARK[1]); c.set(2, y, DARK[3])
    c.rect(10, 7, 11, 9, DARK[0]); c.hline(8, 11, 8, BRASS[3]); c.set(8, 8, BRASS[4])
    c.rect(6, 5, 8, 6, (150, 220, 255) if lit else SOOT[2])
    if lit:
        c.dots([(4, 2), (4, 3), (6, 2), (9, 2), (9, 3), (9, 4), (11, 2), (7, 2)], ice)
        c.hline(3, 12, 15, ice); c.hline(3, 5, 14, ice); c.hline(10, 12, 14, ice); c.set(3, 13, ice); c.set(12, 13, ice)


def _earth(c):
    c.rect(0, 0, 15, 15, EARTH[2])
    for y in (2, 6, 10, 14):
        c.hline(0, 15, y, EARTH[1]); c.hline(0, 15, y + 1, EARTH[3])


@front('grain_field')
def grain_field(c, lit):
    """Furrowed soil: green shoots when the field stands idle, tall ripe ears of wheat when it is being worked."""
    _earth(c)
    for i, x in enumerate((1, 4, 7, 10, 13)):
        if lit:
            top = 1 + i % 2
            c.vline(x, top + 4, 15, GOLD[1]); c.vline(x + 1, top + 5, 15, GOLD[0])
            c.rect(x, top, x + 1, top + 4, GOLD[3]); c.vline(x, top, top + 4, GOLD[4])
            c.set(x + 1, top + 2, GOLD[1]); c.set(x + 1, top + 4, GOLD[1]); c.set(x, top + 1, GOLD[2]); c.set(x, top + 3, GOLD[2])
        else:
            top = 9 + i % 2
            c.vline(x, top, 15, GRASS[3]); c.set(x + 1, top + 1, GRASS[2]); c.set(x + 1, top + 2, GRASS[1])


@front('livestock_herd')
def livestock_herd(c, lit):
    """A post-and-rail pen on grass: empty when idle, a cow looking over the rail when the herd is kept."""
    c.rect(0, 0, 15, 15, GRASS[2])
    for x, y in ((3, 1), (9, 2), (13, 0), (5, 8), (10, 13), (3, 14), (7, 3)):
        c.vline(x, y, y + 1, GRASS[1]); c.set(x + 1, y, GRASS[3])
    for y in (6, 11):
        c.rect(0, y, 15, y + 1, PALEWOOD[2]); c.hline(0, 15, y, PALEWOOD[4]); c.hline(0, 15, y + 2, GRASS[0])
    for x0 in (1, 13):
        c.rect(x0, 3, x0 + 1, 15, PALEWOOD[2]); c.vline(x0, 3, 15, PALEWOOD[4]); c.vline(x0 + 1, 3, 15, PALEWOOD[0])
    if lit:
        hide, patch, nose = WHITE[4], (52, 44, 44), (232, 160, 160)
        c.rect(5, 2, 10, 9, hide); c.vline(10, 2, 9, WHITE[1])
        c.rect(3, 2, 4, 3, patch); c.rect(11, 2, 12, 3, patch)
        c.rect(5, 2, 6, 5, patch); c.rect(9, 2, 10, 4, patch)
        c.set(6, 4, WHITE[4]); c.set(9, 4, WHITE[4]); c.set(6, 5, (20, 20, 24)); c.set(9, 5, (20, 20, 24))
        c.rect(5, 7, 10, 9, nose); c.set(6, 8, (150, 80, 90)); c.set(9, 8, (150, 80, 90))
        c.hline(5, 10, 10, GRASS[0])


@front('irrigation_canal')
def irrigation_canal(c, lit):
    """A timber sluice across an earth ditch under turf: the board is lifted and the water runs when it is open."""
    _earth(c)
    c.rect(0, 0, 15, 1, GRASS[2]); c.hline(0, 15, 0, GRASS[3]); c.dots([(2, 2), (6, 2), (11, 2), (14, 2)], GRASS[1])
    c.rect(4, 4, 11, 15, EARTH[0])
    for x0 in (3, 11):
        c.rect(x0, 2, x0 + 1, 15, PALEWOOD[2]); c.vline(x0, 2, 15, PALEWOOD[4]); c.vline(x0 + 1, 2, 15, PALEWOOD[0])
    c.hline(3, 12, 2, PALEWOOD[4]); c.hline(3, 12, 3, PALEWOOD[1])
    g = 4 if lit else 9
    c.rect(5, g, 10, g + 5, PALEWOOD[2])
    for y in (g, g + 2, g + 4):
        c.hline(5, 10, y, PALEWOOD[3]); c.hline(5, 10, y + 1, PALEWOOD[1])
    c.vline(7, 3, g, IRON[1])
    if lit:
        c.rect(5, 10, 10, 15, WATER[2]); c.hline(5, 10, 10, WATER[0])
        c.vline(6, 11, 14, WATER[4]); c.vline(9, 12, 15, WATER[4])
        c.hline(0, 2, 15, WATER[2]); c.hline(13, 15, 15, WATER[2]); c.hline(5, 10, 15, WHITE[4])
    else:
        c.hline(5, 10, 15, WATER[0]); c.rect(5, 5, 10, 8, WATER[1]); c.hline(5, 10, 5, WATER[3])


# ---- stone: the engine house, laboratories and wards ---------------------------------------------------------------

@front('atmospheric_engine')
def atmospheric_engine(c, lit):
    """A beam engine in its stone house: the great rocking beam, a brass cylinder over the boiler fire, the pump rod in the shaft."""
    masonry(c)
    c.rect(0, 11, 6, 15, BRICK[2]); c.hline(0, 6, 11, BRICK[4]); c.hline(0, 6, 13, BRICK[0]); c.vline(6, 11, 15, BRICK[0])
    c.rect(2, 12, 4, 15, SOOT[0])
    if lit:
        c.rect(2, 13, 4, 15, FIRE[2]); c.vline(3, 14, 15, HOT); c.hline(2, 4, 12, FIRE[0])
    c.cyl_v(1, 6, 5, 10, BRASS); c.hline(1, 5, 6, BRASS[4]); c.hline(1, 5, 10, BRASS[0])
    c.rect(10, 10, 15, 15, SOOT[0]); c.hline(9, 15, 9, PALEWOOD[3]); c.vline(9, 10, 15, PALEWOOD[1])
    yl, yr = (4, 1) if lit else (2, 2)
    c.vline(3, yl + 2, 5, IRON[0]); c.vline(12, yr + 2, 15, PALEWOOD[2])
    c.rect(7, 4, 8, 7, IRON[1]); c.vline(7, 4, 7, IRON[3])
    for x in range(1, 15):
        y = int(round(yl + (yr - yl) * (x - 1) / 13))
        c.set(x, y, PALEWOOD[4]); c.set(x, y + 1, PALEWOOD[1])
    c.vline(1, yl - 1, yl + 2, PALEWOOD[3]); c.vline(14, max(0, yr - 1), yr + 2, PALEWOOD[2])
    c.set(7, 3 if lit else 2, IRON[4])
    if lit:
        c.dots([(5, 5), (6, 4), (6, 5), (5, 4)], WHITE[4])


@front('chemistry_laboratory')
def chemistry_laboratory(c, lit):
    """A bench with a round flask over a burner and a rack of coloured test tubes."""
    masonry(c, ASHLAR)
    liq = ramp('#4FB56A')
    c.rect(0, 13, 15, 15, DARKWOOD[1]); c.hline(0, 15, 13, DARKWOOD[3])
    c.hline(9, 15, 6, PALEWOOD[3]); c.hline(9, 15, 12, PALEWOOD[1]); c.vline(9, 6, 12, PALEWOOD[2]); c.vline(15, 6, 12, PALEWOOD[0])
    for x, col in ((10, RED), (12, BLUE), (14, GOLD)):
        c.vline(x, 3, 11, GLASS[4]); c.vline(x, 7, 11, col[2]); c.set(x, 7, col[4])
    c.ball(4.5, 8.5, 3.6, 3.4, GLASS)
    c.rect(4, 2, 5, 5, GLASS[2]); c.vline(4, 2, 5, GLASS[4]); c.hline(3, 6, 1, GLASS[3])
    for y in range(8, 12):
        for x in range(16):
            if ((x - 4.5) / 3.1) ** 2 + ((y - 8.5) / 2.9) ** 2 <= 1:
                c.set(x, y, liq[4] if y == 8 else liq[3] if x < 4 else liq[2] if x < 7 else liq[1])
    c.set(1, 12, IRON[0]); c.set(8, 12, IRON[0]); c.rect(4, 12, 5, 12, DARK[0])
    if lit:
        c.set(4, 12, (110, 180, 255)); c.set(5, 12, (190, 230, 255))
        c.dots([(3, 10), (5, 9), (6, 10)], WHITE[4]); c.dots([(5, 0), (6, 0)], WHITE[3])


@front('microbiology_laboratory')
def microbiology_laboratory(c, lit):
    """A black-and-brass microscope on the bench, a culture dish beside it; the lamp under the stage is lit when in use."""
    masonry(c, ASHLAR)
    K = ramp('#34343C')
    c.rect(0, 13, 15, 15, DARKWOOD[1]); c.hline(0, 15, 13, DARKWOOD[3])
    key = {'G': BRASS[3], 'g': BRASS[1], 'K': K[1], 'H': K[3], 'S': STEEL[4], 's': STEEL[1],
           'L': HOT if lit else STEEL[2], 'b': FIRE[4] if lit else ASHLAR[2]}
    c.grid([
        '.....Gg.........',
        '.....HK.........',
        '.....HKKKKK.....',
        '.....HK...HK....',
        '.....HK...HK....',
        '.....Gg...HK....',
        '.....Ss...HK....',
        '..SSSSSSS.HK....',
        '..sssssss.HK....',
        '.....L...HK.....',
        '..HHHHHHHHHH....',
        '..KKKKKKKKKK....',
    ], key, 0, 1)
    if lit:
        c.set(5, 9, FIRE[4]); c.set(6, 10, FIRE[2]); c.set(4, 10, FIRE[2])
    dish = (120, 220, 120) if lit else (120, 150, 120)
    c.hline(12, 15, 12, GLASS[3]); c.hline(13, 14, 11, dish); c.set(12, 11, GLASS[4]); c.set(15, 11, GLASS[1])


@front('electronics_laboratory')
def electronics_laboratory(c, lit):
    """An oscilloscope on the bench: a dark round-cornered screen and knobs; a green trace when it is on."""
    masonry(c, ASHLAR)
    case = ramp('#76828F')
    c.rect(0, 13, 15, 15, DARKWOOD[1]); c.hline(0, 15, 13, DARKWOOD[3])
    c.box(1, 2, 14, 12, case)
    c.rect(2, 3, 10, 11, DARK[0])
    c.rect(3, 4, 9, 10, (14, 52, 34) if lit else (36, 50, 46))
    if lit:
        c.hline(3, 9, 7, (30, 96, 60)); c.vline(6, 4, 10, (30, 96, 60))
        c.dots([(3, 7), (4, 5), (5, 4), (6, 5), (7, 8), (8, 10), (9, 8)], (130, 255, 150))
        c.dots([(4, 6), (6, 6), (7, 9), (9, 9)], (70, 190, 100))
    else:
        c.set(4, 5, (70, 88, 82)); c.set(5, 5, (56, 72, 68))
    for y in (4, 7):
        c.rect(12, y, 13, y + 1, DARK[0]); c.set(12, y, WHITE[4])
    c.set(12, 10, (255, 96, 70) if lit else RED[0]); c.set(13, 10, BRASS[3])


@front('hospital')
def hospital(c, lit):
    """A dressed-stone front: the red cross on its white sign over the door, a tall window either side, lit at night."""
    masonry(c, ASHLAR)
    win = (255, 226, 140) if lit else (60, 76, 108)
    for x0 in (0, 12):
        c.rect(x0, 9, x0 + 3, 14, WHITE[4]); c.vline(x0 + 3, 9, 14, WHITE[1]); c.hline(x0, x0 + 3, 14, WHITE[1])
        c.rect(x0 + 1, 10, x0 + 2, 13, win)
        if lit:
            c.set(x0 + 1, 10, HOT)
        else:
            c.set(x0 + 1, 10, (96, 116, 150))
    c.rect(5, 9, 10, 15, DARKWOOD[0]); c.rect(6, 10, 9, 15, DARKWOOD[2]); c.vline(6, 10, 15, DARKWOOD[3])
    c.vline(8, 10, 15, DARKWOOD[0]); c.set(9, 12, BRASS[4])
    c.rect(4, 0, 11, 7, WHITE[4]); c.vline(11, 0, 7, WHITE[1]); c.hline(4, 11, 7, WHITE[1])
    c.rect(7, 1, 8, 6, RED[2]); c.rect(5, 3, 10, 4, RED[2]); c.hline(5, 10, 4, RED[1]); c.set(8, 5, RED[1]); c.set(8, 6, RED[1])


@front('blood_bank')
def blood_bank(c, lit):
    """A white refrigerated cabinet: bags of blood hanging behind its glass door, a red drop on the panel below."""
    masonry(c, ASHLAR)
    c.rect(1, 0, 14, 15, WHITE[3]); c.vline(1, 0, 15, WHITE[4]); c.vline(14, 0, 15, WHITE[1]); c.hline(1, 14, 0, WHITE[4])
    c.rect(2, 1, 13, 9, DARK[1])
    c.rect(3, 2, 12, 8, (206, 232, 240) if lit else (54, 66, 88))
    c.hline(3, 12, 2, STEEL[1])
    for x0 in (4, 7, 10):
        c.set(x0, 3, STEEL[1]); c.rect(x0, 4, x0 + 1, 7, RED[2]); c.vline(x0, 4, 7, RED[3]); c.set(x0 + 1, 7, RED[0])
        c.set(x0 + 1, 5, WHITE[4])
    c.hline(1, 14, 10, WHITE[1])
    c.set(4, 11, RED[2]); c.rect(3, 12, 5, 13, RED[2]); c.set(4, 14, RED[1]); c.set(3, 12, RED[4]); c.set(5, 13, RED[1])
    c.vline(12, 11, 13, STEEL[1])
    lamp(c, 8, 12, lit); c.hline(7, 9, 14, WHITE[1])


# ---- painted steel: process plant and the grid ---------------------------------------------------------------------

@front('chemical_plant')
def chemical_plant(c, lit):
    """A jacketed steel reactor with its stirrer motor and sight glass, a yellow process line and a red valve wheel."""
    painted_bg(c)
    c.cyl_v(2, 3, 9, 12, STEEL)
    for x in (2, 9):
        c.set(x, 3, PAINT[2]); c.set(x, 12, PAINT[2])
    c.hline(3, 8, 2, STEEL[3]); c.hline(4, 6, 2, STEEL[4])
    c.hline(2, 9, 5, STEEL[0])
    c.vline(2, 13, 13, DARK[0]); c.vline(9, 13, 13, DARK[0])
    c.rect(5, 0, 6, 1, DARK[1]); c.set(5, 0, DARK[3])
    c.rect(5, 7, 6, 10, SOOT[0])
    if lit:
        c.rect(5, 8, 6, 10, (110, 230, 120)); c.set(5, 8, (200, 255, 200))
    else:
        c.rect(5, 10, 6, 10, (60, 120, 70))
    c.hline(10, 13, 6, GOLD[3]); c.vline(13, 6, 13, GOLD[2]); c.set(13, 6, GOLD[4]); c.hline(10, 12, 7, GOLD[0])
    c.rect(12, 9, 14, 10, RED[2]); c.hline(12, 14, 9, RED[4]); c.set(13, 8, RED[2])
    lamp(c, 12, 2, lit); c.set(11, 2, DARK[0]); c.set(13, 2, DARK[0])


@front('oil_refinery')
def oil_refinery(c, lit):
    """A tall fractionating column with its tray bands and four side draws, light to heavy; a flare burns when on stream."""
    painted_bg(c)
    c.cyl_v(5, 1, 9, 13, STEEL)
    c.hline(6, 8, 0, STEEL[3])
    for y in (4, 7, 10):
        c.hline(5, 9, y, STEEL[0])
    c.vline(13, 2, 13, DARK[1])
    for y, col in ((2, PAPER), (5, GOLD), (8, COPPER), (11, SOOT)):
        c.hline(10, 12, y, col[3]); c.set(13, y, col[2])
    c.hline(4, 10, 13, DARK[0])
    c.vline(2, 3, 13, DARK[0]); c.hline(1, 3, 13, DARK[0])
    if lit:
        c.set(2, 2, HOT); c.set(2, 1, FIRE[3]); c.set(1, 1, FIRE[2]); c.set(2, 0, FIRE[2]); c.set(3, 2, FIRE[2]); c.set(1, 2, FIRE[3])
    else:
        c.set(2, 2, DARK[2])


@front('air_separation_plant')
def air_separation_plant(c, lit):
    """The tall white cold box with its snowflake, an oxygen line and a nitrogen line leaving it; frosted when it is cold."""
    painted_bg(c)
    ice = (222, 244, 255)
    c.rect(4, 0, 12, 13, WHITE[3]); c.vline(4, 0, 13, WHITE[4]); c.vline(12, 0, 13, WHITE[1])
    c.hline(4, 12, 7, WHITE[1]); c.hline(5, 11, 8, WHITE[4])
    snow = (70, 170, 245) if lit else (140, 156, 176)
    c.vline(8, 1, 5, snow); c.hline(6, 10, 3, snow)
    c.dots([(6, 1), (7, 2), (9, 4), (10, 5), (10, 1), (9, 2), (7, 4), (6, 5)], snow)
    c.hline(0, 3, 10, BLUE[3]); c.vline(1, 10, 13, BLUE[2]); c.set(1, 10, BLUE[4])
    c.hline(13, 15, 10, GREEN[3]); c.vline(14, 10, 13, GREEN[2]); c.set(14, 10, GREEN[4])
    lamp(c, 6, 11, lit); c.rect(9, 10, 10, 11, DARK[0]); c.set(9, 10, WHITE[4])
    if lit:
        c.hline(4, 12, 13, ice); c.dots([(5, 12), (8, 12), (11, 12), (0, 9), (2, 9), (13, 9), (15, 9), (1, 12), (14, 12)], ice)


@front('electric_arc_furnace')
def electric_arc_furnace(c, lit):
    """A squat riveted shell with three graphite electrodes coming down through the roof: the arc and the charge glow when melting."""
    painted_bg(c)
    shell = ramp('#6A5850')
    K = ramp('#33333A')
    c.cyl_h(1, 8, 14, 13, shell)
    c.hline(2, 13, 7, shell[3]); c.hline(4, 11, 6, shell[3]); c.hline(4, 11, 6, shell[4] if not lit else FIRE[3])
    c.dots([(2, 10), (5, 10), (10, 10), (13, 10)], shell[0])
    for x0 in (4, 7, 10):
        c.rect(x0, 0, x0 + 1, 5, K[1]); c.vline(x0, 0, 5, K[3]); c.hline(x0, x0 + 1, 2, COPPER[3])
    c.rect(6, 9, 9, 12, SOOT[0]); c.hline(6, 9, 13, DARK[0])
    if lit:
        c.hline(2, 13, 7, FIRE[2])
        for x0 in (4, 7, 10):
            c.hline(x0, x0 + 1, 5, HOT)
        c.dots([(6, 5), (9, 5), (6, 4), (9, 4)], (170, 220, 255)); c.dots([(6, 6), (9, 6)], HOT)
        c.rect(6, 9, 9, 12, FIRE[2]); c.rect(7, 10, 8, 12, HOT); c.hline(6, 9, 9, FIRE[1])


@front('electric_grid')
def electric_grid(c, lit):
    """A substation: two porcelain insulators carrying the busbar over a finned transformer, and the lightning sign."""
    painted_bg(c)
    P = ramp('#9A5236')
    c.hline(0, 15, 1, COPPER[4] if lit else COPPER[2])
    for x0 in (2, 13):
        c.vline(x0, 1, 2, STEEL[4])
        for y in range(3, 10):
            if y % 2:
                c.hline(x0 - 1, x0 + 1, y, P[2]); c.set(x0 - 1, y, P[4]); c.set(x0 + 1, y, P[0])
            else:
                c.set(x0, y, P[1])
    c.rect(0, 10, 15, 13, DARK[2]); c.hline(0, 15, 10, DARK[4])
    for x in range(1, 15, 2):
        c.vline(x, 11, 13, DARK[0])
    sign = (255, 222, 60) if lit else GOLD[1]
    c.rect(5, 2, 10, 9, DARK[0]); c.rect(5, 3, 10, 8, sign)
    c.grid(['...XX.', '..XX..', '.XXXX.', '..XX..', '.XX...', '.X....'], {'X': DARK[0]}, 5, 3)
    if lit:
        c.dots([(4, 1), (11, 1)], HOT); c.dots([(4, 0), (11, 0), (4, 2), (11, 2)], (170, 220, 255))


# ---- enamelled panels: the precision plant ---------------------------------------------------------------------------

def _bell(x, cx=7.5, half=5, rise=4, top=1):
    """Top row of a domed bell at column x."""
    return top + int(round(rise * (1 - math.sqrt(max(0, 1 - ((x - cx) / half) ** 2)))))


@front('fermentation_plant')
def fermentation_plant(c, lit):
    """A stainless fermenter with a domed head and a brass-rimmed sight port: the broth works and bubbles when it is running."""
    enamel_bg(c)
    broth = ramp('#C98A2C')
    c.rect(2, 2, 13, 13, DARK[1]); c.hline(3, 12, 1, DARK[1]); c.hline(5, 10, 0, DARK[1])
    c.cyl_v(3, 3, 12, 12, STEEL)
    for x in range(4, 12):
        c.set(x, 2, c.get(x, 3))
    for x in range(6, 10):
        c.set(x, 1, c.get(x, 3))
    c.hline(3, 12, 4, STEEL[0])
    c.ellipse(7.5, 8.5, 3.4, 3.4, BRASS[1])
    c.ring(7.5, 8.5, 3.4, 2.4, BRASS[3])
    c.ellipse(7.5, 8.5, 2.4, 2.4, broth[3] if lit else broth[0])
    if lit:
        c.hline(6, 9, 7, broth[4]); c.dots([(7, 9), (9, 8), (6, 10)], WHITE[4])
    else:
        c.hline(6, 9, 10, broth[1])
    lamp(c, 13, 14, lit)


@front('high_vacuum_system')
def high_vacuum_system(c, lit):
    """A big vacuum gauge over the pump flange, its scale banded red to green: the needle swings over to the green when pumped down."""
    enamel_bg(c)
    c.ellipse(7.5, 6, 5.7, 5.7, DARK[0])
    for y in range(16):
        for x in range(16):
            d = math.hypot(x - 7.5, y - 6)
            if d <= 4.8:
                band = d > 3.3 and y <= 6
                c.set(x, y, WHITE[4] if not band else GREEN[3] if x < 6 else GOLD[3] if x < 10 else RED[2])
    if lit:
        c.line(7.5, 7, 4.3, 4.4, DARK[0])
    else:
        c.line(7.5, 7, 10.7, 4.4, DARK[0])
    c.rect(7, 7, 8, 8, DARK[1]); c.hline(6, 9, 10, DARK[3])
    c.rect(3, 12, 12, 13, STEEL[2]); c.hline(3, 12, 12, STEEL[4]); c.dots([(4, 13), (7, 13), (8, 13), (11, 13)], DARK[0])
    lamp(c, 13, 14, lit)


@front('siemens_reactor')
def siemens_reactor(c, lit):
    """A steel bell jar with a viewing port on the hairpin rods inside: grey silicon cold, glowing orange-white when growing."""
    enamel_bg(c)
    for x in range(2, 14):
        c.vline(x, _bell(min(max(x, 3), 12)) - 1, 12, DARK[1])
    for x in range(3, 13):
        t = (x - 3) / 9
        c.vline(x, _bell(x), 12, STEEL[3 if t < .2 else 4 if t < .35 else 2 if t < .65 else 1 if t < .9 else 0])
    c.hline(1, 14, 13, DARK[0])
    c.rect(5, 4, 10, 11, DARK[0])
    c.rect(6, 5, 9, 11, (104, 36, 22) if lit else SOOT[0])
    rod = HOT if lit else SILICON[3]
    c.vline(6, 6, 11, rod); c.vline(9, 6, 11, rod); c.hline(6, 9, 5, rod)
    if lit:
        c.rect(7, 6, 8, 11, FIRE[1]); c.set(6, 5, FIRE[4]); c.set(9, 5, FIRE[4])
    lamp(c, 13, 14, lit)


@front('ultrapure_water_system')
def ultrapure_water_system(c, lit):
    """Three blue-capped filter housings on a steel manifold: clear and full of water when the loop is running."""
    enamel_bg(c)
    c.hline(1, 14, 2, STEEL[4]); c.hline(1, 14, 3, STEEL[0])
    for x0 in (2, 7, 12):
        c.rect(x0, 4, x0 + 2, 4, BLUE[2]); c.set(x0, 4, BLUE[4])
        if lit:
            c.rect(x0, 5, x0 + 2, 11, WATER[3]); c.vline(x0, 5, 11, WATER[4]); c.vline(x0 + 2, 5, 11, WATER[1])
        else:
            c.rect(x0, 5, x0 + 2, 11, (150, 166, 178)); c.vline(x0, 5, 11, (186, 198, 206)); c.vline(x0 + 2, 5, 11, (112, 128, 142))
        c.vline(x0 + 1, 6, 10, WHITE[4])
        c.hline(x0, x0 + 2, 12, BLUE[1])
    if lit:
        c.dots([(5, 6), (10, 9)], WATER[3])
    lamp(c, 13, 14, lit)


@front('vacuum_evaporator')
def vacuum_evaporator(c, lit):
    """A glass bell jar on its baseplate: a filament boat between two posts, glowing and throwing metal up when it is firing."""
    enamel_bg(c)
    for x in range(3, 13):
        c.vline(x, _bell(x), 12, (64, 84, 104))
        c.set(x, _bell(x), GLASS[3])
    c.vline(3, _bell(3), 12, GLASS[4]); c.vline(12, _bell(12), 12, GLASS[1])
    c.vline(5, 4, 7, GLASS[3])
    c.hline(2, 13, 13, DARK[1])
    c.hline(6, 9, 3, STEEL[3])
    c.vline(6, 9, 12, COPPER[2]); c.vline(9, 9, 12, COPPER[1])
    c.hline(6, 9, 9, HOT if lit else IRON[1])
    if lit:
        c.hline(6, 9, 4, GOLD[3]); c.hline(7, 8, 8, FIRE[2]); c.dots([(7, 6), (8, 7), (8, 5)], GOLD[4])
    lamp(c, 13, 14, lit)


@front('zone_refiner')
def zone_refiner(c, lit):
    """A long quartz tube with the ingot in it and a copper heating coil on its carriage: a molten zone glows under the coil."""
    enamel_bg(c)
    c.cyl_h(0, 5, 15, 9, GLASS)
    c.hline(1, 14, 7, SILICON[3]); c.hline(1, 14, 8, SILICON[1])
    for x0 in (0, 14):
        c.rect(x0, 4, x0 + 1, 10, STEEL[2]); c.vline(x0, 4, 10, STEEL[4]); c.hline(x0, x0 + 1, 10, STEEL[0])
    if lit:
        c.hline(5, 10, 6, FIRE[3]); c.hline(5, 10, 7, HOT); c.hline(5, 10, 8, FIRE[4]); c.hline(5, 10, 9, FIRE[2])
    for x in (5, 7, 9):
        c.rect(x, 3, x + 1, 5, COPPER[2]); c.vline(x, 3, 5, COPPER[4])
        c.rect(x, 9 if not lit else 10, x + 1, 11, COPPER[1])
    c.rect(4, 11, 11, 12, DARK[1]); c.hline(4, 11, 11, DARK[3])
    lamp(c, 13, 14, lit)


@front('mask_aligner')
def mask_aligner(c, lit):
    """A wafer under a square mask plate with two alignment crosses, the split-field microscope above: violet under exposure."""
    enamel_bg(c)
    K = ramp('#34343C')
    c.rect(1, 4, 14, 13, DARK[1]); c.hline(1, 14, 4, DARK[3])
    c.ellipse(7.5, 8.7, 4.6, 4, SILICON[2])
    for x in range(3, 13):
        for y in range(5, 13):
            if x in (3, 12) or y in (5, 12):
                c.set(x, y, BRASS[3] if x == 3 or y == 5 else BRASS[1])
    for cx in (5, 10):
        c.vline(cx, 8, 10, GOLD[4]); c.hline(cx - 1, cx + 1, 9, GOLD[4])
    if lit:
        for x in range(4, 12):
            for y in range(6, 12):
                c.set(x, y, mix(c.get(x, y), (150, 80, 255), .55))
    for x0 in (4, 10):
        c.rect(x0, 0, x0 + 1, 3, K[1]); c.vline(x0, 0, 3, K[3])
    c.hline(6, 9, 1, K[2]); c.rect(7, 0, 8, 0, BRASS[3])
    lamp(c, 13, 14, lit)


@front('cmp_polisher')
def cmp_polisher(c, lit):
    """Seen from the side: a wide platen with its dark pad on a cabinet, the carrier head pressing a wafer down on it, the slurry feed."""
    enamel_bg(c)
    P = ramp('#474C5A')
    c.rect(2, 11, 13, 13, DARK[2]); c.hline(2, 13, 11, DARK[0]); c.vline(2, 11, 13, DARK[3]); c.vline(13, 11, 13, DARK[0])
    c.rect(0, 9, 15, 10, STEEL[2]); c.hline(0, 15, 9, STEEL[4]); c.hline(0, 15, 10, STEEL[0])
    c.hline(0, 15, 8, P[1]); c.hline(0, 7, 8, P[2])
    c.rect(7, 0, 8, 2, DARK[1]); c.vline(7, 0, 2, DARK[3]); c.hline(9, 15, 1, DARK[2]); c.hline(9, 15, 0, DARK[4])
    c.rect(4, 3, 11, 7, DARK[0])
    c.cyl_v(5, 3, 10, 6, STEEL); c.hline(5, 10, 3, STEEL[4]); c.hline(5, 10, 7, BRASS[3]); c.set(5, 7, BRASS[4]); c.set(10, 7, BRASS[1])
    c.vline(2, 1, 5, DARK[2]); c.hline(0, 2, 1, DARK[2]); c.set(2, 6, DARK[0])
    if lit:
        c.set(2, 7, WHITE[4]); c.hline(0, 3, 8, WHITE[4]); c.hline(12, 14, 8, WHITE[3])
        c.dots([(3, 9), (8, 9), (13, 9)], WHITE[4]); c.dots([(4, 10), (9, 10), (14, 10)], STEEL[3])
    lamp(c, 13, 14, lit)


@front('cvd_reactor')
def cvd_reactor(c, lit):
    """A steel chamber fed by three coloured gas lines: through the port, the showerhead over a wafer on its glowing susceptor."""
    enamel_bg(c)
    for x0, col in ((3, GREEN), (7, GOLD), (11, RED)):
        c.rect(x0, 0, x0 + 1, 3, col[2]); c.vline(x0, 0, 3, col[4]); c.hline(x0, x0 + 1, 2, DARK[0])
    c.box(1, 4, 14, 13, STEEL)
    c.rect(3, 6, 12, 11, DARK[0])
    c.rect(4, 7, 11, 11, (58, 30, 64) if lit else SOOT[0])
    c.hline(4, 11, 7, STEEL[4])
    c.hline(5, 10, 10, SILICON[4] if lit else SILICON[2]); c.hline(4, 11, 11, FIRE[3] if lit else DARK[2])
    if lit:
        c.dots([(5, 8), (7, 9), (9, 8), (10, 9), (6, 9)], (255, 150, 220))
    lamp(c, 13, 14, lit)


@front('ion_implanter')
def ion_implanter(c, lit):
    """A beamline: the high-voltage source cabinet, the red analysing magnet astride the pipe, the wafer in the end station."""
    enamel_bg(c)
    c.box(0, 4, 4, 12, DARK)
    c.rect(1, 6, 3, 10, GOLD[3]); c.grid(['.X.', 'XX.', '.XX', '.X.'], {'X': DARK[0]}, 1, 6)
    c.cyl_h(5, 7, 11, 9, STEEL)
    c.rect(6, 3, 9, 6, RED[2]); c.hline(6, 9, 3, RED[4]); c.vline(6, 3, 6, RED[3]); c.vline(9, 3, 6, RED[1])
    c.rect(6, 10, 9, 12, RED[2]); c.vline(6, 10, 12, RED[3]); c.hline(6, 9, 12, RED[0]); c.vline(9, 10, 12, RED[1])
    c.hline(6, 9, 6, COPPER[3]); c.hline(6, 9, 10, COPPER[3])
    c.ellipse(12.6, 8, 2.8, 4.2, DARK[1]); c.ellipse(12.6, 8, 1.9, 3.1, SILICON[3]); c.vline(12, 6, 10, SILICON[4])
    if lit:
        c.hline(5, 11, 8, (255, 130, 230)); c.rect(12, 7, 13, 9, (255, 214, 250)); c.set(4, 8, (255, 130, 230))
    lamp(c, 13, 14, lit)


@front('plasma_etcher')
def plasma_etcher(c, lit):
    """A bolted round viewport in a steel chamber door: dark with the wafer on its chuck, a violet plasma glowing over it when etching."""
    enamel_bg(c)
    c.box(1, 0, 14, 13, STEEL)
    c.ellipse(7.5, 6.5, 5.6, 5.6, DARK[0])
    for k in range(8):
        a = math.pi / 8 + k * math.pi / 4
        c.set(7.5 + math.cos(a) * 4.9, 6.5 + math.sin(a) * 4.9, BRASS[4])
    for y in range(16):
        for x in range(16):
            d = math.hypot(x - 7.5, y - 6.5)
            if d <= 3.9:
                if lit:
                    e = math.hypot(x - 7.5, (y - 6) * 1.4)
                    c.set(x, y, (250, 214, 255) if e < 1.6 else (206, 110, 244) if e < 3 else (112, 52, 172))
                else:
                    c.set(x, y, (46, 50, 70))
    if not lit:
        c.set(5, 4, (96, 106, 130)); c.set(6, 4, (72, 80, 104))
    c.hline(5, 10, 9, SILICON[4] if lit else SILICON[2]); c.hline(6, 9, 10, DARK[1])
    lamp(c, 13, 14, lit)


@front('wafer_stepper')
def wafer_stepper(c, lit):
    """A projection column: lamp house, the reticle on its stage, a brass-banded reduction lens tapering down to the wafer."""
    enamel_bg(c)
    K = ramp('#34343C')
    c.vline(2, 3, 13, DARK[2]); c.vline(13, 3, 13, DARK[1])
    c.rect(5, 0, 10, 2, K[1]); c.hline(5, 10, 0, K[3]); c.hline(7, 8, 1, HOT if lit else K[0])
    c.hline(2, 13, 3, DARK[2]); c.hline(4, 11, 3, (150, 222, 255) if lit else GLASS[1])
    c.rect(4, 4, 11, 7, DARK[0]); c.rect(5, 8, 10, 10, DARK[0]); c.rect(6, 11, 9, 11, DARK[0])
    c.cyl_v(5, 4, 10, 7, STEEL); c.hline(5, 10, 5, BRASS[3]); c.set(5, 5, BRASS[4]); c.set(10, 5, BRASS[1])
    c.cyl_v(6, 8, 9, 10, STEEL); c.hline(6, 9, 8, STEEL[0])
    c.rect(7, 11, 8, 11, K[2])
    c.hline(3, 12, 13, DARK[0]); c.hline(3, 12, 12, SILICON[3])
    if lit:
        c.hline(7, 8, 12, (200, 244, 255)); c.set(6, 12, (120, 190, 255)); c.set(9, 12, (120, 190, 255))
    lamp(c, 13, 14, lit)


@front('duv_scanner')
def duv_scanner(c, lit):
    """A big white enclosure: a tinted window on the stage, the wafer cassette port, a signal tower; a violet beam when exposing."""
    enamel_bg(c)
    c.rect(0, 3, 15, 13, WHITE[3]); c.hline(0, 15, 3, WHITE[4]); c.hline(0, 15, 13, WHITE[0]); c.vline(9, 4, 12, WHITE[1])
    c.rect(1, 5, 7, 10, DARK[0])
    c.rect(2, 6, 6, 9, (92, 58, 170) if lit else (40, 40, 64))
    c.rect(3, 6, 5, 6, STEEL[2]); c.hline(2, 6, 9, SILICON[3])
    if lit:
        c.hline(2, 6, 8, (214, 170, 255)); c.vline(4, 7, 8, (240, 220, 255))
    c.hline(1, 7, 12, (120, 84, 200))
    c.rect(11, 5, 14, 11, DARK[1]); c.hline(11, 14, 5, DARK[3])
    for y in (7, 9):
        c.hline(12, 13, y, SILICON[4])
    c.vline(13, 0, 2, DARK[0]); c.vline(12, 0, 2, DARK[0])
    c.set(12, 0, (110, 44, 44)); c.set(12, 1, (240, 180, 40) if not lit else (120, 92, 30)); c.set(12, 2, LAMP_ON if lit else LAMP_OFF)
    lamp(c, 13, 14, lit)


# ---- cleanroom panels ------------------------------------------------------------------------------------------------------

@front('cleanroom')
def cleanroom(c, lit):
    """White sealed panels: a fan filter grille overhead, a window on the yellow-lit room with a gowned figure, an airlock door."""
    cleanroom_bg(c)
    glass = (246, 214, 92) if lit else (72, 88, 112)
    c.rect(1, 0, 14, 2, STEEL[2]); c.hline(1, 14, 0, STEEL[4]); c.hline(1, 14, 2, STEEL[0])
    for x in range(2, 14, 2):
        c.set(x, 1, DARK[0])
    c.rect(1, 5, 8, 12, STEEL[1]); c.rect(2, 6, 7, 11, glass)
    if lit:
        c.rect(4, 7, 5, 8, WHITE[4]); c.rect(3, 9, 6, 11, WHITE[4]); c.hline(4, 5, 8, (120, 150, 190)); c.vline(6, 9, 11, WHITE[1])
    else:
        c.set(3, 7, (110, 126, 150)); c.set(4, 7, (90, 106, 130))
    c.rect(10, 4, 14, 15, STEEL[3]); c.vline(10, 4, 15, STEEL[4]); c.vline(14, 4, 15, STEEL[0]); c.hline(10, 14, 4, STEEL[4])
    c.rect(11, 6, 13, 8, glass); c.set(11, 11, DARK[0]); c.set(11, 12, DARK[0])
    lamp(c, 12, 3, lit, off=(150, 50, 44))


def _wafer(c, r, die, lit):
    cx = cy = 7.5
    c.ellipse(cx, cy, r + .9, r + .9, DARK[1])
    for y in range(16):
        for x in range(16):
            d = math.hypot(x - cx, y - cy)
            if d > r or y > cy + r - 1.2:
                continue
            c.set(x, y, die(x, y) if d <= r - 1 else SILICON[4] if (x - cx) + (y - cy) < 0 else SILICON[1])


@front('wafer_fab')
def wafer_fab(c, lit):
    """A silicon wafer marked out in large dies on the cleanroom wall: the dies take colour when the line is running."""
    cleanroom_bg(c)
    tint = ((96, 190, 200), (150, 120, 220))

    def die(x, y):
        if x % 5 == 0 or y % 5 == 0:
            return SILICON[0]
        if lit:
            return tint[(x // 5 + y // 5) % 2]
        return SILICON[3] if x + y < 14 else SILICON[2]
    _wafer(c, 6.4, die, lit)
    lamp(c, 14, 14, lit); c.set(1, 14, DARK[1])


@front('advanced_wafer_fab')
def advanced_wafer_fab(c, lit):
    """A full-size wafer of fine dies filling the panel, iridescent gold, teal and violet: bright when the fab is running."""
    cleanroom_bg(c)
    hues = ((232, 190, 80), (70, 200, 190), (170, 110, 235))

    def die(x, y):
        h = hues[(x // 2 + 2 * (y // 2)) % 3]
        return h if lit else mix(h, SILICON[1], .62)
    _wafer(c, 7.6, die, lit)
    c.set(7, 14, DARK[1]); c.set(8, 14, DARK[1])
