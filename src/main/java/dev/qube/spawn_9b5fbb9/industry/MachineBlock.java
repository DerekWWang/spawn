package dev.qube.spawn_9b5fbb9.industry;

import java.util.ArrayList;
import java.util.List;
import net.minecraft.core.BlockPos;
import net.minecraft.core.Direction;
import net.minecraft.network.chat.Component;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.world.item.context.BlockPlaceContext;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.LevelReader;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.Blocks;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.block.state.StateDefinition;
import net.minecraft.world.level.block.state.properties.BlockStateProperties;
import net.minecraft.world.level.block.state.properties.EnumProperty;
import net.minecraft.world.level.block.state.properties.IntegerProperty;

/** A machine: a made thing with moving parts that is set down whole and takes up the room it really fills. An engine, a
 *  boiler, a turbine or a rotor cannot be laid up block by block the way a wall can, so it is one placed thing; but it is
 *  not one cubic metre either. Placing it claims its whole volume (so many wide, high and deep, standing behind the face
 *  it was set against), it cannot be placed where that volume is not clear, and taking any part of it away takes all of
 *  it. A structure, by contrast (a dam, a furnace stack, a lead chamber, a cleanroom) is never a machine: it is built of
 *  ordinary blocks and judged by what stands there (see {@link Facility} and {@link Hydro}).
 *
 *  <p>Every cell of the volume is this block; {@link #PART} numbers the cell, and one cell (the core) is where the
 *  machine is counted and found.</p> */
public class MachineBlock extends Block {
    public static final int CELLS=81;
    public static final IntegerProperty PART=IntegerProperty.create("part",0,CELLS-1);
    public static final EnumProperty<Direction> FACING=BlockStateProperties.HORIZONTAL_FACING;
    /** Width across the face, height, and depth behind the face, in blocks; {@code coreY} is the level of the cell the
     *  machine is placed by (0 for a machine that stands on the ground, the hub for a rotor). */
    public record Size(int w,int h,int d,int coreY,boolean spoked){
        public Size(int w,int h,int d,int coreY){this(w,h,d,coreY,false);}
        /** A spoked wheel fills its disc but is solid only at its hub and along its eight arms: the rest is the air it sweeps,
         *  which nothing else may stand in. */
        public boolean solid(int part){
            if(!spoked)return true;int dx=part%w-coreX(),dy=part/w%h-coreY;
            return dx==0||dy==0||Math.abs(dx)==Math.abs(dy);
        }
        public Size{if(w*h*d>CELLS||w<1||h<1||d<1||coreY<0||coreY>=h)throw new IllegalArgumentException("machine size "+w+"x"+h+"x"+d);}
        public int cells(){return w*h*d;}
        int coreX(){return (w-1)/2;}
        int core(){return coreX()+w*coreY;}
        public String text(){return w+" wide, "+h+" high and "+d+" deep";}
    }
    private final Size size;
    public MachineBlock(Properties properties,Size size){super(properties);this.size=size;registerDefaultState(stateDefinition.any().setValue(PART,size.core()).setValue(FACING,Direction.NORTH));}
    @Override protected void createBlockStateDefinition(StateDefinition.Builder<Block,BlockState> builder){builder.add(PART,FACING);}
    public Size size(){return size;}
    public boolean core(BlockState state){return state.getValue(PART)==size.core();}

    /** The cell numbered {@code part} of the machine whose core stands at {@code core}. The face looks along
     *  {@code facing}; the body runs back from it, and across it to either hand. */
    private BlockPos cell(BlockPos core,Direction facing,int part){
        int x=part%size.w(),y=part/size.w()%size.h(),z=part/(size.w()*size.h());
        return core.relative(facing.getClockWise(),x-size.coreX()).above(y-size.coreY()).relative(facing.getOpposite(),z);
    }
    /** Where the core of the machine that {@code pos} belongs to stands. */
    public BlockPos corePos(BlockPos pos,BlockState state){
        int part=state.getValue(PART);Direction facing=state.getValue(FACING);
        int x=part%size.w(),y=part/size.w()%size.h(),z=part/(size.w()*size.h());
        return pos.relative(facing.getClockWise(),size.coreX()-x).below(y-size.coreY()).relative(facing.getOpposite(),-z);
    }
    /** Every cell of the machine whose core is at {@code core}. */
    public List<BlockPos> cells(BlockPos core,Direction facing){var out=new ArrayList<BlockPos>(size.cells());for(int part=0;part<size.cells();part++)out.add(cell(core,facing,part));return out;}
    /** True if every cell of the machine is still there. */
    public boolean whole(LevelReader level,BlockPos core,BlockState state){
        if(!state.is(this)||!core(state))return false;Direction facing=state.getValue(FACING);
        for(int part=0;part<size.cells();part++){BlockState at=level.getBlockState(cell(core,facing,part));if(!at.is(this)||at.getValue(PART)!=part||at.getValue(FACING)!=facing)return false;}
        return true;
    }
    /** A plant block that is in working order: any plain block, or the core of a machine with all its parts. */
    public static boolean sound(LevelReader level,BlockPos pos,BlockState state){return !(state.getBlock() instanceof MachineBlock machine)||machine.whole(level,pos,state);}

