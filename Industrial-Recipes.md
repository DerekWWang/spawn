---
title: Industrial Recipes
---
{% include nav.html %}

# Industrial Recipes

Every industrial recipe, generated from the code. Quantities are per batch: kilograms of metal, mineral and chemical, 25 kg sacks of
coal, coke and charcoal, litres of liquid, metres of wire, single bricks, and cubic-metre blocks. Time is man-hours (1,000 ticks of
the game clock each), shared between the hands on the job up to the most shown, or days for a firing that runs by itself once charged.
The gang lists the posts that must be filled at the same moment (the first leads and needs the skill; a machine named in brackets
takes that post over), the heaviest piece the job lifts, and whether its fire can stop. See Gangs on
[Industrial Manufacturing](Industrial-Manufacturing) for the lifting gear and the rules. "Also needs" lists what the site must have
beyond the standing requirements of that kind of works. The recipe id is what `/survival works set <recipe>` takes. A works holds two
batches of each input and draws the rest from stores within 24 blocks.

## Workshop

| Recipe id | Makes | From | By-product | Man-hours | Crew | Gang | Skill | Also needs |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `wooden_wheel` | 1 wooden wheel | 1 any planks, 10 iron ingot, 8 metal rivet |  | 16 | up to 2 |  | Construction 4 |  |
| `vehicle_frame` | 1 vehicle frame | 2 any planks, 1 any logs, 10 iron ingot, 40 metal rivet |  | 24 | up to 4 | lifts the vehicle frame (300 kg) | Construction 6 |  |
| `harness` | 1 harness | 6 leather, 4 cordage, 8 metal rivet |  | 12 | up to 2 |  | Weaving 4 |  |
| `plough` | 1 plough (vehicle) | 2 any planks, 1 any logs, 8 iron ingot, 12 metal rivet, 1 harness |  | 16 | up to 2 |  | Construction 3 |  |
| `saddle` | 1 saddle | 5 leather, 2 cordage, 4 metal rivet, 1 any planks |  | 30 | up to 2 |  | Weaving 6 |  |
| `sleeper` | 7 sleeper | 1 any logs |  | 3.5 | up to 4 | lifts the sleeper (85 kg) | Construction 2 |  |
| `gun_carriage` | 1 gun carriage | 2 any planks, 40 iron ingot, 2 wooden wheel |  | 80 | up to 2 |  | Construction 8 |  |
| `musket_stock` | 8 musket stock | 1 any planks |  | 64 | up to 2 |  | Construction 4 |  |
| `musket` | 8 musket | 8 musket barrel, 8 musket lock, 8 musket stock, 4 steel ingot, 4 bronze ingot, 16 metal rivet |  | 48 | up to 2 |  | Smithing 12 |  |
| `paper_cartridge` | 96 paper cartridge | 96 musket ball, 1 gunpowder, 24 paper |  | 4.8 | up to 2 |  | Engineering 0 |  |
| `powder_charge` | 16 powder charge | 8 gunpowder, 1 fiber cloth |  | 0.5 | up to 2 |  | Engineering 0 |  |
| `powder_mill` | 1 powder mill | 2 stone, 8 any planks, 40 bronze ingot, 8 cordage |  | 200 | up to 2 |  | Construction 8 |  |
| `chimney` | 1 chimney | 500 brick, 50 quicklime, 1 sand |  | 8 | up to 2 |  | Construction 4 |  |
| `lead_chamber` | 1 lead chamber sheet | 40 lead ingot, 1 any planks |  | 3 | up to 2 |  | Construction 6 |  |
| `sheerlegs` | 1 sheerlegs | 2 any logs, 20 cordage, 30 iron ingot, 10 metal rivet |  | 24 | up to 2 |  | Construction 4 |  |
| `screw_jacks` | 1 screw jacks | 160 iron ingot, 1 any planks |  | 40 | up to 2 |  | Smithing 8 |  |
| `power_cable` | 1 power cable | 6 copper ingot, 2 insulated wire, 8 lead ingot, 1 coal tar |  | 1 | up to 2 |  | Engineering 4 |  |
| `cleanroom_suit` | 1 cleanroom suit | 6 clean cloth, 1 cordage |  | 6 | up to 2 |  | Weaving 8 |  |
| `draw_copper_wire` | 140 copper wire | 1 copper ingot |  | 14 | up to 2 |  | Smithing 6 |  |

