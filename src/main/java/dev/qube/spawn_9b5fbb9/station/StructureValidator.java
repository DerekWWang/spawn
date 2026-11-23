package dev.qube.spawn_9b5fbb9.station;

import org.jspecify.annotations.Nullable;

import dev.qube.spawn_9b5fbb9.knowledge.Environment;
import dev.qube.spawn_9b5fbb9.spawn_9b5fbb9;
import dev.qube.spawn_9b5fbb9.techtree.TechTree;
import net.minecraft.core.BlockPos;
import net.minecraft.core.Direction;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.core.registries.Registries;
import net.minecraft.resources.Identifier;
import net.minecraft.tags.BlockTags;
import net.minecraft.tags.FluidTags;
import net.minecraft.tags.TagKey;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.material.FluidState;
import net.minecraft.world.phys.AABB;

/**
 * Checks whether the blocks around a station controller form the station's structure.
 *
 * <p>Box stations extend behind the controller, which sits in the middle of the bottom row of the
 * front face; centred stations are built around it. Shell blocks must be the station's casing, the
 * inside must be empty for furnaces, and the open top of a furnace must be empty too. A station
 * may list several tiers (sizes): the largest one that is complete wins, and larger tiers run
 * more batches at once.</p>
 */
public final class StructureValidator {
    public static final TagKey<Block> SHAFT_PASSABLE = TagKey.create(Registries.BLOCK, id("shaft_passable"));

    private StructureValidator() {
    }

    private static Identifier id(String path) {
        return Identifier.fromNamespaceAndPath(spawn_9b5fbb9.MODID, path);
    }

    /** Result of a check. bounds always covers the blocks that were (or would be) part of the structure. */
    public record Formation(boolean formed, int tier, int batch, AABB bounds, @Nullable AABB interior, String problem,
                            BlockPos topCenter, it.unimi.dsi.fastutil.longs.@Nullable LongSet room) {
        public Formation(boolean formed, int tier, int batch, AABB bounds, @Nullable AABB interior, String problem, BlockPos topCenter) {
            this(formed, tier, batch, bounds, interior, problem, topCenter, null);
        }

        public static Formation unchecked(BlockPos pos) {
            return new Formation(false, -1, 0, new AABB(pos), null, "Not checked yet", pos);
        }

        /**
         * True if the thing stands inside this room. A room of the builder's own design need not be a box, so being
         * within its outline is not enough: some of the room's air must touch the thing.
         */
        public boolean holds(AABB thing) {
            if (interior == null) {
                return false;
            }
            double e = 1e-6;
            AABB outer = room == null ? interior : interior.inflate(1);
            if (thing.minX < outer.minX - e || thing.minY < outer.minY - e || thing.minZ < outer.minZ - e || thing.maxX > outer.maxX + e
                    || thing.maxY > outer.maxY + e || thing.maxZ > outer.maxZ + e) {
                return false;
            }
            if (room == null) {
                return true;
            }
            for (int x = (int) Math.floor(thing.minX) - 1; x <= (int) Math.ceil(thing.maxX); x++) {
                for (int y = (int) Math.floor(thing.minY) - 1; y <= (int) Math.ceil(thing.maxY); y++) {
                    for (int z = (int) Math.floor(thing.minZ) - 1; z <= (int) Math.ceil(thing.maxZ); z++) {
                        if (room.contains(BlockPos.asLong(x, y, z))) {
                            return true;
                        }
                    }
                }
            }
            return false;
        }
    }

    public static TagKey<Block> casingTag(String casing) {
        return TagKey.create(Registries.BLOCK, id("casing/" + casing));
    }

    public static Formation validate(Level level, BlockPos origin, Direction facing, TechTree.StationDef def) {
        return switch (def.shape()) {
            case "single" -> new Formation(true, 0, 1, new AABB(origin), null, "", origin);
            case "area" -> area(level, origin, def);
            case "shaft" -> shaft(level, origin, def);
            case "barrier" -> barrier(level, origin);
            case "room" -> room(level, origin, def);
            case "furnace" -> furnace(level, origin, def);
            case "plant" -> plant(level, origin, def);
            case "yard" -> yard(level, origin, def);
            default -> boxes(level, origin, facing, def);
        };
    }

    // ------------------------------------------------------------------ furnaces and plant: built to the builder's own design

    /** The widest hollow a furnace's section may be, in cells, before the survey takes it for open air. */
    private static final int HOLLOW_CELLS = 81;

    /** One level of a furnace's hollow: its cells if lining closes it all round, or what is wrong with it. */
    private record Section(java.util.Set<BlockPos> cells, boolean open, @Nullable BlockPos bad) {
        boolean closed() {
            return !open && bad == null;
        }
    }

    private static Section section(Level level, java.util.Collection<BlockPos> from, TagKey<Block> casing, BlockPos origin) {
        return section(level, from, casing, origin, null);
    }

    /**
     * @param below the course under this one, if there is one: a hollow may widen by a block all round as it rises, and
     *              air that runs further than that is not hollow at all but the open air over the furnace's mouth
     */
    private static Section section(Level level, java.util.Collection<BlockPos> from, TagKey<Block> casing, BlockPos origin,
                                   java.util.@Nullable Set<BlockPos> below) {
        int x0 = Integer.MIN_VALUE, x1 = Integer.MAX_VALUE, z0 = Integer.MIN_VALUE, z1 = Integer.MAX_VALUE;
        if (below != null) {
            x0 = Integer.MAX_VALUE;
            x1 = Integer.MIN_VALUE;
            z0 = Integer.MAX_VALUE;
            z1 = Integer.MIN_VALUE;
            for (BlockPos b : below) {
                x0 = Math.min(x0, b.getX() - 1);
                x1 = Math.max(x1, b.getX() + 1);
                z0 = Math.min(z0, b.getZ() - 1);
                z1 = Math.max(z1, b.getZ() + 1);
            }
        }
        java.util.Set<BlockPos> cells = new java.util.HashSet<>(from);
        java.util.ArrayDeque<BlockPos> queue = new java.util.ArrayDeque<>(from);
        while (!queue.isEmpty()) {
            BlockPos p = queue.poll();
            for (Direction d : Direction.Plane.HORIZONTAL) {
                BlockPos next = p.relative(d);
                if (cells.contains(next) || next.equals(origin)) {
                    continue;
                }
                if (!level.isLoaded(next)) {
                    return new Section(cells, true, null);
                }
                BlockState state = level.getBlockState(next);
                if (roomAir(level, next, state)) {
                    cells.add(next);
                    queue.add(next);
                    if (cells.size() > HOLLOW_CELLS || next.getX() < x0 || next.getX() > x1 || next.getZ() < z0 || next.getZ() > z1) {
                        return new Section(cells, true, null);
                    }
                } else if (!state.is(casing)) {
                    return new Section(cells, false, next);
                }
            }
        }
        return new Section(cells, false, null);
    }

