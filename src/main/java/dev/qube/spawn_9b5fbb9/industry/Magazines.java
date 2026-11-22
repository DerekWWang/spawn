package dev.qube.spawn_9b5fbb9.industry;

import dev.qube.spawn_9b5fbb9.engineering.Building;
import dev.qube.spawn_9b5fbb9.engineering.BuildingUse;
import dev.qube.spawn_9b5fbb9.engineering.Engineering;
import java.util.ArrayList;
import java.util.HashMap;
import java.util.HashSet;
import java.util.List;
import java.util.Map;
import java.util.Set;
import net.minecraft.core.BlockPos;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.resources.ResourceKey;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.world.Container;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.block.Blocks;
import net.minecraft.world.level.block.CampfireBlock;
import net.minecraft.world.level.block.state.BlockState;
import net.neoforged.neoforge.common.NeoForge;

/**
 * Powder kept anywhere can go up. Every container and works known to hold explosives is looked at every five seconds:
 * open fire beside it sets it off soon, a lit forge, kiln or running furnace works near it sooner or later, and even a
 * torch a block away now and then, as such things did in real magazines. Lightning and any explosion that reaches it set it
 * off at once, so one store can take the next. The blast grows with the cube root of the powder held, and carries fire.
 * <p>
 * Nothing forbids keeping powder by the houses: a store's survey says how far from where people live a store of that
 * size should stand (the quantity-distance rule of the explosives acts), and the blast is what comes of ignoring it.
 */
public final class Magazines {
    private Magazines(){}
    /** Black powder in each explosive thing, in kilograms. */
    private static final Map<String,Double> POWDER=Map.of("minecraft:gunpowder",1.0,"spawn_9b5fbb9:powder_charge",.5,"spawn_9b5fbb9:paper_cartridge",1/96d,"spawn_9b5fbb9:explosive_shell",1.0,"minecraft:tnt",5.0);
    /** Containers and works known to hold explosives, by world. */
    private static final Map<ResourceKey<Level>,Set<Long>> KNOWN=new HashMap<>();
    private static final Map<ResourceKey<Level>,Set<Long>> PENDING=new HashMap<>();

    public static void init(){
        NeoForge.EVENT_BUS.addListener(Magazines::tick);
        NeoForge.EVENT_BUS.addListener(Magazines::closed);
        NeoForge.EVENT_BUS.addListener(Magazines::blast);
        NeoForge.EVENT_BUS.addListener(Magazines::lightning);
        NeoForge.EVENT_BUS.addListener(Magazines::loaded);
    }
    /** Powder put anywhere is known as it goes in (every container insertion is watched); a chunk read from disk is looked
     * through as it loads, so a store is not forgotten across a restart. */
    private static void loaded(net.neoforged.neoforge.event.level.ChunkEvent.Load event){
        if(!(event.getLevel() instanceof ServerLevel level)||!(event.getChunk() instanceof net.minecraft.world.level.chunk.LevelChunk chunk))return;
        for(var be:chunk.getBlockEntities().values())
            if(be instanceof WorksEntity works&&powder(works.stock)+powder(works.products)>0||be instanceof Container c&&powder(c)>0)note(level,be.getBlockPos());
    }

    public static double powder(ItemStack stack){return stack.isEmpty()?0:POWDER.getOrDefault(BuiltInRegistries.ITEM.getKey(stack.getItem()).toString(),0d)*stack.getCount();}
    public static double powder(Container container){double kg=0;for(int i=0;i<container.getContainerSize();i++)kg+=powder(container.getItem(i));return kg;}
    public static double powder(Map<String,Long> ledger){double kg=0;for(var e:POWDER.entrySet())kg+=e.getValue()*Ledger.count(ledger,e.getKey());return kg;}
    /** Inhabited-building distance for a store of this much black powder: 16 m times the cube root of its TNT equivalent (about half its mass). */
    public static double safeDistance(double powderKg){return powderKg<=0?0:15.9*Math.cbrt(powderKg*.5);}
    /** The blast of this much powder, on Minecraft's scale where a block of TNT (about five kilograms of powder) is 4. */
    public static float power(double powderKg){return (float)Math.clamp(4*Math.cbrt(Math.max(.01,powderKg)/5),1,12);}

    public static void note(ServerLevel level,BlockPos pos){KNOWN.computeIfAbsent(level.dimension(),k->new HashSet<>()).add(pos.asLong());}

    /** What is held at a place, in kilograms of powder: a container's contents, or a works' stock and finished goods. */
    static double held(ServerLevel level,BlockPos pos){
        if(!level.isLoaded(pos))return 0;
        var be=level.getBlockEntity(pos);
        if(be instanceof WorksEntity works)return powder(works.stock)+powder(works.products);
        if(be instanceof Container container)return powder(container);
        return 0;
    }

    /** The chance in a five-second look that something here sets the powder off. */
    public static double ignition(ServerLevel level,BlockPos pos){
        double chance=0;
        for(BlockPos p:BlockPos.betweenClosed(pos.offset(-6,-2,-6),pos.offset(6,3,6))){
            double d=Math.sqrt(p.distSqr(pos));BlockState state=level.getBlockState(p);
            if(d<=2&&(state.is(Blocks.FIRE)||state.is(Blocks.LAVA)))chance=Math.max(chance,.5);
            else if(d<=3&&state.is(Blocks.CAMPFIRE)&&state.getValue(CampfireBlock.LIT))chance=Math.max(chance,.2);
            else if(d<=1.5&&(state.is(Blocks.TORCH)||state.is(Blocks.WALL_TORCH)))chance=Math.max(chance,.05);
            else if(d<=2.5&&(state.is(Blocks.TORCH)||state.is(Blocks.WALL_TORCH)))chance=Math.max(chance,.01);
            if(d<=4&&level.getBlockEntity(p) instanceof dev.qube.spawn_9b5fbb9.content.WorkstationEntity station&&station.fuel>0&&!station.input.isEmpty())chance=Math.max(chance,.05);
            if(d<=6&&!p.equals(pos)&&level.getBlockEntity(p) instanceof WorksEntity works&&works.active&&works.fuel>0)chance=Math.max(chance,.05);
        }
        return chance;
    }

