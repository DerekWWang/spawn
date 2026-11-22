"""Tools, weapons, armour, unfinished blanks and ordnance: 81 item icons, each drawn by hand.

Held tools follow the vanilla convention (on the diagonal, head upper right, handle lower left). Each tool shape has
one helper that draws it in every material, and the material changes the technology as well as the colour: knapped
stone and obsidian are flaked and lashed on with cord, copper is a plain flat casting bound into a cleft haft, bronze
is socketed with a ribbed collar, wrought iron has an eye for the haft, hammer facets and a ground edge.
A blank is the bare head or plate as it leaves the mould (sprue and flash still on) or the anvil (black with scale).

Grid letters: the first ramp passed to K is a-e (dark to light), the second f-j, the third k-o, the fourth p-t;
capitals are spot colours named in the call.
"""
from pixel import (BRASS, CLOTH, COPPER, DARK, DARKWOOD, FIRE, IRON, LEATHER, PAPER, RED, STEEL, STONE, WHITE, WOOD,
                   icon, mix, ramp)

LETTERS = 'abcdefghijklmnopqrstuvwxy'
FLINT = ramp('#857C6C')
OBSID = [(14, 12, 22), (30, 26, 44), (52, 46, 74), (98, 90, 136), (206, 200, 236)]
BRONZE = ramp('#B8873A')
WROUGHT = ramp('#747985')
SCALE = ramp('#62646F')            # iron black from the fire
CORD = ramp('#D6C28E')
SINEW = ramp('#B9805C')
ASH = ramp('#B89462')
GLINT = (255, 255, 255)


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


def bind(fn, *args):
    """One helper drawn for one material, as a drawing of the canvas alone."""
    return lambda c: fn(c, *args)


def haft(c, R, n=12, x=1, y=14):
    """A handle on the diagonal, two pixels wide: lit on its upper left, shaded on its lower right, darker at the butt."""
    for i in range(n):
        c.set(x + i, y - i, R[2] if i < 2 else R[3])
        c.set(x + i + 1, y - i, R[0] if i < 2 else R[1])


# material -> (metal ramp, haft ramp, binding ramp)
MAT = {
    'stone': (FLINT, DARKWOOD, CORD),
    'obsidian': (OBSID, DARKWOOD, SINEW),
    'copper': (COPPER, WOOD, CORD),
    'bronze': (BRONZE, WOOD, BRONZE),
    'iron': (WROUGHT, ASH, STEEL),
}


def key_for(mat):
    m, w, b = MAT[mat]
    return K(m, w, b, W=GLINT, S=STEEL[4])


# =========================================================================================================== axes

AXE = {
    'stone': [                      # a flaked flint wedged through the haft and lashed crosswise with cord
        '................',
        '...cdd..........',
        '.cdeddcb........',
        '.dedcdccbb.n....',
        '.cdccebcccnmn...',
        '.bccbcdbbnmnml..',
        '..abbccbaamnl...',
        '....aabb...l....',
    ],
    'obsidian': [                   # a glassy black blade, conchoidal scars, bound with sinew
        '................',
        '.e..............',
        '.deb............',
        '.cdecb.....n....',
        '.bcdWdcbb.nmn...',
        '.bccdecbbnmnml..',
        '..bbccdbaamnl...',
        '...aabbb...l....',
    ],
    'copper': [                     # a plain flat axe cast in an open mould, bound into a cleft haft with rawhide
        '................',
        '................',
        '................',
        '.edd............',
        '.edddcc....nm...',
        '.edccccdddnmccb.',
        '.edcccccccccbba.',
        '.edcccbbbnmbb...',
        '.dbb.....nl.....',
    ],
    'bronze': [                     # a socketed axe: crescent blade, ribbed collar round the haft
        '................',
        '..ed............',
        '.eddc...........',
        '.edccc.....ec...',
        '.edccccccbebeb..',
        '.edcccccbbebea..',
        '.eccccb..bab....',
        '.dccb...........',
        '..bb............',
    ],
    'iron': [                       # a bearded axe forged round an eye, hammer facets, a ground edge
        '................',
        '................',
        '................',
        '.Sdccdccbdc.....',
        '.SdcdccdccbcW...',
        '.Sdccdcbbacba...',
        '.Sdcdcb.........',
        '.Sdccb..........',
        '..Sba...........',
    ],
}


def axe(c, mat):
    haft(c, MAT[mat][1], 12)
    G(c, AXE[mat], key_for(mat))
    c.outline()


for _m, _id in (('stone', 'knapped_stone_axe'), ('obsidian', 'obsidian_axe'), ('copper', 'copper_axe'),
                ('bronze', 'bronze_axe'), ('iron', 'forged_iron_axe')):
    icon(_id)(bind(axe, _m))


# ======================================================================================================= pickaxes

PICK = {
    'stone': [                      # a long flint spike lashed across the haft
        '................',
        '................',
        '....bcddc..n....',
        '.bcdedccdcnmn...',
        'accbb..bcnmnml..',
        '..........nmlcc.',
        '...........lbdc.',
        '.............cb.',
        '.............cb.',
        '.............ba.',
        '.............a..',
    ],
    'obsidian': [                   # a thin glassy point
        '................',
        '................',
        '.....cdec..n....',
        '..bcdeWdccnmn...',
        'bccb....bnmnml..',
        '..........nmldc.',
        '...........l.eb.',
        '.............db.',
        '.............cb.',
        '.............ba.',
        '.............a..',
    ],
    'copper': [                     # a cast double point, thick in the middle, the haft end showing in its hole
        '................',
        '......ddddd.....',
        '....ddcccccdd...',
        '...dccbbbcccdd..',
        '...cb.....cciec.',
        '...........cgcc.',
        '...........bccc.',
        '............bcc.',
        '............bcc.',
        '.............bc.',
        '.............b..',
    ],
    'bronze': [                     # socketed, with a ribbed collar
        '................',
        '....dddddd......',
        '..dcccccccdd....',
        '.cb......bccedc.',
        '..........bedcc.',
        '..........dcabc.',
        '.............bc.',
        '.............bc.',
        '.............bc.',
        '.............bc.',
        '..............b.',
    ],
    'iron': [                       # a pick and mattock forged round a square eye
        '................',
        '....cdcdc.......',
        '..Sdccdccdcc....',
        '.Sc.....bdccdc..',
        '...........acbc.',
        '...........cbcd.',
        '............bdc.',
        '............bcc.',
        '............bdc.',
        '...........bccc.',
        '...........SSSS.',
    ],
}


