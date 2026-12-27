# RBG_SSM · Module and building economics

## Contents

- [Findings](#findings)
- [Editor rules](#editor-rules)
- [Sources and notation](#sources-and-notation)
- [Regular starbases](#regular-starbases)
- [Orbital rings](#orbital-rings)
- [Waystations](#waystations)
- [Arkships](#arkships)

[Русский](RESEARCH_CATALOG_RU.md) · [SSM specification](TZ_EN.md) · [Cost and duration test](RESEARCH_PLATFORM_DESIGN_EN.md#two-orders-in-version-0012)

## Findings

Stellaris 4.6.2 contains **251 definitions in seven economic categories**. The slot type determines where a design goes. The outer `category` groups it in the interface. Cost calculations use `resources.category`, including for designs that share a name.

| Economic category | Modules | Buildings | Total | Parent |
|---|---:|---:|---:|---|
| `starbase_modules` | 40 | 1 | 41 | `starbase_constructions` |
| `sm_trading_hubs` | 1 | 0 | 1 | `starbase_modules` |
| `starbase_buildings` | 3 | 71 | 74 | `starbase_constructions` |
| `sb_dimensional_shrines` | 0 | 1 | 1 | `starbase_buildings` |
| `starbase_waystations_modules` | 49 | 0 | 49 | `starbase_modules` |
| `starbase_arkship_upgrades` | 38 | 46 | 84 | `starbase_constructions` |
| `starbase_galactic_hall_modules` | 1 | 0 | 1 | `starbase_arkship_upgrades` |
| **Total** | **132** | **119** | **251** | |

**Regular starbases.** The main module category covers 21 modules, and the main building category covers 54 buildings. The Trade Hub and Dimensional Shrine use child categories. They inherit `starbase_modules_cost_mult` and `starbase_buildings_cost_mult`, respectively. Both children generate production modifiers and neither generates a separate general cost multiplier. For these 77 designs the first calculation can use two discount groups while accounting for resource-specific modifiers and conditions separately.

**Other stations.** The ring's Psionic Projector (`ring_aura_emitter`) occupies a building slot and uses module costs. Three waystation modules use building costs, namely `waystation_yuht_detection_array`, `waystation_pyroclastic_resonator` and `waystation_zroni_storm_caster`. The arkship Beastport uses regular module costs and the Galactic Hall has a separate child category. The `starbase_arkship_upgrades` category has an additional conditional `starbase_shipyard_build` modifier.

**Cost and duration.** Only 12 of the 77 regular designs cost exactly 50 alloys and take 180 days without other resources. An Astro-Mining Bay costs 25 alloys for 180 days, a Laser Battery costs 120 for the same 180 days and the Interstellar Recruitment Office costs 50 for 720 days. Eighteen designs have extra resources in their cost. These include minor artifacts, Zro, rare crystals, dark matter and exotic gases. Of the regular designs, 35 take 180 days, 38 take 360 and four take 720. Cost and duration require independent sums.

For each eligible design calculate the shortfall against its target. Sum the cost per resource with the category and conditions for each design. Calculate module and building durations separately using `construction_days` and the appropriate `starbase_module_build_time_mult`, `starbase_module_build_speed_mult`, `starbase_building_build_time_mult` and `starbase_building_build_speed_mult`. The local modifier on order 01 in 0.0.12 was verified for alloys. Passing other resources to the queue and rounding still require testing.

## Editor rules

- All 251 designs define `potential`. It controls catalog visibility in the selected station's scope. Station type, technologies, traditions, empire features and DLC availability may affect it. The `starbase_type` field alone cannot stand in for this check. All 174 designs from specialized files explicitly require their corresponding station type. Some regular definitions also support other station types.
- Three designs in the regular files have direct system checks in `potential`. Shipyards and Beastports exclude one another including pending orders. The Trader Proxy Office requires a trader enclave fleet in the system. Switching starbases can change the catalog within one empire.
- There are 91 designs with a separate `possible` block, including 49 in regular files. The Nebula Refinery appears once the technology is available but should be skipped outside a nebula. A skipped design keeps its target and contributes no cost, time or slot to this order. Check the actual condition. The purchase check for `black_hole_observatory` does not require a black hole.
- Check dependencies in group order. The Fleet Academy accepts an existing Shipyard or an eligible Shipyard earlier in the template. A skipped design cannot satisfy a dependency. Apply `empire_limit`, `starbase_limit`, queues and conflicts. The Interstellar Recruitment Office has an empire limit of one. Insufficient space for the remaining components blocks the whole order.
- Fourteen regular designs have an `on_finished` block, and seven have an `abort_construction_trigger`. Check which effects direct placement executes to avoid missing or duplicating side effects.
- Two ESS 4K containers for modules and buildings use `verticalScrollbar = "right_vertical_slider_thick"` and `smooth_scrolling = yes`. Test the same approach on each long SSM list. Hidden rows must release their space. Verify dragging and mouse-wheel behavior in game.

## Sources and notation

All ten files in `common/starbase_modules/` and four files in `common/starbase_buildings/` were inspected. The `00_example.txt` file documents fields and contains no active definitions. No additional module, building or economic category definitions were found in the 33 DLC ZIP archives. [Stellaris Parser](../../Instruments/Stellaris_Parser/README_EN.md) expanded the sources. Five buildings and five modules come from `common/inline_scripts/grand_archive/voidlure.txt` and `common/inline_scripts/grand_archive/waystation_voidlure.txt`. The tables give the invocation line for those designs.

Hierarchy and multiplier inheritance were checked against `common/economic_categories/00_common_categories.txt`, `06_force_of_will_categories.txt` and `99_README_ECONOMIC_CATEGORIES.txt`. Available modifiers were checked against `logs/script_documentation/modifiers.log`. Base values use 57 variables from `common/scripted_variables/`. The interface reference is [ESS 4K](../../RBG_ESS_4K/mod/interface/zz_rbg_ess_4k_starbase_view.gui).

Tables give the default name from `sm_<id>`, identifier, source line, economic category, base unit cost, days and presence of an explicit `possible` block. Conditional names in game may differ. Russian names follow the priorities in `Localisation_Base`. Four missing keys for the Immigration Bureau, Ideological Beacon, Ideological Array and Galactic Hall were verified against the installed `forceofwill_l_russian.yml`. Cost excludes upkeep. A dagger † marks 25 rare crystals for the Storm Attraction Array, waived for owners with `origin_storm_chasers`.

## Regular starbases

**Modules · 9** — `common/starbase_modules/00_starbase_modules.txt`

| Name | ID | Line | Category | Cost | Days | `possible` |
|---|---|---:|---|---|---:|---|
| Shipyard | `shipyard` | 10 | `starbase_modules` | 50 `alloys` | 180 | yes |
| Anchorage | `anchorage` | 85 | `starbase_modules` | 50 `alloys` | 180 | — |
| Solar Panel Network | `solar_panel_network` | 145 | `starbase_modules` | 50 `alloys` | 180 | yes |
| Trade Hub | `trading_hub` | 214 | `sm_trading_hubs` | 50 `alloys` | 180 | — |
| Detection Array | `detection_array` | 271 | `starbase_modules` | 100 `alloys` | 180 | yes |
| Ancient Rampart | `archaeo_rampart` | 326 | `starbase_modules` | 50 `alloys` + 125 `minor_artifacts` | 180 | — |
| Astro-Mining Bay | `astromining_bay` | 390 | `starbase_modules` | 25 `alloys` | 180 | — |
| Beastport | `beastport` | 451 | `starbase_modules` | 50 `alloys` | 180 | yes |
| Vivarium Tank | `vivarium_tank` | 533 | `starbase_modules` | 50 `alloys` | 180 | — |

**Modules · 13** — `common/starbase_modules/01_starbase_weapon_modules.txt`

| Name | ID | Line | Category | Cost | Days | `possible` |
|---|---|---:|---|---|---:|---|
| Laser Battery | `starbase_laser_battery` | 5 | `starbase_modules` | 120 `alloys` | 180 | — |
| Ancient Cavitation Battery | `starbase_archaeo_laser_battery` | 78 | `starbase_modules` | 120 `alloys` + 45 `minor_artifacts` | 180 | — |
| Particle Launcher Battery | `starbase_particle_launcher` | 156 | `starbase_modules` | 120 `alloys` | 180 | — |
| Zro Launcher Battery | `starbase_psionic_torpedo` | 229 | `starbase_modules` | 120 `alloys` + 100 `sr_zro` | 180 | — |
| Mass Driver Battery | `starbase_mass_driver_battery` | 304 | `starbase_modules` | 120 `alloys` | 180 | — |
| Ancient Macro Batteries | `starbase_archaeo_mass_driver_battery` | 377 | `starbase_modules` | 120 `alloys` + 45 `minor_artifacts` | 180 | — |
| Swarmer Missiles | `starbase_swarmer_missile_battery` | 456 | `starbase_modules` | 120 `alloys` | 180 | — |
| Scourge Missile | `starbase_scourge_missile_battery` | 529 | `starbase_modules` | 120 `alloys` | 180 | — |
| Hangar Bays | `starbase_hangar_bay` | 575 | `starbase_modules` | 120 `alloys` | 180 | — |
| Ancient Driller Drones Hangars | `starbase_archaeo_hangar_bay` | 654 | `starbase_modules` | 120 `alloys` + 45 `minor_artifacts` | 180 | — |
| Psionic Bomber Hangars | `starbase_psionic_hangar_bay` | 732 | `starbase_modules` | 120 `alloys` + 100 `sr_zro` | 180 | — |
| Amoeba Flagella Hangars | `starbase_amoeba_hangar_bay` | 806 | `starbase_modules` | 120 `alloys` | 180 | — |
| Swarm Strikers Hangars | `starbase_swarm_hangar_bay` | 851 | `starbase_modules` | 120 `alloys` | 180 | — |

**Buildings · 55** — `common/starbase_buildings/00_starbase_buildings.txt`

| Name | ID | Line | Category | Cost | Days | `possible` |
|---|---|---:|---|---|---:|---|
| Interstellar Recruitment Office | `recruitment_office` | 4 | `starbase_buildings` | 50 `alloys` | 720 | — |
| Crew Quarters | `crew_quarters` | 54 | `starbase_buildings` | 50 `alloys` | 180 | — |
| Hydroponics Bay | `hydroponics_bay` | 89 | `starbase_buildings` | 50 `alloys` | 180 | yes |
| Resource Silos | `resource_silo` | 137 | `starbase_buildings` | 50 `alloys` | 180 | — |
| Nebula Refinery | `nebula_refinery` | 181 | `starbase_buildings` | 100 `alloys` | 360 | yes |
| Listening Post | `listening_post` | 243 | `starbase_buildings` | 100 `alloys` | 360 | yes |
| Offworld Trading Company | `offworld_trading_company` | 331 | `starbase_buildings` | 100 `alloys` | 360 | yes |
| Fleet Academy | `fleet_academy` | 393 | `starbase_buildings` | 100 `alloys` | 360 | yes |
| Naval Logistics Office | `naval_logistics_office` | 447 | `starbase_buildings` | 100 `alloys` | 360 | yes |
| Capital Assembly Yards | `capital_yards` | 509 | `starbase_buildings` | 1250 `alloys` | 720 | yes |
| Stellar Observatory | `black_hole_observatory` | 590 | `starbase_buildings` | 100 `alloys` | 360 | yes |
| Target Uplink Computer | `target_uplink_computer` | 661 | `starbase_buildings` | 100 `alloys` | 360 | yes |
| Defense-Grid Supercomputer | `defense_grid` | 710 | `starbase_buildings` | 150 `alloys` | 360 | yes |
| Deep Space Black Site | `deep_space_black_site` | 762 | `starbase_buildings` | 100 `alloys` | 360 | yes |
| Curator Think Tank | `curator_think_tank` | 832 | `starbase_buildings` | 100 `alloys` | 360 | yes |
| Art College | `art_college` | 917 | `starbase_buildings` | 100 `alloys` | 360 | yes |
| Salvage Works | `salvager_workshop` | 998 | `starbase_buildings` | 100 `alloys` | 360 | yes |
| Shroud Beacon | `shroud_beacon` | 1086 | `starbase_buildings` | 500 `alloys` + 25 `rare_crystals` | 720 | yes |
| Cybrex Mining Hub | `cybrex_mining_hub` | 1210 | `starbase_buildings` | 100 `alloys` + 50 `minor_artifacts` | 360 | — |
| Irassian Naval Yards | `irassian_naval_yards` | 1263 | `starbase_buildings` | 100 `alloys` + 125 `minor_artifacts` | 360 | yes |
| Yuht Astronomical Interferometer | `yuht_detection_array` | 1334 | `starbase_buildings` | 100 `alloys` + 125 `minor_artifacts` | 360 | — |
| Zroni Storm Caster | `zroni_storm_caster` | 1391 | `starbase_buildings` | 100 `alloys` + 125 `minor_artifacts` + 100 `sr_zro` | 360 | — |
| Ancient Shield Overcharger | `archaeo_overcharger` | 1445 | `starbase_buildings` | 100 `alloys` + 125 `minor_artifacts` | 360 | — |
| Starseed Garden | `feeder` | 1511 | `starbase_buildings` | 50 `alloys` | 180 | yes |
| Astro-Mining Hub | `astromining_hub` | 1554 | `starbase_buildings` | 50 `alloys` | 360 | yes |
| Nanite Harvester | `nanite_harvester` | 1597 | `starbase_buildings` | 500 `alloys` | 360 | yes |
| Communications Jammer | `communications_jammer` | 1662 | `starbase_buildings` | 50 `alloys` | 180 | yes |
| Disruption Field Generator | `disruption_field` | 1719 | `starbase_buildings` | 100 `alloys` | 180 | yes |
| Hyperlane Registrar | `warp_fluctuator` | 1776 | `starbase_buildings` | 100 `alloys` | 180 | yes |
| Transit Hub | `transit_hub` | 1837 | `starbase_buildings` | 100 `alloys` | 180 | yes |
| Command Center | `command_center` | 1926 | `starbase_buildings` | 250 `alloys` | 360 | yes |
| Trader Proxy Office | `trader_proxy_office` | 1990 | `starbase_buildings` | 100 `alloys` | 360 | yes |
| Dragon Hatchery | `dragon_hatchery` | 2071 | `starbase_buildings` | 750 `alloys` | 720 | yes |
| Ice Mining Station | `ice_mining_station` | 2130 | `starbase_buildings` | 100 `alloys` | 360 | yes |
| Offspring Outlook | `offspring_outlook` | 2195 | `starbase_buildings` | 150 `alloys` | 180 | yes |
| Mercenary Garrison | `mercenary_garrison` | 2235 | `starbase_buildings` | 100 `alloys` | 360 | yes |
| Cordyceptic Reanimation Facility | `cordyceptic_reanimation_facility` | 2319 | `starbase_buildings` | 100 `alloys` | 180 | yes |
| Dark Matter Resonance Chamber | `dark_matter_detector` | 2369 | `starbase_buildings` | 500 `alloys` + 25 `sr_dark_matter` | 360 | yes |
| Dark Matter Listening Post | `dark_matter_listening_post` | 2438 | `starbase_buildings` | 500 `alloys` + 50 `sr_dark_matter` | 360 | yes |
| Dimensional Shrine | `dimensional_shrine` | 2498 | `sb_dimensional_shrines` | 100 `alloys` | 360 | yes |
| Reloading Bay | `reloading_bay` | 2579 | `starbase_buildings` | 100 `alloys` | 360 | yes |
| Growth Chamber | `growth_chamber` | 2623 | `starbase_buildings` | 100 `alloys` + 50 `exotic_gases` | 360 | yes |
| Storm Attraction Array | `storm_attraction_computer` | 2685 | `starbase_buildings` | 100 `alloys` + 25 `rare_crystals`† | 360 | yes |
| Storm Repulsion Array | `storm_repelling_computer` | 2756 | `starbase_buildings` | 100 `alloys` + 25 `rare_crystals` | 360 | yes |
| Hyperlane Detailer | `hyperlane_detailer` | 2815 | `starbase_buildings` | 150 `alloys` + 45 `minor_artifacts` | 180 | — |
| Voidlure (Tiyanki) | `voidlure_tiyanki` | 2855 | `starbase_buildings` | 100 `alloys` | 360 | yes |
| Voidlure (Space Amoeba) | `voidlure_space_amoeba` | 2861 | `starbase_buildings` | 100 `alloys` | 360 | yes |
| Voidlure (Crystalline Entity) | `voidlure_crystalline_entity` | 2867 | `starbase_buildings` | 100 `alloys` | 360 | yes |
| Voidlure (Voidworm) | `voidlure_voidworm` | 2873 | `starbase_buildings` | 100 `alloys` | 360 | yes |
| Voidlure (Cutholoid) | `voidlure_cutholoid` | 2879 | `starbase_buildings` | 100 `alloys` | 360 | yes |
| Pyroclastic Resonator | `pyroclastic_resonator` | 2885 | `starbase_buildings` | 100 `alloys` | 360 | — |
| Psionic Projector | `aura_emitter` | 2928 | `starbase_buildings` | 500 `alloys` | 180 | — |
| Gravitational Centrifuge | `gravitational_centrifuge` | 2974 | `starbase_buildings` | 100 `alloys` | 360 | yes |
| Immigration Bureau | `immigration_bureau` | 3032 | `starbase_buildings` | 50 `alloys` | 180 | yes |
| Ideological Beacon | `ideology_beacon` | 3084 | `starbase_buildings` | 100 `alloys` | 360 | yes |

## Orbital rings

**Modules · 5** — `common/starbase_modules/00_orbital_ring_modules.txt`

| Name | ID | Line | Category | Cost | Days | `possible` |
|---|---|---:|---|---|---:|---|
| Habitation Module | `orbital_ring_habitation` | 4 | `starbase_modules` | 200 `alloys` + 25 `influence` | 360 | — |
| Orbital Shipyard | `orbital_ring_shipyard` | 72 | `starbase_modules` | 50 `alloys` | 180 | yes |
| Orbital Anchorage | `orbital_ring_anchorage` | 157 | `starbase_modules` | 50 `alloys` | 180 | — |
| Orbital Beastport | `orbital_ring_beastport` | 219 | `starbase_modules` | 50 `alloys` | 180 | yes |
| Orbital Vivarium Tank | `orbital_ring_vivarium_tank` | 317 | `starbase_modules` | 50 `alloys` | 180 | — |

**Modules · 13** — `common/starbase_modules/01_orbital_ring_weapon_modules.txt`

| Name | ID | Line | Category | Cost | Days | `possible` |
|---|---|---:|---|---|---:|---|
| Laser Battery | `orbital_ring_laser_battery` | 5 | `starbase_modules` | 120 `alloys` | 180 | — |
| Ancient Cavitation Battery | `orbital_ring_archaeo_laser_battery` | 89 | `starbase_modules` | 120 `alloys` + 45 `minor_artifacts` | 180 | — |
| Particle Launcher Battery | `orbital_ring_particle_launcher` | 178 | `starbase_modules` | 120 `alloys` | 180 | — |
| Zro Launcher Battery | `orbital_ring_psionic_torpedo` | 262 | `starbase_modules` | 120 `alloys` + 100 `sr_zro` | 180 | — |
| Mass Driver Battery | `orbital_ring_mass_driver_battery` | 348 | `starbase_modules` | 120 `alloys` | 180 | — |
| Ancient Macro Batteries | `orbital_ring_archaeo_mass_driver_battery` | 432 | `starbase_modules` | 120 `alloys` + 45 `minor_artifacts` | 180 | — |
| Swarmer Missiles | `orbital_ring_swarmer_missile_battery` | 522 | `starbase_modules` | 120 `alloys` | 180 | — |
| Scourge Missile | `orbital_ring_scourge_missile_battery` | 606 | `starbase_modules` | 120 `alloys` | 180 | — |
| Planetary Defense Hangars | `orbital_ring_hangar_bay` | 663 | `starbase_modules` | 120 `alloys` | 180 | — |
| Ancient Driller Drones Hangars | `orbital_ring_archaeo_hangar_bay` | 747 | `starbase_modules` | 120 `alloys` + 45 `minor_artifacts` | 180 | — |
| Psionic Bomber Hangars | `orbital_ring_psionic_hangar_bay` | 836 | `starbase_modules` | 120 `alloys` + 100 `sr_zro` | 180 | — |
| Amoeba Flagella Hangars | `orbital_ring_amoeba_hangar_bay` | 921 | `starbase_modules` | 120 `alloys` | 180 | — |
| Swarm Strikers Hangars | `orbital_ring_swarm_hangar_bay` | 977 | `starbase_modules` | 120 `alloys` | 180 | — |

**Buildings · 18** — `common/starbase_buildings/00_orbital_ring_buildings.txt`

| Name | ID | Line | Category | Cost | Days | `possible` |
|---|---|---:|---|---|---:|---|
| Low Gravity Mega-Refiners | `ring_minerals_hub` | 4 | `starbase_buildings` | 100 `alloys` + 100 `volatile_motes` | 360 | — |
| Stratospheric Ionization Elements | `ring_energy_hub` | 47 | `starbase_buildings` | 100 `alloys` + 100 `exotic_gases` | 360 | — |
| Climate Optimization Stations | `ring_food_hub` | 90 | `starbase_buildings` | 100 `alloys` + 100 `volatile_motes` | 360 | — |
| The Giga-Mall | `ring_trade_hub` | 133 | `starbase_buildings` | 100 `alloys` + 100 `rare_crystals` | 360 | — |
| Orbital Filing System | `ring_bureaucracy_hub` | 181 | `starbase_buildings` | 200 `alloys` + 300 `rare_crystals` | 360 | — |
| Synaptic Relays | `ring_synapse_hub` | 226 | `starbase_buildings` | 200 `alloys` + 300 `exotic_gases` | 360 | — |
| Orbital Maintenance Drops | `ring_maintenance_hub` | 272 | `starbase_buildings` | 200 `alloys` + 300 `exotic_gases` | 360 | — |
| Orbital Logistics Systems | `ring_consumer_goods_hub` | 316 | `starbase_buildings` | 200 `alloys` + 300 `rare_crystals` | 360 | — |
| Alloy Processing Facilities | `ring_alloys_hub` | 372 | `starbase_buildings` | 200 `alloys` + 300 `volatile_motes` | 360 | — |
| Orbital Psi Corps | `ring_psi_corps` | 425 | `starbase_buildings` | 200 `alloys` + 300 `rare_crystals` | 360 | yes |
| Orbital Shield Generator | `ring_orbital_shield_generator` | 539 | `starbase_buildings` | 200 `alloys` + 300 `rare_crystals` | 360 | yes |
| Orbital Stock Exchange | `ring_galactic_stock_exchange` | 606 | `starbase_buildings` | 200 `alloys` + 300 `rare_crystals` | 360 | yes |
| Orbital Embassy Complex | `ring_embassy_complex` | 702 | `starbase_buildings` | 200 `alloys` + 300 `rare_crystals` | 360 | yes |
| Noble Estates | `ring_noble_estates` | 809 | `starbase_buildings` | 200 `alloys` + 300 `exotic_gases` | 360 | yes |
| Orbital Slave Processing Hub | `ring_slave_processing_facility` | 898 | `starbase_buildings` | 200 `alloys` + 300 `volatile_motes` | 360 | yes |
| Orbital Garden | `ring_feeder` | 999 | `starbase_buildings` | 50 `alloys` + 50 `volatile_motes` | 360 | — |
| Orbital Growth Chamber | `ring_growth_chamber` | 1042 | `starbase_buildings` | 100 `alloys` + 50 `exotic_gases` | 360 | yes |
| Psionic Projector | `ring_aura_emitter` | 1107 | `starbase_modules` | 500 `alloys` | 180 | — |

## Waystations

**Modules · 39** — `common/starbase_modules/00_waystation_modules.txt`

| Name | ID | Line | Category | Cost | Days | `possible` |
|---|---|---:|---|---|---:|---|
| Solar Array | `waystation_energy_module` | 8 | `starbase_waystations_modules` | 100 `alloys` | 180 | yes |
| Mining Array | `waystation_mining_module` | 120 | `starbase_waystations_modules` | 100 `alloys` | 180 | yes |
| Hydroponics Bay | `waystation_hydroponics_module` | 281 | `starbase_waystations_modules` | 50 `alloys` | 180 | yes |
| Processing Bay | `waystation_refinery_module` | 371 | `starbase_waystations_modules` | 100 `alloys` | 180 | yes |
| Research Observatory | `waystation_research_module` | 650 | `starbase_waystations_modules` | 100 `alloys` | 180 | yes |
| Trade Hub | `waystation_trade_module` | 1284 | `starbase_waystations_modules` | 100 `alloys` | 180 | yes |
| Tribute Vault | `waystation_treasure_vault` | 1426 | `starbase_waystations_modules` | 150 `alloys` | 180 | yes |
| Logistics Hub | `waystation_logistics_hub` | 1674 | `starbase_waystations_modules` | 50 `alloys` | 180 | — |
| Repair Bay | `waystation_repair_bay` | 1732 | `starbase_waystations_modules` | 50 `alloys` | 180 | — |
| Resource Silos | `waystation_resource_silo` | 1777 | `starbase_waystations_modules` | 50 `alloys` | 180 | — |
| Nebula Refinery | `waystation_nebula_refinery` | 1868 | `starbase_waystations_modules` | 100 `alloys` | 180 | yes |
| Stellar Observatory | `waystation_observatory` | 1972 | `starbase_waystations_modules` | 100 `alloys` | 180 | — |
| Dimensional Shrine | `waystation_dimensional_shrine` | 2393 | `starbase_waystations_modules` | 100 `alloys` | 180 | yes |
| Interstellar Recruitment Office | `waystation_recruitment_office` | 2508 | `starbase_waystations_modules` | 50 `alloys` | 180 | — |
| Psionic Projector | `waystation_aura_emitter` | 2555 | `starbase_waystations_modules` | 500 `alloys` | 180 | — |
| Art College | `waystation_art_college` | 2627 | `starbase_waystations_modules` | 100 `alloys` | 180 | yes |
| Curator Think Tank | `waystation_curator_think_tank` | 2747 | `starbase_waystations_modules` | 100 `alloys` | 180 | yes |
| Trader Proxy Office | `waystation_trader_proxy_office` | 2878 | `starbase_waystations_modules` | 100 `alloys` | 180 | yes |
| Salvage Works | `waystation_salvager_workshop` | 3208 | `starbase_waystations_modules` | 100 `alloys` | 180 | yes |
| Cybrex Mining Hub | `waystation_cybrex_mining_hub` | 3334 | `starbase_waystations_modules` | 100 `alloys` + 50 `minor_artifacts` | 180 | — |
| Yuht Astronomical Interferometer | `waystation_yuht_detection_array` | 3389 | `starbase_buildings` | 100 `alloys` + 125 `minor_artifacts` | 180 | — |
| Hyperlane Detailer | `waystation_hyperlane_detailer` | 3454 | `starbase_waystations_modules` | 150 `alloys` + 45 `minor_artifacts` | 180 | — |
| Pirate Hideout | `waystation_pirate_hideout` | 3498 | `starbase_waystations_modules` | 150 `alloys` | 180 | yes |
| Concealment Field | `waystation_concealment_field` | 3591 | `starbase_waystations_modules` | 150 `alloys` | 180 | — |
| Reaver Stronghold | `waystation_reaver_stronghold` | 3661 | `starbase_waystations_modules` | 1500 `alloys` | 180 | — |
| Cloaking Field Generator | `waystation_cloaking` | 3732 | `starbase_waystations_modules` | 50 `alloys` | 180 | — |
| Nanite Hub | `waystation_nanotech_module` | 3791 | `starbase_waystations_modules` | 500 `alloys` | 180 | — |
| Pyroclastic Resonator | `waystation_pyroclastic_resonator` | 3869 | `starbase_buildings` | 100 `alloys` | 180 | — |
| Zroni Storm Caster | `waystation_zroni_storm_caster` | 3914 | `starbase_buildings` | 100 `alloys` + 125 `minor_artifacts` + 100 `sr_zro` | 180 | — |
| Cordyceptic Reanimation Facility | `waystation_cordyceptic_reanimation_facility` | 3979 | `starbase_waystations_modules` | 100 `alloys` | 180 | yes |
| Growth Chamber | `waystation_growth_chamber` | 4034 | `starbase_waystations_modules` | 200 `food` + 50 `exotic_gases` | 180 | — |
| Aetherophasic Anchor | `waystation_aetherophasic_anchor` | 4081 | `starbase_waystations_modules` | 100 `alloys` + 500 `sr_dark_matter` | 180 | yes |
| Gravitational Centrifuge | `waystation_gravitational_centrifuge` | 4146 | `starbase_waystations_modules` | 100 `alloys` | 180 | yes |
| Voidlure (Tiyanki) | `waystation_voidlure_tiyanki` | 4196 | `starbase_waystations_modules` | 100 `alloys` | 180 | yes |
| Voidlure (Space Amoeba) | `waystation_voidlure_space_amoeba` | 4202 | `starbase_waystations_modules` | 100 `alloys` | 180 | yes |
| Voidlure (Crystalline Entity) | `waystation_voidlure_crystalline_entity` | 4208 | `starbase_waystations_modules` | 100 `alloys` | 180 | yes |
| Voidlure (Voidworm) | `waystation_voidlure_voidworm` | 4214 | `starbase_waystations_modules` | 100 `alloys` | 180 | yes |
| Voidlure (Cutholoid) | `waystation_voidlure_cutholoid` | 4220 | `starbase_waystations_modules` | 100 `alloys` | 180 | yes |
| Ideological Array | `waystation_ideology_array` | 4226 | `starbase_waystations_modules` | 100 `alloys` | 180 | yes |

**Modules · 13** — `common/starbase_modules/01_waystation_weapon_modules.txt`

| Name | ID | Line | Category | Cost | Days | `possible` |
|---|---|---:|---|---|---:|---|
| Laser Battery | `waystation_laser_battery` | 4 | `starbase_waystations_modules` | 150 `alloys` | 180 | — |
| Ancient Cavitation Battery | `waystation_archaeo_laser_battery` | 83 | `starbase_waystations_modules` | 150 `alloys` + 45 `minor_artifacts` | 180 | — |
| Mass Driver Battery | `waystation_mass_driver_battery` | 167 | `starbase_waystations_modules` | 150 `alloys` | 180 | — |
| Ancient Macro Batteries | `waystation_archaeo_mass_driver_battery` | 246 | `starbase_waystations_modules` | 150 `alloys` + 45 `minor_artifacts` | 180 | — |
| Swarmer Missiles | `waystation_swarmer_missile_battery` | 330 | `starbase_waystations_modules` | 150 `alloys` | 180 | — |
| Particle Launcher Battery | `waystation_particle_launcher` | 409 | `starbase_waystations_modules` | 150 `alloys` | 180 | — |
| Zro Launcher Battery | `waystation_psionic_torpedo` | 488 | `starbase_waystations_modules` | 150 `alloys` + 100 `sr_zro` | 180 | — |
| Scourge Missile | `waystation_scourge_missile_battery` | 568 | `starbase_waystations_modules` | 150 `alloys` | 180 | — |
| Hangar Bays | `waystation_hangar_bay` | 632 | `starbase_waystations_modules` | 150 `alloys` | 180 | — |
| Ancient Driller Drones Hangars | `waystation_archaeo_hangar_bay` | 722 | `starbase_waystations_modules` | 150 `alloys` + 45 `minor_artifacts` | 180 | — |
| Psionic Bomber Hangars | `waystation_psionic_hangar_bay` | 806 | `starbase_waystations_modules` | 150 `alloys` + 100 `sr_zro` | 180 | — |
| Amoeba Flagella Hangars | `waystation_amoeba_hangar_bay` | 886 | `starbase_waystations_modules` | 150 `alloys` | 180 | — |
| Swarm Strikers Hangars | `waystation_swarm_hangar_bay` | 950 | `starbase_waystations_modules` | 150 `alloys` | 180 | — |

## Arkships

**Modules · 6** — `common/starbase_modules/00_arkship_spinal_modules.txt`

| Name | ID | Line | Category | Cost | Days | `possible` |
|---|---|---:|---|---|---:|---|
| Devastator Mount | `arkship_spinal_devastator_mount` | 4 | `starbase_arkship_upgrades` | 5000 `alloys` + 500 `rare_crystals` + 500 `unity` | 1800 | — |
| Capital Shipyard | `arkship_capital_shipyard` | 45 | `starbase_arkship_upgrades` | 5000 `alloys` + 500 `volatile_motes` + 500 `unity` | 1800 | — |
| Planetary Reprocessor | `arkship_planetary_refinery` | 106 | `starbase_arkship_upgrades` | 5000 `alloys` + 500 `volatile_motes` + 500 `unity` | 1800 | — |
| Stellar Engine | `arkship_stellar_igniter` | 154 | `starbase_arkship_upgrades` | 5000 `alloys` + 500 `exotic_gases` + 500 `unity` | 1800 | — |
| Subspace Imaging Array | `arkship_system_scanner` | 197 | `starbase_arkship_upgrades` | 5000 `alloys` + 500 `exotic_gases` + 500 `unity` | 1800 | — |
| Exodus Jump Coordinator | `arkship_exodus_jump` | 256 | `starbase_arkship_upgrades` | 5000 `alloys` + 500 `rare_crystals` + 250 `influence` | 1800 | — |

**Modules · 9** — `common/starbase_modules/00_arkship_utility_modules.txt`

| Name | ID | Line | Category | Cost | Days | `possible` |
|---|---|---:|---|---|---:|---|
| Engineering Bay | `arkship_engineering_bay` | 4 | `starbase_arkship_upgrades` | 100 `alloys` | 180 | yes |
| Beastport | `arkship_beastport` | 73 | `starbase_modules` | 100 `alloys` | 180 | yes |
| Docking Bay | `arkship_docking_bay` | 159 | `starbase_arkship_upgrades` | 50 `alloys` | 180 | — |
| Habitation Module | `arkship_habitation_module` | 201 | `starbase_arkship_upgrades` | 200 `alloys` + 25 `influence` + 25 `exotic_gases` | 180 | — |
| Advanced Sensor Array | `arkship_sensor_array` | 250 | `starbase_arkship_upgrades` | 100 `alloys` + 25 `rare_crystals` | 180 | — |
| Planetary Engineering Lab | `arkship_mining_array` | 298 | `starbase_arkship_upgrades` | 100 `alloys` + 25 `volatile_motes` | 180 | — |
| Grand Archive | `arkship_grand_archive` | 347 | `starbase_arkship_upgrades` | 500 `alloys` + 100 `volatile_motes` | 1800 | — |
| Voidlure Array | `arkship_voidlure` | 427 | `starbase_arkship_upgrades` | 100 `alloys` | 180 | — |
| Galactic Hall | `arkship_galactic_hall` | 481 | `starbase_galactic_hall_modules` | 100 `rare_crystals` + 1000 `alloys` + 2500 `unity` + 500 `influence` | 1800 | — |

**Modules · 25** — `common/starbase_modules/00_arkship_weapon_modules.txt`

| Name | ID | Line | Category | Cost | Days | `possible` |
|---|---|---:|---|---|---:|---|
| Hangar Bays | `arkship_hangar_bay` | 4 | `starbase_arkship_upgrades` | 250 `alloys` + 45 `exotic_gases` | 180 | — |
| Ancient Driller Drones Hangars | `arkship_archaeo_hangar_bay` | 53 | `starbase_arkship_upgrades` | 250 `alloys` + 75 `minor_artifacts` | 180 | — |
| Psionic Bomber Hangars | `arkship_psionic_hangar_bay` | 106 | `starbase_arkship_upgrades` | 550 `alloys` + 25 `sr_zro` | 180 | — |
| Amoeba Flagella Hangars | `arkship_amoeba_hangar_bay` | 155 | `starbase_arkship_upgrades` | 120 `alloys` | 180 | — |
| Swarm Strikers Hangars | `arkship_swarm_hangar_bay` | 203 | `starbase_arkship_upgrades` | 85 `alloys` + 45 `exotic_gases` | 180 | — |
| Laser Battery | `arkship_laser_battery` | 252 | `starbase_arkship_upgrades` | 100 `alloys` + 45 `rare_crystals` | 180 | — |
| Ancient Cavitation Battery | `arkship_archaeo_laser_battery` | 301 | `starbase_arkship_upgrades` | 250 `alloys` + 75 `minor_artifacts` | 180 | — |
| Energy Lance Mount | `arkship_lance_battery` | 354 | `starbase_arkship_upgrades` | 300 `alloys` + 150 `rare_crystals` | 180 | — |
| Particle Launcher Battery | `arkship_particle_launcher` | 403 | `starbase_arkship_upgrades` | 500 `alloys` + 250 `exotic_gases` | 180 | — |
| Zro Launcher Battery | `arkship_psionic_torpedo` | 452 | `starbase_arkship_upgrades` | 825 `alloys` + 250 `sr_zro` | 180 | — |
| Arc Emitters Mount | `arkship_arc_emitter_battery` | 501 | `starbase_arkship_upgrades` | 300 `alloys` + 150 `rare_crystals` | 180 | — |
| Psionic Lightning Battery | `arkship_psionic_lightning_battery` | 550 | `starbase_arkship_upgrades` | 175 `alloys` + 25 `sr_zro` | 180 | — |
| Mass Driver Battery | `arkship_mass_driver_battery` | 599 | `starbase_arkship_upgrades` | 100 `alloys` + 45 `volatile_motes` | 180 | — |
| Ancient Macro Batteries | `arkship_archaeo_mass_driver_battery` | 648 | `starbase_arkship_upgrades` | 250 `alloys` + 75 `minor_artifacts` | 180 | — |
| Kinetic Battery | `arkship_kinetic_artillery_battery` | 701 | `starbase_arkship_upgrades` | 175 `alloys` + 150 `volatile_motes` | 180 | — |
| Reshaping Projectile Accelerator | `arkship_lm_accelerator` | 750 | `starbase_arkship_upgrades` | 500 `sr_living_metal` + 350 `volatile_motes` | 180 | — |
| Mass Accelerators | `arkship_mass_accelerator` | 801 | `starbase_arkship_upgrades` | 300 `alloys` + 150 `volatile_motes` | 180 | — |
| Ancient Saturator Artillery | `arkship_archaeo_mass_accelerator` | 850 | `starbase_arkship_upgrades` | 825 `alloys` + 125 `minor_artifacts` | 180 | — |
| Missile Battery | `arkship_missile_battery` | 903 | `starbase_arkship_upgrades` | 65 `alloys` + 45 `volatile_motes` | 180 | — |
| Ancient Nano-Missile Cloud Launcher | `arkship_archaeo_missile_battery` | 952 | `starbase_arkship_upgrades` | 250 `alloys` + 150 `minor_artifacts` | 180 | — |
| Swarmer Missiles | `arkship_swamer_missile_battery` | 1005 | `starbase_arkship_upgrades` | 120 `alloys` + 65 `volatile_motes` | 180 | — |
| Scourge Missile | `arkship_scourge_missile_battery` | 1054 | `starbase_arkship_upgrades` | 150 `alloys` + 45 `exotic_gases` | 180 | — |
| Flak Battery | `arkship_flak_battery` | 1103 | `starbase_arkship_upgrades` | 85 `alloys` | 180 | — |
| Point Defense Battery | `arkship_pd_battery` | 1141 | `starbase_arkship_upgrades` | 85 `alloys` | 180 | — |
| Ancient Defensive Web Slinger | `arkship_archaeo_pd_battery` | 1179 | `starbase_arkship_upgrades` | 100 `alloys` + 400 `minor_artifacts` | 180 | — |

**Buildings · 26** — `common/starbase_buildings/00_arkship_colony_buildings.txt`

| Name | ID | Line | Category | Cost | Days | `possible` |
|---|---|---:|---|---|---:|---|
| Superconductive Conduits | `arkship_energy_hub` | 4 | `starbase_arkship_upgrades` | 100 `alloys` + 100 `exotic_gases` | 360 | — |
| Climate Optimization Controls | `arkship_food_hub` | 48 | `starbase_arkship_upgrades` | 100 `alloys` + 100 `volatile_motes` | 360 | — |
| External Logistics Systems | `arkship_trade_hub` | 92 | `starbase_arkship_upgrades` | 100 `alloys` + 100 `rare_crystals` | 360 | — |
| Administrative Coordination Center | `arkship_bureaucracy_hub` | 140 | `starbase_arkship_upgrades` | 200 `alloys` + 300 `rare_crystals` | 360 | — |
| Synaptic Relays | `arkship_synapse_hub` | 186 | `starbase_arkship_upgrades` | 200 `alloys` + 300 `exotic_gases` | 360 | — |
| Maintenance Hub | `arkship_maintenance_hub` | 234 | `starbase_arkship_upgrades` | 200 `alloys` + 300 `exotic_gases` | 360 | — |
| Industrial Assemblies | `arkship_consumer_goods_hub` | 280 | `starbase_arkship_upgrades` | 200 `alloys` + 300 `rare_crystals` | 360 | — |
| High-Energy Forges | `arkship_alloys_hub` | 338 | `starbase_arkship_upgrades` | 200 `alloys` + 300 `volatile_motes` | 360 | — |
| Psi Corps | `arkship_psi_corps` | 394 | `starbase_arkship_upgrades` | 200 `alloys` + 300 `rare_crystals` | 360 | yes |
| Shield Amplifier | `arkship_shield_generator` | 496 | `starbase_arkship_upgrades` | 200 `alloys` + 300 `rare_crystals` | 360 | yes |
| Stock Exchange | `arkship_galactic_stock_exchange` | 550 | `starbase_arkship_upgrades` | 200 `alloys` + 300 `rare_crystals` | 360 | yes |
| Embassy Complex | `arkship_embassy_complex` | 639 | `starbase_arkship_upgrades` | 200 `alloys` + 300 `rare_crystals` | 360 | yes |
| Noble Estates | `arkship_noble_estates` | 741 | `starbase_arkship_upgrades` | 200 `alloys` + 300 `exotic_gases` | 360 | yes |
| Slave Processing Hub | `arkship_slave_processing_facility` | 830 | `starbase_arkship_upgrades` | 200 `alloys` + 300 `volatile_motes` | 360 | yes |
| Resource Silos | `arkship_resource_silo` | 921 | `starbase_arkship_upgrades` | 100 `alloys` | 180 | — |
| Listening Post | `arkship_listening_post` | 967 | `starbase_arkship_upgrades` | 100 `alloys` | 180 | — |
| Fleet Academy | `arkship_fleet_academy` | 1043 | `starbase_arkship_upgrades` | 100 `alloys` | 360 | — |
| Deep Space Black Site | `arkship_deep_space_black_site` | 1091 | `starbase_arkship_upgrades` | 100 `alloys` | 360 | — |
| Irassian Naval Yards | `arkship_irassian_naval_yards` | 1139 | `starbase_arkship_upgrades` | 100 `alloys` + 125 `minor_artifacts` | 360 | — |
| Yuht Astronomical Interferometer | `arkship_yuht_detection_array` | 1216 | `starbase_arkship_upgrades` | 100 `alloys` + 125 `minor_artifacts` | 360 | — |
| Ancient Shield Overcharger | `arkship_archaeo_overcharger` | 1273 | `starbase_arkship_upgrades` | 100 `alloys` + 125 `minor_artifacts` | 360 | — |
| Hyperlane Registrar | `arkship_warp_fluctuator` | 1335 | `starbase_arkship_upgrades` | 100 `alloys` | 360 | — |
| Detection Array | `arkship_detection_array` | 1387 | `starbase_arkship_upgrades` | 100 `alloys` | 180 | — |
| Expanded Cultivation Decks | `arkship_hydroponics_bay` | 1430 | `starbase_arkship_upgrades` | 100 `alloys` + 100 `exotic_gases` | 360 | — |
| Harvest Processing Arrays | `arkship_harvest_processing_arrays` | 1476 | `starbase_arkship_upgrades` | 100 `alloys` + 100 `volatile_motes` | 360 | — |
| Dark Matter Resonance Chamber | `arkship_dark_matter_detector` | 1521 | `starbase_arkship_upgrades` | 500 `alloys` + 25 `sr_dark_matter` | 360 | yes |

**Buildings · 20** — `common/starbase_buildings/00_arkship_component_buildings.txt`

| Name | ID | Line | Category | Cost | Days | `possible` |
|---|---|---:|---|---|---:|---|
| Armor Plating | `arkship_armor` | 4 | `starbase_arkship_upgrades` | 250 `alloys` | 180 | — |
| Regenerative Armor Plating | `arkship_lm_armor` | 49 | `starbase_arkship_upgrades` | 265 `sr_living_metal` | 180 | — |
| Ancient Pulse Armor | `arkship_archaeo_armor` | 98 | `starbase_arkship_upgrades` | 340 `alloys` + 100 `minor_artifacts` | 180 | — |
| Shield Arrays | `arkship_shield` | 148 | `starbase_arkship_upgrades` | 65 `alloys` + 45 `exotic_gases` | 180 | — |
| Psionic Shields | `arkship_psi_shield` | 194 | `starbase_arkship_upgrades` | 150 `alloys` + 75 `sr_zro` | 180 | — |
| Ancient Suspension Field | `arkship_archaeo_shield` | 240 | `starbase_arkship_upgrades` | 225 `alloys` + 100 `minor_artifacts` | 180 | — |
| Crystal-Infused Plating | `arkship_crystal_plating` | 290 | `starbase_arkship_upgrades` | 2.5 `rare_crystals` | 180 | — |
| Afterburners | `arkship_afterburner` | 335 | `starbase_arkship_upgrades` | 10 `alloys` | 180 | — |
| Armor Hardening | `arkship_armor_hardener` | 376 | `starbase_arkship_upgrades` | 20 `rare_crystals` | 180 | — |
| Shield Hardening | `arkship_shield_hardener` | 421 | `starbase_arkship_upgrades` | 20 `exotic_gases` | 180 | — |
| Growth Chamber | `arkship_growth_chamber` | 466 | `starbase_arkship_upgrades` | 250 `food` + 45 `exotic_gases` | 180 | — |
| Quantum Destabilizer | `arkship_quantum_destabilizer` | 505 | `starbase_arkship_upgrades` | 500 `alloys` | 180 | — |
| Subspace Snare | `arkship_subspace_snare` | 543 | `starbase_arkship_upgrades` | 500 `alloys` | 180 | — |
| Shield Dampener | `arkship_shield_dampener` | 581 | `starbase_arkship_upgrades` | 500 `alloys` | 180 | — |
| Strike Command | `arkship_aura_strike_craft` | 619 | `starbase_arkship_upgrades` | 500 `alloys` | 180 | — |
| Subspace Amplifier | `arkship_aura_hyperlane` | 657 | `starbase_arkship_upgrades` | 500 `alloys` | 180 | — |
| ECM Emitters | `arkship_aura_pd_penetration` | 695 | `starbase_arkship_upgrades` | 500 `alloys` | 180 | — |
| Munitions Plant | `arkship_aura_bombardment` | 733 | `starbase_arkship_upgrades` | 500 `alloys` | 180 | — |
| Target Acquisition Array | `arkship_aura_range` | 771 | `starbase_arkship_upgrades` | 500 `alloys` | 180 | — |
| Offspring Outlook | `arkship_offspring_outlook` | 809 | `starbase_arkship_upgrades` | 100 `alloys` + 45 `rare_crystals` | 180 | yes |