## Assembly yard

| Recipe id | Makes | From | By-product | Man-hours | Crew | Gang | Skill | Also needs |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `lime_clamp` | 1,400 quicklime | 1 limestone, 3 any logs |  | 5 days unattended |  |  | none |  |
| `brick_clamp` | 20,000 brick | 21,000 clay ball, 20 any logs |  | 500 | up to 1 |  | Construction 2 |  |
| `firebrick` | 1 firebrick | 480 clay ball, 1 sand, 20 coal |  | 7 days unattended |  |  | none |  |
| `boiler` | 1 boiler | 1,200 iron plate, 400 metal rivet |  | 800 | up to 8 | riveter, second riveter (or hydraulic riveter), holder-up (or hydraulic riveter), heater; lifts the boiler (1,300 kg) | Engineering 8 |  |
| `steam_engine` | 1 steam engine | 1 boiler, 1,500 pig iron, 150 machine parts, 100 iron plate, 40 copper ingot, 10 lubricant |  | 1500 | up to 8 | erector, fitter's mate; lifts the steam engine (3,100 kg) | Engineering 10 |  |
| `steam_boiler` | 1 steam boiler | 1 boiler, 2 firebrick, 1,000 brick, 100 quicklime |  | 200 | up to 8 | bricklayer, labourer; lifts the boiler (1,300 kg) | Engineering 8 |  |
| `stationary_engine` | 1 stationary engine | 1 steam engine, 200 pig iron, 1,000 brick, 100 quicklime |  | 300 | up to 8 | erector, bricklayer; lifts the steam engine (3,100 kg) | Engineering 10 |  |
| `foundry` | 1 foundry | 3,000 brick, 6 firebrick, 100 clay ball, 200 iron ingot, 300 quicklime |  | 600 | up to 8 | bricklayer, labourer | Construction 10 |  |
| `chemical_works` | 1 chemical works | 2,000 brick, 300 copper ingot, 400 lead ingot, 40 glass bottle, 200 quicklime |  | 600 | up to 8 | bricklayer, labourer | Construction 10 |  |
| `distillation_column` | 1 distillation column | 1,500 iron plate, 200 copper ingot, 2 firebrick, 500 brick |  | 400 | up to 8 | riveter, second riveter (or hydraulic riveter), holder-up (or hydraulic riveter), heater; lifts the column shell (1,500 kg) | Engineering 8 |  |
| `overhead_crane` | 1 overhead crane | 8,000 iron plate, 3,000 pig iron, 150 machine parts, 10 lubricant |  | 600 | up to 8 | erector, erector's mate; lifts the crane girder (3,000 kg) | Engineering 10 |  |
| `bottle_machine` | 1 bottle machine | 3,000 steel plate, 4,000 pig iron, 80 precision parts, 6 electric motor, 10 lubricant |  | 1500 | up to 8 | fitter, fitter's mate | Engineering 16 |  |
| `machine_shop` | 1 machine shop | 4,000 pig iron, 400 machine parts, 300 iron plate, 2,000 brick, 16 leather, 20 lubricant |  | 2000 | up to 8 | millwright, millwright's mate; lifts the engine bed and machine castings (2,000 kg) | Engineering 10 |  |
| `dynamo` | 1 dynamo | 1,000 pig iron, 300 steel plate, 8,000 insulated wire, 40 precision parts, 1 coke |  | 400 | up to 8 | fitter, fitter's mate; lifts the dynamo (1,440 kg) | Engineering 12 |  |
| `generator` | 1 generator | 1 dynamo, 300 pig iron, 20 precision parts, 200 insulated wire, 5 lubricant |  | 200 | up to 8 | fitter, fitter's mate; lifts the dynamo (1,440 kg) | Engineering 12 |  |
| `francis_turbine` | 1 water turbine | 4,000 pig iron, 1,500 steel plate, 80 machine parts, 20 precision parts, 10 lubricant |  | 900 | up to 8 | fitter, fitter's mate; lifts the scroll case (3,000 kg) | Engineering 12 |  |
| `wind_rotor` | 1 wind rotor | 600 steel plate, 40 machine parts, 6 any planks, 4 lubricant |  | 400 | up to 8 | millwright, millwright's mate | Engineering 10 |  |
| `power_station` | 1 power station | 60 copper ingot, 500 insulated wire, 100 steel plate, 1 stone |  | 200 | up to 8 | electrician, mate | Engineering 12 |  |
| `transformer` | 1 transformer | 120 steel plate, 1,500 insulated wire, 20 lubricant |  | 80 | up to 8 | winder, mate; lifts the transformer (155 kg) | Engineering 12 |  |
| `combustion_engine` | 1 combustion engine | 200 pig iron, 60 steel ingot, 60 precision parts, 30 insulated wire, 8 lead ingot, 2 sulfuric acid, 5 rubber, 5 lubricant |  | 600 | up to 8 | fitter, fitter's mate; lifts the combustion engine (340 kg) | Engineering 14 |  |
| `arc_furnace` | 1 arc furnace | 8 firebrick, 2,000 steel plate, 20 coke, 500 insulated wire, 1 transformer |  | 800 | up to 8 | fitter, bricklayer; lifts the furnace shell (2,000 kg) | Engineering 14 |  |
| `electrolytic_cell` | 1 electrolytic cell | 1,500 steel plate, 40 coke, 200 copper ingot, 300 insulated wire, 4 firebrick |  | 500 | up to 8 | fitter, bricklayer; lifts the cell shell (1,500 kg) | Engineering 14 |  |
| `water_purifier` | 1 water purifier | 200 steel plate, 20 glass bottle, 60 phenolic resin, 30 copper ingot, 1 electric motor, 5 rubber |  | 200 | up to 8 |  | Engineering 14 |  |
| `electronics_works` | 1 electronics works | 300 precision parts, 800 steel plate, 16 glass pane, 2,000 insulated wire, 2,000 brick, 8 electric motor |  | 1500 | up to 8 | bricklayer, labourer | Engineering 14 |  |
| `crystal_puller` | 1 crystal puller | 600 steel plate, 150 precision parts, 1 vacuum pump, 12 vacuum tube, 500 insulated wire, 4 glass bottle, 2 rubber |  | 800 | up to 8 |  | Engineering 16 |  |
| `diffusion_furnace` | 1 diffusion furnace | 2 firebrick, 10 glass bottle, 400 insulated wire, 300 steel plate, 4 vacuum tube |  | 500 | up to 8 |  | Engineering 16 |  |
| `lithography_stepper` | 1 mask aligner | 12 lens, 200 precision parts, 300 steel plate, 2 electric motor, 6 vacuum tube, 1 tungsten, 2 glass pane |  | 1500 | up to 8 |  | Engineering 18 |  |
| `wire_bonder` | 1 wire bonder | 60 precision parts, 2 electric motor, 2 vacuum tube, 40 steel plate, 2 lens, 1 tungsten |  | 600 | up to 8 |  | Engineering 16 |  |
| `cart` | 1 cart (vehicle) | 1 vehicle frame, 2 wooden wheel, 1 harness |  | 40 | up to 8 | lifts the vehicle frame (300 kg) | Construction 6 |  |
| `wagon` | 1 wagon (vehicle) | 2 vehicle frame, 4 wooden wheel, 2 harness, 4 any planks |  | 120 | up to 8 | lifts the vehicle frame (300 kg) | Construction 8 |  |
| `chariot` | 1 chariot (vehicle) | 1 vehicle frame, 2 wooden wheel, 2 harness, 4 leather, 8 cordage |  | 80 | up to 8 | lifts the vehicle frame (300 kg) | Construction 8 |  |
| `trebuchet` | 1 trebuchet (vehicle) | 16 any logs, 16 any planks, 64 cordage, 100 iron ingot, 4 cobblestone |  | 2000 | up to 8 | carpenter; lifts the throwing arm (1,500 kg) | Construction 10 |  |
| `cannon` | 1 cannon (vehicle) | 1 cannon barrel, 1 gun carriage, 40 metal rivet |  | 60 | up to 8 | lifts the cannon barrel (400 kg) | Engineering 6 |  |
| `bombard` | 1 bombard (vehicle) | 1 bombard barrel, 6 any logs, 100 iron ingot, 16 cordage |  | 200 | up to 8 | lifts the bombard barrel (1,500 kg) | Engineering 6 |  |
| `field_gun` | 1 field gun (vehicle) | 1,000 steel ingot, 60 precision parts, 2 wooden wheel, 60 steel plate |  | 3000 | up to 8 | fitter, fitter's mate; lifts the gun tube and breech (490 kg) | Engineering 14 |  |
| `motor_truck` | 1 motor truck (vehicle) | 1 combustion engine, 1,200 steel ingot, 800 steel plate, 150 precision parts, 4 rubber tyre, 2 any planks, 2 glass pane, 10 lubricant |  | 1500 | up to 8 | fitter, fitter's mate; lifts the chassis frame (400 kg) | Engineering 14 |  |
| `locomotive` | 1 locomotive (vehicle) | 14,000 steel ingot, 5,000 steel plate, 3,000 pig iron, 1,200 precision parts, 700 copper ingot, 40 lubricant |  | 12000 | up to 20 | erector, fitter, erector's mate; lifts the engine to be wheeled (18,000 kg) | Engineering 16 |  |
| `rail_wagon` | 1 rail wagon (vehicle) | 2,500 steel ingot, 1,000 pig iron, 60 machine parts, 8 any planks |  | 600 | up to 8 | fitter, fitter's mate; lifts the underframe (2,000 kg) | Engineering 10 |  |
| `rail_carriage` | 1 rail carriage (vehicle) | 3,500 steel ingot, 1,200 pig iron, 80 machine parts, 16 any planks, 8 glass pane, 8 wool cloth |  | 1500 | up to 8 | fitter, coach builder; lifts the body (3,000 kg) | Engineering 10 |  |

