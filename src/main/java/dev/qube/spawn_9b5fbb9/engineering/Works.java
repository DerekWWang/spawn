package dev.qube.spawn_9b5fbb9.engineering;

import java.util.ArrayDeque;
import java.util.ArrayList;
import java.util.EnumSet;
import java.util.HashSet;
import java.util.List;
import java.util.Set;

import dev.qube.spawn_9b5fbb9.physics.Hydrostatics;
import dev.qube.spawn_9b5fbb9.physics.StructuralMaterial;
import dev.qube.spawn_9b5fbb9.physics.StructureScan;
import dev.qube.spawn_9b5fbb9.spawn_9b5fbb9;
import net.minecraft.core.registries.Registries;
import net.minecraft.resources.Identifier;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.tags.FluidTags;
import net.minecraft.tags.TagKey;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.Blocks;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.phys.AABB;

/**
 * Infrastructure is built, never made. A wall, a road, a bridge or an aqueduct is raised in the world block by block,
 * to its builder's own design; a cornerstone is set against it and given the use; and this is where it is judged, by
 * what stands there and what it does. Nothing here asks for a plan, a size or a length: there are no minimums. A
 * work only has to be the thing it claims to be (a deck that really crosses a gap, a channel the water really runs
 * in) and to obey the physics every structure obeys: it must stand (structural analysis), hold the water against it
 * (hydrostatics), and its water must really flow. How long, how wide and how tall is the builder's affair, and is
 * limited only by what those rules let stand. The survey reports the measure; it sets no bar for it.
 *
 * <p>Lengths run along the longer side of the building's box; widths are measured across it.</p>
 */
public final class Works {
    public static final TagKey<Block> PAVING = tag("works/paving");
    public static final TagKey<Block> ASPHALT = tag("works/asphalt");
    public static final TagKey<Block> WIRE = tag("works/wire");
    public static final TagKey<Block> TRACK = tag("works/track");
    public static final TagKey<Block> SERVER = tag("works/server");
    public static final TagKey<Block> FILTER_SAND = tag("works/filter_sand");

    private static final Set<StructuralMaterial> STONE = EnumSet.of(StructuralMaterial.MASONRY, StructuralMaterial.BRICK,
            StructuralMaterial.CONCRETE, StructuralMaterial.REINFORCED);
    private static final Set<StructuralMaterial> STEEL = EnumSet.of(StructuralMaterial.IRON, StructuralMaterial.STAINLESS);
    private static final Set<StructuralMaterial> LINING = EnumSet.of(StructuralMaterial.MASONRY, StructuralMaterial.BRICK,
            StructuralMaterial.CONCRETE, StructuralMaterial.REINFORCED, StructuralMaterial.IRON, StructuralMaterial.STAINLESS);
    private static final Set<StructuralMaterial> FRAME = EnumSet.of(StructuralMaterial.IRON, StructuralMaterial.STAINLESS,
            StructuralMaterial.REINFORCED);

    private Works() {
    }

    private static TagKey<Block> tag(String path) {
        return TagKey.create(Registries.BLOCK, Identifier.fromNamespaceAndPath(spawn_9b5fbb9.MODID, path));
    }

    /** The scan read along its longer side: {@code a} runs along, {@code w} across, {@code y} up. */
    private static final class Lay {
        final StructureScan s;
        final boolean alongX;
        final int la;
        final int lw;
        final int ly;

        Lay(StructureScan s) {
            this.s = s;
            this.alongX = s.sx >= s.sz;
            this.la = alongX ? s.sx : s.sz;
            this.lw = alongX ? s.sz : s.sx;
            this.ly = s.sy;
        }

        boolean in(int a, int w, int y) {
            return a >= 0 && w >= 0 && y >= 0 && a < la && w < lw && y < ly;
        }

        int i(int a, int w, int y) {
            return alongX ? s.index(a, y, w) : s.index(w, y, a);
        }

        byte kind(int a, int w, int y) {
            return in(a, w, y) ? s.kind[i(a, w, y)] : StructureScan.OPEN;
        }

