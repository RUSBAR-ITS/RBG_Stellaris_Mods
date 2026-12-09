# Orbital Ring — modules and buildings

## Contents

- [Available modules](#available-modules)
- [Available buildings](#available-buildings)
- [Restrictions and verification](#restrictions-and-verification)
- [Sources](#sources)

[Four-installation overview](README_EN.md) · [Русский](ORBITAL_RING_CATALOG_RU.md)

Vanilla Stellaris **v4.6.1 (25d2)**. Vanilla slot pairs are given as modules / buildings. Tiers I–III provide 2/0, 3/1 and 4/2.

Each row is one ID when its owner, DLC, technology and location requirements are met. The maximum counts copies of that ID. A dash means no construction-script conflict with another object was identified. Conflicts through a required shipyard or opposing owner checks are labeled separately.

## Available modules

| No. | Module ID | English / Russian name | Maximum / scope | Main effects | Mutual exclusions |
| --- | --- | --- | --- | --- | --- |
| 1 | `orbital_ring_habitation` | Habitation Module / Обитаемый модуль | Up to available slots | +1 maximum district on the planet | — |
| 2 | `orbital_ring_shipyard` | Orbital Shipyard / Орбитальная верфь | Up to available slots | +1 parallel shipbuilding order | system — `orbital_ring_beastport` (Орбитальный зверопорт) |
| 3 | `orbital_ring_anchorage` | Orbital Anchorage / Орбитальное стояночное место | Up to available slots | +5 empire naval capacity | — |
| 4 | `orbital_ring_beastport` | Orbital Beastport / Орбитальный зверопорт | Up to available slots | +1 space fauna construction queue, +25 vivarium capacity | system — `orbital_ring_shipyard` (Орбитальная верфь)<br>via required shipyard — `ring_growth_chamber` (Орбитальная камера роста) |
| 5 | `orbital_ring_vivarium_tank` | Orbital Vivarium Tank / Орбитальный резервуар для вивария | Up to available slots | +50 vivarium capacity, +10% growth for fauna in orbit | — |
| 6 | `orbital_ring_laser_battery` | Laser Battery / Лазерная батарея | Up to available slots | 2 × M (lasers), +20% hull and armor | — |
| 7 | `orbital_ring_archaeo_laser_battery` | Ancient Cavitation Battery / Батарея древних обрушителей | Up to available slots | 2 × M (ancient cavitation weapons), +20% hull and armor | — |
| 8 | `orbital_ring_particle_launcher` | Particle Launcher Battery / Батарея лучевых излучателей | Up to available slots | 2 × G (particle launchers), +20% hull and armor | — |
| 9 | `orbital_ring_psionic_torpedo` | Zro Launcher Battery / Батарея пусковых установок на зро | Up to available slots | 2 × G (zro launchers), +20% hull and armor | — |
| 10 | `orbital_ring_mass_driver_battery` | Mass Driver Battery / Батарея ускорителей масс | Up to available slots | 2 × M (mass drivers), +20% hull and armor | — |
| 11 | `orbital_ring_archaeo_mass_driver_battery` | Ancient Macro Batteries / Древние макробатареи | Up to available slots | 2 × M (ancient macro batteries), +20% hull and armor | — |
| 12 | `orbital_ring_swarmer_missile_battery` | Swarmer Missiles / Ракетный рой | Up to available slots | 2 × M (swarmer missiles), +20% hull and armor | — |
| 13 | `orbital_ring_scourge_missile_battery` | Scourge Missile / Ракета напасти | Up to available slots | 2 × G (Scourge missiles), +20% hull and armor | — |
| 14 | `orbital_ring_hangar_bay` | Planetary Defense Hangars / Ангары планетарной обороны | Up to available slots | 1 × H (strike craft), +20% hull and armor | — |
| 15 | `orbital_ring_archaeo_hangar_bay` | Ancient Driller Drones Hangars / Ангары древних дронов-бурильщиков | Up to available slots | 1 × H (ancient driller drones), +20% hull and armor | — |
| 16 | `orbital_ring_psionic_hangar_bay` | Psionic Bomber Hangars / Ангары псионических бомбардировщиков | Up to available slots | 1 × H (psionic bombers), +20% hull and armor | — |
| 17 | `orbital_ring_amoeba_hangar_bay` | Amoeba Flagella Hangars / Ангары жгутиков амёбы | Up to available slots | 1 × H (amoeba flagella), +20% hull and armor | — |
| 18 | `orbital_ring_swarm_hangar_bay` | Swarm Strikers Hangars / Ангары штурмовиков роя | Up to available slots | 1 × H (swarm strikers), +20% hull and armor | — |

## Available buildings

| No. | Building ID | English / Russian name | Maximum / scope | Main effects | Mutual exclusions |
| --- | --- | --- | --- | --- | --- |
| 1 | `ring_minerals_hub` | Low Gravity Mega-Refiners / Фабрики переработки в нулевой гравитации | 1 / installation | +0.5 minerals per 100 miner workforce | — |
| 2 | `ring_energy_hub` | Stratospheric Ionization Elements / Элементы ионизации стратосферы | 1 / installation | +0.5 energy per 100 technician workforce | — |
| 3 | `ring_food_hub` | Climate Optimization Stations / Станции по оптимизации климата | 1 / installation | +0.5 food per 100 farmer workforce | — |
| 4 | `ring_trade_hub` | The Giga-Mall / Торговый гигацентр | 1 / installation | +5% planetary trade from jobs | owner eligibility — `ring_synapse_hub` (Синаптические реле), `ring_maintenance_hub` (Орбитальное техобслуживание) |
| 5 | `ring_bureaucracy_hub` | Orbital Filing System / Орбитальный архив | 1 / installation | +0.5 unity per 100 workforce in bureaucrat-category jobs | owner eligibility — `ring_synapse_hub` (Синаптические реле), `ring_maintenance_hub` (Орбитальное техобслуживание) |
| 6 | `ring_synapse_hub` | Synaptic Relays / Синаптические реле | 1 / installation | +0.5 unity per 100 workforce in synaptic jobs | owner eligibility — `ring_trade_hub` (Торговый гигацентр), `ring_bureaucracy_hub` (Орбитальный архив), `ring_embassy_complex` (Орбитальный посольский комплекс), `ring_slave_processing_facility` (Орбитальный центр подготовки рабов), `ring_maintenance_hub` (Орбитальное техобслуживание) |
| 7 | `ring_maintenance_hub` | Orbital Maintenance Drops / Орбитальное техобслуживание | 1 / installation | +100 amenities per 100 maintenance drones | owner eligibility — `ring_trade_hub` (Торговый гигацентр), `ring_bureaucracy_hub` (Орбитальный архив), `ring_embassy_complex` (Орбитальный посольский комплекс), `ring_slave_processing_facility` (Орбитальный центр подготовки рабов), `ring_synapse_hub` (Синаптические реле) |
| 8 | `ring_consumer_goods_hub` | Orbital Logistics Systems / Орбитальная логистическая система | 1 / installation | Artisans produce 0.5 more consumer goods per 100 workforce for 1 additional mineral or food | — |
| 9 | `ring_alloys_hub` | Alloy Processing Facilities / Предприятия обработки сплавов | 1 / installation | Metallurgists produce 0.5 more alloys per 100 workforce for 2 additional minerals or food | — |
| 10 | `ring_psi_corps` | Orbital Psi Corps / Орбитальный Пси-корпус | 1 / installation | +2 stability, telepath jobs and bonus psionic workforce | planet below the ring — `building_psi_corps` (Пси-корпус) |
| 11 | `ring_orbital_shield_generator` | Orbital Shield Generator / Орбитальный генератор щита | 1 / installation | Ring and platforms gain +25% shield hit points and +25 percentage points of shield hardening | planet below the ring — `building_planetary_shield_generator` (Генератор планетарных щитов)<br>ring blocks planetary construction — `building_ozone_thickener` (Планетарный щитовой полог) |
| 12 | `ring_galactic_stock_exchange` | Orbital Stock Exchange / Орбитальная биржа | 1 / installation | Adds trader jobs and +10% planetary trade from jobs | planet below the ring — `building_galactic_stock_exchange` (Галактическая фондовая биржа) |
| 13 | `ring_embassy_complex` | Orbital Embassy Complex / Орбитальный посольский комплекс | 1 / ring at the empire capital | +2 envoys and additional government jobs on the capital | planet below the ring — `building_embassy` (Посольский комплекс), `building_grand_embassy` (Большой посольский комплекс)<br>owner eligibility — `ring_synapse_hub` (Синаптические реле), `ring_maintenance_hub` (Орбитальное техобслуживание) |
| 14 | `ring_noble_estates` | Noble Estates / Имения знати | 1 / installation | +200 housing and additional ruler or administrative jobs | planet below the ring — `building_noble_estates` (Имения знати) |
| 15 | `ring_slave_processing_facility` | Orbital Slave Processing Hub / Орбитальный центр подготовки рабов | 1 / installation | +10% slave bonus workforce, −25% slave political power. Qualifies the planet to recruit slave armies | planet below the ring — `building_slave_processing` (Блок подготовки рабов)<br>owner eligibility — `ring_synapse_hub` (Синаптические реле), `ring_maintenance_hub` (Орбитальное техобслуживание) |
| 16 | `ring_feeder` | Orbital Garden / Орбитальный сад | 1 / installation | +0.5 food per 100 farmer workforce, attracts grazing fauna to disperse seed pods | — |
| 17 | `ring_growth_chamber` | Orbital Growth Chamber / Орбитальная камера роста | 1 / installation | Docked bioships gain +2 growth progress at +100% orbit upkeep. The upgraded technology adds 2 shipyard capacity | via required shipyard — `orbital_ring_beastport` (Орбитальный зверопорт) |
| 18 | `ring_aura_emitter` | Psionic Projector / Псионический излучатель | 1 / installation | Creates a system psionic aura when auras can manifest | — |
| 19 | `recruitment_office` | Interstellar Recruitment Office / Межзвёздный пункт вербовки | 1 / empire | +1 external leader candidate, +10% leader experience gain, +5% ideological push | — |
| 20 | `crew_quarters` | Crew Quarters / Жилой отсек | 1 / installation | −25% upkeep for ships docked at the station | — |
| 21 | `hydroponics_bay` | Hydroponics Bay / Гидропонный отсек | 1 / installation | +10 food per month | — |
| 22 | `resource_silo` | Resource Silos / Бункеры для ресурсов | 1 / installation | +5,000 empire resource storage, rising to +10,000 with Construction Templates | — |
| 23 | `nebula_refinery` | Nebula Refinery / Фабрика переработки облаков туманности | 1 / installation | Produces 10 monthly minerals in a nebula, plus 1 exotic gas with the extraction technology | — |
| 24 | `naval_logistics_office` | Naval Logistics Office / Бюро корабельной логистики | 1 / installation | +3 naval capacity per anchorage on this installation | — |
| 25 | `black_hole_observatory` | Stellar Observatory / Космическая обсерватория | 1 / installation | Produces research and, in eligible systems, dark matter, rare resources or astral threads. Output depends on the star and technologies | — |
| 26 | `target_uplink_computer` | Target Uplink Computer / Компьютер для связи с целью | 1 / installation | +50% weapon range for the station and its platforms | — |
| 27 | `defense_grid` | Defense-Grid Supercomputer / Суперкомпьютер оборонной сети | 1 / installation | +8 defense platform capacity | — |
| 28 | `communications_jammer` | Communications Jammer / Глушитель связи | 1 / system, including the queue | Enemy ships in the system have −20% speed and −20% disengagement chance | — |
| 29 | `disruption_field` | Disruption Field Generator / Генератор дезинтеграционного поля | 1 / system, including the queue | −20% shield hit points for enemy ships in the system | — |
| 30 | `transit_hub` | Transit Hub / Транзитный узел | 1 / system, including the queue | +200% automatic resettlement chance for unemployed pops on system colonies | — |
| 31 | `command_center` | Command Center / Командный центр | 1 / system, including the queue | +10% fire rate for friendly ships in the system | — |
| 32 | `cordyceptic_reanimation_facility` | Cordyceptic Reanimation Facility / Центр кордицептовой реанимации | 1 / installation | Produces a reanimated fauna fleet every 5 years in eligible fauna systems | — |
| 33 | `dimensional_shrine` | Dimensional Shrine / Межпространственное святилище | 1 / installation | Produces unity in a system with an eligible dimensional feature | — |
| 34 | `reloading_bay` | Reloading Bay / Станция перезарядки | 1 / installation | +25% station fire rate and +2 defense platform capacity | — |
| 35 | `hyperlane_detailer` | Hyperlane Detailer / Проектировщик гиперкоридоров | 1 / installation | +10% ship speed in the system, rising to +15% with Archaeo-Engineers | — |
| 36 | `voidlure_tiyanki` | Voidlure (Tiyanki) / Пустотная приманка для тиянки | 1 / installation | Lures the named fauna species for periodic capture in an eligible system, +25 vivarium capacity | — |
| 37 | `voidlure_space_amoeba` | Voidlure (Space Amoeba) / Пустотная приманка для космических амёб | 1 / installation | Lures the named fauna species for periodic capture in an eligible system, +25 vivarium capacity | — |
| 38 | `voidlure_crystalline_entity` | Voidlure (Crystalline Entity) / Пустотная приманка для кристаллических организмов | 1 / installation | Lures the named fauna species for periodic capture in an eligible system, +25 vivarium capacity | — |
| 39 | `voidlure_voidworm` | Voidlure (Voidworm) / Пустотная приманка для пустотных червей | 1 / installation | Lures the named fauna species for periodic capture in an eligible system, +25 vivarium capacity | — |
| 40 | `voidlure_cutholoid` | Voidlure (Cutholoid) / Пустотная приманка для кутхолоидов | 1 / installation | Lures the named fauna species for periodic capture in an eligible system, +25 vivarium capacity | — |
| 41 | `immigration_bureau` | Immigration Bureau / Иммиграционное бюро | 1 / installation | Attracts pops from known neighbors to your colonies and strengthens border ideology. +10% empire size from pops | — |
| 42 | `dragon_hatchery` | Dragon Hatchery / Драконий инкубатор † | 1 / installation | Enables breeding space dragons | — |
| 43 | `ice_mining_station` | Ice Mining Station / Станция по добыче льда † | 1 / installation | Enables ice harvesting for ocean expansion, +15% system mining station output | — |
| 44 | `offspring_outlook` | Offspring Outlook / Дозор отпрыска † | 1 / installation | Offspring aura boosts speed, evasion, fire rate and accuracy for eligible friendly ships | — |
| 45 | `mercenary_garrison` | Mercenary Garrison / Гарнизон наёмников † | 1 / system, including the queue | +15% friendly ship fire rate in the system, with +5 naval capacity under qualifying resolutions | — |

## Restrictions and verification

- Four rows marked † need an in-game check. For `ice_mining_station`, `offspring_outlook`, `mercenary_garrison`, the visibility check admits rings but the queue checks `has_starbase_size >= starbase_starport`. Test on a tier III ring with the required empire origin, ice source or mercenary agreement as applicable.
- `dragon_hatchery`† requires `starbase_citadel` and a normal `shipyard` or `beastport`. Rings use distinct yard IDs. This independently blocks the order even if the size check passes. All four rows are excluded from the main building count.
- Planetary exclusions refer to the planet below the ring. The orbital shield blocks construction of `building_ozone_thickener` (Планетарный щитовой полог) there. The ring’s own construction check only names the standard planetary shield generator.
- Each defensive battery or hangar adds one further platform slot if the overlord has `holding_orbital_assembly_complex` on the planet.

## Sources

Paths relative to the game installation.

- `common/buildings/21_wilderness_buildings.txt`
- `common/component_templates/00_starbase_building_auras.txt`
- `common/inline_scripts/grand_archive/voidlure.txt`
- `common/pop_jobs/04_gestalt_jobs.txt`
- `common/scripted_triggers/00_scripted_triggers.txt`
- `common/scripted_triggers/01_scripted_triggers_buildings.txt`
- `common/scripted_triggers/10_scripted_triggers_forceofwill.txt`
- `common/starbase_buildings/00_orbital_ring_buildings.txt`
- `common/starbase_buildings/00_starbase_buildings.txt`
- `common/starbase_levels/02_orbital_ring_levels.txt`
- `common/starbase_modules/00_example.txt`
- `common/starbase_modules/00_orbital_ring_modules.txt`
- `common/starbase_modules/01_orbital_ring_weapon_modules.txt`

Names use English `sm_<id>` keys matched to Russian strings in project priority order. Names refer to the construction list. A lure before species contact and a completed Ideological Beacon can display different names.