def pickaxe(c, mat):
    haft(c, MAT[mat][1], 11)
    G(c, PICK[mat], key_for(mat))
    c.outline()


for _m, _id in (('stone', 'knapped_stone_pickaxe'), ('obsidian', 'obsidian_pickaxe'), ('copper', 'copper_pickaxe'),
                ('bronze', 'bronze_pickaxe'), ('iron', 'forged_iron_pickaxe')):
    icon(_id)(bind(pickaxe, _m))


# =========================================================================================================== hoes

HOE = {
    'stone': [                      # a flint blade lashed to the crook of an elbow haft
        '................',
        '................',
        '...nmnhhhhhh....',
        '..cdnmlgg.......',
        '.cdedcl.........',
        '.bcdcb..........',
        '.bccb...........',
        '..ab............',
    ],
    'obsidian': [
        '................',
        '................',
        '....nmhhhhhh....',
        '..edcnmgg.......',
        '.cdWcbl.........',
        '.bdecb..........',
        '.bccb...........',
        '.ab.............',
    ],
    'copper': [                     # a flat cast blade, its tang bound to the crook
        '................',
        '................',
        '...nmnmhhhhh....',
        '.eddnmnlgg......',
        '.edccc..........',
        '.edcc...........',
        '.edcb...........',
        '.dbb............',
    ],
    'bronze': [                     # a broad socketed blade on a cast neck
        '................',
        '....ddddddd.....',
        '..eddcbbbbcebe..',
        '.edccb.....beb..',
        '.edcc...........',
        '.edcc...........',
        '.edcb...........',
        '..bb............',
    ],
    'iron': [                       # a goose neck drawn out from the eye, a thin hammered blade
        '................',
        '.....ccccc......',
        '...ddc...ccdc...',
        '..dcb......c.c..',
        '.Sdc........b...',
        '.Sdc............',
        '.Sdb............',
        '.SSb............',
    ],
}


def hoe(c, mat):
    haft(c, MAT[mat][1], 12)
    G(c, HOE[mat], key_for(mat))
    c.outline()


for _m, _id in (('stone', 'knapped_stone_hoe'), ('obsidian', 'obsidian_hoe'), ('copper', 'copper_hoe'),
                ('bronze', 'bronze_hoe'), ('iron', 'forged_iron_hoe')):
    icon(_id)(bind(hoe, _m))


# ============================================================================================ shovel, sword, spear

@icon('bronze_shovel')
def bronze_shovel(c):
    """A cast spade blade with a midrib, socketed on to its handle."""
    haft(c, WOOD, 8)
    G(c, [
        '................',
        '...........ddc..',
        '.........ddddec.',
        '........dddddcb.',
        '........dddeccb.',
        '........ddeccb..',
        '.......ecebbb...',
        '......ebeb......',
        '......beb.......',
    ], key_for('bronze'))
    c.outline()


@icon('bronze_sword')
def bronze_sword(c):
    """A leaf-shaped blade with a midrib, cast in one with its guard; grip plates riveted on."""
    G(c, [
        '................',
        '.............de.',
        '............dec.',
        '..........ddecb.',
        '.........ddeccb.',
        '........ddeccb..',
        '........deccb...',
        '.......deccb....',
        '..d...deccb.....',
        '..dc.deccb......',
        '...ccccb........',
        '...bjcc.........',
        '...jWhbc........',
        '..dhg..b........',
        '.dcb............',
    ], K(BRONZE, DARKWOOD, W=BRONZE[4]))
    c.outline()


@icon('spear')
def spear(c):
    """A flaked flint point lashed with cord into the split end of a long shaft."""
    haft(c, WOOD, 9)
    G(c, [
        '................',
        '.............de.',
        '...........cdec.',
        '..........cdecb.',
        '..........dedcb.',
        '.........nccbb..',
        '........nmnl....',
        '.......nmnl.....',
        '........nl......',
    ], key_for('stone'))
    c.outline()


# ========================================================================================================== blanks
# Castings come out of the mould dull, with the sprue still on and sand baked to the skin; forgings come off the
# anvil black with fire scale, bright only where the hammer knocked it off, with no edge ground yet.

RAW = {'copper': ramp('#B4663C'), 'bronze': ramp('#A27A38')}
SAND = ramp('#D2BE94')
RUST = ramp('#A85A30')


def cast(c, mat, rows):
    G(c, rows, K(RAW[mat], SAND))
    c.outline()


def forged(c, rows):
    key = K(SCALE)
    key.update(g=WROUGHT[3], G=WROUGHT[4], k=RUST[2])
    G(c, rows, key)
    c.outline()


def blank(ident, mat, rows):
    icon(ident)(bind(forged, rows) if mat == 'iron' else bind(cast, mat, rows))