        boolean member(int a, int w, int y) {
            return kind(a, w, y) == StructureScan.MEMBER;
        }

        boolean member(int a, int w, int y, Set<StructuralMaterial> of) {
            return member(a, w, y) && of.contains(s.material(i(a, w, y)));
        }

        boolean open(int a, int w, int y) {
            return kind(a, w, y) == StructureScan.OPEN;
        }

        boolean water(int a, int w, int y) {
            return kind(a, w, y) == StructureScan.WATER;
        }

        boolean passable(int a, int w, int y) {
            byte k = kind(a, w, y);
            return k == StructureScan.OPEN || k == StructureScan.WATER;
        }

        boolean ground(int a, int w, int y) {
            return kind(a, w, y) == StructureScan.GROUND;
        }

        BlockState state(int a, int w, int y) {
            return s.level.getBlockState(s.pos(i(a, w, y)));
        }
    }

    private static int run(boolean[] ok) {
        int best = 0;
        int now = 0;
        for (boolean b : ok) {
            now = b ? now + 1 : 0;
            best = Math.max(best, now);
        }
        return best;
    }

    /** Judges a building whose use is a work. Fills in capacity (its measure), problems and functional. */
    static void judge(Assessment a, Building b) {
        Lay l = new Lay(a.scan);
        boolean ok;
        switch (b.use) {
            case FORTIFIED_WALL -> ok = wall(a, l);
            case PAVED_ROAD -> ok = road(a, l, PAVING, "dressed stone or brick paving");
            case ASPHALT_ROAD -> ok = road(a, l, ASPHALT, "asphalt");
            case STONE_BRIDGE -> ok = bridge(a, l, STONE, false, "stone, brick or concrete");
            case STEEL_BRIDGE -> ok = bridge(a, l, STEEL, false, "iron or steel");
            case SUSPENSION_BRIDGE -> ok = bridge(a, l, STEEL, true, "iron or steel");
            case AQUEDUCT -> ok = aqueduct(a, l);
            case CANAL -> ok = canal(a, l);
            case RECLAIMED_FARMLAND -> ok = reclaimed(a, l);
            case SEWER_SYSTEM -> ok = sewer(a, l);
            case TUNNEL -> ok = tunnel(a, l);
            case DEEP_WATER_PORT -> ok = port(a);
            case RAILWAY -> ok = line(a, l, TRACK, "rail track", "laid in one line", 0);
            case TELEGRAPH_LINE -> ok = line(a, l, WIRE, "wire", "strung clear of the ground", 1);
            case SUBMARINE_TELEGRAPH_CABLE -> ok = line(a, l, WIRE, "cable", "laid under water", 2);
            case TELEPHONE_NETWORK -> ok = exchange(a, l);
            case HIGH_RISE_BUILDING -> ok = highRise(a, l);
            case CLEAN_WATER_SUPPLY -> ok = waterworks(a, l);
            case DATA_CENTER -> ok = dataCenter(a, l);
            default -> ok = a.scan.members > 0;
        }
        a.functional = ok && a.sound;
    }

    /** There are no minimums: a work needs only to have some of what makes it that work. */
    private static boolean some(Assessment a, int have, String lacking) {
        if (have > 0) {
            return true;
        }
        a.problems.add(lacking);
        return false;
    }

    // ------------------------------------------------------------------ walls, roads and bridges

    private static boolean wall(Assessment a, Lay l) {
        boolean[] ok = new boolean[l.la];
        for (int x = 1; x < l.la - 1; x++) {
            int stack = 0;
            for (int y = 1; y < l.ly - 1 && !ok[x]; y++) {
                int thick = 0;
                for (int w = 1; w < l.lw - 1; w++) {
                    if (l.member(x, w, y, STONE)) {
                        thick++;
                    }
                }
                // A wall is what cannot be stepped over: two metres of masonry, one on the other. Its thickness is its
                // builder's choice, and what shot it then withstands is the siege rules' affair.
                stack = thick >= 1 ? stack + 1 : 0;
                ok[x] = stack >= 2;
            }
        }
        a.capacity = run(ok);
        return some(a, a.capacity, "No wall stands here: stone, brick or concrete laid at least two high, so that it cannot be stepped over");
    }

