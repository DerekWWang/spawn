package dev.qube.spawn_9b5fbb9.industry;

import dev.qube.spawn_9b5fbb9.content.WorkstationEntity;
import dev.qube.spawn_9b5fbb9.jobs.Jobs;
import dev.qube.spawn_9b5fbb9.knowledge.KnowledgeData;
import dev.qube.spawn_9b5fbb9.registry.ModContent;
import dev.qube.spawn_9b5fbb9.station.StationBlock;
import dev.qube.spawn_9b5fbb9.station.StationBlockEntity;
import dev.qube.spawn_9b5fbb9.station.SurvivalStations;
import dev.qube.spawn_9b5fbb9.survival.SurvivalApi;
import dev.qube.spawn_9b5fbb9.techtree.TechTree;
import net.minecraft.core.BlockPos;
import net.minecraft.core.Direction;
import net.minecraft.gametest.framework.GameTestHelper;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.Items;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.Blocks;
import net.minecraft.world.phys.Vec3;

/** The work board: stations are tracked, jobs are posted to them, and each is given to a free hand who can do it. */
public final class JobsGameTests {
    private JobsGameTests() {
    }

    private static void fill(GameTestHelper h, int x0, int y0, int z0, int x1, int y1, int z1, Block block) {
        for (int x = x0; x <= x1; x++) {
            for (int y = y0; y <= y1; y++) {
                for (int z = z0; z <= z1; z++) {
                    h.setBlock(new BlockPos(x, y, z), block);
                }
            }
        }
    }

    private static void stand(GameTestHelper h, LivingEntity actor, int x, int y, int z) {
        Vec3 at = Vec3.atBottomCenterOf(h.absolutePos(new BlockPos(x, y, z)));
        actor.snapTo(at.x, at.y, at.z, 0, 0);
    }

    /** A job at a survival workstation goes to a free hand, begins when they stand at it, and is counted when it is done. */
    public static void workstationJob(GameTestHelper h) {
        IndustrialGameTests.floor(h);
        ServerLevel level = h.getLevel();
        String society = "test:jobs_kiln";
        BlockPos kiln = new BlockPos(3, 2, 3);
        h.setBlock(kiln, SurvivalStations.block("kiln"));
        BlockPos at = h.absolutePos(kiln);
        WorkstationEntity ws = (WorkstationEntity) level.getBlockEntity(at);
        Jobs.Station seen = Jobs.read(level, at);
        h.assertTrue(seen != null && seen.kind().equals("workstation") && seen.type().equals("kiln") && Jobs.makes(seen).contains("charcoal"),
                "a kiln is somewhere things are made, and charcoal is one of them");
        h.assertTrue(!Jobs.post(level, society, "tester", at, "rolled_plate", 1).success(), "a kiln is not asked for what it does not make");
        h.assertTrue(Jobs.read(level, at.above(3)) == null && !Jobs.post(level, society, "tester", at.above(3), "charcoal", 1).success(), "nor is thin air");
        var posted = Jobs.post(level, society, "tester", at, "charcoal", 1);
        h.assertTrue(posted.success(), posted.message());
        Jobs.Job first = Jobs.board(level.getServer()).jobs.stream().filter(j -> j.society.equals(society)).findFirst().orElseThrow();
        Jobs.post(level, society, "tester", at, "charcoal", 1);
        Jobs.Job second = Jobs.board(level.getServer()).jobs.stream().filter(j -> j.society.equals(society) && j != first).findFirst().orElseThrow();
        Jobs.tick(level);
        h.assertTrue(first.workers.isEmpty() && first.note.contains("nobody free"), "with nobody at the board's disposal the job waits: " + first.note);
        LivingEntity burner = IndustrialGameTests.worker(h, 12, 12, null, 0);
        Jobs.enlist(level.getServer(), burner, society);
        Jobs.tick(level);
        h.assertTrue(first.status.equals(Jobs.ASSIGNED) && Jobs.of(level.getServer(), burner) == first, "it is given to the free hand: " + first.status + " " + first.note);
        h.assertTrue(second.workers.isEmpty() && second.note.contains("waits its turn"), "and the next waits its turn at the same kiln: " + second.note);
        Jobs.tick(level);
        h.assertTrue(first.status.equals(Jobs.ASSIGNED) && ws.input.isEmpty(), "nothing begins while the hand is across the yard");
        stand(h, burner, 3, 2, 5);
        Jobs.tick(level);
        h.assertTrue(first.status.equals(Jobs.WORKING) && !first.running && !first.note.isEmpty(), "at the kiln with no wood in hand, the job says what is wanting: " + first.note);
        burner.setItemInHand(InteractionHand.MAIN_HAND, new ItemStack(Items.OAK_LOG, 4));
        Jobs.tick(level);
        h.assertTrue(first.running && !ws.input.isEmpty() && first.note.isEmpty(), "with four logs the burn is begun for them: " + first.note);
        long now = SurvivalApi.calendar(level);
        ws.advance(level, now + 30000);
        ws.advance(level, now + 60000);
        Jobs.tick(level);
        h.assertTrue(first.status.equals(Jobs.DONE) && first.done == 1 && ws.output.isEmpty() && Jobs.of(level.getServer(), burner) == null,
                "when the charcoal is drawn the job is done and the burner is free: " + first.status + " " + first.done + " " + first.note);
        Jobs.tick(level);
        h.assertTrue(Jobs.of(level.getServer(), burner) == second, "and takes the next");
        h.assertTrue(Jobs.cancel(level, society, second.id).success() && Jobs.of(level.getServer(), burner) == null, "a cancelled job lets its hand go");
        Jobs.enlist(level.getServer(), burner, null);
        burner.discard();
        h.succeed();
    }