blank('copper_axe_blank', 'copper', [       # a flat axe from an open mould, the sprue on its butt
    '................',
    '................',
    '................',
    '..dd............',
    '.ddddc..........',
    '.dddddccc...dd..',
    '.ddddcccccccddc.',
    '.ddhccccccccedc.',
    '.dccchcccbbbdcb.',
    '.cccccbbb...cb..',
    '.ccbbb..........',
    '..bb............',
])
blank('bronze_axe_blank', 'bronze', [       # a socketed axe: open socket, side loop, mould seam down the face
    '................',
    '.....dddddd.....',
    '....dcaaaabc....',
    '....edccccbb....',
    '.....dcecbb.....',
    '.....dcecbbbb...',
    '.....dcecb.b....',
    '.....dcecbbb....',
    '....ddcecbb.....',
    '....dccecbbb....',
    '...ddccecbbbb...',
    '..ddcccecccbbb..',
    '..dccccecccbbb..',
    '...ccccccccbb...',
    '.....bbbbbb.....',
])
blank('forged_iron_axe_blank', 'iron', [    # a bearded head welded round its eye, thick at the edge
    '................',
    '................',
    '................',
    '.bcccgcbb.......',
    '.bcgccbccbbcccb.',
    '.bccbcgcbccaacc.',
    '.bcgccbccbbcccb.',
    '.bccbcckb.......',
    '.bcgccb.........',
    '.bccbcb.........',
    '.bbcbb..........',
    '..bbb...........',
])
blank('copper_pickaxe_blank', 'copper', [   # a double point with its haft hole cored, sprue on the crown
    '................',
    '................',
    '......ddd.......',
    '......dcc.......',
    '.......cb.......',
    '....ddddddd.....',
    '..dddcccccccc...',
    '.ddccchaacccccc.',
    '.dccbbbaabbbccc.',
    '.dcb..bbbb..bcb.',
    '.cb..........cb.',
    '.b............b.',
])
blank('bronze_pickaxe_blank', 'bronze', [   # slender points on a ribbed socket
    '................',
    '................',
    '................',
    '....ddddddd.....',
    '..ddccccccccd...',
    '.dccbdccebbcccc.',
    '.cb..edcecb..bc.',
    '.b...dccebb...b.',
    '.....edcecb.....',
    '.....dcaaab.....',
    '......bbbb......',
])
blank('forged_iron_pickaxe_blank', 'iron', [    # a bar drawn to a point one end and a mattock the other, eye punched
    '................',
    '................',
    '................',
    '......bccgcb....',
    '...bcgccaaccgcc.',
    '.bccgcccaacccbc.',
    '.bbccbccccbccgc.',
    '...bbbbbbbbbbcc.',
    '.............cc.',
    '.............bb.',
])
blank('copper_hoe_blank', 'copper', [       # a broad flat blade with a tang
    '................',
    '......ddd.......',
    '......dcc.......',
    '.......cb.......',
    '.......cb.......',
    '.......cb.......',
    '......dccb......',
    '..ddddcccccccb..',
    '.dddcccccccccbb.',
    '.ddcchcccccccbb.',
    '.dccccccchcccbb.',
    '.dcccccccccccbb.',
    '.cbbbbbbbbbbbbb.',
])
blank('bronze_hoe_blank', 'bronze', [       # the blade cast in one with its socket
    '................',
    '.....daaab......',
    '.....edccb......',
    '.....dcccb......',
    '.....edccb......',
    '.....dcccb......',
    '....ddcecbb.....',
    '...dddcecccb....',
    '..dddccecccbb...',
    '..ddcccecccbb...',
    '.ddccccecccccb..',
    '.dcccccccccbbb..',
    '.cbbbbbbbbbbbb..',
])
blank('forged_iron_hoe_blank', 'iron', [    # an eye, a neck and a thin hammered blade
    '................',
    '......bccb......',
    '.....bcaacb.....',
    '.....bcaacb.....',
    '......bccb......',
    '.......cb.......',
    '.......gb.......',
    '..bccgccccgccb..',
    '.bcgccbccgccbcb.',
    '.bccbcgccbccgcb.',
    '.bcgccbccgccbcb.',
    '.bbcbbkbbcbbcbb.',
])
blank('copper_shovel_blank', 'copper', [    # a flat spade blade with a long tang
    '................',
    '.......dd.......',
    '.......cb.......',
    '.......cb.......',
    '.......cb.......',
    '....dddccbbb....',
    '...ddccccccbb...',
    '...ddchccccbb...',
    '...dcccccccbb...',
    '...dcccccccbb...',
    '...dccccchbbb...',
    '....dcccccbb....',
    '.....ccccbb.....',
    '......ccbb......',
    '.......bb.......',
])
blank('bronze_shovel_blank', 'bronze', [    # socketed, with a midrib
    '................',
    '.....daaab......',
    '.....edccb......',
    '.....dcccb......',
    '..ddddcecbbbb...',
    '..dddccecccbb...',
    '..ddcccecccbb...',
    '..ddcccecccbb...',
    '..dccccecccbb...',
    '...dcccecccb....',
    '...ccccecccb....',
    '....cccecbb.....',
    '.....ccebb......',
    '......cbb.......',
])
blank('forged_iron_shovel_blank', 'iron', [     # a square plate with its two straps not yet closed round a handle
    '................',
    '.....bc..cb.....',
    '.....bc..cb.....',
    '.....bcg.cb.....',
    '.....bccccb.....',
    '...bccgcccgcb...',
    '...bcgccbccgb...',
    '...bccbcgccbb...',
    '...bgccbccgcb...',
    '...bccgccbccb...',
    '...bcbccgccbb...',
    '...bccgcbcckb...',
    '....bcbccgbb....',
    '.....bbbbbb.....',
])
blank('copper_sword_blank', 'copper', [     # a short broad blade, rivet holes at the butt for a grip
    '................',
    '.............dd.',
    '............ddc.',
    '...........ddcb.',
    '..........ddccb.',
    '.........ddccb..',
    '........ddcccb..',
    '.......ddcccb...',
    '......ddcccbb...',
    '.....ddchcbb....',
    '....ddcccbb.....',
    '...ddcacbb......',
    '..ddcccbb.......',
    '..caccbb........',
    '..cbbb..........',
])
blank('bronze_sword_blank', 'bronze', [     # a leaf blade and tang, sprue still on the tang
    '................',
    '.............dd.',
    '...........ddec.',
    '..........ddecb.',
    '.........ddeccb.',
    '........ddeccb..',
    '........deccbb..',
    '.......deccb....',
    '......deccb.....',
    '.....deccb......',
    '....ddecb.......',
    '....dcbb........',
    '...dcb..........',
    '.ddcb...........',
    '.dccb...........',
])
blank('forged_iron_sword_blank', 'iron', [  # a flat bar and a long tang, the point not yet cut
    '................',
    '...........bcc..',
    '..........bcgcb.',
    '.........bccbcb.',
    '........bcgccb..',
    '.......bccbcb...',
    '......bcgccb....',
    '.....bccbcb.....',
    '....bcgccb......',
    '....bcbcb.......',
    '....bccb........',
    '...bcb..........',
    '..bcb...........',
    '.bcb............',
    '.bb.............',
])
blank('copper_spear_blank', 'copper', [     # a leaf point with a flat tang
    '................',
    '.......dc.......',
    '......ddcb......',
    '......decb......',
    '.....ddecbb.....',
    '.....ddeccb.....',
    '....dddeccbb....',
    '....ddceccbb....',
    '....ddceccbb....',
    '.....dcecbb.....',
    '......dcbb......',
    '.......cb.......',
    '.......cb.......',
    '......dccb......',
    '......dccb......',
])
blank('iron_spear_blank', 'iron', [         # a narrow blade and a socket rolled from the flat, its seam open
    '................',
    '.......c........',
    '.......cb.......',
    '......bgcb......',
    '......bcgb......',
    '.....bcgccb.....',
    '.....bccgcb.....',
    '.....bcgccb.....',
    '......bcgb......',
    '......bccb......',
    '......bcab......',
    '.....bccacb.....',
    '.....bgcacb.....',
    '.....bccacb.....',
    '.....baaaab.....',
])


