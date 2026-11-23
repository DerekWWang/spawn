package dev.qube.spawn_9b5fbb9.test;

import java.util.function.Consumer;

import dev.qube.spawn_9b5fbb9.engineering.Assessment;
import dev.qube.spawn_9b5fbb9.engineering.Building;
import dev.qube.spawn_9b5fbb9.engineering.BuildingUse;
import dev.qube.spawn_9b5fbb9.engineering.Engineering;
import dev.qube.spawn_9b5fbb9.engineering.Works;
import dev.qube.spawn_9b5fbb9.industry.Hydro;
import dev.qube.spawn_9b5fbb9.industry.MachineBlock;
import dev.qube.spawn_9b5fbb9.industry.ScaledMachineBlock;
import dev.qube.spawn_9b5fbb9.knowledge.Requirements;
import dev.qube.spawn_9b5fbb9.registry.ModContent;
import dev.qube.spawn_9b5fbb9.spawn_9b5fbb9;
import dev.qube.spawn_9b5fbb9.station.StationBlock;
import dev.qube.spawn_9b5fbb9.station.StationBlockEntity;
import dev.qube.spawn_9b5fbb9.station.Wheel;
import dev.qube.spawn_9b5fbb9.techtree.TechTree;
import net.minecraft.core.BlockPos;
import net.minecraft.core.Direction;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.gametest.framework.GameTestHelper;
import net.minecraft.resources.Identifier;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.Blocks;
import net.minecraft.world.level.block.DoorBlock;
import net.minecraft.world.level.block.LiquidBlock;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.block.state.properties.DoubleBlockHalf;
import net.minecraft.world.phys.AABB;
import net.neoforged.neoforge.registries.DeferredRegister;

/**
 * Infrastructure and buildings are built to the builder's own design and judged by what stands; wheels are set down
 * and enlarged, and give what their site gives.
 */
public final class WorksGameTests {
    private static final String SOCIETY = "test:works";

    private WorksGameTests() {
    }

    public static void registerFunctions(DeferredRegister<Consumer<GameTestHelper>> reg) {
        EngineGameTests.add(reg, "works_are_not_items", WorksGameTests::worksAreNotItems);
        EngineGameTests.add(reg, "wall_and_road_are_surveyed", WorksGameTests::wallAndRoad);
        EngineGameTests.add(reg, "bridge_must_cross_a_gap", WorksGameTests::bridge);
        EngineGameTests.add(reg, "aqueduct_must_carry_running_water", WorksGameTests::aqueduct);
        EngineGameTests.add(reg, "tunnel_and_line_are_surveyed", WorksGameTests::tunnelAndLine);
        EngineGameTests.add(reg, "building_is_any_room_that_serves", WorksGameTests::freeFormRoom);
        EngineGameTests.add(reg, "water_wheel_scales_with_its_stream", WorksGameTests::waterWheel);
        EngineGameTests.add(reg, "windmill_sails_scale", WorksGameTests::sails);
        EngineGameTests.add(reg, "turbine_and_rotor_come_in_sizes", WorksGameTests::scaledMachines);
    }

    private static void fill(GameTestHelper h, int x0, int y0, int z0, int x1, int y1, int z1, BlockState state) {
        for (int x = x0; x <= x1; x++) {
            for (int y = y0; y <= y1; y++) {
                for (int z = z0; z <= z1; z++) {
                    h.setBlock(new BlockPos(x, y, z), state);
                }
            }
        }
    }

    private static void fill(GameTestHelper h, int x0, int y0, int z0, int x1, int y1, int z1, Block block) {
        fill(h, x0, y0, z0, x1, y1, z1, block.defaultBlockState());
    }

    /** A building whose box runs from its cornerstone at (x0, y0, z0) to (x1, y1, z1), and {@code down} below it. */
    private static Building site(GameTestHelper h, BuildingUse use, int x0, int y0, int z0, int x1, int y1, int z1, int down) {
        Building b = EngineGameTests.building(h, new BlockPos(x0, y0, z0), Direction.NORTH, use, SOCIETY);
        b.setExtents(0, x1 - x0, down, y1 - y0, 0, z1 - z0);
        return b;
    }

