"""Instruments, clocks, glassware, tool sets, guns, batteries, ships, aircraft, rockets, vehicles and electronics.

Each drawing is its own picture: most are a hand-drawn character grid (see K and G below), the rest are built from
the Canvas solids. Grid letters: the first ramp passed to K is a-e (dark to light), the second f-j, the third k-o,
the fourth p-t, the fifth u-y; capitals are spot colours named in the call.
"""
import math

from pixel import (BLACK, BLUE, BRASS, BRICK, CLOTH, COPPER, DARK, DARKWOOD, FIRE, GLASS, GOLD, GREEN, IRON, PAPER, PCB,
                   RED, RUBBER, STEEL, WHITE, WOOD, icon, mix, ramp)

LETTERS = 'abcdefghijklmnopqrstuvwxy'
BRONZE = ramp('#C58B4A')
OLIVE = ramp('#6F7C46')
NAVY = ramp('#2B4470')
PALEWOOD = ramp('#D0AE78')
SMOKE = (206, 206, 212)
NIGHT = (34, 44, 70)


def K(*ramps, **extra):
    key = {}
    for i, R in enumerate(ramps):
        for j in range(5):
            key[LETTERS[i * 5 + j]] = R[j]
    key.update(extra)
    return key


def G(c, rows, key, oy=0, ox=0):
    assert len(rows) + oy <= 16 and all(len(r) + ox <= 16 for r in rows), 'grid too large'
    c.grid(rows, key, ox, oy)


def disc(c, cx, cy, r, R, inner=-1.0):
    """A flat disc or ring seen face on, lit on its top left edge and dark on its bottom right."""
    for y in range(16):
        for x in range(16):
            dx, dy = x - cx, y - cy
            d = math.hypot(dx, dy)
            if inner < d <= r:
                s = (dx + dy) / max(r, 1)
                c.set(x, y, R[4] if s < -1.0 else R[3] if s < -.35 else R[2] if s < .45 else R[1] if s < 1.0 else R[0])


# ======================================================================================================== ships

@icon('dugout_canoe')
def dugout_canoe(c):
    """A hollowed log seen from above the gunwale, a paddle lying across it."""
    G(c, [
        '............jj..',
        '...........jih..',
        '...........ih...',
        '..........h.....',
        '.........h......',
        '........h.......',
        '....dddhdddd....',
        '..ddaaaaaaaadd..',
        '.dcaaaaaaaaaabc.',
        '.cccbbbbbbbbccb.',
        '..bcccccccccbb..',
        '....bbbbbbbb....',
    ], K(WOOD, PALEWOOD), oy=2)
    c.set(6, 9, PALEWOOD[1])
    c.outline()


@icon('sailing_boat')
def sailing_boat(c):
    """A small open boat: one mast, a jib and a mainsail."""
    G(c, [
        '.......m........',
        '.......mj.......',
        '......imjj......',
        '......imiij.....',
        '.....jimiiij....',
        '.....ihmiiiij...',
        '....jihmhiiiij..',
        '....ihhmhhiiii..',
        '...jihhmhhhhiii.',
        '...hhhgmggghhhh.',
        '.......m........',
        '.eddddddddddddd.',
        '.bccccccccccccb.',
        '..bbccccccccbb..',
        '...abbbbbbbba...',
    ], K(WOOD, CLOTH, DARKWOOD))
    c.outline()


@icon('merchant_ship')
def merchant_ship(c):
    """A cog: round hull, a castle aft, one square sail with red stripes."""
    G(c, [
        '.......R........',
        '.......mRR......',
        '..jjjjjmjjjj....',
        '..jiRiimiRih....',
        '..jiRiimiRih....',
        '..jiRiimiRih....',
        '..iiRiimiRih....',
        '..ihQhhmhQhg....',
        '...hhhhmhhg.....',
        '.......m....ddd.',
        '.dd....m....dcc.',
        '.cddddddddddccb.',
        '.bcccccccccccbb.',
        '..bbbccccccbbb..',
        '...aabbbbbbaa...',
    ], K(WOOD, CLOTH, DARKWOOD, R=RED[2], Q=RED[1]))
    c.outline()


@icon('ocean_going_ship')
def ocean_going_ship(c):
    """A three-masted ship: square sails on every mast, a high stern, a bowsprit."""
    G(c, [
        '........mRR.....',
        '..m....jii..m...',
        '.jii...iih..m...',
        '.iih..jiiii.ji..',
        '.jiii.iiiii.iih.',
        '.iiii.iiiih.iih.',
        '.iiih.iihhh.ihh.',
        '..m.....m...m...',
        '..m.....m...mdd.',
        'k.m.....m...dcc.',
        '.kdddddddddddcc.',
        '.ckckckckckcccb.',
        '..ccccccccccccb.',
        '..bbccccccccbb..',
        '...aabbbbbbaa...',
    ], K(WOOD, CLOTH, DARKWOOD, R=RED[2]))
    c.outline()


@icon('steamship')
def steamship(c):
    """An iron steamer: black hull, red boot topping, one tall funnel making smoke, two bare masts."""
    G(c, [
        '....SS..........',
        '...SSSS.........',
        '.....SSS........',
        '.......aa.......',
        '..M....sr....M..',
        '..M....sr....M..',
        '..M....sr....M..',
        '..M....sr....M..',
        '..M.onnnnnnl.M..',
        '..M.onGnGnGl.M..',
        '.eddddddddddddd.',
        '.dccccccccccccb.',
        '..ccccccccccbb..',
        '..hhhhhhhhhhhg..',
        '...gggggggggg...',
    ], K(DARK, RED, WHITE, BRASS, M=DARKWOOD[1], S=SMOKE, G=NIGHT))
    c.outline()


@icon('motor_ship')
def motor_ship(c):
    """A motor cargo ship: a long low hull, the bridge and a squat funnel aft, boxes stacked forward."""
    G(c, [
        '............hh..',
        '............gg..',
        '..........onnnl.',
        '..........oGGGl.',
        '..........onnnl.',
        '.RRBBYYRR.oGGGl.',
        '.RRBBYYRR.onnnl.',
        '.QQCCZZQQ.onnnl.',
        '.eddddddddddddd.',
        '..ccccccccccccb.',
        '..bcccccccccccb.',
        '...hhhhhhhhhhh..',
        '...ggggggggggg..',
    ], K(NAVY, RED, WHITE, R=RED[2], Q=RED[1], B=GREEN[2], C=GREEN[1], Y=GOLD[2], Z=GOLD[1], G=NIGHT), oy=1)
    c.outline()


# ======================================================================================================== aircraft

