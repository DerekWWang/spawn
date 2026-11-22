package dev.qube.spawn_9b5fbb9.industry;

import java.util.*;
import net.minecraft.core.BlockPos;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.state.BlockState;

/**
 * Who a job needs at once, and why. Every hand a heavy job asks for stands at a named post that has to be filled at
 * the same moment as the others, or is there to lift the heaviest piece the job handles. Nobody is asked for by rule of
 * thumb: a post is a task that cannot wait while another is done (the filler charging the top while the founder works
 * the hearth), and the lifting hands follow from the piece's weight and the gear at hand.
 * <ul>
 * <li><b>Posts.</b> Each recipe names its posts. The first is the lead, who must have the recipe's skill; the others may
 *     be labourers. A labour-saving machine standing within eight blocks, powered if it needs power (and with any gear it
 *     works with), takes over the posts it was built to replace.</li>
 * <li><b>Lifting.</b> One person lifts and places a hundredweight (50 kg), and four can get a grip on one piece. Rope
 *     tackle hung from a roof beam (or the head of the sheerlegs) raises 100 kg for each hand on the fall, friction
 *     allowed for, with one more to guide, up to four on a fall. Heavier pieces need gear: sheerlegs with a crab winch
 *     (two at the handles and one guiding, five tonnes), a set of four screw jacks (one at each, forty tonnes, raised in
 *     place), a chain hoist under a roof (one hand, a tonne) or an overhead travelling crane (a driver and a slinger,
 *     twenty tonnes). A hot load (a full ladle) never goes on hemp: only chain gear takes it. Timber and stone in the block
 *     are rolled and levered, and bulk goods go by barrow and basket, so only made pieces count.</li>
 * <li><b>At once.</b> The job wants the larger of its posts and its lifting crew: when the piece is lifted every post
 *     stops and lends a hand.</li>
 * <li><b>Shifts and fires that cannot stop.</b> Nobody gives more than twelve hours of works labour in a day. A furnace in
 *     blast or a glass furnace at heat cannot be walked away from: left unattended it is lost (twelve hours for a charcoal
 *     furnace before the iron and slag rise to the tuyeres, eight for a coke furnace that casts every few hours, six for a
 *     glass furnace whose pots crack as it cools, a day for an electric smelting furnace). A fire burning round the clock
 *     therefore needs a second gang to relieve the first, or banking: a charge of fuel, the blast off and the tuyeres
 *     stopped with clay, which holds a blast furnace two weeks and takes six hours to blow in again.</li>
 * </ul>
 */
public final class Crews {
    private Crews(){}
    /** A hundredweight: the load one man was expected to lift and place, and the unit sacks and loads were reckoned in. */
    public static final double MAN_KG=50;
    /** Hands that can get a grip on one compact piece. */
    public static final int GRIP=4;
    /** Rope tackle: a man keeps up a pull of about 40 kg; a three-part purchase, less a tenth a sheave for friction, makes it 100. */
    public static final double TACKLE_KG=100;
    public static final int FALL=4;
    public static final double SHEERLEGS_KG=5000,JACKS_KG=40000,HOIST_KG=1000,CRANE_KG=20000;
    public static final int SHEERLEGS_HANDS=3,JACKS_HANDS=4,HOIST_HANDS=1,CRANE_HANDS=2;
    /** Machines and lifting gear serve a works from within this many blocks. */
    public static final int REACH=8;
    /** Hours of works labour one body gives in a day (1,000 ticks to the hour): the twelve-hour turn of the furnace trades. */
    public static final long SHIFT=12000;
    /** A banked blast furnace holds two weeks, and takes six hours of its gang's work to blow in again. */
    public static final long BANK_HOLD=14*24000L,BLOW_IN=6000;
    /** Hours away from the works that make a hand fresh for another shift. */
    public static final long REST=8000;
    /** Blast furnaces can be banked; a glass furnace's pots crack and an arc furnace's charge freezes if they are let down. */
    public static final Set<String> BANKABLE=Set.of("pig_iron_charcoal","pig_iron");
    /** Machines that need an engine (or a power station) to drive them, and those that need electricity. */
    public static final Set<String> STEAM=Set.of("overhead_crane","hydraulic_riveter","roller_table"),ELECTRIC=Set.of("bottle_machine");
    /** The lifting gear and labour-saving machines, in the order they came. */
    public static final List<String> MACHINES=List.of("sheerlegs","screw_jacks","chain_hoist","overhead_crane","hydraulic_riveter","roller_table","bottle_machine");
    /** Made things handled whole. Everything else in a bill is bulk (metal by the kilogram, fuel by the sack, stone and timber
     * by the cubic metre) and goes by barrow, basket and lever. A gun carriage rolls on its own wheels. */
    public static final Set<String> PIECES=Set.of("sleeper","vehicle_frame","cannon_barrel","bombard_barrel","boiler","steam_engine","dynamo","transformer","combustion_engine");

