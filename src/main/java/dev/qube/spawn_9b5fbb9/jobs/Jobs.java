package dev.qube.spawn_9b5fbb9.jobs;

import java.util.ArrayList;
import java.util.Comparator;
import java.util.HashMap;
import java.util.HashSet;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Locale;
import java.util.Map;
import java.util.Set;
import java.util.UUID;

import org.jspecify.annotations.Nullable;

import com.google.gson.JsonArray;
import com.google.gson.JsonObject;
import com.mojang.brigadier.arguments.IntegerArgumentType;
import com.mojang.brigadier.arguments.StringArgumentType;
import com.mojang.serialization.Codec;
import com.mojang.serialization.codecs.RecordCodecBuilder;

import dev.qube.spawn_9b5fbb9.content.Production;
import dev.qube.spawn_9b5fbb9.content.WorkstationEntity;
import dev.qube.spawn_9b5fbb9.culture.Culture;
import dev.qube.spawn_9b5fbb9.industry.Industry;
import dev.qube.spawn_9b5fbb9.industry.WorksEntity;
import dev.qube.spawn_9b5fbb9.knowledge.KnowledgeData;
import dev.qube.spawn_9b5fbb9.spawn_9b5fbb9;
import dev.qube.spawn_9b5fbb9.station.StationBlockEntity;
import dev.qube.spawn_9b5fbb9.survival.SkillApi;
import dev.qube.spawn_9b5fbb9.survival.SurvivalApi.ActionResult;
import dev.qube.spawn_9b5fbb9.techtree.TechTree;
import net.minecraft.ChatFormatting;
import net.minecraft.commands.CommandSourceStack;
import net.minecraft.commands.Commands;
import net.minecraft.commands.arguments.EntityArgument;
import net.minecraft.commands.arguments.coordinates.BlockPosArgument;
import net.minecraft.core.BlockPos;
import net.minecraft.network.chat.ClickEvent;
import net.minecraft.network.chat.Component;
import net.minecraft.network.chat.HoverEvent;
import net.minecraft.network.chat.MutableComponent;
import net.minecraft.resources.Identifier;
import net.minecraft.server.MinecraftServer;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.entity.Entity;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.entity.Mob;
import net.minecraft.world.level.block.entity.BlockEntity;
import net.minecraft.world.level.saveddata.SavedData;
import net.minecraft.world.level.saveddata.SavedDataType;
import net.minecraft.world.phys.Vec3;
import net.neoforged.neoforge.common.NeoForge;
import net.neoforged.neoforge.event.RegisterCommandsEvent;
import net.neoforged.neoforge.event.tick.ServerTickEvent;

/**
 * The work board. Every place where things are made (a survival workstation, a works, a tech-tree station) is entered
 * on the board when it first stands, and stays there while it does. Anyone may post a job to a station: so many runs
 * of something it makes. The board then finds the work a hand: someone of the same society who is free, near enough,
 * and able to do that work (who has the skill a workstation or a works asks, or whose society knows the craft a
 * station practises). That person is told where to go. When they stand at the station the work is begun for them, and
 * the board counts what the station turns out until the job is done.
 *
 * <p>The board does no work itself and waives nothing. The station's own rules still decide whether the work can go
 * on (its inputs, its fuel, its gang, its power); when it cannot, the job says why in the station's own words.</p>
 */
public final class Jobs {
    /** How near a hand must stand for the work to be begun, how far away one may be found, and how long one is waited for. */
    public static final int REACH = 6;
    public static final int RANGE = 160;
    public static final long WAIT = 6000;

    public static final String QUEUED = "queued", ASSIGNED = "assigned", WORKING = "working", DONE = "done", CANCELLED = "cancelled";

    private Jobs() {
    }

    // ------------------------------------------------------------------ the record

    /** A place where things are made. */
    public record Station(String dimension, long pos, String kind, String type, long seen) {
        static final Codec<Station> CODEC = RecordCodecBuilder.create(i -> i.group(
                Codec.STRING.fieldOf("dimension").forGetter(Station::dimension),
                Codec.LONG.fieldOf("pos").forGetter(Station::pos),
                Codec.STRING.fieldOf("kind").forGetter(Station::kind),
                Codec.STRING.fieldOf("type").forGetter(Station::type),
                Codec.LONG.optionalFieldOf("seen", 0L).forGetter(Station::seen)
        ).apply(i, Station::new));

        public BlockPos at() {
            return BlockPos.of(pos);
        }

        public String key() {
            return dimension + "|" + pos;
        }

        public String name() {
            if ("station".equals(kind)) {
                TechTree.StationDef def = TechTree.get().stationsById.get(type);
                return def == null ? type.replace('_', ' ') : def.name().toLowerCase(Locale.ROOT);
            }
            return type.replace('_', ' ');
        }
    }