    private static Assessment assess(GameTestHelper h, Building b, BuildingUse use) {
        b.use = use;
        b.dirty = true;
        return Engineering.assess(h.getLevel(), b);
    }

    private static void worksAreNotItems(GameTestHelper h) {
        TechTree tree = TechTree.get();
        for (String id : new String[]{"fortified_wall", "aqueduct", "paved_road", "stone_bridge", "canal", "sewer_system", "tunnel", "railway",
                "telegraph_line", "high_rise_building", "data_center"}) {
            h.assertTrue(tree.worksById.containsKey(id), id + " is a work to be built");
            h.assertTrue(!tree.itemsById.containsKey(id) && ModContent.item(id) == null, id + " is not a thing anyone can hold");
            BuildingUse use = BuildingUse.byId(id);
            h.assertTrue(use != null && use.work, id + " is a use a building can be given");
            TechTree.FunctionDef f = tree.functionsById.get(tree.worksById.get(id).builtBy());
            h.assertTrue(f.mode() == TechTree.Mode.WORLD && f.outputs().isEmpty() && f.inputs().isEmpty(),
                    f.name() + " is done in the world and makes nothing to carry");
        }
        for (TechTree.StationDef s : tree.stations) {
            if (s.room()) {
                h.assertTrue("room".equals(s.shape()), s.name() + " is a building: it has no plan to copy, only a room to be judged");
            }
        }
        h.assertTrue("wheel".equals(tree.stationsById.get("water_wheel").shape()) && "wheel".equals(tree.stationsById.get("windmill").shape()),
                "wheels are machines that are set down");
        h.succeed();
    }

    private static void wallAndRoad(GameTestHelper h) {
        EngineGameTests.ground(h, 32);
        fill(h, 2, 1, 4, 15, 4, 5, Blocks.STONE_BRICKS);
        Building wall = site(h, BuildingUse.FORTIFIED_WALL, 1, 1, 3, 16, 6, 6, 0);
        Assessment a = assess(h, wall, BuildingUse.FORTIFIED_WALL);
        h.assertTrue(a.functional && a.capacity == 14, "fourteen metres of wall, four high and two thick: " + a.capacity + " " + a.problems);
        // No size is asked of it: a wall half as high and half as thick is a wall still, and its builder's to judge.
        fill(h, 2, 3, 4, 15, 4, 5, Blocks.AIR);
        fill(h, 2, 1, 5, 15, 2, 5, Blocks.AIR);
        a = assess(h, wall, BuildingUse.FORTIFIED_WALL);
        h.assertTrue(a.functional && a.capacity == 14, "two metres high and one thick, it is still a wall: " + a.capacity + " " + a.problems);
        // What can be stepped over is a kerb, and timber is a fence.
        fill(h, 2, 2, 4, 15, 2, 4, Blocks.AIR);
        a = assess(h, wall, BuildingUse.FORTIFIED_WALL);
        h.assertTrue(!a.functional && a.problems.stream().anyMatch(p -> p.contains("No wall")), "one course is no wall: " + a.problems);
        fill(h, 2, 2, 4, 15, 2, 4, Blocks.OAK_PLANKS);
        h.assertTrue(!assess(h, wall, BuildingUse.FORTIFIED_WALL).functional, "timber is no part of a fortified wall");

        fill(h, 2, 0, 10, 27, 0, 11, Blocks.STONE_BRICKS);
        Building road = site(h, BuildingUse.PAVED_ROAD, 1, 1, 9, 28, 3, 12, 1);
        a = assess(h, road, BuildingUse.PAVED_ROAD);
        h.assertTrue(a.functional && a.capacity == 26, "twenty-six metres of paved way: " + a.capacity + " " + a.problems);
        h.assertTrue(!assess(h, road, BuildingUse.ASPHALT_ROAD).functional, "paving stones are not asphalt");
        h.setBlock(14, 0, 10, Blocks.STONE);
        a = assess(h, road, BuildingUse.PAVED_ROAD);
        h.assertTrue(a.functional && a.capacity == 26, "a way that narrows to one metre is a way still: " + a.capacity);
        h.setBlock(14, 0, 11, Blocks.STONE);
        a = assess(h, road, BuildingUse.PAVED_ROAD);
        h.assertTrue(a.functional && a.capacity == 13, "broken across, the survey measures the longer stretch and asks no more: " + a.capacity);
        fill(h, 2, 0, 10, 27, 0, 11, Blocks.STONE);
        a = assess(h, road, BuildingUse.PAVED_ROAD);
        h.assertTrue(!a.functional && a.problems.stream().anyMatch(p -> p.contains("No way is laid")), "bare ground is not a road: " + a.problems);
        EngineGameTests.done(h, wall, road);
    }