@icon('hot_air_balloon')
def hot_air_balloon(c):
    """A paper balloon open at the neck over a fire, the gallery hung close under it."""
    c.ball(7.5, 5.5, 6, 5.6, BLUE)
    c.rect(6, 11, 9, 11, BLUE[1])
    for x in range(1, 15):                              # a gilded band and swags round the belly
        if c.get(x, 5) is not None:
            c.set(x, 5, GOLD[3] if x < 8 else GOLD[2])
            if x % 2 == 0 and c.get(x, 6) is not None:
                c.set(x, 6, GOLD[2] if x < 8 else GOLD[1])
    c.rect(6, 12, 9, 12, GOLD[1]); c.rect(7, 12, 8, 12, FIRE[4])
    c.rect(5, 13, 10, 14, WOOD[2]); c.hline(5, 10, 13, WOOD[3]); c.vline(10, 13, 14, WOOD[1])
    c.outline()


@icon('gas_balloon')
def gas_balloon(c):
    """A round varnished silk envelope in gores, a net, and a small basket slung well below on its ropes."""
    silk = ramp('#E3C85A')
    for y in range(16):
        for x in range(16):
            nx, ny = (x - 7.5) / 5.2, (y - 4.6) / 5.0
            if nx * nx + ny * ny <= 1:
                light = -.6 * nx - .8 * ny
                k = 4 if light > .7 else 3 if light > .25 else 2 if light > -.3 else 1 if light > -.75 else 0
                c.set(x, y, (RED if x in (4, 5, 7, 8, 10, 11) else silk)[k])
    rope = DARKWOOD[1]
    c.line(4, 9, 6, 12, rope); c.line(11, 9, 9, 12, rope); c.vline(7, 10, 11, rope); c.vline(8, 10, 11, rope)
    c.rect(6, 12, 9, 14, PALEWOOD[2]); c.hline(6, 9, 12, PALEWOOD[4]); c.vline(9, 13, 14, PALEWOOD[1]); c.hline(6, 8, 14, PALEWOOD[1])
    c.outline()


@icon('glider')
def glider(c):
    """A cloth and willow glider seen from ahead: ribbed bird wings, a tail fin, the flyer hanging in the frame."""
    G(c, [
        '.......gg.......',
        '...eeeeggeeee...',
        '.eedeedeedeedee.',
        '.dgdgdgccgdgdgd.',
        '.c..c..hh..c..c.',
        '......hSSh......',
        '.......mm.......',
        '.......mm.......',
        '......ml.l......',
        '......l..l......',
        '.....ll..l......',
    ], K(CLOTH, DARKWOOD, ramp('#5E6B86'), S=(226, 178, 140)), oy=2)
    c.outline()


@icon('aeroplane')
def aeroplane(c):
    """A wood and linen biplane seen from ahead: two wings on struts, the propeller, two wheels."""
    G(c, [
        '.......ih.......',
        '.eeeeeeeeeeeeee.',
        '.dccccccccccccb.',
        '..l.l.jiih.l.l..',
        '..l.PPPooPPP.l..',
        '..l.l.ihhg.l.l..',
        '.eeeeeeeeeeeeee.',
        '.dccccccccccccb.',
        '.....l....l.....',
        '....mm....mm....',
        '....lk....lk....',
    ], K(CLOTH, WOOD, DARK, P=DARKWOOD[1]), oy=2)
    c.outline()


@icon('metal_aircraft')
def metal_aircraft(c):
    """A twin-engined all-metal monoplane seen from above: straight wings, two propellers."""
    G(c, [
        '.......ed.......',
        '......eWWb......',
        '..PPP.edcb.PPP..',
        '...h..edcb..h...',
        '.eeeheeedccchcc.',
        '.dddhdddcccchcb.',
        '..cccccdccbbbb..',
        '......edcb......',
        '......edcb......',
        '.......dc.......',
        '.......dc.......',
        '....eeddcccb....',
        '....dccccbbb....',
        '.......cb.......',
    ], K(STEEL, DARK, W=NIGHT, P=DARK[3]), oy=1)
    c.outline()


@icon('jet_airliner')
def jet_airliner(c):
    """A swept-wing jet climbing away to the top right, an engine pod under each wing."""
    G(c, [
        '.............d..',
        '............Wc..',
        '...........ec...',
        '..dddgg...ec....',
        '..eeeeeeeec.....',
        '....ddddec......',
        '......decc......',
        '......ecccg.....',
        '.....ec.bbg.....',
        '.dd.ec..bbb.....',
        '.dcBc....bb.....',
        '..BBc....ba.....',
        '...cc...........',
    ], K(WHITE, DARK, B=BLUE[2], W=NIGHT), oy=2)
    c.outline()


# ======================================================================================================== rockets

@icon('rocket_engine')
def rocket_engine(c):
    """A liquid-fuel engine: the chamber, a narrow throat and a wide bell, a feed pipe down one side."""
    c.cyl_v(5, 1, 10, 4, STEEL); c.hline(5, 10, 1, STEEL[4]); c.hline(5, 10, 4, STEEL[1])
    c.cyl_v(6, 5, 9, 6, DARK)
    for y, x0, x1 in ((7, 5, 10), (8, 4, 11), (9, 4, 11), (10, 3, 12), (11, 3, 12), (12, 2, 13), (13, 2, 13), (14, 2, 13)):
        c.cyl_v(x0, y, x1, y, COPPER if y in (9, 12) else IRON)
    c.hline(3, 12, 14, DARK[1]); c.hline(4, 6, 14, DARK[2])
    c.vline(3, 2, 7, COPPER[2]); c.hline(3, 4, 2, COPPER[3]); c.set(3, 2, COPPER[4]); c.set(2, 5, COPPER[1]); c.set(2, 4, COPPER[2])
    c.outline()


@icon('long_range_rocket')
def long_range_rocket(c):
    """A big liquid-fuel rocket in its black and white roll pattern, four swept fins at the tail."""
    G(c, [
        '.......ec.......',
        '.......ec.......',
        '......edih......',
        '......edih......',
        '.....eedihg.....',
        '.....eedihg.....',
        '.....eedihg.....',
        '.....jihdcb.....',
        '.....jihdcb.....',
        '.....jihdcb.....',
        '.....eedihg.....',
        '....needihgk....',
        '...nmeedihgkk...',
        '..nmmjihdcbkkk..',
        '..nm..mllk..kk..',
    ], K(WHITE, BLACK, IRON))
    c.outline()


@icon('launch_vehicle')
def launch_vehicle(c):
    """A launcher: an orange core stage under a white fairing, a strap-on booster on each side."""
    G(c, [
        '.......jh.......',
        '......jiih......',
        '......jiih......',
        '......jihg......',
        '......kkkk......',
        '...j..edcb..j...',
        '..jih.edcb.jih..',
        '..jih.edcb.jih..',
        '..jih.edcb.jih..',
        '..jih.edcb.jih..',
        '..jih.edcb.jih..',
        '..jih.edcb.jih..',
        '..jhg.edcb.jhg..',
        '..kkk.dcba.kkk..',
        '..mlk.mllk.mlk..',
    ], K(ramp('#D9772E'), WHITE, DARK))
    c.outline()


