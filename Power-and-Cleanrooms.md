---
title: Power and Cleanrooms
---
{% include nav.html %}

# Power and Cleanrooms

Electricity is made by a dynamo turned by steam, falling water or wind, and carried along cable ducts to the works that need it. A cleanroom is a sealed, filtered, powered room that semiconductor work cannot do without. Both are layouts you build to rules; neither is a single magic block.

## The power station

A power station is the switchboard block (built at an assembly yard) plus the plant around it.

| It needs | Where |
| --- | --- |
| At least one generating set: a generator and something to turn it | The generator within three blocks of the switchboard, or anywhere beside a cable duct that runs to it (up to 600 blocks of duct). Its prime mover within four blocks of the generator. One generating set feeds one switchboard: a second power station in reach of the same generator or prime mover gets nothing from it |
| For a steam set: a stationary engine, and a steam boiler | The boiler within four blocks of the engine or of the switchboard. Each generator needs its own engine |
| For a steam set: a chimney at least 6 high, open to the sky | Within three blocks of the boiler |
| For a steam set: feed water | Within six blocks of the boiler |
| For a steam set: fuel | Stoked into the switchboard: coal, coke, charcoal, logs or sticks. It bunkers 8,000 sacks (200 tonnes) |
| For a water set: a water turbine in a dam | See Water power below |
| For a wind set: a wind rotor on a tower | See Wind power below |

`/survival works status` at the switchboard shows whether it is running, its generators, its capacity split into steam and water-and-wind, what each turbine and rotor is giving and why, the load in the current second, and fuel in sacks. The station surveys its plant every five seconds.

### Water power

There is no dam block. A dam is whatever you build that holds still water above a turbine, and the game judges it.