    /** So many runs of one thing at one station. */
    public static final class Job {
        static final Codec<Job> CODEC = RecordCodecBuilder.create(i -> i.group(
                Codec.INT.fieldOf("id").forGetter(j -> j.id),
                Codec.STRING.fieldOf("society").forGetter(j -> j.society),
                Codec.STRING.optionalFieldOf("by", "").forGetter(j -> j.by),
                Codec.STRING.fieldOf("dimension").forGetter(j -> j.dimension),
                Codec.LONG.fieldOf("pos").forGetter(j -> j.pos),
                Codec.STRING.fieldOf("kind").forGetter(j -> j.kind),
                Codec.STRING.fieldOf("type").forGetter(j -> j.type),
                Codec.STRING.fieldOf("recipe").forGetter(j -> j.recipe),
                Codec.INT.fieldOf("wanted").forGetter(j -> j.wanted),
                Codec.INT.optionalFieldOf("done", 0).forGetter(j -> j.done),
                Codec.STRING.optionalFieldOf("status", QUEUED).forGetter(j -> j.status),
                Codec.STRING.listOf().optionalFieldOf("workers", List.of()).forGetter(j -> j.workers),
                Codec.STRING.optionalFieldOf("note", "").forGetter(j -> j.note),
                Codec.LONG.optionalFieldOf("baseline", 0L).forGetter(j -> j.baseline),
                Codec.LONG.optionalFieldOf("since", 0L).forGetter(j -> j.since),
                Codec.BOOL.optionalFieldOf("running", false).forGetter(j -> j.running)
        ).apply(i, Job::new));

        public final int id;
        public final String society;
        public final String by;
        public final String dimension;
        public final long pos;
        public final String kind;
        public final String type;
        public final String recipe;
        public final int wanted;
        public int done;
        public String status;
        public final List<String> workers = new ArrayList<>();
        /** Why the work is not going on, in the station's own words; empty while it is. */
        public String note;
        public long baseline;
        public long since;
        public boolean running;

        Job(int id, String society, String by, String dimension, long pos, String kind, String type, String recipe, int wanted, int done,
            String status, List<String> workers, String note, long baseline, long since, boolean running) {
            this.id = id;
            this.society = society;
            this.by = by;
            this.dimension = dimension;
            this.pos = pos;
            this.kind = kind;
            this.type = type;
            this.recipe = recipe;
            this.wanted = wanted;
            this.done = done;
            this.status = status;
            this.workers.addAll(workers);
            this.note = note;
            this.baseline = baseline;
            this.since = since;
            this.running = running;
        }

        public BlockPos at() {
            return BlockPos.of(pos);
        }

        public boolean open() {
            return !DONE.equals(status) && !CANCELLED.equals(status);
        }

        public String key() {
            return dimension + "|" + pos;
        }
    }

    public static final class Board extends SavedData {
        static final Codec<Board> CODEC = RecordCodecBuilder.create(i -> i.group(
                Station.CODEC.listOf().optionalFieldOf("stations", List.of()).forGetter(b -> List.copyOf(b.stations.values())),
                Job.CODEC.listOf().optionalFieldOf("jobs", List.of()).forGetter(b -> b.jobs),
                Codec.INT.optionalFieldOf("next", 1).forGetter(b -> b.next),
                Codec.unboundedMap(Codec.STRING, Codec.STRING).optionalFieldOf("hands", Map.of()).forGetter(b -> Map.copyOf(b.hands))
        ).apply(i, Board::new));
        public static final SavedDataType<Board> TYPE = new SavedDataType<>(Identifier.fromNamespaceAndPath(spawn_9b5fbb9.MODID, "work_board"), Board::new, CODEC);

        public final Map<String, Station> stations = new LinkedHashMap<>();
        public final List<Job> jobs = new ArrayList<>();
        /** People who are not players but have been put at the board's disposal, and the society each works for. */
        public final Map<String, String> hands = new HashMap<>();
        int next = 1;

        public Board() {
        }

        private Board(List<Station> stations, List<Job> jobs, int next, Map<String, String> hands) {
            stations.forEach(s -> this.stations.put(s.key(), s));
            this.jobs.addAll(jobs);
            this.next = next;
            this.hands.putAll(hands);
        }
    }

    public static Board board(MinecraftServer server) {
        return server.getDataStorage().computeIfAbsent(Board.TYPE);
    }

    private static String dimension(ServerLevel level) {
        return level.dimension().identifier().toString();
    }

    // ------------------------------------------------------------------ stations