    @Override protected net.minecraft.world.phys.shapes.VoxelShape getShape(BlockState state,net.minecraft.world.level.BlockGetter level,BlockPos pos,net.minecraft.world.phys.shapes.CollisionContext context){
        return size.solid(state.getValue(PART))?super.getShape(state,level,pos,context):net.minecraft.world.phys.shapes.Shapes.empty();
    }
    @Override public BlockState getStateForPlacement(BlockPlaceContext context){
        Direction facing=context.getHorizontalDirection().getOpposite();BlockPos core=context.getClickedPos();Level level=context.getLevel();
        for(BlockPos at:cells(core,facing))if(!at.equals(core)&&(!level.isInWorldBounds(at)||!level.getBlockState(at).canBeReplaced())){
            if(context.getPlayer()!=null&&!level.isClientSide())context.getPlayer().sendOverlayMessage(Component.literal("The "+getName().getString()+" needs a clear space "+size.text()+" behind where it is set"));
            return null;
        }
        // Nobody is walled into a machine: its whole space must be empty of the living as well as of blocks.
        for(BlockPos at:cells(core,facing))if(!level.getEntitiesOfClass(net.minecraft.world.entity.LivingEntity.class,new net.minecraft.world.phys.AABB(at)).isEmpty()){
            if(context.getPlayer()!=null&&!level.isClientSide())context.getPlayer().sendOverlayMessage(Component.literal("Someone is standing where the "+getName().getString()+" would go: it needs a clear space "+size.text()));
            return null;
        }
        return defaultBlockState().setValue(FACING,facing);
    }
    /** The air a wheel sweeps is still the machine: water does not wash a rotor's disc away. */
    @Override protected boolean canBeReplaced(BlockState state,net.minecraft.world.level.material.Fluid fluid){return false;}
    /** Set down by any means (a hand, a command, a builder's plan), the core brings the rest of the machine with it,
     *  wherever there is room for it. A machine with a part walled out is there but not {@link #whole}. */
    @Override protected void onPlace(BlockState state,Level level,BlockPos pos,BlockState old,boolean moved){
        super.onPlace(state,level,pos,old,moved);
        if(level.isClientSide()||old.is(this)||!core(state))return;Direction facing=state.getValue(FACING);
        for(int part=0;part<size.cells();part++){
            if(part==size.core())continue;BlockPos at=cell(pos,facing,part);BlockState there=level.getBlockState(at);
            if(level.isInWorldBounds(at)&&!there.is(this)&&there.canBeReplaced())level.setBlock(at,state.setValue(PART,part),3);
        }
    }
    private static boolean removing;
    /** Take any part away and the machine comes apart: the rest goes with it, and only the part taken drops the machine. */
    @Override protected void affectNeighborsAfterRemoval(BlockState state,ServerLevel level,BlockPos pos,boolean moved){
        super.affectNeighborsAfterRemoval(state,level,pos,moved);
        if(removing||size.cells()==1)return;
        removing=true;
        try{
            BlockPos core=corePos(pos,state);Direction facing=state.getValue(FACING);
            for(int part=0;part<size.cells();part++){BlockPos at=cell(core,facing,part);BlockState there=level.getBlockState(at);if(!at.equals(pos)&&there.is(this)&&there.getValue(PART)==part&&there.getValue(FACING)==facing)level.setBlock(at,Blocks.AIR.defaultBlockState(),35);}
        }finally{removing=false;}
    }
}