    /** Work is given only to someone who can do it; a gang job then draws labourers to make up its number. */
    public static void ableHandsOnly(GameTestHelper h) {
        IndustrialGameTests.floor(h);
        ServerLevel level = h.getLevel();
        String society = "test:jobs_yard";
        WorksEntity yard = IndustrialGameTests.works(h, "assembly_yard", 8, 8);
        BlockPos at = yard.getBlockPos();
        Industry.Recipe recipe = Industry.RECIPES.get("francis_turbine");
        h.assertTrue(recipe != null && recipe.skill() != null && recipe.minimumSkill() > 0, "a turbine asks a skill of whoever builds it");
        h.assertTrue(Jobs.post(level, society, "tester", at, "francis_turbine", 2).success(), "a works takes a job");
        Jobs.Job job = Jobs.board(level.getServer()).jobs.stream().filter(j -> j.society.equals(society)).findFirst().orElseThrow();
        LivingEntity labourer = IndustrialGameTests.worker(h, 6, 8, null, 0);
        Jobs.enlist(level.getServer(), labourer, society);
        Jobs.tick(level);
        h.assertTrue(job.workers.isEmpty() && job.note.contains("asks"), "a labourer is not sent to lead what he cannot do: " + job.note);
        LivingEntity stranger = IndustrialGameTests.worker(h, 7, 10, recipe.skill(), recipe.minimumSkill() + 2);
        Jobs.enlist(level.getServer(), stranger, "test:someone_else");
        Jobs.tick(level);
        h.assertTrue(job.workers.isEmpty(), "nor is another society's man, however able");
        LivingEntity fitter = IndustrialGameTests.worker(h, 10, 8, recipe.skill(), recipe.minimumSkill() + 2);
        Jobs.enlist(level.getServer(), fitter, society);
        Jobs.tick(level);
        h.assertTrue(job.workers.size() == 1 && Jobs.of(level.getServer(), fitter) == job, "the fitter is: " + job.note);
        Jobs.tick(level);
        h.assertTrue(job.status.equals(Jobs.WORKING) && yard.recipe.equals("francis_turbine") && yard.workers.contains(fitter.getStringUUID()),
                "standing at the yard, the fitter is set to the job: " + job.status + " " + yard.recipe + " " + job.note);
        yard.advance(level, SurvivalApi.calendar(level) + 20);
        Jobs.tick(level);
        if (yard.shortHanded > 0) {
            h.assertTrue(job.workers.contains(labourer.getStringUUID()), "the gang is short, and the labourer is sent to make up its number: " + job.note);
        }
        h.assertTrue(Jobs.cancel(level, society, job.id).success() && !fitter.getPersistentData().contains("survivalWorksPos"),
                "cancelling the job stands the fitter down from the works");
        for (LivingEntity e : new LivingEntity[]{labourer, stranger, fitter}) {
            Jobs.enlist(level.getServer(), e, null);
            e.discard();
        }
        h.succeed();
    }

