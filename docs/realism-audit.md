# Realism audit: industry, transport and warfare

Final pass, 2026-11-15, against the code on `realism-survival`. Two earlier passes built the systems
and then gated the tech tree and the facility layouts. This pass removes the abstractions those left
behind and checks every process once more against the real one. The question for each was the same:
what did this take in the real world, in what quantities, with what plant, labour, energy and time,
and does the mod now ask for exactly that.

Where the answer is still no, the item is in the last section. The report was then re-checked
independently against the code and against published figures; what that turned up is either fixed
or added to that section.

## The unit system

Everything below rests on fixed real units. They are what make the numbers checkable.

| Thing | One item is |
| --- | --- |
| Metal, mineral, chemical | 1 kg |
| Coal, coke, charcoal | one 25 kg sack |
| Liquid (acid, oil, petrol, alcohol, methanol) | 1 litre |
| Wire | 1 metre (copper 7 g, insulated 10 g); a bond-wire item is one bond |
| Brick, clay lump | one brick, 3.5 to 3.75 kg |
| Log | 1 m3 of air-dried timber, 600 kg; a plank item is a quarter of that sawn |
| Sand, stone, gravel, limestone, firebrick block | 1 m3 at its real density |
| Fuel tick | 3.1 g of coal: a sack holds a forge fire 8,000 ticks, eight hours |
| Work | man-hours, 1,000 ticks to the hour of the game clock |
| Speed | 1 block per tick is 20 m/s; gravity is 0.0245 blocks per tick squared |
| Power | kilowatts; 1 kW at the switchboard burns 2.5 kg of coal per hour |

`Ledger.mass` holds the weights; cargo, haulage, train weight and what a person can carry all read
from it.

## What this pass found and fixed

1. **A cubic metre of ore gave one item.** An ore block now breaks down to what a metre of that
   ground holds: 1,600 kg of sorted haematite, 420 kg of malachite, 60 kg of black tin, 250 kg of
   galena, 2,100 kg of rock salt, 52 sacks of coal, 480 lumps of clay. The same fix exposed that
   Minecraft 26.3 renamed its loot fields, so every count and block-state rule in the generated
   loot tables had been silently ignored since the first pass (rail shoulders dropped rails they
   never contained; obsidian gave one flake instead of three). Corrected and tested.
2. **Smelting was one for one and free of reductant.** Bloomery, copper, tin and lead charges now
   carry their charcoal and return real yields. Bulk routes (calcining kilns, reverberatory
   smelting, puddling, lime, brick and firebrick clamps) exist because nobody hand-feeds forty
   tonnes of ore through a one-metre kiln.
3. **Recipes counted "units".** Every industrial bill is now in kilograms, metres and litres at the
   real weight of the thing made, and a test asserts no recipe turns out more metal than went in.
4. **Time was compressed.** Every job is rated in real man-hours. A nitre bed takes a full year.
5. **Whole material families were missing.** Petroleum, rubber, bauxite and the Bayer process,
   cryolite, Leblanc soda and caustic, tungsten, silver, borax and boron, glass by batch, tallow
   and oil lubricants are now mined, made and required where they really were.
6. **One lithography step stood for a process flow.** Chips now go through a four-mask MOS flow,
   stage by stage, with emulsion masks that wear out.
7. **Power was "load units".** It is now kilowatts, with real specific energies, coal burn per
   kilowatt-hour and cable loss.
8. **Vehicles carried item counts, started and stopped instantly, ran on nothing.** Cargo is by
   weight; teams eat; engines burn petrol, coal and water at real rates and need grease; a boiler
   takes two hours to raise steam; everything accelerates and brakes at real rates.
9. **Artillery flew at a tenth of its speed in a vacuum.** Shot now leaves at its real muzzle
   velocity under real gravity and quadratic air drag, served by real detachments with real charges.
10. **Muskets never fouled and flints never wore.** They do.
11. **A person could carry two tonnes.** Carried weight now slows the carrier.

## Process by process

Each row gives the real process, what the mod requires, and the verdict: **=** matches in
quantity, plant and sequence; **~** matches in kind with a stated simplification (all of which are
repeated in the last section).

### Mining, fuel and heat

| Process | Real | In the mod | |
| --- | --- | --- | --- |
| Ore in the ground | A metre of lode is mostly gangue | Per-block yields above, by mineral | = |
| Spoil | A heap of broken rock lies where it fell and does not rot | Ore, coal, clay, brick and lime never despawn or weather | = |
| Carrying | A porter manages 35 kg all day, 60 to 80 briefly | No penalty to 35 kg, falling to a tenth of pace at 120 kg | = |
| Charcoal | A clamp of cordwood chars for days at about 10% yield by weight | 4 m3 of wood, 48,000 ticks, 8 sacks (200 kg from 2.4 t) | = |
| Fuel values | Coal, coke and charcoal about 28 MJ/kg; air-dried wood about half | Sack 8,000 ticks; log 96,000; stick 80 | = |
| Wood as fuel | Raw wood fires kilns and boilers but cannot reach smelting or welding heat | Logs are refused by bloomery, forge and foundry hearth | = |
| Coke | An oven charge cokes to about 75% with 4% tar | 40 sacks of coal to 30 of coke and 40 kg of tar, 16 man-hours | = |
| Wood distillation | A retort gives a quarter of the wood as charcoal, plus pyroligneous liquor, 1 to 2% methanol | 4 logs to 22 sacks and 30 L methanol | = |
| Hearth fuel | A furnace burns tens of kilograms an hour | Foundry 25 kg/h, stills 12 kg/h, shop engine boiler 100 kg/h | = |

### Metals

