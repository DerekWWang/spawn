package dev.qube.spawn_9b5fbb9.engineering;

import java.util.Locale;

import dev.qube.spawn_9b5fbb9.techtree.TechTree;

/**
 * What a building is for. The use decides what the structure must provide, not what it is made of or how it is laid
 * out. The uses marked as works are the tech tree's infrastructure: nobody can make a wall or an aqueduct at a bench,
 * so each is built to its builder's own design and judged here (see {@link Works}).
 */
public enum BuildingUse {
    GENERIC("structure", "Any structure: only its soundness is judged."),
    RESIDENCE("residence", "Where people rest: an enclosed, roofed room with a door and a bed for each resident."),
    STORAGE("storage", "Where goods are kept and counted: containers under cover. Enclosed stores keep food longer."),
    PEN("pen", "Where livestock is kept: ground closed in by fences or walls."),
    BARRIER("barrier", "A wall that holds back water: seawall, flood barrier or dam. Judged on the water pressure it resists."),
    FORTIFIED_WALL("fortified_wall"),
    PAVED_ROAD("paved_road"),
    STONE_BRIDGE("stone_bridge"),
    AQUEDUCT("aqueduct"),
    CANAL("canal"),
    RECLAIMED_FARMLAND("reclaimed_farmland"),
    SEWER_SYSTEM("sewer_system"),
    ASPHALT_ROAD("asphalt_road"),
    STEEL_BRIDGE("steel_bridge"),
    SUSPENSION_BRIDGE("suspension_bridge"),
    TUNNEL("tunnel"),
    DEEP_WATER_PORT("deep_water_port"),
    RAILWAY("railway"),
    TELEGRAPH_LINE("telegraph_line"),
    SUBMARINE_TELEGRAPH_CABLE("submarine_telegraph_cable"),
    TELEPHONE_NETWORK("telephone_network"),
    HIGH_RISE_BUILDING("high_rise_building"),
    CLEAN_WATER_SUPPLY("clean_water_supply"),
    DATA_CENTER("data_center");

    public final String id;
    private final String text;
    /** True for the tech tree's infrastructure: judged by {@link Works}, and open only to a society that knows how. */
    public final boolean work;

    BuildingUse(String id, String description) {
        this.id = id;
        this.text = description;
        this.work = false;
    }

    BuildingUse(String id) {
        this.id = id;
        this.text = null;
        this.work = true;
    }

    /** What must stand for the use to be met. A work's words come from the tech tree, so the two never disagree. */
    public String description() {
        if (!work) {
            return text;
        }
        TechTree.WorkDef def = TechTree.get().worksById.get(id);
        return def == null ? id.replace('_', ' ') : def.name() + ": " + def.hint() + ".";
    }

    public static String ids() {
        StringBuilder out = new StringBuilder();
        for (BuildingUse u : values()) {
            out.append(out.length() > 0 ? ", " : "").append(u.id);
        }
        return out.toString();
    }

    public static BuildingUse byId(String id) {
        if (id != null) {
            String key = id.toLowerCase(Locale.ROOT);
            for (BuildingUse u : values()) {
                if (u.id.equals(key) || u.name().toLowerCase(Locale.ROOT).equals(key)) {
                    return u;
                }
            }
        }
        return null;
    }
}
