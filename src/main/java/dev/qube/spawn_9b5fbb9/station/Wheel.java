package dev.qube.spawn_9b5fbb9.station;

import java.util.ArrayDeque;
import java.util.ArrayList;
import java.util.HashSet;
import java.util.List;
import java.util.Locale;
import java.util.Set;

import dev.qube.spawn_9b5fbb9.industry.Hydro;
import dev.qube.spawn_9b5fbb9.knowledge.Environment;
import dev.qube.spawn_9b5fbb9.registry.ModContent;
import dev.qube.spawn_9b5fbb9.techtree.TechTree;
import net.minecraft.core.BlockPos;
import net.minecraft.core.Direction;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.tags.BiomeTags;
import net.minecraft.tags.FluidTags;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.Blocks;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.levelgen.Heightmap;
import net.minecraft.world.phys.AABB;

/**
 * A water wheel and a windmill's sails are machines, not buildings: each is set down as a hub and stands as one wheel.
 * But a wheel is as big as its builder makes it. It is set down at its smallest and enlarged where it stands, in
 * timber: a greater diameter, and for a water wheel a broader one on a longer axle. What it costs goes with its size.
 * What it gives goes with its site: a wheel takes only the water that passes through its floats, a stream gives only
 * what runs in it, and a fall is worth only as much as the wheel is tall enough to use. So a great wheel on a brook
 * turns no harder than a small one, and a small wheel in a river leaves most of the river unused.
 *
 * <p>The wheel stands in the plane across the hub's face; its breadth runs back from the face along the axle. It is
 * solid at the hub and along its eight arms, and the rest of its disc is the space it sweeps, which must stay clear.
 * Where an arm reaches under water there is no block: the floats are in the stream.</p>
 */
public final class Wheel {
    /** The diameters, in metres, a water wheel and a windmill's sails are made in, and the broadest a water wheel goes. */
    public static final int[] WATER = {3, 5, 7, 9};
    public static final int[] SAILS = {5, 7, 9, 11, 13};
    public static final int MOST_BREADTH = 3;
    /** Cubic metres a second through each square metre of running stream, or of floats in it. */
    public static final double CURRENT = 0.5;
    /** Share of a fall a wheel turns into work, and the head a wheel gets from the current alone, in metres. */
    public static final double FALL_EFFICIENCY = 0.65;
    public static final double CURRENT_HEAD = 0.15;
    /** Share of the wind's power cloth sails take, and what their gear carries for each square metre swept, in kilowatts. */
    public static final double SAIL_COEFFICIENT = 0.2;
    public static final double SAIL_RATED = 0.12;

    public record Survey(StructureValidator.Formation formation, double kilowatts, String detail) { }

    public record Cell(BlockPos pos, boolean solid) { }

    private Wheel() {
    }

    public static boolean sails(TechTree.StationDef def) {
        return def.conditions().contains("wind");
    }

    public static int[] diameters(TechTree.StationDef def) {
        return sails(def) ? SAILS : WATER;
    }

    public static int mostBreadth(TechTree.StationDef def) {
        return sails(def) ? 1 : MOST_BREADTH;
    }

    public static Block timber() {
        return ModContent.SIMPLE_BLOCKS.get("wheel_timber").get();
    }

    /** Every cell of the wheel but the hub itself. */
    public static List<Cell> cells(BlockPos hub, Direction facing, int diameter, int breadth) {
        int r = diameter / 2;
        Direction across = facing.getClockWise();
        Direction back = facing.getOpposite();
        List<Cell> out = new ArrayList<>();
        for (int z = 0; z < breadth; z++) {
            for (int dy = -r; dy <= r; dy++) {
                for (int dx = -r; dx <= r; dx++) {
                    if (z == 0 && dx == 0 && dy == 0) {
                        continue;
                    }
                    out.add(new Cell(hub.relative(across, dx).above(dy).relative(back, z),
                            dx == 0 || dy == 0 || Math.abs(dx) == Math.abs(dy)));
                }
            }
        }
        return out;
    }

    /** Timbers in a wheel of this size: one to each metre of arm, and the axle between the faces of a broad one. */
    public static int timber(int diameter, int breadth) {
        return 8 * (diameter / 2) * breadth + (breadth - 1);
    }

    private static boolean water(Level level, BlockPos pos) {
        return level.getFluidState(pos).is(FluidTags.WATER);
    }