    /** Hollow a tier's old box held, and the courses of lining that closed it: what a furnace of that size must offer. */
    public static int furnaceCourses(TechTree.StationDef def, TechTree.Tier t) {
        return Math.max(1, def.openTop() ? t.h() - 1 : t.h() - 2);
    }

    public static int furnaceVolume(TechTree.StationDef def, TechTree.Tier t) {
        return Math.max(1, (t.w() - 2) * (t.d() - 2)) * furnaceCourses(def, t);
    }

    /**
     * A furnace has no plan. Its firebox is set in the wall, at the foot, of a hollow the builder has lined: any
     * section, and it may widen or narrow as it rises. It is measured course by course, as a furnace is built: every
     * level of the hollow must be closed all round by lining, it must stand on a hearth of lining, and it must end as
     * its kind ends, open to the sky to be charged from above or closed over with a flue. What it holds, and how many
     * courses it stands, say how much it works at once.
     */
    private static Formation furnace(Level level, BlockPos origin, TechTree.StationDef def) {
        AABB none = new AABB(origin).inflate(3);
        Formation worst = null;
        int most = -1;
        java.util.Set<BlockPos> tried = new java.util.HashSet<>();
        for (BlockPos p : BlockPos.betweenClosed(origin.offset(-1, 0, -1), origin.offset(1, 1, 1))) {
            if (!level.isLoaded(p) || tried.contains(p) || !roomAir(level, p, level.getBlockState(p))) {
                continue;
            }
            int[] weight = new int[1];
            Formation f = furnaceFrom(level, origin, def, p.immutable(), tried, weight);
            if (f.formed()) {
                return f;
            }
            if (weight[0] > most) {
                most = weight[0];
                worst = f;
            }
        }
        return worst != null ? worst
                : new Formation(false, -1, 0, none, null, "the firebox must be set in the wall of the furnace's hollow, at its foot: there is no open space beside it", origin);
    }

    private static Formation furnaceFrom(Level level, BlockPos origin, TechTree.StationDef def, BlockPos seed, java.util.Set<BlockPos> tried, int[] weight) {
        TagKey<Block> casing = casingTag(def.casing());
        String lining = casingName(def.casing());
        AABB none = new AABB(origin).inflate(3);
        Section first = section(level, java.util.List.of(seed), casing, origin);
        tried.addAll(first.cells());
        if (first.open()) {
            return new Formation(false, -1, 0, none, null, "the hollow beside the firebox is not closed in: " + lining + " must stand all round it", origin);
        }
        if (first.bad() != null) {
            BlockPos b = first.bad();
            weight[0] = 1;
            return new Formation(false, -1, 0, none, null, "the lining must be " + lining + ", but there is " + level.getBlockState(b).getBlock().getName().getString()
                    + " at " + b.getX() + " " + b.getY() + " " + b.getZ(), origin);
        }
        java.util.List<Section> courses = new java.util.ArrayList<>();
        courses.add(first);
        // Down to the hearth.
        Section low = first;
        while (true) {
            java.util.List<BlockPos> under = new java.util.ArrayList<>();
            BlockPos bad = null;
            for (BlockPos c : low.cells()) {
                BlockPos b = c.below();
                BlockState state = level.getBlockState(b);
                if (roomAir(level, b, state)) {
                    under.add(b);
                } else if (!state.is(casing) && !b.equals(origin)) {
                    bad = b;
                }
            }
            if (under.isEmpty()) {
                if (bad != null) {
                    weight[0] = courses.size() + 1;
                    return new Formation(false, -1, 0, none, null, "the hearth must be " + lining + ", but there is "
                            + level.getBlockState(bad).getBlock().getName().getString() + " at " + bad.getX() + " " + bad.getY() + " " + bad.getZ(), origin);
                }
                break;
            }
            Section s = section(level, under, casing, origin);
            if (!s.closed() || courses.size() > 64) {
                BlockPos at = s.bad() != null ? s.bad() : under.get(0);
                weight[0] = courses.size() + 1;
                return new Formation(false, -1, 0, none, null, "the hollow is not closed in below the firebox, at " + at.getX() + " " + at.getY() + " " + at.getZ(), origin);
            }
            courses.add(0, s);
            low = s;
        }
        // Up to the mouth or the crown.
        Section high = first;
        boolean open = false;
        BlockPos crownFault = null;
        java.util.List<BlockPos> mouth = new java.util.ArrayList<>();
        while (courses.size() <= 64) {
            java.util.List<BlockPos> over = new java.util.ArrayList<>();
            for (BlockPos c : high.cells()) {
                BlockPos a = c.above();
                BlockState state = level.getBlockState(a);
                if (roomAir(level, a, state)) {
                    over.add(a);
                } else if (!state.is(casing) && !a.equals(origin)) {
                    crownFault = a;
                }
            }
            if (over.isEmpty()) {
                break;
            }
            Section s = section(level, over, casing, origin, high.cells());
            if (s.bad() != null) {
                BlockPos b = s.bad();
                weight[0] = courses.size() + 1;
                return new Formation(false, -1, 0, none, null, "the lining must be " + lining + ", but there is " + level.getBlockState(b).getBlock().getName().getString()
                        + " at " + b.getX() + " " + b.getY() + " " + b.getZ() + " (" + courses.size() + " courses stand below it)", origin);
            }
            if (s.open()) {
                open = true;
                mouth = over;
                break;
            }
            courses.add(s);
            high = s;
        }
        int minX = origin.getX(), minY = origin.getY(), minZ = origin.getZ(), maxX = minX, maxY = minY, maxZ = minZ;
        int volume = 0;
        for (Section s : courses) {
            volume += s.cells().size();
            for (BlockPos c : s.cells()) {
                minX = Math.min(minX, c.getX());
                minY = Math.min(minY, c.getY());
                minZ = Math.min(minZ, c.getZ());
                maxX = Math.max(maxX, c.getX());
                maxY = Math.max(maxY, c.getY());
                maxZ = Math.max(maxZ, c.getZ());
            }
        }
        AABB bounds = new AABB(minX - 1, minY - 1, minZ - 1, maxX + 2, maxY + 2, maxZ + 2);
        BlockPos topCenter = new BlockPos((minX + maxX) / 2, maxY + (open ? 0 : 1), (minZ + maxZ) / 2);
        weight[0] = 1000 + volume;
        if (def.openTop()) {
            if (!open) {
                return new Formation(false, -1, 0, bounds, null, "the furnace is closed over: this kind is charged from an open top", topCenter);
            }
            for (BlockPos m : mouth) {
                if (m.getY() < level.getHeight(net.minecraft.world.level.levelgen.Heightmap.Types.WORLD_SURFACE, m.getX(), m.getZ())) {
                    return new Formation(false, -1, 0, bounds, null, "the furnace's mouth must be open to the sky: something stands over it at " + m.getX() + " "
                            + m.getY() + " " + m.getZ(), topCenter);
                }
            }
        } else {
            if (open) {
                BlockPos m = mouth.get(0);
                return new Formation(false, -1, 0, bounds, null, "the chamber is open at the top (at " + m.getX() + " " + m.getY() + " " + m.getZ()
                        + "): this kind is closed over with " + lining, topCenter);
            }
            if (crownFault != null) {
                return new Formation(false, -1, 0, bounds, null, "the crown must be " + lining + ", but there is "
                        + level.getBlockState(crownFault).getBlock().getName().getString() + " at " + crownFault.getX() + " " + crownFault.getY() + " " + crownFault.getZ(), topCenter);
            }
            if (def.chimney()) {
                boolean flue = false;
                for (BlockPos c : high.cells()) {
                    flue |= c.getY() + 2 >= level.getHeight(net.minecraft.world.level.levelgen.Heightmap.Types.WORLD_SURFACE, c.getX(), c.getZ());
                }
                if (!flue) {
                    return new Formation(false, -1, 0, bounds, null, "the furnace needs a flue: open sky above its crown somewhere", topCenter);
                }
            }
        }
        int best = -1;
        for (int t = 0; t < def.tiers().size(); t++) {
            TechTree.Tier tier = def.tiers().get(t);
            if (volume >= furnaceVolume(def, tier) && courses.size() >= furnaceCourses(def, tier)) {
                best = t;
            }
        }
        if (best < 0) {
            TechTree.Tier tier = def.tiers().get(0);
            return new Formation(false, -1, 0, bounds, null, "the hollow holds " + volume + " cubic metres in " + courses.size() + (courses.size() == 1 ? " course" : " courses")
                    + " of lining; this furnace needs " + furnaceVolume(def, tier) + " in at least " + furnaceCourses(def, tier), topCenter);
        }
        for (String cond : def.conditions()) {
            if ("water_nearby".equals(cond) && !Environment.waterSourceWithin(level, bounds.inflate(2))) {
                return new Formation(false, best, 0, bounds, null, "needs a water source within 2 blocks", topCenter);
            }
        }
        return new Formation(true, best, def.tiers().get(best).batch(), bounds, null, "", topCenter);
    }

