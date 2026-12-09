# Starbase — modules and buildings

## Contents

- [Available modules](#available-modules)
- [Available buildings](#available-buildings)
- [Restrictions and verification](#restrictions-and-verification)
- [Sources](#sources)

[Four-installation overview](README_EN.md) · [Русский](STARBASE_CATALOG_RU.md)

Vanilla Stellaris **v4.6.1 (25d2)**. Vanilla slot pairs are given as modules / buildings. Outpost 0/0, Starport 2/1, then 4/2, 6/3 and 6/4.

Each row is one ID when its owner, DLC, technology and location requirements are met. The maximum counts copies of that ID. A dash means no construction-script conflict with another object was identified. Conflicts through a required shipyard or opposing owner checks are labeled separately.

## Available modules

| No. | Module ID | English / Russian name | Maximum / scope | Main effects | Mutual exclusions |
| --- | --- | --- | --- | --- | --- |
| 1 | `shipyard` | Shipyard / Верфь | Up to available slots | +1 parallel shipbuilding order | system — `beastport` (Зверопорт) |
| 2 | `anchorage` | Anchorage / Стояночное место | Up to available slots | +5 empire naval capacity | — |
| 3 | `solar_panel_network` | Solar Panel Network / Сеть солнечных панелей | Up to available slots | Produces 6 energy credits per month | owner eligibility — `astromining_bay` (Комплекс астродобычи), `astromining_hub` (Центр астродобычи) |
| 4 | `trading_hub` | Trade Hub / Торговый узел | Up to available slots | +8 monthly trade, another +4 with an Offworld Trading Company and +2 with a Hyperlane Registrar | — |
| 5 | `detection_array` | Detection Array / Комплекс обнаружения | Up to available slots | +1 cloaking detection strength | station — `dark_matter_listening_post` (Станция слежения на тёмной материи) |
| 6 | `archaeo_rampart` | Ancient Rampart / Древний бастион | Up to available slots | Reinforces the base’s hull and armor and adds at least 2 defense platform slots | — |
| 7 | `astromining_bay` | Astro-Mining Bay / Комплекс астродобычи | Up to available slots | +5 monthly energy, +15% mining station output in the system | owner eligibility — `solar_panel_network` (Сеть солнечных панелей) |
| 8 | `beastport` | Beastport / Зверопорт | Up to available slots | +1 space fauna construction queue, +25 vivarium capacity | system — `shipyard` (Верфь)<br>via required shipyard — `capital_yards` (Сборочная верфь флагманских кораблей), `irassian_naval_yards` (Ирассианские верфи), `growth_chamber` (Камера роста), `fleet_academy` (Академия космофлота) |
| 9 | `vivarium_tank` | Vivarium Tank / Резервуар для вивария | Up to available slots | +50 vivarium capacity, +10% growth for fauna in orbit | — |
| 10 | `starbase_laser_battery` | Laser Battery / Лазерная батарея | Up to available slots | 2 × M (lasers), +10% hull and armor | — |
| 11 | `starbase_archaeo_laser_battery` | Ancient Cavitation Battery / Батарея древних обрушителей | Up to available slots | 2 × M (ancient cavitation weapons), +10% hull and armor | — |
| 12 | `starbase_particle_launcher` | Particle Launcher Battery / Батарея лучевых излучателей | Up to available slots | 2 × G (particle launchers), +10% hull and armor | — |
| 13 | `starbase_psionic_torpedo` | Zro Launcher Battery / Батарея пусковых установок на зро | Up to available slots | 2 × G (zro launchers), +10% hull and armor | — |
| 14 | `starbase_mass_driver_battery` | Mass Driver Battery / Батарея ускорителей масс | Up to available slots | 2 × M (mass drivers), +10% hull and armor | — |
| 15 | `starbase_archaeo_mass_driver_battery` | Ancient Macro Batteries / Древние макробатареи | Up to available slots | 2 × M (ancient macro batteries), +10% hull and armor | — |
| 16 | `starbase_swarmer_missile_battery` | Swarmer Missiles / Ракетный рой | Up to available slots | 2 × M (swarmer missiles), +10% hull and armor | — |
| 17 | `starbase_scourge_missile_battery` | Scourge Missile / Ракета напасти | Up to available slots | 2 × G (Scourge missiles), +10% hull and armor | — |
| 18 | `starbase_hangar_bay` | Hangar Bays / Ангарные отсеки | Up to available slots | 1 × H (strike craft), +10% hull and armor | — |
| 19 | `starbase_archaeo_hangar_bay` | Ancient Driller Drones Hangars / Ангары древних дронов-бурильщиков | Up to available slots | 1 × H (ancient driller drones), +10% hull and armor | — |
| 20 | `starbase_psionic_hangar_bay` | Psionic Bomber Hangars / Ангары псионических бомбардировщиков | Up to available slots | 1 × H (psionic bombers), +10% hull and armor | — |
| 21 | `starbase_amoeba_hangar_bay` | Amoeba Flagella Hangars / Ангары жгутиков амёбы | Up to available slots | 1 × H (amoeba flagella), +10% hull and armor | — |
| 22 | `starbase_swarm_hangar_bay` | Swarm Strikers Hangars / Ангары штурмовиков роя | Up to available slots | 1 × H (swarm strikers), +10% hull and armor | — |

## Available buildings

| No. | Building ID | English / Russian name | Maximum / scope | Main effects | Mutual exclusions |
| --- | --- | --- | --- | --- | --- |
| 1 | `recruitment_office` | Interstellar Recruitment Office / Межзвёздный пункт вербовки | 1 / empire | +1 external leader candidate, +10% leader experience gain, +5% ideological push | — |
| 2 | `crew_quarters` | Crew Quarters / Жилой отсек | 1 / installation | −25% upkeep for ships docked at the station | — |
| 3 | `hydroponics_bay` | Hydroponics Bay / Гидропонный отсек | 1 / installation | +10 food per month | — |
| 4 | `resource_silo` | Resource Silos / Бункеры для ресурсов | 1 / installation | +5,000 empire resource storage, rising to +10,000 with Construction Templates | — |
| 5 | `nebula_refinery` | Nebula Refinery / Фабрика переработки облаков туманности | 1 / installation | Produces 10 monthly minerals in a nebula, plus 1 exotic gas with the extraction technology | — |
| 6 | `listening_post` | Listening Post / Станция слежения | 1 / installation | +2 sensor range, +4 hyperlane detection range | station — `dark_matter_listening_post` (Станция слежения на тёмной материи) |
| 7 | `offworld_trading_company` | Offworld Trading Company / Космическая торговая компания | 1 / installation | +4 trade per local Trade Hub, +5% ideological push | — |
| 8 | `fleet_academy` | Fleet Academy / Академия космофлота | 1 / installation | Ships built here start with 100 additional experience | via required shipyard — `beastport` (Зверопорт) |
| 9 | `naval_logistics_office` | Naval Logistics Office / Бюро корабельной логистики | 1 / installation | +3 naval capacity per anchorage on this installation | — |
| 10 | `capital_yards` | Capital Assembly Yards / Сборочная верфь флагманских кораблей | 1 / installation | Enables capital ship construction and adds 2 shipyard capacity | via required shipyard — `beastport` (Зверопорт) |
| 11 | `black_hole_observatory` | Stellar Observatory / Космическая обсерватория | 1 / installation | Produces research and, in eligible systems, dark matter, rare resources or astral threads. Output depends on the star and technologies | — |
| 12 | `target_uplink_computer` | Target Uplink Computer / Компьютер для связи с целью | 1 / installation | +50% weapon range for the station and its platforms | — |
| 13 | `defense_grid` | Defense-Grid Supercomputer / Суперкомпьютер оборонной сети | 1 / installation | +8 defense platform capacity | — |
| 14 | `deep_space_black_site` | Deep Space Black Site / Секретный объект в дальнем космосе | 1 / installation | +1 monthly unity, +2 stability and +25% governing ethics attraction on system colonies | — |
| 15 | `curator_think_tank` | Curator Think Tank / Мозговой центр Кураторов | 1 / installation | +5 monthly physics, society and engineering research each before conditional bonuses | — |
| 16 | `art_college` | Art College / Колледж искусств | 1 / installation | +10 monthly unity before conditional bonuses | — |
| 17 | `salvager_workshop` | Salvage Works / Мастерские утилизаторов | 1 / installation | +5 monthly alloys, −20% docked upkeep, +30% hull and armor repair | — |
| 18 | `shroud_beacon` | Shroud Beacon / Маяк Покрова | 1 / station. One tunnel within the owner’s borders | Opens a system tunnel to the Shroudwalkers | — |
| 19 | `cybrex_mining_hub` | Cybrex Mining Hub / Добывающий центр Сайбрекса | 1 / installation | Increases system mining station output by 100% or 150% depending on archaeoengineering bonuses | — |
| 20 | `irassian_naval_yards` | Irassian Naval Yards / Ирассианские верфи | 1 / installation | +1 capacity per local Shipyard, +20% or +30% ship build speed | via required shipyard — `beastport` (Зверопорт) |
| 21 | `yuht_detection_array` | Yuht Astronomical Interferometer / Астрономический интерферометр юутов | 1 / installation | +7 sensor range and +14 hyperlane detection range, rising to +10 and +20 with Archaeo-Engineers | — |
| 22 | `zroni_storm_caster` | Zroni Storm Caster / Создатель бурь зрони | 1 / installation | Creates a persistent Zroni storm in the system | — |
| 23 | `archaeo_overcharger` | Ancient Shield Overcharger / Древний усилитель щита | 1 / installation | Boosts station and platform shields and shield hardening. Platforms also gain shield regeneration | — |
| 24 | `feeder` | Starseed Garden / Звёздный сад | 1 / installation | +5 monthly food, attracts grazing space fauna to disperse seed pods | — |
| 25 | `astromining_hub` | Astro-Mining Hub / Центр астродобычи | 1 / installation | Each local Astro-Mining Bay adds another +10% system mining station output | owner eligibility — `solar_panel_network` (Сеть солнечных панелей) |
| 26 | `nanite_harvester` | Nanite Harvester / Сборщик нанитов | 1 / installation | Creates nanite deposits on eligible system bodies and starts their subsequent growth | — |
| 27 | `communications_jammer` | Communications Jammer / Глушитель связи | 1 / system, including the queue | Enemy ships in the system have −20% speed and −20% disengagement chance | — |
| 28 | `disruption_field` | Disruption Field Generator / Генератор дезинтеграционного поля | 1 / system, including the queue | −20% shield hit points for enemy ships in the system | — |
| 29 | `warp_fluctuator` | Hyperlane Registrar / Регистратор гиперкоридоров | 1 / installation | −20% friendly FTL windup and cooldown, +20% disengagement chance. +2 trade per Trade Hub | — |
| 30 | `transit_hub` | Transit Hub / Транзитный узел | 1 / system, including the queue | +200% automatic resettlement chance for unemployed pops on system colonies | — |
| 31 | `command_center` | Command Center / Командный центр | 1 / system, including the queue | +10% fire rate for friendly ships in the system | — |
| 32 | `trader_proxy_office` | Trader Proxy Office / Офис торговых посредников | 1 / installation | +5 monthly trade, −5 percentage points to the market fee | — |
| 33 | `dragon_hatchery` | Dragon Hatchery / Драконий инкубатор | 1 / installation | Enables breeding space dragons | — |
| 34 | `ice_mining_station` | Ice Mining Station / Станция по добыче льда | 1 / installation | Enables ice harvesting for ocean expansion, +15% system mining station output | — |
| 35 | `offspring_outlook` | Offspring Outlook / Дозор отпрыска | 1 / installation | Offspring aura boosts speed, evasion, fire rate and accuracy for eligible friendly ships | — |
| 36 | `mercenary_garrison` | Mercenary Garrison / Гарнизон наёмников | 1 / system, including the queue | +15% friendly ship fire rate in the system, with +5 naval capacity under qualifying resolutions | — |
| 37 | `cordyceptic_reanimation_facility` | Cordyceptic Reanimation Facility / Центр кордицептовой реанимации | 1 / installation | Produces a reanimated fauna fleet every 5 years in eligible fauna systems | — |
| 38 | `dark_matter_detector` | Dark Matter Resonance Chamber / Резонатор на тёмной материи | 1 / installation | +1 detection strength per three Detection Arrays on the base | station — `dark_matter_listening_post` (Станция слежения на тёмной материи) |
| 39 | `dark_matter_listening_post` | Dark Matter Listening Post / Станция слежения на тёмной материи | 1 / installation | Fallen empires only. +6 cloaking detection, +2 sensor range, +4 hyperlane detection range | station — `listening_post` (Станция слежения), `detection_array` (Комплекс обнаружения), `dark_matter_detector` (Резонатор на тёмной материи) |
| 40 | `dimensional_shrine` | Dimensional Shrine / Межпространственное святилище | 1 / installation | Produces unity in a system with an eligible dimensional feature | — |
| 41 | `reloading_bay` | Reloading Bay / Станция перезарядки | 1 / installation | +25% station fire rate and +2 defense platform capacity | — |
| 42 | `growth_chamber` | Growth Chamber / Камера роста | 1 / installation | Docked bioships gain +2 growth progress at +100% orbit upkeep. The upgraded technology adds 2 shipyard capacity | via required shipyard — `beastport` (Зверопорт) |
| 43 | `storm_attraction_computer` | Storm Attraction Array / Система притяжения бури | 1 / installation | Generates a cosmic storm attraction field with +0.8 field strength | system — `storm_repelling_computer` (Батарея отражения бурь), `building_storm_repellent_center` (Центр отражения бурь), `building_advanced_storm_repellent_center` (Улучшенный центр отражения бурь) |
| 44 | `storm_repelling_computer` | Storm Repulsion Array / Батарея отражения бурь | 1 / installation | Generates a cosmic storm repulsion field with +0.8 field strength | system — `storm_attraction_computer` (Система притяжения бури), `building_storm_attraction_center` (Центр притяжения бурь), `building_advanced_storm_attraction_center` (Улучшенный центр притяжения бурь) |
| 45 | `hyperlane_detailer` | Hyperlane Detailer / Проектировщик гиперкоридоров | 1 / installation | +10% ship speed in the system, rising to +15% with Archaeo-Engineers | — |
| 46 | `voidlure_tiyanki` | Voidlure (Tiyanki) / Пустотная приманка для тиянки | 1 / installation | Lures the named fauna species for periodic capture in an eligible system, +25 vivarium capacity | — |
| 47 | `voidlure_space_amoeba` | Voidlure (Space Amoeba) / Пустотная приманка для космических амёб | 1 / installation | Lures the named fauna species for periodic capture in an eligible system, +25 vivarium capacity | — |
| 48 | `voidlure_crystalline_entity` | Voidlure (Crystalline Entity) / Пустотная приманка для кристаллических организмов | 1 / installation | Lures the named fauna species for periodic capture in an eligible system, +25 vivarium capacity | — |
| 49 | `voidlure_voidworm` | Voidlure (Voidworm) / Пустотная приманка для пустотных червей | 1 / installation | Lures the named fauna species for periodic capture in an eligible system, +25 vivarium capacity | — |
| 50 | `voidlure_cutholoid` | Voidlure (Cutholoid) / Пустотная приманка для кутхолоидов | 1 / installation | Lures the named fauna species for periodic capture in an eligible system, +25 vivarium capacity | — |
| 51 | `pyroclastic_resonator` | Pyroclastic Resonator / Пирокластический резонатор | 1 / installation | +10 monthly energy plus 5 per molten world in the system | — |
| 52 | `aura_emitter` | Psionic Projector / Псионический излучатель | 1 / installation | Creates a system psionic aura when auras can manifest | — |
| 53 | `gravitational_centrifuge` | Gravitational Centrifuge / Гравитационная центрифуга | 1 / installation | Counts toward the crisis objective for owning Gravitational Centrifuges | — |
| 54 | `immigration_bureau` | Immigration Bureau / Иммиграционное бюро | 1 / installation | Attracts pops from known neighbors to your colonies and strengthens border ideology. +10% empire size from pops | — |
| 55 | `ideology_beacon` | Ideological Beacon / Идеологический маяк | 1 / installation | Projects ideology, +25% ideological push and +1 monthly unity | — |

## Restrictions and verification

- The shipyard check covers the system and includes queued orders. The Fleet Academy, Capital Assembly Yards, Irassian Naval Yards and Growth Chamber require a conventional Shipyard, so they cannot be ordered with a Beastport. A Dragon Hatchery accepts either yard.
- A Shroud Beacon can be rebuilt in the system that already contains its tunnel. The Dark Matter Listening Post requires an owner matching `is_fallen_empire`.

## Sources

Paths relative to the game installation.

- `common/component_templates/00_starbase_building_auras.txt`
- `common/inline_scripts/grand_archive/voidlure.txt`
- `common/scripted_triggers/00_scripted_triggers.txt`
- `common/scripted_triggers/10_scripted_triggers_forceofwill.txt`
- `common/starbase_buildings/00_starbase_buildings.txt`
- `common/starbase_levels/00_starbase_levels.txt`
- `common/starbase_modules/00_example.txt`
- `common/starbase_modules/00_starbase_modules.txt`
- `common/starbase_modules/01_starbase_weapon_modules.txt`

Names use English `sm_<id>` keys matched to Russian strings in project priority order. Names refer to the construction list. A lure before species contact and a completed Ideological Beacon can display different names.
