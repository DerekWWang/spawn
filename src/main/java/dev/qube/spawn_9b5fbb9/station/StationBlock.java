package dev.qube.spawn_9b5fbb9.station;

import java.util.function.Consumer;

import org.jspecify.annotations.Nullable;

import dev.qube.spawn_9b5fbb9.knowledge.Society;
import dev.qube.spawn_9b5fbb9.registry.ModContent;
import dev.qube.spawn_9b5fbb9.techtree.TechTree;
import net.minecraft.core.BlockPos;
import net.minecraft.core.Direction;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.Containers;
import net.minecraft.world.InteractionResult;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.context.BlockPlaceContext;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.block.BaseEntityBlock;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.HorizontalDirectionalBlock;
import net.minecraft.world.level.block.Mirror;
import net.minecraft.world.level.block.Rotation;
import net.minecraft.world.level.block.entity.BlockEntity;
import net.minecraft.world.level.block.entity.BlockEntityTicker;
import net.minecraft.world.level.block.entity.BlockEntityType;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.block.state.StateDefinition;
import net.minecraft.world.level.block.state.properties.BooleanProperty;
import net.minecraft.world.level.block.state.properties.EnumProperty;
import net.minecraft.world.phys.BlockHitResult;

/**
 * The controller of a multiblock station or a piece of infrastructure. It does nothing on its own:
 * the structure around it must be built (see {@link StructureValidator}) before it runs.
 */
public class StationBlock extends BaseEntityBlock {
    public static final EnumProperty<Direction> FACING = HorizontalDirectionalBlock.FACING;
    public static final BooleanProperty FORMED = BooleanProperty.create("formed");

    private final String stationId;

    public StationBlock(Properties properties, String stationId) {
        super(properties);
        this.stationId = stationId;
        this.registerDefaultState(this.stateDefinition.any().setValue(FACING, Direction.NORTH).setValue(FORMED, false));
    }

    public String stationId() {
        return stationId;
    }

    public TechTree.StationDef def() {
        return TechTree.get().stationsById.get(stationId);
    }

    @Override
    protected void createBlockStateDefinition(StateDefinition.Builder<Block, BlockState> builder) {
        builder.add(FACING, FORMED);
    }

    @Override
    public BlockState getStateForPlacement(BlockPlaceContext context) {
        return this.defaultBlockState().setValue(FACING, context.getHorizontalDirection().getOpposite());
    }

    @Override
    public void setPlacedBy(Level level, BlockPos pos, BlockState state, @Nullable LivingEntity placer, ItemStack stack) {
        super.setPlacedBy(level, pos, state, placer, stack);
        if (!level.isClientSide() && placer instanceof ServerPlayer player && level.getBlockEntity(pos) instanceof StationBlockEntity be) {
            be.setOperator(Society.keyOf(player));
        }
        if (!level.isClientSide() && level.getBlockEntity(pos) instanceof StationBlockEntity be && be.isWheel()) {
            String why = be.raiseWheel();
            if (why != null && placer instanceof ServerPlayer player) {
                player.sendOverlayMessage(net.minecraft.network.chat.Component.literal("The wheel cannot be raised here: " + why));
            }
        }
    }

    /**
     * A wheel is enlarged where it stands: timber in the hand makes it a size greater in diameter, and wrought iron (a
     * longer axle) a metre broader, the timber for the new face coming out of the pack.
     */
    @Override
    protected InteractionResult useItemOn(ItemStack stack, BlockState state, Level level, BlockPos pos, Player player,
                                          net.minecraft.world.InteractionHand hand, BlockHitResult hit) {
        if (!(level.getBlockEntity(pos) instanceof StationBlockEntity be) || !be.isWheel()) {
            return super.useItemOn(stack, state, level, pos, player, hand, hit);
        }
        boolean timber = stack.is(ModContent.item("timber"));
        boolean axle = stack.is(ModContent.item("wrought_iron"));
        if (!timber && !axle) {
            return super.useItemOn(stack, state, level, pos, player, hand, hit);
        }
        if (level.isClientSide()) {
            return InteractionResult.SUCCESS;
        }
        boolean free = player.getAbilities().instabuild;
        int size = be.wheelSize() + (timber ? 1 : 0);
        int breadth = be.wheelBreadth() + (axle ? 1 : 0);
        int[] made = Wheel.diameters(be.def());
        if (size < made.length && breadth <= Wheel.mostBreadth(be.def())) {
            int need = Wheel.timber(made[size], breadth) - Wheel.timber(be.wheelDiameter(), be.wheelBreadth());
            int have = timber ? stack.getCount() : player.getInventory().countItem(ModContent.item("timber"));
            if (!free && have < need) {
                player.sendOverlayMessage(net.minecraft.network.chat.Component.literal("That takes " + need + " timber"
                        + (timber ? " in the hand" : " in the pack, with the iron for the axle in the hand") + " (have " + have + ")"));
                return InteractionResult.FAIL;
            }
        }
        int[] cost = new int[1];
        String why = be.resizeWheel(size, breadth, cost);
        if (why != null) {
            player.sendOverlayMessage(net.minecraft.network.chat.Component.literal(why));
            return InteractionResult.FAIL;
        }
        if (!free) {
            if (timber) {
                stack.shrink(cost[0]);
            } else {
                stack.shrink(1);
                int left = cost[0];
                for (int i = 0; i < player.getInventory().getContainerSize() && left > 0; i++) {
                    ItemStack s = player.getInventory().getItem(i);
                    if (s.is(ModContent.item("timber"))) {
                        int take = Math.min(left, s.getCount());
                        s.shrink(take);
                        left -= take;
                    }
                }
            }
        }
        player.sendOverlayMessage(net.minecraft.network.chat.Component.literal(be.wheelLine()));
        return InteractionResult.SUCCESS;
    }