    /** Blocks of plant a tier's old box was made of, and how high it stood. */
    public static int plantBlocks(TechTree.Tier t) {
        return t.w() * t.h() * t.d() - Math.max(0, t.w() - 2) * Math.max(0, t.h() - 2) * Math.max(0, t.d() - 2);
    }

    /**
     * Process plant has no plan either: vessels, columns and pipework joined to the control stand in whatever
     * arrangement the builder gives them. It is judged by how much plant there is and how high it rises (a still's
     * column separates by its height), not by its outline.
     */
    private static Formation plant(Level level, BlockPos origin, TechTree.StationDef def) {
        TagKey<Block> casing = casingTag(def.casing());
        java.util.Set<BlockPos> seen = new java.util.HashSet<>();
        java.util.ArrayDeque<BlockPos> queue = new java.util.ArrayDeque<>();
        seen.add(origin);
        queue.add(origin);
        int count = 0;
        int minX = origin.getX(), minY = origin.getY(), minZ = origin.getZ(), maxX = minX, maxY = minY, maxZ = minZ;
        while (!queue.isEmpty() && count < 8000) {
            BlockPos p = queue.poll();
            for (Direction d : Direction.values()) {
                BlockPos next = p.relative(d);
                if (Math.abs(next.getX() - origin.getX()) > 32 || Math.abs(next.getY() - origin.getY()) > 48 || Math.abs(next.getZ() - origin.getZ()) > 32
                        || !level.isLoaded(next) || !level.getBlockState(next).is(casing) || !seen.add(next)) {
                    continue;
                }
                count++;
                queue.add(next);
                minX = Math.min(minX, next.getX());
                minY = Math.min(minY, next.getY());
                minZ = Math.min(minZ, next.getZ());
                maxX = Math.max(maxX, next.getX());
                maxY = Math.max(maxY, next.getY());
                maxZ = Math.max(maxZ, next.getZ());
            }
        }
        AABB bounds = new AABB(minX, minY, minZ, maxX + 1, maxY + 1, maxZ + 1);
        BlockPos top = new BlockPos((minX + maxX) / 2, maxY, (minZ + maxZ) / 2);
        int height = maxY - minY + 1;
        int best = -1;
        for (int t = 0; t < def.tiers().size(); t++) {
            TechTree.Tier tier = def.tiers().get(t);
            if (count + 1 >= plantBlocks(tier) && height >= tier.h()) {
                best = t;
            }
        }
        if (best < 0) {
            TechTree.Tier tier = def.tiers().get(0);
            return new Formation(false, -1, 0, bounds, null, "the plant joined to this control is " + (count + 1) + " blocks of " + casingName(def.casing())
                    + " standing " + height + " m high; it needs " + plantBlocks(tier) + " blocks and " + tier.h() + " m", top);
        }
        for (String cond : def.conditions()) {
            if ("water_nearby".equals(cond) && !Environment.waterSourceWithin(level, bounds.inflate(2))) {
                return new Formation(false, best, 0, bounds, null, "needs a water source within 2 blocks", top);
            }
        }
        return new Formation(true, best, def.tiers().get(best).batch(), bounds, null, "", top);
    }

