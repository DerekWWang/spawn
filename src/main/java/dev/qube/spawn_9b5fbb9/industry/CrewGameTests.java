package dev.qube.spawn_9b5fbb9.industry;

import java.util.List;
import dev.qube.spawn_9b5fbb9.survival.SkillSet.Skill;
import dev.qube.spawn_9b5fbb9.survival.SurvivalApi;
import net.minecraft.gametest.framework.GameTestHelper;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.Blocks;

/** Gangs: every hand a job asks for has a post or a lift to explain it, machines take over posts, and a fire that cannot stop chills. */
public final class CrewGameTests {
    private CrewGameTests(){}
    private static final String M="spawn_9b5fbb9:";
    private static Block plant(String id){return IndustrialContent.PLANT_BLOCKS.get(id).get();}
    private static int most(String key){return Crews.most(key,Industry.RECIPES.get(key));}

    /** No hand is asked for without a reason, and every job has room for the most its gang can want. */
    public static void gangsHaveReasons(GameTestHelper h){
        for(var entry:Industry.RECIPES.entrySet()){
            var r=entry.getValue();if(!r.attended())continue;var gang=Crews.gang(entry.getKey());
            h.assertTrue(r.maxWorkers()>=Crews.most(entry.getKey(),r),"There is room at "+entry.getKey()+" for its whole gang");
            h.assertTrue(gang.lead().machine()==null,"No machine replaces the lead at "+entry.getKey());
            for(var post:gang.posts()){
                h.assertTrue(post.count()>=1&&!post.why().isBlank(),"Every post at "+entry.getKey()+" says why it is there: "+post.name());
                h.assertTrue((post.machine()==null||Crews.MACHINES.contains(post.machine()))&&(post.with()==null||Crews.MACHINES.contains(post.with())),"A post is replaced only by real machines: "+post.machine()+" "+post.with());
            }
        }
        h.assertTrue(most("pig_iron_charcoal")==3&&most("pig_iron")==4,"A blast furnace turn is a founder, a filler and a gutterman, and a coke furnace adds a cinder man");
        h.assertTrue(most("steel")==4&&most("boiler")==4,"A Bessemer pit and a riveting gang are four posts each");
        h.assertTrue(most("musket")==1,"A gunsmith works alone");
        h.assertTrue(Crews.liftHands(50)==1&&Crews.liftHands(100)==2&&Crews.liftHands(200)==3&&Crews.liftHands(400)==3&&Crews.liftHands(1300)==3&&Crews.liftHands(18000)==4,
            "A man lifts a hundredweight; rope tackle a hundred kilograms to each hand on the fall and one to guide; sheerlegs three hands to five tonnes; jacks one at each of four");
        h.assertTrue(most("wagon")==4,"A wagon's 300 kg frame goes up on rope tackle: three on the fall and one guiding");
        h.assertTrue(Crews.gang("pig_iron_charcoal").chill()==12000&&Crews.gang("pig_iron").chill()==8000&&Crews.gang("glass").chill()==6000&&!Crews.gang("steel").continuous()&&!Crews.gang("puddle_iron").continuous(),
            "A charcoal furnace in blast is lost in twelve hours unattended, a coke furnace in eight, a glass furnace in six; a Bessemer blow and a puddling heat are batches");
        h.succeed();
    }

