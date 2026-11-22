package dev.qube.spawn_9b5fbb9.controllers;

import dev.qube.spawn_9b5fbb9.content.SurvivalContent;
import dev.qube.spawn_9b5fbb9.survival.*;
import dev.qube.spawn_9b5fbb9.survival.SkillSet.Skill;
import net.minecraft.core.*;
import net.minecraft.gametest.framework.GameTestHelper;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.item.*;
import net.minecraft.world.level.block.*;
import net.minecraft.world.phys.*;
import net.neoforged.neoforge.common.NeoForge;
import net.neoforged.neoforge.event.entity.player.*;

public final class NativeForageGameTests {
    private static PlayerInteractEvent.LeftClickBlock click(Player actor,BlockPos pos){var event=new PlayerInteractEvent.LeftClickBlock(actor,pos,Direction.UP,PlayerInteractEvent.LeftClickBlock.Action.START);NeoForge.EVENT_BUS.post(event);return event;}
    private static void work(Player actor){for(int i=0;i<250&&WorldActions.inspectJob(actor).get("active").getAsBoolean();i++){actor.tickCount++;WorldActions.tick(actor);}}
    private static int drops(GameTestHelper h,BlockPos pos,Item item){return h.getLevel().getEntitiesOfClass(net.minecraft.world.entity.item.ItemEntity.class,new AABB(pos).inflate(2),e->e.getItem().is(item)).stream().mapToInt(e->e.getItem().getCount()).sum();}
    public static void leftGather(GameTestHelper h){
        var actor=h.makeMockPlayer(net.minecraft.world.level.GameType.SURVIVAL);var pos=h.absolutePos(new BlockPos(2,2,1));actor.setPos(Vec3.atBottomCenterOf(pos.west()));h.getLevel().setBlock(pos.below(),Blocks.DIRT.defaultBlockState(),3);h.getLevel().setBlock(pos,SurvivalContent.LOOSE_STONES.get().defaultBlockState(),3);
        var speed=new PlayerEvent.BreakSpeed(actor,h.getLevel().getBlockState(pos),1,pos);NeoForge.EVENT_BUS.post(speed);h.assertTrue(speed.getNewSpeed()==0,"A patch is picked up, not broken: vanilla breaking has no hold on it");
        var event=click(actor,pos);if(!event.isCanceled())h.getLevel().destroyBlock(pos,true,actor);
        h.assertTrue(event.isCanceled()&&!WorldActions.inspectJob(actor).get("active").getAsBoolean()&&h.getLevel().isEmptyBlock(pos),"A stone is picked up at once: no job, no timer, and the patch is gone");
        h.assertTrue(drops(h,pos,SurvivalContent.item("loose_stone"))==0&&actor.getInventory().countItem(SurvivalContent.item("loose_stone"))==3&&SurvivalApi.state(actor).skills.experience(Skill.FORAGING)==3.5,"What is gathered goes into the pack, three stones to a patch, with one practice award: "+SurvivalApi.state(actor).skills.experience(Skill.FORAGING));
        var other=pos.south(2);h.getLevel().setBlock(other.below(),Blocks.DIRT.defaultBlockState(),3);h.getLevel().setBlock(other,SurvivalContent.WILD_PLANTS.get().defaultBlockState(),3);actor.setItemInHand(InteractionHand.MAIN_HAND,new ItemStack(Items.OAK_LOG));h.assertTrue(WorldActions.craft(actor,"minecraft:oak_planks").success(),"Competing actual handcraft fixture must reserve a real log");h.assertTrue(click(actor,other).isCanceled()&&WorldActions.inspectJob(actor).get("operation").getAsString().equals("craft")&&h.getLevel().getBlockState(other).is(SurvivalContent.WILD_PLANTS.get()),"Native wild-plant breaking cannot run beside an existing manual job");WorldActions.cancel(actor,"Test cleanup");h.succeed();
    }
    /** Bast comes off with the bark, once. A click that strips nothing gives nothing, and a peeled log has no more. */
    public static void bastOnce(GameTestHelper h){
        var actor=h.makeMockPlayer(net.minecraft.world.level.GameType.SURVIVAL);var level=h.getLevel();var at=h.absolutePos(new BlockPos(2,2,2));actor.setPos(Vec3.atBottomCenterOf(at.west(4)));
        level.setBlock(at,Blocks.OAK_LOG.defaultBlockState(),3);actor.setItemInHand(InteractionHand.MAIN_HAND,new ItemStack(Items.STONE_AXE));
        var fibre=SurvivalContent.item("plant_fiber");
        Runnable click=()->NeoForge.EVENT_BUS.post(new PlayerInteractEvent.RightClickBlock(actor,InteractionHand.MAIN_HAND,at,new net.minecraft.world.phys.BlockHitResult(Vec3.atCenterOf(at),Direction.UP,at,false)));
        java.util.function.IntSupplier got=()->drops(h,at,fibre)+actor.getInventory().countItem(fibre);
        // The axe is laid on the log but the bark stays (the other hand's shield went up instead, say).
        click.run();click.run();
        h.runAfterDelay(2,()->{
            h.assertTrue(got.getAsInt()==0,"An axe that strips nothing peels nothing: "+got.getAsInt());
            click.run();level.setBlock(at,Blocks.STRIPPED_OAK_LOG.defaultBlockState(),3);
            h.runAfterDelay(2,()->{
                h.assertTrue(got.getAsInt()==2,"The bark comes off and its bast with it: "+got.getAsInt());
                click.run();
                h.runAfterDelay(2,()->{h.assertTrue(got.getAsInt()==2,"A peeled log has no more bast: "+got.getAsInt());h.succeed();});
            });
        });
    }
    /** The standing country gives to a bare hand: sticks from a crown, fibre from grass, fern and vine, both halves of a tall plant at once. */
    public static void standingPlants(GameTestHelper h){
        var actor=h.makeMockPlayer(net.minecraft.world.level.GameType.SURVIVAL);var level=h.getLevel();var at=h.absolutePos(new BlockPos(2,2,1));actor.setPos(Vec3.atBottomCenterOf(at.west()));
        for(int i=0;i<4;i++)level.setBlock(at.offset(0,-1,i),Blocks.GRASS_BLOCK.defaultBlockState(),3);
        level.setBlock(at,Blocks.OAK_LEAVES.defaultBlockState().setValue(net.minecraft.world.level.block.LeavesBlock.PERSISTENT,true),3);
        level.setBlock(at.south(),Blocks.FERN.defaultBlockState(),3);
        level.setBlock(at.south(2),Blocks.TALL_GRASS.defaultBlockState().setValue(net.minecraft.world.level.block.DoublePlantBlock.HALF,net.minecraft.world.level.block.state.properties.DoubleBlockHalf.LOWER),3);
        level.setBlock(at.south(2).above(),Blocks.TALL_GRASS.defaultBlockState().setValue(net.minecraft.world.level.block.DoublePlantBlock.HALF,net.minecraft.world.level.block.state.properties.DoubleBlockHalf.UPPER),3);
        level.setBlock(at.south(3),Blocks.STONE.defaultBlockState(),3);
        var fibre=SurvivalContent.item("plant_fiber");
        var use=new PlayerInteractEvent.RightClickBlock(actor,InteractionHand.MAIN_HAND,at,new net.minecraft.world.phys.BlockHitResult(Vec3.atCenterOf(at),Direction.UP,at,false));NeoForge.EVENT_BUS.post(use);
        h.assertTrue(use.isCanceled()&&level.isEmptyBlock(at)&&actor.getInventory().countItem(Items.STICK)==2,"An empty hand on a crown of leaves breaks off two sticks: "+actor.getInventory().countItem(Items.STICK));
        h.assertTrue(WorldActions.start(actor,"gather",at.south()).success()&&level.isEmptyBlock(at.south())&&actor.getInventory().countItem(fibre)==1,"A fern gives a hank of fibre");
        h.assertTrue(WorldActions.start(actor,"gather",at.south(2)).success()&&level.isEmptyBlock(at.south(2))&&level.isEmptyBlock(at.south(2).above())&&actor.getInventory().countItem(fibre)==3&&drops(h,at.south(2),fibre)==0,"Tall grass comes away whole and gives two, with nothing left lying");
        h.assertTrue(!WorldActions.start(actor,"gather",at.south(3)).success()&&!WorldActions.inspectJob(actor).get("active").getAsBoolean(),"Bare stone gives a hand nothing");
        // Three snatches in one instant: the first is a stoop's worth of practice, the others only the instant they took.
        h.assertTrue(Math.abs(SurvivalApi.state(actor).skills.experience(Skill.FORAGING)-3.675)<1e-9,"Gathering is practised by the time spent at it, not by the count of clicks: "+SurvivalApi.state(actor).skills.experience(Skill.FORAGING));
        // A hand with something in it does what that thing does.
        level.setBlock(at,Blocks.FERN.defaultBlockState(),3);actor.setItemInHand(InteractionHand.MAIN_HAND,new ItemStack(Items.OAK_LOG));
        var held=new PlayerInteractEvent.RightClickBlock(actor,InteractionHand.MAIN_HAND,at,new net.minecraft.world.phys.BlockHitResult(Vec3.atCenterOf(at),Direction.UP,at,false));NeoForge.EVENT_BUS.post(held);
        h.assertTrue(!held.isCanceled()&&level.getBlockState(at).is(Blocks.FERN),"Holding a log, the hand places the log");
        h.succeed();
    }
    public static void fruitHarvestAndDismantle(GameTestHelper h){
        var actor=h.makeMockPlayer(net.minecraft.world.level.GameType.SURVIVAL);var pos=h.absolutePos(new BlockPos(2,2,1));actor.setPos(Vec3.atBottomCenterOf(pos.west()));h.getLevel().setBlock(pos.below(),Blocks.DIRT.defaultBlockState(),3);h.getLevel().setBlock(pos,SurvivalContent.FRUIT_TREE.get().defaultBlockState(),3);var original=h.getLevel().getServer().getCommandStorage().get(SurvivalApi.CALENDAR).copy();try{var summer=original.copy();summer.putLong("sleepOffset",dev.qube.spawn_9b5fbb9.Config.SEASON_DAYS.get()*24000L-h.getLevel().getServer().overworld().getLevelData().getGameTime());h.getLevel().getServer().getCommandStorage().set(SurvivalApi.CALENDAR,summer);var event=click(actor,pos);if(!event.isCanceled())h.getLevel().destroyBlock(pos,true,actor);h.assertTrue(event.isCanceled()&&WorldActions.inspectJob(actor).get("active").getAsBoolean()&&WorldActions.inspectJob(actor).get("operation").getAsString().equals("harvest")&&drops(h,pos,Items.APPLE)==0,"Native fruit left-click must start timed food harvest, retaining the tree");work(actor);h.assertTrue(h.getLevel().getBlockState(pos).is(SurvivalContent.FRUIT_TREE.get())&&drops(h,pos,Items.APPLE)==6&&SurvivalApi.state(actor).skills.experience(Skill.FORAGING)==10.5,"Fruit food and practice must follow one completed annual harvest");h.assertTrue(click(actor,pos).isCanceled()&&!WorldActions.inspectJob(actor).get("active").getAsBoolean(),"Repeated food gathering cannot accidentally dismantle the harvested tree");actor.setShiftKeyDown(true);h.assertTrue(click(actor,pos).isCanceled()&&WorldActions.inspectJob(actor).get("operation").getAsString().equals("mine"),"Sneak-left-click must explicitly request timed tree dismantling");work(actor);h.assertTrue(h.getLevel().isEmptyBlock(pos)&&drops(h,pos,Items.APPLE)==6&&SurvivalApi.state(actor).skills.experience(Skill.FORAGING)==10.5,"Dismantling cannot create another food harvest or practice award");}finally{h.getLevel().getServer().getCommandStorage().set(SurvivalApi.CALENDAR,original);}h.succeed();
    }
}