    /** Why a wheel of this size cannot stand here, or null if it can. Its own timbers do not count against it. */
    public static String blocked(Level level, BlockPos hub, Direction facing, TechTree.StationDef def, int diameter, int breadth) {
        Block timber = timber();
        for (Cell c : cells(hub, facing, diameter, breadth)) {
            if (!level.isLoaded(c.pos()) || !level.isInWorldBounds(c.pos())) {
                return "part of the wheel would be outside loaded land";
            }
            BlockState state = level.getBlockState(c.pos());
            boolean wet = water(level, c.pos());
            if (state.is(timber) || state.isAir() || wet && !sails(def) || state.canBeReplaced() && state.getFluidState().isEmpty()) {
                continue;
            }
            return "a " + diameter + " m wheel" + (breadth > 1 ? " " + breadth + " m broad" : "") + " has no room: "
                    + state.getBlock().getName().getString() + " is in its way at " + c.pos().getX() + " " + c.pos().getY() + " " + c.pos().getZ();
        }
        return null;
    }

    /** Raises the wheel's timbers. Arms that reach under water are left to the stream. */
    public static void raise(ServerLevel level, BlockPos hub, Direction facing, int diameter, int breadth) {
        BlockState timber = timber().defaultBlockState();
        for (Cell c : cells(hub, facing, diameter, breadth)) {
            if (!c.solid() || water(level, c.pos())) {
                continue;
            }
            BlockState state = level.getBlockState(c.pos());
            if (!state.is(timber.getBlock()) && (state.isAir() || state.canBeReplaced())) {
                level.setBlock(c.pos(), timber, 3);
            }
        }
    }

    /** Takes the wheel's timbers down. */
    public static void strike(ServerLevel level, BlockPos hub, Direction facing, int diameter, int breadth) {
        Block timber = timber();
        for (Cell c : cells(hub, facing, diameter, breadth)) {
            if (level.isLoaded(c.pos()) && level.getBlockState(c.pos()).is(timber)) {
                level.setBlock(c.pos(), Blocks.AIR.defaultBlockState(), 3);
            }
        }
    }

    private static Survey fault(BlockPos hub, AABB bounds, String why) {
        return new Survey(new StructureValidator.Formation(false, 0, 0, bounds, null, why, hub), 0, why);
    }

    /** Looks at the wheel as it stands and at the water or wind it stands in. */
    public static Survey survey(ServerLevel level, BlockPos hub, Direction facing, TechTree.StationDef def, int diameter, int breadth) {
        int r = diameter / 2;
        boolean sails = sails(def);
        Direction across = facing.getClockWise();
        Direction back = facing.getOpposite();
        List<Cell> cells = cells(hub, facing, diameter, breadth);
        AABB bounds = new AABB(hub);
        for (Cell c : cells) {
            bounds = bounds.minmax(new AABB(c.pos()));
        }
        Block timber = timber();
        int wet = 0;
        boolean moving = false;
        for (Cell c : cells) {
            if (!level.isLoaded(c.pos())) {
                return fault(hub, bounds, "Part of the wheel is in an unloaded chunk");
            }
            BlockState state = level.getBlockState(c.pos());
            boolean inWater = water(level, c.pos());
            String at = " at " + c.pos().getX() + " " + c.pos().getY() + " " + c.pos().getZ();
            if (inWater && !sails) {
                wet++;
                moving |= !state.getFluidState().isSource();
            } else if (c.solid()) {
                if (!state.is(timber)) {
                    return fault(hub, bounds, "the wheel is broken: an arm is missing" + at + " (use the hub with an empty hand to mend it)");
                }
            } else if (!state.getCollisionShape(level, c.pos()).isEmpty() || inWater) {
                return fault(hub, bounds, "the wheel is fouled: " + state.getBlock().getName().getString() + " stands in the space it sweeps" + at);
            }
        }
        return sails ? wind(level, hub, facing, diameter, bounds) : stream(level, hub, across, back, diameter, breadth, cells.size(), wet, moving, bounds);
    }

