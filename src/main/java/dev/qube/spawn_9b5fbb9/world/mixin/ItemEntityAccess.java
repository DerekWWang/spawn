package dev.qube.spawn_9b5fbb9.world.mixin;

import java.util.UUID;
import net.minecraft.world.entity.Entity;
import net.minecraft.world.entity.EntityReference;
import net.minecraft.world.entity.item.ItemEntity;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.gen.Accessor;

/** Who threw a dropped item, and who alone may take it up, as recorded on it: the game resolves the thrower only while
 * they are loaded, and a drop from someone who has logged off is still a drop and not a find. */
@Mixin(ItemEntity.class)
public interface ItemEntityAccess {
    @Accessor("thrower") EntityReference<Entity> survival$thrower();
    @Accessor("target") UUID survival$target();
}