    /** What stands at a place, if it is somewhere things are made. */
    public static @Nullable Station read(ServerLevel level, BlockPos pos) {
        BlockEntity be = level.getBlockEntity(pos);
        String dim = dimension(level);
        if (be instanceof WorkstationEntity ws) {
            String type = Production.stationId(ws);
            return Set.of("kiln", "bloomery", "forge", "anvil", "loom").contains(type) ? new Station(dim, pos.asLong(), "workstation", type, level.getGameTime()) : null;
        }
        if (be instanceof WorksEntity works) {
            return new Station(dim, pos.asLong(), "works", works.station(), level.getGameTime());
        }
        if (be instanceof StationBlockEntity station && station.def() != null && !station.def().hosts().isEmpty()) {
            return new Station(dim, pos.asLong(), "station", station.stationId(), level.getGameTime());
        }
        return null;
    }

    /** Called by a station as it stands and works: it is entered on the board, and kept there. */
    public static void seen(ServerLevel level, BlockPos pos) {
        Station s = read(level, pos);
        if (s == null) {
            return;
        }
        Board board = board(level.getServer());
        Station old = board.stations.put(s.key(), s);
        if (old == null || !old.type().equals(s.type())) {
            board.setDirty();
        }
    }

    /** What a station makes: the names a job may be posted for. */
    public static List<String> makes(Station s) {
        List<String> out = new ArrayList<>();
        switch (s.kind()) {
            case "workstation" -> Production.RECIPES.forEach((id, r) -> {
                if (r.station().equals(s.type())) {
                    out.add(id);
                }
            });
            case "works" -> Industry.RECIPES.forEach((id, r) -> {
                if (r.station().equals(s.type())) {
                    out.add(id);
                }
            });
            default -> {
                TechTree.StationDef def = TechTree.get().stationsById.get(s.type());
                if (def != null) {
                    out.addAll(def.hosts());
                }
            }
        }
        out.sort(Comparator.naturalOrder());
        return out;
    }

    /** What a recipe is called by people rather than by the board. */
    public static String title(String kind, String recipe) {
        if ("station".equals(kind)) {
            TechTree.FunctionDef f = TechTree.get().functionsById.get(recipe);
            return f == null ? recipe : f.name() + " (" + recipe + ")";
        }
        return recipe.replace('_', ' ');
    }

    // ------------------------------------------------------------------ posting and cancelling

    private static ActionResult ok(String text) {
        return new ActionResult(true, text);
    }

    private static ActionResult fail(String text) {
        return new ActionResult(false, text);
    }

    /** Posts a job: {@code count} runs of {@code recipe} at the station standing at {@code pos}. */
    public static ActionResult post(ServerLevel level, String society, String by, BlockPos pos, String recipe, int count) {
        Station s = read(level, pos);
        if (s == null) {
            return fail("Nothing is made at " + pos.getX() + " " + pos.getY() + " " + pos.getZ() + ": a job is posted to a workstation, a works or a station");
        }
        seen(level, pos);
        if (count < 1 || count > 10000) {
            return fail("A job is for 1 to 10000 runs");
        }
        if (!makes(s).contains(recipe)) {
            return fail("The " + s.name() + " does not make " + recipe + "; see /jobs recipes " + pos.getX() + " " + pos.getY() + " " + pos.getZ());
        }
        if ("station".equals(s.kind()) && !KnowledgeData.get(level.getServer()).knows(society, recipe)) {
            return fail("Your society does not know how to perform " + title(s.kind(), recipe) + " yet");
        }
        Board board = board(level.getServer());
        Job job = new Job(board.next++, society, by, s.dimension(), s.pos(), s.kind(), s.type(), recipe, count, 0, QUEUED, List.of(), "", 0, level.getGameTime(), false);
        board.jobs.add(job);
        board.setDirty();
        return ok("Job " + job.id + " posted: " + title(s.kind(), recipe) + " x" + count + " at the " + s.name() + " at " + pos.getX() + " " + pos.getY() + " " + pos.getZ()
                + ". It will be given to the first free hand who can do it.");
    }

    public static @Nullable Job job(MinecraftServer server, int id) {
        for (Job j : board(server).jobs) {
            if (j.id == id) {
                return j;
            }
        }
        return null;
    }

    public static ActionResult cancel(ServerLevel level, String society, int id) {
        Job j = job(level.getServer(), id);
        if (j == null || !j.open()) {
            return fail("There is no open job " + id);
        }
        if (!j.society.equals(society)) {
            return fail("Job " + id + " is another society's");
        }
        release(level, j, "cancelled");
        j.status = CANCELLED;
        board(level.getServer()).setDirty();
        return ok("Job " + id + " cancelled with " + j.done + " of " + j.wanted + " done");
    }

    /** The open job this person is on, if any. */
    public static @Nullable Job of(MinecraftServer server, LivingEntity actor) {
        String id = actor.getStringUUID();
        for (Job j : board(server).jobs) {
            if (j.open() && j.workers.contains(id)) {
                return j;
            }
        }
        return null;
    }

