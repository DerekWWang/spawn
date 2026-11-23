package dev.qube.spawn_9b5fbb9.industry;

import java.util.ArrayDeque;
import java.util.HashMap;
import java.util.HashSet;
import java.util.Map;
import net.minecraft.core.BlockPos;
import net.minecraft.core.Direction;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.tags.BiomeTags;
import net.minecraft.tags.FluidTags;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.levelgen.Heightmap;
import dev.qube.spawn_9b5fbb9.physics.Hydrostatics;
import dev.qube.spawn_9b5fbb9.physics.StructureScan;

/** Water and wind power. Neither a dam nor a tower is a thing that can be placed: each is built of ordinary blocks, to
 *  whatever design its builder likes, and judged by what it does. Only the machinery with moving parts is placed: the
 *  turbine set into the foot of the dam, and the rotor at the head of the tower.
 *
 *  <p><b>A dam</b> is whatever holds still water above the turbine. The turbine's intake must stand against that water,
 *  and its foot must discharge into an open tailrace on the other side. The head is the fall from the reservoir's surface
 *  to the tailwater. The wall is judged as any water barrier is ({@link Hydrostatics}): a gravity wall about half as thick
 *  as the depth it holds, or it fails. The flow is what the reservoir collects: a river brought into it gives a steady
 *  three cubic metres a second, and every square metre of surface stands for the ground that drains to it.</p>
 *
 *  <p><b>A wind rotor</b> wants height and clear air: its hub well above the ground around, and nothing standing in the
 *  nine-metre disc's wind before or behind it but its own tower. What it gives follows the cube of the wind, which is
 *  why a rotor that turns a lamp in a breeze runs a workshop only in a gale.</p> */
public final class Hydro {
    private Hydro(){}
    /** Efficiency of an early Francis turbine and its dynamo, and the most water one runner passes, in cubic metres a second. */
    public static final double EFFICIENCY=.8,RUNNER_FLOW=2;
    public static final double RIVER_FLOW=3,CATCHMENT_FLOW=.005;
    /** A river is counted only into a real pool: this many square metres of surface, lying in the river itself. */
    public static final int RIVER_AREA=40;
    /** The least a wall must resist the pick to hold water under pressure: stone, brick, concrete and timber do; glass, wool and earth do not. */
    public static final float WALL_HARDNESS=1.5f;
    public static final int REACH=48,MOST_WATER=20000,LEAST_HEAD=2;
    /** Swept area of the nine-metre rotor in square metres, the share of the wind's power a multi-bladed rotor takes, and its rating in kilowatts. */
    public static final double SWEPT=63.6,POWER_COEFFICIENT=.35,WIND_RATED=10;
    public static final int LEAST_HUB=8;

    /** What a prime mover gives, in kilowatts at the shaft of its dynamo, or why it gives nothing. */
    public record Output(double kilowatts,String fault,String detail){
        public boolean runs(){return fault==null&&kilowatts>0;}
        static Output fault(String why){return new Output(0,why,why);}
    }
    private record Cached(long at,Output output){}
    private record Key(String kind,String dimension,long pos){}
    private static final Map<Key,Cached> CACHE=new HashMap<>();
    /** Forgets every survey and every claim on a generating set: called when a server stops, and by tests. */
    public static void clear(){CACHE.clear();Facility.forget();}
    private static Output cached(ServerLevel level,BlockPos pos,String kind,java.util.function.Supplier<Output> survey){
        Key key=new Key(kind,level.dimension().identifier().toString(),pos.asLong());long now=level.getGameTime();Cached hit=CACHE.get(key);
        if(hit!=null&&now-hit.at()<100&&now>=hit.at())return hit.output();
        if(CACHE.size()>512)CACHE.clear();
        Output output=survey.get();CACHE.put(key,new Cached(now,output));return output;
    }
    private static boolean still(ServerLevel level,BlockPos pos){var fluid=level.getFluidState(pos);return fluid.is(FluidTags.WATER)&&fluid.isSource();}