    /** A tech-tree station takes jobs for what its society knows how to do there. */
    public static void stationJob(GameTestHelper h) {
        IndustrialGameTests.floor(h);
        ServerLevel level = h.getLevel();
        String society = "test:jobs_hearth";
        BlockPos c = new BlockPos(6, 2, 6);
        h.setBlock(c, ModContent.STATION_BLOCKS.get("hearth").get().defaultBlockState().setValue(StationBlock.FACING, Direction.NORTH));
        for (int dx = -1; dx <= 1; dx++) {
            for (int dz = -1; dz <= 1; dz++) {
                if (dx != 0 || dz != 0) {
                    h.setBlock(c.offset(dx, 0, dz), Blocks.COBBLESTONE);
                }
            }
        }
        BlockPos at = h.absolutePos(c);
        StationBlockEntity hearth = (StationBlockEntity) level.getBlockEntity(at);
        hearth.revalidateNow();
        h.assertTrue(hearth.isFormed(), "the hearth stands: " + hearth.formation().problem());
        String craft = TechTree.get().stationsById.get("hearth").hosts().get(0);
        h.assertTrue(!Jobs.post(level, society, "tester", at, craft, 1).success(), "a society cannot post what it does not know how to do");
        KnowledgeData.get(level.getServer()).grant(society, craft);
        h.assertTrue(Jobs.post(level, society, "tester", at, craft, 3).success(), "once it knows the craft it can");
        Jobs.Job job = Jobs.board(level.getServer()).jobs.stream().filter(j -> j.society.equals(society)).findFirst().orElseThrow();
        LivingEntity cook = IndustrialGameTests.worker(h, 6, 9, null, 0);
        Jobs.enlist(level.getServer(), cook, society);
        Jobs.tick(level);
        Jobs.tick(level);
        h.assertTrue(job.status.equals(Jobs.WORKING) && hearth.selectedDef() != null && hearth.selectedDef().id().equals(craft) && hearth.operator().equals(society),
                "the hearth is set to the job for the society that posted it: " + job.status + " " + job.note);
        h.assertTrue(job.done == 0 && job.wanted == 3, "and nothing is counted until the hearth turns it out");
        // Take the hearth away and the job goes with it.
        h.setBlock(c, Blocks.AIR);
        Jobs.seen(level, at);
        Jobs.tick(level);
        h.assertTrue(job.status.equals(Jobs.CANCELLED) && Jobs.of(level.getServer(), cook) == null, "a job dies with its station: " + job.status);
        Jobs.enlist(level.getServer(), cook, null);
        cook.discard();
        h.succeed();
    }

    private static StationBlockEntity station(GameTestHelper h, String id, int x, int y, int z) {
        h.setBlock(new BlockPos(x, y, z), ModContent.STATION_BLOCKS.get(id).get().defaultBlockState().setValue(StationBlock.FACING, Direction.NORTH));
        return (StationBlockEntity) h.getLevel().getBlockEntity(h.absolutePos(new BlockPos(x, y, z)));
    }

    /** A furnace and a process plant are whatever their builder raises: judged by the hollow and the plant, not by a plan. */
    public static void furnaceAndPlantAreFreeForm(GameTestHelper h) {
        IndustrialGameTests.floor(h);
        // A block of brickwork with an L-shaped hollow in it: three cells to the course, four courses, open above.
        fill(h, 2, 2, 2, 8, 6, 8, Blocks.BRICKS);
        for (int y = 3; y <= 6; y++) {
            h.setBlock(4, y, 4, Blocks.AIR);
            h.setBlock(5, y, 4, Blocks.AIR);
            h.setBlock(4, y, 5, Blocks.AIR);
        }
        StationBlockEntity furnace = station(h, "smelting_furnace", 3, 3, 4);
        furnace.revalidateNow();
        h.assertTrue(furnace.isFormed() && furnace.formation().batch() == 1, "an L-shaped hollow lined all round is a furnace: " + furnace.formation().problem());
        // Opened out to three by three it holds enough for two charges.
        fill(h, 4, 3, 4, 6, 6, 6, Blocks.AIR);
        furnace.revalidateNow();
        h.assertTrue(furnace.isFormed() && furnace.formation().batch() == 2, "a bigger hollow works two charges: " + furnace.formation().problem());
        h.setBlock(7, 4, 5, Blocks.DIRT);
        furnace.revalidateNow();
        h.assertTrue(!furnace.isFormed() && furnace.formation().problem().contains("lining must be"), "earth in the lining: " + furnace.formation().problem());
        h.setBlock(7, 4, 5, Blocks.BRICKS);
        h.setBlock(5, 2, 5, Blocks.DIRT);
        furnace.revalidateNow();
        h.assertTrue(!furnace.isFormed() && furnace.formation().problem().contains("hearth"), "earth in the hearth: " + furnace.formation().problem());
        h.setBlock(5, 2, 5, Blocks.BRICKS);
        fill(h, 4, 7, 4, 6, 7, 6, Blocks.BRICKS);
        furnace.revalidateNow();
        h.assertTrue(!furnace.isFormed() && furnace.formation().problem().contains("closed over"), "roofed, it cannot be charged: " + furnace.formation().problem());
        fill(h, 2, 2, 2, 8, 7, 8, Blocks.AIR);

        // Plant in no particular shape: a mass of vessels and one column above it.
        Block steel = ModContent.SIMPLE_BLOCKS.get("steel_casing").get();
        fill(h, 2, 2, 2, 9, 7, 9, steel);
        fill(h, 5, 8, 5, 5, 10, 5, steel);
        StationBlockEntity plant = station(h, "chemical_plant", 1, 2, 5);
        plant.revalidateNow();
        h.assertTrue(plant.isFormed(), "plant of any arrangement, enough of it and high enough, is a chemical plant: " + plant.formation().problem());
        fill(h, 5, 8, 5, 5, 10, 5, Blocks.AIR);
        plant.revalidateNow();
        h.assertTrue(!plant.isFormed() && plant.formation().problem().contains("6 m high"), "without its column it is too low: " + plant.formation().problem());
        h.succeed();
    }
}