## Nitre bed

| Recipe id | Makes | From | By-product | Man-hours | Crew | Gang | Skill | Also needs |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `niter_earth` | 64 niter earth | 64 spoiled food, 16 wood ash, 16 wheat |  | 112 days unattended |  |  | none |  |

## Powder mill

| Recipe id | Makes | From | By-product | Man-hours | Crew | Gang | Skill | Also needs |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `gunpowder` | 166 gunpowder | 125 saltpeter, 1 charcoal, 17 sulfur |  | 50 | up to 2 |  | Engineering 4 |  |

## Foundry

| Recipe id | Makes | From | By-product | Man-hours | Crew | Gang | Skill | Also needs |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `crucible_steel` | 30 steel ingot | 30 iron ingot, 1 charcoal |  | 12 | up to 3 | melter, puller-out | Smithing 14 |  |
| `pig_iron_charcoal` | 1,000 pig iron | 1,800 roasted iron, 60 charcoal, 120 quicklime |  | 192 | up to 8 | founder, filler, gutterman; cannot stop (12 h) | Smithing 10 | furnace stack lined 3 courses, 8-high chimney, blast (water wheel or engine) |
| `cannon_barrel` | 1 cannon barrel | 400 bronze ingot, 60 clay ball, 1 sand |  | 300 | up to 8 | founder, founder's helper; lifts the loam mould (1,500 kg) | Smithing 14 |  |
| `iron_cannon_barrel` | 1 cannon barrel | 900 pig iron, 60 clay ball, 1 sand |  | 250 | up to 8 | founder, founder's helper; lifts the loam mould (2,500 kg) | Smithing 12 | furnace stack lined 3 courses, 8-high chimney |
| `bombard_barrel` | 1 bombard barrel | 1,500 iron ingot, 40 charcoal |  | 1500 | up to 8 | smith, striker, second striker, blower; lifts the bombard barrel (1,500 kg) | Smithing 12 |  |
| `calcine_iron_ore` | 3,000 roasted iron | 3,200 hematite, 2 any logs |  | 60 | up to 8 |  | Smithing 2 |  |
| `smelt_copper_ore` | 500 copper ingot | 1,000 malachite, 40 charcoal |  | 80 | up to 8 | furnaceman, helper | Smithing 8 |  |
| `smelt_tin_ore` | 150 tin ingot | 200 cassiterite, 12 charcoal |  | 30 | up to 8 |  | Smithing 8 |  |
| `smelt_lead_ore` | 240 lead ingot | 320 galena, 8 charcoal |  | 30 | up to 8 |  | Smithing 6 |  |
| `cast_bronze` | 400 bronze ingot | 360 copper ingot, 40 tin ingot |  | 16 | up to 8 | founder, helper | Smithing 8 |  |
| `cast_round_shot` | 100 round shot | 300 pig iron, 20 clay ball |  | 30 | up to 8 | moulder, second at the ladle | Smithing 8 | furnace stack lined 3 courses, 8-high chimney |
| `glass` | 44 glass | 1 sand, 1,200 wood ash, 6 any logs |  | 40 | up to 2 | founder, teaser; cannot stop (6 h) | Smithing 6 |  |
| `glass_panes` | 6 glass pane | 1 glass |  | 3 | up to 8 | gaffer, servitor, taker-in | Smithing 8 |  |
| `blow_bottles` | 90 glass bottle | 1 glass |  | 30 | up to 8 | gaffer, gatherer (or bottle machine), mould boy (or bottle machine), taker-in (or bottle machine) | Smithing 8 |  |
| `silver` | 1 silver | 2,000 lead ingot, 16 charcoal | 1,900 lead ingot | 60 | up to 2 |  | Smithing 10 |  |
| `pig_iron` | 2,000 pig iron | 3,600 roasted iron, 80 coke, 240 quicklime |  | 192 | up to 8 | founder, filler, cinder man, gutterman; cannot stop (8 h) | Smithing 10 | furnace stack lined 3 courses, 8-high chimney, blast (water wheel or engine) |
| `steel` | 4,500 steel ingot | 5,000 pig iron, 24 coke |  | 12 | up to 8 | blower, vesselman, cupola man, ladleman; lifts the hot full ladle (7,250 kg) | Smithing 14 | furnace stack lined 3 courses, 8-high chimney, blowing engine |
| `puddle_iron` | 900 iron ingot | 1,000 pig iron, 16 coal, 50 roasted iron |  | 60 | up to 8 | puddler, underhand | Smithing 10 | furnace stack lined 3 courses, 8-high chimney |
| `soda_glass` | 45 glass | 1 sand, 500 soda ash, 150 quicklime, 60 coal |  | 40 | up to 2 | founder, teaser; cannot stop (6 h) | Smithing 6 |  |
| `metallurgical_silicon` | 450 metallurgical silicon | 1 sand, 20 coke |  | 40 | up to 3 | furnaceman, tapper; cannot stop (24 h) | Engineering 12 | 400 kW, arc furnace |
| `phosphorus` | 16 phosphorus | 100 bone meal, 1 sand, 2 coke |  | 6 | up to 3 | furnaceman, tapper, condenser man; cannot stop (24 h) | Engineering 12 | 100 kW, arc furnace |