    private static boolean road(Assessment a, Lay l, TagKey<Block> surface, String of) {
        boolean[] ok = new boolean[l.la];
        for (int x = 1; x < l.la - 1; x++) {
            int lanes = 0;
            for (int w = 1; w < l.lw - 1; w++) {
                for (int y = 1; y < l.ly - 1; y++) {
                    if (l.kind(x, w, y) != StructureScan.OPEN && l.open(x, w, y + 1) && l.open(x, w, y + 2) && l.state(x, w, y).is(surface)) {
                        lanes++;
                        break;
                    }
                }
            }
            ok[x] = lanes >= 1;
        }
        a.capacity = run(ok);
        return some(a, a.capacity, "No way is laid here: a surface of " + of + " with room to walk over it (2 m clear overhead)");
    }

    private static boolean bridge(Assessment a, Lay l, Set<StructuralMaterial> of, boolean hung, String what) {
        boolean[] ok = new boolean[l.la];
        int[] level = new int[l.la];
        for (int x = 1; x < l.la - 1; x++) {
            int best = 0;
            for (int y = 2; y < l.ly - 1; y++) {
                int deck = 0;
                for (int w = 1; w < l.lw - 1; w++) {
                    if (!l.member(x, w, y, of) || !l.open(x, w, y + 1) || !l.open(x, w, y + 2)) {
                        continue;
                    }
                    boolean clear = l.passable(x, w, y - 1);
                    if (clear && hung) {
                        for (int below = y - 2; below >= 1 && clear; below--) {
                            clear = l.passable(x, w, below);
                        }
                    }
                    if (clear) {
                        deck++;
                    }
                }
                if (deck > best) {
                    best = deck;
                    level[x] = y;
                }
            }
            ok[x] = best >= 1;
        }
        a.capacity = run(ok);
        boolean good = some(a, a.capacity, "Nothing is bridged here: a deck of " + what + " must be carried across a gap, with air or water under it"
                + (hung ? " and no pier" : "") + ", and room to walk over it");
        if (hung && good) {
            int deckY = 0;
            for (int x = 1; x < l.la - 1; x++) {
                if (ok[x]) {
                    deckY = level[x];
                    break;
                }
            }
            int first = -1;
            int last = -1;
            for (int x = 1; x < l.la - 1; x++) {
                boolean tower = false;
                for (int w = 1; w < l.lw - 1 && !tower; w++) {
                    tower = true;
                    for (int y = deckY + 1; y <= deckY + 2 && tower; y++) {
                        tower = l.member(x, w, y);
                    }
                }
                if (tower) {
                    first = first < 0 ? x : first;
                    last = x;
                }
            }
            if (first < 0 || last - first < a.capacity) {
                a.problems.add("A suspension bridge hangs from two towers, one at each end of the span, rising above the deck");
                good = false;
            }
        }
        if (good && !a.sound) {
            a.problems.add("The span would not stand: see the overstressed blocks above");
        }
        return good;
    }

    // ------------------------------------------------------------------ water

    private static boolean walled(Lay l, int x, int w, int y, Set<StructuralMaterial> of) {
        return l.member(x, w - 1, y, of) && l.member(x, w + 1, y, of) || l.member(x - 1, w, y, of) && l.member(x + 1, w, y, of);
    }