| Process | Real | In the mod | |
| --- | --- | --- | --- |
| Crushing by hand | About 50 kg an hour | 48 kg per 1,000 ticks at the anvil | = |
| Bloomery iron | 4 kg of ore and as much charcoal per kg of bloom | 48 kg ore, 2 sacks charcoal, a sack of heat, 12 kg bloom | = |
| Working the bloom | A quarter is lost as slag and scale | 4 kg of bloom to 3 kg of bar | = |
| Copper from carbonate | Pure malachite is 57% copper | 32 kg ore and a sack of charcoal to 16 kg; 1,000 kg to 500 kg in a hearth | = |
| Tin, lead | Cassiterite 79% tin, galena 87% lead | Three quarters recovered | = |
| Bronze | About 10% tin | 9 copper and 1 tin to 10; 360 and 40 to 400 at the foundry | = |
| Charcoal blast furnace | 1.7 to 2 t of ore, 1.5 t charcoal and flux per tonne, days in blast | 1,800 kg ore, 60 sacks, 120 kg lime, 1,000 kg pig, 192 man-hours; blast from water wheel or engine | ~ |
| Coke blast furnace | Larger burden, about a tonne of coke per tonne | 3,600 kg ore, 80 sacks coke, 240 kg lime, 2,000 kg pig | ~ |
| Puddling | Pig to wrought iron at about 90%, two thirds of a tonne of coal per tonne, hearth fettled with oxide | 1,000 kg pig, 16 sacks coal, 50 kg ore to 900 kg, 60 man-hours | = |
| Crucible steel | Bar iron melted with charcoal in pots | 30 kg iron and a sack of charcoal to 30 kg, smith 14 | = |
| Bessemer | Five tonnes blown in twenty minutes, 10% loss, needs a blowing engine and a manganese addition | 5,000 kg pig, remelted on 24 sacks of coke, to 4,500 kg steel, engine required; no manganese | ~ |
| Plate | Hammered at first, rolled once there are mills | 20 kg to 19 at the forge; 500 to 480 in the machine shop | = |
| Rail | About 62 lb per yard | 31 kg per metre: 360 kg of steel rolls ten metres, a seventh lost to crop ends and scale | = |
| Wire | 1 mm copper runs 140 m to the kilogram; hand drawing is slow | 1 kg to 140 m in 14 man-hours by hand; 10 kg to 1,400 m in 2 by machine | = |
| Silver | Cupelled from argentiferous lead holding a few hundred grams to the tonne | 2,000 kg lead to 1 kg silver and 1,900 kg lead back | = |
| Lime, brick, firebrick | Burned in clamps with cordwood; a tonne of stone gives 560 kg of lime | Lime: 1 m3 limestone and 3 logs to 1,400 kg, burnt five days (three burning, two cooling). Brick: a clamp of 20,000 from 21,000 lumps and 20 logs, 500 man-hours for one tender, about three weeks. Firebrick: 480 lumps and sand fired a week on 20 sacks of coal | = |
| Glass | Sand, alkali, lime. Forest glass took as much ash as sand, and ash is half a percent of the wood burned | A cubic metre of sand with 1,200 kg of wood ash and 6 logs, or with 500 kg of soda ash, 150 kg of lime and 60 sacks of coal; a melt of about 20 hours for its crew of two; 45 sheets of soda glass, no more than the oxides | = |

### Chemistry

| Process | Real | In the mod | |
| --- | --- | --- | --- |
| Nitre bed | About a year to ripen; a few percent of the earth by weight in saltpetre | 64 kg matter, 16 ash, 16 straw, 112 days (the full year of four 28-day seasons); 64 kg earth leaches to 3 kg | = |
| Sulfur | Roasted from pyrite | 4 kg pyrite to 1 kg | = |
| Black powder | 75:15:10, milled wet away from fire | 125 kg saltpetre, one 25 kg sack of charcoal, 17 kg sulfur to 166 kg; a flame within four blocks destroys the mill | = |
| Sulfuric acid | Sulfur burned with nitre in lead chambers | 20 kg sulfur and 1 kg nitre to 60 L a day, through eight lead chambers of 400 kg each (about a cubic metre of chamber per kilogram of sulfur a day) | = |
| Nitric, hydrochloric, hydrofluoric acid | Nitre, salt or fluorspar with sulfuric acid; HF only in lead | As stated; HF needs the chambers and poisons | = |
| Leblanc soda | Salt and acid to salt cake, then chalk and coal; HCl as by-product | By the furnace charge: 400 kg salt, 340 L acid, 200 kg lime and 10 sacks of coal to 270 kg soda ash (three quarters of theory) and 267 L HCl, 30 man-hours; the lime is charged burnt rather than as chalk | ~ |
| Caustic soda | Soda ash causticised with lime | 300 kg soda and 180 kg lime to 210 kg | = |
| Bayer alumina | 2 to 2.5 t bauxite per tonne, caustic mostly recycled | 600 kg bauxite and 30 kg caustic to 270 kg | = |
| Cryolite | Synthesised from HF, alumina and soda | As stated | = |
| Aluminium | Hall-Heroult, 2 kg alumina and about 25 kWh per kg in early cells, carbon anodes, cryolite bath | 20 alumina, a sack of coke, 1 cryolite to 10 kg at 100 kW for 2.5 hours | = |
| Furnace silicon | Quartz and carbon in an arc furnace, 12 MWh per tonne | A cubic metre of sand and 20 sacks of coke to 450 kg at 400 kW | = |
| Polysilicon | Trichlorosilane fractionated and reduced in hydrogen, 100 to 200 kWh per kg | 12 kg silicon and 300 L HCl (three of HCl to one of silicon, much of the chlorine lost as tetrachloride) to 10 kg at 150 kW for 10 hours, with a column and a cell for the hydrogen | = |
| Phosphorus | Bone ash (a sixth phosphorus), sand and coke in an arc furnace, 12 to 15 kWh per kg | 100 kg bone ash to 16 kg at 100 kW for two hours | = |
| Tungsten | Soda leach of wolframite, acid precipitation, hydrogen reduction | 10 kg ore to 5 kg with soda, HCl and an electrolytic cell for the hydrogen | = |
| Petroleum | Crude from wells, fractionally distilled to about a fifth petrol | 100 kg of surface oil sand to 10 L crude; 100 L crude to 20 L petrol and 10 L lubricant in a column | ~ |
| Rubber | Latex tapped from tropical trees, vulcanised with sulfur | Jungle log to 3 kg raw; 20 kg with 1 kg sulfur | = |
| Phenolic resin, photoresist | Phenols are about 3% of coke-oven tar | 250 kg tar for 10 kg resin; 100 kg for 5 of resist | = |