## Chemical works

| Recipe id | Makes | From | By-product | Man-hours | Crew | Gang | Skill | Also needs |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `saltpeter` | 3 saltpeter | 64 niter earth, 8 wood ash |  | 6 | up to 3 |  | Engineering 0 |  |
| `sulfur` | 1 sulfur | 4 pyrite |  | 2 | up to 3 |  | Engineering 0 |  |
| `wood_distillation` | 22 charcoal | 4 any logs | 30 methanol | 12 | up to 3 |  | Engineering 2 |  |
| `ferment_maize` | 26 fermented mash | 64 maize |  | 4 days unattended |  |  | none |  |
| `ferment_potato` | 2 fermented mash | 64 potato |  | 4 days unattended |  |  | none |  |
| `ferment_wheat` | 24 fermented mash | 64 wheat |  | 4 days unattended |  |  | none |  |
| `distill_alcohol` | 36 fuel alcohol | 40 fermented mash |  | 6 | up to 3 |  | Engineering 4 |  |
| `sulfuric_acid` | 60 sulfuric acid | 20 sulfur, 1 saltpeter |  | 24 | up to 1 |  | Engineering 8 | 8 m3 lead chamber |
| `nitric_acid` | 180 nitric acid | 300 saltpeter, 300 sulfuric acid |  | 16 | up to 3 |  | Engineering 8 |  |
| `hydrofluoric_acid` | 5 hydrofluoric acid | 10 fluorite, 12 sulfuric acid |  | 4 | up to 3 |  | Engineering 10 | 2 m3 lead chamber |
| `soda_ash` | 270 soda ash | 400 salt, 340 sulfuric acid, 200 quicklime, 10 coal | 267 hydrochloric acid | 30 | up to 3 |  | Engineering 8 |  |
| `hydrochloric_acid` | 600 hydrochloric acid | 360 salt, 300 sulfuric acid |  | 16 | up to 3 |  | Engineering 8 |  |
| `caustic_soda` | 210 caustic soda | 300 soda ash, 180 quicklime |  | 12 | up to 3 |  | Engineering 8 |  |
| `raw_rubber` | 3 raw rubber | 1 jungle log |  | 6 | up to 3 |  | Engineering 2 |  |
| `rubber` | 20 rubber | 20 raw rubber, 1 sulfur |  | 4 | up to 3 |  | Engineering 6 |  |
| `boron_oxide` | 3 boron oxide | 10 borax, 5 sulfuric acid |  | 3 | up to 3 |  | Engineering 10 |  |
| `coke` | 30 coke | 40 coal | 40 coal tar | 2 days unattended |  |  | none |  |
| `phenolic_resin` | 10 phenolic resin | 250 coal tar, 6 methanol |  | 6 | up to 3 |  | Engineering 10 |  |
| `alumina` | 270 alumina | 600 bauxite, 30 caustic soda |  | 24 | up to 3 |  | Engineering 12 |  |
| `cryolite` | 20 cryolite | 12 hydrofluoric acid, 5 alumina, 16 soda ash |  | 6 | up to 3 |  | Engineering 12 | 2 m3 lead chamber |
| `extract_crude` | 10 crude oil | 100 oil sand |  | 2 | up to 3 |  | Engineering 4 |  |
| `refine_oil` | 20 petrol | 100 crude oil | 10 lubricant | 4 | up to 3 |  | Engineering 8 | distillation column |
| `aluminium` | 10 aluminium ingot | 20 alumina, 1 coke, 1 cryolite |  | 7.5 | up to 3 |  | Engineering 14 | 100 kW, electrolytic cell |
| `tungsten` | 5 tungsten | 10 wolframite, 6 soda ash, 8 hydrochloric acid |  | 24 | up to 3 |  | Engineering 14 | 50 kW, electrolytic cell |
| `polysilicon` | 10 polysilicon | 12 metallurgical silicon, 300 hydrochloric acid |  | 30 | up to 3 |  | Engineering 14 | 150 kW, distillation column, electrolytic cell |
| `photoresist` | 5 photoresist | 100 coal tar, 3 methanol, 1 nitric acid |  | 8 | up to 3 |  | Engineering 12 |  |