@icon('satellite')
def satellite(c):
    """A satellite: a foil-wrapped body, a solar wing each side, a dish on top."""
    G(c, [
        '....nnnnnnn.....',
        '.....mnnnl......',
        '......mml.......',
        '.......q........',
        '......eddc......',
        '.jiji.dccb.jiji.',
        '.ihihqdccbqihih.',
        '.jiji.dccb.jiji.',
        '.ihih.cbba.ihih.',
        '......cbba......',
        '.......qq.......',
        '......q..q......',
    ], K(GOLD, BLUE, WHITE, IRON), oy=2)
    c.outline()


@icon('crewed_spacecraft')
def crewed_spacecraft(c):
    """A crew capsule: a blunt cone with a window, sitting on its dark heat shield."""
    G(c, [
        '.......dc.......',
        '......edcb......',
        '......edcb......',
        '.....eedccb.....',
        '.....eddccb.....',
        '....eedWWcbb....',
        '....eddWWccb....',
        '...eeddccccbb...',
        '...eddddccccb...',
        '..eedddcccccbb..',
        '..edddddccccbb..',
        '.kkkkkkkkkkkkkk.',
        '..nmmmmmmmmmll..',
        '....mmllllkk....',
    ], K(STEEL, DARK, ramp('#8A5230'), W=NIGHT), oy=1)
    c.outline()


@icon('satellite_navigation')
def satellite_navigation(c):
    """The Earth with three navigation satellites round it and a fix marked on the ground."""
    c.ball(7.5, 8.5, 4.6, 4.6, BLUE)
    for x, y in ((6, 6), (7, 6), (5, 7), (6, 7), (7, 7), (6, 8), (9, 10), (10, 10), (9, 11), (10, 9)):
        c.set(x, y, GREEN[3] if x < 8 else GREEN[2])
    c.rect(8, 7, 8, 8, RED[3]); c.set(8, 6, RED[4])
    for x, y in ((2, 2), (13, 3), (12, 14)):
        c.set(x, y, GOLD[3]); c.set(x - 1, y, BLUE[3]); c.set(x + 1, y, BLUE[3])
    c.set(1, 12, WHITE[4]); c.set(2, 13, WHITE[4])
    c.outline()


# ======================================================================================================== land vehicles

@icon('wheel')
def wheel(c):
    """A solid wheel of three planks held by two battens, with a hub bored for the axle."""
    disc(c, 7.5, 7.5, 6.8, WOOD)
    for y in range(16):
        for x in range(16):
            d = math.hypot(x - 7.5, y - 7.5)
            if d <= 5.4:
                c.set(x, y, WOOD[1] if x in (5, 10) else WOOD[3] if x + y < 13 else WOOD[2])
    c.hline(4, 11, 4, DARKWOOD[2]); c.hline(4, 11, 11, DARKWOOD[2]); c.hline(4, 11, 3, DARKWOOD[3])
    c.rect(6, 6, 9, 9, DARKWOOD[2]); c.hline(6, 9, 6, DARKWOOD[4]); c.vline(6, 6, 9, DARKWOOD[3]); c.rect(7, 7, 8, 8, BLACK[0])
    c.outline()


@icon('pneumatic_tyre')
def pneumatic_tyre(c):
    """A rubber tyre with a block tread on a pressed steel wheel."""
    for y in range(16):
        for x in range(16):
            dx, dy = x - 7.5, y - 7.5
            d = math.hypot(dx, dy)
            if 3.4 < d <= 7.2:
                s = dx + dy
                if d > 6.1:                             # the tread: blocks and grooves round the edge
                    block = int((math.atan2(dy, dx) + math.pi) / (math.pi / 10)) % 2
                    c.set(x, y, (RUBBER[3] if s < 0 else RUBBER[2]) if block else RUBBER[0])
                else:
                    c.set(x, y, RUBBER[3] if s < -5 else RUBBER[1] if s > 4 or d < 4.3 else RUBBER[2])
    disc(c, 7.5, 7.5, 3.4, STEEL)
    c.rect(7, 7, 8, 8, DARK[1]); c.set(7, 7, DARK[3])
    c.outline()


@icon('ox_cart')
def ox_cart(c):
    """A two-wheeled cart: a plank body, one big spoked wheel, the draught pole and yoke out in front."""
    G(c, [
        '....eddddddddddc',
        '....dcbccbccbccb',
        '....dcbccbccbccb',
        '....dcbccbccbccb',
        '...hcbbbbbbbbbba',
        '..hg............',
        '.hg.............',
        '.h..............',
        '.g..............',
    ], K(WOOD, DARKWOOD, IRON), oy=2, ox=-1)
    G(c, SPOKED, K(WOOD, DARKWOOD, IRON), oy=6, ox=5)
    c.outline()


@icon('power_shovel')
def power_shovel(c):
    """A steam shovel: a cab and stack on crawler tracks, a boom, and a dipper arm with a toothed bucket."""
    G(c, [
        '..hg............',
        '..hg.......nm...',
        '.fffffff..nm.m..',
        '.eddddc..nm..m..',
        '.dNNNcb..nm..m..',
        '.dNNNcb.nm...m..',
        '.dccccb.nm..jih.',
        '.dccccbnm...igg.',
        '.cbbbbam....hgg.',
        '.hhhhhhhh...o.o.',
        'fgmgmgmgmf......',
        '.ffffffff.......',
    ], K(BRICK, DARK, IRON, N=NIGHT), oy=2)
    c.outline()


@icon('steam_locomotive')
def steam_locomotive(c):
    """A steam locomotive from the side: stack, boiler, brass dome, cab, red driving wheels and a pilot."""
    c.cyl_h(2, 5, 10, 9, DARK); c.vline(2, 5, 9, DARK[1])
    c.rect(3, 2, 4, 4, DARK[2]); c.hline(2, 5, 1, DARK[3])
    c.rect(7, 3, 8, 4, BRASS[2]); c.set(7, 3, BRASS[4]); c.set(8, 4, BRASS[1])
    c.box(11, 3, 14, 9, GREEN); c.hline(10, 14, 2, DARK[1]); c.rect(12, 4, 13, 6, NIGHT)
    c.hline(1, 14, 10, DARK[1])
    for x0 in (5, 10):
        c.rect(x0, 11, x0 + 3, 14, RED[2]); c.hline(x0 + 1, x0 + 2, 11, RED[4]); c.hline(x0 + 1, x0 + 2, 14, RED[0])
        for x, y in ((x0, 11), (x0 + 3, 11), (x0, 14), (x0 + 3, 14)):
            c.set(x, y, None)
        c.rect(x0 + 1, 12, x0 + 2, 13, DARK[1])
    c.hline(6, 12, 12, STEEL[3])
    c.rect(2, 12, 3, 13, RED[1]); c.set(2, 12, RED[3])
    c.line(0, 13, 2, 11, RED[2]); c.set(1, 13, RED[1])
    c.outline()


