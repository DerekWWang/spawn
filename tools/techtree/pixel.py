"""A small pixel-art toolkit for drawing 16x16 icons by hand, one drawing per thing.

Every icon in tools/techtree/icons_*.py is a function that draws on a Canvas. The rules that make
sixteen pixels read:

  * Light comes from the top left. Use a ramp (five shades of one colour, dark to light) and put
    the light shades on top and left faces, the dark ones under and to the right.
  * One silhouette. The thing should be recognisable filled in solid black: draw its outline first.
  * Call c.outline() last: it rings the drawing with a dark line taken from the colours beside it.
  * Fill the tile: 13 to 15 pixels on the longer side, centred, sitting low rather than floating.
  * Few colours: two or three ramps and a spot of accent. No single stray pixels except glints.
"""
import colorsys

from PIL import Image


def rgb(c):
    if isinstance(c, str):
        c = c.lstrip('#')
        return tuple(int(c[i:i + 2], 16) for i in (0, 2, 4))
    return tuple(int(v) for v in c[:3])


def mix(a, b, f):
    a, b = rgb(a), rgb(b)
    return tuple(round(x + (y - x) * f) for x, y in zip(a, b))


def ramp(colour):
    """Five shades, darkest first: [deep shadow, shadow, base, light, highlight]. Shadows lean blue
    and gain saturation, lights lean yellow and lose it, which is what keeps flat colours alive."""
    r, g, b = rgb(colour)
    h, s, v = colorsys.rgb_to_hsv(r / 255, g / 255, b / 255)
    out = []
    for k, (vm, sm) in zip((-2, -1, 0, 1, 2), ((.45, 1.2), (.7, 1.1), (1, 1), (1.22, .8), (1.5, .5))):
        target = .66 if k < 0 else .13
        d = ((target - h + .5) % 1) - .5
        hh = (h + d * .09 * abs(k)) % 1 if s > .05 else h
        vv = min(1, v * vm) if k <= 0 else min(1, v + (1 - v) * (vm - 1) * 1.3)
        cr, cg, cb = colorsys.hsv_to_rgb(hh, min(1, s * sm), vv)
        out.append((round(cr * 255), round(cg * 255), round(cb * 255)))
    return out


# Ready ramps for the materials that keep turning up.
IRON = ramp('#8E949E'); STEEL = ramp('#A9B2BE'); DARK = ramp('#4A4E58'); COPPER = ramp('#C8733E'); BRASS = ramp('#D2A645')
GOLD = ramp('#E9BD3A'); WOOD = ramp('#9A6B3C'); DARKWOOD = ramp('#6B4526'); STONE = ramp('#9B9B96'); BRICK = ramp('#B25A43')
CLAY = ramp('#C08A62'); GLASS = ramp('#A8D8E6'); WHITE = ramp('#E4E4DC'); BLACK = ramp('#34343A'); RED = ramp('#C8423A')
GREEN = ramp('#4E9A52'); BLUE = ramp('#3F74C4'); FIRE = ramp('#F08A24'); RUBBER = ramp('#3B3B40'); CLOTH = ramp('#D8C9A4')
PCB = ramp('#2F8A4A'); SILICON = ramp('#6C7890'); CONCRETE = ramp('#B4B2AA'); LEATHER = ramp('#8A5A34'); PAPER = ramp('#EDE6CF')