    private static void bridge(GameTestHelper h) {
        EngineGameTests.ground(h, 32);
        fill(h, 2, 1, 4, 4, 4, 6, Blocks.STONE_BRICKS);
        fill(h, 13, 1, 4, 15, 4, 6, Blocks.STONE_BRICKS);
        fill(h, 5, 4, 4, 12, 4, 6, Blocks.STONE_BRICKS);
        // An arch ring under the deck: voussoirs stepping out from each abutment.
        for (int i = 0; i < 3; i++) {
            fill(h, 5, 3 - i, 4, 5 + (2 - i) - 1 < 5 ? 5 : 5 + (2 - i) - 1, 3 - i, 6, Blocks.STONE_BRICKS);
            fill(h, 12 - (2 - i) + 1 > 12 ? 12 : 12 - (2 - i) + 1, 3 - i, 4, 12, 3 - i, 6, Blocks.STONE_BRICKS);
        }
        Building b = site(h, BuildingUse.STONE_BRIDGE, 1, 1, 3, 16, 7, 7, 0);
        Assessment a = assess(h, b, BuildingUse.STONE_BRIDGE);
        h.assertTrue(a.capacity >= 4, "the deck between the haunches crosses open air: " + a.capacity + " " + a.problems);
        // Fill the gap with a causeway and nothing is bridged at all.
        fill(h, 5, 1, 4, 12, 3, 6, Blocks.STONE_BRICKS);
        a = assess(h, b, BuildingUse.STONE_BRIDGE);
        h.assertTrue(!a.functional && a.capacity == 0, "a causeway is not a bridge: " + a.capacity);
        // A plain iron deck thrown clean across is a (short) steel bridge's worth of span, and stone it is not.
        fill(h, 5, 1, 4, 12, 3, 6, Blocks.AIR);
        fill(h, 5, 4, 4, 12, 4, 6, Blocks.IRON_BLOCK);
        a = assess(h, b, BuildingUse.STONE_BRIDGE);
        h.assertTrue(!a.functional, "an iron deck is not a stone bridge");
        a = assess(h, b, BuildingUse.STEEL_BRIDGE);
        // No length is asked of it. What limits a span is whether it stands, and a flat deck of solid iron this long does not.
        h.assertTrue(a.capacity == 8 && !a.functional && a.problems.stream().anyMatch(p -> p.contains("would not stand")),
                "eight metres of flat iron deck sags under its own weight: " + a.capacity + " " + a.problems);
        fill(h, 8, 1, 4, 9, 3, 6, Blocks.IRON_BLOCK);
        a = assess(h, b, BuildingUse.STEEL_BRIDGE);
        h.assertTrue(a.capacity == 3 && a.functional, "with a pier under the middle it is two short spans that stand, and that is a bridge: " + a.capacity + " " + a.problems);
        EngineGameTests.done(h, b);
    }