    // ------------------------------------------------------------------ rooms and yards: buildings of the builder's own design

    /** The most air a room may hold, and how far it may run from its fittings, before the survey gives up. */
    private static final int ROOM_CELLS = 16000;
    private static final int ROOM_REACH = 40;
    private static final TagKey<Block> TERRAIN = TagKey.create(Registries.BLOCK, id("physics/terrain"));

    /** Air a person could stand in. A door is part of the wall whether it stands open or shut. */
    private static boolean roomAir(Level level, BlockPos pos, BlockState state) {
        if (state.isAir()) {
            return true;
        }
        if (state.is(BlockTags.DOORS) || state.is(BlockTags.TRAPDOORS) || !state.getFluidState().isEmpty()) {
            return false;
        }
        return state.getCollisionShape(level, pos).isEmpty();
    }

    /** Floor area a tier asks for, and the headroom over it: what the old box of that size held inside its shell. */
    public static int roomArea(TechTree.Tier t) {
        return Math.max(1, (t.w() - 2) * (t.d() - 2));
    }

    public static int roomHeadroom(TechTree.Tier t) {
        return Math.max(2, t.h() - 2);
    }

    /**
     * A building has no plan. Its fittings are set down in (or in the wall of) a room of the builder's own design, of
     * any shape, and the room is judged for what a building must be: closed in on every side and overhead, with a
     * door, on a built floor, with enough floor under enough headroom. A cleanroom is judged for what it is besides:
     * every surface of it cleanable, and filtered air coming down from the ceiling.
     */
    private static Formation room(Level level, BlockPos origin, TechTree.StationDef def) {
        AABB none = new AABB(origin).inflate(4);
        // Fittings set in a wall have the room on one hand and the street on the other: each open space beside them is
        // tried, and the room is the one that is closed in. If none is, the survey speaks of the one it saw most of.
        it.unimi.dsi.fastutil.longs.LongOpenHashSet tried = new it.unimi.dsi.fastutil.longs.LongOpenHashSet();
        Formation worst = null;
        int most = -1;
        for (BlockPos p : BlockPos.betweenClosed(origin.offset(-1, -1, -1), origin.offset(1, 1, 1))) {
            if (!level.isLoaded(p) || tried.contains(p.asLong()) || !roomAir(level, p, level.getBlockState(p))) {
                continue;
            }
            int[] seen = new int[1];
            Formation f = roomFrom(level, origin, def, p.immutable(), tried, seen);
            if (f.formed()) {
                return f;
            }
            // A fault found in a closed room (no door, too small) says more than "the street is open to the sky".
            int weight = seen[0] + (f.problem().contains("open to the sky") || f.problem().contains("not closed in") ? 0 : 1_000_000);
            if (weight > most) {
                most = weight;
                worst = f;
            }
        }
        return worst != null ? worst
                : new Formation(false, -1, 0, none, null, "the fittings must stand in a room, or in its wall: there is no open space beside them", origin);
    }

