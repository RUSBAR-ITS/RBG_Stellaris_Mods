# REF — Stellaris 4.6.2 reference catalog

## Contents

- [Snapshot scope](#snapshot-scope)
- [Equipment groups](#equipment-groups)
- [Equipment](#equipment)
- [Technologies](#technologies)

[Русский](CATALOG_462_RU.md) · **Approved on 29 December 2026 as part of the [consolidated specification](TZ_EDITOR_LAYOUT_EN.md)** · Stellaris `v4.6.*`

## Snapshot scope

Snapshot of `Corona Borealis v4.6.2 (9281)` for checking the [generation rules](TZ_GENERATION_EN.md). The shared parser read installed vanilla files through [equipment.py](../../Instruments/RBG_SSM/equipment.py) and [defense.py](../../Instruments/RBG_SSM/defense.py). This table records a reference result. The generator reads game sources afresh and does not consume Markdown. Player designs and prices exist only during a campaign.

251 definitions yield 113 codes. `S` denotes a starbase (22 modules and 55 buildings), `R` a ring (18 and 45), and `D` a deep space citadel (0 and 18). These are candidates before visibility checks. Shared codes participate in multiple filters. In “Slot/cost”, the first letter is the slot type and the second is the cost category after parent resolution. `M` means module, `B` building. See code 97.

- Prices and durations are per unit. † Code 64 charges crystals when an owner exists and lacks `origin_storm_chasers`. ‡ Thirteen ring modules grant capacity when the owner's overlord has `holding_orbital_assembly_complex` on the planet. Use installed counts.
- “Prior” lists first arguments of vanilla `starbase_buildable_is_in_queue_before` in `possible` as codes. SSM also accepts an earlier 13 for 28. For 40 use the alternative available to the station type. `F` marks `on_finished`. Code 45 has `empire_limit = 1`. Codes 70–74 each have two name and icon variants.
- `T` refers to the reverse index below. A dash means no direct reference in the blocks listed below. All other conditions still apply.

## Equipment groups

After `inline_script` expansion, the top-level `category` gives each of the 113 keys one group. All seven groups have labels in both languages. Keys come from `localisation/english/nomads_1_l_english.yml`, lines 2127–2140. Russian labels were checked against `Localisation_Base/1-Prio_Russian_Localization_Fix_RE/russian/nomads_1_l_russian.yml`. Reference these keys in the UI. The section tables and the codes within each cell follow the [fixed catalog order](TZ_EDITOR_LAYOUT_EN.md#list-order) in both language versions. For each column read codes left to right, then top to bottom. Skip codes that do not apply to the selected station family.

| Group | Label | Module codes | Building codes | Total |
|---|---|---|---|---:|
| `sm_enclave_cat` | Enclaves | — | 38, 9, 48, 49, 19, 67 | 6 |
| `sm_aura_cat` | Aura Emitters | — | 27, 17, 42, 16, 75 | 5 |
| `sm_defense_cat` | Defenses | 55, 52, 80, 51, 78, 85, 59, 89, 62, 93, 53, 81, 58, 88, 60, 90, 57, 87, 54, 82, 8, 61, 91, 56, 86, 63, 94 | 7, 66, 109, 77, 46, 24 | 33 |
| `sm_colony_cat` | Colony Support | 84 | 108, 35, 34, 104, 99, 106, 98, 100, 110, 111, 96, 23, 112, 103, 113, 68, 107, 101 | 19 |
| `sm_utility_cat` | Utilities | 25 | 76, 65, 30, 29, 45, 102, 32, 12, 97, 72, 70, 71, 74, 73, 21, 64, 37, 22 | 19 |
| `sm_naval_support_cat` | Naval Support | 1, 13, 92, 79, 83, 95, 69, 2 | 4, 40, 28, 5, 36, 31, 105, 15, 18 | 17 |
| `sm_economy_cat` | Economic Support | 10, 50, 3 | 47, 6, 20, 14, 43, 26, 44, 39, 33, 41, 11 | 14 |

Five keys occur in both equipment kinds. Only buildings use `sm_aura_cat` and `sm_enclave_cat`. The only `sm_colony_cat` module is `orbital_ring_habitation` (C=84), so standard starbase modules have no Colony Support section. At a starbase, `sm_naval_support_cat` includes both modules (e.g. `shipyard`) and buildings (`fleet_academy`). Each column has its own section header.

Candidate counts before testing `potential` on the selected station. Each pair lists modules first and buildings second. A code may apply to several station families.

| Section | Starbase | Orbital ring | Deep space citadel |
|---|---:|---:|---:|
| Enclaves | 0 / 6 | 0 / 1 | 0 / 1 |
| Aura Emitters | 0 / 5 | 0 / 4 | 0 / 0 |
| Defenses | 14 / 5 | 13 / 4 | 0 / 4 |
| Colony Support | 0 / 4 | 1 / 16 | 0 / 3 |
| Utilities | 1 / 16 | 0 / 9 | 0 / 7 |
| Naval Support | 4 / 8 | 4 / 5 | 0 / 1 |
| Economic Support | 3 / 11 | 0 / 6 | 0 / 2 |
| **Total components** | **22 / 55** | **18 / 45** | **0 / 18** |
| **Nonempty sections** | **4 / 7** | **3 / 7** | **0 / 6** |

The 113 components have 118 label variants. Codes 70…74 follow the full Russian names. The shared short label leaves the sequence [72, 70, 71, 74, 73] unchanged. For C=34 (`sm_ideology_beacon_built`), the fixed prefix of the Russian name uniquely determines its place in the group. Keep the ideology substitution in game. The checked `Localisation_Base` snapshot lacks the name keys for C=34 and C=35 (`sm_immigration_bureau`). The reference calculation used the matching keys in the installed game's Russian localization.

C=61 and C=91 resolve through `$SCOURGE_MISSILE_1$`. The Russian vanilla name starts with Cyrillic Ka, while the localization fix starts with Er. In the fixed vanilla catalog, C=61 precedes C=56 and C=91 precedes C=86. Both pairs belong to `sm_defense_cat`. Changing the interface language or overriding a translation in game leaves the recorded order intact.

## Equipment

| Code | Key | Types | Slot/cost | Base per unit | Days | T | Prior | Defense slots | Effect |
|---:|---|---|---|---|---:|---|---|---|---|
| 1 | `shipyard` | S | M/M | 50 `alloys` | 180 | — | — | — | F |
| 2 | `anchorage` | S | M/M | 50 `alloys` | 180 | — | — | — | — |
| 3 | `trading_hub` | S | M/M | 50 `alloys` | 180 | — | — | — | — |
| 4 | `fleet_academy` | S | B/B | 100 `alloys` | 360 | 29 | 1 | — | — |
| 5 | `crew_quarters` | SRD | B/B | 50 `alloys` | 180 | — | — | — | — |
| 6 | `hydroponics_bay` | SR | B/B | 50 `alloys` | 180 | 25 | — | — | — |
| 7 | `archaeo_overcharger` | SD | B/B | 100 `alloys` + 125 `minor_artifacts` | 360 | 6 | — | — | — |
| 8 | `archaeo_rampart` | S | M/M | 50 `alloys` + 125 `minor_artifacts` | 180 | 7 | — | +2 | — |
| 9 | `art_college` | S | B/B | 100 `alloys` | 360 | — | — | — | — |
| 10 | `astromining_bay` | S | M/M | 25 `alloys` | 180 | — | — | — | — |
| 11 | `astromining_hub` | S | B/B | 50 `alloys` | 360 | — | 10 | — | — |
| 12 | `aura_emitter` | SD | B/B | 500 `alloys` | 180 | 9 | — | — | F |
| 13 | `beastport` | S | M/M | 50 `alloys` | 180 | 1 | — | — | F |
| 14 | `black_hole_observatory` | SR | B/B | 100 `alloys` | 360 | 48 | — | — | — |
| 15 | `capital_yards` | S | B/B | 1250 `alloys` | 720 | 10, 11, 13, 30, 57 | 1 | — | — |
| 16 | `command_center` | SR | B/B | 250 `alloys` | 360 | 12 | — | — | — |
| 17 | `communications_jammer` | SR | B/B | 50 `alloys` | 180 | — | — | — | — |
| 18 | `cordyceptic_reanimation_facility` | SR | B/B | 100 `alloys` | 180 | — | — | — | F |
| 19 | `curator_think_tank` | S | B/B | 100 `alloys` | 360 | — | — | — | — |
| 20 | `cybrex_mining_hub` | S | B/B | 100 `alloys` + 50 `minor_artifacts` | 360 | 43 | — | — | — |
| 21 | `dark_matter_detector` | S | B/B | 500 `alloys` + 25 `sr_dark_matter` | 360 | 15 | 25 | — | — |
| 22 | `dark_matter_listening_post` | SD | B/B | 500 `alloys` + 50 `sr_dark_matter` | 360 | — | — | — | — |
| 23 | `deep_space_black_site` | SD | B/B | 100 `alloys` | 360 | 32 | — | — | — |
| 24 | `defense_grid` | SRD | B/B | 150 `alloys` | 360 | 56 | — | +8 | — |
| 25 | `detection_array` | S | M/M | 100 `alloys` | 180 | 16 | — | — | — |
| 26 | `dimensional_shrine` | SRD | B/B | 100 `alloys` | 360 | — | — | — | — |
| 27 | `disruption_field` | SR | B/B | 100 `alloys` | 180 | — | — | — | — |
| 28 | `dragon_hatchery` | SR | B/B | 750 `alloys` | 720 | — | 1 | — | — |
| 29 | `feeder` | S | B/B | 50 `alloys` | 180 | 14 | — | — | — |
| 30 | `gravitational_centrifuge` | S | B/B | 100 `alloys` | 360 | — | — | — | — |
| 31 | `growth_chamber` | S | B/B | 100 `alloys` + 50 `exotic_gases` | 360 | 22 | 1 | — | — |
| 32 | `hyperlane_detailer` | SRD | B/B | 150 `alloys` + 45 `minor_artifacts` | 180 | — | — | — | — |
| 33 | `ice_mining_station` | SR | B/B | 100 `alloys` | 360 | — | — | — | — |
| 34 | `ideology_beacon` | SD | B/B | 100 `alloys` | 360 | 27 | — | — | — |
| 35 | `immigration_bureau` | SRD | B/B | 50 `alloys` | 180 | — | — | — | — |
| 36 | `irassian_naval_yards` | S | B/B | 100 `alloys` + 125 `minor_artifacts` | 360 | 44 | 1 | — | — |
| 37 | `listening_post` | SD | B/B | 100 `alloys` | 360 | 47 | — | — | — |
| 38 | `mercenary_garrison` | SR | B/B | 100 `alloys` | 360 | — | — | — | — |
| 39 | `nanite_harvester` | S | B/B | 500 `alloys` | 360 | — | — | — | F |
| 40 | `naval_logistics_office` | SR | B/B | 100 `alloys` | 360 | 29 | 2, 79 | — | — |
| 41 | `nebula_refinery` | SR | B/B | 100 `alloys` | 360 | 50 | — | — | — |
| 42 | `offspring_outlook` | SR | B/B | 150 `alloys` | 180 | — | — | — | — |
| 43 | `offworld_trading_company` | S | B/B | 100 `alloys` | 360 | 51 | 3 | — | — |
| 44 | `pyroclastic_resonator` | SD | B/B | 100 `alloys` | 360 | 40 | — | — | — |
| 45 | `recruitment_office` | SR | B/B | 50 `alloys` | 720 | 58 | — | — | — |
| 46 | `reloading_bay` | SRD | B/B | 100 `alloys` | 360 | — | — | +2 | — |
| 47 | `resource_silo` | SR | B/B | 50 `alloys` | 180 | — | — | — | — |
| 48 | `salvager_workshop` | SD | B/B | 100 `alloys` | 360 | — | — | — | — |
| 49 | `shroud_beacon` | S | B/B | 500 `alloys` + 25 `rare_crystals` | 720 | — | — | — | F |
| 50 | `solar_panel_network` | S | M/M | 50 `alloys` | 180 | 49 | — | — | — |
| 51 | `starbase_amoeba_hangar_bay` | S | M/M | 120 `alloys` | 180 | 3 | — | — | — |
| 52 | `starbase_archaeo_hangar_bay` | S | M/M | 120 `alloys` + 45 `minor_artifacts` | 180 | 8 | — | — | — |
| 53 | `starbase_archaeo_laser_battery` | S | M/M | 120 `alloys` + 45 `minor_artifacts` | 180 | 4 | — | — | — |
| 54 | `starbase_archaeo_mass_driver_battery` | S | M/M | 120 `alloys` + 45 `minor_artifacts` | 180 | 5 | — | — | — |
| 55 | `starbase_hangar_bay` | S | M/M | 120 `alloys` | 180 | 53 | — | — | — |
| 56 | `starbase_laser_battery` | S | M/M | 120 `alloys` | 180 | 31 | — | — | — |
| 57 | `starbase_mass_driver_battery` | S | M/M | 120 `alloys` | 180 | 34 | — | — | — |
| 58 | `starbase_particle_launcher` | S | M/M | 120 `alloys` | 180 | 18 | — | — | — |
| 59 | `starbase_psionic_hangar_bay` | S | M/M | 120 `alloys` + 100 `sr_zro` | 180 | 39 | — | — | — |
| 60 | `starbase_psionic_torpedo` | S | M/M | 120 `alloys` + 100 `sr_zro` | 180 | 60 | — | — | — |
| 61 | `starbase_scourge_missile_battery` | S | M/M | 120 `alloys` | 180 | 42 | — | — | — |
| 62 | `starbase_swarm_hangar_bay` | S | M/M | 120 `alloys` | 180 | 54 | — | — | — |
| 63 | `starbase_swarmer_missile_battery` | S | M/M | 120 `alloys` | 180 | 55 | — | — | — |
| 64 | `storm_attraction_computer` | SD | B/B | 100 `alloys` + 25 `rare_crystals` † | 360 | 52 | — | — | F |
| 65 | `storm_repelling_computer` | SD | B/B | 100 `alloys` + 25 `rare_crystals` | 360 | 52 | — | — | F |
| 66 | `target_uplink_computer` | SRD | B/B | 100 `alloys` | 360 | — | — | — | — |
| 67 | `trader_proxy_office` | S | B/B | 100 `alloys` | 360 | — | — | — | — |
| 68 | `transit_hub` | SR | B/B | 100 `alloys` | 180 | 26 | — | — | — |
| 69 | `vivarium_tank` | S | M/M | 50 `alloys` | 180 | 21 | — | — | — |
| 70 | `voidlure_crystalline_entity` | SR | B/B | 100 `alloys` | 360 | — | — | — | F |
| 71 | `voidlure_cutholoid` | SR | B/B | 100 `alloys` | 360 | — | — | — | F |
| 72 | `voidlure_space_amoeba` | SR | B/B | 100 `alloys` | 360 | — | — | — | F |
| 73 | `voidlure_tiyanki` | SR | B/B | 100 `alloys` | 360 | — | — | — | F |
| 74 | `voidlure_voidworm` | SR | B/B | 100 `alloys` | 360 | — | — | — | F |
| 75 | `warp_fluctuator` | S | B/B | 100 `alloys` | 180 | 28 | — | — | — |
| 76 | `yuht_detection_array` | SD | B/B | 100 `alloys` + 125 `minor_artifacts` | 360 | 45 | — | — | — |
| 77 | `zroni_storm_caster` | S | B/B | 100 `alloys` + 125 `minor_artifacts` + 100 `sr_zro` | 360 | 46 | — | — | F |
| 78 | `orbital_ring_amoeba_hangar_bay` | R | M/M | 120 `alloys` | 180 | 3 | — | +1 ‡ | — |
| 79 | `orbital_ring_anchorage` | R | M/M | 50 `alloys` | 180 | — | — | — | — |
| 80 | `orbital_ring_archaeo_hangar_bay` | R | M/M | 120 `alloys` + 45 `minor_artifacts` | 180 | 8 | — | +1 ‡ | — |
| 81 | `orbital_ring_archaeo_laser_battery` | R | M/M | 120 `alloys` + 45 `minor_artifacts` | 180 | 4 | — | +1 ‡ | — |
| 82 | `orbital_ring_archaeo_mass_driver_battery` | R | M/M | 120 `alloys` + 45 `minor_artifacts` | 180 | 5 | — | +1 ‡ | — |
| 83 | `orbital_ring_beastport` | R | M/M | 50 `alloys` | 180 | 1 | — | — | F |
| 84 | `orbital_ring_habitation` | R | M/M | 200 `alloys` + 25 `influence` | 360 | 24 | — | — | — |
| 85 | `orbital_ring_hangar_bay` | R | M/M | 120 `alloys` | 180 | 53 | — | +1 ‡ | — |
| 86 | `orbital_ring_laser_battery` | R | M/M | 120 `alloys` | 180 | 31 | — | +1 ‡ | — |
| 87 | `orbital_ring_mass_driver_battery` | R | M/M | 120 `alloys` | 180 | 34 | — | +1 ‡ | — |
| 88 | `orbital_ring_particle_launcher` | R | M/M | 120 `alloys` | 180 | 18 | — | +1 ‡ | — |
| 89 | `orbital_ring_psionic_hangar_bay` | R | M/M | 120 `alloys` + 100 `sr_zro` | 180 | 39 | — | +1 ‡ | — |
| 90 | `orbital_ring_psionic_torpedo` | R | M/M | 120 `alloys` + 100 `sr_zro` | 180 | 60 | — | +1 ‡ | — |
| 91 | `orbital_ring_scourge_missile_battery` | R | M/M | 120 `alloys` | 180 | 42 | — | +1 ‡ | — |
| 92 | `orbital_ring_shipyard` | R | M/M | 50 `alloys` | 180 | — | — | — | F |
| 93 | `orbital_ring_swarm_hangar_bay` | R | M/M | 120 `alloys` | 180 | 54 | — | +1 ‡ | — |
| 94 | `orbital_ring_swarmer_missile_battery` | R | M/M | 120 `alloys` | 180 | 55 | — | +1 ‡ | — |
| 95 | `orbital_ring_vivarium_tank` | R | M/M | 50 `alloys` | 180 | 21 | — | — | — |
| 96 | `ring_alloys_hub` | R | B/B | 200 `alloys` + 300 `volatile_motes` | 360 | 2 | — | — | — |
| 97 | `ring_aura_emitter` | R | B/M | 500 `alloys` | 180 | 9 | — | — | F |
| 98 | `ring_bureaucracy_hub` | R | B/B | 200 `alloys` + 300 `rare_crystals` | 360 | 17 | — | — | — |
| 99 | `ring_consumer_goods_hub` | R | B/B | 200 `alloys` + 300 `rare_crystals` | 360 | 33 | — | — | — |
| 100 | `ring_embassy_complex` | R | B/B | 200 `alloys` + 300 `rare_crystals` | 360 | 59 | — | — | — |
| 101 | `ring_energy_hub` | R | B/B | 100 `alloys` + 100 `exotic_gases` | 360 | 38 | — | — | — |
| 102 | `ring_feeder` | R | B/B | 50 `alloys` + 50 `volatile_motes` | 360 | 14 | — | — | — |
| 103 | `ring_food_hub` | R | B/B | 100 `alloys` + 100 `volatile_motes` | 360 | 19 | — | — | — |
| 104 | `ring_galactic_stock_exchange` | R | B/B | 200 `alloys` + 300 `rare_crystals` | 360 | 20 | — | — | — |
| 105 | `ring_growth_chamber` | R | B/B | 100 `alloys` + 50 `exotic_gases` | 360 | 22 | 92 | — | — |
| 106 | `ring_maintenance_hub` | R | B/B | 200 `alloys` + 300 `exotic_gases` | 360 | 41 | — | — | — |
| 107 | `ring_minerals_hub` | R | B/B | 100 `alloys` + 100 `volatile_motes` | 360 | 35 | — | — | — |
| 108 | `ring_noble_estates` | R | B/B | 200 `alloys` + 300 `exotic_gases` | 360 | — | — | — | — |
| 109 | `ring_orbital_shield_generator` | R | B/B | 200 `alloys` + 300 `rare_crystals` | 360 | 37 | — | — | — |
| 110 | `ring_psi_corps` | R | B/B | 200 `alloys` + 300 `rare_crystals` | 360 | — | — | — | — |
| 111 | `ring_slave_processing_facility` | R | B/B | 200 `alloys` + 300 `volatile_motes` | 360 | 36 | — | — | — |
| 112 | `ring_synapse_hub` | R | B/B | 200 `alloys` + 300 `exotic_gases` | 360 | 23 | — | — | — |
| 113 | `ring_trade_hub` | R | B/B | 100 `alloys` + 100 `rare_crystals` | 360 | 28 | — | — | — |

## Technologies

Direct `has_technology` tests in expanded `potential`, `possible`, `abort_construction_trigger`, `abort_trigger` and `destroy_trigger` blocks give 60 keys and 81 distinct code/key pairs across 77 components. T follows key order in this snapshot. Code 15 joins five technologies with `OR`. Codes 4 and 40 share one technology but require different predecessors. The index does not expand arbitrary named trigger calls or replace the condition tree. `show_in_tech` does not grant eligibility.

| T | Key | Equipment codes |
|---:|---|---|
| 1 | `tech_alien_cloning` | 13, 83 |
| 2 | `tech_alloys_2` | 96 |
| 3 | `tech_amoeba_strike_craft_1` | 51, 78 |
| 4 | `tech_archaeo_lasers` | 53, 81 |
| 5 | `tech_archaeo_mass_drivers` | 54, 82 |
| 6 | `tech_archaeo_overcharger` | 7 |
| 7 | `tech_archaeo_rampart` | 8 |
| 8 | `tech_archaeo_strike_crafts` | 52, 80 |
| 9 | `tech_aura_resonation` | 12, 97 |
| 10 | `tech_btc_1` | 15 |
| 11 | `tech_colossus` | 15 |
| 12 | `tech_command_matrix` | 16 |
| 13 | `tech_cosmogenesis_FE_titan` | 15 |
| 14 | `tech_critter_feeder` | 29, 102 |
| 15 | `tech_dark_matter_detection` | 21 |
| 16 | `tech_detection_array` | 25 |
| 17 | `tech_effective_bureaucracy` | 98 |
| 18 | `tech_energy_torpedoes_1` | 58, 88 |
| 19 | `tech_food_processing_2` | 103 |
| 20 | `tech_galactic_markets` | 104 |
| 21 | `tech_gravity_wells` | 69, 95 |
| 22 | `tech_growth_chamber_1` | 31, 105 |
| 23 | `tech_hive_cluster` | 112 |
| 24 | `tech_housing_2` | 84 |
| 25 | `tech_hydroponics` | 6 |
| 26 | `tech_hyper_drive_2` | 68 |
| 27 | `tech_ideology_projection_1` | 34 |
| 28 | `tech_interstellar_economics` | 75, 113 |
| 29 | `tech_interstellar_fleet_traditions` | 4, 40 |
| 30 | `tech_juggernaut` | 15 |
| 31 | `tech_lasers_1` | 56, 86 |
| 32 | `tech_living_state` | 23 |
| 33 | `tech_luxuries_2` | 99 |
| 34 | `tech_mass_drivers_1` | 57, 87 |
| 35 | `tech_mineral_purification_2` | 107 |
| 36 | `tech_neural_implants` | 111 |
| 37 | `tech_planetary_shield_generator` | 109 |
| 38 | `tech_power_hub_2` | 101 |
| 39 | `tech_psionic_bombers` | 59, 89 |
| 40 | `tech_pyroclastic_resonation` | 44 |
| 41 | `tech_resource_processing_algorithms` | 106 |
| 42 | `tech_scourge_missile_1` | 61, 91 |
| 43 | `tech_secrets_cybrex` | 20 |
| 44 | `tech_secrets_irassian` | 36 |
| 45 | `tech_secrets_yuht` | 76 |
| 46 | `tech_secrets_zroni` | 77 |
| 47 | `tech_sensors_2` | 37 |
| 48 | `tech_sensors_3` | 14 |
| 49 | `tech_solar_panel_network` | 50 |
| 50 | `tech_space_mining_1` | 41 |
| 51 | `tech_space_trading` | 43 |
| 52 | `tech_storm_manipulation` | 64, 65 |
| 53 | `tech_strike_craft_1` | 55, 85 |
| 54 | `tech_swarm_strike_craft_1` | 62, 93 |
| 55 | `tech_swarmer_missiles_1` | 63, 94 |
| 56 | `tech_synchronized_defences` | 24 |
| 57 | `tech_titans` | 15 |
| 58 | `tech_xeno_linguistics` | 45 |
| 59 | `tech_xeno_relations` | 100 |
| 60 | `tech_zro_launcher` | 60, 90 |