    /** A place at the job filled at the same time as the others. {@code machine} is what does its work instead, if anything,
     *  and {@code with} is gear that machine cannot work without. */
    public record Post(String name,int count,String why,String machine,String with){}
    /** @param chill ticks a fire that cannot stop survives without its gang; 0 for work that can wait. */
    public record Gang(List<Post> posts,double piece,String what,boolean hot,long chill){
        public int hands(){int n=0;for(Post p:posts)n+=p.count;return n;}
        public Post lead(){return posts.get(0);}
        public boolean continuous(){return chill>0;}
    }
    public record Lift(String what,double kg,String gear,int hands,String fault){}
    /** What the job needs as its site stands: the posts still to be filled, those a machine has taken, and the lift. */
    public record Need(int hands,List<Post> posts,List<String> replaced,Lift lift,boolean continuous){
        public String describe(){
            var out=new StringJoiner(", ");for(Post p:posts)out.add(p.count>1?p.count+" "+(p.name.endsWith("man")?p.name.substring(0,p.name.length()-3)+"men":p.name+"s"):p.name);
            String text=hands+" at once: "+out;
            if(lift.kg>MAN_KG)text+="; the "+lift.what+" ("+Math.round(lift.kg)+" kg) "+(lift.fault!=null?"cannot be lifted with the gear at hand":"by "+lift.gear+", "+lift.hands+" hands");
            if(!replaced.isEmpty())text+="; done by machine: "+String.join(", ",replaced);
            if(continuous)text+="; the fire cannot stop: relieve the gang before its twelve hours are up, or bank the furnace";
            return text;
        }
    }
    private static final Map<String,Gang> GANGS=new HashMap<>();
    private static final Gang SINGLE=new Gang(List.of(new Post("hand",1,"does the work",null,null)),0,null,false,0);
    private static Post post(String name,String why){return new Post(name,1,why,null,null);}
    private static Post post(String name,int count,String why){return new Post(name,count,why,null,null);}
    private static Post post(String name,String why,String machine){return new Post(name,1,why,machine,null);}
    private static Post post(String name,int count,String why,String machine){return new Post(name,count,why,machine,null);}
    private static Post post(String name,String why,String machine,String with){return new Post(name,1,why,machine,with);}
    private static void gang(String key,Post... posts){GANGS.put(key,new Gang(List.of(posts),0,null,false,0));}
    private static void gang(String key,double piece,String what,Post... posts){GANGS.put(key,new Gang(List.of(posts),piece,what,false,0));}
    private static void hot(String key,double piece,String what,Post... posts){GANGS.put(key,new Gang(List.of(posts),piece,what,true,0));}
    private static void fire(String key,double hours,Post... posts){GANGS.put(key,new Gang(List.of(posts),0,null,false,Math.round(hours*1000)));}
    static {
        // ---- Foundry ----
        gang("crucible_steel",post("melter","judges the melt and teems the steel into the mould"),post("puller-out","draws the white-hot pot from the melting hole with long tongs while the melter teems"));
        // Charcoal furnaces were charged by hand from the bridge and cast in sand to the end of their days (Hopewell, to 1883).
        fire("pig_iron_charcoal",12,post("founder","judges the burden and the blast, and when to tap (the keeper stands in his place on the other turn)"),
            post("filler","charges ore, charcoal and flux at the furnace top from the bridge"),post("gutterman","runs the iron into the sand-bed pigs and breaks them out"));
        fire("pig_iron",8,post("founder","judges the burden and the blast, and taps the iron every few hours (the keeper on the other turn)"),
            post("filler","charges ore, coke and flux at the furnace top"),post("cinder man","draws the slag at the cinder notch between casts"),post("gutterman","runs the iron into the pig beds and breaks them out"));
        gang("cannon_barrel",1500,"loam mould",post("founder","melts the bronze and taps the furnace into the mould"),post("founder's helper","opens the runners and skims the metal as it flows"));
        gang("iron_cannon_barrel",2500,"loam mould",post("founder","melts the iron and taps the furnace into the mould"),post("founder's helper","opens the runners and skims the metal as it flows"));
        gang("bombard_barrel",post("smith","holds and turns the work and judges the welding heat"),post("striker","swings the sledge on the weld"),post("second striker","strikes in turn with the first while the weld is hot"),post("blower","works the bellows to keep the heat"));
        gang("smelt_copper_ore",post("furnaceman","fires and judges the shaft furnace"),post("helper","charges ore and charcoal and draws the slag"));
        // Four hundred kilograms of bronze is an air-furnace melt, tapped straight into the moulds: nothing is carried.
        gang("cast_bronze",post("founder","melts the bronze in the air furnace and taps it into the ingot moulds"),post("helper","skims the dross and opens the runners"));
        gang("cast_round_shot",post("moulder","rams the moulds and carries the leading end of the shank ladle"),post("second at the ladle","carries the other end of the two-man shank ladle"));
        fire("glass",6,post("founder","fills the pots and judges when the metal is fit to work"),post("teaser","stokes the furnace without cease"));
        fire("soda_glass",6,post("founder","fills the pots and judges when the metal is fit to work"),post("teaser","stokes the furnace without cease"));
        gang("glass_panes",post("gaffer","blows and opens the crown or cylinder"),post("servitor","gathers the glass and keeps the pipe hot"),post("taker-in","carries each crown or cylinder to the annealing kiln while the next is blown"));
        // A hand bottle shop; the Owens machine (1903) gathers by suction, blows and delivers, and wants one attendant.
        gang("blow_bottles",post("gaffer","blows each bottle in the mould and finishes the neck (with the machine, its attendant)"),post("gatherer","gathers the glass from the pot for the next bottle","bottle_machine"),
            post("mould boy","opens and closes the split mould","bottle_machine"),post("taker-in","carries the hot bottles to the annealing lehr","bottle_machine"));
        // The ladle hung from a hydraulic crane in the middle of the pit: four and a half tonnes of steel in a lined ladle of nearly three.
        hot("steel",7250,"full ladle",post("blower","works the blast and tilts the converter from the pulpit"),post("vesselman","charges, turns down and relines the converter"),post("cupola man","melts the pig in the cupola and taps it to the converter"),post("ladleman","teems the steel into the ingot moulds"));
        gang("puddle_iron",post("puddler","rabbles the bath and balls the iron"),post("underhand","fires the grate and takes his turn at the rabble"));
        // Submerged-arc furnaces run without stopping; a day without power freezes the charge round the electrodes.
        fire("metallurgical_silicon",24,post("furnaceman","sets the electrodes and judges the charge"),post("tapper","charges the furnace and taps the metal"));
        fire("phosphorus",24,post("furnaceman","sets the electrodes and judges the charge"),post("tapper","charges the furnace and draws the slag"),post("condenser man","keeps the condenser under water and draws off the phosphorus"));
        // ---- Machine shop ----
        // The slab comes from the furnace on a bogie. The catcher's place goes to a lifting table that carries the plate back over the top rolls.
        gang("steel_plate",post("roller","sets the screws for each pass"),post("catcher","catches the plate behind the rolls and passes it back over the top","roller_table"),post("heater","draws the hot slab from the reheating furnace"));
        gang("roll_iron_plate",post("roller","sets the screws for each pass"),post("catcher","catches the plate behind the rolls and passes it back over the top","roller_table"),post("heater","draws the hot slab from the reheating furnace"));
        // A hook-and-tongs rail train: men either side of the stand enter the bar into each groove, and others drag it between passes.
        gang("steel_rail",post("roller","sets the passes of the rail train"),post("heater","draws the bloom from the furnace while the last rail is in the rolls"),post("hot sawyer","saws the rail to length while it is hot"),
            post("tongs man",2,"enter the long red-hot bar into each groove, one either side of the stand"),post("dragger",2,"drag the bar along the floor plates to and from the stand","roller_table"));
        // ---- Assembly yard ----
        // A hydraulic riveter closes the rivet in one squeeze, but the shell must hang from a crane to bring each seam to it.
        gang("boiler",post("riveter","closes each rivet with the snap"),post("second riveter","strikes in turn with the first","hydraulic_riveter","overhead_crane"),post("holder-up","holds the dolly against the rivet head inside the shell","hydraulic_riveter","overhead_crane"),post("heater","heats the rivets in the forge and passes each one hot"));
        gang("distillation_column",1500,"column shell",post("riveter","closes each rivet with the snap"),post("second riveter","strikes in turn with the first","hydraulic_riveter","overhead_crane"),post("holder-up","holds the dolly against the rivet head inside the shell","hydraulic_riveter","overhead_crane"),post("heater","heats the rivets in the forge and passes each one hot"));
        gang("steam_engine",post("erector","sets the cylinder, beam and crank true"),post("fitter's mate","holds, bolts and turns over the work"));
        gang("steam_boiler",post("bricklayer","sets the boiler in its brick flues"),post("labourer","mixes the mortar and carries the bricks"));
        gang("stationary_engine",post("erector","beds and lines up the engine"),post("bricklayer","builds the engine bed and the flue"));
        gang("foundry",post("bricklayer","lays the hearth, the walls and the flue"),post("labourer","mixes the mortar and carries the bricks"));
        gang("chemical_works",post("bricklayer","lays the walls, the flues and the furnace beds"),post("labourer","mixes the mortar and carries the bricks"));
        gang("machine_shop",2000,"engine bed and machine castings",post("millwright","sets the line shafting and beds the machines"),post("millwright's mate","holds, bolts and turns over the work"));
        gang("electronics_works",post("bricklayer","lays the walls and floors"),post("labourer","mixes the mortar and carries the bricks"));
        gang("dynamo",post("fitter","assembles the field, armature and commutator"),post("fitter's mate","holds and turns the armature while it is wound"));
        gang("generator",post("fitter","couples the dynamo to its engine"),post("fitter's mate","holds, bolts and turns over the work"));
        gang("power_station",post("electrician","wires the switchboard and the dynamo leads"),post("mate","pulls the cable and holds the work"));
        gang("transformer",post("winder","winds the coils"),post("mate","feeds the wire and builds up the core plates"));
        gang("combustion_engine",post("fitter","assembles the engine"),post("fitter's mate","holds, bolts and turns over the work"));
        gang("arc_furnace",2000,"furnace shell",post("fitter","sets the electrodes, roof and tilting gear"),post("bricklayer","lines the shell with firebrick"));
        gang("electrolytic_cell",1500,"cell shell",post("fitter","sets the shell, the anodes and the bus bars"),post("bricklayer","lines the cell"));
        gang("overhead_crane",3000,"crane girder",post("erector","sets the girders on their rails and the crab on the girders"),post("erector's mate","holds, bolts and turns over the work"));
        gang("bottle_machine",post("fitter","sets the arms, moulds and drives"),post("fitter's mate","holds, bolts and turns over the work"));
        gang("francis_turbine",3000,"scroll case",post("fitter","sets the runner in its case and lines up the shaft"),post("fitter's mate","holds, bolts and turns over the work"));
        gang("wind_rotor",post("millwright","sets the blades in the hub and trues the wheel"),post("millwright's mate","holds, bolts and turns over the work"));
        gang("hydraulic_riveter",post("fitter","fits the ram, valves and accumulator pipe"),post("fitter's mate","holds, bolts and turns over the work"));
        gang("roller_table",post("fitter","sets the rollers and their drive"),post("fitter's mate","holds, bolts and turns over the work"));
        gang("trebuchet",1500,"throwing arm",post("carpenter","frames and pins the machine"));
        gang("field_gun",490,"gun tube and breech",post("fitter","fits the breech, recoil gear and carriage"),post("fitter's mate","holds, bolts and turns over the work"));
        gang("motor_truck",400,"chassis frame",post("fitter","assembles the chassis, engine and drive"),post("fitter's mate","holds, bolts and turns over the work"));
        // Wheeling an engine lifts frames, boiler and cylinders together: by jacks, heavy sheers, or the shop's cranes.
        gang("locomotive",18000,"engine to be wheeled",post("erector","sets the frames, cylinders and motion true"),post("fitter","fits the axleboxes, valve gear and pipework"),post("erector's mate","holds, bolts and turns over the work"));
        gang("rail_wagon",2000,"underframe",post("fitter","builds the underframe and running gear"),post("fitter's mate","holds, bolts and turns over the work"));
        gang("rail_carriage",3000,"body",post("fitter","builds the underframe and running gear"),post("coach builder","frames and panels the body"));
    }