### Machines and plant

| Thing | Real | In the mod | |
| --- | --- | --- | --- |
| First boiler and engine | Hammered plate, cast cylinder, tallow | 1,200 kg plate and 400 rivets; 1,500 kg pig, 150 hand-made parts, lubricant; no machine shop needed | = |
| Machine shop | Line shafting off a stationary engine | Four tonnes of iron to build; engine, boiler, flue, feed water and 40 m2 of floor to run | = |
| Works buildings | Thousands of bricks and their lime | Foundry 3,000 bricks, chemical works 2,000 and 400 kg of lead, electronics works 2,000 | = |
| Chimney, lead chamber | Brick stacks; chambers of sheet lead | 500 bricks and 50 kg lime per metre; 400 kg lead each | = |
| Dynamo, generator | A 35 kW machine weighs over a tonne and needs an engine of fifty horsepower to turn it | 1,000 kg iron, 300 kg plate, 8 km insulated wire; one stationary engine per generator | = |
| Power | Early steam plant; low-voltage direct current served about a mile with losses of ten to twenty percent | 35 kW a generating set, 2.5 kg coal per kWh, two percent loss per hundred metres, a mile of lead-sheathed main at 6 kg of copper a metre | = |
| Working floor | Processes need room under cover | Roofed square metres counted around each works | = |
| Hazards | Burns, acid, machinery | Chance per batch, lower with skill | = |

### Semiconductors

| Step | Real (1960s MOS) | In the mod | |
| --- | --- | --- | --- |
| Crystal | Czochralski boule from doped polysilicon | 20 kg polysilicon and phosphorus to ten 2 kg boules, 30 kW, puller | = |
| Wafers | Sawn, lapped, etched; 400 to 500 from a 2 kg two-inch boule | 400 per boule with HF and nitric acid | = |
| Masks | Silver-halide emulsion on glass through a reduction camera; contact printing wears them out | Glass, silver, nitric acid, salt, gelatin; one mask per lot per layer | = |
| Field oxide | Thermal oxidation in a tube furnace | Lot of 25, diffusion furnace, purified water | = |
| Source and drain | Photo, HF etch, boron diffusion | Resist, mask, HF, boron oxide, mask aligner, furnace | = |
| Gate oxide, contacts | Two more photo steps | Two more stages, each with its own mask | = |
| Metal | Aluminium evaporated under vacuum and patterned | Aluminium, mask, vacuum pump | = |
| Yield | Some 800 gross dice a millimetre and a half square on a two-inch wafer, one in five good | 160 per wafer at dicing in a perfect room, half that at 95% cleanliness, below which no wafer work starts | = |
| Packaging | 16-pin ceramic package, one bond wire per pin | 16 dice, 16 packages, 256 bonds, wire bonder | = |
| Cleanroom | Sealed, filtered, gowned | Sealed panel room 5 x 5 x 3 or more, a filter per 4 m2, iron door, suits, powered filters | = |
| Computer | A minicomputer of small-scale logic: thousands of packages, wire-wrapped | 2,800 chips, 120 boards, 8 km wire, 4,000 man-hours | = |
| Server | A mainframe: tens of thousands of packages | 20,000 chips, 900 boards, 60 km wire, 30,000 man-hours | = |

### Transport

| Thing | Real | In the mod | |
| --- | --- | --- | --- |
| Payload | Cart half a tonne, wagon two, lorry three, goods wagon ten | The same, by weight of what is loaded | = |
| Haulage | A horse starts about 1.2 t gross on a made road | Checked against tare plus load; says how many horses are needed | = |
| Pace | Draught at a walk, 5 to 10 km/h; a chariot gallops; an early lorry 25 km/h | 10, 9, 30 and 25 km/h tops, less with load and ground | = |
| Fodder | 10 kg a day for a working horse | A kilogram per animal ten times a day, drawn from the load by weight (hay, grain, roots), or grazing when halted on grass; weakness, then starvation | = |
| Petrol | About 30 L per 100 km in a 1910s lorry | A litre per 3 km (33 L per 100 km), alcohol per 2 km | = |
| Grease | Axles and engines seize without it | A litre per 50 km; damage without | = |
| Starting and stopping | Fractions of a metre per second squared | 0.5 m/s2 away, 1.5 to 3 m/s2 stopping; drivers brake in time | = |
| Track | Rail, sleepers, ballast, spikes and labour by the metre | 2 m of rail, 2 sleepers, 2 m3 ballast, 8 spikes, 2.5 man-hours, three blocks wide | = |
| Gradient | Adhesion railways climb a few percent | One block in thirty | = |
| Locomotive | A 24 t tank engine; two hours to working pressure; about 14 kg of coal (50 lb a mile) and 100 L of water a kilometre | The same; 43 km/h; 150 m to stop | = |
| Curves | Hundreds of metres of radius | Right angles, taken at 11 km/h or derailed | ~ |
| Building one | Months of a works' labour | 14 t steel, 5 t plate, 3 t iron, 12,000 man-hours: 23.9 t of parts for a 23.9 t engine | = |

### Warfare

