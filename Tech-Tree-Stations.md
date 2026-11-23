---
title: Tech Tree Stations
---
{% include nav.html %}

# Tech Tree Stations

The tech tree's stations, from the hearth and smelting furnace to the chemical plant and the wafer fab, are buildings. Each is a controller block with a structure you build around it, sized after the real thing. The controller's tooltip and screen (hover the title) describe the structure, and the screen names the first wrong block and its coordinates.

The kiln, bloomery, forge, loom and the survival works are not built this way. They are single survival workstations: see [Building Crafting and Workstations](Building-Crafting-and-Workstations) and [Industrial Manufacturing](Industrial-Manufacturing). Wherever the tree asks for one of them, the survival workstation within 16 blocks is it.

## Building a station

- **Box stations** extend behind the controller, which sits in the middle of the bottom row of the front face. Their walls must be the right material: masonry, refractory brick, steel casing, stainless steel, lead lining, cleanroom panels and so on. Furnaces must be hollow, many have an open top, and anything that burns needs a chimney to the sky.
- **Bigger builds do more.** Furnaces and chemical plants come in several sizes, and the larger ones run more batches at a time. A 3×3×3 smelting furnace works one charge, a 5×4×5 one two.
- **Site rules.** An atmospheric engine needs water for its boiler. A dam has no plan at all: build any wall you like, set the dam sluice gate against the still water it holds, and it counts if the wall holds back at least 4 m of water above open ground on its far side, is of stone, brick, concrete or driven timber, would stand (a gravity wall about half as thick as the depth it holds), and has 40 square metres of reservoir behind it. A pond with a lined bank is not a dam.

## Buildings: any room that serves

A building is designed and built by whoever wants it. There is no item called a cleanroom, a hospital or a laboratory, and no plan to copy. Build a room of any shape. Set the building's **fittings** in it, or in its wall. The fittings say what the room still lacks, and where.

Every building must be:

- **Closed in** on every side and overhead. The survey names the gap.
- **Built**: floor, walls and roof are laid blocks, not bare ground.
- **Entered by a door.**
- **Big enough**: so much floor with so much clear height over it.

| Building | What you set down | Floor | Headroom |
| --- | --- | --- | --- |
| Infirmary | Infirmary fittings | 25 m² | 2 m |
| Hospital | Hospital fittings | 81 m² | 3 m |
| Chemistry laboratory | Laboratory fittings | 25 m² (81 m² under 3 m runs two batches) | 2 m |
| Microbiology laboratory | Microbiology laboratory fittings | 25 m² | 2 m |
| Electronics laboratory | Electronics laboratory fittings | 25 m² | 2 m |
| Cold store | Cold store plant | 9 m² | 2 m |
| Blood bank | Blood bank fittings | 9 m² | 2 m |
| Cleanroom | Cleanroom air handler | 49 m² under 3 m; 169 m² under 4 m runs two batches; 361 m² under 5 m three | 3 m |
| Wafer fab | Wafer fab line | 169 m² | 5 m |
| Advanced wafer fab | Advanced wafer fab line | 529 m² | 7 m |

A **cleanroom**, a wafer fab and an advanced wafer fab are judged for what they are besides. Every surface must be cleanable: cleanroom panels, fan filter units, glass, iron doors, stainless or steel casing, and the tools that stand in it. Filtered air must come down from the ceiling: one fan filter unit over the room for every 16 m² of floor. Semiconductor tools such as the mask aligner, vacuum evaporator and CVD reactor must stand inside a complete cleanroom when the process calls for one, with the room's air against them. A DUV scanner is 5×4×7.

A **shipyard** is a slip you lay: 55 m² of timber or stone floor round the slipway cradle, clear overhead, running down to open water along at least 3 m of its edge.

## Infrastructure: built, then surveyed

A wall, a road, a bridge or an aqueduct is not a thing anyone can hold. There is no item and no recipe. Raise it block by block to your own design. Set a cornerstone against it and give it the use:

```text
/building use <cornerstone> aqueduct
```

Your society must have learned the craft. The survey (`/building survey`) says whether the work is what it claims to be, and reports its measure.

**There are no minimum sizes.** A work has only to be the thing, and to obey the physics every structure obeys:

- **It stands.** The same structural rules as any building. A flat 8 m deck of solid iron sags and fails; a pier under the middle makes it two spans that stand.
- **It holds its water.** A quay or a dyke is judged as any water barrier is.
- **Its water runs.** An aqueduct's water must flow: pour it in at the head and let the channel fall. Water set down all along it stands still and carries nothing.

How long, wide or tall you build is yours to judge.

| Work | What makes it one |
| --- | --- |
| Fortified wall | A wall of stone, brick or concrete that cannot be stepped over (two courses) |
| Paved road | A surface of dressed stone or brick with room to walk over it |
| Asphalt road | A surface of asphalt with room to walk over it |
| Stone bridge | A masonry deck carried across a gap, with air or water under it |
| Steel bridge | An iron or steel deck carried across a gap |
| Suspension bridge | Such a deck with no pier under it, between two towers that rise above it |
| Aqueduct | A built channel in which water runs, carried clear of the ground somewhere along it |
| Canal | Still water lying between built banks |
| Reclaimed farmland | Tilled land lying below water that a dyke holds back |
| Sewer system | A covered conduit (floor, both walls and crown) with water in it |
| Tunnel | A bore a person can walk, under the ground, lined overhead |
| Deep-water port | A quay wall that holds the water it fronts |
| Railway | Track laid in one line |
| Telegraph line | Wire run from one place to another, hanging clear of the ground |
| Submarine telegraph cable | Cable lying under water |
| Telephone network | Wire running into an enclosed exchange room |
| Clean water supply | A filter bed (open water over sand or gravel) and a covered tank of water |
| High-rise building | Enclosed storeys one over another, on an iron, steel or reinforced-concrete frame |
| Data center | An enclosed hall with servers standing in it |