class Canvas:
    """16 x 16, origin top left, x right, y down. Colours are (r, g, b) tuples, '#RRGGBB' strings or None (clear)."""

    def __init__(self):
        self.p = [[None] * 16 for _ in range(16)]

    # ---- single pixels -----------------------------------------------------------------------------
    def set(self, x, y, c):
        x, y = int(round(x)), int(round(y))
        if 0 <= x < 16 and 0 <= y < 16:
            self.p[y][x] = None if c is None else rgb(c)

    def get(self, x, y):
        return self.p[y][x] if 0 <= x < 16 and 0 <= y < 16 else None

    def dots(self, pts, c):
        for x, y in pts:
            self.set(x, y, c)

    # ---- flat shapes -------------------------------------------------------------------------------
    def rect(self, x0, y0, x1, y1, c):
        for y in range(min(y0, y1), max(y0, y1) + 1):
            for x in range(min(x0, x1), max(x0, x1) + 1):
                self.set(x, y, c)

    def hline(self, x0, x1, y, c):
        self.rect(x0, y, x1, y, c)

    def vline(self, x, y0, y1, c):
        self.rect(x, y0, x, y1, c)

    def line(self, x0, y0, x1, y1, c):
        n = max(int(round(max(abs(x1 - x0), abs(y1 - y0)))), 1)
        for i in range(n + 1):
            self.set(x0 + (x1 - x0) * i / n, y0 + (y1 - y0) * i / n, c)

    def poly(self, pts, c):
        """Filled polygon through the pixel centres given."""
        for y in range(16):
            for x in range(16):
                inside = False
                j = len(pts) - 1
                for i, (xi, yi) in enumerate(pts):
                    xj, yj = pts[j]
                    if (yi > y) != (yj > y) and x < (xj - xi) * (y - yi) / (yj - yi) + xi:
                        inside = not inside
                    j = i
                if inside:
                    self.set(x, y, c)
        for i, (x, y) in enumerate(pts):
            self.line(x, y, *pts[(i + 1) % len(pts)], c)

    def ellipse(self, cx, cy, rx, ry, c):
        for y in range(16):
            for x in range(16):
                if ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 <= 1:
                    self.set(x, y, c)

    def ring(self, cx, cy, r, inner, c):
        """A flat annulus: radius r, hole of radius inner."""
        for y in range(16):
            for x in range(16):
                d = ((x - cx) ** 2 + (y - cy) ** 2) ** .5
                if inner < d <= r:
                    self.set(x, y, c)

    # ---- shaded solids (lit from the top left); each takes a ramp ---------------------------------------
    def ball(self, cx, cy, rx, ry, R):
        """A rounded lump or sphere."""
        for y in range(16):
            for x in range(16):
                nx, ny = (x - cx) / rx, (y - cy) / ry
                if nx * nx + ny * ny <= 1:
                    light = -.6 * nx - .8 * ny
                    self.set(x, y, R[4 if light > .7 else 3 if light > .25 else 2 if light > -.3 else 1 if light > -.75 else 0])

    def box(self, x0, y0, x1, y1, R, bevel=True):
        """A flat-fronted slab: base fill, light top and left edges, dark bottom and right edges."""
        self.rect(x0, y0, x1, y1, R[2])
        if bevel and x1 - x0 >= 2 and y1 - y0 >= 2:
            self.hline(x0, x1, y0, R[3]); self.vline(x0, y0, y1, R[3])
            self.hline(x0, x1, y1, R[1]); self.vline(x1, y0, y1, R[1])
            self.set(x0, y0, R[4]); self.set(x1, y1, R[0])

    def cyl_v(self, x0, y0, x1, y1, R):
        """An upright cylinder seen from the side: bands of shade across its width."""
        w = x1 - x0
        for x in range(x0, x1 + 1):
            t = (x - x0) / w if w else .5
            self.vline(x, y0, y1, R[3 if t < .2 else 4 if t < .35 else 2 if t < .65 else 1 if t < .9 else 0])

    def cyl_h(self, x0, y0, x1, y1, R):
        """A lying cylinder seen from the side: bands of shade down its height."""
        h = y1 - y0
        for y in range(y0, y1 + 1):
            t = (y - y0) / h if h else .5
            self.hline(x0, x1, y, R[3 if t < .2 else 4 if t < .35 else 2 if t < .65 else 1 if t < .9 else 0])

    def iso_box(self, x, y, w, h, d, R):
        """A crate seen from above right: front face w x h with its top left corner at (x, y), a top face
        d pixels deep leaning right, and the right side in shadow."""
        self.rect(x, y, x + w - 1, y + h - 1, R[2])
        for i in range(1, d + 1):
            self.hline(x + i, x + w - 1 + i, y - i, R[3])
            self.vline(x + w - 1 + i, y - i + 1, y + h - 1 - i, R[1])
        self.hline(x, x + w - 1, y, R[4])

    def gear(self, cx, cy, r, R, teeth=8, hole=1.2):
        """A toothed wheel seen face on: a disc of radius r - 1 with square teeth standing one pixel proud, and a bore."""
        import math
        for k in range(teeth):
            a = 2 * math.pi * k / teeth
            tx, ty = cx + math.cos(a) * (r - .2), cy + math.sin(a) * (r - .2)
            for dx in (0, 1) if abs(math.cos(a)) < .5 else (0,):
                for dy in (0, 1) if abs(math.sin(a)) < .5 else (0,):
                    self.set(math.floor(tx + .5 - (.5 if abs(math.cos(a)) < .5 else 0)) + dx, math.floor(ty + .5 - (.5 if abs(math.sin(a)) < .5 else 0)) + dy, R[2])
        for y in range(16):
            for x in range(16):
                dx, dy = x - cx, y - cy
                d = math.hypot(dx, dy)
                if d <= r - 1:
                    self.set(x, y, R[0] if d <= hole else R[4] if d > r - 2 and dx + dy < -r * .6 else R[3] if dx + dy < -1 else R[1] if dx + dy > r * .7 else R[2])

    # ---- from a hand-drawn character grid -----------------------------------------------------------------
    def grid(self, rows, key, ox=0, oy=0):
        """Stamp rows of characters; key maps a character to a colour. '.' and ' ' are clear and leave what is there."""
        for y, row in enumerate(rows):
            for x, ch in enumerate(row):
                if ch not in '. ':
                    self.set(ox + x, oy + y, key[ch])

    # ---- finishing ------------------------------------------------------------------------------------------
    def outline(self, colour=None, strength=.5):
        """Rings the drawing with one dark pixel wherever it meets clear space. By default each outline pixel is a
        darkened copy of the colour it borders, so light things get a soft edge and dark things a hard one."""
        add = []
        for y in range(16):
            for x in range(16):
                if self.p[y][x] is not None:
                    continue
                near = [self.get(x + dx, y + dy) for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))]
                near = [n for n in near if n is not None]
                if near:
                    darkest = min(near, key=sum)
                    add.append((x, y, rgb(colour) if colour else mix(mix(darkest, (20, 18, 40), strength), (0, 0, 0), .25)))
        for x, y, c in add:
            self.p[y][x] = c

    def shadow(self, y=15, c=(30, 30, 40)):
        """A ground shadow line under the widest part: use sparingly, on things that stand on the ground."""
        xs = [x for yy in range(16) for x in range(16) if self.p[yy][x] is not None]
        if xs:
            self.hline(min(xs) + 1, max(xs) - 1, y, c)

    def image(self):
        img = Image.new('RGBA', (16, 16), (0, 0, 0, 0))
        px = img.load()
        for y in range(16):
            for x in range(16):
                if self.p[y][x] is not None:
                    px[x, y] = (*self.p[y][x], 255)
        return img