    private static Survey stream(ServerLevel level, BlockPos hub, Direction across, Direction back, int diameter, int breadth, int all,
                                 int wet, boolean moving, AABB bounds) {
        int r = diameter / 2;
        if (wet == 0) {
            return fault(hub, bounds, "the wheel does not reach the water: its lowest floats must dip into the stream");
        }
        if (wet * 3 > all + 1) {
            return fault(hub, bounds, "the wheel is drowned: more than a third of it is under water, and it cannot turn");
        }
        // The stream's section: the water in the upright plane through the axle, from bank to bank and down to the bed.
        Set<BlockPos> section = new HashSet<>();
        ArrayDeque<BlockPos> queue = new ArrayDeque<>();
        for (int z = 0; z < breadth; z++) {
            for (int dy = -r - 3; dy <= r; dy++) {
                BlockPos p = hub.relative(back, z).above(dy);
                if (water(level, p) && section.add(p)) {
                    queue.add(p);
                }
            }
        }
        while (!queue.isEmpty() && section.size() < 256) {
            BlockPos p = queue.poll();
            moving |= !level.getFluidState(p).isSource();
            for (BlockPos next : new BlockPos[]{p.relative(back), p.relative(back.getOpposite()), p.above(), p.below()}) {
                if (level.isLoaded(next) && water(level, next) && section.add(next)) {
                    queue.add(next);
                }
            }
        }
        int streamArea = Math.max(section.size(), 1);
        // The fall across the wheel: where the water stands on the one hand and on the other.
        int[] side = {Integer.MIN_VALUE, Integer.MIN_VALUE};
        for (int s = 0; s < 2; s++) {
            for (int off = r + 1; off <= r + 2; off++) {
                for (int z = 0; z < breadth; z++) {
                    for (int dy = r + 1; dy >= -r - 3; dy--) {
                        BlockPos p = hub.relative(across, s == 0 ? -off : off).relative(back, z).above(dy);
                        if (level.isLoaded(p) && water(level, p) && !water(level, p.above())) {
                            side[s] = Math.max(side[s], p.getY());
                            moving |= !level.getFluidState(p).isSource();
                            break;
                        }
                    }
                }
            }
        }
        double fall = side[0] == Integer.MIN_VALUE || side[1] == Integer.MIN_VALUE ? 0 : Math.abs(side[0] - side[1]);
        double used = Math.min(fall, 0.8 * diameter);
        if (fall == 0 && !moving && !level.getBiome(hub).is(BiomeTags.IS_RIVER)) {
            return fault(hub, bounds, "still water turns no wheel: set it in a running stream or a river, or give the water a fall across it");
        }
        double streamFlow = CURRENT * streamArea;
        double wheelFlow = CURRENT * Math.min(wet, diameter * breadth);
        double flow = Math.min(streamFlow, wheelFlow);
        double kilowatts = 9.81 * flow * (FALL_EFFICIENCY * used + CURRENT_HEAD);
        String limit = streamFlow < wheelFlow ? "all the stream gives" : "what its floats take of " + String.format(Locale.ROOT, "%.1f", streamFlow);
        String detail = String.format(Locale.ROOT, "%d m wheel%s, %.1f m3/s (%s)%s: %.1f kW", diameter, breadth > 1 ? " " + breadth + " m broad" : "",
                flow, limit, fall > 0 ? String.format(Locale.ROOT, ", fall %.0f m%s", fall, used < fall ? " of which it is tall enough to use " + String.format(Locale.ROOT, "%.1f", used) : "") : ", no fall", kilowatts);
        return new Survey(new StructureValidator.Formation(true, 0, 1, bounds, null, "", hub), kilowatts, detail);
    }

    private static Survey wind(ServerLevel level, BlockPos hub, Direction facing, int diameter, AABB bounds) {
        int r = diameter / 2;
        if (!Environment.phenomenon("wind", level, hub, null)) {
            return fault(hub, bounds, "the sails stand out of the wind: " + Environment.phenomenonText("wind"));
        }
        int ground = level.getMinY();
        for (Direction d : Direction.Plane.HORIZONTAL) {
            BlockPos out = hub.relative(d, r + 4);
            if (level.hasChunkAt(out)) {
                ground = Math.max(ground, level.getHeight(Heightmap.Types.MOTION_BLOCKING_NO_LEAVES, out.getX(), out.getZ()));
            }
        }
        int height = hub.getY() - ground;
        if (height < r + 1) {
            return fault(hub, bounds, "the hub is only " + height + " m above the ground around it: sails of " + diameter + " m need a mill that carries it at least "
                    + (r + 1) + " m up");
        }
        Direction across = facing.getClockWise();
        int dead = 0;
        for (int z = -3; z <= 3; z++) {
            if (z == 0) {
                continue;
            }
            for (int x = -r; x <= r; x++) {
                for (int y = -r; y <= r; y++) {
                    // Behind the sails stands the mill that carries them.
                    if (z < 0 && Math.abs(x) <= 2 && y <= 2) {
                        continue;
                    }
                    BlockPos at = hub.relative(across, x).above(y).relative(facing, z);
                    if (level.isLoaded(at) && !level.getBlockState(at).getCollisionShape(level, at).isEmpty()) {
                        dead++;
                    }
                }
            }
        }
        if (dead > 0) {
            return fault(hub, bounds, "the sails stand in dead air: " + dead + " blocks within three of them, before or behind, break the wind (only the mill behind the hub may stand there)");
        }
        double swept = Math.PI * diameter * diameter / 4;
        double speed = Hydro.wind(level, hub, height);
        double kilowatts = Math.min(SAIL_RATED * swept, 0.5 * 1.225 * swept * speed * speed * speed * SAIL_COEFFICIENT / 1000);
        String detail = String.format(Locale.ROOT, "%d m sails, hub %d m up, wind %.1f m/s: %.1f kW", diameter, height, speed, kilowatts);
        return new Survey(new StructureValidator.Formation(true, 0, 1, bounds, null, "", hub), kilowatts, detail);
    }
}