    /** Puts someone who is not a player at the board's disposal, to work for a society (or, with null, takes them off it). */
    public static void enlist(MinecraftServer server, LivingEntity hand, @Nullable String society) {
        Board board = board(server);
        if (society == null) {
            board.hands.remove(hand.getStringUUID());
        } else {
            board.hands.put(hand.getStringUUID(), society);
        }
        board.setDirty();
    }

    /** The society a person's work at the board is for: the one they were enlisted to, or their own. */
    public static String society(MinecraftServer server, LivingEntity actor) {
        String enlisted = board(server).hands.get(actor.getStringUUID());
        return enlisted != null ? enlisted : Culture.society(actor);
    }

    // ------------------------------------------------------------------ who can do what

    /** Everyone the board may call on in this world: the players in it, and whoever has been enlisted. */
    static List<LivingEntity> people(ServerLevel level) {
        List<LivingEntity> out = new ArrayList<>();
        for (ServerPlayer p : level.players()) {
            if (p.isAlive() && !p.isSpectator()) {
                out.add(p);
            }
        }
        for (String id : board(level.getServer()).hands.keySet()) {
            try {
                Entity e = level.getEntity(UUID.fromString(id));
                if (e instanceof LivingEntity living && living.isAlive() && !out.contains(living)) {
                    out.add(living);
                }
            } catch (IllegalArgumentException malformed) {
                // not a person
            }
        }
        return out;
    }

    /** Whether this person has what the work asks: the skill for a workstation or a works, the society's knowledge for a station. */
    public static boolean able(ServerLevel level, LivingEntity actor, Job job) {
        switch (job.kind) {
            case "workstation" -> {
                Production.Recipe r = Production.RECIPES.get(job.recipe);
                return r != null && (r.skill() == null || SkillApi.level(actor, r.skill()) >= r.minimumSkill());
            }
            case "works" -> {
                Industry.Recipe r = Industry.RECIPES.get(job.recipe);
                return r != null && (r.skill() == null || SkillApi.level(actor, r.skill()) >= r.minimumSkill());
            }
            default -> {
                return KnowledgeData.get(level.getServer()).knows(job.society, job.recipe);
            }
        }
    }

    /** What the work asks of whoever does it, for the board to say when nobody can. */
    static String asks(Job job) {
        switch (job.kind) {
            case "workstation" -> {
                Production.Recipe r = Production.RECIPES.get(job.recipe);
                return r == null || r.skill() == null || r.minimumSkill() <= 0 ? "" : r.skill().name().toLowerCase(Locale.ROOT) + " " + r.minimumSkill();
            }
            case "works" -> {
                Industry.Recipe r = Industry.RECIPES.get(job.recipe);
                return r == null || r.skill() == null || r.minimumSkill() <= 0 ? "" : r.skill().name().toLowerCase(Locale.ROOT) + " " + r.minimumSkill();
            }
            default -> {
                return "";
            }
        }
    }

    private static boolean free(MinecraftServer server, LivingEntity actor, Job job) {
        if (of(server, actor) != null) {
            return false;
        }
        // Someone standing at a works is at work there already, unless it is this one.
        var data = actor.getPersistentData();
        return !data.contains("survivalWorksPos") || "works".equals(job.kind) && data.getLongOr("survivalWorksPos", 0) == job.pos;
    }

    private static @Nullable LivingEntity person(ServerLevel level, String id) {
        try {
            return level.getEntity(UUID.fromString(id)) instanceof LivingEntity living ? living : null;
        } catch (IllegalArgumentException malformed) {
            return null;
        }
    }

    private static void tell(@Nullable LivingEntity actor, String text) {
        if (actor instanceof ServerPlayer player) {
            player.sendSystemMessage(Component.literal(text).withStyle(ChatFormatting.AQUA));
        }
    }

    private static String where(Job j) {
        BlockPos p = j.at();
        return "the " + new Station(j.dimension, j.pos, j.kind, j.type, 0).name() + " at " + p.getX() + " " + p.getY() + " " + p.getZ();
    }

    private static void release(ServerLevel level, Job j, String why) {
        for (String id : j.workers) {
            LivingEntity actor = person(level, id);
            if (actor == null) {
                continue;
            }
            if ("works".equals(j.kind) && actor.getPersistentData().getLongOr("survivalWorksPos", Long.MIN_VALUE) == j.pos) {
                Industry.leave(actor);
            }
            tell(actor, "Job " + j.id + " (" + title(j.kind, j.recipe) + " at " + where(j) + ") is " + why + ": you are free.");
        }
        j.workers.clear();
        j.running = false;
    }

    // ------------------------------------------------------------------ the dispatcher

