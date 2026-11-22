package dev.qube.spawn_9b5fbb9.industry;

import dev.qube.spawn_9b5fbb9.environment.EnvironmentApi;
import dev.qube.spawn_9b5fbb9.environment.WorldEnvironment;
import dev.qube.spawn_9b5fbb9.survival.SurvivalApi;
import net.minecraft.core.BlockPos;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.phys.AABB;
import net.minecraft.world.phys.Vec3;

/**
 * What a working furnace or still puts into the air. Coal smoke, sulphur and metal fumes from a foundry, acid gas and
 * chlorine from a chemical works, the smoke of a power station's or an engine's boilers: everyone who breathes it near
 * the works takes some into their lungs, and breathed for long enough it wears them out (see {@code SurvivalState}).
 * The dose falls off with the square of distance from the works, is carried downwind by the regional wind (and kept
 * from the upwind side), and is thinned by height of chimney, which is why works built tall stacks. Siting is the
 * remedy: homes upwind, and some way off.
 */
public final class Fumes {
    private Fumes(){}
    /** No works' smoke is counted beyond this. */
    public static final int REACH=48;
    /** Distance at which a works' rated emission is breathed in full; nearer than this the hearth's own draught carries it off. */
    public static final double NEAR=8;

    /** Smoke per second breathed at {@link #NEAR} blocks from a working works with no chimney, in dose units. */
    public static double emission(String station){
        return switch(station){
            case "chemical_works"->1.0; // acid gas, chlorine, sulphur: the alkali trade's "noxious vapours"
            case "power_station"->0.6;
            case "foundry"->0.3;
            case "machine_shop"->0.2;   // the shop engine's boiler
            default->0;
        };
    }

    /** How much of a works' smoke reaches a place: square-law dilution, the wind's plume, and the chimney's height. */
    public static double share(BlockPos works,Vec3 at,int chimney,double windX,double windZ){
        double dx=at.x-(works.getX()+.5),dz=at.z-(works.getZ()+.5),d=Math.max(1,Math.sqrt(dx*dx+dz*dz+Math.pow(at.y-works.getY(),2)));
        if(d>REACH)return 0;
        double concentration=Math.min(1,NEAR*NEAR/(d*d));
        double wind=Math.sqrt(windX*windX+windZ*windZ),plume=1;
        if(wind>.5&&Math.hypot(dx,dz)>1){double cos=(dx*windX+dz*windZ)/(wind*Math.hypot(dx,dz));plume=1+.8*cos*Math.min(1,wind/6);}
        return concentration*plume/(1+chimney/4d);
    }

    /** A works that has worked these five seconds: the smoke reaches everyone near it. */
    static void emit(ServerLevel level,WorksEntity works,double seconds){
        double rate=emission(works.station());if(rate<=0)return;
        BlockPos pos=works.getBlockPos();int chimney=Facility.chimney(level,pos);double wx=0,wz=0;
        if(WorldEnvironment.active(level)){var weather=EnvironmentApi.at(level,pos);wx=weather.windX();wz=weather.windZ();}
        for(LivingEntity body:level.getEntitiesOfClass(LivingEntity.class,new AABB(pos).inflate(REACH),e->e.isAlive()&&SurvivalApi.isHumanoid(e)&&!SurvivalApi.exempt(e))){
            double dose=rate*seconds*share(pos,body.position(),chimney,wx,wz);if(dose<=0)continue;
            var state=SurvivalApi.state(body);state.breathe(dose);SurvivalApi.save(body,state);
        }
    }
}