@icon('tractor')
def tractor(c):
    """A farm tractor: engine hood and upright exhaust, a small steered wheel in front, a big tyre behind."""
    key = K(RED, RUBBER, IRON, Y=GOLD[2], Z=GOLD[4], X=GOLD[1])
    G(c, [
        '...n............',
        '...m............',
        '...m.....ll.....',
        '...m....l...gg..',
        '.kedddddlccccg..',
        '.kdcccccccb.....',
        '.kdcccccbb......',
        '.kcbbbbbb.......',
        '..ff..ff........',
    ], key, oy=1)
    G(c, ['...hhh...',
          '.hhhhggg.',
          '.hhZYYgg.',
          'hhZYYYYgf',
          'hhYYkYXgf',
          'hgYYYYXff',
          '.ggYXXff.',
          '.ggfffff.',
          '...fff...'], key, oy=6, ox=6)
    G(c, ['.hhg.',
          'hhYgf',
          'hYkXf',
          'ggXff',
          '.gff.'], key, oy=10, ox=1)
    c.outline()


# ======================================================================================================== guns

@icon('rifle')
def rifle(c):
    """A bolt-action rifle: a long steel barrel in a wooden stock."""
    G(c, [
        '..............n.',
        '.............nl.',
        '............nl..',
        '...........nc...',
        '..........nc....',
        '.........nc.....',
        '........ncb.....',
        '......kmlb......',
        '......mlcbk.....',
        '....ddcb.k......',
        '...dccb.........',
        '..dccb..........',
        '.dcbb...........',
        '.ba.............',
    ], K(WOOD, DARK, IRON), oy=1)
    c.outline()


@icon('field_artillery')
def field_artillery(c):
    """A field gun: a long barrel through a shield, a spoked wheel, the trail and spade behind."""
    key = K(OLIVE, DARK, IRON)
    G(c, [
        '.ee......e......',
        '.bbeee...ed.....',
        '...bbbeeeec.....',
        '......bbbecdd...',
        '.........ecbb...',
        '.........ec.....',
        '.........dc.....',
        '.........cb.....',
        '................',
        '...........cc...',
        '............cc..',
        '.............cb.',
        '.............gg.',
    ], key, oy=1)
    G(c, SPOKED, key, oy=6, ox=3)
    c.outline()


SPOKED = ['...hhh...',
          '.hhgdggg.',
          '.hd.d.dg.',
          'hg.ddd.gf',
          'hddkmkddf',
          'hg.ddd.gf',
          '.gd.d.df.',
          '.ggfdfff.',
          '...fff...']


# ======================================================================================================== clocks and meters

@icon('compass')
def compass(c):
    """A pocket compass: a brass case with a bow, a white card, a needle red at its north end."""
    disc(c, 7.5, 8.5, 6.3, BRASS)
    for x, y in ((7, 1), (8, 1), (6, 2), (9, 2)):
        c.set(x, y, BRASS[3] if x < 8 else BRASS[1])
    for y in range(16):
        for x in range(16):
            d = math.hypot(x - 7.5, y - 8.5)
            if d <= 4.5:
                c.set(x, y, PAPER[1] if d > 3.6 and (x - 7.5) + (y - 8.5) < -1 else PAPER[3])
    c.dots([(8, 8), (9, 7), (10, 6)], RED[2]); c.set(10, 5, RED[2])
    c.dots([(7, 9), (6, 10), (5, 11)], NAVY[1]); c.set(5, 12, NAVY[1])
    c.outline()


@icon('mechanical_clock')
def mechanical_clock(c):
    """A weight-driven clock in a tall wooden case: a pediment, a brass-ringed dial, the pendulum behind its window."""
    G(c, [
        '.......ii.......',
        '......dddc......',
        '.....ddccbb.....',
        '...eddddddddc...',
        '....dciiihcb....',
        '....dinBnnhb....',
        '....dinBBnhb....',
        '....dinnnmhb....',
        '....dchhhgcb....',
        '....dccccccb....',
        '....dcAiAAcb....',
        '....dcAiAAcb....',
        '....dcAjiAcb....',
        '....dcAihAcb....',
        '...eddddddddc...',
    ], K(DARKWOOD, BRASS, PAPER, B=BLACK[0], A=(30, 22, 20)))
    c.outline()


@icon('marine_chronometer')
def marine_chronometer(c):
    """A chronometer in its mahogany box: the lid stood open, the brass-bound dial lying face up in its gimbals."""
    G(c, [
        '..dccccccccccb..',
        '..cbbbbbbbbbba..',
        '..cbbbbbbbbbba..',
        '..caaaiiiiaaab..',
        '..caiinBnnhhab..',
        '..cainnBBnnhab..',
        '..cahhmmmmggab..',
        '..caaaggggaaab..',
        '..eddddddddddc..',
        '..dccccccccccb..',
        '..dccccjiccccb..',
        '..dccccccccccb..',
        '..cbbbbbbbbbba..',
    ], K(ramp('#9A5230'), BRASS, PAPER, B=BLACK[0]), oy=1)
    c.outline()


@icon('precision_gauges')
def precision_gauges(c):
    """A micrometer, its anvil and spindle a hair apart, and a wrung steel gauge block."""
    G(c, [
        '.dc....dc...jih.',
        '.dcj.jjdcjjjjih.',
        '.dch.hhcbhghihg.',
        '.dc....cb...hgg.',
        '.dc....cb.......',
        '.ddc..ccb.......',
        '..dcccccb.jjjjj.',
        '...cbbbb.jiiiig.',
        '.........ihhhhg.',
        '.........ihhhhg.',
        '.........hggggf.',
    ], K(NAVY, STEEL), oy=2)
    c.outline()


@icon('galvanometer')
def galvanometer(c):
    """A galvanometer: a needle over a white scale in an arched case, two brass terminals on its wooden base."""
    G(c, [
        '.....gggggg.....',
        '...ggnnnnnngg...',
        '..gnnBnnnnBnng..',
        '.gnnnnnnnnRnnnf.',
        '.gnBnnnnnRnnBnf.',
        '.gnnnnnnRnnnnnf.',
        '.gmmmmmmRmmmmmf.',
        '.gmmmmmqrqmmmmf.',
        '.ffffffffffffff.',
        '.eddddddddddddc.',
        '.dcsrccccccsrcb.',
        '.cbbbbbbbbbbbba.',
    ], K(WOOD, BLACK, PAPER, BRASS, R=RED[2], B=BLACK[1]), oy=2)
    c.outline()


@icon('gyroscope')
def gyroscope(c):
    """A gyroscope: a heavy brass rotor on its axle inside a steel ring, on a small stand."""
    disc(c, 7.5, 6.5, 6.3, STEEL, inner=5.1)
    c.vline(7, 1, 12, IRON[3]); c.vline(8, 1, 12, IRON[1])
    for y, k in ((5, 4), (6, 3), (7, 2), (8, 1)):
        half = 4 if y in (5, 8) else 5
        c.hline(8 - half, 7 + half, y, BRASS[k])
    c.hline(4, 6, 5, BRASS[3]); c.set(11, 8, BRASS[0]); c.set(12, 7, BRASS[1])
    c.rect(7, 13, 8, 13, DARK[2])
    c.rect(4, 14, 11, 14, DARK[2]); c.hline(4, 7, 14, DARK[3])
    c.outline()