ICONS = {}
FRONTS = {}
TILES = {}


def icon(*ids):
    """Registers a drawing for one or more item ids: the function takes a fresh Canvas (and may take the id)."""
    def register(fn):
        for i in ids:
            ICONS[i] = fn
        return fn
    return register


def tile(*ids):
    """Registers a block face: the function takes a Canvas. A solid block fills all 256 pixels and should repeat cleanly
    against copies of itself on every side; a plant or other cross-shaped sprite leaves its background clear."""
    def register(fn):
        for i in ids:
            TILES[i] = fn
        return fn
    return register


def front(*ids):
    """Registers the front face of a station block: the function takes (canvas, lit) and must fill all 256 pixels."""
    def register(fn):
        for i in ids:
            FRONTS[i] = fn
        return fn
    return register


def draw(table, key, *extra):
    """The drawing registered for key as an image, or None. A drawing takes (canvas, *extra), or (canvas, key, *extra)."""
    import inspect
    fn = table.get(key)
    if fn is None:
        return None
    c = Canvas()
    if len(inspect.signature(fn).parameters) > 1 + len(extra):
        fn(c, key, *extra)
    else:
        fn(c, *extra)
    return c.image()


def load_dir(folder, pattern='art_*.py'):
    """Imports every matching module in a folder so its drawings register."""
    import glob
    import importlib
    import os
    import sys
    if folder not in sys.path:
        sys.path.insert(0, folder)
    for path in sorted(glob.glob(os.path.join(folder, pattern))):
        importlib.import_module(os.path.basename(path)[:-3])


def load_all():
    """Imports every icons_*.py beside this file so their drawings register."""
    import glob
    import importlib
    import os
    here = os.path.dirname(os.path.abspath(__file__))
    for path in sorted(glob.glob(os.path.join(here, 'icons_*.py'))):
        importlib.import_module(os.path.basename(path)[:-3])