# ========================================================================================================== armour
# Finished bronze armour is drawn front on, as vanilla draws it. A blank is the plates before they are trimmed,
# punched and riveted: copper is raised from sheet under the hammer (dimpled, the rim still ragged), bronze is cast
# (sprue, runner and flash still on), wrought iron is a set of separate plates and lames with their rivet holes.

@icon('bronze_helmet')
def bronze_helmet(c):
    """A closed bronze helmet: domed skull, brow rib, nasal bar and long cheek pieces."""
    G(c, [
        '................',
        '.....dddddd.....',
        '...deddddcccb...',
        '..deeddddccccb..',
        '..dedddddccccb..',
        '..dddddddccccb..',
        '..ddddddcccccb..',
        '..eeeeeeeddddc..',
        '..dcaaadcaaabb..',
        '..dcaaadcaaabb..',
        '..dccbadcabcbb..',
        '..dccb.dc.bcbb..',
        '..dccb....bcbb..',
        '...dcb....bcb...',
        '...cb......bb...',
    ], K(BRONZE))
    c.outline()


@icon('bronze_chestplate')
def bronze_chestplate(c):
    """A bronze cuirass: shoulder straps, the chest and belly modelled in the plate, a turned rim."""
    G(c, [
        '................',
        '..ddd......ddc..',
        '..dddd....dccb..',
        '..edddd..dcccb..',
        '..eddddddcccbb..',
        '..eeddddbdccbb..',
        '..edddddbdccbb..',
        '..ddddccbbcccb..',
        '..cbbbbccbbbbb..',
        '...dddcbdcccb...',
        '...dccbbdccbb...',
        '...dddcbdcccb...',
        '...dccbbcccbb...',
        '..eeddddddcccb..',
        '..dcccccccbbbb..',
    ], K(BRONZE))
    c.outline()


@icon('bronze_leggings')
def bronze_leggings(c):
    """A riveted belt and bronze lames down each leg."""
    G(c, [
        '................',
        '..eddddddddddc..',
        '..dcWccccccWcb..',
        '..dddddccccccb..',
        '..edddc..dcccb..',
        '..eddcb..dcccb..',
        '..dddcb..dccbb..',
        '..bbbbb..bbbbb..',
        '..eddcb..dcccb..',
        '..dddcb..dccbb..',
        '..bbbbb..bbbbb..',
        '..eddcb..dcccb..',
        '..dddcb..dccbb..',
        '..dccbb..dcbbb..',
        '..cbbbb..cbbbb..',
    ], K(BRONZE, W=BRONZE[4]))
    c.outline()


@icon('bronze_boots')
def bronze_boots(c):
    """A pair of bronze greaves over plated feet."""
    G(c, [
        '................',
        '................',
        '................',
        '..eddd....dddc..',
        '..eddc....dccb..',
        '..eddc....dccb..',
        '..dddc....dccb..',
        '..bbbb....bbbb..',
        '..eddc....dccb..',
        '..dddc....dccb..',
        '.eeddc....ddccb.',
        '.edccc....dcccb.',
        '.dccbb....ccbbb.',
        '.bbbbb....bbbbb.',
    ], K(BRONZE))
    c.outline()


