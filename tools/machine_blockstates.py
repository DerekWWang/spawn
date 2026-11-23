"""Writes the blockstates of the survival machines that come in more than one size.

A wind rotor fills a square of cells but shows a blade only along its eight arms; which cells those are depends on the
size it stands at (see MachineBlock.Size.solid and IndustrialContent.MACHINE_SCALES). Run after changing either.
"""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "src", "main", "resources", "assets", "spawn_9b5fbb9", "blockstates")
NS = "spawn_9b5fbb9:block/"

ROTOR = [(9, 9, 4), (13, 13, 6)]  # width, height, hub level, by scale


def rotor():
    parts = []
    for scale, (w, h, core_y) in enumerate(ROTOR):
        core_x = (w - 1) // 2
        hub = core_x + w * core_y
        blades = []
        for part in range(w * h):
            dx, dy = part % w - core_x, part // w - core_y
            if part != hub and (dx == 0 or dy == 0 or abs(dx) == abs(dy)):
                blades.append(str(part))
        parts.append({"when": {"scale": str(scale), "part": str(hub)}, "apply": {"model": NS + "wind_rotor"}})
        parts.append({"when": {"scale": str(scale), "facing": "north|south", "part": "|".join(blades)},
                      "apply": {"model": NS + "wind_rotor_blade"}})
        parts.append({"when": {"scale": str(scale), "facing": "east|west", "part": "|".join(blades)},
                      "apply": {"model": NS + "wind_rotor_blade", "y": 90}})
    return {"multipart": parts}


if __name__ == "__main__":
    with open(os.path.join(OUT, "wind_rotor.json"), "w", encoding="utf-8", newline="\n") as f:
        json.dump(rotor(), f, indent=1)
        f.write("\n")
    print("wrote wind_rotor.json")