    private static Formation roomFrom(Level level, BlockPos origin, TechTree.StationDef def, BlockPos seed,
                                      it.unimi.dsi.fastutil.longs.LongOpenHashSet tried, int[] seen) {
        AABB none = new AABB(origin).inflate(4);
        it.unimi.dsi.fastutil.longs.LongOpenHashSet cells = new it.unimi.dsi.fastutil.longs.LongOpenHashSet();
        java.util.ArrayDeque<BlockPos> queue = new java.util.ArrayDeque<>();
        cells.add(seed.asLong());
        queue.add(seed);
        boolean strict = "cleanroom".equals(def.family());
        TagKey<Block> casing = casingTag(def.casing());
        TagKey<Block> precision = casingTag("precision");
        TagKey<Block> metal = casingTag("metal");
        Block ceilingBlock = def.ceiling() == null ? null
                : BuiltInRegistries.BLOCK.getOptional(Identifier.parse(def.ceiling().block())).orElse(null);
        int minX = origin.getX(), minY = origin.getY(), minZ = origin.getZ(), maxX = minX, maxY = minY, maxZ = minZ;
        int doors = 0;
        int filters = 0;
        String wall = null;
        it.unimi.dsi.fastutil.longs.LongOpenHashSet counted = new it.unimi.dsi.fastutil.longs.LongOpenHashSet();
        BlockPos.MutableBlockPos m = new BlockPos.MutableBlockPos();
        while (!queue.isEmpty()) {
            BlockPos p = queue.poll();
            tried.add(p.asLong());
            seen[0]++;
            // Read from the height of the land, not from the light: light takes a moment to catch up with a new roof.
            if (p.getY() >= level.getHeight(net.minecraft.world.level.levelgen.Heightmap.Types.WORLD_SURFACE, p.getX(), p.getZ())) {
                return new Formation(false, -1, 0, none, null, "the room is open to the sky at " + p.getX() + " " + p.getY() + " " + p.getZ()
                        + ": a building is closed in on every side and overhead", origin);
            }
            if (cells.size() > ROOM_CELLS || Math.abs(p.getX() - origin.getX()) > ROOM_REACH || Math.abs(p.getY() - origin.getY()) > ROOM_REACH
                    || Math.abs(p.getZ() - origin.getZ()) > ROOM_REACH) {
                return new Formation(false, -1, 0, none, null, "the room is not closed in: its air runs on past " + p.getX() + " " + p.getY() + " "
                        + p.getZ() + " (close the gap in the walls, or the way into a cave or passage)", origin);
            }
            minX = Math.min(minX, p.getX());
            minY = Math.min(minY, p.getY());
            minZ = Math.min(minZ, p.getZ());
            maxX = Math.max(maxX, p.getX());
            maxY = Math.max(maxY, p.getY());
            maxZ = Math.max(maxZ, p.getZ());
            for (Direction d : Direction.values()) {
                m.setWithOffset(p, d);
                if (!level.isLoaded(m)) {
                    return new Formation(false, -1, 0, none, null, "Part of the room is in an unloaded chunk", origin);
                }
                BlockState state = level.getBlockState(m);
                if (roomAir(level, m, state)) {
                    if (cells.add(m.asLong())) {
                        queue.add(m.immutable());
                    }
                    continue;
                }
                if (m.equals(origin) || !counted.add(m.asLong())) {
                    continue;
                }
                if (state.is(BlockTags.DOORS) || state.is(BlockTags.TRAPDOORS)) {
                    doors++;
                }
                if (ceilingBlock != null && d == Direction.UP && state.is(ceilingBlock)) {
                    filters++;
                }
                if (wall != null) {
                    continue;
                }
                String at = " at " + m.getX() + " " + m.getY() + " " + m.getZ();
                if (!state.getFluidState().isEmpty()) {
                    wall = "the room is open to " + state.getBlock().getName().getString().toLowerCase(java.util.Locale.ROOT) + at;
                } else if (state.is(TERRAIN)) {
                    wall = "the room is closed in by bare ground (" + state.getBlock().getName().getString() + at
                            + "): floor, walls and roof must all be built";
                } else if (strict && !(state.is(casing) || state.is(precision) || state.is(metal) || state.hasBlockEntity()
                        || state.getBlock() instanceof StationBlock || state.getBlock() instanceof dev.qube.spawn_9b5fbb9.industry.MachineBlock)) {
                    wall = "every surface of a cleanroom must be cleanable (" + casingName(def.casing()) + "), but there is "
                            + state.getBlock().getName().getString() + at;
                }
            }
        }
        AABB interior = new AABB(minX, minY, minZ, maxX + 1, maxY + 1, maxZ + 1);
        AABB bounds = interior.inflate(1);
        if (wall != null) {
            return new Formation(false, -1, 0, bounds, null, wall, origin);
        }
        if (doors < 1) {
            return new Formation(false, -1, 0, bounds, null, "the room has no door: a building needs a way in that shuts", origin);
        }
        // Floor that counts is floor a person can stand and work on: so much clear height over it.
        int best = -1;
        int floorAtLeast = 0;
        String lacking = "";
        for (int t = 0; t < def.tiers().size(); t++) {
            TechTree.Tier tier = def.tiers().get(t);
            int headroom = roomHeadroom(tier);
            int floor = 0;
            for (long cell : cells) {
                if (cells.contains(BlockPos.offset(cell, 0, -1, 0))) {
                    continue;
                }
                boolean clear = true;
                for (int up = 1; up < headroom && clear; up++) {
                    clear = cells.contains(BlockPos.offset(cell, 0, up, 0));
                }
                if (clear) {
                    floor++;
                }
            }
            if (floor >= roomArea(tier)) {
                best = t;
                floorAtLeast = floor;
            } else if (best < 0 && lacking.isEmpty()) {
                lacking = "the room has " + floor + " square metres of floor with " + headroom + " m of headroom; this needs " + roomArea(tier);
            }
        }
        if (best < 0) {
            return new Formation(false, -1, 0, bounds, null, lacking, origin);
        }
        if (def.ceiling() != null) {
            int needed = Math.max(1, (int) Math.ceil(floorAtLeast / (double) def.ceiling().perArea()));
            if (filters < needed) {
                return new Formation(false, best, 0, bounds, null, "the ceiling needs at least " + needed + " fan filter units for " + floorAtLeast
                        + " square metres of floor, one to every " + def.ceiling().perArea() + " (has " + filters + ")", origin);
            }
        }
        for (String cond : def.conditions()) {
            if ("water_nearby".equals(cond) && !Environment.waterSourceWithin(level, bounds.inflate(2))) {
                return new Formation(false, best, 0, bounds, null, "needs a water source within 2 blocks", origin);
            }
        }
        return new Formation(true, best, def.tiers().get(best).batch(), bounds, interior, "",
                new BlockPos((minX + maxX) / 2, maxY, (minZ + maxZ) / 2), cells);
    }

    /**
     * A yard is open ground made fit to build on: a floor of the builder's own laying around its cradle, level and clear
     * overhead, and (for a slipway) running down to the water somewhere along its edge.
     */
    private static Formation yard(Level level, BlockPos origin, TechTree.StationDef def) {
        TagKey<Block> casing = casingTag(def.casing());
        TechTree.Tier tier = def.tiers().get(0);
        int want = roomArea(tier);
        it.unimi.dsi.fastutil.longs.LongOpenHashSet seen = new it.unimi.dsi.fastutil.longs.LongOpenHashSet();
        java.util.ArrayDeque<BlockPos> queue = new java.util.ArrayDeque<>();
        BlockPos start = origin.below();
        seen.add(start.asLong());
        queue.add(start);
        int floor = 0;
        int wet = 0;
        int minX = origin.getX(), minZ = origin.getZ(), maxX = minX, maxZ = minZ;
        BlockPos.MutableBlockPos m = new BlockPos.MutableBlockPos();
        while (!queue.isEmpty() && floor < 4096) {
            BlockPos p = queue.poll();
            if (!level.isLoaded(p) || Math.abs(p.getX() - origin.getX()) > 24 || Math.abs(p.getZ() - origin.getZ()) > 24) {
                continue;
            }
            boolean under = p.equals(start);
            if (!level.getBlockState(p).is(casing) || !under && !(isOpen(level.getBlockState(p.above())) && isOpen(level.getBlockState(p.above(2))))) {
                continue;
            }
            floor++;
            minX = Math.min(minX, p.getX());
            minZ = Math.min(minZ, p.getZ());
            maxX = Math.max(maxX, p.getX());
            maxZ = Math.max(maxZ, p.getZ());
            boolean water = false;
            for (Direction d : Direction.Plane.HORIZONTAL) {
                m.setWithOffset(p, d);
                if (level.isLoaded(m) && (level.getFluidState(m).is(FluidTags.WATER) || level.getFluidState(m.above()).is(FluidTags.WATER))) {
                    water = true;
                }
                if (seen.add(m.asLong())) {
                    queue.add(m.immutable());
                }
            }
            if (water) {
                wet++;
            }
        }
        AABB bounds = new AABB(minX, origin.getY() - 1, minZ, maxX + 1, origin.getY() + 3, maxZ + 1);
        if (floor < want) {
            return new Formation(false, 0, 0, bounds, null, "the yard has " + floor + " square metres of laid floor (" + casingName(def.casing())
                    + ") clear overhead around its cradle; it needs " + want, origin);
        }
        if (def.conditions().contains("water_at_back") && wet < 3) {
            return new Formation(false, 0, 0, bounds, null, "the slip must run down to open water along at least 3 m of its edge (found " + wet + ")", origin);
        }
        return new Formation(true, 0, tier.batch(), bounds, null, "", origin);
    }