| Thing | Real | In the mod | |
| --- | --- | --- | --- |
| Musket cartridge | 31 g ball, six drams (10.6 g) of powder with priming | 96 rounds from 96 balls and a kilogram of powder | = |
| Musket fire | Three rounds a minute drilled; one misfire in six to ten | Eighteen seconds drilled, thirty raw; 10% misfire, 50% in rain | = |
| Fouling and flints | Barrels foul within tens of rounds; a flint lasts about forty | 4% slower and 1% more misfires per round, unloadable at forty; flint spent at forty | = |
| Ball in flight | 450 m/s, well under a second to any target in view | Hitscan to 120 m; drop is inside the dispersion | = |
| Six-pounder | 400 kg bronze barrel, 0.57 kg charge, 440 m/s, two rounds a minute, eight men, four to six horses | 400 kg barrel, half-kilogram bag, 440 m/s, two rounds a minute, eight men, four to six horses | = |
| Bombard | Tonnes of wrought iron on a timber bed, stone shot, a few shots a day | 1,500 kg barrel, 5 t with its bed, 40 kg stone over 10 kg, 220 m/s, eight men, about 2 km/h behind horses and slower behind oxen, may burst | = |
| Trebuchet | Counterweight engine built on site, 100 to 250 m | 50 m/s release, 45 to 78 degrees, twelve men, a stone an hour | = |
| Field gun | An 1870s rifled breech-loader: 8 kg shell, about 2 kg of black powder, 455 m/s, about 7 km, relaid after each round | The same; 6.2 km at full elevation; a round in thirty seconds | = |
| Trajectory | Gravity and drag | 9.8 m/s2 and quadratic drag from each shot's mass and area; a shot is lost where the loaded world ends | ~ |
| Walls | Timber splinters, masonry is battered down, earth absorbs | Cumulative damage by material | = |
| Men | Fed, led and unbroken, or gone | Rations, water, morale, rout and desertion | = |

### Weather on fire, illness, cloth and predators

| Process | Real | In the mod | |
| --- | --- | --- | --- |
| Rain on fire | Rain puts out open flame and stops it spreading; a roof keeps a fire alight; a small cooking fire is drowned by a downpour, not a drizzle | Regional rain puts out fire that it reaches and stops spread; nothing happens under a roof; a campfire open to the sky goes out in rain heavier than half the scale | = |
| Catching a cold | Two or three a year for an adult, from nobody in particular; more in the malnourished | 2% a day (about twice a 112-day year), doubled when starved or parched | = |
| Serious infection | Sporadic and uncommon apart from bad water, bad food and wounds, which are already modelled | 0.2% a day by chance, beside the water, food and wound routes | ~ |
| Spread | Droplets carry a metre or two; shared indoor air carries across a room; a carrier sheds from about a day before symptoms | Two blocks in the open, six under one roof in line of sight, from the last quarter of the incubation, 6% an hour of exposure | = |
| Wear of cloth | By abrasion, strain and wet, not by age; shoes on the road | Wear by activity (a quarter asleep to three times climbing), half as fast again wet, shoes almost only when moving | = |
| Life of a garment | A year or more of working wear | 28 days of walking wear | ~ |
| Damage to cloth | Cuts, bites and burns ruin the cloth over the wound | Half a day of life per point of damage to the outer garment on the struck limb; fire scorches all of it | = |
| Worn cloth | Thin cloth is cold cloth | Insulation falls to half as the garment wears out | = |
| Mending | Patched and darned for years with thread, never to new | A length of yarn or cordage gives back a fifth of the life, to four fifths at best | = |
| Taking and giving clothes | Nobody awake is stripped; the helpless are dressed by others | Consent by crouching for players; companions keep the better garment; the unconscious can be dressed and undressed | = |
| Wolf | 30-50 kg; packs; bolts up to 9 kg then goes days; takes stock; attacks on people rare, on the lone, weak or by starving packs | Fed for 3 days by a kill; small stock alone, cattle and horses as a pack of three; people only by a pack, alone, when starving or hurt | = |
| Brown bear | 100-400 kg, 0.9-1.5 m at the shoulder; avoids people, kills stock, dens in winter, attacks when surprised at close range | 40 health against a person's 20; fed 2 days; stock when hungry; people when starving or startled within 5 m; no hunting while it freezes | = |
| Lion | Male about 190 kg, 1.2 m at the shoulder; gorges up to 30 kg and rests days; hunts mostly by night; takes cattle and lone people | Fed 4 days; hunts by night unless starving; all stock; people when hungry | = |
| Polar bear | Up to 450 kg; the one bear that hunts people | 44 health, bite 10; people whenever hungry | = |
| Speed | Wolf 16 m/s, bear 13-15, lion 20 in a burst; a person sprints 6-8 | 7 to 9 m/s in pursuit against a sprint of 5.6: always faster than a person, slower than life | ~ |
| What keeps them off | Fire, company, walls, wounding them | Open flame within six blocks or a torch in hand, two to four people together, fences and walls, and a rout below a quarter to half health | = |
| The kill | Eaten on the spot by the pack; carrion and bait draw the hungry | The pack is fed by the kill and the meat is gone; hungry animals come to raw meat on the ground and eat a full meal of it | = |
| Bites | Ragged, bleeding, and far more often infected than a clean cut | Bleed as a blade cut, tear the garment, three times the wound-infection chance | = |

## What is deliberately brutal

- A locomotive is some fifty tonnes of ore through the furnaces, twelve thousand man-hours in the
  yard, and a line that costs 62 kg of steel and two and a half man-hours every metre.
- A server is twenty thousand chips from 125 good wafers through five cleanroom stages,
  on power that burns two and a half kilograms of coal for every kilowatt-hour.
- A nitre bed is a year. A bombard is weeks at the forge for a few shots a day.
- Industrial work injures; a flame near a powder mill kills; a cleanroom breach scraps the lot.
- A team with no fodder stops. An engine with no water, coal, grease or steam stops. A train
  that is not braked in time leaves the rails.
- Nobody carries a tonne of ore home. It goes in a cart, and the cart needs a horse, and the
  horse eats.
- Nobody outruns a bear. A flock with no fence, fire or herdsmen is a meal, and so is someone
  bleeding and alone when the wolves are starving.
- The only coat wears out on the wearer's back, faster in the rain, and is colder every week.

## Models

Vehicles are true scale against the 1.44-block gauge: the tank engine is 6.4 blocks long and 3.6
tall with six coupled 1.3-block drivers, side tanks, cab, dome, chimney and buffers; wagons and
carriages ride on plate wheels with flanges inside the rails. Wheels are round, spoked and separate
from the body so they turn with distance travelled, and the coupling rods ride their crank pins.
Scale and the build-on-the-track approach follow the conventions of Immersive Railroading; the
cleanroom follows the idea of GregTech's sealed, filtered multiblock, with physical rules of its
own. No assets or code from either were used.

