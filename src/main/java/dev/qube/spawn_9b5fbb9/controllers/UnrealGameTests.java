package dev.qube.spawn_9b5fbb9.controllers;

import dev.qube.spawn_9b5fbb9.world.NaturalWorldRules;
import java.util.ArrayList;
import net.minecraft.core.BlockPos;
import net.minecraft.core.component.DataComponents;
import net.minecraft.gametest.framework.GameTestHelper;
import net.minecraft.world.effect.MobEffectInstance;
import net.minecraft.world.effect.MobEffects;
import net.minecraft.world.entity.EntityTypes;
import net.minecraft.world.entity.ExperienceOrb;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.Items;
import net.minecraft.world.item.alchemy.PotionContents;
import net.minecraft.world.item.alchemy.Potions;
import net.minecraft.world.item.crafting.CraftingRecipe;
import net.minecraft.world.phys.Vec3;

/** What does not exist in a natural world cannot be made, used or come by. */
public final class UnrealGameTests {
    private UnrealGameTests(){}

    /** No crafting recipe left standing makes anything the rules ban: each is struck to a recipe that asks for bedrock. */
    public static void unrealRecipesStruck(GameTestHelper h){
        var open=new ArrayList<String>();
        for(var holder:h.getLevel().recipeAccess().getRecipes())
            if(holder.value() instanceof CraftingRecipe recipe&&!recipe.isSpecial()&&!recipe.placementInfo().isImpossibleToPlace()&&!WorldActions.struck(recipe)&&NaturalWorldRules.prohibited(WorldActions.sampleOutput(recipe)))
                open.add(holder.id().identifier().toString());
        h.assertTrue(open.isEmpty(),"Recipes still making banned things (run tools/strike-unreal-recipes.py): "+open);
        h.succeed();
    }

    /** Brewing, enchanting and experience tools are banned; water, the smith's anvil and the natural lodestone are not. */
    public static void unrealItems(GameTestHelper h){
        var healing=PotionContents.createItemStack(Items.POTION,Potions.HEALING);var water=PotionContents.createItemStack(Items.POTION,Potions.WATER);
        for(ItemStack banned:new ItemStack[]{new ItemStack(Items.ENCHANTING_TABLE),new ItemStack(Items.BREWING_STAND),healing,new ItemStack(Items.SPLASH_POTION),
                new ItemStack(Items.GOLDEN_CARROT),new ItemStack(Items.GLISTERING_MELON_SLICE),new ItemStack(Items.TURTLE_HELMET),new ItemStack(Items.SUSPICIOUS_STEW),
                new ItemStack(Items.ANVIL),new ItemStack(Items.GRINDSTONE),new ItemStack(Items.EXPERIENCE_BOTTLE),new ItemStack(Items.TOTEM_OF_UNDYING)})
            h.assertTrue(NaturalWorldRules.prohibited(banned),"Banned: "+banned.getItem());
        h.assertFalse(NaturalWorldRules.prohibited(water),"A bottle of water is water");
        h.assertFalse(NaturalWorldRules.prohibited(new ItemStack(dev.qube.spawn_9b5fbb9.content.SurvivalContent.item("anvil"))),"The smith's anvil is not the vanilla one");
        var lodestone=dev.qube.spawn_9b5fbb9.registry.ModContent.stack("lodestone");
        h.assertTrue(lodestone.isEmpty()||!NaturalWorldRules.prohibited(lodestone),"The natural lodestone of the tech tree is a magnet, not the vanilla compass anchor");
        var sword=new ItemStack(Items.IRON_SWORD);sword.enchant(h.getLevel().registryAccess().lookupOrThrow(net.minecraft.core.registries.Registries.ENCHANTMENT).getOrThrow(net.minecraft.world.item.enchantment.Enchantments.SHARPNESS),3);
        NaturalWorldRules.sanitize(sword);h.assertTrue(!sword.isEmpty()&&!sword.isEnchanted(),"An enchantment is stripped from what bears it");
        h.succeed();
    }

    /** Only effects a body can come by take hold; milk and honey cure nothing; nobody gathers experience. */
    public static void unrealEffects(GameTestHelper h){
        var villager=h.spawn(EntityTypes.VILLAGER,new BlockPos(1,2,1));villager.setNoAi(true);
        villager.addEffect(new MobEffectInstance(MobEffects.REGENERATION,200));villager.addEffect(new MobEffectInstance(MobEffects.NIGHT_VISION,200));villager.addEffect(new MobEffectInstance(MobEffects.POISON,200));
        h.assertTrue(!villager.hasEffect(MobEffects.REGENERATION)&&!villager.hasEffect(MobEffects.NIGHT_VISION),"Healing and sight in the dark are magic");
        h.assertTrue(villager.hasEffect(MobEffects.POISON),"Poison is real");
        var milk=new ItemStack(Items.MILK_BUCKET).get(DataComponents.CONSUMABLE);var honey=new ItemStack(Items.HONEY_BOTTLE).get(DataComponents.CONSUMABLE);
        h.assertTrue(milk!=null&&milk.onConsumeEffects().isEmpty()&&honey!=null&&honey.onConsumeEffects().isEmpty(),"Milk and honey are drunk, and cure nothing");
        var orb=new ExperienceOrb(h.getLevel(),h.absolutePos(new BlockPos(1,2,2)).getX()+.5,h.absolutePos(new BlockPos(1,2,2)).getY(),h.absolutePos(new BlockPos(1,2,2)).getZ()+.5,10);
        h.assertFalse(h.getLevel().addFreshEntity(orb)&&orb.isAlive(),"Experience does not lie about to be gathered");
        h.succeed();
    }
}