    /** One look over the board for one world: stations checked, hands found for waiting jobs, work under way pushed on. */
    public static void tick(ServerLevel level) {
        MinecraftServer server = level.getServer();
        Board board = board(server);
        String dim = dimension(level);
        long now = level.getGameTime();
        // A station that has been taken down leaves the board, and its jobs with it.
        board.stations.values().removeIf(s -> {
            if (!s.dimension().equals(dim) || !level.isLoaded(s.at()) || read(level, s.at()) != null) {
                return false;
            }
            for (Job j : board.jobs) {
                if (j.open() && j.key().equals(s.key())) {
                    release(level, j, "over, for the station is gone");
                    j.status = CANCELLED;
                    j.note = "the station was taken down";
                }
            }
            board.setDirty();
            return true;
        });
        Set<String> busy = new HashSet<>();
        for (Job j : board.jobs) {
            if (j.open() && !j.workers.isEmpty()) {
                busy.add(j.key());
            }
        }
        List<LivingEntity> people = null;
        for (Job j : board.jobs) {
            if (!j.open() || !j.dimension.equals(dim) || !level.isLoaded(j.at())) {
                continue;
            }
            String before = j.status + "|" + j.note + "|" + j.done + "|" + j.workers.size();
            if (j.workers.isEmpty()) {
                // One job at a time at one station; the rest wait their turn in the order they were posted.
                if (busy.contains(j.key())) {
                    j.note = "waits its turn at the station";
                } else {
                    if (people == null) {
                        people = people(level);
                    }
                    LivingEntity hand = choose(level, people, j, true);
                    if (hand != null) {
                        take(j, hand, now);
                        busy.add(j.key());
                    } else {
                        String asks = asks(j);
                        j.note = "nobody free within " + RANGE + " blocks can do it" + (asks.isEmpty() ? "" : " (it asks " + asks + ")");
                    }
                }
            } else {
                if (people == null) {
                    people = people(level);
                }
                work(level, j, now, people);
            }
            if (!before.equals(j.status + "|" + j.note + "|" + j.done + "|" + j.workers.size())) {
                board.setDirty();
            }
        }
        // Finished and cancelled jobs are kept a day for the record, then struck off.
        if (board.jobs.removeIf(j -> !j.open() && now - j.since > 24000)) {
            board.setDirty();
        }
    }

    /** The nearest free person of the job's society who can do it (or, for a labourer's place in a gang, anyone free). */
    static @Nullable LivingEntity choose(ServerLevel level, List<LivingEntity> people, Job j, boolean mustBeAble) {
        Vec3 at = Vec3.atCenterOf(j.at());
        LivingEntity best = null;
        double nearest = (double) RANGE * RANGE;
        for (LivingEntity p : people) {
            if (j.workers.contains(p.getStringUUID()) || !society(level.getServer(), p).equals(j.society) || !free(level.getServer(), p, j)
                    || mustBeAble && !able(level, p, j)) {
                continue;
            }
            double d = p.distanceToSqr(at);
            if (d < nearest) {
                nearest = d;
                best = p;
            }
        }
        return best;
    }

    private static void take(Job j, LivingEntity hand, long now) {
        j.workers.add(hand.getStringUUID());
        if (!WORKING.equals(j.status)) {
            j.status = ASSIGNED;
        }
        j.since = now;
        j.note = hand.getName().getString() + " is on the way";
        tell(hand, "Job " + j.id + ": " + title(j.kind, j.recipe) + " x" + (j.wanted - j.done) + " at " + where(j) + ". Go and stand at it; the work begins when you do.");
    }

    private static void work(ServerLevel level, Job j, long now, List<LivingEntity> people) {
        Vec3 at = Vec3.atCenterOf(j.at());
        LivingEntity lead = null;
        for (String id : new ArrayList<>(j.workers)) {
            LivingEntity actor = person(level, id);
            if (actor == null || !actor.isAlive()) {
                j.workers.remove(id);
                continue;
            }
            if (actor.distanceToSqr(at) <= REACH * REACH) {
                lead = lead == null ? actor : lead;
            } else if (actor instanceof Mob mob && mob.getNavigation().isDone()) {
                mob.getNavigation().moveTo(at.x, at.y, at.z, 1.0);
            }
        }
        if (j.workers.isEmpty()) {
            j.status = QUEUED;
            j.running = false;
            j.note = "its hand is gone; it waits for another";
            return;
        }
        if (lead == null) {
            if (now - j.since > WAIT) {
                release(level, j, "given to someone else, for nobody came to it");
                j.status = QUEUED;
            }
            return;
        }
        j.status = WORKING;
        j.since = now;
        BlockEntity be = level.getBlockEntity(j.at());
        if (be instanceof WorkstationEntity ws) {
            atWorkstation(j, lead, ws);
        } else if (be instanceof WorksEntity works) {
            atWorks(level, j, lead, works, people, now);
        } else if (be instanceof StationBlockEntity station) {
            atStation(j, lead, station);
        }
        if (j.done >= j.wanted) {
            release(level, j, "done");
            j.status = DONE;
            j.note = "";
            for (ServerPlayer p : level.getServer().getPlayerList().getPlayers()) {
                if (p.getGameProfile().name().equals(j.by)) {
                    tell(p, "Job " + j.id + " is done: " + title(j.kind, j.recipe) + " x" + j.wanted + " at " + where(j) + ".");
                }
            }
        }
    }