The brown bear and the lion are original models at true scale: the bear 2.1 m long and 1.1 m at its
shoulder hump with a pale muzzle, the lion 1.9 m with a 0.9 m tufted tail and a dark mane. Both
walk, idle and strike with their own animations.

## What is still not one to one

This is the whole list. Each is a property of Minecraft itself or a bound this pass chose not to
cross, and none is hidden behind a number that pretends otherwise.

1. **Two clocks.** Minecraft's day is twenty minutes. Anything a person does in seconds (walking,
   loading a musket, serving a cannon, a shot in flight, a vehicle's speed) runs in real seconds.
   Anything measured in hours or days (all production, steam raising, bombard and trebuchet
   loading, fodder, nitre) runs on the game calendar at 1,000 ticks to the hour. Both are real
   rates; they are 72 times apart, and that ratio is Minecraft's, not the mod's.
2. **Blocks.** The world is cubic metres. Breaking a block is one unit of field labour whatever a
   metre of that rock would really cost to win; a works, a boiler or a mask aligner is a one-metre
   block standing for a machine that needs the floor the site rules count; railway curves are
   right angles; models are cuboids.
3. **Blocks in the hand.** Building blocks carried in an inventory weigh nothing on the carrier
   (they do weigh on a vehicle). Carrying and placing whole blocks is how Minecraft is built.
   Vanilla crafting that is still allowed keeps its own ratios (a log to four planks, glass to
   panes).
4. **Smallest amounts.** Nothing is smaller than one item. A kilogram of dopant, a kilogram of
   silver for a batch of masks, a kilogram of tungsten for twenty valves, a whole sack of anode
   carbon, or a kilogram of aluminium for bond wire is charged where the real process uses grams.
5. **Minor elements and materials.** Manganese for Bessemer steel, zinc, nickel, chromium, the
   cathode and getter metals inside valves, and fused quartz for crucibles and furnace tubes are
   not modelled. Rivets and spikes are one item whether struck from copper or iron.
6. **Flux as burnt lime.** Blast furnaces and the Leblanc process charge quicklime where the real
   ones charged raw limestone or chalk, because limestone exists only as a cubic-metre block.
7. **No smokeless powder.** There is no nitrocellulose, brass case or fuze, so the field gun is a
   black-powder breech-loader of the 1870s and not a quick-firer.
8. **Oil.** Crude comes from surface oil sand; there are no wells, and straight-run petrol from
   bitumen is more than a real still would give.
9. **One integrated circuit.** There is one logic package, as early machines really were built
    from one or two gate types; core memory, discrete transistors and valve computers are not
    separate machines.
10. **Animals in harness** are fed but not watered or rested, and a mounted soldier's horse is not
    fed at all.
11. **Vehicle hitboxes** are one square box per vehicle, shorter than the longest models.
12. **Ballistics** have no wind, barrel wear or air density, drag is a single coefficient per shot,
    and a shot that leaves the loaded world is lost, so the computed ranges of kilometres are
    never seen in play.
13. **Two illnesses stand for all of them.** One mild respiratory and one serious systemic
    infection, and the one antibiotic treats both, which no real drug does for a cold.
14. **Cloth lasts a season, not a year.** The rules of wear are real; the scale follows the
    compressed calendar.
15. **Predators** run at about half their real speed (still faster than any person), do not breed,
    keep no territories, do not climb or swim after prey, borrow the voices of other animals, and
    there is one lion and one brown bear model with no cubs or lionesses.

16. **The plough's furrow.** The plough moves at a real ploughing walk (two clocks, above), so a
   horse turns about one block of furrow a second of real time against a hoe's hundred work ticks.
   A real one-horse plough turns perhaps a quarter of a hectare a day; one block a pass stands for
   the several furrows a ploughman lays side by side in a land. Ground freezes in winter and wet clay
   sticks to the mouldboard; neither stops the plough here.
17. **Plantation timing.** Coffee and tea bear from their second year, as apples do. Real arabica
   and tea need three or four years from seed; the one-year establishment is the same compression
   the fruit trees already use. In worlds without the regional climate model, a coffee shrub dies
   only where the coarse biome-and-season temperature falls below freezing.
18. **Smoke** is one dose for every works and every pollutant: coal smoke, sulphur dioxide, metal
   fume and acid gas all wear the same single figure of lung function, and a closed house keeps
   none of it out. The square-law fall-off and a chimney that halves the ground dose at four blocks
   high stand for real plume dispersion, which depends on stack height, wind speed and weather far
   more subtly. The lungs' half-day clearance and half a point a day of mending are chosen so that
   years of harm happen in a game season or two.
19. **Powder stores** go up by chance per five-second look near a source of ignition (half at open
   fire, a twentieth at a torch a block away), not by the real chain of a spark meeting dust. The
   blast is Minecraft's own explosion scaled by the cube root of the charge; there is no fragment
   hazard, no blast wave reaching beyond the explosion's own radius, and no barricade or traverse
   that would make a magazine safer at a shorter distance, as the real quantity-distance tables allow.
20. **A works' yard** is any storage building whose walls come within 24 blocks; the yard hands who
   carry each charge in and the goods out are not counted, take no time and cost no food. Two charges
   at the hearth is a single rule for every works, where a real foundry's bins or a mill's floor
   varied with the plant.
21. **Gangs** name their posts and lift by rule (a hundredweight a man, 100 kg a hand on a tackle
   fall, fixed crews for sheerlegs, jacks, hoist and crane), but engines, blowing engines and hot-blast
   stoves have no crew of their own, the yard's carriers are not counted, each hand works at its own
   pace rather than the leader's, long pieces are gripped like compact ones, and there is no long turn
   at the weekly shift change. A tackle needs only a roof over the works, not a beam above the piece.
   The skip hoist and the pig-casting machine are left out: at these furnace sizes they move a post
   rather than saving one. The bottle machine runs from a pot furnace, where the Owens machine needed
   a continuous tank, and an iron gun casts into the 400 kg bronze barrel item where it should weigh
   about 650 kg.