    @Override
    protected InteractionResult useWithoutItem(BlockState state, Level level, BlockPos pos, Player player, BlockHitResult hit) {
        if (!level.isClientSide() && player instanceof ServerPlayer sp && level.getBlockEntity(pos) instanceof StationBlockEntity be) {
            if (be.isWheel() && player.isShiftKeyDown()) {
                // Taken down a size: the broad wheel loses a face first, then the wheel its outer ring.
                boolean narrower = be.wheelBreadth() > 1;
                int[] cost = new int[1];
                String why = be.resizeWheel(be.wheelSize() - (narrower ? 0 : 1), be.wheelBreadth() - (narrower ? 1 : 0), cost);
                if (why != null) {
                    sp.sendOverlayMessage(net.minecraft.network.chat.Component.literal(why));
                    return InteractionResult.FAIL;
                }
                if (!player.getAbilities().instabuild) {
                    for (int back = -cost[0]; back > 0; back -= 64) {
                        ItemStack timber = ModContent.stack("timber");
                        timber.setCount(Math.min(64, back));
                        Block.popResource(level, pos, timber);
                    }
                    if (narrower) {
                        Block.popResource(level, pos, ModContent.stack("wrought_iron"));
                    }
                }
                sp.sendOverlayMessage(net.minecraft.network.chat.Component.literal(be.wheelLine()));
                return InteractionResult.SUCCESS;
            }
            if (be.isWheel() && !be.isFormed()) {
                be.raiseWheel(); // mends a broken arm, if the way is clear
            }
            sp.openMenu(be, buf -> buf.writeBlockPos(pos));
        }
        return InteractionResult.SUCCESS;
    }

    @Override
    public @Nullable BlockEntity newBlockEntity(BlockPos pos, BlockState state) {
        return new StationBlockEntity(pos, state);
    }

    @Override
    public <T extends BlockEntity> @Nullable BlockEntityTicker<T> getTicker(Level level, BlockState state, BlockEntityType<T> type) {
        if (!(level instanceof ServerLevel)) {
            return null;
        }
        return createTickerHelper(type, ModContent.STATION_BE.get(),
                (lvl, pos, st, be) -> be.serverTick((ServerLevel) lvl, pos, st));
    }

    @Override
    protected void affectNeighborsAfterRemoval(BlockState state, ServerLevel level, BlockPos pos, boolean movedByPiston) {
        Containers.updateNeighboursAfterDestroy(state, level, pos);
    }

    @Override
    protected BlockState rotate(BlockState state, Rotation rotation) {
        return state.setValue(FACING, rotation.rotate(state.getValue(FACING)));
    }

    @Override
    protected BlockState mirror(BlockState state, Mirror mirror) {
        return state.rotate(mirror.getRotation(state.getValue(FACING)));
    }

    @Override
    protected boolean hasAnalogOutputSignal(BlockState state) {
        return true;
    }

    @Override
    protected int getAnalogOutputSignal(BlockState state, Level level, BlockPos pos, Direction direction) {
        return level.getBlockEntity(pos) instanceof StationBlockEntity be && be.isRunning() ? 15 : 0;
    }