    private static void aqueduct(GameTestHelper h) {
        EngineGameTests.ground(h, 32);
        BlockState running = Blocks.WATER.defaultBlockState().setValue(LiquidBlock.LEVEL, 1);
        fill(h, 2, 4, 11, 27, 4, 13, Blocks.STONE_BRICKS);
        fill(h, 2, 5, 11, 27, 5, 11, Blocks.STONE_BRICKS);
        fill(h, 2, 5, 13, 27, 5, 13, Blocks.STONE_BRICKS);
        h.setBlock(1, 5, 12, Blocks.STONE_BRICKS);
        h.setBlock(28, 5, 12, Blocks.STONE_BRICKS);
        for (int x = 2; x <= 27; x += 5) {
            fill(h, x, 1, 11, x, 3, 13, Blocks.STONE_BRICKS);
        }
        fill(h, 2, 5, 12, 27, 5, 12, running);
        Building b = site(h, BuildingUse.AQUEDUCT, 0, 1, 10, 29, 7, 14, 0);
        Assessment a = assess(h, b, BuildingUse.AQUEDUCT);
        h.assertTrue(a.functional && a.capacity == 26, "a channel on piers with water running in it is an aqueduct: " + a.capacity + " " + a.problems);
        // Water set down all along it stands still: nothing is being carried anywhere.
        fill(h, 2, 5, 12, 27, 5, 12, Blocks.WATER);
        a = assess(h, b, BuildingUse.AQUEDUCT);
        h.assertTrue(!a.functional && a.problems.stream().anyMatch(p -> p.contains("stands still")), "still water is a trough, not an aqueduct: " + a.problems);
        // The same channel laid on a solid bank is a leat, not an aqueduct.
        fill(h, 2, 5, 12, 27, 5, 12, running);
        fill(h, 2, 1, 11, 27, 3, 13, Blocks.STONE_BRICKS);
        a = assess(h, b, BuildingUse.AQUEDUCT);
        h.assertTrue(!a.functional && a.problems.stream().anyMatch(p -> p.contains("clear of the ground")), "nothing is carried over anything: " + a.problems);
        fill(h, 2, 5, 12, 27, 5, 12, Blocks.AIR);
        EngineGameTests.done(h, b);
    }