@icon('atomic_clock')
def atomic_clock(c):
    """A caesium clock: an instrument case with a lit time display, a tuning dial and the atom on its front."""
    G(c, [
        '.eeeeeeeeeeeeed.',
        '.dccccccccccccb.',
        '.dcffffffffffcb.',
        '.dcfRRfRfRRfRcb.',
        '.dcfRRfQfRRfRcb.',
        '.dcffffffffffcb.',
        '.dccccccccccccb.',
        '.dcihccccCCCccb.',
        '.dchgcccCcNcCcb.',
        '.dcccccccCCCccb.',
        '.cbbbbbbbbbbbba.',
        '..gg........gg..',
    ], K(STEEL, DARK, R=(255, 84, 60), Q=RED[1], C=(110, 205, 235), N=GOLD[3]), oy=2)
    c.outline()


# ======================================================================================================== instruments

@icon('balance_scale')
def balance_scale(c):
    """An equal-arm balance: a beam on a post, a pan hung from each end."""
    G(c, [
        '.......ed.......',
        '...edddddddddc..',
        '...l...dc...l...',
        '..l.l..dc..l.l..',
        '..l.l..dc..l.l..',
        '..l.l..dc..l.l..',
        '.l...l.dc.l...l.',
        '.edddc.dc.edddc.',
        '..ccb..dc..ccb..',
        '.......dc.......',
        '.......dc.......',
        '......edcb......',
        '....eddddccb....',
        '....cbbbbbba....',
    ], K(BRONZE, DARK, IRON), oy=1)
    c.outline()


@icon('microscope')
def microscope(c):
    """A brass microscope: a slanted tube, the arm, a stage and a heavy foot."""
    G(c, [
        '....ee..........',
        '....edc.........',
        '.....edc........',
        '.....edcbhhh....',
        '......edc..hg...',
        '......edcb.hg...',
        '.......edc.hg...',
        '.......nmk.hg...',
        '........l..hg...',
        '....nmmmmmmhg...',
        '..........hgg...',
        '.........hgg....',
        '.....hhhhgg.....',
        '...ihhhhhhhhgf..',
        '...hggggggggff..',
    ], K(BRASS, DARK, STEEL))
    c.outline()


@icon('spectroscope')
def spectroscope(c):
    """A spectroscope: a prism on a table between two brass tubes, on a pillar stand, with the spectrum it throws."""
    G(c, [
        '...........RYGB.',
        '.......ji..RYGB.',
        '......jihh......',
        '......jihg......',
        '.pdddjjihhgdddp.',
        '.pbbbjiihhgbbbp.',
        '...eddddddddc...',
        '....rqqqqqqp....',
        '.......dc.......',
        '.......dc.......',
        '.......dc.......',
        '......edcb......',
        '....eddccbbb....',
        '...dc..dc..cb...',
    ], K(BRASS, GLASS, IRON, DARK, R=RED[2], Y=GOLD[3], G=GREEN[2], B=BLUE[2]), oy=1)
    c.outline()


@icon('telescope')
def telescope(c):
    """A brass refracting telescope on a wooden tripod, pointed up at the sky."""
    c.line(7, 8, 3, 14, DARKWOOD[3]); c.line(8, 8, 4, 14, DARKWOOD[2])
    c.line(8, 8, 12, 14, DARKWOOD[1]); c.line(9, 8, 13, 14, DARKWOOD[1])
    c.vline(8, 9, 13, DARKWOOD[2])
    for x in range(3, 14):
        y = round(10 - (x - 3) * .7)
        c.set(x, y - 1, BRASS[4]); c.set(x, y, BRASS[2]); c.set(x, y + 1, BRASS[1])
    c.rect(1, 11, 2, 12, DARK[2]); c.set(1, 11, DARK[4])
    c.vline(14, 1, 5, BRASS[1]); c.vline(13, 1, 4, BRASS[3]); c.rect(14, 2, 14, 3, GLASS[3])
    c.rect(7, 7, 9, 8, IRON[1])
    c.outline()


@icon('sextant')
def sextant(c):
    """A sextant: a brass frame on a graduated arc, the index arm with its mirror, a sighting telescope."""
    G(c, [
        '.......ee.......',
        '......edkk......',
        '......dc.c......',
        '.....dc.n.cgggg.',
        '.....d..n.cc....',
        '....dc..n..c....',
        '....d...m..cc...',
        '...dc...m...c...',
        '...d....m...cc..',
        '..dc....m....c..',
        '.edddddddddddcc.',
        '.dcbcbcbmcbcbcb.',
        '...cbbbbmbbba...',
    ], K(BRASS, DARK, STEEL), oy=1)
    c.outline()


@icon('theodolite')
def theodolite(c):
    """A surveyor's theodolite: a small telescope and vertical circle in a yoke, on a wooden tripod."""
    G(c, [
        '......edc.......',
        '.oedddddddddcL..',
        '.mcbbbbbbbbbbL..',
        '.....d.cb.b.....',
        '.....d....b.....',
        '....eddddddc....',
        '...onnnnnnnnl...',
        '.....ihhggf.....',
        '....ih.hg.gf....',
        '....ih.hg.gf....',
        '...ih..hg..gf...',
        '..ih...hg...gf..',
        '..i....hg....f..',
    ], K(BRASS, DARKWOOD, IRON, L=GLASS[3]), oy=2)
    c.outline()


@icon('precision_lens')
def precision_lens(c):
    """A ground and polished lens standing on edge: clear glass, a thick rim, a bright reflection."""
    c.ellipse(8.6, 7.5, 5.0, 6.7, GLASS[0])
    c.ball(7.0, 7.5, 5.0, 6.7, GLASS)
    for x, y in ((4, 4), (4, 5), (5, 3), (3, 6), (3, 7), (6, 2)):
        c.set(x, y, WHITE[4])
    for x, y in ((9, 11), (10, 10), (10, 9)):
        c.set(x, y, GLASS[4])
    c.outline()


# ======================================================================================================== glassware

@icon('barometer')
def barometer(c):
    """A mercury barometer: a glass tube on a wooden board, a brass scale by the top of the column, the cistern below."""
    G(c, [
        '......dddc......',
        '.....eddddc.....',
        '.....dinmhb.....',
        '.....dgnmgb.....',
        '.....dinmhb.....',
        '.....dgsrgb.....',
        '.....disrhb.....',
        '.....dcsrcb.....',
        '.....dcsrcb.....',
        '.....dcsrcb.....',
        '.....dcsrcb.....',
        '....eddsrccb....',
        '....dccccccb....',
        '....cbbbbbba....',
        '......baaa......',
    ], K(DARKWOOD, BRASS, GLASS, STEEL))
    c.outline()