    private static void atWorkstation(Job j, LivingEntity actor, WorkstationEntity ws) {
        if (j.running && !ws.output.isEmpty()) {
            Production.collect(actor, ws);
            j.done++;
            j.running = false;
            if (j.done >= j.wanted) {
                return;
            }
        }
        if (j.running) {
            j.note = "";
            return;
        }
        if (!ws.output.isEmpty()) {
            j.note = "finished work lies uncollected at the station";
            return;
        }
        String reply = Production.start(actor, ws, j.recipe);
        if (reply.startsWith("Started") || reply.startsWith("Took up")) {
            j.running = true;
            j.note = "";
        } else {
            j.note = reply;
        }
    }

    private static void atWorks(ServerLevel level, Job j, LivingEntity lead, WorksEntity works, List<LivingEntity> people, long now) {
        Industry.Recipe recipe = Industry.RECIPES.get(j.recipe);
        if (recipe == null) {
            j.note = "that is no longer made";
            return;
        }
        if (!j.running) {
            if (!j.recipe.equals(works.recipe)) {
                ActionResult set = Industry.select(lead, works, j.recipe);
                if (!set.success()) {
                    j.note = set.message();
                    return;
                }
            }
            j.baseline = works.batches - j.done;
            j.running = true;
        }
        j.done = (int) Math.max(j.done, works.batches - j.baseline);
        if (j.done >= j.wanted) {
            return;
        }
        j.note = "";
        if (recipe.attended()) {
            Vec3 at = Vec3.atCenterOf(j.at());
            for (String id : j.workers) {
                LivingEntity actor = person(level, id);
                if (actor != null && actor.distanceToSqr(at) <= REACH * REACH && !works.workers.contains(id)) {
                    ActionResult joined = Industry.operate(actor, works);
                    if (!joined.success()) {
                        j.note = actor.getName().getString() + ": " + joined.message();
                    }
                }
            }
            // A gang job wants more hands than one: the board sends labourers until the works has its number.
            if (works.shortHanded > 0 && j.workers.size() < works.workers.size() + works.shortHanded) {
                LivingEntity more = choose(level, people, j, false);
                if (more != null) {
                    take(j, more, now);
                } else {
                    j.note = "short of " + works.shortHanded + (works.shortHanded == 1 ? " hand" : " hands") + ", and nobody else is free";
                }
            }
        }
        if (j.note.isEmpty() && !works.site.isEmpty()) {
            j.note = Industry.siteLine(works);
        }
    }

    private static void atStation(Job j, LivingEntity actor, StationBlockEntity station) {
        if (!j.running) {
            String problem = station.takeJob(actor, j.recipe, j.society);
            if (problem != null) {
                j.note = problem;
                return;
            }
            j.baseline = station.completedRuns() - j.done;
            j.running = true;
        }
        j.done = (int) Math.max(j.done, station.completedRuns() - j.baseline);
        if (actor instanceof ServerPlayer player) {
            station.loadFrom(player);
        }
        List<String> missing = station.missing();
        j.note = missing.isEmpty() ? "" : missing.get(0);
    }

    // ------------------------------------------------------------------ what people see

    private static String line(Job j) {
        String who = j.workers.isEmpty() ? "" : " [" + j.workers.size() + (j.workers.size() == 1 ? " hand" : " hands") + "]";
        return "#" + j.id + " " + j.status + " " + j.done + "/" + j.wanted + " " + title(j.kind, j.recipe) + " at " + where(j) + who + (j.note.isEmpty() ? "" : ": " + j.note);
    }

    /** The whole board as data, for anything that reads it rather than looks at it. */
    public static JsonObject json(ServerLevel level, @Nullable LivingEntity viewer) {
        Board board = board(level.getServer());
        JsonObject out = new JsonObject();
        String society = viewer == null ? null : Culture.society(viewer);
        JsonArray stations = new JsonArray();
        for (Station s : board.stations.values()) {
            JsonObject o = new JsonObject();
            BlockPos p = s.at();
            o.addProperty("kind", s.kind());
            o.addProperty("type", s.type());
            o.addProperty("dimension", s.dimension());
            o.addProperty("x", p.getX());
            o.addProperty("y", p.getY());
            o.addProperty("z", p.getZ());
            stations.add(o);
        }
        out.add("stations", stations);
        JsonArray jobs = new JsonArray();
        Job mine = viewer == null ? null : of(level.getServer(), viewer);
        for (Job j : board.jobs) {
            if (society != null && !society.equals(j.society)) {
                continue;
            }
            jobs.add(json(level, j));
        }
        out.add("jobs", jobs);
        if (mine != null) {
            out.add("mine", json(level, mine));
        }
        return out;
    }

