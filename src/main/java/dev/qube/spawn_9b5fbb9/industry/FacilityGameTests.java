package dev.qube.spawn_9b5fbb9.industry;

import java.util.Set;
import dev.qube.spawn_9b5fbb9.survival.SkillSet.Skill;
import dev.qube.spawn_9b5fbb9.survival.SurvivalApi;
import net.minecraft.core.BlockPos;
import net.minecraft.gametest.framework.GameTestHelper;
import net.minecraft.world.entity.EntityTypes;
import net.minecraft.world.entity.EquipmentSlot;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.Blocks;
import net.minecraft.world.level.block.DoorBlock;
import net.minecraft.world.level.block.state.properties.DoubleBlockHalf;

/** The technology tree as a whole, and the physical plant a works needs around it. */
public final class FacilityGameTests {
    private FacilityGameTests(){}
    private static final String M="spawn_9b5fbb9:";
    private static Block plant(String id){return IndustrialContent.PLANT_BLOCKS.get(id).get();}
    private static void fill(GameTestHelper h,int x1,int y1,int z1,int x2,int y2,int z2,Block block){for(int x=x1;x<=x2;x++)for(int y=y1;y<=y2;y++)for(int z=z1;z<=z2;z++)h.setBlock(x,y,z,block);}
    private static String lacks(WorksEntity works){return String.join("; ",works.site);}
    /** A furnace stack: a firebrick hearth at (x, y, z) and so many courses of firebrick lining round the hollow above it. */
    static void stack(GameTestHelper h,int x,int y,int z,int courses){
        h.setBlock(x,y,z,plant("firebrick"));
        for(int c=1;c<=courses;c++)for(int dx=-1;dx<=1;dx++)for(int dz=-1;dz<=1;dz++)h.setBlock(x+dx,y+c,z+dz,dx==0&&dz==0?Blocks.AIR:plant("firebrick"));
    }

