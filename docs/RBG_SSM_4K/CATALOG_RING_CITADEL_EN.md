# SSM 4K — orbital ring and deep space citadel catalogue

## Contents

- [Reading the tables](#reading-the-tables)
- [Ring modules](#ring-modules)
- [Ring buildings only](#ring-buildings-only)
- [Deep space citadel buildings only](#deep-space-citadel-buildings-only)
- [Shared buildings](#shared-buildings)
- [Sources](#sources)

## Reading the tables

[Approved specification](TZ_RING_CITADEL_EN.md) · [Русский](CATALOG_RING_CITADEL_RU.md)

Stellaris 4.6.2 snapshot. The 251 definitions yield 74 distinct candidates. The ring has 18 modules and 38 + 7 buildings. The deep space citadel has 11 + 7 buildings. “Only” compares the two new objects. Standard starbases also use some entries. Owner, level, planet and system conditions still apply.

Costs and days are per unit before modifiers, excluding upkeep. Add the listed resources to the alloy amount. A dagger marks an additional standard starbase level check. Verify these four candidates against the native menu before enabling them. The crystal surcharge marked with an asterisk is waived for `origin_storm_chasers`. The effect column marks `on_finished`. Check that each such effect runs exactly once.

## Ring modules

| Name | ID | Alloys | Extra | Days | Effect |
|---|---|---:|---|---:|:---:|
| Amoeba Flagella Hangars | `orbital_ring_amoeba_hangar_bay` | 120 | — | 180 | — |
| Orbital Anchorage | `orbital_ring_anchorage` | 50 | — | 180 | — |
| Ancient Driller Drones Hangars | `orbital_ring_archaeo_hangar_bay` | 120 | Minor artifacts 45 | 180 | — |
| Ancient Cavitation Battery | `orbital_ring_archaeo_laser_battery` | 120 | Minor artifacts 45 | 180 | — |
| Ancient Macro Batteries | `orbital_ring_archaeo_mass_driver_battery` | 120 | Minor artifacts 45 | 180 | — |
| Orbital Beastport | `orbital_ring_beastport` | 50 | — | 180 | Yes |
| Habitation Module | `orbital_ring_habitation` | 200 | Influence 25 | 360 | — |
| Planetary Defense Hangars | `orbital_ring_hangar_bay` | 120 | — | 180 | — |
| Laser Battery | `orbital_ring_laser_battery` | 120 | — | 180 | — |
| Mass Driver Battery | `orbital_ring_mass_driver_battery` | 120 | — | 180 | — |
| Particle Launcher Battery | `orbital_ring_particle_launcher` | 120 | — | 180 | — |
| Psionic Bomber Hangars | `orbital_ring_psionic_hangar_bay` | 120 | Zro 100 | 180 | — |
| Zro Launcher Battery | `orbital_ring_psionic_torpedo` | 120 | Zro 100 | 180 | — |
| Scourge Missile | `orbital_ring_scourge_missile_battery` | 120 | — | 180 | — |
| Orbital Shipyard | `orbital_ring_shipyard` | 50 | — | 180 | Yes |
| Swarm Strikers Hangars | `orbital_ring_swarm_hangar_bay` | 120 | — | 180 | — |
| Swarmer Missiles | `orbital_ring_swarmer_missile_battery` | 120 | — | 180 | — |
| Orbital Vivarium Tank | `orbital_ring_vivarium_tank` | 50 | — | 180 | — |

## Ring buildings only

| Name | ID | Alloys | Extra | Days | Effect |
|---|---|---:|---|---:|:---:|
| Stellar Observatory | `black_hole_observatory` | 100 | — | 360 | — |
| Command Center | `command_center` | 250 | — | 360 | — |
| Communications Jammer | `communications_jammer` | 50 | — | 180 | — |
| Cordyceptic Reanimation Facility | `cordyceptic_reanimation_facility` | 100 | — | 180 | Yes |
| Disruption Field Generator | `disruption_field` | 100 | — | 180 | — |
| Dragon Hatchery † | `dragon_hatchery` | 750 | — | 720 | — |
| Hydroponics Bay | `hydroponics_bay` | 50 | — | 180 | — |
| Ice Mining Station † | `ice_mining_station` | 100 | — | 360 | — |
| Mercenary Garrison † | `mercenary_garrison` | 100 | — | 360 | — |
| Naval Logistics Office | `naval_logistics_office` | 100 | — | 360 | — |
| Nebula Refinery | `nebula_refinery` | 100 | — | 360 | — |
| Offspring Outlook † | `offspring_outlook` | 150 | — | 180 | — |
| Interstellar Recruitment Office | `recruitment_office` | 50 | — | 720 | — |
| Resource Silos | `resource_silo` | 50 | — | 180 | — |
| Alloy Processing Facilities | `ring_alloys_hub` | 200 | Volatile motes 300 | 360 | — |
| Psionic Projector | `ring_aura_emitter` | 500 | — | 180 | Yes |
| Orbital Filing System | `ring_bureaucracy_hub` | 200 | Rare crystals 300 | 360 | — |
| Orbital Logistics Systems | `ring_consumer_goods_hub` | 200 | Rare crystals 300 | 360 | — |
| Orbital Embassy Complex | `ring_embassy_complex` | 200 | Rare crystals 300 | 360 | — |
| Stratospheric Ionization Elements | `ring_energy_hub` | 100 | Exotic gases 100 | 360 | — |
| Orbital Garden | `ring_feeder` | 50 | Volatile motes 50 | 360 | — |
| Climate Optimization Stations | `ring_food_hub` | 100 | Volatile motes 100 | 360 | — |
| Orbital Stock Exchange | `ring_galactic_stock_exchange` | 200 | Rare crystals 300 | 360 | — |
| Orbital Growth Chamber | `ring_growth_chamber` | 100 | Exotic gases 50 | 360 | — |
| Orbital Maintenance Drops | `ring_maintenance_hub` | 200 | Exotic gases 300 | 360 | — |
| Low Gravity Mega-Refiners | `ring_minerals_hub` | 100 | Volatile motes 100 | 360 | — |
| Noble Estates | `ring_noble_estates` | 200 | Exotic gases 300 | 360 | — |
| Orbital Shield Generator | `ring_orbital_shield_generator` | 200 | Rare crystals 300 | 360 | — |
| Orbital Psi Corps | `ring_psi_corps` | 200 | Rare crystals 300 | 360 | — |
| Orbital Slave Processing Hub | `ring_slave_processing_facility` | 200 | Volatile motes 300 | 360 | — |
| Synaptic Relays | `ring_synapse_hub` | 200 | Exotic gases 300 | 360 | — |
| The Giga-Mall | `ring_trade_hub` | 100 | Rare crystals 100 | 360 | — |
| Transit Hub | `transit_hub` | 100 | — | 180 | — |
| Voidlure (Crystalline Entity) | `voidlure_crystalline_entity` | 100 | — | 360 | Yes |
| Voidlure (Cutholoid) | `voidlure_cutholoid` | 100 | — | 360 | Yes |
| Voidlure (Space Amoeba) | `voidlure_space_amoeba` | 100 | — | 360 | Yes |
| Voidlure (Tiyanki) | `voidlure_tiyanki` | 100 | — | 360 | Yes |
| Voidlure (Voidworm) | `voidlure_voidworm` | 100 | — | 360 | Yes |

## Deep space citadel buildings only

| Name | ID | Alloys | Extra | Days | Effect |
|---|---|---:|---|---:|:---:|
| Ancient Shield Overcharger | `archaeo_overcharger` | 100 | Minor artifacts 125 | 360 | — |
| Psionic Projector | `aura_emitter` | 500 | — | 180 | Yes |
| Dark Matter Listening Post | `dark_matter_listening_post` | 500 | Dark matter 50 | 360 | — |
| Deep Space Black Site | `deep_space_black_site` | 100 | — | 360 | — |
| Ideological Beacon | `ideology_beacon` | 100 | — | 360 | — |
| Listening Post | `listening_post` | 100 | — | 360 | — |
| Pyroclastic Resonator | `pyroclastic_resonator` | 100 | — | 360 | — |
| Salvage Works | `salvager_workshop` | 100 | — | 360 | — |
| Storm Attraction Array | `storm_attraction_computer` | 100 | Rare crystals 25∗ | 360 | Yes |
| Storm Repulsion Array | `storm_repelling_computer` | 100 | Rare crystals 25 | 360 | Yes |
| Yuht Astronomical Interferometer | `yuht_detection_array` | 100 | Minor artifacts 125 | 360 | — |

## Shared buildings

| Name | ID | Alloys | Extra | Days | Effect |
|---|---|---:|---|---:|:---:|
| Crew Quarters | `crew_quarters` | 50 | — | 180 | — |
| Defense-Grid Supercomputer | `defense_grid` | 150 | — | 360 | — |
| Dimensional Shrine | `dimensional_shrine` | 100 | — | 360 | — |
| Hyperlane Detailer | `hyperlane_detailer` | 150 | Minor artifacts 45 | 180 | — |
| Immigration Bureau | `immigration_bureau` | 50 | — | 180 | — |
| Reloading Bay | `reloading_bay` | 100 | — | 360 | — |
| Target Uplink Computer | `target_uplink_computer` | 100 | — | 360 | — |

## Sources

The game sources are `common/starbase_modules/`, `common/starbase_buildings/` and `common/scripted_variables/`. The [shared parser](../../Instruments/Stellaris_Parser/) expanded `inline_script` before analysis. See [selection rules](TZ_RING_CITADEL_EN.md#equipment-selection). Read costs from `resources.category` and the slot type from the component definition.

Lookup labels use the game's English `sm_<ID>` keys followed by the project's Russian sources under `Localisation_Base/` in priority order. The local translation collection lacks `sm_ideology_beacon` and `sm_immigration_bureau`. Their Russian labels come from the installed game's `localisation/russian/forceofwill_l_russian.yml`. Preserve dynamic names and icons in the UI, including the ideology-specific beacon and voidlure variants.