    // ------------------------------------------------------------------ boxes

    private static Formation boxes(Level level, BlockPos origin, Direction facing, TechTree.StationDef def) {
        Formation best = null;
        double bestScore = -1;
        for (int t = def.tiers().size() - 1; t >= 0; t--) {
            Attempt a = checkTier(level, origin, facing, def, t);
            if (a.formation.formed()) {
                return a.formation;
            }
            if (a.score > bestScore) {
                bestScore = a.score;
                best = a.formation;
            }
        }
        return best;
    }

    private record Attempt(Formation formation, double score) { }

    private static Attempt checkTier(Level level, BlockPos origin, Direction facing, TechTree.StationDef def, int tierIndex) {
        TechTree.Tier tier = def.tiers().get(tierIndex);
        boolean centered = "centered".equals(def.shape());
        int half = tier.w() / 2;
        int xMin = -half;
        int xMax = half;
        int zMin = centered ? -(tier.d() / 2) : 0;
        int zMax = centered ? tier.d() / 2 : tier.d() - 1;
        int h = tier.h();
        Direction back = facing.getOpposite();
        Direction right = facing.getClockWise();
        TagKey<Block> casing = casingTag(def.casing());
        Block ceilingBlock = def.ceiling() == null ? null
                : BuiltInRegistries.BLOCK.getOptional(Identifier.parse(def.ceiling().block())).orElse(null);

        String size = tier.w() + "x" + tier.h() + "x" + tier.d();
        BlockPos.MutableBlockPos m = new BlockPos.MutableBlockPos();
        int total = 0;
        int good = 0;
        int ceilingCount = 0;
        String problem = null;
        BlockPos first = origin;
        BlockPos last = origin;
        for (int y = 0; y < h; y++) {
            for (int x = xMin; x <= xMax; x++) {
                for (int z = zMin; z <= zMax; z++) {
                    place(m, origin, right, back, x, y, z);
                    if (x == xMin && y == 0 && z == zMin) {
                        first = m.immutable();
                    }
                    if (x == xMax && y == h - 1 && z == zMax) {
                        last = m.immutable();
                    }
                    if (x == 0 && y == 0 && z == 0) {
                        continue; // the controller itself
                    }
                    total++;
                    if (!level.isLoaded(m)) {
                        return new Attempt(fail(def, tierIndex, origin, first, last, "Part of the " + size
                                + " structure is in an unloaded chunk", right, back, xMin, xMax, zMin, zMax, h), 0);
                    }
                    BlockState state = level.getBlockState(m);
                    boolean shell = x == xMin || x == xMax || y == 0 || y == h - 1 || z == zMin || z == zMax;
                    boolean topInterior = y == h - 1 && h > 1 && x != xMin && x != xMax && z != zMin && z != zMax;
                    String expected;
                    boolean ok;
                    if (def.openTop() && topInterior) {
                        ok = isOpen(state);
                        expected = "open air (the top is open)";
                    } else if (shell) {
                        ok = state.is(casing);
                        expected = casingName(def.casing());
                        if (ok && y == h - 1 && ceilingBlock != null && state.is(ceilingBlock)) {
                            ceilingCount++;
                        }
                    } else if ("air".equals(def.interior())) {
                        ok = isOpen(state);
                        expected = "an empty interior";
                    } else {
                        ok = true;
                        expected = "";
                    }
                    if (ok) {
                        good++;
                    } else if (problem == null) {
                        problem = "Expected " + expected + " at " + m.getX() + " " + m.getY() + " " + m.getZ()
                                + " but found " + state.getBlock().getName().getString();
                    }
                }
            }
        }
        double score = total == 0 ? 1 : (double) good / total;
        if (problem != null) {
            return new Attempt(fail(def, tierIndex, origin, first, last, size + ": " + good + "/" + total + " blocks right. "
                    + problem, right, back, xMin, xMax, zMin, zMax, h), score);
        }
        if (def.ceiling() != null) {
            int needed = Math.max(1, (int) Math.ceil(tier.w() * tier.d() / (double) def.ceiling().perArea()));
            if (ceilingCount < needed) {
                return new Attempt(fail(def, tierIndex, origin, first, last, size + ": the ceiling needs at least " + needed
                        + " fan filter units (has " + ceilingCount + ")", right, back, xMin, xMax, zMin, zMax, h), score * 0.99);
            }
        }
        BlockPos topCenter = topCenter(origin, right, back, zMin, zMax, h);
        if (def.chimney()) {
            BlockPos probe = def.openTop() ? topCenter : topCenter.above();
            if (!level.canSeeSky(probe)) {
                return new Attempt(fail(def, tierIndex, origin, first, last, size + ": the chimney at " + probe.getX() + " "
                        + probe.getY() + " " + probe.getZ() + " needs open sky above it", right, back, xMin, xMax, zMin, zMax, h),
                        score * 0.99);
            }
        }
        for (String cond : def.conditions()) {
            String bad = condition(level, cond, origin, right, back, xMin, xMax, zMin, zMax, h, topCenter, bounds(first, last));
            if (bad != null) {
                return new Attempt(fail(def, tierIndex, origin, first, last, size + ": " + bad, right, back, xMin, xMax, zMin,
                        zMax, h), score * 0.99);
            }
        }
        AABB interior = null;
        if (def.room() && tier.w() > 2 && tier.d() > 2 && h > 2) {
            interior = bounds(at(origin, right, back, xMin + 1, 1, zMin + 1), at(origin, right, back, xMax - 1, h - 2, zMax - 1));
        }
        return new Attempt(new Formation(true, tierIndex, tier.batch(), bounds(first, last), interior, "", topCenter), 1);
    }