    /** A wagon takes its wright and three more for the frame: short of them nothing is done; spent hands and labourers alone count for nothing. */
    public static void gangFillsItsPosts(GameTestHelper h){
        IndustrialGameTests.floor(h);var level=h.getLevel();
        var wright=IndustrialGameTests.worker(h,7,8,Skill.CONSTRUCTION,8);
        var hands=List.of(IndustrialGameTests.worker(h,9,8,null,0),IndustrialGameTests.worker(h,8,9,null,0),IndustrialGameTests.worker(h,8,7,null,0),IndustrialGameTests.worker(h,9,9,null,0));
        var yard=IndustrialGameTests.works(h,"assembly_yard",8,8);
        h.assertTrue(Industry.select(wright,yard,"wagon").success(),"A yard builds wagons");
        yard.stock.put(M+"vehicle_frame",2L);yard.stock.put(M+"wooden_wheel",4L);yard.stock.put(M+"harness",2L);yard.stock.put("minecraft:oak_planks",4L);
        var alone=Industry.operate(wright,yard);
        h.assertTrue(alone.success()&&alone.message().contains("4 at once")&&alone.message().contains("rope tackle"),"The wright is told who the job needs and why: "+alone.message());
        long now=SurvivalApi.calendar(level);yard.advance(level,now);
        h.assertTrue(!yard.active&&yard.progress==0&&yard.shortHanded==1&&Ledger.count(yard.stock,M+"vehicle_frame")==2,"One wright alone commits no charge and does no work: "+Industry.status(yard));
        var mate=Industry.operate(hands.get(0),yard);Industry.operate(hands.get(1),yard);
        h.assertTrue(mate.message().contains("labourer"),"An unskilled hand joins as a labourer: "+mate.message());
        yard.advance(level,now+20);
        h.assertTrue(!yard.active&&yard.shortHanded==3,"Three are one short of the tackle: "+Industry.status(yard));
        Industry.operate(hands.get(2),yard);yard.advance(level,now+40);
        h.assertTrue(yard.active&&yard.progress>0&&yard.shortHanded==0&&Ledger.count(yard.stock,M+"vehicle_frame")==0,"With three on the fall the frames go in and the work begins: "+Industry.status(yard));
        double worked=yard.progress;
        h.runAfterDelay(21,()->{
            // Twelve hours of works labour is a day's work: a spent wright is not counted.
            var data=wright.getPersistentData();data.putLong("survivalShiftAt",SurvivalApi.calendar(level));data.putLong("survivalShiftTicks",Crews.SHIFT);
            // The yard has been working on its own in the meantime: what counts is that it does no more from here.
            double before=yard.progress;
            yard.advance(level,SurvivalApi.calendar(level));
            h.assertTrue(yard.progress==before&&yard.spent==1&&Industry.status(yard).contains("spent for the day"),"A wright who has done his twelve hours stops the job: "+Industry.status(yard));
            Industry.leave(wright);h.assertTrue(Industry.operate(hands.get(3),yard).success(),"A fourth labourer may stand at the job");
            yard.advance(level,SurvivalApi.calendar(level));
            h.assertTrue(yard.progress==before&&yard.unled&&Industry.status(yard).contains("to lead the gang"),"Four labourers with no wright do nothing: "+Industry.status(yard));
            wright.discard();hands.forEach(net.minecraft.world.entity.Entity::discard);h.succeed();
        });
    }

    /** A boiler: four in the riveting gang and a 1,300 kg shell. Sheerlegs make it liftable; a powered hydraulic riveter takes
     *  the second riveter and the holder-up once an overhead crane can hang the shell to it, and the crane lifts with two. */
    public static void machinesTakeOverPosts(GameTestHelper h){
        IndustrialGameTests.floor(h);var level=h.getLevel();
        var riveter=IndustrialGameTests.worker(h,7,8,Skill.ENGINEERING,8);var yard=IndustrialGameTests.works(h,"assembly_yard",8,8);var recipe=Industry.RECIPES.get("boiler");
        Industry.select(riveter,yard,"boiler");
        h.assertTrue(String.join("; ",yard.site).contains("lifting gear for the boiler of 1300 kg"),"A 1.3 t boiler shell cannot be raised by hand or on a rope tackle: "+yard.site);
        h.setBlock(8,2,13,plant("sheerlegs"));yard.survey(level,recipe);
        h.assertTrue(yard.site.isEmpty()&&yard.need.hands()==4&&yard.need.lift().gear().equals("sheerlegs"),"With sheerlegs the shell goes up, and the riveting gang of four is the larger want: "+yard.need.describe());
        h.setBlock(10,2,10,plant("hydraulic_riveter"));yard.survey(level,recipe);
        h.assertTrue(yard.need.hands()==4&&yard.need.replaced().isEmpty(),"A hydraulic riveter with nothing to drive it replaces nobody: "+yard.need.describe());
        // The works engine: a stationary engine, its boiler, a four-high flue open to the sky and feed water.
        h.setBlock(11,2,10,plant("stationary_engine"));h.setBlock(13,2,10,plant("steam_boiler"));for(int y=2;y<=5;y++)h.setBlock(15,y,10,plant("chimney"));h.setBlock(15,1,12,Blocks.WATER);
        yard.survey(level,recipe);
        h.assertTrue(yard.need.hands()==4&&yard.need.replaced().isEmpty(),"Driven, the riveter still waits for a crane to bring each seam to it: "+yard.need.describe());
        h.setBlock(6,2,12,plant("overhead_crane"));yard.survey(level,recipe);
        h.assertTrue(yard.need.hands()==2&&yard.need.lift().gear().equals("overhead crane")&&yard.need.replaced().stream().anyMatch(s->s.contains("hydraulic riveter"))&&yard.need.posts().size()==2,
            "With the crane hanging the shell, the riveter closes the rivets: a riveter and a heater are left, and the crane lifts with a driver and a slinger: "+yard.need.describe());
        h.assertTrue(Industry.status(yard).contains("done by machine"),"The works says which posts its machines fill: "+Industry.status(yard));
        riveter.discard();h.succeed();
    }