    private static boolean aqueduct(Assessment a, Lay l) {
        int channel = 0;
        int raised = 0;
        int running = 0;
        for (int x = 1; x < l.la - 1; x++) {
            for (int w = 1; w < l.lw - 1; w++) {
                for (int y = 2; y < l.ly - 1; y++) {
                    if (!l.water(x, w, y) || !l.member(x, w, y - 1, LINING) || !walled(l, x, w, y, LINING)) {
                        continue;
                    }
                    channel++;
                    if (y >= 3 && l.passable(x, w, y - 2)) {
                        raised++;
                    }
                    if (!l.state(x, w, y).getFluidState().isSource()) {
                        running++;
                    }
                }
            }
        }
        a.capacity = channel;
        boolean good = some(a, channel, "No channel holds water here: a built floor with a wall on each side, and water in it");
        good &= some(a, raised, "The channel is nowhere carried clear of the ground: an aqueduct takes water over a valley on arches or piers (a channel on a bank is a leat)");
        good &= some(a, running, "The water stands still: the channel must fall along its length so that water poured in at the head runs down it");
        return good;
    }

    private static boolean canal(Assessment a, Lay l) {
        boolean[] ok = new boolean[l.la];
        for (int x = 1; x < l.la - 1; x++) {
            for (int y = 2; y < l.ly - 1 && !ok[x]; y++) {
                int first = -1;
                int last = -1;
                int wide = 0;
                boolean deep = false;
                for (int w = 1; w < l.lw - 1; w++) {
                    if (l.water(x, w, y) && l.open(x, w, y + 1)) {
                        first = first < 0 ? w : first;
                        last = w;
                        wide++;
                        deep |= l.water(x, w, y - 1);
                    }
                }
                ok[x] = wide >= 1 && last - first + 1 == wide && l.member(x, first - 1, y) && l.member(x, last + 1, y);
            }
        }
        a.capacity = run(ok);
        return some(a, a.capacity, "No cut is made here: still water lying between a built bank on each side");
    }

    private static boolean reclaimed(Assessment a, Lay l) {
        int surface = Integer.MIN_VALUE;
        for (int i = 0; i < a.scan.kind.length; i++) {
            if (a.scan.kind[i] == StructureScan.WATER) {
                surface = Math.max(surface, a.scan.y(i));
            }
        }
        int tilled = 0;
        for (int x = 1; x < l.la - 1; x++) {
            for (int w = 1; w < l.lw - 1; w++) {
                for (int y = 1; y < l.ly - 1 && y < surface; y++) {
                    if (!l.passable(x, w, y) && l.open(x, w, y + 1) && l.state(x, w, y).is(Blocks.FARMLAND)) {
                        tilled++;
                    }
                }
            }
        }
        a.capacity = tilled;
        boolean good = true;
        if (a.water.sections().isEmpty()) {
            a.problems.add("No dyke holds water back here: reclaimed land lies below the water its dyke keeps out");
            good = false;
        } else if (!a.water.holds()) {
            a.problems.add("The dyke would give way (" + Math.round(a.water.worst() * 100) + "%): thicken it");
            good = false;
        }
        return some(a, tilled, "No tilled land lies below the level of the water held back") && good;
    }

    private static boolean sewer(Assessment a, Lay l) {
        int conduit = 0;
        int wet = 0;
        for (int x = 1; x < l.la - 1; x++) {
            for (int w = 1; w < l.lw - 1; w++) {
                for (int y = 2; y < l.ly - 2; y++) {
                    if (l.passable(x, w, y) && l.member(x, w, y - 1, LINING) && l.member(x, w, y + 1, LINING) && walled(l, x, w, y, LINING)) {
                        conduit++;
                        if (l.water(x, w, y)) {
                            wet++;
                        }
                    }
                }
            }
        }
        a.capacity = conduit;
        return some(a, conduit, "No covered conduit is built here: a floor, both walls and a crown of brick, stone or concrete")
                & some(a, wet, "The conduit is dry: a sewer carries water");
    }

    private static boolean tunnel(Assessment a, Lay l) {
        boolean[] ok = new boolean[l.la];
        for (int x = 1; x < l.la - 1; x++) {
            int bore = 0;
            for (int w = 1; w < l.lw - 1; w++) {
                for (int y = 1; y < l.ly - 3; y++) {
                    if (!l.open(x, w, y) || !l.open(x, w, y + 1) || l.passable(x, w, y - 1) || !l.member(x, w, y + 2)) {
                        continue;
                    }
                    boolean under = false;
                    for (int up = y + 3; up < l.ly && !under; up++) {
                        under = l.ground(x, w, up);
                    }
                    if (under) {
                        bore++;
                        break;
                    }
                }
            }
            ok[x] = bore >= 1;
        }
        a.capacity = run(ok);
        return some(a, a.capacity, "No tunnel is driven here: a bore a person can walk (2 m high), under the ground, with a built lining overhead (the box must take in the ground above)");
    }