22. **Gathering is a pick-up.** A stone, a stick or a handful of fibre is in the pack at once, where
   stooping for it takes a second or two; tilling, sowing, harvesting, mining and all made work are
   still timed. Leaves give sticks and grass, fern, vine and peeled logs give cordage fibre without
   regard to species (lime and elm bast are good, oak bast poor), and a stripped crown does not regrow.
23. **Water and wind power.** A reservoir's flow is a river's three cubic metres a second if any of it
   lies in a river, plus 0.005 for each square metre of its surface, standing for the ground that drains
   to it; there is no rainfall record, drawdown or spillway, and a reservoir is followed only 48 blocks
   from the turbine. The dam is judged within 16 blocks of the turbine, by the same gravity-wall rule as
   any water barrier, with no seepage or foundation. Wind is a breeze, half a gale or a gale by the
   weather, freshening and dropping every few hours, with no terrain shelter beyond four blocks of the
   disc. Machines take their real room as a plain block of cells: an engine is twelve cubic metres of
   engine, not a bed, cylinder and flywheel, and only the rotor shows its shape. A furnace stack is
   measured by its firebrick lining alone (a hollow one to five blocks across counts), and a lead chamber by the
   space it seals, without flues, steam or nitre pots.

## Verification

After Spruce, 2026-11-21: an independent check of the works recipes against real practice found fourteen errors, all corrected
(rows above): a silicon die weighing seventy times a real one, a Bessemer blow and glass melts with no fuel to melt them, lead
chambers passing thirty times their real throughput, coke and clamps fired in hours, heavy chemicals made a few kilograms at a
time at Leblanc yields above any works', fermentation above the chemistry, a retort giving a clamp's charcoal, and the musket,
soda glass, rail and iron gun gaining or losing metal. Heavy jobs then gained named posts, lifting crews, machines that take over posts, twelve-hour shifts and fires that cannot
stop; an independent check of every post, lift and machine against historical practice found fifteen errors, and those that
fit the model were corrected (a charcoal furnace led by its founder and cast in sand without machines, rope tackle at 100 kg a
hand, hot loads only on chain gear, jacks for wheeling an engine, a riveter that needs a crane, chilling times by furnace, and
banking). Gathering then became a pick-up and the standing country a source of sticks and fibre; structures stopped being
blocks (a furnace stack, a lead chamber and a dam are built and judged; the tech tree's dam lost its fixed plan) and machines
took the room they fill; and water turbines and wind rotors were added as prime movers. 274 GameTests passed.

A closing review of that work (2026-11-22) found and fixed the ways it could be cheated or could misfire: bast was
given on every click of an axe whether or not the log was peeled; one generating set fed every switchboard near it;
turbines shared a reservoir's flow only when they stood close together; a lined pond or a faced bank passed for a
dam, as did a wall of glass; a tailrace could be a sealed pocket; a river counted for a standpipe sunk in its bed; a
furnace shaft had to be exactly one block across; a machine could be set down round a living body; a rotor's swept
air could be washed away by water; a works machine counted as powered on a cable to a dead switchboard; banking a
furnace was undone the next second by the gang that banked it; a furnace's old clock chilled its next charge, and so
did a chunk unloading; a shift began again at midnight; blowing in was six hours on the clock, not of work; and
gathering five times a second taught five times as fast. Still open: lifting gear serves through walls and serves
every works in reach at once; a machine draws no load of its own while it fills a post; earth, sand and gravel are
terrain to the physics, so an embankment dam cannot be built; the dam's sluice gate is judged every ten seconds and a
turbine every five, so a breach takes that long to tell. 277 GameTests pass.

Version Spruce (1.0.0), frozen 2026-11-21: five independent reviews, one per group of mechanics, found 36
faults and every one was fixed. Among them were wild cocoa reset to a seedling and killed by winter world-wide,
a sickle in a grain field giving both grain and the crop, spoiled grain turning into endless food, cargo lost
when a wreck spilled only sixteen stacks or a hold stowed a filled bundle, a collapse destroying blocks without
drops, a musket left silent with a loaded gun, shells in flight revived on load without their power, and a
station chooser that sent workers to a busy kiln with a free one beside it. After the fixes, 257 GameTests
pass, along with the 17-step lifecycle suite, the 13-step live interface suite and 40 bot unit tests. A
20-minute commander evaluation on the pinned forest-lake world ended with everyone alive and no host stalls.

An independent re-check of this report against the code and published figures found, and this
pass then fixed: a standing fire that doubled a running engine's coal; cleanroom yield compounding
over seven steps; gunpowder charged with sacks of charcoal as if they were kilograms; generators
with no engine to turn them and a tenth of their real weight; assembled vehicles heavier than their
parts; carrots and seeds weighed as cubic metres; phosphorus at twelve times its real energy; and
figures for silver, glass, puddling, wafers, alcohol, tar chemicals, cartridges and gun charges that
were off the record. The field gun was re-based on a gun its propellant could really drive.
Writing the player wiki from the code turned up three more, also fixed: a jar could no longer be
made because it wanted a clay block that nothing yields any more (it now takes eight lumps); ore
and coal left on the ground weathered into plant fibre after four days; and prospecting did not
recognise the accessory ores. Charcoal and ash can now be made from any timber, not one species.
Measuring how many protocol bots a server carries turned up three costs, also fixed: the crop
calendar's check, asked for every random tick the world takes, built a text id and looked it up
each time; forbidden monsters were still in every biome's spawn list, so the spawner built one,
saw it discarded and tried again every tick; and nothing dropped ever left the world, because
organic litter weathered to plant fibre and fibre weathered to fresh fibre. Fibre and spoiled food
left in the open now rot away after the same spell again; rock, metal scrap and shards stay.

Playing the whole of a life through with protocol bots, as ordinary survival players, turned up
more, also fixed. A nested fertilized egg was tossed like any dropped item and, having no weight,
drifted ten blocks into the air and never incubated, so no chick could ever hatch in play. The
resource survey judged sight by a ray to the heart of each block, which on level ground lies behind
its neighbours' edges, so it saw only the few blocks underfoot; it also looked at every block in
range before keeping sixty-four. A dead worker's place at a works stayed taken for good once the body
was gone. A dying animal could still mate, lay and give birth, and was counted for room. Bodies were
put through the night's catch-up and counted as unsuited in a cleanroom. A dead draught animal or
crewman stayed on a vehicle's books when it could not be found. A dead commander's soldiers served on
under his name. And the dead came back: a player who died respawned with all he had learned. Death is
now permanent. The one who returns is a spectator, shut out of clicks, commands and chat, and only an
operator's `/survival revive` puts them back, as a new person.

A last review of every subsystem before release, read file by file and then played, found more. The
worst was a crash: a draught animal that starved in harness died in the middle of its team being
fed, and the death took it out of the list being read. Next were the vanilla recipes the mod strikes
out: NeoForge ships its own versions of the game's tool, armour, bucket and shears recipes, its data
was loaded above the mod's, and so fifty-nine of them had never been struck out at all. Every actor's
whole body was sent to every player within 128 blocks every second, ten thousand packets a second
for a hundred people in one settlement, each telling its reader a neighbour's illness and skill. What
was made at a station was stamped with the moment of making, so cloth never stacked and no garment
could be begun; sticks and fibre that had lain seconds on the ground did not stack either. A dead
worker's station job could not be taken up, and his ghost could go on working it. A works paid hunger
and skill for seconds in which a cold hearth let nothing be done, cleaned its room each time someone
asked how it was, and lost what it held beyond fifty-four stacks when knocked down. A soldier with an
unreachable goal searched for a path every tick; one struck by his own commander turned on him; the
last cartridge was spent and never fired; another's gun could be laid from anywhere; rations counted
a beetroot as a meal. A musket ball was traced through unloaded country, loading it. Jobs went on in
the worker's sleep, and ore could be mined through three blocks of rock by anyone who knew where it
was. A train sent to a place beside the line shuttled past it for ever, and `halt` did not stop one.
The game's furnace still worked through a hopper. Loose fertilized eggs never rotted, and no dropped
item ever joined another. Predators with an odd entity number never broke off at a fire, and none
gave up quarry it could not reach. All are fixed.

Seven things that review left open are closed. A cubic metre of seam fell as twenty-five and more
stacks, each its own entity and none ever going away, so that a few hundred blocks mined were ten
thousand entities to tick for good: what does not weather now lies in one heap, a single entity
showing a stack over a count of the rest. Food in a cart or a works was outside time; it now has an
age to the kind and spoils where it lies. Crop, soil and mining records lived in one world-wide
store that grew with every chunk walked through and was written out whole at each autosave; they,
and what a wall has taken from a siege, are kept in the chunk they belong to, which also means a
siege is no longer undone by the server stopping. A train backing up took any curve at any speed and
stopped dead at the railhead; it now derails as it would going forward. Rabbits, goats, horses and
the rest bred the game's way, a foal on the spot for two golden carrots: goats, rabbits, horses,
donkeys, llamas and camels are now stock with gestation and maturity of their own, and nothing else
breeds. An unconscious player could walk, talk and work; they now lie where they fell.

186 GameTests pass. (That count is of the day it was written; see below.)

Buildings are built and machines are placed (2026-11-22). Until now the tech tree handed out its infrastructure as
things to hold: a fortified wall, an aqueduct, a paved road, a bridge, a sewer, a tunnel and a railway were each made by
hand from one of each ingredient, and a cleanroom, a hospital and a laboratory were a controller in a box of a fixed
size. None of that survives. Nineteen works of infrastructure have no item and no recipe: each is raised in the world to
its builder's own design, a cornerstone is given the use, and a survey measures what stands (a wall by its thickness all
along, a bridge by the deck that really crosses a gap, an aqueduct by the channel water really runs in and how much of
it is carried clear of the ground). No minimum size is asked of any of them: a work has only to be the thing it claims
to be and to obey the physics every structure obeys (it stands, it holds its water, its water runs), so what limits a
span is whether it stands and nothing else. Eleven buildings that house work are any room that is closed in, floored, has a
door and is big enough; what is set down is their fittings. A water wheel and a windmill's sails are machines set down
as a hub and enlarged in timber, and a water turbine and a wind rotor are enlarged with more of their own works; what
each gives is what its water or wind gives it, so a great wheel on a brook is no better than a small one. Mechanical
power is now counted in kilowatts: a four-kilowatt atmospheric engine no longer turns a rolling mill. Still open:
furnaces, kilns, stills and process plant (chemical plant, refinery, air separation) are still controllers in boxes of
fixed sizes, built block by block but to a template; the survey of a work reads one box of at most 64 blocks a side; a lift, a locomotive on the railway and the pumps of a
waterworks are not asked for; a suspension bridge is judged without its cables; wheels, sails and their arms are drawn
as plain cubes; and a hub set down before the stream reaches it raises an arm where the water would be. 286 GameTests pass. (Of that day; see below.)