blank('copper_helmet_blank', 'copper', [    # a bowl raised from sheet, rings of hammer marks, the rim untrimmed
    '................',
    '.....eddddc.....',
    '....edddcccc....',
    '...edbdbcbcbc...',
    '..edddddccccbb..',
    '..ddbdbdcbcbcb..',
    '..ddddcccccbbb..',
    '.ddbdbcbcbcbcbb.',
    '.ddddccccccbbbb.',
    '.dcbcbcbcbcbcbb.',
    '.dccccccccbbbbb.',
    '.cccccccbbbbbbb.',
    '..b.bb.bb.bb.b..',
])
blank('bronze_helmet_blank', 'bronze', [    # the skull cast with its crest ridge and brow rib, sprue on the crown
    '................',
    '......ddc.......',
    '.......cb.......',
    '.....ddecbb.....',
    '...dddcecccbb...',
    '..dddccecccbbb..',
    '..ddcccecccbbb..',
    '.ddccccecccccbb.',
    '.ddcchcecccccbb.',
    '.dcccccecchccbb.',
    '.dcccccccccccbb.',
    '.eeeeeeeddddccb.',
    '.cbbbbbbbbbbbbb.',
])
blank('forged_iron_helmet_blank', 'iron', [     # two skull plates and the brow band that will join them
    '................',
    '................',
    '....bcc..ccb....',
    '...bcgc..cgcb...',
    '..bcgcc..ccgcb..',
    '..bccgc..cgccb..',
    '.bcgccc..cccgcb.',
    '.bccccb..bccccb.',
    '.bbbbbb..bbbbbb.',
    '................',
    '.bcgccgccgccgcb.',
    '.bacccaccacccab.',
    '.bbbbbbbbbbbbbb.',
])
blank('copper_chestplate_blank', 'copper', [    # a breast plate beaten out of sheet, flat, ragged at the hem
    '................',
    '..ddd......ddc..',
    '..dddd....dccb..',
    '...ddddddcccb...',
    '...dddcdcccbb...',
    '..ddcddccbccbb..',
    '..dddccdcccbbb..',
    '..dcdccccbccbb..',
    '..ddccdccccbbb..',
    '..dccccbccbcbb..',
    '..dcdcccccccbb..',
    '..dccccdcbcbbb..',
    '..ccccccccbbbb..',
    '..b.bb.bbb.bb...',
])
blank('bronze_chestplate_blank', 'bronze', [    # a cast cuirass front, the sprue in the neck, flash round the hem
    '................',
    '..ddd.dcc..ddc..',
    '..dddd.cb.dccb..',
    '..dddddccdcccb..',
    '..ddddddccccbb..',
    '..dddddbdcccbb..',
    '..ddcccbdccbbb..',
    '..cbbbbccbbbbb..',
    '...ddchbdcccb...',
    '...dccbbdccbb...',
    '...ddccbdchcb...',
    '...dccbbcccbb...',
    '...cccccccbbb...',
    '..b.b.bb.b.bb...',
])
blank('forged_iron_chestplate_blank', 'iron', [     # a breast plate and two belly lames, punched for rivets
    '................',
    '..bcc......ccb..',
    '..bcgc....cgcb..',
    '..bccgccccgccb..',
    '..bcgcccgcccbb..',
    '..bccgccccgcbb..',
    '..bacccgccccab..',
    '..bbbbbbbbbbbb..',
    '................',
    '..bagccgccgcab..',
    '..bbbbbbbbbbbb..',
    '................',
    '..bacgccgcccab..',
    '..bbbbbbbbbbbb..',
])
blank('copper_leggings_blank', 'copper', [  # two thigh plates cut from hammered sheet, not yet curved
    '................',
    '................',
    '.dddddc..ddcccb.',
    '.ddcddc..dccbcb.',
    '.dddccc..dcccbb.',
    '.ddcdcc..dcbccb.',
    '.dddccc..dcccbb.',
    '..dcdcc..dccbb..',
    '..ddccc..dcccb..',
    '..dccdc..dbccb..',
    '..ddccc..dcccb..',
    '..dcccb..dccbb..',
    '..dcdcb..dcbbb..',
    '..cbbbb..cbbbb..',
])
blank('bronze_leggings_blank', 'bronze', [  # two ribbed greaves still joined by the runner they were poured through
    '................',
    '......ddc.......',
    '...ddddccccbb...',
    '...dc......cb...',
    '..dddc....dccb..',
    '..ddec....decb..',
    '..ddec....decb..',
    '..ddec....decb..',
    '..dcec....dceb..',
    '..dcec....dceb..',
    '..dchc....dcbb..',
    '..dccb....dcbb..',
    '...ccb....ccb...',
    '...bb......bb...',
])
blank('forged_iron_leggings_blank', 'iron', [   # a stack of lames for each leg, punched at the ends
    '................',
    '................',
    '.bcgccb..bcgccb.',
    '.bacbab..bacbab.',
    '................',
    '.bccgcb..bccgcb.',
    '.bacbab..bacbab.',
    '................',
    '.bcgccb..bcgccb.',
    '.bacbab..bacbab.',
    '................',
    '..bcgcb..bcgcb..',
    '..bbbbb..bbbbb..',
])
blank('copper_boots_blank', 'copper', [     # a pair of soles cut from hammered sheet
    '................',
    '................',
    '...ddc....dcc...',
    '..dddcb..ddccb..',
    '..ddccb..dcccb..',
    '..dcdcb..dcbcb..',
    '..ddccb..dcccb..',
    '...dcc....ccb...',
    '...dcb....dcb...',
    '..ddccb..dcccb..',
    '..dcdcb..dcbcb..',
    '..dcccb..dccbb..',
    '...cbb....cbb...',
])
blank('bronze_boots_blank', 'bronze', [     # two cast boot plates on their runner
    '................',
    '................',
    '......ddc.......',
    '...ddddccccbb...',
    '...dc......cb...',
    '..dddc....dccb..',
    '..ddec....decb..',
    '..ddec....decb..',
    '.dddcc....dcccb.',
    '.ddccc....dcccb.',
    '.dchcb....ccbbb.',
    '.bbbbb....bbbbb.',
])
blank('forged_iron_boots_blank', 'iron', [  # foot lames, each a little wider than the last, and the toe caps
    '................',
    '................',
    '................',
    '...bgcb..bgcb...',
    '...babb..babb...',
    '................',
    '..bcgcb..bcgcb..',
    '..baccb..bacbb..',
    '................',
    '.bcgccb..bcgccb.',
    '.bccgcb..bcgccb.',
    '.bbbbbb..bbbbbb.',
])


# ============================================================================================ firearms and their parts

WALNUT = ramp('#7A4A2C')
GUNIRON = ramp('#5C606C')
LEAD = ramp('#7C8496')