@icon('leyden_jar')
def leyden_jar(c):
    """A Leyden jar: glass coated in tin foil to two thirds of its height, a brass rod and ball through the lid."""
    foil = ramp('#B4B2A2')
    c.cyl_v(4, 5, 11, 14, GLASS)
    c.cyl_v(4, 8, 11, 14, foil); c.hline(4, 11, 8, foil[4]); c.hline(5, 10, 14, foil[0])
    c.set(4, 14, None); c.set(11, 14, None)
    c.vline(7, 5, 7, BRASS[1])
    c.rect(4, 4, 11, 4, WOOD[2]); c.hline(5, 10, 3, WOOD[3]); c.set(11, 4, WOOD[1])
    c.vline(7, 2, 2, BRASS[3]); c.vline(8, 2, 2, BRASS[1])
    c.ball(7.5, 1.0, 1.7, 1.5, BRASS)
    c.outline()


@icon('incandescent_lamp')
def incandescent_lamp(c):
    """A light bulb: a pear of clear glass, a glowing filament on its two wires, a brass screw cap."""
    c.ball(7.5, 5.5, 5.3, 5.6, GLASS)
    c.rect(6, 10, 9, 11, GLASS[1]); c.vline(6, 10, 11, GLASS[3])
    glow = (255, 240, 170)
    c.rect(6, 4, 9, 6, glow); c.rect(7, 3, 8, 7, glow)
    c.vline(6, 6, 9, IRON[1]); c.vline(9, 6, 9, IRON[1])
    c.dots([(6, 5), (7, 4), (8, 5), (9, 4)], FIRE[2]); c.dots([(7, 5), (8, 4)], FIRE[4])
    c.cyl_v(6, 11, 9, 13, BRASS); c.hline(6, 9, 12, BRASS[0])
    c.rect(7, 14, 8, 14, DARK[1])
    c.set(4, 3, WHITE[4]); c.set(4, 4, WHITE[4])
    c.outline()


@icon('crystal_detector')
def crystal_detector(c):
    """A cat's-whisker detector: a fine wire on an adjustable arm touching a galena crystal in its cup."""
    G(c, [
        '...ih...........',
        '.rqihiiiiih.....',
        '...hg.....n.....',
        '...hg....n......',
        '...hg.....oon...',
        '...hg....onmk...',
        '...hg...ghhhhg..',
        '.eddddddddddddc.',
        '.dciccccccccicb.',
        '.cbbbbbbbbbbbba.',
    ], K(DARKWOOD, BRASS, STEEL, DARK), oy=3)
    c.outline()


@icon('cathode_ray_tube')
def cathode_ray_tube(c):
    """A cathode-ray tube: the gun in a narrow neck, a glass funnel, and the green glowing screen."""
    glow = ramp('#6FDC96')
    for x in range(2, 12):
        half = 2 if x <= 5 else 2 + (x - 5) * .67
        y0, y1 = round(7.5 - half + .5), round(7.5 + half - .5)
        for y in range(y0, y1 + 1):
            t = (y - y0) / max(y1 - y0, 1)
            c.set(x, y, GLASS[4 if t < .15 else 3 if t < .4 else 2 if t < .75 else 1])
    c.rect(1, 6, 2, 9, DARK[2]); c.vline(1, 6, 9, DARK[3])
    c.rect(3, 7, 6, 8, COPPER[2]); c.hline(3, 6, 7, COPPER[4])
    c.vline(12, 2, 13, glow[2]); c.vline(13, 2, 13, glow[3]); c.vline(14, 4, 11, glow[4])
    c.set(13, 2, glow[1]); c.set(13, 13, glow[1])
    c.dots([(8, 5), (9, 4), (10, 3)], WHITE[4])
    c.outline()


@icon('x_ray_tube')
def x_ray_tube(c):
    """An X-ray tube: a glass bulb with an arm each side, the cathode cup facing a slanted copper target."""
    gl = ramp('#BFE6C6')
    c.cyl_h(1, 7, 14, 9, gl)
    c.cyl_v(7, 1, 8, 4, gl)
    c.ball(7.5, 8.0, 4.7, 4.7, gl)
    c.vline(1, 7, 9, BRASS[2]); c.vline(14, 7, 9, BRASS[1]); c.hline(7, 8, 1, BRASS[2])
    c.hline(2, 4, 8, IRON[1]); c.vline(5, 7, 9, IRON[0])
    c.hline(10, 13, 8, COPPER[1]); c.line(8, 6, 10, 9, COPPER[3]); c.set(9, 6, COPPER[2])
    c.vline(7, 2, 5, IRON[1])
    c.set(5, 5, WHITE[4]); c.set(4, 6, WHITE[4])
    c.outline()


# ======================================================================================================== tool sets

@icon('bronze_tool_set')
def bronze_tool_set(c):
    """Bronze tools: a hafted axe with a flared blade, crossed over a short knife."""
    for x in range(2, 7):                               # the knife, point up and to the left
        c.set(x, x + 4, BRONZE[4]); c.set(x + 1, x + 4, BRONZE[1])
    c.dots([(6, 12), (7, 11), (8, 10)], BRONZE[2])
    c.set(8, 12, WOOD[3]); c.set(9, 13, WOOD[3]); c.set(8, 13, WOOD[1]); c.set(9, 14, WOOD[1])
    c.set(10, 14, BRONZE[2])
    for x in range(3, 14):                              # the axe haft
        c.set(x, 16 - x, WOOD[3]); c.set(x + 1, 16 - x, WOOD[1])
    for y, x1 in ((1, 7), (2, 9), (3, 11), (4, 11), (5, 10), (6, 8), (7, 7)):
        for x in range(6, x1 + 1):
            c.set(x, y, BRONZE[4] if x == 6 else BRONZE[3] if y <= 3 else BRONZE[1] if y >= 6 else BRONZE[2])
    c.outline()


@icon('iron_tool_set')
def iron_tool_set(c):
    """Smith's tools: a hammer crossed over a pair of long-handled tongs."""
    c.dots([(4, 2), (5, 3), (6, 4), (6, 5)], DARK[4])
    c.dots([(2, 4), (3, 5), (4, 6), (5, 6)], DARK[2])
    c.dots([(6, 6), (7, 7)], DARK[3])
    c.dots([(7, 8), (8, 9), (8, 10), (9, 11), (9, 12), (10, 13), (10, 14)], DARK[3])
    c.dots([(8, 7), (9, 8), (10, 8), (11, 9), (12, 9), (13, 10), (14, 10)], DARK[2])
    c.line(1, 14, 9, 6, WOOD[3]); c.line(2, 14, 10, 6, WOOD[1])
    for off, k in ((0, 4), (1, 2), (2, 1)):
        c.line(8 + off, 2, 13, 7 - off, IRON[k])
    c.line(8, 3, 12, 7, IRON[3]); c.line(8, 4, 11, 7, IRON[2])
    c.outline()