    private static void tunnelAndLine(GameTestHelper h) {
        // A hill of natural stone with a bore through it, 2 wide and 2 high, lined overhead in brick.
        fill(h, 2, 0, 2, 29, 6, 9, Blocks.STONE);
        fill(h, 2, 1, 5, 29, 2, 6, Blocks.AIR);
        fill(h, 2, 3, 5, 29, 3, 6, Blocks.BRICKS);
        Building bore = site(h, BuildingUse.TUNNEL, 2, 1, 3, 29, 6, 8, 1);
        h.setBlock(2, 1, 3, Blocks.STONE); // the cornerstone's place is taken back by the rock for the survey's sake
        Assessment a = assess(h, bore, BuildingUse.TUNNEL);
        h.assertTrue(a.functional && a.capacity == 28, "a lined bore under the hill is a tunnel: " + a.capacity + " " + a.problems);
        fill(h, 10, 3, 5, 12, 3, 6, Blocks.STONE);
        a = assess(h, bore, BuildingUse.TUNNEL);
        h.assertTrue(a.functional && a.capacity == 17, "where the rock is bare overhead the lined bore ends, and the longer stretch is measured: " + a.capacity);
        // The same passage as an open cutting is not a tunnel however well it is roofed.
        fill(h, 2, 3, 5, 29, 3, 6, Blocks.BRICKS);
        fill(h, 2, 4, 2, 29, 6, 9, Blocks.AIR);
        h.assertTrue(!assess(h, bore, BuildingUse.TUNNEL).functional, "a roofed cutting is not driven under anything");

        // A wire strung on posts, out along one row and back along the next.
        Block wire = BuiltInRegistries.BLOCK.getValue(Identifier.fromNamespaceAndPath(spawn_9b5fbb9.MODID, "power_cable"));
        EngineGameTests.ground(h, 32);
        fill(h, 2, 5, 14, 27, 5, 14, wire);
        fill(h, 2, 5, 16, 27, 5, 16, wire);
        h.setBlock(27, 5, 15, wire);
        for (int x = 2; x <= 27; x += 5) {
            fill(h, x, 1, 14, x, 4, 14, Blocks.OAK_FENCE);
            fill(h, x, 1, 16, x, 4, 16, Blocks.OAK_FENCE);
        }
        Building wires = site(h, BuildingUse.TELEGRAPH_LINE, 1, 1, 13, 28, 6, 17, 0);
        a = assess(h, wires, BuildingUse.TELEGRAPH_LINE);
        h.assertTrue(a.functional && a.capacity == 53, "wire strung clear of the ground is a telegraph line: " + a.capacity + " " + a.problems);
        h.assertTrue(Works.near(h.getLevel(), "telegraph_line", new AABB(h.absolutePos(new BlockPos(10, 1, 20))), 12),
                "and it is there for the theory that needs one to study");
        h.setBlock(27, 5, 15, Blocks.AIR);
        a = assess(h, wires, BuildingUse.TELEGRAPH_LINE);
        h.assertTrue(a.functional && a.capacity == 26, "cut, it is a shorter line, and a line still: " + a.capacity);
        // Wire left lying on the ground carries nothing anywhere.
        fill(h, 2, 1, 14, 27, 5, 16, Blocks.AIR);
        fill(h, 2, 1, 14, 27, 1, 14, wire);
        a = assess(h, wires, BuildingUse.TELEGRAPH_LINE);
        h.assertTrue(!a.functional && a.problems.stream().anyMatch(p -> p.contains("lies on the ground")), "wire on the ground is not a line: " + a.problems);
        h.assertTrue(!Works.near(h.getLevel(), "telegraph_line", new AABB(h.absolutePos(new BlockPos(10, 1, 20))), 12), "and is evidence of nothing");
        EngineGameTests.done(h, bore, wires);
    }

    private static StationBlockEntity station(GameTestHelper h, String id, int x, int y, int z) {
        h.setBlock(new BlockPos(x, y, z), ModContent.STATION_BLOCKS.get(id).get().defaultBlockState().setValue(StationBlock.FACING, Direction.NORTH));
        return (StationBlockEntity) h.getLevel().getBlockEntity(h.absolutePos(new BlockPos(x, y, z)));
    }

    private static void door(GameTestHelper h, int x, int y, int z, Block door) {
        h.setBlock(new BlockPos(x, y, z), door.defaultBlockState().setValue(DoorBlock.HALF, DoubleBlockHalf.LOWER));
        h.setBlock(new BlockPos(x, y + 1, z), door.defaultBlockState().setValue(DoorBlock.HALF, DoubleBlockHalf.UPPER));
    }