## Machine shop

| Recipe id | Makes | From | By-product | Man-hours | Crew | Gang | Skill | Also needs |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `steel_plate` | 480 steel plate | 500 steel ingot |  | 4 | up to 3 | roller, catcher (or roller table), heater | Engineering 6 |  |
| `roll_iron_plate` | 480 iron plate | 500 iron ingot |  | 4 | up to 3 | roller, catcher (or roller table), heater | Engineering 6 |  |
| `machined_parts` | 20 machine parts | 30 steel ingot |  | 10 | up to 3 |  | Engineering 8 |  |
| `precision_parts` | 15 precision parts | 30 steel ingot, 1 lubricant |  | 15 | up to 3 |  | Engineering 10 |  |
| `steel_rail` | 10 steel rail | 360 steel ingot |  | 3 | up to 7 | roller, heater, hot sawyer, 2 tongs men, 2 draggers (or roller table) | Engineering 6 |  |
| `chain_hoist` | 1 chain hoist | 30 iron ingot, 4 machine parts |  | 10 | up to 3 |  | Engineering 6 |  |
| `hydraulic_riveter` | 1 hydraulic riveter | 800 pig iron, 200 steel ingot, 10 precision parts, 10 machine parts, 2 lubricant |  | 60 | up to 3 | fitter, fitter's mate | Engineering 10 |  |
| `roller_table` | 1 roller table | 1,500 pig iron, 400 steel ingot, 30 machine parts, 3 lubricant |  | 80 | up to 3 | fitter, fitter's mate | Engineering 8 |  |
| `mill_copper_wire` | 1,400 copper wire | 10 copper ingot |  | 2 | up to 3 |  | Engineering 6 |  |
| `insulated_wire` | 1,000 insulated wire | 1,000 copper wire, 10 yarn, 5 coal tar |  | 5 | up to 3 |  | Engineering 8 |  |
| `lens` | 8 lens | 1 glass pane, 2 coal tar |  | 160 | up to 3 |  | Engineering 14 |  |
| `explosive_shell` | 1 explosive shell | 7 steel ingot, 1 gunpowder |  | 2 | up to 3 |  | Engineering 12 |  |
| `rubber_tyre` | 1 rubber tyre | 20 rubber, 5 steel ingot |  | 3 | up to 3 |  | Engineering 8 |  |
| `electric_motor` | 1 electric motor | 15 steel plate, 300 insulated wire, 5 precision parts, 2 copper ingot |  | 20 | up to 3 |  | Engineering 12 |  |
| `fine_wire` | 4,000 fine wire | 1 aluminium ingot |  | 2 | up to 3 |  | Engineering 12 |  |
| `cleanroom_panel` | 1 cleanroom panel | 40 steel plate, 10 aluminium ingot, 10 phenolic resin |  | 4 | up to 3 |  | Engineering 12 |  |
| `filter_unit` | 1 filter unit | 1 electric motor, 30 steel plate, 200 paper, 10 aluminium ingot, 2 rubber |  | 10 | up to 3 |  | Engineering 14 |  |
| `vacuum_pump` | 1 vacuum pump | 40 precision parts, 30 steel plate, 1 electric motor, 5 lubricant, 2 rubber |  | 60 | up to 3 |  | Engineering 14 |  |

