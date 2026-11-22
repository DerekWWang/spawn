package dev.qube.spawn_9b5fbb9.industry;

import java.util.*;
import dev.qube.spawn_9b5fbb9.content.SurvivalContent;
import dev.qube.spawn_9b5fbb9.survival.SurvivalApi;
import net.minecraft.core.BlockPos;
import net.minecraft.core.Direction;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.tags.BlockTags;
import net.minecraft.tags.FluidTags;
import net.minecraft.world.entity.EquipmentSlot;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.Blocks;
import net.minecraft.world.level.block.DoorBlock;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.phys.AABB;

/** Site rules. A works is only a tool; what it can make depends on the plant physically built around
 * it. How a building looks is the builder's business, but a furnace needs its refractory hearth and
 * flue, a machine shop its engine, an electric process a running power station on the end of a cable,
 * and semiconductor work a sealed, filtered, powered cleanroom of sufficient size. */
public final class Facility {
    private Facility(){}
    private static Block plant(String id){return IndustrialContent.PLANT_BLOCKS.get(id).get();}
    private static int count(ServerLevel level,BlockPos centre,Block block,int radius){
        int found=0;for(BlockPos pos:BlockPos.betweenClosed(centre.offset(-radius,-radius,-radius),centre.offset(radius,radius,radius))){BlockState state=level.getBlockState(pos);if(state.is(block)&&MachineBlock.sound(level,pos,state))found++;}return found;
    }
    static BlockPos nearest(ServerLevel level,BlockPos centre,Block block,int radius){
        BlockPos best=null;double distance=Double.MAX_VALUE;
        for(BlockPos pos:BlockPos.betweenClosed(centre.offset(-radius,-radius,-radius),centre.offset(radius,radius,radius))){BlockState state=level.getBlockState(pos);if(state.is(block)&&pos.distSqr(centre)<distance&&MachineBlock.sound(level,pos,state)){distance=pos.distSqr(centre);best=pos.immutable();}}
        return best;
    }
    /** Nothing with a collision shape in this cell or the 64 above it. Scanned directly: the light engine lags behind building. */
    public static boolean open(ServerLevel level,BlockPos cell){
        var cursor=cell.mutable();
        for(int rise=0;rise<=64&&cursor.getY()<=level.getMaxY();rise++,cursor.move(Direction.UP))if(!level.getBlockState(cursor).getCollisionShape(level,cursor).isEmpty())return false;
        return true;
    }
    public static boolean roofed(ServerLevel level,BlockPos pos){return !open(level,pos.above());}
    public static boolean water(ServerLevel level,BlockPos centre,int radius){
        for(BlockPos pos:BlockPos.betweenClosed(centre.offset(-radius,-radius,-radius),centre.offset(radius,radius,radius)))if(level.getFluidState(pos).is(FluidTags.WATER))return true;return false;
    }
    /** Height of the tallest chimney stack standing within three blocks whose top is open to the sky. */
    public static int chimney(ServerLevel level,BlockPos centre){
        Block chimney=plant("chimney");int tallest=0;
        for(BlockPos pos:BlockPos.betweenClosed(centre.offset(-3,-3,-3),centre.offset(3,3,3))){
            if(!level.getBlockState(pos).is(chimney)||level.getBlockState(pos.below()).is(chimney))continue;
            int height=1;BlockPos top=pos.immutable();while(height<64&&level.getBlockState(top.above()).is(chimney)){top=top.above();height++;}
            if(open(level,top.above()))tallest=Math.max(tallest,height);
        }
        return tallest;
    }
    /** A stationary steam engine within six blocks, with its boiler, a flue for the boiler and feed water. */
    public static String engine(ServerLevel level,BlockPos centre){
        BlockPos engine=nearest(level,centre,plant("stationary_engine"),6);if(engine==null)return "a stationary steam engine within six blocks";
        BlockPos boiler=nearest(level,engine,plant("steam_boiler"),3);if(boiler==null)return "a steam boiler within three blocks of the engine";
        if(chimney(level,boiler)<4)return "a chimney stack at least 4 high, open to the sky, within three blocks of the boiler";
        if(!water(level,boiler,6))return "feed water within six blocks of the boiler";
        return "";
    }
    // ---- Electricity ------------------------------------------------------------------------------------
    public static final int GENERATOR_KW=35,CABLE_LIMIT=1600,CABLE_LOSS_RUN=5000;
    /** A power station on the end of a cable run, and the length of that run in blocks. */
    public record Feed(WorksEntity station,int length){}
    /** Follows cable ducts from a consumer to the nearest power station switchboard, at most a mile of cable. */
    public static Feed feed(ServerLevel level,BlockPos consumer){
        Block cable=plant("power_cable");var queue=new ArrayDeque<BlockPos>();var depth=new HashMap<BlockPos,Integer>();queue.add(consumer);depth.put(consumer,0);
        while(!queue.isEmpty()&&depth.size()<12000){
            BlockPos at=queue.poll();int length=depth.get(at);if(length>=CABLE_LIMIT)continue;
            for(Direction direction:Direction.values()){
                BlockPos next=at.relative(direction);if(depth.containsKey(next)||!level.hasChunkAt(next))continue;
                BlockState state=level.getBlockState(next);
                if(state.is(cable)){depth.put(next,length+1);queue.add(next);}
                else if(level.getBlockEntity(next) instanceof WorksEntity works&&works.station().equals("power_station"))return new Feed(works,length);
            }
        }
        return null;
    }
    public static WorksEntity station(ServerLevel level,BlockPos consumer){Feed feed=feed(level,consumer);return feed==null?null:feed.station();}
    /** What a power station can give. A generating set is a dynamo and something to turn it: a stationary steam engine
     *  (35 kW, and coal), a water turbine at the foot of a dam, or a wind rotor at the head of a tower. Dynamos stand within
     *  three blocks of the switchboard, or anywhere along a cable duct that runs to it, since water and wind are taken where
     *  they are found; the prime mover stands within four blocks of its dynamo.
     *  @param steam kilowatts from steam sets, which burn the station's fuel
     *  @param free kilowatts from water and wind, which burn nothing
     *  @param dynamos generators found, whether or not anything turns them */
    public record Supply(int steam,int free,int dynamos,String fault,List<String> sets){public int capacity(){return steam+free;}}
    private static final int SUPPLY_CABLE=600;
    /** One generating set feeds one switchboard. The first station to count a dynamo or its prime mover keeps it for as
     *  long as it goes on reading it; another station in reach finds it spoken for. */
    private record Claim(BlockPos station,long at){}
    private static final java.util.Map<String,Claim> CLAIMS=new HashMap<>();
    static void forget(){CLAIMS.clear();}
    private static boolean claim(ServerLevel level,BlockPos plant,BlockPos station){
        String key=level.dimension().identifier()+" "+plant.asLong();long now=level.getGameTime();Claim held=CLAIMS.get(key);
        if(held!=null&&!held.station().equals(station)&&now>=held.at()&&now-held.at()<300&&level.hasChunkAt(held.station())&&level.getBlockEntity(held.station()) instanceof WorksEntity other&&other.station().equals("power_station"))return false;
        if(CLAIMS.size()>4096)CLAIMS.clear();
        CLAIMS.put(key,new Claim(station.immutable(),now));return true;
    }
    public static Supply supply(ServerLevel level,WorksEntity station){
        long now=level.getGameTime();if(station.supply!=null&&now>=station.supplyAt&&now-station.supplyAt<100)return station.supply;
        station.supply=surveySupply(level,station);station.supplyAt=now;return station.supply;
    }
    private static Supply surveySupply(ServerLevel level,WorksEntity station){
        BlockPos pos=station.getBlockPos();Block generator=plant("generator"),cable=plant("power_cable");
        // A station is read every second by everything it feeds, from as far as a mile of cable away. Its plant is
        // looked at only where the country is loaded: asking after a block that is not would load it, there and then.
        if(!level.hasChunksAt(pos.offset(-10,0,-10),pos.offset(10,0,10)))return new Supply(0,0,0,"the power station stands at the edge of loaded country and cannot be reached",List.of());
        var dynamos=new java.util.LinkedHashSet<BlockPos>();
        for(BlockPos at:BlockPos.betweenClosed(pos.offset(-3,-3,-3),pos.offset(3,3,3))){BlockState state=level.getBlockState(at);if(state.is(generator)&&MachineBlock.sound(level,at,state))dynamos.add(at.immutable());}
        var seen=new HashSet<BlockPos>();var queue=new ArrayDeque<BlockPos>();seen.add(pos);queue.add(pos);
        while(!queue.isEmpty()&&seen.size()<SUPPLY_CABLE){
            BlockPos at=queue.poll();
            for(Direction direction:Direction.values()){
                BlockPos next=at.relative(direction);if(seen.contains(next)||!level.hasChunkAt(next))continue;BlockState state=level.getBlockState(next);
                if(state.is(cable)){seen.add(next);queue.add(next);}
                else if(state.getBlock() instanceof MachineBlock machine&&state.is(generator)){BlockPos core=machine.corePos(next,state);if(machine.whole(level,core,level.getBlockState(core)))dynamos.add(core);}
            }
        }
        if(dynamos.isEmpty())return new Supply(0,0,0,"the power station has no generator: one within three blocks of the switchboard, or on a cable duct that runs to it",List.of());
        dynamos.removeIf(dynamo->!claim(level,dynamo,pos));
        if(dynamos.isEmpty())return new Supply(0,0,0,"every generator in reach of this switchboard already feeds another power station",List.of());
        // What each prime mover still has to give, and why the ones that give nothing do not.
        var left=new HashMap<BlockPos,Double>();var burns=new HashSet<BlockPos>();var faults=new ArrayList<String>();var sets=new ArrayList<String>();double steam=0,free=0;
        Block engine=plant("stationary_engine"),turbine=plant("francis_turbine"),rotor=plant("wind_rotor");
        for(BlockPos dynamo:dynamos){
            // A set at the far end of a cable is looked at only where the country round it is loaded.
            if(!level.hasChunksAt(dynamo.offset(-10,0,-10),dynamo.offset(10,0,10))){faults.add("a generating set stands at the edge of loaded country and cannot be reached");continue;}
            BlockPos best=null;double most=0;
            for(BlockPos at:BlockPos.betweenClosed(dynamo.offset(-4,-4,-4),dynamo.offset(4,4,4))){
                BlockState state=level.getBlockState(at);if(!(state.is(engine)||state.is(turbine)||state.is(rotor))||!MachineBlock.sound(level,at,state))continue;
                BlockPos mover=at.immutable();
                if(!left.containsKey(mover)){
                    if(!claim(level,mover,pos)){faults.add("the "+state.getBlock().getName().getString().toLowerCase(java.util.Locale.ROOT)+" beside this station's dynamo already turns another power station's");left.put(mover,0d);}
                    else if(state.is(engine)){String fault=steamFault(level,mover,pos);if(!fault.isEmpty())faults.add(fault);left.put(mover,fault.isEmpty()?(double)GENERATOR_KW:0d);if(fault.isEmpty())burns.add(mover);}
                    else{Hydro.Output output=state.is(turbine)?Hydro.turbine(level,mover):Hydro.rotor(level,mover);if(output.fault()!=null)faults.add(output.fault());else sets.add(output.detail());left.put(mover,output.kilowatts());}
                }
                if(left.get(mover)>most){most=left.get(mover);best=mover;}
            }
            if(best==null)continue;
            double taken=Math.min(GENERATOR_KW,most);left.put(best,most-taken);if(burns.contains(best))steam+=taken;else free+=taken;
        }
        int steamKw=(int)Math.floor(steam+1e-6),freeKw=(int)Math.floor(free+1e-6);String fault="";
        if(steamKw+freeKw<=0)fault=faults.isEmpty()?"each generator needs something to turn it within four blocks: a stationary engine, a water turbine or a wind rotor":faults.get(0);
        return new Supply(steamKw,freeKw,dynamos.size(),fault,List.copyOf(sets));
    }
    /** Why a stationary engine cannot turn a dynamo: it wants its boiler, the boiler a tall flue and feed water. */
    private static String steamFault(ServerLevel level,BlockPos engine,BlockPos station){
        BlockPos boiler=nearest(level,engine,plant("steam_boiler"),4);if(boiler==null)boiler=nearest(level,station,plant("steam_boiler"),4);
        if(boiler==null)return "the power station has no steam boiler within four blocks of its engine";
        if(chimney(level,boiler)<6)return "the power station boiler needs a chimney stack at least 6 high, open to the sky";
        if(!water(level,boiler,6))return "the power station boiler has no feed water within six blocks";
        return "";
    }
    public static int generators(ServerLevel level,WorksEntity station){return supply(level,station).dynamos();}
    /** Why a power station cannot run; empty when it can. Water and wind need no fuel; steam does. */
    public static String stationFault(ServerLevel level,WorksEntity station){
        Supply supply=supply(level,station);if(!supply.fault().isEmpty())return supply.fault();
        if(supply.free()<=0&&station.fuel<=0)return "the power station has no fuel";
        return "";
    }
    /** Draws one second of load in kilowatts. A steam set gives 35 kW, what a fifty-horsepower engine can turn; a turbine or a
     * rotor gives what its water or wind does, 35 kW to a dynamo. Low-voltage direct current loses about two percent in every
     * hundred metres of feeder, so a station serves the mile around it and no more. Water and wind are drawn on first and burn
     * nothing; early steam plant burns 2.5 kg of coal to the kilowatt-hour, which is 16 fuel ticks a second per kilowatt.
     * {@code share} scales the energy (not the capacity) to the work done this second. */
    public static boolean draw(ServerLevel level,BlockPos consumer,int kilowatts,double share){
        Feed feed=feed(level,consumer);if(feed==null||!stationFault(level,feed.station()).isEmpty())return false;
        WorksEntity station=feed.station();Supply supply=supply(level,station);int demand=(int)Math.ceil(kilowatts*(1+feed.length()/(double)CABLE_LOSS_RUN));
        long stamp=level.getGameTime()/20;if(station.loadStamp!=stamp){station.loadStamp=stamp;station.loadUsed=0;}
        int capacity=supply.free()+(station.fuel>0?supply.steam():0);if(station.loadUsed+demand>capacity)return false;
        int fired=Math.max(0,station.loadUsed+demand-supply.free())-Math.max(0,station.loadUsed-supply.free());
        long burn=fired<=0?0:Math.max(1,Math.round(16d*fired*Math.clamp(share,0d,10d)));
        if(station.fuel<burn)return false;
        station.loadUsed+=demand;station.fuel-=burn;station.setChanged();return true;
    }
    public static boolean draw(ServerLevel level,BlockPos consumer,int kilowatts){return draw(level,consumer,kilowatts,1);}
    // ---- Built plant: a furnace stack and a lead chamber are laid up, not set down ------------------------------------
    private static final Direction[] AROUND={Direction.NORTH,Direction.EAST,Direction.SOUTH,Direction.WEST};
    /** The widest a shaft may be inside its lining, in cells of one course: five across. */
    private static final int SHAFT_CELLS=25;
    /** Height of the tallest firebrick-lined shaft within four blocks: a hollow one to five blocks across, standing on a
     *  firebrick hearth, with firebrick all round it at every course. The lining is what holds the heat; what is built
     *  outside it is the builder's business, and the shaft may narrow or widen as it rises. A course with a gap in it (a
     *  tuyere, a tap hole, a charging door) ends the measure, so those go in the hearth course's outer wall or above the
     *  lining. */
    public static int shaft(ServerLevel level,BlockPos centre){
        Block brick=plant("firebrick");int tallest=0;var measured=new HashSet<BlockPos>();
        for(BlockPos pos:BlockPos.betweenClosed(centre.offset(-4,-4,-4),centre.offset(4,4,4))){
            if(!level.getBlockState(pos).is(brick)||measured.contains(pos.above())||!hollow(level,pos.above()))continue;
            var course=course(level,pos.above(),brick);if(course==null)continue;
            measured.addAll(course);
            boolean hearth=true;for(BlockPos cell:course)if(!level.getBlockState(cell.below()).is(brick)){hearth=false;break;}
            if(!hearth)continue;
            int height=0;
            while(course!=null&&height<32){
                height++;BlockPos up=null;
                for(BlockPos cell:course){if(!hollow(level,cell.above())){up=null;break;}up=cell.above();}
                course=up==null?null:course(level,up,brick);
            }
            tallest=Math.max(tallest,height);
        }
        return tallest;
    }
    /** The hollow of one course of a shaft, from any cell of it; null unless firebrick closes it all the way round. */
    private static HashSet<BlockPos> course(ServerLevel level,BlockPos start,Block brick){
        var cells=new HashSet<BlockPos>();var queue=new ArrayDeque<BlockPos>();cells.add(start.immutable());queue.add(start.immutable());
        while(!queue.isEmpty()){
            BlockPos at=queue.poll();
            for(Direction side:AROUND){
                BlockPos next=at.relative(side);if(cells.contains(next))continue;
                if(hollow(level,next)){if(cells.size()>=SHAFT_CELLS)return null;cells.add(next);queue.add(next);}
                else if(!level.getBlockState(next).is(brick))return null;
            }
        }
        return cells;
    }
    private static boolean hollow(ServerLevel level,BlockPos pos){return level.getBlockState(pos).getCollisionShape(level,pos).isEmpty();}
    /** Cubic metres inside the largest sealed chamber lined with lead sheet within five blocks: an empty space with lead
     *  on every side of it, above and below. Acid gas eats anything else it can reach. */
    public static int chamber(ServerLevel level,BlockPos centre){
        Block lead=plant("lead_chamber");var seen=new HashSet<BlockPos>();int largest=0;
        for(BlockPos pos:BlockPos.betweenClosed(centre.offset(-5,-5,-5),centre.offset(5,5,5))){
            if(!level.getBlockState(pos).is(lead))continue;
            for(Direction direction:Direction.values()){
                BlockPos start=pos.relative(direction);if(seen.contains(start)||!hollow(level,start))continue;
                var inside=new HashSet<BlockPos>();var queue=new ArrayDeque<BlockPos>();inside.add(start);queue.add(start);boolean sealed=true;
                while(!queue.isEmpty()&&sealed){
                    BlockPos at=queue.poll();
                    for(Direction side:Direction.values()){
                        BlockPos next=at.relative(side);if(inside.contains(next))continue;
                        if(level.getBlockState(next).is(lead))continue;
                        if(!hollow(level,next)||inside.size()>=216){sealed=false;break;}
                        inside.add(next);queue.add(next);
                    }
                }
                seen.addAll(inside);if(sealed)largest=Math.max(largest,inside.size());
            }
        }
        return largest;
    }
    /** Roofed working floor joined to the works: cells at its level with solid ground beneath, standing room or plant on
     * them, and cover overhead. Machines stand on floor too. Counting stops once {@code enough} is found. */
    public static int floor(ServerLevel level,BlockPos origin,int enough){
        var seen=new HashSet<BlockPos>();var queue=new ArrayDeque<BlockPos>();seen.add(origin);queue.add(origin);int area=0;
        while(!queue.isEmpty()&&area<enough){
            BlockPos at=queue.poll();
            if(!at.equals(origin)){
                if(Math.abs(at.getX()-origin.getX())>12||Math.abs(at.getZ()-origin.getZ())>12||!level.hasChunkAt(at))continue;
                BlockState state=level.getBlockState(at);boolean plant=state.getBlock() instanceof WorksBlock||IndustrialContent.PLANT_BLOCKS.values().stream().anyMatch(holder->holder.get()==state.getBlock());
                if(!plant&&(!state.getCollisionShape(level,at).isEmpty()||!level.getBlockState(at.above()).getCollisionShape(level,at.above()).isEmpty()))continue;
                if(!level.getBlockState(at.below()).isFaceSturdy(level,at.below(),Direction.UP)||!roofed(level,plant?at:at.above()))continue;
            }else if(!roofed(level,origin))continue;
            area++;
            for(Direction direction:Direction.Plane.HORIZONTAL){BlockPos next=at.relative(direction);if(seen.add(next))queue.add(next);}
        }
        return area;
    }
    // ---- Cleanroom --------------------------------------------------------------------------------------
    public record Cleanroom(List<String> faults,boolean doorOpen,int unsuited,int floorArea,int filters,java.util.Set<BlockPos> inside){}
    /** Fabrication machines that work on the bare wafer: they must stand inside the clean room itself. Pumps and water plant may stand outside it. */
    public static final java.util.Set<String> CLEAN_PLANT=java.util.Set.of("lithography_stepper","diffusion_furnace","wire_bonder");
    private static boolean interior(ServerLevel level,BlockPos pos,BlockState state){
        if(state.isAir()||state.getCollisionShape(level,pos).isEmpty()&&!(state.getBlock() instanceof DoorBlock))return true;
        Block block=state.getBlock();if(block instanceof WorksBlock)return true;
        for(var entry:IndustrialContent.PLANT_BLOCKS.entrySet())if(entry.getValue().get()==block)return !entry.getKey().equals("cleanroom_panel")&&!entry.getKey().equals("filter_unit")&&!entry.getKey().equals("power_cable");
        return false;
    }
    /** Surveys the room a works stands in: sealed shell of clean materials, size, ceiling filter coverage, airlock and occupants. */
    public static Cleanroom cleanroom(ServerLevel level,BlockPos origin){
        var faults=new ArrayList<String>();var inside=new HashSet<BlockPos>();var shell=new HashSet<BlockPos>();var queue=new ArrayDeque<BlockPos>();
        inside.add(origin);queue.add(origin);boolean leak=false;
        while(!queue.isEmpty()&&!leak){
            BlockPos at=queue.poll();
            for(Direction direction:Direction.values()){
                BlockPos next=at.relative(direction);if(inside.contains(next))continue;
                if(!interior(level,next,level.getBlockState(next))){shell.add(next);continue;}
                if(Math.abs(next.getX()-origin.getX())>14||Math.abs(next.getZ()-origin.getZ())>14||Math.abs(next.getY()-origin.getY())>7||inside.size()>2400){leak=true;break;}
                inside.add(next);queue.add(next);
            }
        }
        if(leak){faults.add("the room is not sealed (or is larger than 15 x 15 x 7)");return new Cleanroom(faults,false,0,0,0,java.util.Set.of());}
        int minX=Integer.MAX_VALUE,minY=Integer.MAX_VALUE,minZ=Integer.MAX_VALUE,maxX=Integer.MIN_VALUE,maxY=Integer.MIN_VALUE,maxZ=Integer.MIN_VALUE;
        for(BlockPos pos:inside){minX=Math.min(minX,pos.getX());maxX=Math.max(maxX,pos.getX());minY=Math.min(minY,pos.getY());maxY=Math.max(maxY,pos.getY());minZ=Math.min(minZ,pos.getZ());maxZ=Math.max(maxZ,pos.getZ());}
        int dx=maxX-minX+1,dy=maxY-minY+1,dz=maxZ-minZ+1,area=dx*dz;
        if(dx<5||dz<5||dy<3)faults.add("the clean space must be at least 5 x 5 and 3 high inside (it is "+dx+" x "+dz+" x "+dy+")");
        Block panel=plant("cleanroom_panel"),filter=plant("filter_unit");int filters=0,doors=0,dirty=0;boolean open=false;String example="";
        for(BlockPos pos:shell){
            BlockState state=level.getBlockState(pos);
            if(state.is(filter)){if(pos.getY()>maxY)filters++;continue;}
            // Cable ducts pass through the shell as sealed penetrations.
            if(state.is(panel)||state.is(BlockTags.IMPERMEABLE)||state.is(plant("power_cable")))continue;
            if(state.is(Blocks.IRON_DOOR)){doors++;open|=state.getValue(DoorBlock.OPEN);continue;}
            if(dirty++==0)example=state.getBlock().getName().getString()+" at "+pos.toShortString();
        }
        if(dirty>0)faults.add(dirty+" shell blocks shed particles (for example "+example+"); walls, floor and ceiling must be cleanroom panel, glass, filter units or an iron door");
        int needed=(area+3)/4;
        if(filters<needed)faults.add("ceiling filter coverage too low: "+filters+" filter units for "+area+" square blocks of floor (needs "+needed+")");
        if(doors==0)faults.add("no iron door: a cleanroom is entered through a closed airlock door");
        int unsuited=0;var suit=SurvivalContent.item("cleanroom_suit");
        for(LivingEntity person:level.getEntitiesOfClass(LivingEntity.class,new AABB(minX,minY,minZ,maxX+1,maxY+1,maxZ+1),SurvivalApi::isHumanoid))if(person.isAlive()&&!person.getItemBySlot(EquipmentSlot.CHEST).is(suit)&&!SurvivalApi.exempt(person))unsuited++;
        return new Cleanroom(faults,open,unsuited,area,filters,inside);
    }
    // ---- A works' whole site ------------------------------------------------------------------------------
    /** Everything the selected recipe needs from the site that is not there. Cleanliness is tracked by the works itself. */
    public static List<String> unmet(ServerLevel level,WorksEntity works,Industry.Recipe recipe){
        var missing=new ArrayList<String>();BlockPos pos=works.getBlockPos();
        // Finished goods with nowhere to go: the floor is full, and work stops until they are carried away.
        if(Yard.full(works,recipe))missing.add("room for the finished goods: "+Ledger.count(works.products,recipe.output())+" lie on the works floor; collect them, or have a store within "+Yard.REACH+" blocks with room to take them");
        // The heaviest piece the job handles must be liftable by the gear at hand.
        if(recipe.attended()){var lift=Crews.lift(level,pos,works.recipe,recipe);if(lift.fault()!=null)missing.add(lift.fault());}
        for(String need:recipe.needs()){
            int colon=need.indexOf(':');String kind=colon<0?need:need.substring(0,colon),argument=colon<0?"":need.substring(colon+1);
            switch(kind){
                case "roof"->{if(!roofed(level,pos))missing.add("a roof overhead");}
                case "floor"->{int required=Integer.parseInt(argument),have=floor(level,pos,required);if(have<required)missing.add(required+" square metres of roofed working floor around the works (has "+have+")");}
                case "water"->{if(!water(level,pos,6))missing.add("water within six blocks");}
                case "blast"->{if(!water(level,pos,4)&&nearest(level,pos,plant("stationary_engine"),6)==null)missing.add("blast: a water wheel (water within four blocks) or a stationary engine");}
                case "engine"->{String fault=engine(level,pos);if(!fault.isEmpty())missing.add(fault);}
                case "chimney"->{int height=chimney(level,pos),required=Integer.parseInt(argument);if(height<required)missing.add("a chimney stack at least "+required+" high within three blocks, open to the sky (tallest is "+height+")");}
                case "firebrick"->{int required=(Integer.parseInt(argument)+7)/8,have=shaft(level,pos);if(have<required)missing.add("a furnace stack within four blocks: a hollow shaft on a firebrick hearth, lined with firebrick on all four sides for "+required+" courses (the tallest is "+have+")");}
                case "lead_chamber"->{int required=Integer.parseInt(argument),have=chamber(level,pos);if(have<required)missing.add("a lead chamber within five blocks: an empty space of at least "+required+" cubic metres sealed on every side with lead sheet (the largest is "+have+")");}
                case "equip"->{
                    Block machine=plant(argument);String name=machine.getName().getString();
                    if(nearest(level,pos,machine,5)==null)missing.add("a "+name+" within five blocks, whole and with room for all of it");
                    else if(recipe.needs().contains("cleanroom")&&CLEAN_PLANT.contains(argument)&&works.cleanFaults.isEmpty()){
                        boolean inside=false;
                        for(BlockPos at:BlockPos.betweenClosed(pos.offset(-5,-5,-5),pos.offset(5,5,5))){BlockState state=level.getBlockState(at);if(state.is(machine)&&MachineBlock.sound(level,at,state)&&works.cleanInside.contains(at)){inside=true;break;}}
                        if(!inside)missing.add("the "+name+" must stand inside the cleanroom with the works, not outside its wall");
                    }
                }
                case "electric"->{
                    WorksEntity station=station(level,pos);
                    if(station==null)missing.add("a cable duct run to a power station switchboard");
                    else{String fault=stationFault(level,station);if(!fault.isEmpty())missing.add(fault);}
                }
                case "cleanroom"->{
                    if(!works.cleanFaults.isEmpty())missing.addAll(works.cleanFaults);
                    else if(works.cleanliness<95)missing.add("cleanliness "+Math.round(works.cleanliness)+"% (lithography needs 95%): keep the door shut, the filters powered and everyone inside suited");
                }
                default->missing.add("unknown site requirement "+need);
            }
        }
        return missing;
    }
}