    private static boolean port(Assessment a) {
        int quay = 0;
        for (Hydrostatics.Section s : a.water.sections()) {
            if (s.holds()) {
                quay++;
            }
        }
        a.capacity = quay;
        return some(a, quay, a.water.sections().isEmpty() ? "No water stands against a quay wall here" : "The quay wall would not hold the water against it: thicken it");
    }

    private static boolean waterworks(Assessment a, Lay l) {
        int beds = 0;
        int tank = 0;
        for (int x = 1; x < l.la - 1; x++) {
            for (int w = 1; w < l.lw - 1; w++) {
                for (int y = 1; y < l.ly - 1; y++) {
                    if (!l.water(x, w, y)) {
                        continue;
                    }
                    if (!a.outside[l.i(x, w, y)]) {
                        tank++;
                    } else if (l.open(x, w, y + 1) && !l.passable(x, w, y - 1) && l.state(x, w, y - 1).is(FILTER_SAND)) {
                        beds++;
                    }
                }
            }
        }
        a.capacity = beds;
        return some(a, beds, "No filter bed: open water standing over sand or gravel")
                & some(a, tank, "No covered tank: filtered water closed in on every side and overhead");
    }

    // ------------------------------------------------------------------ lines

    /** Every in-box cell holding a block of the tag. */
    private static List<int[]> cells(Lay l, TagKey<Block> tag) {
        List<int[]> out = new ArrayList<>();
        for (int x = 1; x < l.la - 1; x++) {
            for (int w = 1; w < l.lw - 1; w++) {
                for (int y = 1; y < l.ly - 1; y++) {
                    BlockState state = l.state(x, w, y);
                    if (!state.isAir() && state.is(tag)) {
                        out.add(new int[]{x, w, y});
                    }
                }
            }
        }
        return out;
    }

    private static long key(int x, int w, int y) {
        return ((long) x << 40) | ((long) w << 20) | y;
    }

    /** The largest set of cells that run on from one another: side by side, or one step up or down. */
    private static List<int[]> longest(List<int[]> cells) {
        Set<Long> all = new HashSet<>();
        for (int[] c : cells) {
            all.add(key(c[0], c[1], c[2]));
        }
        Set<Long> seen = new HashSet<>();
        List<int[]> best = List.of();
        for (int[] start : cells) {
            if (!seen.add(key(start[0], start[1], start[2]))) {
                continue;
            }
            List<int[]> group = new ArrayList<>();
            ArrayDeque<int[]> queue = new ArrayDeque<>();
            queue.add(start);
            while (!queue.isEmpty()) {
                int[] c = queue.poll();
                group.add(c);
                for (int dy = -1; dy <= 1; dy++) {
                    for (int[] d : new int[][]{{1, 0}, {-1, 0}, {0, 1}, {0, -1}, {0, 0}}) {
                        long k = key(c[0] + d[0], c[1] + d[1], c[2] + dy);
                        if (all.contains(k) && seen.add(k)) {
                            queue.add(new int[]{c[0] + d[0], c[1] + d[1], c[2] + dy});
                        }
                    }
                }
            }
            if (group.size() > best.size()) {
                best = group;
            }
        }
        return best;
    }