    public static Gang gang(String recipeKey){return GANGS.getOrDefault(recipeKey,SINGLE);}
    /** The heaviest piece the job handles whole, in kilograms, and what it is. */
    public static Map.Entry<String,Double> piece(String recipeKey,Industry.Recipe recipe){
        Gang g=gang(recipeKey);String what=g.what;double kg=g.piece;
        var handled=new ArrayList<>(recipe.inputs().keySet());if(!recipe.vehicle())handled.add(recipe.output());
        for(String id:handled){
            String path=id.substring(id.indexOf(':')+1);
            if(!id.startsWith("spawn_9b5fbb9:")||!PIECES.contains(path))continue;
            double each=Ledger.mass(id);if(each>kg){kg=each;what=path.replace('_',' ');}
        }
        return Map.entry(what==null?"work":what,kg);
    }
    /** Every way there is of lifting a piece this heavy, as {gear, hands}, given what stands at the site. */
    private static List<Map.Entry<String,Integer>> ways(double kg,boolean hot,boolean roofed,boolean sheerlegs,boolean jacks,boolean hoist,boolean crane){
        var ways=new ArrayList<Map.Entry<String,Integer>>();
        if(kg<=MAN_KG){ways.add(Map.entry("hand",1));return ways;}
        // Hot metal is carried on a hand shank by those at the posts, or hung from chain gear: never on hemp.
        if(!hot&&kg<=MAN_KG*GRIP)ways.add(Map.entry("hand",(int)Math.ceil(kg/MAN_KG)));
        if(!hot&&kg<=TACKLE_KG*FALL&&(roofed||sheerlegs))ways.add(Map.entry("rope tackle",(int)Math.ceil(kg/TACKLE_KG)+1));
        if(!hot&&sheerlegs&&kg<=SHEERLEGS_KG)ways.add(Map.entry("sheerlegs",SHEERLEGS_HANDS));
        if(!hot&&jacks&&kg<=JACKS_KG)ways.add(Map.entry("screw jacks",JACKS_HANDS));
        if(hoist&&kg<=HOIST_KG)ways.add(Map.entry("chain hoist",HOIST_HANDS));
        if(crane&&kg<=CRANE_KG)ways.add(Map.entry("overhead crane",CRANE_HANDS));
        return ways;
    }
    /** Hands to lift this many kilograms under a roof with sheerlegs and jacks to hand (the fewest), for the tables. */
    public static int liftHands(double kg){var ways=ways(kg,false,true,true,true,false,false);return ways.isEmpty()?CRANE_HANDS:ways.stream().mapToInt(Map.Entry::getValue).min().getAsInt();}
    /** The most hands the job can ever want: every post filled, or the largest lifting crew any gear calls for. Places are made for them. */
    public static int most(String recipeKey,Industry.Recipe recipe){
        Gang g=gang(recipeKey);double kg=piece(recipeKey,recipe).getValue();
        int lift=ways(kg,g.hot(),true,true,true,true,true).stream().mapToInt(Map.Entry::getValue).max().orElse(1);
        return Math.max(g.hands(),lift);
    }
    /** A labour job of more than one at once takes labourers besides its lead. */
    public static boolean gangJob(String recipeKey,Industry.Recipe recipe){return most(recipeKey,recipe)>1;}