    private static void freeFormRoom(GameTestHelper h) {
        EngineGameTests.ground(h, 16);
        // An L-shaped house: nobody's plan but its builder's. Thirty-six square metres of floor under three of headroom.
        fill(h, 1, 1, 1, 8, 5, 10, Blocks.OAK_PLANKS);
        fill(h, 2, 2, 2, 7, 4, 5, Blocks.AIR);
        fill(h, 2, 2, 6, 4, 4, 9, Blocks.AIR);
        fill(h, 5, 1, 6, 8, 5, 10, Blocks.AIR);
        fill(h, 5, 1, 6, 5, 5, 10, Blocks.OAK_PLANKS);
        fill(h, 5, 1, 6, 8, 5, 6, Blocks.OAK_PLANKS);
        StationBlockEntity be = station(h, "infirmary", 1, 2, 3);
        be.revalidateNow();
        h.assertTrue(!be.isFormed() && be.formation().problem().contains("no door"), "a room with no way in is not a building: " + be.formation().problem());
        door(h, 8, 2, 3, Blocks.OAK_DOOR);
        be.revalidateNow();
        h.assertTrue(be.isFormed(), "any room that is closed in, floored and big enough is an infirmary: " + be.formation().problem());
        h.assertTrue(be.formation().holds(new AABB(h.absolutePos(new BlockPos(3, 2, 8)))) && !be.formation().holds(new AABB(h.absolutePos(new BlockPos(7, 2, 8)))),
                "what stands in the room is in it; what stands in the angle outside is not");
        h.setBlock(3, 5, 8, Blocks.AIR);
        be.revalidateNow();
        h.assertTrue(!be.isFormed() && be.formation().problem().contains("open to the sky"), "a hole in the roof: " + be.formation().problem());
        h.setBlock(3, 5, 8, Blocks.OAK_PLANKS);
        h.setBlock(3, 1, 8, Blocks.DIRT);
        be.revalidateNow();
        h.assertTrue(!be.isFormed() && be.formation().problem().contains("bare ground"), "an earth floor: " + be.formation().problem());
        h.setBlock(3, 1, 8, Blocks.OAK_PLANKS);
        // Wall most of it off and what is left is too small.
        fill(h, 2, 2, 4, 7, 4, 4, Blocks.OAK_PLANKS);
        be.revalidateNow();
        h.assertTrue(!be.isFormed() && be.formation().problem().contains("square metres of floor"), "a closet is not an infirmary: " + be.formation().problem());
        // A cleanroom of the same shape: timber will not do for its walls, and its air must be filtered.
        fill(h, 2, 2, 4, 7, 4, 4, Blocks.AIR);
        h.setBlock(1, 2, 3, Blocks.OAK_PLANKS);
        Block panel = BuiltInRegistries.BLOCK.getValue(Identifier.fromNamespaceAndPath(spawn_9b5fbb9.MODID, "cleanroom_panel"));
        StationBlockEntity clean = station(h, "cleanroom", 1, 2, 4);
        clean.revalidateNow();
        h.assertTrue(!clean.isFormed() && clean.formation().problem().contains("cleanable"), "a timber room is not a cleanroom: " + clean.formation().problem());
        h.succeed();
    }