    private static Formation fail(TechTree.StationDef def, int tier, BlockPos origin, BlockPos first, BlockPos last, String problem,
                                  Direction right, Direction back, int xMin, int xMax, int zMin, int zMax, int h) {
        return new Formation(false, tier, 0, bounds(first, last), null, problem, topCenter(origin, right, back, zMin, zMax, h));
    }

    private static BlockPos topCenter(BlockPos origin, Direction right, Direction back, int zMin, int zMax, int h) {
        return at(origin, right, back, 0, h - 1, (zMin + zMax) / 2);
    }

    private static boolean isOpen(BlockState state) {
        return state.isAir() || state.is(BlockTags.FIRE);
    }

    private static void place(BlockPos.MutableBlockPos m, BlockPos origin, Direction right, Direction back, int x, int y, int z) {
        m.set(origin.getX() + right.getStepX() * x + back.getStepX() * z, origin.getY() + y,
                origin.getZ() + right.getStepZ() * x + back.getStepZ() * z);
    }

    private static BlockPos at(BlockPos origin, Direction right, Direction back, int x, int y, int z) {
        BlockPos.MutableBlockPos m = new BlockPos.MutableBlockPos();
        place(m, origin, right, back, x, y, z);
        return m.immutable();
    }

    static AABB bounds(BlockPos a, BlockPos b) {
        return new AABB(Math.min(a.getX(), b.getX()), Math.min(a.getY(), b.getY()), Math.min(a.getZ(), b.getZ()),
                Math.max(a.getX(), b.getX()) + 1, Math.max(a.getY(), b.getY()) + 1, Math.max(a.getZ(), b.getZ()) + 1);
    }

    /** @return null if the site condition holds, otherwise what is wrong */
    private static @Nullable String condition(Level level, String cond, BlockPos origin, Direction right, Direction back, int xMin,
                                              int xMax, int zMin, int zMax, int h, BlockPos topCenter, AABB bounds) {
        BlockPos.MutableBlockPos m = new BlockPos.MutableBlockPos();
        switch (cond) {
            case "flowing_water" -> {
                int found = 0;
                for (int x = xMin; x <= xMax; x++) {
                    for (int z = zMin; z <= zMax; z++) {
                        for (int[] o : new int[][]{{0, -1, 0}, {0, 0, -1}, {0, 0, 1}, {0, -1, -1}, {0, -1, 1}}) {
                            place(m, origin, right, back, x + o[0], o[1], z + o[2]);
                            if (level.isLoaded(m)) {
                                FluidState f = level.getFluidState(m);
                                if (f.is(FluidTags.WATER) && !f.isSource()) {
                                    found++;
                                }
                            }
                        }
                    }
                }
                return found >= 2 ? null : "the bottom of the wheel must dip into flowing water (a stream with current)";
            }
            case "water_nearby" -> {
                return Environment.waterSourceWithin(level, bounds.inflate(2)) ? null
                        : "needs a water source within 2 blocks to feed the boiler";
            }
            case "wind" -> {
                return Environment.phenomenon("wind", level, topCenter, null) ? null
                        : "the top must stand in open wind: open sky and at least 10 blocks above sea level";
            }
            case "water_at_back" -> {
                int found = 0;
                for (int x = xMin; x <= xMax; x++) {
                    for (int y = -1; y <= 0; y++) {
                        place(m, origin, right, back, x, y, zMax + 1);
                        if (level.isLoaded(m) && level.getFluidState(m).is(FluidTags.WATER)) {
                            found++;
                        }
                    }
                }
                return found >= 3 ? null : "the far end of the slipway must run into open water";
            }
            case "reservoir_behind" -> {
                int found = 0;
                for (int x = xMin - 2; x <= xMax + 2 && found < 20; x++) {
                    for (int z = zMax + 1; z <= zMax + 6 && found < 20; z++) {
                        for (int y = 0; y < h; y++) {
                            place(m, origin, right, back, x, y, z);
                            if (level.isLoaded(m)) {
                                FluidState f = level.getFluidState(m);
                                if (f.is(FluidTags.WATER) && f.isSource()) {
                                    found++;
                                }
                            }
                        }
                    }
                }
                return found >= 20 ? null : "must hold back a reservoir: at least 20 water blocks behind the wall";
            }
            default -> {
                return null;
            }
        }
    }

    public static String casingName(String casing) {
        if (casing == null) {
            return "casing";
        }
        return switch (casing) {
            case "timber" -> "timber (logs, planks or wooden fences)";
            case "stone" -> "stone (cobble, stone, stone bricks, deepslate, limestone...)";
            case "clay" -> "clay, bricks, mud bricks or terracotta";
            case "masonry" -> "masonry (stone, bricks, clay or terracotta)";
            case "refractory" -> "refractory brick (bricks or nether bricks)";
            case "furnace" -> "furnace lining (bricks or dressed stone)";
            case "still" -> "copper blocks or bricks";
            case "timber_metal" -> "timber or iron/steel frame blocks";
            case "timber_stone" -> "timber or stone";
            case "masonry_timber" -> "masonry or timber";
            case "engine_house" -> "masonry or iron/steel blocks";
            case "heavy", "metal" -> "iron or steel machine blocks";
            case "refractory_metal" -> "bricks or iron/steel blocks";
            case "industrial" -> "steel casing, reinforced concrete or bricks";
            case "refractory_industrial" -> "bricks, steel casing or reinforced concrete";
            case "building" -> "walls (stone, brick, timber, concrete, steel, glass, doors)";
            case "precision" -> "stainless steel casing or glass";
            case "precision_industrial" -> "stainless steel, steel casing or concrete";
            case "glass_precision" -> "glass or stainless steel casing";
            case "heavy_precision" -> "steel or stainless steel casing";
            case "cleanroom_room", "cleanroom" -> "cleanroom panels, fan filter units, glass or iron doors";
            case "concrete" -> "reinforced concrete";
            case "lead" -> "lead sheet lining";
            default -> casing.replace('_', ' ');
        };
    }

    // ------------------------------------------------------------------ areas and shafts

    /** Least depth of water a dam must hold, and least surface of reservoir behind it. */
    public static final int DAM_DEPTH = 4;
    public static final int DAM_RESERVOIR = 40;