    /** The water standing against a point: its cells, surface level and whether a river runs into it. */
    public record Reservoir(HashSet<BlockPos> water,int surface,int area,boolean river){}
    /** Still water joined to any of {@code from}, as far as {@link #REACH} blocks from {@code centre}. */
    public static Reservoir reservoir(ServerLevel level,BlockPos centre,Iterable<BlockPos> from){
        var water=new HashSet<BlockPos>();var queue=new ArrayDeque<BlockPos>();
        for(BlockPos start:from)if(still(level,start)&&water.add(start.immutable()))queue.add(start.immutable());
        int surface=Integer.MIN_VALUE;
        while(!queue.isEmpty()&&water.size()<MOST_WATER){
            BlockPos at=queue.poll();surface=Math.max(surface,at.getY());
            for(Direction direction:Direction.values()){
                BlockPos next=at.relative(direction);
                if(Math.abs(next.getX()-centre.getX())>REACH||Math.abs(next.getZ()-centre.getZ())>REACH||water.contains(next)||!level.hasChunkAt(next)||!still(level,next))continue;
                water.add(next);queue.add(next);
            }
        }
        // The river counts where it runs at the surface of a pool of some size: a tank or a standpipe sunk in a river
        // bed is not the river.
        int area=0;boolean river=false;
        for(BlockPos at:water)if(at.getY()==surface){area++;if(!river&&(at.getX()&3)==0&&(at.getZ()&3)==0)river=level.getBiome(at).is(BiomeTags.IS_RIVER);}
        return new Reservoir(water,surface,area,river&&area>=RIVER_AREA);
    }
    /** Cubic metres a second a reservoir can give its turbines for as long as it likes. */
    public static double flow(Reservoir reservoir){return (reservoir.river()?RIVER_FLOW:0)+CATCHMENT_FLOW*reservoir.area();}

    /** What holds a reservoir back: the deepest water any free-standing stretch of its wall holds, and why it would not stand. */
    public record Dam(int depth,String fault){}
    /** Judges the walls of {@code reservoir}, all the way round it. A dam is a wall with this water against one face and
     *  open air (or lower water) at the other: a bank faced with brick is only a bank, and neither counts as a dam nor
     *  can fail as one. The depth held is counted from where the far face comes clear of the ground. */
    public static Dam dam(ServerLevel level,BlockPos centre,Reservoir reservoir){
        int x0=centre.getX(),x1=x0,z0=centre.getZ(),z1=z0,bottom=centre.getY();
        for(BlockPos at:reservoir.water()){x0=Math.min(x0,at.getX());x1=Math.max(x1,at.getX());z0=Math.min(z0,at.getZ());z1=Math.max(z1,at.getZ());bottom=Math.min(bottom,at.getY());}
        var scan=StructureScan.of(level,new BlockPos(x0-4,bottom-3,z0-4),new BlockPos(x1+4,reservoir.surface()+2,z1+4));
        if(!scan.complete)return new Dam(0,"the dam stands at the edge of loaded country and cannot be surveyed");
        int depth=0;
        for(var section:Hydrostatics.analyse(scan,0).sections()){
            BlockPos base=section.base();
            if(!reservoir.water().contains(base.offset(section.dx(),0,section.dz())))continue;
            int free=0;
            for(int rise=0;rise<section.depth();rise++){BlockPos behind=base.offset(-section.dx()*section.thickness(),rise,-section.dz()*section.thickness());if(level.getBlockState(behind).getCollisionShape(level,behind).isEmpty())free++;}
            if(free==0)continue;
            BlockState face=level.getBlockState(base);
            if(face.getDestroySpeed(level,base)<WALL_HARDNESS)return new Dam(depth,"the dam's wall at "+base.toShortString()+" is of "+face.getBlock().getName().getString().toLowerCase(java.util.Locale.ROOT)+", which will not hold water under pressure: build it of stone, brick, concrete or driven timber");
            if(!section.holds())return new Dam(depth,"the dam would give way at "+base.toShortString()+": "+section.thickness()+" thick against "+section.depth()+" m of water (a gravity wall wants about half the depth it holds in thickness, in stone, brick or concrete)");
            depth=Math.max(depth,free);
        }
        return new Dam(depth,null);
    }
    /** Where a tailrace leading from {@code outlet} stands its water, or -1 if it leads nowhere: the channel must run
     *  out under the open sky, not end in a closed pocket beside the turbine. */
    private static int tailwater(ServerLevel level,BlockPos outlet,int foot,HashSet<BlockPos> machine,Reservoir reservoir){
        var seen=new HashSet<BlockPos>();var queue=new ArrayDeque<BlockPos>();seen.add(outlet);queue.add(outlet);boolean sky=false;
        while(!queue.isEmpty()&&seen.size()<160&&!sky){
            BlockPos at=queue.poll();if(Facility.open(level,at)){sky=true;break;}
            for(Direction direction:Direction.values()){
                BlockPos next=at.relative(direction);
                if(next.getY()>foot+3||next.getY()<foot-12||seen.contains(next)||machine.contains(next)||reservoir.water().contains(next)||!level.hasChunkAt(next)||!level.getBlockState(next).getCollisionShape(level,next).isEmpty())continue;
                seen.add(next);queue.add(next);
            }
        }
        if(!sky)return -1;
        int tail=foot;for(BlockPos at=outlet;level.getFluidState(at).is(FluidTags.WATER)&&at.getY()<=reservoir.surface();at=at.above())tail=at.getY()+1;
        return tail;
    }

