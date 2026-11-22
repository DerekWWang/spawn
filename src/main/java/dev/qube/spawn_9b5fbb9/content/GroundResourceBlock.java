package dev.qube.spawn_9b5fbb9.content;
import net.minecraft.core.BlockPos;
import net.minecraft.world.InteractionResult;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.server.level.ServerLevel;
import dev.qube.spawn_9b5fbb9.controllers.WorldActions;
import dev.qube.spawn_9b5fbb9.survival.SurvivalApi;
import net.minecraft.world.item.*;
import net.minecraft.world.level.*;
import net.minecraft.world.level.block.*;
import net.minecraft.world.level.block.state.*;
import net.minecraft.world.phys.BlockHitResult;
import net.minecraft.world.phys.shapes.*;

/** Hand-gatherable resources; patches also supply every new seed without grass-only RNG. */
public class GroundResourceBlock extends Block {
    private final String resource;
    public GroundResourceBlock(Properties properties,String resource){super(properties);this.resource=resource;}
    @Override protected VoxelShape getShape(BlockState state,BlockGetter level,BlockPos pos,CollisionContext context){int height=resource.equals("fallen_sticks")?1:resource.equals("loose_stone")||shore()?3:resource.equals("wild_sphagnum")?4:resource.equals("wild_maize")?16:resource.equals("wild_wheat")||resource.equals("wild_rice")?14:12;return Block.box(2,0,2,14,height,14);}
    public String resource(){return resource;}
    /** Lies on the strand, on sand or shingle, not rooted in soil. */
    private boolean shore(){return resource.equals("seashells")||resource.equals("murex_shells")||resource.equals("pearl_oysters");}
    public boolean harvestable(LivingEntity actor){int season=dev.qube.spawn_9b5fbb9.agriculture.SeasonalCrops.season(SurvivalApi.calendar((ServerLevel)actor.level()));return switch(resource){case "wild_bramble","wild_rice","wild_maize","wild_pumpkin","wild_melon"->season==1||season==2;case "wild_flax","wild_yarrow","wild_woad","wild_weld","wild_madder","wild_meadowsweet"->season!=3;case "wild_wheat"->season==0||season==2;
        // Ramsons carpet the woods in spring and are gone by summer; wild peas pod from spring into summer; wild coffee ripens
        // after the rains, in autumn and winter; wild tea flushes from spring to autumn.
        case "wild_garlic"->season==0;case "wild_peas"->season==0||season==1;case "wild_coffee"->season==2||season==3;case "wild_tea"->season!=3;default->true;};}
    @Override protected boolean canSurvive(BlockState state,LevelReader level,BlockPos pos){var support=level.getBlockState(pos.below());return resource.equals("loose_stone")||resource.equals("fallen_sticks")||shore()?support.isFaceSturdy(level,pos.below(),net.minecraft.core.Direction.UP):support.is(Blocks.GRASS_BLOCK)||support.is(net.minecraft.tags.BlockTags.DIRT)||support.is(Blocks.FARMLAND)||support.is(Blocks.MUD);}
    @Override protected BlockState updateShape(BlockState state,LevelReader level,ScheduledTickAccess ticks,BlockPos pos,net.minecraft.core.Direction direction,BlockPos neighborPos,BlockState neighborState,net.minecraft.util.RandomSource random){return canSurvive(state,level,pos)?state:Blocks.AIR.defaultBlockState();}
    @Override protected InteractionResult useWithoutItem(BlockState state,Level level,BlockPos pos,Player player,BlockHitResult hit){
        if(!level.isClientSide())player.sendOverlayMessage(net.minecraft.network.chat.Component.literal(gather(player,pos).message()));
        return InteractionResult.SUCCESS;
    }
    public SurvivalApi.ActionResult gather(LivingEntity actor,BlockPos pos){return WorldActions.start(actor,"gather",pos);}
    /** What a hand takes from this patch: picked up at once and put in the gatherer's pack (see {@link Forage}). Only the
     *  server's own gather may commit; no caller-provided inventory or Player proxy. */
    public java.util.List<ItemStack> completeGather(LivingEntity actor,BlockPos pos){
        var got=new java.util.ArrayList<ItemStack>();
        if(!WorldActions.completing(actor)||!(actor.level() instanceof ServerLevel level)||!actor.isAlive()||actor.distanceToSqr(net.minecraft.world.phys.Vec3.atCenterOf(pos))>16||!level.getBlockState(pos).is(this)||!harvestable(actor))return got;
            switch(resource){
                case "wild"->got.add(new ItemStack(SurvivalContent.item("plant_fiber"),2));
                case "loose_stone"->got.add(new ItemStack(SurvivalContent.item("loose_stone"),3));
                case "fallen_sticks"->got.add(new ItemStack(Items.STICK,4));
                case "wild_flax"->{got.add(new ItemStack(SurvivalContent.item("flax_fiber"),2));got.add(new ItemStack(SurvivalContent.item("flax_seeds"),2));}
                case "wild_yarrow"->{got.add(new ItemStack(SurvivalContent.item("yarrow_leaves"),2));got.add(new ItemStack(SurvivalContent.item("yarrow_seeds"),2));}
                case "wild_bramble"->{got.add(new ItemStack(SurvivalContent.item("blackberries"),3));got.add(new ItemStack(SurvivalContent.item("bramble_seeds"),1));}
                case "wild_rice"->{got.add(new ItemStack(SurvivalContent.item("rice_grain"),2));got.add(new ItemStack(SurvivalContent.item("rice_seeds"),2));}
                case "wild_maize"->{got.add(new ItemStack(SurvivalContent.item("maize"),1));got.add(new ItemStack(SurvivalContent.item("maize_seeds"),2));}
                case "wild_wheat"->{got.add(new ItemStack(Items.WHEAT));got.add(new ItemStack(Items.WHEAT_SEEDS,2));}
                // A strandline gives a handful of shells; a bank of dye whelks rather more; a pearl is one find.
                case "seashells"->got.add(new ItemStack(SurvivalContent.item("seashell"),3));
                case "murex_shells"->got.add(new ItemStack(SurvivalContent.item("murex"),4));
                case "pearl_oysters"->{got.add(new ItemStack(SurvivalContent.item("pearl"),1));got.add(new ItemStack(SurvivalContent.item("seashell"),2));}
                case "wild_woad"->got.add(new ItemStack(SurvivalContent.item("woad_leaves"),4));
                case "wild_indigo"->got.add(new ItemStack(SurvivalContent.item("indigo_leaves"),4));
                case "wild_madder"->got.add(new ItemStack(SurvivalContent.item("madder_root"),2));
                case "wild_weld"->got.add(new ItemStack(SurvivalContent.item("weld"),3));
                case "wild_meadowsweet"->got.add(new ItemStack(SurvivalContent.item("meadowsweet"),2));
                case "wild_sphagnum"->got.add(new ItemStack(SurvivalContent.item("sphagnum"),3));
                case "wild_cinchona"->got.add(new ItemStack(SurvivalContent.item("cinchona_bark"),2));
                case "wild_garlic"->got.add(new ItemStack(SurvivalContent.item("ramsons"),3));
                case "wild_peas"->{got.add(new ItemStack(SurvivalContent.item("peas"),2));got.add(new ItemStack(SurvivalContent.item("pea_seeds"),1));}
                case "wild_coffee"->got.add(new ItemStack(SurvivalContent.item("coffee_cherries"),3));
                case "wild_tea"->{got.add(new ItemStack(SurvivalContent.item("tea_leaves"),3));got.add(new ItemStack(SurvivalContent.item("tea_seeds"),1));}
                case "wild_carrot"->got.add(new ItemStack(Items.CARROT,2));
                case "wild_potato"->got.add(new ItemStack(Items.POTATO,2));
                case "wild_beetroot"->{got.add(new ItemStack(Items.BEETROOT));got.add(new ItemStack(Items.BEETROOT_SEEDS,2));}
                case "wild_pumpkin"->got.add(new ItemStack(Items.PUMPKIN_SEEDS,2));
                case "wild_melon"->{got.add(new ItemStack(Items.MELON_SLICE,2));got.add(new ItemStack(Items.MELON_SEEDS));}
                default->{return got;}
            }
            level.removeBlock(pos,false);
        return got;
    }
}