    private static void waterWheel(GameTestHelper h) {
        EngineGameTests.ground(h, 32);
        ServerLevel level = h.getLevel();
        BlockState running = Blocks.WATER.defaultBlockState().setValue(LiquidBlock.LEVEL, 1);
        // A brook: one metre wide and one deep, between built banks.
        fill(h, 2, 1, 9, 27, 1, 9, Blocks.STONE_BRICKS);
        fill(h, 2, 1, 11, 27, 1, 11, Blocks.STONE_BRICKS);
        fill(h, 2, 1, 10, 27, 1, 10, running);
        StationBlockEntity be = station(h, "water_wheel", 14, 3, 10);
        h.assertTrue(be.isWheel() && be.wheelDiameter() == 3, "a wheel is set down at its smallest");
        h.assertTrue(be.raiseWheel() == null, "there is room for it");
        int arms = 0;
        for (Wheel.Cell c : Wheel.cells(be.getBlockPos(), Direction.NORTH, 3, 1)) {
            if (level.getBlockState(c.pos()).is(Wheel.timber())) {
                arms++;
            }
        }
        h.assertTrue(arms == 8 && !be.isFormed() && be.formation().problem().contains("does not reach the water"),
                "a three-metre wheel on an axle two metres up stands clear of the brook: " + arms + " " + be.formation().problem());
        int[] cost = new int[1];
        h.assertTrue(be.resizeWheel(1, 1, cost) == null && cost[0] == 8 && be.wheelDiameter() == 5, "eight more timbers make it five metres: " + cost[0]);
        h.assertTrue(be.isFormed() && Math.abs(be.powerKw() - 9.81 * 0.5 * 0.15) < 1e-6, "its floats dip, and the brook gives it three quarters of a kilowatt: " + be.powerKw() + " " + be.wheelLine());
        h.assertTrue(be.providePower(0.5, true) && !be.providePower(0.5, true), "which drives a pair of stones and nothing more");
        // The same wheel where the water is six metres wide: it takes what passes its floats, and the river has more.
        fill(h, 2, 1, 11, 27, 1, 11, running);
        fill(h, 2, 1, 12, 27, 1, 15, running);
        fill(h, 2, 1, 16, 27, 1, 16, Blocks.STONE_BRICKS);
        be.revalidateNow();
        double narrow = be.powerKw();
        h.assertTrue(Math.abs(narrow - 9.81 * 2.5 * 0.15) < 1e-6 && be.wheelLine().contains("what its floats take"), "in a river a narrow wheel is the limit: " + be.wheelLine());
        // Broader, it takes more of the river.
        h.assertTrue(be.resizeWheel(1, 2, cost) == null && cost[0] == 17, "a second face and the axle between: " + cost[0]);
        h.assertTrue(Math.abs(be.powerKw() - 9.81 * 3.0 * 0.15) < 1e-6 && be.wheelLine().contains("all the stream gives"), "and now the river is the limit: " + be.wheelLine());
        // A fall across the wheel is worth far more than the current.
        fill(h, 17, 2, 10, 27, 2, 15, running);
        be.revalidateNow();
        h.assertTrue(Math.abs(be.powerKw() - 9.81 * 3.0 * (0.65 + 0.15)) < 1e-6, "a metre of fall: " + be.wheelLine());
        fill(h, 17, 2, 10, 27, 2, 15, Blocks.AIR);
        // Still water turns nothing.
        fill(h, 2, 1, 10, 27, 1, 15, Blocks.WATER);
        be.revalidateNow();
        h.assertTrue(!be.isFormed() && be.formation().problem().contains("still water"), "a pond: " + be.formation().problem());
        // There is no room for a seven-metre wheel on this axle: the bed is in the way.
        fill(h, 2, 1, 10, 27, 1, 15, running);
        String why = be.resizeWheel(2, 2, cost);
        h.assertTrue(why != null && why.contains("no room") && be.wheelDiameter() == 5, "a bigger wheel needs a higher axle or a deeper pit: " + why);
        // Taking the hub away takes the wheel with it.
        BlockPos hub = be.getBlockPos();
        level.destroyBlock(hub, false);
        for (Wheel.Cell c : Wheel.cells(hub, Direction.NORTH, 5, 2)) {
            h.assertTrue(!level.getBlockState(c.pos()).is(Wheel.timber()), "no arm is left standing");
        }
        fill(h, 2, 1, 10, 27, 1, 15, Blocks.AIR);
        h.succeed();
    }

    private static void sails(GameTestHelper h) {
        EngineGameTests.ground(h, 32);
        // A mill of the builder's own: here just a post, with the hub at its head well above the ground.
        fill(h, 16, 1, 17, 16, 13, 17, Blocks.OAK_LOG);
        StationBlockEntity be = station(h, "windmill", 16, 14, 16);
        h.assertTrue(be.raiseWheel() == null && be.wheelDiameter() == 5, "sails are set at five metres");
        if (!be.isFormed()) {
            // The plot may stand below the height the wind is reckoned to blow at; then that is all that is wrong.
            h.assertTrue(be.formation().problem().contains("out of the wind"), "only the wind is wanting: " + be.formation().problem());
            h.succeed();
            return;
        }
        double small = be.powerKw();
        int[] cost = new int[1];
        h.assertTrue(be.resizeWheel(2, 1, cost) == null && be.wheelDiameter() == 9 && cost[0] == 16, "sixteen timbers more make nine metres: " + cost[0]);
        h.assertTrue(be.isFormed() && Math.abs(be.powerKw() / small - 81.0 / 25.0) < 0.01, "and they catch as much more wind as the area they sweep: " + small + " -> " + be.powerKw());
        h.assertTrue(be.resizeWheel(2, 2, cost) != null, "sails are not made broader");
        // Something set close before them takes their wind.
        fill(h, 14, 12, 14, 18, 16, 14, Blocks.STONE_BRICKS);
        be.revalidateNow();
        h.assertTrue(!be.isFormed() && be.formation().problem().contains("dead air"), "a wall before the sails: " + be.formation().problem());
        h.succeed();
    }