@icon('surgical_instruments')
def surgical_instruments(c):
    """A surgeon's steel: a scalpel and a pair of locking forceps laid side by side."""
    G(c, [
        '....e.....dc....',
        '...ee.....dc....',
        '...eed....dc....',
        '...edd....dc....',
        '...edc....dc....',
        '....dc....dc....',
        '....nm....dc....',
        '....nm....lk....',
        '....nm...d..c...',
        '....nm..d....c..',
        '....nm.ddd..ddc.',
        '....nm.d.c..d.c.',
        '....nm.ccc..ccb.',
        '....ml..........',
    ], K(STEEL, DARK, IRON), oy=1)
    c.outline()


# ======================================================================================================== batteries and cells

@icon('battery')
def battery(c):
    """A voltaic pile: copper and zinc discs with brine pads between, stacked inside three rods on a wooden foot."""
    pad = ramp('#6E6250')
    c.box(2, 13, 13, 14, WOOD)
    c.box(4, 1, 11, 2, WOOD)
    for y in range(3, 13):
        c.cyl_v(5, y, 10, y, (COPPER, STEEL, pad)[(y - 3) % 3])
    c.vline(4, 3, 12, DARKWOOD[3]); c.vline(11, 3, 12, DARKWOOD[1])
    c.dots([(12, 3), (13, 4), (13, 5), (14, 6)], COPPER[2])
    c.dots([(3, 12), (2, 11), (1, 10)], COPPER[3])
    c.outline()


@icon('lithium_ion_battery')
def lithium_ion_battery(c):
    """A cylindrical lithium-ion cell lying on its side: a coloured wrap, a steel can end and a button terminal."""
    wrap = ramp('#2E9E8E')
    c.cyl_h(1, 4, 12, 11, wrap)
    c.cyl_h(1, 4, 1, 11, STEEL); c.cyl_h(12, 4, 12, 11, STEEL)
    c.cyl_h(13, 6, 14, 9, STEEL)
    c.hline(8, 10, 8, WHITE[4]); c.vline(9, 7, 9, WHITE[4])
    c.hline(3, 5, 8, WHITE[4])
    c.vline(7, 4, 11, wrap[0])
    c.outline()


@icon('solar_cell')
def solar_cell(c):
    """One solar cell: a dark blue square of silicon with clipped corners, fine fingers and two silver busbars."""
    cell = ramp('#27458A')
    for y in range(2, 14):
        for x in range(2, 14):
            c.set(x, y, cell[1] if y % 2 else cell[3] if x + y < 13 else cell[2])
    for x, y in ((2, 2), (13, 2), (2, 13), (13, 13)):
        c.set(x, y, None)
    c.vline(5, 2, 13, STEEL[3]); c.vline(10, 2, 13, STEEL[2])
    c.outline()


@icon('solar_panel')
def solar_panel(c):
    """A solar panel: cells behind glass in a metal frame, tilted up on a stand."""
    cell = ramp('#27458A')
    c.vline(12, 5, 13, IRON[1]); c.hline(11, 13, 14, IRON[1])
    for r in range(9):
        x0 = 1 + (8 - r) // 2
        y = 2 + r
        for i in range(11):
            edge = r in (0, 8) or i in (0, 10)
            if edge:
                col = STEEL[4] if r == 0 or i == 0 else STEEL[1]
            elif r == 4 or i in (3, 7):
                col = cell[0]
            else:
                col = cell[3] if r < 4 else cell[2]
            c.set(x0 + i, y, col)
    c.vline(3, 11, 13, IRON[2]); c.hline(2, 4, 14, IRON[1])
    c.outline()


# ======================================================================================================== electronics

@icon('core_memory')
def core_memory(c):
    """A core memory plane: a frame strung with crossing wires, a ferrite ring threaded at every crossing."""
    frame = ramp('#A07A4C')
    c.box(1, 1, 13, 13, frame); c.rect(2, 2, 12, 12, frame[2])
    c.rect(3, 3, 11, 11, (26, 24, 30))
    for k in (3, 5, 7, 9, 11):
        c.vline(k, 2, 12, COPPER[1]); c.hline(2, 12, k, COPPER[2])
    for y in (3, 5, 7, 9, 11):
        for x in (3, 5, 7, 9, 11):
            c.set(x, y, STEEL[4] if (x + y) % 4 == 2 else IRON[2])
    c.outline()


@icon('germanium_transistor')
def germanium_transistor(c):
    """An early transistor: a small sealed metal can with a red spot, on three long splayed wires."""
    c.cyl_v(5, 2, 11, 8, STEEL); c.hline(6, 10, 1, STEEL[3]); c.set(7, 1, STEEL[4])
    c.cyl_v(4, 9, 12, 9, IRON)
    c.rect(9, 6, 10, 7, RED[2]); c.set(9, 6, RED[3])
    c.dots([(5, 10), (5, 11), (4, 12), (3, 13), (3, 14)], IRON[3])
    c.vline(8, 10, 14, IRON[2])
    c.dots([(11, 10), (11, 11), (12, 12), (13, 13), (13, 14)], IRON[1])
    c.outline()


@icon('silicon_transistor')
def silicon_transistor(c):
    """A silicon transistor in black plastic: a flat printed face, three straight legs."""
    c.box(4, 3, 10, 9, BLACK); c.hline(5, 9, 2, BLACK[3]); c.hline(5, 9, 3, BLACK[4])
    c.hline(6, 8, 5, STEEL[2]); c.hline(6, 7, 7, STEEL[1])
    for x, k in ((5, 3), (7, 2), (9, 1)):
        c.vline(x, 10, 14, STEEL[k])
    c.outline()


@icon('integrated_circuit')
def integrated_circuit(c):
    """An integrated circuit in a dual in-line package: a black slab standing on two rows of legs."""
    G(c, [
        '....g.g.g.g.g...',
        '..eeeeeeeeeeee..',
        '..dWdddddddddd..',
        '..adddddddddcc..',
        '..dddddddddddc..',
        '..cccccccccccb..',
        '..bbbbbbbbbbba..',
        '...j.j.j.j.j.j..',
        '...i.i.i.i.i.i..',
        '...h.h.h.h.h.h..',
    ], K(BLACK, STEEL, W=WHITE[3]), oy=3)
    c.outline()


@icon('memory_chip')
def memory_chip(c):
    """A memory chip seen from above: a tall thin package with close-set leads down both long sides."""
    c.box(4, 1, 11, 14, BLACK)
    for y in (2, 4, 6, 8, 10, 12):
        c.hline(2, 3, y, STEEL[3]); c.hline(12, 13, y, STEEL[1])
    c.set(5, 2, WHITE[3])
    c.hline(6, 9, 5, BLACK[4]); c.hline(6, 8, 7, BLACK[4]); c.hline(6, 9, 9, BLACK[4])
    c.outline()