## Electronics works

| Recipe id | Makes | From | By-product | Man-hours | Crew | Gang | Skill | Also needs |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `vacuum_tube` | 20 vacuum tube | 20 glass bottle, 1 tungsten, 20 copper wire, 1 steel plate |  | 20 | up to 3 |  | Engineering 14 | vacuum pump |
| `passive_components` | 500 passive components | 1 aluminium ingot, 4 paper, 1 coke, 2 clay ball, 100 copper wire |  | 10 | up to 3 |  | Engineering 12 |  |
| `display_tube` | 1 display tube | 4 glass bottle, 1 glass pane, 1 tungsten, 1 quicklime, 30 copper wire, 1 vacuum tube |  | 30 | up to 3 |  | Engineering 16 | vacuum pump |
| `chip_package` | 250 chip package | 1 alumina, 25 copper wire, 1 glass bottle |  | 25 | up to 3 |  | Engineering 12 |  |
| `circuit_board` | 4 circuit board | 1 fiber cloth, 1 phenolic resin, 1 copper ingot, 1 nitric acid |  | 4 | up to 3 |  | Engineering 12 |  |
| `silicon_boule` | 10 silicon boule | 20 polysilicon, 1 phosphorus |  | 100 | up to 3 |  | Engineering 14 | 30 kW, crystal puller |
| `silicon_wafer` | 400 silicon wafer | 1 silicon boule, 1 hydrofluoric acid, 1 nitric acid |  | 40 | up to 3 |  | Engineering 14 |  |
| `photomask` | 8 photomask | 1 glass pane, 1 silver, 1 nitric acid, 1 salt, 2 bone meal |  | 320 | up to 3 |  | Engineering 16 | mask aligner |
| `oxidise_wafers` | 25 wafer oxidised | 25 silicon wafer |  | 6 | up to 3 |  | Engineering 16 | cleanroom, 20 kW, diffusion furnace, water purifier |
| `diffuse_wafers` | 25 wafer diffused | 25 wafer oxidised, 1 photoresist, 1 photomask, 2 hydrofluoric acid, 1 boron oxide |  | 12 | up to 3 |  | Engineering 16 | cleanroom, 25 kW, mask aligner, diffusion furnace, water purifier |
| `gate_wafers` | 25 wafer gated | 25 wafer diffused, 1 photoresist, 1 photomask, 2 hydrofluoric acid |  | 12 | up to 3 |  | Engineering 16 | cleanroom, 25 kW, mask aligner, diffusion furnace, water purifier |
| `contact_wafers` | 25 wafer contacted | 25 wafer gated, 1 photoresist, 1 photomask, 2 hydrofluoric acid |  | 8 | up to 3 |  | Engineering 16 | cleanroom, 15 kW, mask aligner, water purifier |
| `metallise_wafers` | 25 patterned wafer | 25 wafer contacted, 1 aluminium ingot, 1 photoresist, 1 photomask, 1 nitric acid |  | 10 | up to 3 |  | Engineering 16 | cleanroom, 20 kW, mask aligner, vacuum pump, water purifier |
| `silicon_die` | 160 silicon die | 1 patterned wafer |  | 6 | up to 3 |  | Engineering 14 | cleanroom |
| `chip` | 16 chip | 16 silicon die, 256 fine wire, 16 chip package |  | 1.6 | up to 3 |  | Engineering 14 | cleanroom, wire bonder |
| `computer` | 1 computer | 2,800 chip, 120 circuit board, 8,000 insulated wire, 20 solder, 6,000 passive components, 150 steel plate, 2 transformer, 1 display tube, 4 electric motor, 20 precision parts |  | 4000 | up to 16 | lifts the transformer (155 kg) | Engineering 18 |  |
| `server` | 1 server | 20,000 chip, 900 circuit board, 60,000 insulated wire, 150 solder, 45,000 passive components, 1,200 steel plate, 12 transformer, 2 display tube, 30 electric motor, 200 precision parts |  | 30000 | up to 16 | lifts the transformer (155 kg) | Engineering 20 |  |