Where a theory or a craft needs a work as evidence (a telegraph line to study switching theory), a working one within 16 blocks is the evidence. A broken one is not.

## Wheels: placed, then enlarged

A water wheel and a windmill's sails are machines. Set the hub down and the wheel stands about it, at its smallest.

| To | Do this |
| --- | --- |
| Make it a size larger | Use timber on the hub. A water wheel is 3, 5, 7 or 9 m across; sails are 5, 7, 9, 11 or 13 m |
| Make a water wheel broader | Use wrought iron on the hub (a longer axle), with the timber for the new face in your pack. Up to 3 m |
| Take it down a size | Sneak and use the hub with an empty hand. The timber comes back |
| Mend a broken arm | Use the hub with an empty hand |

A wheel costs one timber to each metre of arm: 8 for a 3 m wheel, 16 for 5 m, 24 for 7 m, 32 for 9 m, and as much again for each metre of breadth. The larger space must be clear. Take the hub away and the wheel comes down with it.

What a wheel gives goes with its site, not its price.

- **A water wheel** takes 0.5 m³/s through each square metre of its floats that dips in the stream, and no more than the stream's own cross-section carries. It gives 9.81 × flow × (0.65 × fall + 0.15) kW. The fall is the difference in water level from one side of the wheel to the other, as far as four fifths of the wheel's height.
- So a 5 m wheel in a brook one metre wide gives 0.7 kW, however large you make it. The same wheel in a river gives 3.7 kW, limited by its one metre of floats. Two metres broad it takes more of the river. A metre of fall across it is worth four times the current.
- Set the hub so the wheel's lowest row dips into the water: one block above the top block of water for a 3 m wheel, two for 5 m, three for 7 m, four for 9 m. A hub set too high is not wasted: enlarge the wheel until it reaches. More than a third under water it is drowned. In a pond with no current and no fall it does not turn; a river counts as running.
- **Windmill sails** give by the area they sweep and the cube of the wind: 5 m sails about 0.4 kW in a fair breeze, 13 m sails about 2.7 kW, and up to six times that in a gale. The hub must stand in open wind, at least half the sails' diameter and a metre above the ground around, with nothing within 3 m before or behind them but the mill that carries it. The mill is yours to build.

Power is counted in kilowatts. A wheel or an engine drives only what it has the power for.

| Takes | kW |
| --- | --- |
| Work done at the wheel itself, or bellows and stamps driven from it | 0.5 |
| Engine lathe | 0.75 |
| Milling machine | 1 |
| Boring mill | 2.5 |
| Drilling rig | 4 |
| Paper machine | 6 |
| Rolling mill | 10 |

An atmospheric engine gives 4 kW, so it turns a boring mill and not a rolling mill.

## Other things that stand in place

| Marker | What it is |
| --- | --- |
| Grain field | A boundary stone with tilled farmland around it |
| Livestock herd | A fenced pen; it slowly yields dung |
| Shaft mine, deep mine | A headframe over an open shaft 24 or 64 blocks deep |
| Drilling rig | A 12-high derrick over oil- or gas-bearing rock |
| Electric grid | A substation that covers 96 blocks |

## Running a station

- Other stations named as means of production must be complete and within 16 blocks of the one doing the work.
- **Power.** Machine tools need a running water wheel, windmill or engine within reach with the kilowatts to spare, or the grid. An engine burns fuel only while a machine nearby draws power from it. A survival stationary engine within reach also counts. Electrical plant needs grid coverage.
- **Fuel.** Heat stations burn what is in their fuel slot: wood for hearths, charcoal, coal or coke for smelting furnaces ("charcoal is the only fuel hot and clean enough for metal until coke"). A charge that carries its own fuel, like the charcoal in copper smelting or the coke in a blast furnace, needs none. The Bessemer converter needs no fuel at all.
- **Tools wear.** Crucibles, moulds, tool sets, draw plates, photomasks and the like lose durability on every run.
- **Quantities** follow historical recipes and stoichiometry where it matters: 1:3 lime mortar, 75:12.5:12.5 black powder, 88:12 bronze, two alumina per aluminium, N₂ + 3 H₂ → 2 NH₃. Everything else uses one of each.

## Deposits

The tree places 22 kinds of deposit of its own, beside the survival geology's minerals ([Natural Resources and Mining](Natural-Resources-and-Mining)): fireclay, native copper, bog iron, sphalerite, niter, magnetite, amber sand, cinnabar, graphite, pyrolusite, quartz, platinum placers, bitumen seeps, chromite, pentlandite, phosphorite, arsenopyrite, monazite, ilmenite sand, spodumene, and oil and gas reservoirs.

- **Recognised once known.** Some deposits are in the world from the start, but break into plain rubble until the miner's society knows the right theory: platinum and manganese after Chemical elements, zinc after Alloying, and so on.
- **Access.** Shaft-mine ores (sphalerite, cinnabar, graphite, pyrolusite, arsenopyrite) yield only rubble unless mined below a complete shaft mine within 48 blocks. Chromite, nickel and rare earths need a deep mine. Crude oil and natural gas come only from a drilling rig.

Both rules can be changed in `config/spawn_9b5fbb9-local.toml`. Vanilla iron and coal ores are left to the survival rules unless `gateVanillaOres` is turned on.