def band(c, x, y, n, cols):
    """A straight bar on the diagonal from (x, y) up to the right, n steps long; cols are its lines from the upper
    left edge to the lower right edge, so the first is the lit side and the last the shaded one."""
    for i in range(n):
        for k, col in enumerate(cols):
            if col is not None:
                c.set(x + i + (k + 1) // 2, y - i + k // 2, col)


@icon('musket')
def musket(c):
    """A flintlock musket: walnut stock, a long steel barrel, the lock and a brass trigger guard at the wrist."""
    G(c, [
        '................',
        '.............ec.',
        '............ecb.',
        '...........edh..',
        '..........edhg..',
        '.........edhg...',
        '........ednf....',
        '.......edhg.....',
        '....Fbedhg......',
        '.....cbihg......',
        '....jihhgm......',
        '...jihgfm.......',
        '..jiihg.........',
        '.jiihgf.........',
        '.ihhgf..........',
    ], K(STEEL, WALNUT, BRASS, F=DARK[0]))
    c.outline()


@icon('musket_stock')
def musket_stock(c):
    """The stock alone: the barrel channel cut down its fore end and the mortise for the lock still empty."""
    G(c, [
        '................',
        '.............fh.',
        '............fhg.',
        '...........fhg..',
        '..........fhg...',
        '.........fih....',
        '........fihg....',
        '.......fihg.....',
        '......ffihg.....',
        '.....faahgg.....',
        '....jihhgg......',
        '...jiihgf.......',
        '..jiihgg........',
        '.jiihggf........',
        '.ihhggf.........',
    ], K(ramp('#2A1A12'), WALNUT))
    c.outline()


@icon('musket_barrel')
def musket_barrel(c):
    """A finished barrel: bored, filed bright, breech plug and tang screwed in, the touch hole drilled."""
    band(c, 2, 12, 12, [STEEL[4], STEEL[3], STEEL[1]])
    band(c, 2, 12, 3, [STEEL[3], STEEL[2], STEEL[1], STEEL[0]])        # the thicker breech
    c.set(1, 13, GUNIRON[2]); c.set(1, 14, GUNIRON[1]); c.set(2, 13, GUNIRON[1])   # the tang
    c.set(5, 10, DARK[0])                                               # the touch hole
    c.set(14, 1, DARK[0]); c.set(13, 1, STEEL[3])                       # the bore at the muzzle
    c.outline()


@icon('musket_barrel_blank')
def musket_barrel_blank(c):
    """An iron skelp rolled round a mandrel and welded: black, thick, the seam still showing, the ends ragged."""
    S = SCALE
    band(c, 2, 12, 11, [S[3], S[2], S[0], S[2], S[1]])
    c.dots([(5, 9), (9, 5)], WROUGHT[4]); c.dots([(7, 9), (11, 5)], RUST[2])
    c.set(2, 13, S[1]); c.set(14, 2, S[1])
    c.outline()


@icon('musket_lock')
def musket_lock(c):
    """A flintlock: the cock gripping its flint, the upright frizzen over a brass pan, the lock plate and its screws."""
    G(c, [
        '................',
        '...Fe...........',
        '..FFdd.....e....',
        '...Fcdc....dc...',
        '.....dc....dc...',
        '.....dcb...dcb..',
        '.....ddc.nmmlb..',
        '....eddc..lk....',
        '.eddddddddddddc.',
        '.dcWccccccccWcb.',
        '.dccccccccccbb..',
        '..cbbbbbbbbbb...',
        '.....cb.........',
    ], K(STEEL, DARK, BRASS, F=(52, 46, 50), W=DARK[0]))
    c.outline()


blank('musket_lock_blank', 'iron', [        # the lock plate and the cock as rough forgings, nothing filed or drilled
    '................',
    '................',
    '....bcb.........',
    '...bcgcb........',
    '....bbcb........',
    '....bcgb........',
    '...bccb.........',
    '................',
    '.bccgccgccgcb...',
    '.bcgccbccgccbcb.',
    '.bbccgccbcckbb..',
    '...bbbbbbbbb....',
])


@icon('musket_ball')
def musket_ball(c):
    """Three cast lead balls."""
    c.ball(8, 4.5, 2.9, 2.9, LEAD)
    c.ball(4.5, 10, 2.9, 2.9, LEAD)
    c.ball(11, 10.5, 2.9, 2.9, LEAD)
    c.dots([(7, 3), (3, 9), (10, 9)], WHITE[4])
    c.outline()


@icon('paper_cartridge')
def paper_cartridge(c):
    """A paper tube of powder with the ball tied in at one end and the tail twisted shut."""
    P = PAPER
    band(c, 4, 11, 8, [P[4], P[3], P[2], P[1], P[0]])
    c.dots([(12, 2), (13, 2), (13, 3)], P[3]); c.set(12, 3, P[4]); c.set(13, 4, P[1])      # the ball under the paper
    band(c, 9, 6, 1, [RED[2], RED[2], RED[1], RED[1], RED[0]])                            # the thread that ties it in
    c.set(3, 12, P[2]); c.set(2, 13, P[3]); c.set(3, 13, P[1]); c.set(1, 14, P[2]); c.set(2, 14, P[1])   # the twist
    c.outline()


# ============================================================================================================ crossbow

@icon('crossbow_stock')
def crossbow_stock(c):
    """A crossbow tiller: the bolt groove down its top, the socket for the nut, a slot through the nose for the bow."""
    A = ASH
    band(c, 1, 13, 13, [A[4], A[3], A[2], A[1]])
    for i in range(6, 12):                              # the bolt groove
        c.set(2 + i, 13 - i, A[1])
    c.dots([(6, 9), (7, 9)], DARK[0])                   # the nut socket
    c.dots([(13, 2), (14, 2)], DARK[0])                 # the slot for the bow
    c.dots([(1, 13), (2, 14), (1, 14)], A[2]); c.set(3, 14, A[0])   # the butt
    c.outline()


blank('crossbow_blank', 'iron', [           # the nut and the long trigger lever, forged but not filed to fit
    '................',
    '................',
    '....bccb........',
    '...bcgccb.......',
    '...bcaaab.......',
    '...bccacb.......',
    '....bbbb........',
    '................',
    '..cc............',
    '..bcgccgccgccb..',
    '...bbbbbbbbccb..',
    '...........bcb..',
    '...........bgb..',
    '...........bb...',
])


# ============================================================================================================= ordnance

@icon('bombard_barrel')
def bombard_barrel(c):
    """A bombard built like a cask: wrought iron staves bound with shrunk-on hoops, a narrower powder chamber behind."""
    B, H = GUNIRON, WROUGHT
    c.cyl_h(2, 4, 11, 11, B)
    c.cyl_h(12, 5, 14, 10, B)
    c.hline(3, 11, 6, B[1]); c.hline(3, 11, 9, B[0])                    # the joints between staves
    for x in (4, 7, 10):
        c.cyl_h(x, 3, x, 12, H)
    c.cyl_h(13, 4, 13, 11, H)
    c.ellipse(2, 7.5, 1.7, 4.3, H[3]); c.ellipse(2, 7.5, .9, 2.9, (16, 14, 20))    # the muzzle and its bore
    c.vline(1, 5, 10, H[4])
    c.outline()


@icon('cannon_barrel')
def cannon_barrel(c):
    """A cast bronze gun: muzzle swell, reinforce rings, a trunnion on its side, the cascabel knob behind."""
    R, L = BRONZE, ramp('#D6A64E')
    c.cyl_h(3, 6, 7, 9, R)                              # the chase
    c.cyl_h(8, 5, 12, 10, R)                            # the reinforce
    c.cyl_h(1, 5, 2, 10, L)                             # the muzzle swell
    c.cyl_h(5, 6, 5, 9, L); c.cyl_h(8, 5, 8, 10, L)     # rings
    c.cyl_h(11, 4, 12, 11, L)                           # the base ring
    c.cyl_h(13, 6, 13, 9, R)
    c.rect(14, 7, 14, 8, R[2]); c.set(14, 7, R[4])      # the cascabel
    c.vline(1, 6, 9, (30, 22, 18)); c.set(1, 6, R[1]); c.set(1, 9, R[0])    # the bore
    c.rect(9, 7, 10, 9, R[0]); c.rect(9, 7, 10, 8, R[1]); c.set(9, 7, R[4])     # the trunnion
    c.outline()


@icon('round_shot')
def round_shot(c):
    """A cast iron cannon ball, the mould seam round its middle."""
    c.ball(7.5, 8, 5.6, 5.6, GUNIRON)
    for x in range(3, 13):
        if c.get(x, 9) == GUNIRON[2]:
            c.set(x, 9, GUNIRON[1])
    c.dots([(5, 5), (6, 4)], WHITE[3]); c.set(5, 4, WHITE[4])
    c.outline()


@icon('stone_shot')
def stone_shot(c):
    """A ball pecked round out of pale stone: bigger than an iron shot, and still showing the mason's pick."""
    R = ramp('#B9B2A0')
    c.ball(7.5, 8, 6.4, 6.2, R)
    c.dots([(5, 6), (9, 4), (8, 8), (4, 10), (11, 9), (7, 12)], R[1])
    c.dots([(6, 7), (10, 5), (9, 9), (5, 11)], R[4])
    c.dots([(12, 12), (11, 13)], R[0])
    c.outline()


@icon('explosive_shell')
def explosive_shell(c):
    """A steel shell for a rifled gun: pointed nose with a brass fuze, a red filling band, a copper driving band."""
    G(c, [
        '................',
        '.......on.......',
        '......onml......',
        '......edcb......',
        '.....eddcba.....',
        '.....RRRRQQ.....',
        '....eddccbba....',
        '....eddccbba....',
        '....eddccbba....',
        '....eddccbba....',
        '....eddccbba....',
        '....jihhhggf....',
        '....eddccbba....',
        '....eddccbba....',
        '....dccccbba....',
    ], K(GUNIRON, COPPER, BRASS, R=RED[2], Q=RED[0]))
    c.outline()


@icon('powder_charge')
def powder_charge(c):
    """A measured charge of powder sewn into a cloth bag and choked with red cord."""
    G(c, [
        '................',
        '.....d.dd.d.....',
        '.....dcdcdcb....',
        '......dcdcb.....',
        '......RRRQ......',
        '.....edccbb.....',
        '....eddcccbb....',
        '...eddddcccbb...',
        '..eddddccccbbb..',
        '..edddccKccbba..',
        '..ddddcKKKbbba..',
        '..ddccccKbbbaa..',
        '..dccccbbbbbaa..',
        '...cbbbbbbaaa...',
    ], K(CLOTH, R=RED[2], Q=RED[0], K=(40, 38, 44)))
    c.outline()


@icon('gun_carriage')
def gun_carriage(c):
    """A field carriage from the side: the cheek with its trunnion notch, the trail running back, a spoked wheel."""
    import math
    W = WOOD
    c.poly([(4, 1), (9, 1), (14, 10), (14, 12), (11, 12), (4, 4)], W[2])     # cheek and trail
    c.line(4, 1, 9, 1, W[4]); c.line(9, 1, 14, 10, W[3]); c.line(10, 2, 14, 9, W[3])
    c.dots([(6, 1), (7, 1)], DARK[0]); c.dots([(6, 2), (7, 2)], DARK[1])     # the trunnion notch
    c.dots([(11, 5), (13, 9)], GUNIRON[4])                                   # strap bolts
    c.rect(13, 12, 14, 13, GUNIRON[1])                                       # the trail shoe
    for y in range(16):
        for x in range(16):
            d = math.hypot(x - 6, y - 9.5)
            if d <= 4.4:                                                     # the shadow between the spokes
                c.set(x, y, (44, 30, 24))
            elif d <= 5.6:                                                   # the iron tyre, lit on its upper left
                c.set(x, y, GUNIRON[4] if x + y < 12.5 else GUNIRON[1] if x + y > 18.5 else GUNIRON[3])
    for a, b in (((6, 6), (6, 13)), ((3, 9), (9, 9)), ((3, 10), (9, 10))):
        c.line(*a, *b, W[3])                                                 # spokes
    for a, b in (((4, 7), (8, 12)), ((8, 7), (4, 12))):
        c.line(*a, *b, W[1])
    c.rect(5, 9, 7, 10, BRASS[2]); c.set(5, 9, BRASS[4]); c.set(7, 10, BRASS[0])    # the hub
    c.outline()


# ===================================================================================================== flakes and stock

@icon('obsidian_flake')
def obsidian_flake(c):
    """A struck flake of volcanic glass: razor edges and the ripples of the fracture."""
    G(c, [
        '................',
        '................',
        '.........e......',
        '........edc.....',
        '.......edccb....',
        '......edWccb....',
        '.....eddcdcbb...',
        '....edccdccbb...',
        '...edcdccbcbba..',
        '..ddcdccbcbbaa..',
        '..ccdccbbbbaa...',
        '...bbbbbaaa.....',
    ], K(OBSID, W=GLINT))
    c.outline()


@icon('stone_edge')
def stone_edge(c):
    """A long flint flake with a ridge down its back and a patch of pale cortex left at one end."""
    G(c, [
        '................',
        '................',
        '....jjd.........',
        '...jjedc........',
        '...ideddc.......',
        '...bcdeddc......',
        '....bcdedcc.....',
        '....bccdeddc....',
        '.....bccdedc....',
        '.....abccdedc...',
        '......abccddc...',
        '.......abbccb...',
        '.........aab....',
    ], K(FLINT, SAND))
    c.outline()


@icon('seashell')
def seashell(c):
    """A scallop shell: ribs fanning from the hinge, bands of pink where it grew."""
    G(c, [
        '................',
        '................',
        '.....dedede.....',
        '...dedededede...',
        '..ededededcdcd..',
        '..edededcdcdcd..',
        '.ihihihihghghgh.',
        '.dedededcdcdcdc.',
        '..ededededcdcd..',
        '..dedededcdcdc..',
        '...hihihghghg...',
        '....ededcdcd....',
        '.....dedcdc.....',
        '....eedddccc....',
        '.....dccccb.....',
    ], K(ramp('#E6CDBE'), ramp('#DC9A90')))
    c.outline()


@icon('bronze_ingot')
def bronze_ingot(c):
    """A bar of bronze from an open mould: sloping sides, the top skin slightly sunk."""
    G(c, [
        '................',
        '................',
        '................',
        '................',
        '.....eeeeeeeed..',
        '....eddddddddcb.',
        '...eddcccccddcb.',
        '..edddddddddcbb.',
        '..cccccccccccba.',
        '.ccccccccccccba.',
        '.cbbbbbbbbbbbaa.',
        '.bbbbbbbbbbbba..',
    ], K(BRONZE))
    c.outline()


@icon('copper_wire')
def copper_wire(c):
    """A coil of drawn copper wire, turn upon turn, its free end hanging out."""
    import math
    R = COPPER
    for y in range(16):
        for x in range(16):
            dx, dy = x - 7, (y - 7.5) * 1.1
            d = math.hypot(dx, dy)
            if 2.2 < d <= 6.1:
                turn = int((d - 2.2) / 1.3)
                lit = dx + dy < -1
                c.set(x, y, (R[1] if lit else R[0]) if turn == 1 else R[4] if lit and turn == 2 and dx + dy < -5 else R[3] if lit else R[2])
    c.line(11, 12, 14, 13, R[3]); c.set(14, 12, R[4])
    c.outline()


# ============================================================================================== smaller unfinished work

@icon('brush_blank')
def brush_blank(c):
    """A ferrule for a brush: a strip of copper sheet rolled to a tapered tube, the seam not yet closed."""
    R = RAW['copper']
    c.cyl_h(3, 5, 12, 10, R)
    c.cyl_h(2, 6, 3, 9, R)
    c.hline(4, 11, 8, R[0])                                   # the open seam
    c.ellipse(12, 7.5, 1.4, 2.6, (40, 22, 18)); c.vline(13, 6, 9, R[3])     # the mouth
    c.set(5, 6, R[4])
    c.outline()


@icon('brush_bundle')
def brush_bundle(c):
    """A tuft of bristle, combed straight and bound with thread near the root."""
    G(c, [
        '................',
        '...d.dd.d.dd....',
        '...dcdcdcdcdb...',
        '...dcdcdcdcdb...',
        '...ecdcdcdcbb...',
        '....dcdcdcdb....',
        '....ecdcdcbb....',
        '....dcdcdcdb....',
        '....ecdcdcbb....',
        '....dcdcdcdb....',
        '....RRRRRRQQ....',
        '....RRRRRQQQ....',
        '....dcdcdcbb....',
        '....ccbcbcba....',
    ], K(ramp('#C9A46A'), R=RED[2], Q=RED[0]))
    c.outline()


blank('bucket_blank', 'iron', [             # a pail body riveted up from plate: no rolled rim, no ears, no bail
    '................',
    '................',
    '..bcccccccccgb..',
    '..caaaaaaaaaac..',
    '..bcaaaaaaaacb..',
    '..bcgcccccccbb..',
    '..bccgcacgccbb..',
    '...bcgcccccbb...',
    '...bccgacgcbb...',
    '...bcgcccccbb...',
    '....bcgacgbb....',
    '....bccccbbb....',
    '.....bbbbbb.....',
])
blank('flint_and_steel_blank', 'iron', [    # a fire-steel: a bar with both ends drawn out and curled back
    '................',
    '................',
    '................',
    '..bcb......bcb..',
    '.bc.cb....bc.cb.',
    '.bg..b....b..gb.',
    '.bcb........bcb.',
    '.bccgccgccgcccb.',
    '..bcgccgccgccb..',
    '...bbbbbbbbbb...',
])
blank('shears_blank', 'iron', [             # spring shears: the bow bent round, the two blades not yet ground
    '................',
    '................',
    '................',
    '.bcc............',
    '.bcgccc.........',
    '..bbccgcccccc...',
    '....bbbbbbbbgc..',
    '.............cb.',
    '.............gb.',
    '....bcccccccgb..',
    '..bcgccgccbbb...',
    '.bccccbbb.......',
    '.bbbb...........',
])


@icon('shield_blank')
def shield_blank(c):
    """Shield fittings: a forged boss with its flange punched for nails, and the grip bar that goes behind it."""
    import math
    S = SCALE
    for y in range(16):
        for x in range(16):
            d = math.hypot(x - 7.5, y - 6.5)
            if d <= 5.6:
                c.set(x, y, S[3] if x + y < 11 else S[1] if x + y > 17 else S[2])
    c.ball(7.5, 6.5, 3.3, 3.3, WROUGHT)
    c.dots([(7, 2), (8, 11), (3, 6), (12, 7)], S[0])
    c.rect(2, 13, 13, 14, S[2]); c.hline(2, 13, 13, S[3]); c.dots([(3, 14), (12, 14)], S[0]); c.set(8, 14, RUST[2])
    c.outline()


@icon('spyglass_blank')
def spyglass_blank(c):
    """Two brass draw tubes rolled and soldered, one inside the other, with no lenses fitted."""
    B = ramp('#B9933E')
    band(c, 2, 12, 7, [B[4], B[3], B[2], B[1], B[0]])
    band(c, 8, 7, 6, [B[4], B[2], B[1]])
    band(c, 7, 7, 1, [B[4], B[4], B[3], B[1], B[0]])           # the rim of the outer tube
    c.set(14, 2, (40, 30, 20)); c.set(13, 2, B[3])             # the open end
    c.dots([(2, 13), (3, 14)], B[1]); c.set(3, 13, (40, 30, 20))
    c.outline()


@icon('machine_parts_blank')
def machine_parts_blank(c):
    """Rough forgings for machinery: a wheel blank with its bore punched and no teeth cut, a shaft and a nut."""
    import math
    S = SCALE
    for y in range(16):
        for x in range(16):
            d = math.hypot(x - 5.5, y - 9.5)
            if 1.2 < d <= 4.9:
                c.set(x, y, S[4] if d > 3.9 and x + y < 12 else S[3] if x + y < 14 else S[1] if x + y > 18 else S[2])
    c.dots([(4, 7), (7, 11)], WROUGHT[4]); c.set(8, 7, RUST[2])
    c.cyl_h(4, 1, 14, 3, S); c.set(9, 2, RUST[2])                # the shaft
    c.box(11, 9, 14, 12, S); c.rect(12, 10, 13, 11, S[0])        # the nut
    c.outline()