    /** Describes the structure for tooltips and the station screen. */
    public static void describe(TechTree.StationDef def, Consumer<String> out) {
        switch (def.shape()) {
            case "single" -> out.accept("Stands alone: no structure needed.");
            case "area", "shaft", "barrier" -> {
                if (def.note() != null) {
                    out.accept(def.note());
                }
            }
            case "furnace" -> {
                out.accept("A furnace of your own building. Set this firebox in the wall of its hollow, at the foot. Line the hollow all round, course by course, with "
                        + StructureValidator.casingName(def.casing()) + ", on a hearth of the same; any section, and it may widen or narrow as it rises."
                        + (def.openTop() ? " Leave the top open to the sky." : " Close it over" + (def.chimney() ? ", with open sky above the crown for its flue." : ".")));
                StringBuilder sizes = new StringBuilder();
                for (TechTree.Tier t : def.tiers()) {
                    sizes.append(sizes.length() > 0 ? "; " : "").append(StructureValidator.furnaceVolume(def, t)).append(" m3 in ")
                            .append(StructureValidator.furnaceCourses(def, t)).append(" courses");
                    if (def.tiers().size() > 1) {
                        sizes.append(" (").append(t.batch()).append(t.batch() == 1 ? " batch)" : " batches)");
                    }
                }
                out.accept("Hollow: " + sizes);
                if (def.note() != null) {
                    out.accept(def.note());
                }
            }
            case "plant" -> {
                out.accept("Plant of your own arrangement: vessels, columns and pipework of " + StructureValidator.casingName(def.casing())
                        + " joined to this control, in any shape.");
                StringBuilder sizes = new StringBuilder();
                for (TechTree.Tier t : def.tiers()) {
                    sizes.append(sizes.length() > 0 ? "; " : "").append(StructureValidator.plantBlocks(t)).append(" blocks standing ").append(t.h()).append(" m high");
                    if (def.tiers().size() > 1) {
                        sizes.append(" (").append(t.batch()).append(t.batch() == 1 ? " batch)" : " batches)");
                    }
                }
                out.accept("Plant: " + sizes);
                if (def.note() != null) {
                    out.accept(def.note());
                }
            }
            case "wheel" -> {
                boolean sails = Wheel.sails(def);
                int[] made = Wheel.diameters(def);
                out.accept("A machine: set the hub down and the " + (sails ? "sails" : "wheel") + " stands about it, " + made[0]
                        + " m across. Use timber on the hub to make it larger, up to " + made[made.length - 1] + " m"
                        + (sails ? "" : ", and wrought iron to lengthen its axle and make it broader, up to " + Wheel.MOST_BREADTH + " m")
                        + ". Sneak and use it with an empty hand to take it down a size.");
                out.accept(sails ? "What it gives goes with the area the sails sweep and the wind that day. The mill that carries the hub is yours to build."
                        : "What it gives goes with the water that passes its floats, no more than the stream carries, and with any fall across it up to four fifths of its height.");
                if (def.note() != null) {
                    out.accept(def.note());
                }
            }
            case "room" -> {
                out.accept("A building of your own design. Set these fittings in a room, or in its wall: any shape, closed in on every"
                        + " side and overhead, with a door and a built floor.");
                StringBuilder sizes = new StringBuilder();
                for (TechTree.Tier t : def.tiers()) {
                    sizes.append(sizes.length() > 0 ? "; " : "").append(StructureValidator.roomArea(t)).append(" m2 of floor under ")
                            .append(StructureValidator.roomHeadroom(t)).append(" m of headroom");
                    if (def.tiers().size() > 1) {
                        sizes.append(" (").append(t.batch()).append(t.batch() == 1 ? " batch)" : " batches)");
                    }
                }
                out.accept("Room: " + sizes);
                if ("cleanroom".equals(def.family())) {
                    out.accept("Every surface: " + StructureValidator.casingName(def.casing()) + ".");
                }
                if (def.ceiling() != null) {
                    out.accept("Ceiling: one fan filter unit to every " + def.ceiling().perArea() + " m2 of floor.");
                }
                if (def.note() != null) {
                    out.accept(def.note());
                }
            }
            case "yard" -> {
                out.accept("A yard of your own laying: " + StructureValidator.roomArea(def.tiers().get(0)) + " m2 of level floor ("
                        + StructureValidator.casingName(def.casing()) + ") around the cradle, clear overhead.");
                if (def.note() != null) {
                    out.accept(def.note());
                }
            }
            default -> {
                StringBuilder sizes = new StringBuilder();
                for (TechTree.Tier t : def.tiers()) {
                    if (sizes.length() > 0) {
                        sizes.append(", ");
                    }
                    sizes.append(t.w()).append("w x ").append(t.h()).append("h x ").append(t.d()).append("d");
                    if (def.tiers().size() > 1) {
                        sizes.append(" (").append(t.batch()).append(t.batch() == 1 ? " batch)" : " batches)");
                    }
                }
                out.accept(("centered".equals(def.shape()) ? "Built around the controller: " : "Built behind the controller: ") + sizes);
                out.accept("Walls: " + StructureValidator.casingName(def.casing())
                        + ("air".equals(def.interior()) ? "; hollow inside" : "") + (def.openTop() ? "; open top" : "")
                        + (def.chimney() ? "; needs open sky above" : ""));
                if (def.note() != null) {
                    out.accept(def.note());
                }
            }
        }
        if (def.fuelTier() > 0) {
            out.accept("Fuel: " + (def.fuelTier() >= 2 ? "charcoal, coal or coke" : "wood or better")
                    + " unless the charge carries its own fuel.");
        }
        if ("grid".equals(def.power())) {
            out.accept("Power: must be inside Electric grid coverage.");
        } else if ("mechanical".equals(def.power())) {
            out.accept("Power: a running water wheel, windmill or engine nearby, or the grid.");
        }
    }
}