    private static Block block(String id){return IndustrialContent.PLANT_BLOCKS.get(id).get();}
    /** A machine standing near the works, with power if it needs it; null if there is none that will run. */
    public static BlockPos machine(ServerLevel level,BlockPos works,String machine){
        // The nearest one that will run: a dead crane by the door does not hide a live one across the shop.
        Block block=block(machine);BlockPos best=null;double distance=Double.MAX_VALUE;
        for(BlockPos pos:BlockPos.betweenClosed(works.offset(-REACH,-REACH,-REACH),works.offset(REACH,REACH,REACH))){
            BlockState state=level.getBlockState(pos);
            if(!state.is(block)||pos.distSqr(works)>=distance||!MachineBlock.sound(level,pos,state)||!runs(level,pos,machine))continue;
            distance=pos.distSqr(works);best=pos.immutable();
        }
        return best;
    }
    private static boolean runs(ServerLevel level,BlockPos at,String machine){
        if(ELECTRIC.contains(machine))return powered(level,at);
        if(STEAM.contains(machine))return Facility.engine(level,at).isEmpty()||powered(level,at);
        // A chain hoist hangs from the roof; sheerlegs and jacks stand on their own feet.
        if(machine.equals("chain_hoist"))return Facility.roofed(level,at);
        return true;
    }
    /** On a cable to a power station that can actually run: a switchboard with nothing turning behind it powers nothing. */
    private static boolean powered(ServerLevel level,BlockPos at){var station=Facility.station(level,at);return station!=null&&Facility.stationFault(level,station).isEmpty();}
    /** Lifting the job's heaviest piece with the best gear at hand. */
    public static Lift lift(ServerLevel level,BlockPos works,String recipeKey,Industry.Recipe recipe){
        var piece=piece(recipeKey,recipe);double kg=piece.getValue();String what=piece.getKey();boolean hot=gang(recipeKey).hot();
        if(kg<=MAN_KG)return new Lift(what,kg,"hand",1,null);
        var ways=ways(kg,hot,Facility.roofed(level,works),machine(level,works,"sheerlegs")!=null,machine(level,works,"screw_jacks")!=null,machine(level,works,"chain_hoist")!=null,machine(level,works,"overhead_crane")!=null);
        var best=ways.stream().min(Comparator.comparingInt(Map.Entry::getValue)).orElse(null);
        if(best==null){
            var gear=new ArrayList<String>();
            if(!hot&&kg<=TACKLE_KG*FALL)gear.add("a roof beam to hang rope tackle from");
            if(!hot&&kg<=SHEERLEGS_KG)gear.add("sheerlegs (5 t)");
            if(!hot&&kg<=JACKS_KG)gear.add("screw jacks (40 t)");
            if(kg<=HOIST_KG)gear.add("a chain hoist under a roof (1 t)");
            if(kg<=CRANE_KG)gear.add("an overhead crane with power (20 t)");
            return new Lift(what,kg,null,0,"lifting gear for the "+(hot?"hot ":"")+what+" of "+Math.round(kg)+" kg within "+REACH+" blocks: "+(gear.isEmpty()?"nothing made lifts so much":String.join(" or ",gear)));
        }
        return new Lift(what,kg,best.getKey(),best.getValue(),null);
    }
    /** What the job needs from its gang as the site stands. */
    public static Need need(ServerLevel level,BlockPos works,String recipeKey,Industry.Recipe recipe){
        Gang g=gang(recipeKey);var posts=new ArrayList<Post>();var replaced=new ArrayList<String>();
        for(Post p:g.posts()){
            if(p.machine()!=null&&machine(level,works,p.machine())!=null&&(p.with()==null||machine(level,works,p.with())!=null)){replaced.add(p.name()+" (the "+p.machine().replace('_',' ')+")");continue;}
            posts.add(p);
        }
        int at=0;for(Post p:posts)at+=p.count();
        Lift lift=lift(level,works,recipeKey,recipe);
        return new Need(Math.max(1,Math.max(at,lift.hands())),List.copyOf(posts),List.copyOf(replaced),lift,g.continuous());
    }
}