    private static void scaledMachines(GameTestHelper h) {
        EngineGameTests.ground(h, 32);
        ServerLevel level = h.getLevel();
        ScaledMachineBlock rotor = (ScaledMachineBlock) BuiltInRegistries.BLOCK.getValue(Identifier.fromNamespaceAndPath(spawn_9b5fbb9.MODID, "wind_rotor"));
        BlockPos hub = h.absolutePos(new BlockPos(16, 12, 16));
        level.setBlock(hub, rotor.defaultBlockState(), 3);
        BlockState state = level.getBlockState(hub);
        h.assertTrue(rotor.whole(level, hub, state) && rotor.size(state).cells() == 81, "a rotor is set down nine metres across");
        h.setBlock(22, 12, 16, Blocks.STONE);
        String why = rotor.grow(level, hub, state);
        h.assertTrue(why != null && rotor.scale(level.getBlockState(hub)) == 0 && rotor.whole(level, hub, level.getBlockState(hub)), "it cannot grow into what stands beside it: " + why);
        h.setBlock(22, 12, 16, Blocks.AIR);
        h.assertTrue(rotor.grow(level, hub, level.getBlockState(hub)) == null, "with clear air it is made larger where it stands");
        state = level.getBlockState(hub);
        h.assertTrue(rotor.whole(level, hub, state) && rotor.size(state).cells() == 169 && rotor.works(rotor.scale(state)) == 2,
                "thirteen metres across, built from two rotors' works");
        h.assertTrue(rotor.grow(level, hub, state) != null, "and no larger is made");
        h.assertTrue(rotor.shrink(level, hub, state) == null && rotor.whole(level, hub, level.getBlockState(hub)) && rotor.size(level.getBlockState(hub)).cells() == 81,
                "taken down a size it is the nine-metre rotor again");
        int left = 0;
        for (BlockPos at : MachineBlock.class.cast(rotor).cells(hub, state)) {
            if (level.getBlockState(at).is(rotor)) {
                left++;
            }
        }
        h.assertTrue(left == 81, "nothing of the larger disc is left hanging: " + left);
        level.destroyBlock(hub.above(4), false);
        h.assertTrue(level.getBlockState(hub).isAir(), "take a blade away and the rotor comes down");

        ScaledMachineBlock turbine = (ScaledMachineBlock) BuiltInRegistries.BLOCK.getValue(Identifier.fromNamespaceAndPath(spawn_9b5fbb9.MODID, "francis_turbine"));
        BlockPos foot = h.absolutePos(new BlockPos(6, 1, 6));
        level.setBlock(foot, turbine.defaultBlockState(), 3);
        h.assertTrue(Hydro.runnerFlow(turbine, level.getBlockState(foot)) == 2.0, "a two-metre runner passes two cubic metres a second");
        h.assertTrue(turbine.grow(level, foot, level.getBlockState(foot)) == null && turbine.whole(level, foot, level.getBlockState(foot)), "it too is made larger");
        h.assertTrue(Hydro.runnerFlow(turbine, level.getBlockState(foot)) == 4.5 && turbine.works(1) == 3, "three metres across it passes four and a half, and costs three");
        h.assertTrue(Requirements.demand(TechTree.get().stationsById.get("rolling_mill")) > Requirements.demand(TechTree.get().stationsById.get("engine_lathe")),
                "and what is driven takes power in proportion");
        h.succeed();
    }
}