    public static void noDeadEnds(GameTestHelper h){
        var reachable=TechTree.reachable(Set.of());
        var stranded=TechTree.products().stream().filter(product->!reachable.contains(product)).toList();
        h.assertTrue(stranded.isEmpty(),"Every product must be obtainable from gathered materials through real stations; stranded: "+stranded);
        for(String station:IndustrialContent.STATIONS)h.assertTrue(TechTree.BASE.contains(station)||reachable.contains(M+station),"The "+station+" itself must be buildable");
        h.succeed();
    }
    public static void eraGates(GameTestHelper h){
        var handAndWater=TechTree.reachable(Set.of("machine_shop"));
        for(String early:new String[]{M+"musket","minecraft:gunpowder","vehicle:cannon","vehicle:trebuchet","vehicle:wagon",M+"pig_iron",M+"steam_engine",M+"sulfuric_acid"})
            h.assertTrue(handAndWater.contains(early),early+" is pre-industrial or early-industrial work and needs no machine shop");
        for(String later:new String[]{M+"steel_rail",M+"precision_parts","vehicle:locomotive","vehicle:field_gun",M+"dynamo",M+"power_station",M+"aluminium_ingot",M+"chip",M+"computer",M+"server"})
            h.assertTrue(!handAndWater.contains(later),later+" cannot exist without machine tools");
        var noIronmaking=TechTree.reachable(Set.of(M+"pig_iron"));
        h.assertTrue(noIronmaking.contains(M+"musket")&&!noIronmaking.contains(M+"steam_engine")&&!noIronmaking.contains(M+"machine_shop")&&!noIronmaking.contains(M+"computer"),"Steam power stands on blast-furnace iron; muskets do not");
        var steamOnly=TechTree.reachable(Set.of("power_station",M+"power_station"));
        for(String steam:new String[]{"vehicle:locomotive",M+"steel_rail","vehicle:field_gun",M+"insulated_wire",M+"dynamo"})h.assertTrue(steamOnly.contains(steam),steam+" belongs to the age of steam and needs no electricity supply");
        for(String electric:new String[]{M+"aluminium_ingot",M+"metallurgical_silicon",M+"phosphorus",M+"vacuum_tube",M+"fine_wire",M+"chip",M+"computer",M+"server"})
            h.assertTrue(!steamOnly.contains(electric),electric+" cannot be made without a power station");
        var noCleanroom=TechTree.reachable(Set.of(M+"filter_unit"));
        h.assertTrue(noCleanroom.contains(M+"vacuum_tube")&&noCleanroom.contains(M+"circuit_board")&&noCleanroom.contains(M+"silicon_wafer")&&!noCleanroom.contains(M+"patterned_wafer")&&!noCleanroom.contains(M+"chip")&&!noCleanroom.contains(M+"computer"),"Valves, boards and bare wafers need no cleanroom; lithography and everything after it does");
        for(String vital:new String[]{M+"fluorite",M+"salt",M+"lens",M+"vacuum_pump",M+"lithography_stepper",M+"aluminium_ingot",M+"lead_chamber",M+"coke","minecraft:glass",M+"bauxite",M+"wolframite",M+"borax",M+"tungsten",M+"silver",M+"rubber",M+"caustic_soda",M+"lubricant"})
            h.assertTrue(!TechTree.reachable(Set.of(vital)).contains(M+"computer"),"No computer without "+vital);
        h.succeed();
    }
    public static void foundryPlant(GameTestHelper h){
        IndustrialGameTests.floor(h);var smith=IndustrialGameTests.worker(h,7,8,Skill.SMITHING,14);var puller=IndustrialGameTests.worker(h,6,8,Skill.SMITHING,14);var foundry=IndustrialGameTests.works(h,"foundry",8,8);var level=h.getLevel();
        h.assertTrue(Industry.select(smith,foundry,"crucible_steel").success(),"The recipe can be selected before the plant exists");
        foundry.stock.put("minecraft:iron_ingot",30L);foundry.stock.put("minecraft:charcoal",1L);foundry.fuel=8000;Industry.operate(smith,foundry);Industry.operate(puller,foundry);
        long now=SurvivalApi.calendar(level);foundry.advance(level,now);
        h.assertTrue(!foundry.active&&foundry.stock.get("minecraft:iron_ingot")==30&&lacks(foundry).contains("firebrick")&&lacks(foundry).contains("chimney"),"A bare foundry block melts nothing and consumes nothing: "+lacks(foundry));
        fill(h,7,2,10,9,3,11,plant("firebrick"));fill(h,10,2,8,10,4,8,plant("chimney"));
        foundry.survey(level,Industry.RECIPES.get("crucible_steel"));
        h.assertTrue(lacks(foundry).contains("firebrick")&&Facility.shaft(level,foundry.getBlockPos())==0,"A heap of firebrick is not a furnace: it must be laid up as a lined shaft: "+lacks(foundry));
        fill(h,7,2,10,9,3,11,Blocks.AIR);stack(h,8,2,11,2);
        foundry.survey(level,Industry.RECIPES.get("crucible_steel"));
        h.assertTrue(lacks(foundry).contains("chimney")&&!lacks(foundry).contains("firebrick")&&Facility.shaft(level,foundry.getBlockPos())==2,"A hearth with two lined courses is the melting furnace; a three-block chimney is too short: "+lacks(foundry));
        h.setBlock(8,4,10,Blocks.AIR);h.assertTrue(Facility.shaft(level,foundry.getBlockPos())==1,"A gap in a course ends the lining there");h.setBlock(8,4,10,plant("firebrick"));
        h.setBlock(10,5,8,plant("chimney"));h.setBlock(10,6,8,Blocks.STONE);
        foundry.survey(level,Industry.RECIPES.get("crucible_steel"));
        h.assertTrue(lacks(foundry).contains("chimney"),"A capped stack does not draw");
        h.setBlock(10,6,8,Blocks.AIR);foundry.survey(level,Industry.RECIPES.get("crucible_steel"));
        h.assertTrue(foundry.site.isEmpty(),"Hearth and open flue complete the plant: "+lacks(foundry));
        foundry.advance(level,now+20);h.assertTrue(foundry.active,"With its plant and its melter and puller-out the charge is melted");
        foundry.active=false;Industry.select(smith,foundry,"pig_iron_charcoal");
        h.assertTrue(lacks(foundry).contains("for 3 courses")&&lacks(foundry).contains("at least 8")&&lacks(foundry).contains("blast"),"A blast furnace needs a bigger lining, a taller stack and a blast: "+lacks(foundry));
        // A furnace wants a casting floor under cover, not a hearth in a field.
        for(int x=5;x<=11;x++)for(int z=5;z<=11;z++)if(x!=10||z!=8)h.setBlock(x,6,z,Blocks.AIR);
        Industry.select(smith,foundry,"crucible_steel");
        h.assertTrue(lacks(foundry).contains("square metres of roofed working floor"),"Without its shed the foundry has no working floor: "+lacks(foundry));
        Industry.select(smith,foundry,"steel");
        h.assertTrue(lacks(foundry).contains("stationary steam engine"),"Bessemer steel needs a blowing engine: "+lacks(foundry));
        smith.discard();puller.discard();h.succeed();
    }
    public static void machineShopEngine(GameTestHelper h){
        IndustrialGameTests.floor(h);var turner=IndustrialGameTests.worker(h,7,8,Skill.ENGINEERING,10);var shop=IndustrialGameTests.works(h,"machine_shop",8,8);var level=h.getLevel();var recipe=Industry.RECIPES.get("precision_parts");
        Industry.select(turner,shop,"precision_parts");
        h.assertTrue(lacks(shop).contains("stationary steam engine"),"Machine tools need an engine: "+lacks(shop));
        h.setBlock(10,2,8,plant("stationary_engine"));shop.survey(level,recipe);h.assertTrue(lacks(shop).contains("boiler"),"An engine needs a boiler: "+lacks(shop));
        // The engine fills two by two by three, and so does its boiler: they stand side by side, not in one another.
        h.assertTrue(h.getBlockState(new BlockPos(11,3,10)).is(plant("stationary_engine")),"An engine set down takes up its whole bed");
        h.setBlock(12,2,8,plant("steam_boiler"));shop.survey(level,recipe);h.assertTrue(lacks(shop).contains("chimney"),"A boiler needs a flue: "+lacks(shop));
        fill(h,14,2,8,14,5,8,plant("chimney"));shop.survey(level,recipe);h.assertTrue(lacks(shop).contains("feed water"),"A boiler needs water: "+lacks(shop));
        h.setBlock(14,1,10,Blocks.WATER);shop.survey(level,recipe);
        h.assertTrue(shop.site.isEmpty(),"Engine, boiler, flue and water complete the power train: "+lacks(shop));
        shop.stock.put(M+"steel_ingot",30L);shop.stock.put(M+"lubricant",1L);Industry.operate(turner,shop);long now=SurvivalApi.calendar(level);shop.advance(level,now);
        h.assertTrue(shop.active&&shop.progress==0,"Without coal in the firebox the lathe does not turn");
        shop.fuel=8000;
        h.runAfterDelay(45,()->{h.assertTrue(shop.progress>0&&shop.fuel<=8000-640,"Fired up, the shop works and its engine burns a hundred kilograms of coal an hour");turner.discard();h.succeed();});
    }
    /** One survey in its own second of power-station load. */
    private static void pump(WorksEntity station,WorksEntity fab,Industry.Recipe recipe){station.loadUsed=0;station.supply=null;fab.survey((net.minecraft.server.level.ServerLevel)fab.getLevel(),recipe);}
    public static void cleanroomFab(GameTestHelper h){
        IndustrialGameTests.floor(h);var level=h.getLevel();Block panel=plant("cleanroom_panel"),filter=plant("filter_unit"),cable=plant("power_cable");
        // A 5 x 5 x 3 clean space (x 2..6, y 2..4, z 6..10) in a panel shell with a full filter ceiling and an iron door.
        fill(h,1,1,5,7,5,11,panel);fill(h,2,2,6,6,4,10,Blocks.AIR);fill(h,2,5,6,6,5,10,filter);
        h.setBlock(4,2,5,Blocks.IRON_DOOR.defaultBlockState().setValue(DoorBlock.HALF,DoubleBlockHalf.LOWER));h.setBlock(4,3,5,Blocks.IRON_DOOR.defaultBlockState().setValue(DoorBlock.HALF,DoubleBlockHalf.UPPER));
        var pos=h.absolutePos(new BlockPos(4,2,8));level.setBlock(pos,IndustrialContent.WORKS.get("electronics_works").get().defaultBlockState(),3);var fab=(WorksEntity)level.getBlockEntity(pos);
        h.setBlock(3,2,8,plant("wire_bonder"));
        // Power: an underfloor duct to a switchboard with generator, boiler, flue, feed water and fuel.
        for(int z=3;z<=8;z++)h.setBlock(4,1,z,cable);
        var station=IndustrialGameTests.works(h,"power_station",4,3);h.setBlock(4,1,3,cable);h.setBlock(5,2,2,plant("generator"));h.setBlock(2,2,1,plant("steam_boiler"));fill(h,1,2,2,1,7,2,plant("chimney"));h.setBlock(1,1,0,Blocks.WATER);
        var operator=h.spawn(EntityTypes.VILLAGER,new BlockPos(5,2,8));operator.setNoAi(true);SurvivalApi.enroll(operator);var body=SurvivalApi.state(operator);body.skills.setLevel(Skill.ENGINEERING,14);SurvivalApi.save(operator,body);
        operator.setItemSlot(EquipmentSlot.CHEST,IndustrialGameTests.item("cleanroom_suit",1));
        var recipe=Industry.RECIPES.get("chip");Industry.select(operator,fab,"chip");
        h.assertTrue(lacks(fab).contains("stationary engine"),"A dynamo with nothing to turn it generates nothing: "+lacks(fab));
        h.setBlock(7,2,2,plant("stationary_engine"));station.supply=null;fab.survey(level,recipe);
        h.assertTrue(lacks(fab).contains("no fuel"),"A cold power station powers nothing: "+lacks(fab));
        station.fuel=200000;pump(station,fab,recipe);
        h.assertTrue(fab.cleanFaults.isEmpty()&&lacks(fab).contains("cleanliness"),"A sound room still has to be pumped clean before work starts: "+lacks(fab)+" / "+fab.cleanFaults);
        long fuel=station.fuel;for(int i=0;i<25;i++)pump(station,fab,recipe);
        h.assertTrue(fab.cleanliness==100&&fab.site.isEmpty()&&station.fuel<fuel,"Sealed, filtered, powered and suited, the room reaches full cleanliness and the filters burn power-station fuel: "+lacks(fab));
        // Kilowatts: one generator gives 100 kW at the switchboard, and cable length is paid for.
        station.loadUsed=0;h.assertTrue(Facility.draw(level,pos,30)&&!Facility.draw(level,pos,10),"One 35 kW generating set carries 30 kW and refuses 10 more in the same second");
        station.loadUsed=0;long before=station.fuel;Facility.draw(level,pos,20);long burned=before-station.fuel;
        h.assertTrue(Facility.feed(level,pos).length()>=5&&burned>16*20&&burned<=16*21,"Twenty kilowatts down a short duct burn 2.5 kg of coal a kilowatt-hour plus the cable loss: "+burned);
        h.assertTrue(Industry.RECIPES.get("silicon_die").amount()==160&&Industry.RECIPES.get("metallurgical_silicon").load()==400,"Dice per wafer and furnace load are the real figures");
        // Every rule matters.
        operator.setItemSlot(EquipmentSlot.CHEST,ItemStack.EMPTY);pump(station,fab,recipe);
        h.assertTrue(fab.cleanliness==85&&lacks(fab).contains("cleanliness"),"One person in street clothes contaminates the room");
        operator.setItemSlot(EquipmentSlot.CHEST,IndustrialGameTests.item("cleanroom_suit",1));for(int i=0;i<4;i++)pump(station,fab,recipe);
        for(int y=2;y<=3;y++){var door=h.absolutePos(new BlockPos(4,y,5));level.setBlock(door,level.getBlockState(door).setValue(DoorBlock.OPEN,true),2);}
        pump(station,fab,recipe);h.assertTrue(fab.cleanliness==85,"An open door lets the dirt in");
        for(int y=2;y<=3;y++){var door=h.absolutePos(new BlockPos(4,y,5));level.setBlock(door,level.getBlockState(door).setValue(DoorBlock.OPEN,false),2);}
        h.setBlock(1,3,8,Blocks.AIR);pump(station,fab,recipe);
        h.assertTrue(fab.cleanliness==0&&lacks(fab).contains("not sealed"),"A hole in the wall ends the cleanroom: "+lacks(fab));
        h.setBlock(1,3,8,Blocks.COBBLESTONE);pump(station,fab,recipe);
        h.assertTrue(lacks(fab).contains("shed particles"),"Ordinary masonry is not a cleanroom surface: "+lacks(fab));
        h.setBlock(1,3,8,Blocks.GLASS);fill(h,2,5,6,6,5,9,panel);pump(station,fab,recipe);
        h.assertTrue(lacks(fab).contains("filter coverage")&&!lacks(fab).contains("shed"),"A window is fine; five filter units cannot clean twenty-five blocks of floor: "+lacks(fab));
        fill(h,2,5,6,6,5,10,filter);fill(h,2,2,10,6,4,10,panel);pump(station,fab,recipe);
        h.assertTrue(lacks(fab).contains("at least 5 x 5"),"A room narrowed to four blocks is too small: "+lacks(fab));
        fill(h,2,2,10,6,4,10,Blocks.AIR);h.setBlock(3,2,8,Blocks.AIR);for(int i=0;i<25;i++)pump(station,fab,recipe);
        h.assertTrue(fab.cleanliness==100&&lacks(fab).contains("Wire Bonder")&&fab.site.size()==1,"A perfect room without the bonder still cannot package chips: "+lacks(fab));
        // The bonder works on bare dies: outside the wall, a metre from the bench, it is no use.
        h.setBlock(4,2,4,plant("wire_bonder"));pump(station,fab,recipe);h.assertTrue(lacks(fab).contains("inside the cleanroom"),"A bonder outside the clean room cannot be used in it: "+lacks(fab));h.setBlock(4,2,4,Blocks.AIR);
        h.setBlock(3,2,8,plant("wire_bonder"));pump(station,fab,recipe);h.assertTrue(fab.site.isEmpty(),"Restored, the fab is in order: "+lacks(fab));
        // And then it really makes chips, from real dies, bond wire and packages.
        fab.stock.put(M+"silicon_die",16L);fab.stock.put(M+"fine_wire",256L);fab.stock.put(M+"chip_package",16L);
        h.assertTrue(Industry.operate(operator,fab).success(),"A suited engineer takes the bench");
        fab.advance(level,SurvivalApi.calendar(level));h.assertTrue(fab.active&&fab.stock.isEmpty(),"The batch begins and its materials are committed");
        fab.progress=Industry.ticks(recipe)-6;
        h.runAfterDelay(60,()->{
            h.assertTrue(fab.products.getOrDefault(M+"chip",0L)==16,"Sixteen dies, 256 bond wires and sixteen packages make sixteen chips");
            operator.discard();h.succeed();
        });
    }
    /** A machine is set down whole and takes the room it fills; walled out of that room it is not a machine, and taking a part takes all. */
    public static void machinesTakeRoom(GameTestHelper h){
        IndustrialGameTests.floor(h);var level=h.getLevel();var engine=(MachineBlock)plant("stationary_engine");var at=h.absolutePos(new BlockPos(4,2,4));
        h.assertTrue(engine.size().cells()==12,"A fifty-horsepower mill engine is two wide, two high and three deep");
        h.setBlock(4,2,4,engine);
        int cells=0;for(BlockPos cell:engine.cells(at,net.minecraft.core.Direction.NORTH))if(level.getBlockState(cell).is(engine))cells++;
        h.assertTrue(cells==12&&engine.whole(level,at,level.getBlockState(at))&&Facility.nearest(level,at,engine,3).equals(at),"Set down, the engine fills all twelve cells and is found by its core");
        h.assertTrue(engine.corePos(at.offset(1,1,2),level.getBlockState(at.offset(1,1,2))).equals(at),"Any part of it knows where the machine stands");
        // No room: a wall where the flywheel should be.
        h.setBlock(9,2,6,Blocks.STONE);h.setBlock(9,2,4,engine);var cramped=h.absolutePos(new BlockPos(9,2,4));
        h.assertTrue(!engine.whole(level,cramped,level.getBlockState(cramped))&&Facility.nearest(level,cramped,engine,2)==null,"An engine with a wall through it is not an engine");
        // Take one part and the rest comes with it.
        level.destroyBlock(at.offset(1,1,2),false);
        cells=0;for(BlockPos cell:engine.cells(at,net.minecraft.core.Direction.NORTH))if(level.getBlockState(cell).is(engine))cells++;
        h.assertTrue(cells==0,"Taking any part takes the machine apart: "+cells+" cells left");
        h.assertTrue(((MachineBlock)plant("lithography_stepper")).size().cells()==8&&((MachineBlock)plant("wind_rotor")).size().cells()==81&&!(plant("firebrick") instanceof MachineBlock)&&!(plant("lead_chamber") instanceof MachineBlock)&&!(plant("cleanroom_panel") instanceof MachineBlock),
            "Machinery takes room; firebrick, lead sheet and cleanroom panel are building material, laid by the builder");
        h.succeed();
    }
    /** A dam is whatever holds the water: a wall thick enough stands and a turbine in its foot gives head times flow; a thin one would fail. */
    public static void damAndTurbine(GameTestHelper h){
        IndustrialGameTests.floor(h);var level=h.getLevel();Hydro.clear();
        // A valley of living rock (x 1..8, z 1..7) closed at z 8..9 by a brick dam, with four metres of water behind it.
        fill(h,1,2,1,8,5,9,Blocks.STONE);fill(h,2,2,2,7,5,7,Blocks.WATER);fill(h,2,2,8,7,5,9,Blocks.BRICKS);
        var turbine=plant("francis_turbine");var at=h.absolutePos(new BlockPos(4,2,8));
        fill(h,4,2,8,5,3,9,Blocks.AIR);h.setBlock(4,2,8,turbine);
        var output=Hydro.turbine(level,at);
        h.assertTrue(output.runs()&&Math.abs(output.kilowatts()-9.81*.18*4*.8)<.01,"Four metres of head and what thirty-six square metres collect: "+output.detail());
        // The power station takes it: a dynamo by the turbine, no boiler, no coal.
        var station=IndustrialGameTests.works(h,"power_station",7,11);h.setBlock(4,2,11,plant("generator"));h.setBlock(8,2,11,plant("power_cable"));var consumer=h.absolutePos(new BlockPos(9,2,11));
        var supply=Facility.supply(level,station);
        h.assertTrue(supply.free()==5&&supply.steam()==0&&Facility.stationFault(level,station).isEmpty()&&station.fuel==0,"Water turns the dynamo and burns nothing: "+supply+" "+Facility.stationFault(level,station));
        h.assertTrue(Facility.draw(level,consumer,4)&&!Facility.draw(level,consumer,2)&&station.fuel==0,"Five kilowatts of water carry four and refuse two more");
        // One generating set feeds one switchboard: a second station set down beside the same dynamo gets nothing from it.
        var second=IndustrialGameTests.works(h,"power_station",2,11);
        h.assertTrue(Facility.supply(level,second).capacity()==0&&Facility.supply(level,second).fault().contains("already feeds another"),"The same dynamo is not counted twice: "+Facility.supply(level,second));
        h.setBlock(2,2,11,Blocks.AIR);
        h.assertTrue(Industry.status(station).contains("head 4 m"),"The station says what its water gives: "+Industry.status(station));
        // Drowned tailrace: no fall, no power.
        fill(h,4,2,10,5,5,10,Blocks.WATER);Hydro.clear();
        h.assertTrue(Hydro.turbine(level,at).fault().contains("head of only"),"With the tailwater as high as the reservoir there is no head: "+Hydro.turbine(level,at).fault());
        fill(h,4,2,10,5,5,10,Blocks.AIR);
        // A dam one brick thick against four metres of water would not stand.
        fill(h,6,2,9,7,5,9,Blocks.AIR);Hydro.clear();
        h.assertTrue(Hydro.turbine(level,at).fault().contains("give way"),"A thin wall fails: "+Hydro.turbine(level,at).fault());
        fill(h,6,2,9,7,5,9,Blocks.BRICKS);fill(h,4,2,7,5,5,7,Blocks.STONE);Hydro.clear();
        h.assertTrue(Hydro.turbine(level,at).fault().contains("no headwater"),"Walled off from the reservoir, the turbine has no water");
        h.succeed();
    }
    /** A wind rotor wants height and clear air, and gives by the cube of the wind. */
    public static void windRotor(GameTestHelper h){
        IndustrialGameTests.floor(h);var level=h.getLevel();Hydro.clear();var rotor=plant("wind_rotor");
        h.setBlock(8,6,3,rotor);var low=h.absolutePos(new BlockPos(8,6,3));
        h.assertTrue(((MachineBlock)rotor).whole(level,low,level.getBlockState(low))&&Hydro.rotor(level,low).fault().contains("above the ground"),"A rotor four metres up turns in the ground's slack air: "+Hydro.rotor(level,low).fault());
        level.destroyBlock(low,false);
        // A tower of stone with the dynamo at its head and the rotor before it.
        for(int y=2;y<=31;y++)h.setBlock(8,y,9,Blocks.STONE);h.setBlock(8,32,9,plant("generator"));h.setBlock(8,32,8,rotor);var hub=h.absolutePos(new BlockPos(8,32,8));
        var output=Hydro.rotor(level,hub);
        h.assertTrue(output.runs()&&output.kilowatts()>1&&output.kilowatts()<=Hydro.WIND_RATED,"Thirty metres up in clear air the rotor turns: "+output.fault()+" "+output.detail());
        double breeze=Hydro.wind(level,hub,10),high=Hydro.wind(level,hub,40);
        h.assertTrue(high>breeze&&breeze>=5.5*.7-1e-6&&breeze<=5.5*1.3+1e-6,"Fair weather blows a breeze, stronger higher up: "+breeze+" "+high);
        h.setBlock(6,30,6,Blocks.STONE);Hydro.clear();
        h.assertTrue(Hydro.rotor(level,hub).fault().contains("dead air"),"A block before the disc breaks its wind");
        h.setBlock(6,30,6,Blocks.AIR);level.destroyBlock(hub,false);level.destroyBlock(h.absolutePos(new BlockPos(8,32,9)),false);for(int y=2;y<=31;y++)h.setBlock(8,y,9,Blocks.AIR);
        h.succeed();
    }
    /** A lead chamber is a sealed room lined with lead sheet, counted by the space inside it. */
    public static void leadChamber(GameTestHelper h){
        IndustrialGameTests.floor(h);var level=h.getLevel();var chemist=IndustrialGameTests.worker(h,7,8,Skill.ENGINEERING,10);var works=IndustrialGameTests.works(h,"chemical_works",8,8);var lead=plant("lead_chamber");
        Industry.select(chemist,works,"sulfuric_acid");
        h.assertTrue(lacks(works).contains("lead chamber"),"Vitriol is made in a lead chamber: "+lacks(works));
        fill(h,9,2,9,11,3,10,lead);works.survey(level,Industry.RECIPES.get("sulfuric_acid"));
        h.assertTrue(lacks(works).contains("lead chamber")&&Facility.chamber(level,works.getBlockPos())==0,"Lead sheet stacked in a heap encloses nothing: "+lacks(works));
        fill(h,9,2,9,12,5,12,lead);fill(h,10,3,10,11,4,11,Blocks.AIR);
        h.assertTrue(Facility.chamber(level,works.getBlockPos())==8,"A four-metre lead box holds eight cubic metres: "+Facility.chamber(level,works.getBlockPos()));
        works.survey(level,Industry.RECIPES.get("sulfuric_acid"));h.assertTrue(!lacks(works).contains("lead chamber"),"The chamber serves the works: "+lacks(works));
        h.setBlock(10,5,10,Blocks.AIR);h.assertTrue(Facility.chamber(level,works.getBlockPos())==0,"A chamber with a hole in its roof holds no gas");
        h.setBlock(10,5,10,Blocks.BRICKS);h.assertTrue(Facility.chamber(level,works.getBlockPos())==0,"Brick is not lead: the acid would eat it");
        chemist.discard();h.succeed();
    }
    /** The air a rotor sweeps is part of the machine: water poured on the disc runs off it and takes nothing away. */
    public static void rotorShedsWater(GameTestHelper h){
        var level=h.getLevel();var rotor=plant("wind_rotor");h.setBlock(6,8,6,rotor);
        var hub=h.absolutePos(new BlockPos(6,8,6));var state=level.getBlockState(hub);var machine=(MachineBlock)state.getBlock();
        h.assertTrue(machine.whole(level,hub,state),"The rotor stands whole in the air");
        BlockPos swept=null;for(BlockPos cell:machine.cells(hub,state.getValue(MachineBlock.FACING)))if(level.getBlockState(cell).getCollisionShape(level,cell).isEmpty()&&cell.getY()==hub.getY()+3)swept=cell;
        h.assertTrue(swept!=null,"A spoked rotor has swept air between its arms");
        var above=swept.above(2);level.setBlock(above,Blocks.WATER.defaultBlockState(),3);
        h.runAfterDelay(40,()->{
            var now=level.getBlockState(hub);
            h.assertTrue(now.is(rotor)&&machine.whole(level,hub,now),"Water running onto the disc does not wash the rotor away");
            level.setBlock(above,Blocks.AIR.defaultBlockState(),3);h.succeed();
        });
    }
    /** A furnace shaft may be more than one block across: what counts is firebrick all round the hollow, course by course, on a whole hearth. */
    public static void wideShaft(GameTestHelper h){
        IndustrialGameTests.floor(h);var level=h.getLevel();var brick=plant("firebrick");var centre=h.absolutePos(new BlockPos(5,2,5));
        fill(h,4,2,4,7,7,7,brick);fill(h,5,3,5,6,7,6,Blocks.AIR);
        h.assertTrue(Facility.shaft(level,centre)==5,"A shaft two across in a firebrick lining measures its five courses: "+Facility.shaft(level,centre));
        h.setBlock(4,5,5,Blocks.AIR);
        h.assertTrue(Facility.shaft(level,centre)==2,"A gap in the third course ends the measure there: "+Facility.shaft(level,centre));
        h.setBlock(4,5,5,brick);h.setBlock(5,2,5,Blocks.STONE);
        h.assertTrue(Facility.shaft(level,centre)==0,"A hearth with a stone let into it is no hearth: "+Facility.shaft(level,centre));
        h.succeed();
    }
    /** The tech tree's dam has no plan either: a sluice gate against water held four metres deep by a wall that would stand. */
    public static void damIsBuilt(GameTestHelper h){
        IndustrialGameTests.floor(h);var level=h.getLevel();var def=dev.qube.spawn_9b5fbb9.techtree.TechTree.get().stationsById.get("dam");
        h.assertTrue(def!=null&&def.shape().equals("barrier"),"The dam is a barrier judged by what it holds, not a template");
        // Living rock on three sides, a brick wall two thick at z 8..9 with open ground below it, water four deep and sixty square metres behind it.
        fill(h,1,2,1,12,5,10,Blocks.STONE);fill(h,2,2,2,11,5,7,Blocks.WATER);fill(h,2,2,8,11,5,9,Blocks.BRICKS);
        var gate=h.absolutePos(new BlockPos(6,5,8));
        // With rock still standing behind the brick it is a pond with a lined bank: nothing there holds water up.
        var lined=dev.qube.spawn_9b5fbb9.station.StructureValidator.validate(level,gate,net.minecraft.core.Direction.NORTH,def);
        h.assertTrue(!lined.formed()&&lined.problem().contains("only 0 m"),"A faced bank is not a dam: "+lined.problem());
        fill(h,2,2,10,11,5,10,Blocks.AIR);
        var formed=dev.qube.spawn_9b5fbb9.station.StructureValidator.validate(level,gate,net.minecraft.core.Direction.NORTH,def);
        h.assertTrue(formed.formed(),"Any wall that holds the water above open ground and would stand is a dam: "+formed.problem());
        fill(h,2,2,8,11,5,9,Blocks.GLASS);
        var glass=dev.qube.spawn_9b5fbb9.station.StructureValidator.validate(level,gate,net.minecraft.core.Direction.NORTH,def);
        h.assertTrue(!glass.formed()&&glass.problem().contains("will not hold water"),"Glass is no dam, whatever it weighs: "+glass.problem());
        fill(h,2,2,8,11,5,9,Blocks.BRICKS);
        fill(h,2,2,9,11,5,9,Blocks.AIR);
        var thin=dev.qube.spawn_9b5fbb9.station.StructureValidator.validate(level,gate,net.minecraft.core.Direction.NORTH,def);
        h.assertTrue(!thin.formed()&&thin.problem().contains("give way"),"One brick against four metres of water is no dam: "+thin.problem());
        fill(h,2,2,9,11,5,9,Blocks.BRICKS);fill(h,2,4,2,11,5,7,Blocks.AIR);
        var shallow=dev.qube.spawn_9b5fbb9.station.StructureValidator.validate(level,gate.below(2),net.minecraft.core.Direction.NORTH,def);
        h.assertTrue(!shallow.formed()&&shallow.problem().contains("only 2 m"),"A pond two metres deep is not a reservoir: "+shallow.problem());
        var dry=dev.qube.spawn_9b5fbb9.station.StructureValidator.validate(level,h.absolutePos(new BlockPos(6,3,13)),net.minecraft.core.Direction.NORTH,def);
        h.assertTrue(!dry.formed()&&dry.problem().contains("still water"),"A sluice gate with no water against it controls nothing");
        h.succeed();
    }
}