    /** A water turbine: its head, its share of the flow, and what it gives. */
    public static Output turbine(ServerLevel level,BlockPos core){return cached(level,core,"turbine",()->surveyTurbine(level,core));}
    private static Output surveyTurbine(ServerLevel level,BlockPos core){
        BlockState state=level.getBlockState(core);
        if(!(state.getBlock() instanceof MachineBlock machine)||!machine.whole(level,core,state))return Output.fault("the water turbine is not whole: it needs its full space, "+(state.getBlock() instanceof MachineBlock m?m.size(state).text():"clear"));
        var cells=new HashSet<>(machine.cells(core,state));int foot=core.getY();
        var intake=new HashSet<BlockPos>();
        for(BlockPos cell:cells)for(Direction direction:Direction.values()){if(direction==Direction.DOWN)continue;BlockPos next=cell.relative(direction);if(!cells.contains(next)&&still(level,next))intake.add(next);}
        if(intake.isEmpty())return Output.fault("the water turbine has no headwater: the still water of a reservoir must stand against it");
        // Water may stand against both faces: the higher body is the headwater, and anything else is the tailrace.
        Reservoir reservoir=null;var sorted=new HashSet<BlockPos>();
        for(BlockPos start:intake){
            if(sorted.contains(start))continue;
            Reservoir body=reservoir(level,core,java.util.List.of(start));sorted.addAll(body.water());
            if(reservoir==null||body.surface()>reservoir.surface()||body.surface()==reservoir.surface()&&body.water().size()>reservoir.water().size())reservoir=body;
        }
        // Of the ways out at its foot, the turbine discharges to the lowest water.
        int tail=Integer.MAX_VALUE;
        for(BlockPos cell:cells){
            if(cell.getY()!=foot)continue;
            for(Direction direction:Direction.Plane.HORIZONTAL){
                BlockPos next=cell.relative(direction);if(cells.contains(next)||reservoir.water().contains(next)||!level.getBlockState(next).getCollisionShape(level,next).isEmpty())continue;
                int stands=tailwater(level,next,foot,cells,reservoir);if(stands>=0)tail=Math.min(tail,stands);
            }
        }
        if(tail==Integer.MAX_VALUE)return Output.fault("the water turbine has no tailrace: an open channel must lead away from its foot, on the side away from the reservoir, and run out under the open sky");
        int head=reservoir.surface()+1-tail;
        if(head<LEAST_HEAD)return Output.fault("the water turbine has a head of only "+head+" m: the reservoir's surface must stand at least "+LEAST_HEAD+" m above the tailwater");
        Dam dam=dam(level,core,reservoir);if(dam.fault()!=null)return Output.fault(dam.fault());
        // Turbines on the same water share what it gives, wherever along its shore they stand.
        var sharing=new HashSet<BlockPos>();var block=state.getBlock();
        for(BlockPos at:reservoir.water())for(Direction direction:Direction.values()){
            BlockPos next=at.relative(direction);if(reservoir.water().contains(next))continue;BlockState other=level.getBlockState(next);
            if(other.is(block)){BlockPos its=machine.corePos(next,other);if(machine.whole(level,its,level.getBlockState(its)))sharing.add(its);}
        }
        // A bigger runner passes more water, as the square of its size, and takes that share of what the reservoir gives.
        int runners=Math.max(1,sharing.size());double passes=runnerFlow(machine,state),all=0;
        for(BlockPos its:sharing)all+=runnerFlow(machine,level.getBlockState(its));
        double supply=flow(reservoir),each=Math.min(passes,supply*passes/Math.max(passes,all)),kilowatts=9.81*each*head*EFFICIENCY;
        return new Output(kilowatts,null,String.format(java.util.Locale.ROOT,"head %d m, %.2f m3/s of %.2f from %d m2 of reservoir%s: %.0f kW",head,each,supply,reservoir.area(),reservoir.river()?" on a river":"",kilowatts));
    }