| Rule | Value |
| --- | --- |
| The turbine | Built at an assembly yard: 2 x 2 x 2. Set it into the foot of the dam so that the reservoir's still water stands against it |
| Tailrace | An open channel beside the turbine's foot on the side away from the reservoir. It must run out under the open sky: a closed pocket is not a tailrace. Of several ways out, the turbine discharges to the lowest water |
| Head | The fall from the reservoir's surface to the tailwater, or to the turbine's foot if the tailrace is dry. At least 2 m |
| The wall | Judged all round the reservoir, wherever a built wall has the water on one face and open air or lower water on the other: a gravity wall must be about half as thick as the depth of water against it. It must be of stone, brick, concrete or driven timber; glass, wool and the like hold nothing. A wall that would give way stops the turbine and `status` says where. Living rock, and a bank that is only faced with masonry, are not judged |
| Flow | 3 m3/s if the reservoir's surface lies in a river and is at least 40 square metres, plus 0.005 m3/s for each square metre of its surface. A turbine as made has a 2 m runner and passes at most 2 m3/s. All turbines on one reservoir share the flow in proportion to their runners, however far apart they stand |
| Size | Use another turbine on one that stands and its runner goes to 3 m (three turbines' works in all, passing 4.5 m3/s), then to 4 m (eight, passing 8 m3/s). The larger space must be clear. Sneak and use it with an empty hand to take it down a size. A great runner on a small reservoir gives no more than the water does |
| Output | 9.81 x flow x head x 0.8 kilowatts. A river dammed 6 m high gives a turbine 94 kW, enough for two dynamos |

A dynamo takes at most 35 kW, so a strong turbine wants several dynamos within four blocks of it.

### Wind power

| Rule | Value |
| --- | --- |
| The rotor | Built at an assembly yard: a wheel nine metres across, placed by its hub. It needs the whole 9 x 9 disc clear. Use a second rotor on it and it becomes thirteen metres across, sweeping and giving a little over twice as much (rated 21 kW), on a hub at least ten metres up. Sneak and use it with an empty hand to take it back down |
| The tower | Yours to build. The hub must stand at least 8 m above the ground around it |
| Clear air | Nothing within four blocks before or behind the disc, except the dynamo and tower directly behind the hub |
| Wind | About 5.5 m/s in fair weather, 9 in rain and 14 in a storm, freshening and dropping through the day, and a little stronger with height |
| Output | Follows the cube of the wind: about 2 kW in a fair breeze, up to its rated 10 kW |

Water and wind are drawn on first and burn nothing. A station with only steam sets stops when its bunker is empty.

## Kilowatts

| Rule | Value |
| --- | --- |
| Capacity | Up to 35 kW per dynamo: all of it from a fifty-horsepower steam engine, or as much as its turbine or rotor gives |
| Coal burned | 2.5 kg per kilowatt-hour: 16 fuel ticks a second for each kilowatt of demand |
| Cable loss | About two percent per hundred metres: demand at the switchboard is the load times (1 + cable length / 5,000) |
| Longest run | 1,600 blocks of cable duct from consumer to switchboard |

A consumer is connected when a continuous run of power cable blocks leads from it to the switchboard. Cable ducts may pass through walls and floors, including a cleanroom shell. Each block of cable is a metre of lead-sheathed main: 6 kg of copper and 8 kg of lead. Each block of cable is a metre of lead-sheathed main: 6 kg of copper and 8 kg of lead.

Each electric recipe draws its real load while its crew works. If the station cannot carry the load (too few generators, or out of fuel) the job stops and says so. The energy a batch costs follows the work actually done, so a batch costs the same kilowatt-hours whether three people work it or one.

| Process | Load | Specific energy |
| --- | --- | --- |
| Furnace silicon (arc furnace) | 400 kW | 12 MWh per tonne |
| Phosphorus (arc furnace) | 100 kW | 12.5 kWh per kg |
| Polysilicon | 150 kW | 150 kWh per kg |
| Aluminium (electrolytic cell) | 100 kW | 25 kWh per kg |
| Tungsten (electrolytic cell) | 50 kW | |
| Crystal pulling | 30 kW | |
| Wafer stages | 15 to 25 kW | |
| Other electronics work | 10 kW | |
| Cleanroom filters | 3 kW plus half a kilowatt per filter unit | |

An arc furnace making silicon needs twelve generating sets to itself. A potline needs three, and a small fab with its filters two.

## Cleanroom rules

Every wafer stage, dicing and packaging must be done at an electronics works that stands inside a cleanroom. The works surveys the room it stands in every five seconds.

| Rule | Requirement |
| --- | --- |
| Sealed | The space the works stands in must be fully enclosed. A room larger than 15 x 15 x 7 counts as unsealed |
| Size | At least 5 x 5 inside and 3 high |
| Shell | Every block facing the inside must be cleanroom panel, glass, a filter unit, a cable duct or an iron door |
| Filters | One filter unit in the ceiling for every four square blocks of floor, rounded up |
| Airlock | At least one iron door |
| Power | The works must be on a cable to a running power station; the filters draw power whenever the room is being held clean |
| Dress | Everyone inside wears a cleanroom suit (chest slot) |

Plant blocks other than panels, filters and cable ducts count as equipment standing in the room, not as wall.

### Cleanliness

The room has a cleanliness from 0 to 100%. Each five-second survey changes it:

| Condition at the survey | Change |
| --- | --- |
| Sealed, powered, door shut, everyone suited | +5 |
| Filters unpowered | -10 |
| Door open, or anyone inside without a suit | -15 |
| Any fault in the room itself (a hole, a dirty wall block, too few filters, too small, no door) | Falls to 0 at once |

From nothing, a sound room takes 100 seconds to reach full cleanliness.

### Yield

No wafer stage, dicing or packaging starts below 95%. Defects show at dicing and test: the number of good dice cut from each wafer is scaled by cleanliness at that moment, from none at 90% through half at 95% to all 160 at 100%. The wafer stages and packaging pass on what they are given.

## Building one that works

1. Lay a floor of cleanroom panel at least 5 x 5, walls three high, and a ceiling of filter units (a 5 x 5 room needs seven, and a full filter ceiling is simplest).
2. Fit an iron door. Glass windows are allowed.
3. Stand the electronics works inside, with the equipment its recipes name within five blocks. The mask aligner (2 x 2 x 2), the diffusion furnace (three long) and the wire bonder must stand inside the room with it, so leave them floor; the water purifier and vacuum pump may stand outside the wall.
4. Run cable duct under the floor to the switchboard.
5. Suit up before entering, shut the door, and wait for cleanliness to reach 100% before starting a lot.

## Common mistakes

- A wall or floor block of ordinary masonry. The status line names the first offending block.
- A power station sized for the works but not for the filters as well.
- Opening the door while dicing. One open door costs fifteen points, which stops all work until the room recovers.
- Sending in a visitor without a suit.