Furnaces, plant and the work board (2026-11-22). The tech tree's furnaces and process plant were the last things still
built to a template. A furnace is now any hollow its builder lines, measured course by course from the hearth to an
open mouth or a closed crown; process plant is any arrangement of vessels and columns joined to its control, judged by
its bulk and its height. And production is no longer a matter of walking from station to station: every workstation,
works and station is entered on one board, a job is posted to a station, and the board gives it to the nearest free
person of that society who can do the work, begins it when they stand there, and counts what the station turns out.
The board waives none of the station's own rules. Still open: the survival kiln, bloomery and forge are single placed
workstations, not built; machine tools and instruments are still frames of a fixed size; the board sends a hand but
does not fetch the materials, so a job at a workstation waits until its hand holds the charge; an enlisted villager
walks to the station by its own pathfinding and may not arrive; nothing rests a hand between jobs beyond the works'
own shift rule; and the actors' use of the board is untested on a live server. 290 GameTests pass. Six added with that work check that a metre of haematite is one heap of 1,600,
that taking its stack uncovers the next and a loose stack joins it; that bread comes off a cart
half a day older after half a day and is spoiled food after its day; that an older world's crop
record is found and kept from then on in its chunk; that a train backed gently to the last rail
stops and one backed off it at speed derails; that two fed horses start a fourteen-day pregnancy
and a wolf does not court; and that a player out cold is put back where they lay, has no use of legs
or hands, and gets up when they come round. Played on a live server with bots: one seam block made
one entity, all 1,600 were taken up in thirteen seconds and none was left; a bot out cold holding
forward and jump moved nothing, was refused its commands and was not heard; and a crop's record was
found in its chunk on disk and read back, growth carried on, after the chunk was unloaded.