    private static JsonObject json(ServerLevel level, Job j) {
        JsonObject o = new JsonObject();
        BlockPos p = j.at();
        o.addProperty("id", j.id);
        o.addProperty("status", j.status);
        o.addProperty("kind", j.kind);
        o.addProperty("station", j.type);
        o.addProperty("recipe", j.recipe);
        o.addProperty("wanted", j.wanted);
        o.addProperty("done", j.done);
        o.addProperty("dimension", j.dimension);
        o.addProperty("x", p.getX());
        o.addProperty("y", p.getY());
        o.addProperty("z", p.getZ());
        o.addProperty("note", j.note);
        JsonArray workers = new JsonArray();
        for (String id : j.workers) {
            LivingEntity actor = person(level, id);
            workers.add(actor == null ? id : actor.getName().getString());
        }
        o.add("workers", workers);
        return o;
    }

    private static MutableComponent button(String label, String command, String hint, boolean run) {
        return Component.literal("[" + label + "]").withStyle(s -> s.withColor(ChatFormatting.YELLOW)
                .withClickEvent(run ? new ClickEvent.RunCommand(command) : new ClickEvent.SuggestCommand(command))
                .withHoverEvent(new HoverEvent.ShowText(Component.literal(hint))));
    }

    private static int show(CommandSourceStack source, @Nullable LivingEntity viewer) {
        ServerLevel level = source.getLevel();
        Board board = board(level.getServer());
        String society = viewer == null ? null : Culture.society(viewer);
        String dim = dimension(level);
        Vec3 here = source.getPosition();
        source.sendSuccess(() -> Component.literal("--- Work board ---").withStyle(ChatFormatting.GOLD), false);
        int shown = 0;
        for (Station s : board.stations.values()) {
            BlockPos p = s.at();
            if (!s.dimension().equals(dim) || here.distanceToSqr(Vec3.atCenterOf(p)) > (double) RANGE * RANGE) {
                continue;
            }
            String at = p.getX() + " " + p.getY() + " " + p.getZ();
            int waiting = 0;
            String doing = "idle";
            for (Job j : board.jobs) {
                if (j.open() && j.key().equals(s.key())) {
                    waiting++;
                    if (!j.workers.isEmpty()) {
                        doing = title(j.kind, j.recipe) + " " + j.done + "/" + j.wanted;
                    }
                }
            }
            String text = s.name() + " at " + at + ": " + doing + (waiting > 0 ? ", " + waiting + (waiting == 1 ? " job" : " jobs") + " posted" : "") + " ";
            MutableComponent row = Component.literal(text).withStyle(ChatFormatting.GRAY)
                    .append(button("What it makes", "/jobs recipes " + at, "List what a job can be posted for here", true)).append(" ")
                    .append(button("Post a job", "/jobs add " + at + " ", "Type what to make, and how many runs", false));
            source.sendSuccess(() -> row, false);
            if (++shown >= 40) {
                break;
            }
        }
        if (shown == 0) {
            source.sendSuccess(() -> Component.literal("No workstation, works or station stands within " + RANGE + " blocks.").withStyle(ChatFormatting.GRAY), false);
        }
        for (Job j : board.jobs) {
            if (society != null && !society.equals(j.society)) {
                continue;
            }
            MutableComponent row = Component.literal(line(j) + " ").withStyle(j.open() ? (j.note.isEmpty() ? ChatFormatting.WHITE : ChatFormatting.YELLOW) : ChatFormatting.DARK_GRAY);
            if (j.open()) {
                row.append(button("Cancel", "/jobs cancel " + j.id, "Take this job off the board", true));
            }
            source.sendSuccess(() -> row, false);
        }
        return 1;
    }

    private static int reply(CommandSourceStack source, ActionResult result) {
        if (result.success()) {
            source.sendSuccess(() -> Component.literal(result.message()), false);
            return 1;
        }
        source.sendFailure(Component.literal(result.message()));
        return 0;
    }

    private static @Nullable LivingEntity viewer(CommandSourceStack source) {
        return source.getEntity() instanceof LivingEntity living ? living : null;
    }

