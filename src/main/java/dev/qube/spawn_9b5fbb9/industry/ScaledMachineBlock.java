package dev.qube.spawn_9b5fbb9.industry;

import java.util.HashSet;
import net.minecraft.core.BlockPos;
import net.minecraft.core.Direction;
import net.minecraft.network.chat.Component;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.InteractionResult;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.Blocks;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.block.state.StateDefinition;
import net.minecraft.world.level.block.state.properties.IntegerProperty;
import net.minecraft.world.phys.BlockHitResult;

/** A machine that comes in more than one size. A wheel that turns in water or wind is as big as its builder can afford
 *  and as its site can use: it is set down at its smallest, and made larger where it stands by fitting more of the same
 *  works to it (use another of the machine on it), so long as the larger space is clear. A bigger wheel costs more and
 *  can give more; whether it does is the site's affair (see {@link Hydro}), for a great runner on a trickle of water
 *  gives no more than a small one. Sneaking and using it with an empty hand takes it down a size and gives the works
 *  back. */
public class ScaledMachineBlock extends MachineBlock {
    public static final IntegerProperty SCALE=IntegerProperty.create("scale",0,2);
    private final Size[] sizes;
    /** How many of the machine, as made, each size is built from. */
    private final int[] works;
    public ScaledMachineBlock(Properties properties,Size[] sizes,int[] works){
        super(properties,sizes[0]);
        if(sizes.length<2||sizes.length>3||works.length!=sizes.length)throw new IllegalArgumentException("a scaled machine has two or three sizes");
        this.sizes=sizes;this.works=works;
    }
    @Override protected void createBlockStateDefinition(StateDefinition.Builder<Block,BlockState> builder){super.createBlockStateDefinition(builder);builder.add(SCALE);}
    @Override public Size size(BlockState state){return sizes==null?size():sizes[Math.min(sizes.length-1,state.getValue(SCALE))];}
    public int scales(){return sizes.length;}
    public int scale(BlockState state){return Math.min(sizes.length-1,state.getValue(SCALE));}
    public Size size(int scale){return sizes[scale];}
    /** How many of the machine a wheel of this size is built from. */
    public int works(int scale){return works[scale];}

    /** Lays the machine out again at another size about the same core. */
    private void relay(ServerLevel level,BlockPos core,BlockState state,int scale){
        Direction facing=state.getValue(FACING);Size old=size(state),next=sizes[scale];
        BlockState made=state.setValue(SCALE,scale).setValue(PART,next.core());
        var keep=new HashSet<>(cells(next,core,facing));
        removing=true;
        try{
            for(BlockPos at:cells(old,core,facing))if(!keep.contains(at)&&level.getBlockState(at).is(this))level.setBlock(at,Blocks.AIR.defaultBlockState(),3);
            for(int part=0;part<next.cells();part++)level.setBlock(cell(next,core,facing,part),made.setValue(PART,part),3);
        }finally{removing=false;}
    }
    /** Makes the machine a size larger, if there is room. Says why not, or null when it is done. */
    public String grow(ServerLevel level,BlockPos core,BlockState state){
        int scale=scale(state);
        if(scale+1>=sizes.length)return "The "+getName().getString()+" is as large as one is made";
        if(!whole(level,core,state))return "The "+getName().getString()+" is not whole";
        String why=blocked(level,sizes[scale+1],core,state.getValue(FACING),new HashSet<>(cells(core,state)));
        if(why!=null)return why;
        relay(level,core,state,scale+1);return null;
    }
    /** Takes the machine down a size. Says why not, or null when it is done. */
    public String shrink(ServerLevel level,BlockPos core,BlockState state){
        int scale=scale(state);
        if(scale==0)return "The "+getName().getString()+" is as small as one is made";
        relay(level,core,state,scale-1);return null;
    }
    @Override protected InteractionResult useItemOn(ItemStack stack,BlockState state,Level level,BlockPos pos,Player player,InteractionHand hand,BlockHitResult hit){
        if(!stack.is(asItem()))return super.useItemOn(stack,state,level,pos,player,hand,hit);
        if(!(level instanceof ServerLevel server))return InteractionResult.SUCCESS;
        BlockPos core=corePos(pos,state);BlockState at=level.getBlockState(core);
        if(!at.is(this)||!core(at))return InteractionResult.FAIL;
        int scale=scale(at),need=scale+1<sizes.length?works[scale+1]-works[scale]:0;
        if(need>0&&!player.getAbilities().instabuild&&stack.getCount()<need){player.sendOverlayMessage(Component.literal("The next size of "+getName().getString()+" takes "+need+" more of them in hand"));return InteractionResult.FAIL;}
        String why=grow(server,core,at);
        if(why!=null){player.sendOverlayMessage(Component.literal(why));return InteractionResult.FAIL;}
        if(!player.getAbilities().instabuild)stack.shrink(need);
        player.sendOverlayMessage(Component.literal("The "+getName().getString()+" is now "+sizes[scale+1].text()));
        return InteractionResult.SUCCESS;
    }
    @Override protected InteractionResult useWithoutItem(BlockState state,Level level,BlockPos pos,Player player,BlockHitResult hit){
        if(!player.isShiftKeyDown())return super.useWithoutItem(state,level,pos,player,hit);
        if(!(level instanceof ServerLevel server))return InteractionResult.SUCCESS;
        BlockPos core=corePos(pos,state);BlockState at=level.getBlockState(core);
        if(!at.is(this)||!core(at))return InteractionResult.FAIL;
        int scale=scale(at);String why=shrink(server,core,at);
        if(why!=null){player.sendOverlayMessage(Component.literal(why));return InteractionResult.FAIL;}
        if(!player.getAbilities().instabuild)Block.popResource(level,core,new ItemStack(asItem(),works[scale]-works[scale-1]));
        return InteractionResult.SUCCESS;
    }
    /** The loot gives one machine back; a larger one gives back the rest of what it was built from. */
    @Override protected void dismantled(BlockState state,ServerLevel level,BlockPos core){
        int extra=works[scale(state)]-works[0];if(extra>0)Block.popResource(level,core,new ItemStack(asItem(),extra));
    }
}
