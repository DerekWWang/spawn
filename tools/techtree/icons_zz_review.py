"""Redraws from the review pass. This file loads last, so a drawing here replaces the first attempt of the same id."""
from pixel import (BRICK, DARK, GLASS, IRON, PAPER, STEEL, STONE, WHITE, WOOD, front, icon, ramp)


@icon('formaldehyde')
def formaldehyde(c):
    """Formalin in a brown reagent bottle with a ground stopper and a paper label."""
    amber = ramp('#8A4B22')
    c.grid([
        "......ssss......",
        "......shhs......",
        ".....aaaaaa.....",
        "......alla......",
        "......alla......",
        "....aalllaaa....",
        "...alllaaaaaa...",
        "...allaaaaaad...",
        "...appppppppd...",
        "...apkkkkkppd...",
        "...appppppppd...",
        "...apkkkppppd...",
        "...appppppppd...",
        "...allaaaaadd...",
        "....aaaaaadd....",
        "................",
    ], {'s': GLASS[2], 'h': GLASS[4], 'a': amber[2], 'l': amber[4], 'd': amber[0], 'p': PAPER[2], 'k': DARK[1]})
    c.outline()


@icon('thermoplastic')
def thermoplastic(c):
    """Moulding pellets: a scoop of translucent white granules, a few lit, a few in shade."""
    scoop = ramp('#3F74C4')
    c.grid([
        "................",
        "................",
        "................",
        "......w.w.......",
        ".....wgwgw......",
        "....wgwwgwg.....",
        "...wgwgwwgwg....",
        "..bwgwwgwgwgb...",
        "..bbgwgwwgwbb...",
        "..bbbbbbbbbbb...",
        "...bbbbbbbbb....",
        "....ddddddd..hh.",
        ".............hh.",
        "................",
        "................",
        "................",
    ], {'w': WHITE[4], 'g': WHITE[1], 'b': scoop[2], 'd': scoop[0], 'h': scoop[3]})
    c.line(11, 10, 14, 12, scoop[2])
    c.outline()


@icon('coal_gas')
def coal_gas(c):
    """A gasholder: the riveted bell risen in its guide frame over the water tank."""
    c.rect(2, 11, 13, 14, BRICK[2]); c.hline(2, 13, 11, BRICK[4]); c.hline(2, 13, 14, BRICK[0])      # the brick tank
    c.cyl_v(3, 4, 12, 10, IRON)                                                                      # the bell
    c.hline(3, 12, 4, IRON[4]); c.hline(3, 12, 7, IRON[1])
    c.hline(4, 11, 3, IRON[3]); c.hline(6, 9, 2, IRON[3])                                            # its crown
    for x in (1, 14):                                                                                # guide columns
        c.vline(x, 1, 14, DARK[2])
    c.hline(1, 14, 1, DARK[2])
    c.outline()


@icon('tinplate')
def tinplate(c):
    """A stack of bright tinned sheets, the top one lifted at a corner."""
    T = ramp('#C9D2DA')
    c.poly([(1, 9), (9, 6), (14, 8), (6, 12)], T[3])
    c.line(1, 10, 6, 13, T[1]); c.line(6, 13, 14, 9, T[0])
    c.line(1, 11, 6, 14, T[2]); c.line(6, 14, 14, 10, T[1])
    c.line(2, 9, 9, 6, T[4]); c.line(4, 9, 8, 8, T[4])
    c.poly([(10, 5), (14, 4), (14, 8), (11, 7)], T[2]); c.line(10, 5, 14, 4, T[4])                    # the curled corner
    c.outline()


@front('cornerstone')
def cornerstone(c, lit=False):
    """The cornerstone of a building: a dressed block with a chiselled margin and a mason's mark."""
    c.rect(0, 0, 15, 15, STONE[2])
    c.hline(0, 15, 0, STONE[4]); c.vline(0, 0, 15, STONE[3]); c.hline(0, 15, 15, STONE[0]); c.vline(15, 0, 15, STONE[1])
    c.rect(2, 2, 13, 13, STONE[3])
    c.hline(2, 13, 2, STONE[1]); c.vline(2, 2, 13, STONE[1]); c.hline(2, 13, 13, STONE[4]); c.vline(13, 2, 13, STONE[4])
    for x0, y0, x1, y1 in ((5, 10, 8, 4), (8, 4, 11, 10), (6, 8, 10, 8)):                               # compasses and square
        c.line(x0, y0, x1, y1, STONE[0])
    c.line(5, 11, 11, 11, STONE[0])