    private static void commands(RegisterCommandsEvent event) {
        var root = Commands.literal("jobs").executes(c -> show(c.getSource(), viewer(c.getSource())));
        root.then(Commands.literal("list").executes(c -> show(c.getSource(), viewer(c.getSource()))));
        root.then(Commands.literal("json").executes(c -> {
            String text = json(c.getSource().getLevel(), viewer(c.getSource())).toString();
            c.getSource().sendSuccess(() -> Component.literal(text), false);
            return 1;
        }));
        root.then(Commands.literal("mine").executes(c -> {
            LivingEntity me = viewer(c.getSource());
            Job j = me == null ? null : of(c.getSource().getServer(), me);
            String text = j == null ? "You are on no job." : line(j);
            c.getSource().sendSuccess(() -> Component.literal(text), false);
            return j == null ? 0 : 1;
        }));
        root.then(Commands.literal("recipes").then(Commands.argument("pos", BlockPosArgument.blockPos()).executes(c -> {
            BlockPos pos = BlockPosArgument.getBlockPos(c, "pos");
            Station s = read(c.getSource().getLevel(), pos);
            if (s == null) {
                c.getSource().sendFailure(Component.literal("Nothing is made there"));
                return 0;
            }
            seen(c.getSource().getLevel(), pos);
            String at = pos.getX() + " " + pos.getY() + " " + pos.getZ();
            c.getSource().sendSuccess(() -> Component.literal("The " + s.name() + " makes:").withStyle(ChatFormatting.GOLD), false);
            for (String id : makes(s)) {
                MutableComponent row = Component.literal(title(s.kind(), id) + " ").withStyle(ChatFormatting.GRAY)
                        .append(button("Post", "/jobs add " + at + " " + id + " 1", "Post a job for this; change the number of runs before sending", false));
                c.getSource().sendSuccess(() -> row, false);
            }
            return 1;
        })));
        root.then(Commands.literal("add").then(Commands.argument("pos", BlockPosArgument.blockPos()).then(Commands.argument("recipe", StringArgumentType.word())
                .executes(c -> add(c.getSource(), BlockPosArgument.getBlockPos(c, "pos"), StringArgumentType.getString(c, "recipe"), 1))
                .then(Commands.argument("runs", IntegerArgumentType.integer(1, 10000))
                        .executes(c -> add(c.getSource(), BlockPosArgument.getBlockPos(c, "pos"), StringArgumentType.getString(c, "recipe"), IntegerArgumentType.getInteger(c, "runs")))))));
        root.then(Commands.literal("cancel").then(Commands.argument("id", IntegerArgumentType.integer(1)).executes(c -> {
            LivingEntity me = viewer(c.getSource());
            Job j = job(c.getSource().getServer(), IntegerArgumentType.getInteger(c, "id"));
            String society = me != null ? Culture.society(me) : j == null ? "" : j.society;
            return reply(c.getSource(), cancel(c.getSource().getLevel(), society, IntegerArgumentType.getInteger(c, "id")));
        })));
        root.then(Commands.literal("enlist").requires(Commands.hasPermission(Commands.LEVEL_GAMEMASTERS)).then(Commands.argument("who", EntityArgument.entity()).executes(c -> {
            if (!(EntityArgument.getEntity(c, "who") instanceof LivingEntity hand)) {
                c.getSource().sendFailure(Component.literal("That is not someone who can work"));
                return 0;
            }
            LivingEntity me = viewer(c.getSource());
            String society = me != null ? Culture.society(me) : Culture.society(hand);
            enlist(c.getSource().getServer(), hand, society);
            c.getSource().sendSuccess(() -> Component.literal(hand.getName().getString() + " is at the board's disposal, for " + society), false);
            return 1;
        })));
        root.then(Commands.literal("dismiss").requires(Commands.hasPermission(Commands.LEVEL_GAMEMASTERS)).then(Commands.argument("who", EntityArgument.entity()).executes(c -> {
            if (EntityArgument.getEntity(c, "who") instanceof LivingEntity hand) {
                enlist(c.getSource().getServer(), hand, null);
            }
            return 1;
        })));
        event.getDispatcher().register(root);
    }

    private static int add(CommandSourceStack source, BlockPos pos, String recipe, int runs) {
        LivingEntity me = viewer(source);
        if (me == null) {
            source.sendFailure(Component.literal("A job is posted by someone, for their society"));
            return 0;
        }
        return reply(source, post(source.getLevel(), Culture.society(me), me.getName().getString(), pos, recipe, runs));
    }

    private static void ticked(ServerTickEvent.Post event) {
        MinecraftServer server = event.getServer();
        if (server.getTickCount() % 20 != 0) {
            return;
        }
        for (ServerLevel level : server.getAllLevels()) {
            if (!board(server).jobs.isEmpty() || !board(server).stations.isEmpty()) {
                tick(level);
            }
        }
    }

    public static void init() {
        NeoForge.EVENT_BUS.addListener(Jobs::commands);
        NeoForge.EVENT_BUS.addListener(Jobs::ticked);
    }

    /** For tests: an empty board. */
    public static void clear(MinecraftServer server) {
        Board board = board(server);
        board.stations.clear();
        board.jobs.clear();
        board.hands.clear();
        board.setDirty();
    }

    static Map<String, Integer> counts(MinecraftServer server) {
        Map<String, Integer> out = new HashMap<>();
        for (Job j : board(server).jobs) {
            out.merge(j.status, 1, Integer::sum);
        }
        return out;
    }
}