    /**
     * A dam has no plan. The sluice gate is set against the still water of whatever the builder has raised, and the
     * wall is judged as any water barrier is: by the depth it holds and whether it would stand.
     */
    private static Formation barrier(Level level, BlockPos origin) {
        AABB bounds = new AABB(origin).inflate(16, 8, 16);
        if (!(level instanceof net.minecraft.server.level.ServerLevel server)) {
            return new Formation(false, -1, 0, bounds, null, "Not checked yet", origin);
        }
        java.util.List<BlockPos> beside = new java.util.ArrayList<>();
        for (Direction d : Direction.values()) {
            beside.add(origin.relative(d));
        }
        var reservoir = dev.qube.spawn_9b5fbb9.industry.Hydro.reservoir(server, origin, beside);
        if (reservoir.water().isEmpty()) {
            return new Formation(false, -1, 0, bounds, null, "the sluice gate must be set against the still water the dam holds back", origin);
        }
        if (reservoir.area() < DAM_RESERVOIR) {
            return new Formation(false, -1, 0, bounds, null, "the reservoir is only " + reservoir.area() + " square metres at its surface (a dam needs " + DAM_RESERVOIR + ")", origin);
        }
        // The wall is judged all the way round this water, and only where it stands free: the depth that counts is
        // what a wall holds above open ground on its far side, so a lined pond or a faced bank is not a dam.
        var dam = dev.qube.spawn_9b5fbb9.industry.Hydro.dam(server, origin, reservoir);
        if (dam.fault() != null) {
            return new Formation(false, -1, 0, bounds, null, dam.fault(), origin);
        }
        if (dam.depth() < DAM_DEPTH) {
            return new Formation(false, -1, 0, bounds, null, "the wall holds back only " + dam.depth() + " m of water above the ground below it (a dam needs " + DAM_DEPTH
                    + "): raise it, or build where the valley is deeper", origin);
        }
        return new Formation(true, 0, 1, bounds, null, "", new BlockPos(origin.getX(), reservoir.surface(), origin.getZ()));
    }

    private static Formation area(Level level, BlockPos origin, TechTree.StationDef def) {
        TechTree.Area a = def.area();
        if (a == null) {
            return new Formation(false, -1, 0, new AABB(origin), null, "No area definition", origin);
        }
        TagKey<Block> tag = a.match().startsWith("#") ? TagKey.create(Registries.BLOCK, Identifier.parse(a.match().substring(1))) : null;
        boolean water = "water".equals(a.match());
        int found = 0;
        BlockPos.MutableBlockPos m = new BlockPos.MutableBlockPos();
        for (int x = -a.radius(); x <= a.radius(); x++) {
            for (int z = -a.radius(); z <= a.radius(); z++) {
                for (int dy = a.dyMin(); dy <= a.dyMax(); dy++) {
                    m.set(origin.getX() + x, origin.getY() + dy, origin.getZ() + z);
                    if (!level.isLoaded(m)) {
                        continue;
                    }
                    BlockState s = level.getBlockState(m);
                    if ((tag != null && s.is(tag)) || (water && s.getFluidState().is(FluidTags.WATER))) {
                        found++;
                    }
                }
            }
        }
        AABB bounds = new AABB(origin.getX() - a.radius(), origin.getY() + a.dyMin(), origin.getZ() - a.radius(),
                origin.getX() + a.radius() + 1, origin.getY() + a.dyMax() + 1, origin.getZ() + a.radius() + 1);
        if (found >= a.min()) {
            return new Formation(true, 0, 1, bounds, null, "", origin);
        }
        String what = water ? "water blocks" : a.match().endsWith("field_soil") ? "tilled farmland blocks"
                : a.match().endsWith("pen_fencing") ? "fences, gates or walls" : "matching blocks";
        return new Formation(false, 0, 0, bounds, null, "Needs " + a.min() + " " + what + " within " + a.radius()
                + " blocks (found " + found + ")", origin);
    }

    private static Formation shaft(Level level, BlockPos origin, TechTree.StationDef def) {
        TechTree.Shaft s = def.shaft();
        if (s == null) {
            return new Formation(false, -1, 0, new AABB(origin), null, "No shaft definition", origin);
        }
        AABB bounds = new AABB(origin.getX() - 1, origin.getY() - s.depth(), origin.getZ() - 1, origin.getX() + 2,
                origin.getY() + 4, origin.getZ() + 2);
        for (int i = 1; i <= s.depth(); i++) {
            BlockPos p = origin.below(i);
            if (p.getY() < level.getMinY()) {
                return new Formation(false, 0, 0, bounds, null, "The shaft cannot be " + s.depth()
                        + " blocks deep here: it would pass the bottom of the world", origin);
            }
            if (!level.isLoaded(p)) {
                return new Formation(false, 0, 0, bounds, null, "Part of the shaft is in an unloaded chunk", origin);
            }
            BlockState st = level.getBlockState(p);
            if (!(st.isAir() || st.is(SHAFT_PASSABLE))) {
                return new Formation(false, 0, 0, bounds, null, "The shaft must be open (air or ladders) for " + s.depth()
                        + " blocks below the headframe; blocked at depth " + i + " (y " + p.getY() + ") by "
                        + st.getBlock().getName().getString(), origin);
            }
        }
        TagKey<Block> frame = TagKey.create(Registries.BLOCK, Identifier.parse(s.headframe().substring(1)));
        int count = 0;
        BlockPos.MutableBlockPos m = new BlockPos.MutableBlockPos();
        for (int x = -1; x <= 1; x++) {
            for (int z = -1; z <= 1; z++) {
                if (x == 0 && z == 0) {
                    continue;
                }
                for (int y = 0; y <= 3; y++) {
                    m.set(origin.getX() + x, origin.getY() + y, origin.getZ() + z);
                    if (level.isLoaded(m) && level.getBlockState(m).is(frame)) {
                        count++;
                    }
                }
            }
        }
        if (count < s.headframeMin()) {
            return new Formation(false, 0, 0, bounds, null, "The headframe needs at least " + s.headframeMin()
                    + " frame blocks around the shaft mouth (found " + count + ")", origin);
        }
        return new Formation(true, 0, 1, bounds, null, "", origin);
    }
}
