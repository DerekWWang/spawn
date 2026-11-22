package dev.qube.spawn_9b5fbb9.content;

import java.util.ArrayList;
import java.util.List;
import net.minecraft.core.BlockPos;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.tags.BlockTags;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.Items;
import net.minecraft.world.level.block.Blocks;
import net.minecraft.world.level.block.DoublePlantBlock;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.block.state.properties.DoubleBlockHalf;
import net.neoforged.neoforge.common.NeoForge;
import net.neoforged.neoforge.event.entity.player.PlayerInteractEvent;
import net.neoforged.neoforge.event.level.BlockDropsEvent;
import dev.qube.spawn_9b5fbb9.controllers.WorldActions;
import dev.qube.spawn_9b5fbb9.survival.SurvivalApi;

/** What the standing country gives a bare hand, besides the patches the mod scatters (see {@link GroundResourceBlock}):
 *  a crown of leaves is a source of sticks, grass, fern and vine of fibre for cordage, a dead bush of dry sticks, and a
 *  log peeled with an axe of bast, the inner bark that lime-bast rope was made of. Gathering is a pick-up, not a job:
 *  it happens at once and what is taken goes into the gatherer's pack. What takes time in this world is the chain of
 *  work that follows, not stooping for a stone. */
public final class Forage {
    private Forage(){}
    public static void init(){NeoForge.EVENT_BUS.addListener(Forage::use);NeoForge.EVENT_BUS.addListener(Forage::broken);NeoForge.EVENT_BUS.addListener(net.neoforged.bus.api.EventPriority.LOWEST,Forage::stripped);NeoForge.EVENT_BUS.addListener(Forage::peeled);}

    /** What a hand takes from a plant the game already grows; empty when it gives nothing. */
    public static List<ItemStack> standing(BlockState state){
        var got=new ArrayList<ItemStack>();
        if(state.is(BlockTags.LEAVES))got.add(new ItemStack(Items.STICK,2));
        else if(state.is(Blocks.DEAD_BUSH))got.add(new ItemStack(Items.STICK,2));
        else if(state.is(Blocks.SHORT_GRASS)||state.is(Blocks.FERN))got.add(fibre(1));
        else if(state.is(Blocks.TALL_GRASS)||state.is(Blocks.LARGE_FERN)||state.is(Blocks.VINE))got.add(fibre(2));
        return got;
    }
    public static boolean gives(BlockState state){return state.getBlock() instanceof GroundResourceBlock||!standing(state).isEmpty();}
    private static ItemStack fibre(int count){return new ItemStack(SurvivalContent.item("plant_fiber"),count);}

    /** Takes what is at {@code pos} for {@code actor} and removes it. Only the server's own gather may commit. */
    public static List<ItemStack> take(LivingEntity actor,BlockPos pos){
        if(!(actor.level() instanceof ServerLevel level)||!WorldActions.completing(actor))return List.of();
        BlockState state=level.getBlockState(pos);
        if(state.getBlock() instanceof GroundResourceBlock patch)return patch.completeGather(actor,pos);
        var got=standing(state);if(got.isEmpty()||!actor.isAlive()||actor.distanceToSqr(net.minecraft.world.phys.Vec3.atCenterOf(pos))>25)return List.of();
        // Both halves of a tall plant come away together, and neither drops anything more by itself.
        if(state.getBlock() instanceof DoublePlantBlock){BlockPos other=state.getValue(DoublePlantBlock.HALF)==DoubleBlockHalf.LOWER?pos.above():pos.below();if(level.getBlockState(other).is(state.getBlock()))level.setBlock(other,Blocks.AIR.defaultBlockState(),35);}
        // Leaves standing in water leave the water behind.
        level.setBlock(pos,state.getFluidState().createLegacyBlock(),3);
        return got;
    }

    /** An empty hand on a standing plant gathers it. A hand holding something does what that thing does. */
    private static void use(PlayerInteractEvent.RightClickBlock event){
        var actor=event.getEntity();if(actor.isSpectator()||!actor.getMainHandItem().isEmpty()||SurvivalApi.exempt(actor))return;
        BlockState state=event.getLevel().getBlockState(event.getPos());if(state.getBlock() instanceof GroundResourceBlock||standing(state).isEmpty())return;
        // The empty hand does the gathering. The click ends there on both sides, so whatever the other hand holds is not
        // then used on the gap the plant left.
        if(event.getHand()==net.minecraft.world.InteractionHand.MAIN_HAND&&event.getLevel() instanceof ServerLevel)actor.sendOverlayMessage(net.minecraft.network.chat.Component.literal(WorldActions.start(actor,"gather",event.getPos()).message()));
        event.setCanceled(true);event.setCancellationResult(net.minecraft.world.InteractionResult.SUCCESS);
    }
    /** Broken rather than picked, the plant gives the same: a crown knocked down is still sticks. Shears take the leaf whole. */
    private static void broken(BlockDropsEvent event){
        if(!(event.getBreaker() instanceof LivingEntity actor)||event.getTool().is(Items.SHEARS)||SurvivalApi.exempt(actor))return;
        // A tall plant gives once whichever half was struck: only the struck half has a breaker, the other falls with it.
        BlockState state=event.getState();
        var p=event.getPos();for(ItemStack stack:standing(state))event.getDrops().add(new net.minecraft.world.entity.item.ItemEntity(event.getLevel(),p.getX()+.5,p.getY()+.3,p.getZ()+.5,stack));
    }
    private record Peel(ServerLevel level,BlockPos pos,BlockState before){}
    private static final List<Peel> PEELS=new ArrayList<>();
    private static boolean bare(BlockState state){return net.minecraft.core.registries.BuiltInRegistries.BLOCK.getKey(state.getBlock()).getPath().startsWith("stripped_");}
    /** A log peeled with an axe gives its bast: once, when the bark really comes off. The click only notes the log; what
     *  the axe did to it is read at the end of the tick, so a click that strips nothing (a raised shield in the other
     *  hand, a place the hand may not alter) gives nothing, and a peeled log has no more to give. */
    private static void stripped(PlayerInteractEvent.RightClickBlock event){
        var actor=event.getEntity();if(actor.isSpectator()||SurvivalApi.exempt(actor)||!(event.getLevel() instanceof ServerLevel level)||!event.getItemStack().is(net.minecraft.tags.ItemTags.AXES))return;
        BlockState state=level.getBlockState(event.getPos());
        String wood=net.minecraft.core.registries.BuiltInRegistries.BLOCK.getKey(state.getBlock()).getPath();
        // Bast is the inner bark of a tree: the stems of the nether fungi have none.
        if(!state.is(BlockTags.LOGS)||bare(state)||wood.startsWith("crimson_")||wood.startsWith("warped_"))return;
        PEELS.add(new Peel(level,event.getPos().immutable(),state));
    }
    private static void peeled(net.neoforged.neoforge.event.tick.ServerTickEvent.Post event){
        if(PEELS.isEmpty())return;
        for(Peel peel:PEELS){BlockState now=peel.level().getBlockState(peel.pos());if(now!=peel.before()&&now.is(BlockTags.LOGS)&&bare(now))net.minecraft.world.level.block.Block.popResource(peel.level(),peel.pos(),fibre(2));}
        PEELS.clear();
    }
}