@icon('microprocessor')
def microprocessor(c):
    """A microprocessor: a square ceramic package with a gold lid over the die, pins showing under its edge."""
    cer = ramp('#8A6A9A')
    c.box(2, 1, 13, 12, cer)
    c.box(5, 4, 10, 9, GOLD)
    c.set(2, 12, None); c.set(3, 11, GOLD[3])
    for x in (3, 5, 7, 9, 11, 13):
        c.set(x, 13, GOLD[3]); c.set(x, 14, GOLD[1])
    c.hline(4, 11, 2, cer[3])
    c.outline()


@icon('server_cpu')
def server_cpu(c):
    """A server processor: a big rectangular board carrying a stepped steel heat spreader."""
    c.box(2, 1, 13, 14, PCB)
    c.box(3, 3, 12, 12, STEEL)
    c.box(4, 4, 11, 11, ramp('#C4CCD6'))
    c.hline(6, 9, 6, STEEL[1]); c.hline(6, 8, 8, STEEL[1])
    c.set(3, 13, GOLD[3])
    c.dots([(5, 2), (7, 2), (9, 2), (8, 13), (10, 13)], GOLD[2])
    c.set(2, 7, None); c.set(13, 7, None)
    c.outline()


@icon('memory_module')
def memory_module(c):
    """A memory module: a long narrow board, a row of chips, gold fingers along the bottom edge with a key notch."""
    G(c, [
        '.eddddddddddddc.',
        '.dihdihddihdihc.',
        '.dhgchgcchgchgb.',
        '.dhgchgcchgchgb.',
        '.dgfcgfccgfcgfb.',
        '.cccccccccccccb.',
        '.nmnmnmn.mnmnmn.',
        '.mlmlmlm.lmlmlm.',
    ], K(PCB, BLACK, GOLD), oy=4)
    c.set(1, 7, None); c.set(14, 7, None)
    c.outline()


@icon('laser_diode')
def laser_diode(c):
    """A laser diode: a small gilt can on three leads, a window in its cap and the red beam leaving it."""
    c.hline(1, 4, 5, STEEL[3]); c.hline(1, 4, 7, STEEL[2]); c.hline(1, 4, 9, STEEL[1])
    c.cyl_h(5, 3, 6, 11, GOLD)
    c.cyl_h(7, 4, 10, 10, GOLD)
    c.vline(11, 5, 9, GOLD[1]); c.vline(11, 6, 8, (120, 20, 30))
    c.hline(12, 14, 7, (255, 96, 80)); c.dots([(13, 6), (13, 8), (14, 6), (14, 8)], RED[2])
    c.outline()


@icon('transistor_computer')
def transistor_computer(c):
    """A transistor computer: a cabinet with two tape reels behind glass, rows of panel lamps, and vents."""
    G(c, [
        '.eeeeeeeeeeeeed.',
        '.dffnnffffnnffb.',
        '.dfnffnffnffnfb.',
        '.dfnffnffnffnfb.',
        '.dffnnffffnnffb.',
        '.dffffffffffffb.',
        '.dccccccccccccb.',
        '.dcfRfYfGfRffcb.',
        '.dcfGfRfYfGffcb.',
        '.dccccccccccccb.',
        '.dcbbbbccbbbbcb.',
        '.dccccccccccccb.',
        '.cbbbbbbbbbbbba.',
        '..gg........gg..',
    ], K(ramp('#8D9CAB'), DARK, WHITE, R=(240, 80, 60), Y=(245, 205, 80), G=(110, 220, 120)), oy=1)
    c.outline()


@icon('printed_circuit_board')
def printed_circuit_board(c):
    """A single-sided board: brown phenolic with bright copper tracks ending in drilled pads."""
    ph = ramp('#96683A')
    c.box(1, 2, 14, 13, ph)
    tr = COPPER[4]
    c.hline(3, 8, 4, tr); c.vline(8, 4, 7, tr); c.hline(8, 12, 7, tr)
    c.vline(4, 6, 11, tr); c.hline(4, 9, 11, tr)
    c.hline(6, 12, 9, tr); c.vline(12, 9, 11, tr)
    c.hline(10, 12, 4, tr)
    for x, y in ((3, 4), (12, 7), (4, 6), (9, 11), (6, 9), (12, 11), (10, 4), (12, 4)):
        c.set(x, y, GOLD[4])
    for x, y in ((2, 3), (13, 3), (2, 12), (13, 12)):
        c.set(x, y, ph[0])
    c.outline()


@icon('multilayer_circuit_board')
def multilayer_circuit_board(c):
    """A multilayer board seen at its corner: green laminate on top, the copper layers showing as stripes in its edge."""
    for y in range(8, 14):
        c.hline(1, 10, y, COPPER[3] if y % 2 else PCB[1])
    for i in range(1, 5):
        c.hline(1 + i, 10 + i, 8 - i, PCB[2] if i < 4 else PCB[3])
        for y in range(9 - i, 14 - i):
            c.set(10 + i, y, COPPER[1] if (y + i) % 2 else PCB[0])
    c.hline(1, 10, 8, PCB[4])
    c.dots([(4, 6), (8, 6), (11, 5), (6, 5)], GOLD[3])
    c.hline(5, 7, 6, PCB[4]); c.hline(7, 10, 5, PCB[4]); c.hline(9, 12, 6, PCB[3])
    c.outline()


@icon('motherboard')
def motherboard(c):
    """A motherboard from above: the processor socket, memory slots, expansion slots, the port block and a heatsink."""
    mb = ramp('#1E7050')
    c.box(1, 1, 14, 14, mb)
    c.box(4, 3, 8, 7, WHITE); c.rect(5, 4, 7, 6, STEEL[1]); c.set(6, 5, DARK[1])
    for x in (10, 12):
        c.vline(x, 2, 8, BLACK[1]); c.set(x, 2, WHITE[3]); c.set(x, 8, WHITE[3])
    c.hline(3, 10, 10, BLACK[1]); c.set(3, 10, WHITE[3])
    c.hline(3, 8, 12, BLACK[1]); c.set(3, 12, WHITE[3])
    c.rect(1, 2, 2, 7, STEEL[2]); c.vline(1, 2, 7, STEEL[4]); c.set(2, 4, DARK[1]); c.set(2, 6, DARK[1])
    c.box(11, 10, 13, 12, BLUE)
    c.outline()


@icon('network_interface_card')
def network_interface_card(c):
    """A network card: a short board with a cable socket at its metal bracket, a controller chip, gold edge fingers."""
    G(c, [
        '.jiii...........',
        '.jh.............',
        '.jheddddddddddc.',
        '.jhjiihcnnnnccb.',
        '.Ghihhgcmmmmlcb.',
        '.jhihhgcmmmmlcb.',
        '.Yhihhgcmlllkcb.',
        '.jhhgggcccccccb.',
        '.jhcbbbbbbbbbba.',
        '.jh...srsr.rsr..',
        '.jh...rqrq.qrq..',
        '.jh.............',
        '.ig.............',
    ], K(PCB, STEEL, BLACK, GOLD, G=(110, 230, 120), Y=(250, 200, 70)), oy=1)
    c.outline()
