"""Worked examples that set the standard for the drawings in the other icons_*.py files."""
from pixel import (BRASS, BRICK, COPPER, DARK, FIRE, GLASS, IRON, STEEL, STONE, WHITE, WOOD, icon, front, ramp)


@icon('gear_train')
def gear_train(c):
    c.gear(5.5, 9.5, 5, BRASS, teeth=8, hole=1.3)
    c.gear(11, 5, 4, IRON, teeth=6, hole=1.1)
    c.outline()


@icon('electric_motor')
def electric_motor(c):
    c.cyl_h(3, 4, 11, 11, STEEL)                       # the frame, a lying drum
    for x in (5, 7, 9):                                 # cooling fins
        c.vline(x, 4, 11, IRON[1])
    c.rect(1, 5, 2, 10, DARK[2]); c.vline(1, 6, 9, DARK[3])   # end bell
    c.cyl_h(12, 7, 14, 8, BRASS)                        # the shaft
    c.rect(4, 12, 5, 13, DARK[1]); c.rect(9, 12, 10, 13, DARK[1])   # feet
    c.rect(6, 2, 8, 3, COPPER[2]); c.set(6, 2, COPPER[4])           # terminal box
    c.outline()


@icon('sulfuric_acid')
def sulfuric_acid(c):
    """A glass carboy: a squat bottle with a narrow neck, two thirds full of oily yellow acid."""
    acid = ramp('#D9C84A')
    c.ball(7.5, 9.5, 5.4, 4.6, GLASS)                   # the glass body
    for y in range(8, 15):                              # the acid inside, following the body's curve
        for x in range(2, 14):
            if c.get(x, y) is not None and ((x - 7.5) / 4.6) ** 2 + ((y - 9.5) / 3.8) ** 2 <= 1:
                c.set(x, y, acid[3 if x < 6 else 2 if x < 10 else 1])
    c.hline(4, 10, 8, acid[4])                          # the surface of the liquid
    c.rect(6, 2, 9, 4, GLASS[2]); c.vline(6, 2, 4, GLASS[4])        # the neck
    c.rect(6, 1, 9, 1, WOOD[2])                         # the stopper
    c.set(4, 7, WHITE[4]); c.set(4, 8, WHITE[4])        # a glint on the shoulder
    c.outline()


@front('blast_furnace')
def blast_furnace(c, lit):
    """A station's front fills the whole tile: the stack's stonework, an arched tapping hole, the glow when it is in blast."""
    c.rect(0, 0, 15, 15, STONE[2])
    for y in range(0, 16, 4):                           # coursed stone, joints staggered
        c.hline(0, 15, y + 3, STONE[0])
        for x in range((y // 4 % 2) * 4 + 3, 16, 8):
            c.vline(x, y, y + 2, STONE[1])
        c.hline(0, 15, y, STONE[3])
    c.rect(4, 6, 11, 15, BRICK[1])                      # the brick arch
    c.rect(5, 5, 10, 5, BRICK[1])
    hole = FIRE if lit else ramp('#2A2422')
    c.rect(5, 7, 10, 15, hole[0]); c.rect(6, 6, 9, 6, hole[0])
    if lit:
        c.rect(6, 9, 9, 15, FIRE[2]); c.rect(7, 11, 8, 15, FIRE[4]); c.rect(6, 8, 9, 8, FIRE[1])
    else:
        c.hline(5, 10, 15, IRON[0]); c.hline(6, 9, 14, IRON[1])
    c.hline(4, 11, 4, IRON[1])                          # an iron lintel