    /** The most water a runner of this size passes, in cubic metres a second: two for the two-metre runner, and as the
     *  square of its size beyond that. */
    public static double runnerFlow(MachineBlock machine,BlockState state){double across=machine.size(state).w()/2d;return RUNNER_FLOW*across*across;}
    /** How hard it blows at a height, in metres a second: a breeze in fair weather that freshens and drops through the
     *  day, half a gale in rain and a gale in a storm, and stronger the higher above the ground. */
    public static double wind(ServerLevel level,BlockPos at,int height){
        double base=level.isThundering()?14:level.isRaining()?9:5.5;
        long spell=Math.floorDiv(dev.qube.spawn_9b5fbb9.survival.SurvivalApi.calendar(level),3000L)*31+(at.getX()>>6)*17L+(at.getZ()>>6)*13L;
        double gust=.7+.6*((Math.floorMod(spell*2654435761L,1000L))/999d);
        return base*gust*Math.pow(Math.max(1,height)/10d,.14);
    }
    /** A wind rotor: its hub height, the air it stands in, and what it gives in this wind. */
    public static Output rotor(ServerLevel level,BlockPos hub){return cached(level,hub,"rotor",()->surveyRotor(level,hub));}
    private static Output surveyRotor(ServerLevel level,BlockPos hub){
        BlockState state=level.getBlockState(hub);
        if(!(state.getBlock() instanceof MachineBlock machine)||!machine.whole(level,hub,state))return Output.fault("the wind rotor is not whole: its disc needs clear air "+(state.getBlock() instanceof MachineBlock m?m.size(state).text():""));
        Direction facing=state.getValue(MachineBlock.FACING),across=facing.getClockWise();
        int ground=level.getMinY();
        for(Direction direction:Direction.Plane.HORIZONTAL){BlockPos out=hub.relative(direction,8);if(level.hasChunkAt(out))ground=Math.max(ground,level.getHeight(Heightmap.Types.MOTION_BLOCKING_NO_LEAVES,out.getX(),out.getZ()));}
        int height=hub.getY()-ground,half=machine.size(state).w()/2,least=LEAST_HUB+half-4;
        if(height<least)return Output.fault("the wind rotor's hub is only "+height+" m above the ground around it: raise the tower until it is at least "+least);
        int blocked=0;
        for(int z=-4;z<=4;z++){
            if(z==0)continue;
            for(int x=-half;x<=half;x++)for(int y=-half;y<=half;y++){
                // Behind the hub stand the nacelle and the tower that carries it.
                if(z<0&&Math.abs(x)<=1&&y<=1)continue;
                BlockPos at=hub.relative(across,x).above(y).relative(facing,z);
                if(!level.getBlockState(at).getCollisionShape(level,at).isEmpty())blocked++;
            }
        }
        if(blocked>0)return Output.fault("the wind rotor stands in dead air: "+blocked+" blocks within four of its disc, before or behind, break the wind (only the tower behind the hub may stand there)");
        // What a rotor takes from the wind goes with the area it sweeps, and so does what its gear is rated to carry.
        double wide=machine.size(state).w(),swept=Math.PI*wide*wide/4,speed=wind(level,hub,height);
        double kilowatts=Math.min(WIND_RATED*swept/SWEPT,.5*1.225*swept*speed*speed*speed*POWER_COEFFICIENT/1000);
        return new Output(kilowatts,null,String.format(java.util.Locale.ROOT,"%.0f m rotor, hub %d m up, wind %.1f m/s: %.1f kW",wide,height,speed,kilowatts));
    }
}