    /** A blast furnace let go for twelve hours chills and the charge is lost; a crucible melt waits; a banked furnace holds two weeks. */
    public static void firesCannotStop(GameTestHelper h){
        IndustrialGameTests.floor(h);var level=h.getLevel();var founder=IndustrialGameTests.worker(h,7,8,Skill.SMITHING,10);var furnace=IndustrialGameTests.works(h,"foundry",8,8);
        long now=SurvivalApi.calendar(level)+20*24000L;
        for(String recipe:new String[]{"pig_iron_charcoal","crucible_steel"}){
            furnace.recipe=recipe;furnace.active=true;furnace.progress=5000;furnace.chills=0;furnace.lastWorked=now-12001;furnace.site=List.of();furnace.siteAt=level.getGameTime();
            furnace.advance(level,now);
            if(recipe.equals("pig_iron_charcoal"))h.assertTrue(!furnace.active&&furnace.progress==0&&furnace.chills==1&&Industry.status(furnace).contains("chilled 1 time"),"A charcoal furnace in blast left twelve hours chills, and the charge sets solid: "+Industry.status(furnace));
            else h.assertTrue(furnace.active&&furnace.progress==5000&&furnace.chills==0,"A crucible melt is a batch that waits for its melter");
        }
        // Banked: a charge of fuel on the hearth, the blast off, the tuyeres stopped.
        furnace.recipe="pig_iron_charcoal";furnace.active=true;furnace.chills=0;furnace.fuel=200000;
        furnace.workers.add(founder.getUUID().toString());founder.getPersistentData().putLong("survivalWorksPos",furnace.getBlockPos().asLong());
        h.assertTrue(Industry.bank(founder,furnace).success()&&furnace.bankedAt>0&&furnace.fuel==200000-96000,"The founder banks the furnace on twelve sacks of fuel: fuel "+furnace.fuel);
        h.assertTrue(furnace.workers.isEmpty()&&!founder.getPersistentData().contains("survivalWorksPos"),"Banking stands the gang down, so it does not blow the furnace in again the next second");
        long banked=furnace.bankedAt;furnace.lastWorked=banked;furnace.site=List.of();furnace.siteAt=level.getGameTime();
        furnace.advance(level,banked+5*24000L);
        h.assertTrue(furnace.active&&furnace.chills==0&&Industry.status(furnace).contains("banked"),"Banked, it holds five days without its gang: "+Industry.status(furnace));
        furnace.siteAt=level.getGameTime();furnace.advance(level,banked+15*24000L);
        h.assertTrue(!furnace.active&&furnace.chills==1,"Past two weeks even a banked furnace is lost");
        founder.discard();h.succeed();
    }
}