180 GameTests passed before that. Sixteen added with that review check that a starved horse dies out of its team
with the feeding run to its end; that spoiled food is not cargo; that a full works is not pulled
down; that rations go by nutrition; that a man away when his commander fell is released when next
seen; that a commander's blow marks no enemy and a stranger's does; that buried stone is not mined
until a face is opened; that a job is held to its tool only where the tool does the work; that the
game's wooden pickaxe, iron pickaxe, bucket, shears, chestplate and stone sword are not on offer;
that nobody works asleep; that plain goods stack and food still carries its age; that a loose
fertilized egg rots and loose ore can still merge; that a dead potter's firing is taken up where it
stood; that a beginner is told the fire he really needs; that a furnace stays cold; and that a wound
bleeds on through sleep and a painkiller needs pain. The bots package gained twelve tests of its own,
for replies, pacing, disconnection and the operator console.

164 GameTests passed before that review. Seven added with the lifecycle work check that a dead worker frees its place at a works; a
dead commander's men are released and another's are not; a dead horse leaves the harness and another
can take it; two hens paired give one fertilized egg, which hatches on warm hay at four days, not a
tick sooner and never in the cold; a nested egg is still on its hay three seconds later; a sow farrows
two to four piglets and a ewe one lamb on their day, and a dying ewe does not lamb; and a survey of
open sand lists the sixty-four nearest blocks in sight, nearest first, and says it was cut short. The
respawn test now checks the opposite of what it did: nothing learned is carried on, the returning
player is marked dead, a creative player is not, and revival gives a new person. `bots/test/lifecycle.js`
plays the same life against a running server, including what a GameTest cannot reach: the switch to
spectator, and the refusal of a dead player's commands and chat.

Three added with the server-load fixes check that no biome offers the spawner a
forbidden creature while plains still offer sheep; that the crop calendar answers per block exactly
as its rules do and leaves vanilla random ticking alone; and that a sapling left out rots to fibre
and then away, a fish spoils and then rots away, and coal stays. Twelve added for weather, illness,
cloth, predators and protocol bots check: regional rain
putting out open fire and a campfire while a roofed one burns on and dry weather touches neither;
illness beginning by chance, staying hidden and harmless early in the incubation, then crossing two
metres of open air but not four, and a whole roofed room; cloth wearing by activity and wet,
losing warmth, falling apart, being patched to four fifths and no further, taken off, exchanged
only for a sounder garment and scorched by fire; bears and lions in the right biomes' spawn lists
and nowhere else; a fed bear ignoring a flock and a hungry one taking it unless a fire burns by the
fold; a lion hunting by night unless starving; a starving bear going for someone alone but not for
a torch-bearer or three people together, and a fed one attacking when walked up on; wolves needing
a pack of three for a person or a cow and preferring someone bleeding; a bite bleeding and tearing
cloth; a kill feeding the animal and leaving no meat; a badly hurt bear breaking off; a hungry bear
eating thirty cuts of bait and leaving the rest; a bear with its own will running down and
killing a sheep; and the id table written for protocol bots carrying the block states, item ids and
entity sizes the server really uses. Those that changed or were added in the earlier pass check: per-block ore yields
through real mining; charcoal as reductant; no recipe creating mass and nothing assembled weighing
more than its parts; every recipe naming only
registered items; the year-long nitre bed and its yield; kilowatt capacity, coal burn and
cable loss at a real power station; roofed floor area; cargo by weight and its refusal of a 600 kg
log; carried weight and pace; a horse leaning into the collar, a load one horse cannot start, a
team going hungry and then eating from the load; steam raising, train weight and slow starts;
musket fouling, cleaning and flint life; drag-limited ranges for trebuchet and cannon and a firing
solution that lands on its mark. The era-gate tests now also prove a computer cannot be built
without bauxite, wolframite, borax, tungsten, silver, rubber, caustic soda or lubricant.

On a live dedicated server: all forty later material icons and twenty-five plant and ore blocks
render; an eight-man detachment loads a cannon from its store and the shot crosses to a cobblestone
wall inside one tick and breaches it; a locomotive with steam up draws a goods wagon away at its
real acceleration while a two-horse wagon starts alongside; a fab on two engine-driven
generating sets (70 kW, 17 kW drawn) reaches 100% cleanliness, packages sixteen chips and falls to 0%
when its wall is breached; a conscript loads through the full
drill and fires. Images are in `docs/validation/2026-11-15-war-industry/`.

Also on a live dedicated server: the brown bear and the lion render textured and to scale beside a
villager from three angles and play their strike; a starving bear in a fenced pen sees a sheep
eight blocks off, covers the ground in about a second, kills it, leaves no mutton and has its hunger
reset; and the health screen lists each garment with its condition and shows a jacket and trousers
gone after undressing. Images are in `docs/validation/2026-11-15-wildlife/`.

Sources consulted for the reference mods: [Immersive Railroading overview](https://www.9minecraft.net/immersive-railroading-mod/wiki/),
[GregTech CEu Modern changelog](https://modrinth.com/mod/gregtechceu-modern/changelog?page=1).