    /** @param how 0 = simply laid, 1 = strung with air under it, 2 = lying under water */
    private static boolean line(Assessment a, Lay l, TagKey<Block> tag, String what, String manner, int how) {
        List<int[]> run = longest(cells(l, tag));
        int good = 0;
        for (int[] c : run) {
            if (how == 0 || how == 1 && l.open(c[0], c[1], c[2] - 1)
                    || how == 2 && (l.water(c[0], c[1], c[2] + 1) || l.state(c[0], c[1], c[2]).getFluidState().is(FluidTags.WATER))) {
                good++;
            }
        }
        if (how == 1) {
            // A line hangs from post to post: where it rests on a post it is not in the air, and need not be.
            a.capacity = run.size();
            return some(a, run.size() > 1 ? 1 : 0, "No " + what + " runs here from one place to another")
                    & some(a, good, "The " + what + " is nowhere " + manner + ": it lies on the ground");
        }
        a.capacity = good;
        return some(a, good > 1 ? 1 : 0, "No " + what + " is " + manner + " here from one place to another");
    }

    private static boolean exchange(Assessment a, Lay l) {
        List<int[]> run = longest(cells(l, WIRE));
        boolean enters = false;
        for (int[] c : run) {
            for (int[] d : new int[][]{{1, 0, 0}, {-1, 0, 0}, {0, 1, 0}, {0, -1, 0}, {0, 0, 1}, {0, 0, -1}, {0, 0, 0}}) {
                int x = c[0] + d[0];
                int w = c[1] + d[1];
                int y = c[2] + d[2];
                if (l.in(x, w, y) && l.passable(x, w, y) && !a.outside[l.i(x, w, y)]) {
                    enters = true;
                }
            }
        }
        a.capacity = run.size();
        boolean good = some(a, run.size() > 1 ? 1 : 0, "No wire runs here from one place to another");
        good &= some(a, a.interiorVolume, "There is no enclosed exchange room for the wire to run into");
        if (good && !enters) {
            a.problems.add("The wire does not run into the exchange room");
        }
        return good && enters;
    }

    // ------------------------------------------------------------------ buildings

    private static boolean highRise(Assessment a, Lay l) {
        int storeys = 0;
        for (int y = 1; y < l.ly - 1; y++) {
            int floor = 0;
            for (int x = 1; x < l.la - 1; x++) {
                for (int w = 1; w < l.lw - 1; w++) {
                    if (l.passable(x, w, y) && !a.outside[l.i(x, w, y)] && !l.passable(x, w, y - 1)) {
                        floor++;
                    }
                }
            }
            if (floor >= 1) {
                storeys++;
            }
        }
        int frame = 0;
        for (var e : a.materials.entrySet()) {
            if (FRAME.contains(e.getKey())) {
                frame += e.getValue();
            }
        }
        a.capacity = storeys;
        return some(a, storeys > 1 ? 1 : 0, "This is not a building of storeys: one enclosed floor must stand over another")
                & some(a, frame, "It has no frame: a framed building is carried on iron, steel or reinforced concrete");
    }

    private static boolean dataCenter(Assessment a, Lay l) {
        int servers = 0;
        for (int[] c : cells(l, SERVER)) {
            boolean inside = false;
            for (int[] d : new int[][]{{1, 0, 0}, {-1, 0, 0}, {0, 1, 0}, {0, -1, 0}, {0, 0, 1}, {0, 0, -1}}) {
                int x = c[0] + d[0];
                int w = c[1] + d[1];
                int y = c[2] + d[2];
                inside |= l.in(x, w, y) && l.passable(x, w, y) && !a.outside[l.i(x, w, y)];
            }
            if (inside) {
                servers++;
            }
        }
        a.capacity = servers;
        return some(a, a.interiorVolume, "There is no enclosed hall") & some(a, servers, "No server stands in the hall");
    }

    // ------------------------------------------------------------------ what other work needs

    /** True if a working example of this work stands within {@code radius} blocks of {@code area}, whoever built it. */
    public static boolean near(ServerLevel level, String work, AABB area, double radius) {
        BuildingUse use = BuildingUse.byId(work);
        if (use == null || !use.work) {
            return false;
        }
        for (Building b : Engineering.in(level)) {
            if (b.use == use && b.bounds().inflate(radius).intersects(area) && Engineering.current(level, b).functional) {
                return true;
            }
        }
        return false;
    }
}