    /** Sets off what is held at a place: the powder is spent, and the blast takes the store and what stands around it. */
    public static boolean detonate(ServerLevel level,BlockPos pos){
        double kg=held(level,pos);var known=KNOWN.get(level.dimension());if(known!=null)known.remove(pos.asLong());
        if(kg<=0)return false;
        var be=level.getBlockEntity(pos);
        if(be instanceof WorksEntity works){for(String id:POWDER.keySet()){works.stock.remove(id);works.products.remove(id);}works.active=false;works.setChanged();}
        else if(be instanceof Container container){for(int i=0;i<container.getContainerSize();i++)if(powder(container.getItem(i))>0)container.setItem(i,ItemStack.EMPTY);}
        level.explode(null,pos.getX()+.5,pos.getY()+.5,pos.getZ()+.5,power(kg),true,Level.ExplosionInteraction.TNT);
        return true;
    }

    private static void tick(net.neoforged.neoforge.event.tick.ServerTickEvent.Post event){
        for(ServerLevel level:event.getServer().getAllLevels()){
            if(level.getGameTime()%100!=0)continue;
            var pending=PENDING.remove(level.dimension());
            if(pending!=null)for(long p:pending)detonate(level,BlockPos.of(p));
            // Stores are looked through for powder as they are counted; containers elsewhere are known once someone puts it in.
            for(Building b:Engineering.in(level)){
                if(b.use!=BuildingUse.STORAGE||!b.dimension.equals(level.dimension())||b.assessment==null)continue;
                for(BlockPos pos:b.assessment.containers)if(level.isLoaded(pos)&&level.getBlockEntity(pos) instanceof Container c&&powder(c)>0)note(level,pos);
            }
            var known=KNOWN.get(level.dimension());if(known==null||known.isEmpty())continue;
            for(long packed:new ArrayList<>(known)){
                BlockPos pos=BlockPos.of(packed);if(!level.isLoaded(pos))continue;
                if(held(level,pos)<=0){known.remove(packed);continue;}
                double chance=ignition(level,pos);
                if(chance>0&&level.getRandom().nextDouble()<chance)detonate(level,pos);
            }
        }
    }
    private static void closed(net.neoforged.neoforge.event.entity.player.PlayerContainerEvent.Close event){
        if(!(event.getEntity().level() instanceof ServerLevel level))return;
        for(var slot:event.getContainer().slots)if(slot.container instanceof net.minecraft.world.level.block.entity.BlockEntity be&&powder(slot.getItem())>0)note(level,be.getBlockPos());
    }
    /** What a blast reaches that holds powder goes up after it. */
    private static void blast(net.neoforged.neoforge.event.level.ExplosionEvent.Detonate event){
        if(!(event.getLevel() instanceof ServerLevel level))return;var known=KNOWN.get(level.dimension());if(known==null)return;
        for(BlockPos pos:event.getAffectedBlocks())if(known.contains(pos.asLong()))PENDING.computeIfAbsent(level.dimension(),k->new HashSet<>()).add(pos.asLong());
    }
    /** Lightning: a magazine struck or close by goes up. */
    private static void lightning(net.neoforged.neoforge.event.entity.EntityJoinLevelEvent event){
        if(!(event.getLevel() instanceof ServerLevel level)||!(event.getEntity() instanceof net.minecraft.world.entity.LightningBolt bolt))return;
        var known=KNOWN.get(level.dimension());if(known==null)return;
        for(long packed:new ArrayList<>(known)){BlockPos pos=BlockPos.of(packed);double d=Math.sqrt(pos.distToCenterSqr(bolt.position()));if(d<=4||d<=8&&level.getRandom().nextInt(3)==0)PENDING.computeIfAbsent(level.dimension(),k->new HashSet<>()).add(packed);}
    }

    /** For a store's survey: how much powder it holds and whether homes stand nearer than its safe distance. */
    public static List<String> survey(ServerLevel level,Building store){
        var out=new ArrayList<String>();if(store.assessment==null)return out;double kg=0;
        for(BlockPos pos:store.assessment.containers)if(level.isLoaded(pos)&&level.getBlockEntity(pos) instanceof Container c)kg+=powder(c);
        if(kg<=0)return out;double safe=safeDistance(kg);
        out.add("powder="+Math.round(kg*10)/10d+"kg safe distance from homes="+Math.round(safe)+"m");
        for(Building home:Engineering.in(level)){
            if(home.use!=BuildingUse.RESIDENCE||!home.dimension.equals(store.dimension))continue;
            double d=Math.sqrt(home.bounds().distanceToSqr(store.bounds().getCenter()));
            if(d<safe)out.add("problem: "+home.name+" is "+Math.round(d)+"m from this store of "+Math.round(kg)+"kg of powder; a blast would reach it (keep homes "+Math.round(safe)+"m off, and fire, torches and furnaces away)");
        }
        return out;
    }
}
