package dev.qube.spawn_9b5fbb9.industry;

import dev.qube.spawn_9b5fbb9.engineering.Building;
import dev.qube.spawn_9b5fbb9.engineering.BuildingUse;
import dev.qube.spawn_9b5fbb9.engineering.Engineering;
import java.util.ArrayList;
import java.util.List;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.world.Container;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.phys.Vec3;

/**
 * A works' yard: the stores around it. A furnace hearth, a mill floor or a bench holds the charge being worked and the
 * next one, and nothing like a season's ore. The rest stands in stores nearby, from which the yard hands bring each charge
 * as it is wanted and to which they carry what is made. Where the stores are, how big they are and what is kept in them
 * is the works' supply: a works with no store near it is fed and cleared by hand, a charge at a time.
 */
public final class Yard {
    private Yard(){}
    /** How far yard hands carry: a store whose walls come within this many blocks of the works serves it. */
    public static final int REACH=24;
    /** Charges of each input the works itself holds: the one being worked and the next. */
    public static final int CHARGES=2;
    /** Batches of finished goods the works floor holds before there is no room to go on. */
    public static final int FINISHED=4;

    public record Store(Building building,List<Container> containers){}

    /** The sound, stocked stores of the works' yard, nearest first. */
    public static List<Store> stores(ServerLevel level,WorksEntity works){
        Vec3 at=Vec3.atCenterOf(works.getBlockPos());var out=new ArrayList<Store>();
        for(Building b:Engineering.in(level)){
            if(b.use!=BuildingUse.STORAGE||!b.dimension.equals(level.dimension())||!b.bounds().inflate(REACH).contains(at))continue;
            var assessment=Engineering.current(level,b);if(assessment==null||!assessment.functional)continue;
            var containers=new ArrayList<Container>();
            for(var pos:assessment.containers)if(level.isLoaded(pos)&&level.getBlockEntity(pos) instanceof Container container)containers.add(container);
            if(!containers.isEmpty())out.add(new Store(b,containers));
        }
        out.sort(java.util.Comparator.comparingDouble(s->s.building().bounds().distanceToSqr(at)));
        return out;
    }

    /** How much more of an input the works will take in: up to two charges of it are held at the works. */
    public static long room(WorksEntity works,Industry.Recipe recipe,String ingredient){
        Integer per=recipe.inputs().get(ingredient);if(per==null)return 0;
        return Math.max(0,(long)CHARGES*per-Ledger.count(works.stock,ingredient));
    }

    /** Brings from the yard what the next charge lacks. Answers whether the works now holds a whole charge. */
    public static boolean fill(ServerLevel level,WorksEntity works,Industry.Recipe recipe){
        if(Ledger.has(works.stock,recipe.inputs()))return true;
        List<Store> stores=null;
        for(var entry:recipe.inputs().entrySet()){
            long want=entry.getValue()-Ledger.count(works.stock,entry.getKey());if(want<=0)continue;
            if(stores==null)stores=stores(level,works);
            for(Store store:stores){
                for(Container container:store.containers()){
                    for(int slot=0;slot<container.getContainerSize()&&want>0;slot++){
                        ItemStack stack=container.getItem(slot);
                        if(stack.isEmpty()||stack.isDamaged()||!Ledger.matches(entry.getKey(),Ledger.id(stack))||!Ledger.unfit(stack).isEmpty())continue;
                        int n=(int)Math.min(stack.getCount(),want);ItemStack part=stack.split(n);Ledger.stow(works.stock,part,n,level);want-=n;container.setChanged();
                        dev.qube.spawn_9b5fbb9.logistics.Ledger.flow(level.getServer(),store.building().society,"consumed",Ledger.id(part),n,level.getRandom());
                    }
                    if(want<=0)break;
                }
                if(want<=0)break;
            }
        }
        return Ledger.has(works.stock,recipe.inputs());
    }

    /** Fills the fuel bunker from the yard's coal, coke, charcoal or wood, when it has burnt below a charge's worth. */
    static void stoke(ServerLevel level,WorksEntity works,long below){
        if(works.fuel>=below)return;
        for(Store store:stores(level,works))for(Container container:store.containers())for(int slot=0;slot<container.getContainerSize();slot++){
            ItemStack stack=container.getItem(slot);int heat=Industry.fuelValue(stack);
            if(stack.isEmpty()||heat<=0||heat!=8000&&works.station().equals("foundry"))continue; // a furnace hearth wants coal, coke or charcoal
            long units=Math.min(stack.getCount(),Math.max(0,(works.fuelLimit()-works.fuel)/heat));if(units<=0)return;
            stack.shrink((int)units);works.fuel+=units*heat;container.setChanged();works.setChanged();
            if(works.fuel>=works.fuelLimit()/2)return;
        }
    }

    /** Carries finished goods off the works floor into the yard's stores, where there is room. */
    public static void clear(ServerLevel level,WorksEntity works){
        if(works.products.isEmpty())return;
        List<Store> stores=null;
        for(String id:new ArrayList<>(works.products.keySet())){
            if(id.startsWith("vehicle:"))continue;
            if(stores==null){stores=stores(level,works);if(stores.isEmpty())return;}
            for(int guard=0;guard<64&&works.products.containsKey(id);guard++){
                ItemStack stack=Ledger.withdrawStack(works.products,id,level);if(stack.isEmpty())break;
                int before=stack.getCount();
                for(Store store:stores){for(Container container:store.containers()){insert(container,stack);if(stack.isEmpty())break;}if(stack.isEmpty())break;}
                int stored=before-stack.getCount();
                if(stored>0)dev.qube.spawn_9b5fbb9.logistics.Ledger.flow(level.getServer(),stores.getFirst().building().society,"produced",id,stored,level.getRandom());
                if(!stack.isEmpty()){Ledger.stow(works.products,stack,stack.getCount(),level);break;} // the stores are full
            }
        }
        works.setChanged();
    }
    private static void insert(Container container,ItemStack stack){
        for(int slot=0;slot<container.getContainerSize()&&!stack.isEmpty();slot++){
            ItemStack there=container.getItem(slot);
            if(!there.isEmpty()&&ItemStack.isSameItemSameComponents(there,stack)&&there.getCount()<there.getMaxStackSize()){int n=Math.min(stack.getCount(),there.getMaxStackSize()-there.getCount());there.grow(n);stack.shrink(n);container.setChanged();}
        }
        for(int slot=0;slot<container.getContainerSize()&&!stack.isEmpty();slot++){
            if(container.getItem(slot).isEmpty()&&container.canPlaceItem(slot,stack)){container.setItem(slot,stack.split(Math.min(stack.getCount(),stack.getMaxStackSize())));container.setChanged();}
        }
    }

    /** Whether the finished goods left on the works floor leave no room to go on. */
    public static boolean full(WorksEntity works,Industry.Recipe recipe){
        if(recipe.vehicle())return false;
        return Ledger.count(works.products,recipe.output())>=(long)FINISHED*Math.max(1,recipe.amount());
    }
}
