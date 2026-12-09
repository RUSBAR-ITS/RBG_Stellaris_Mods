# Waystation — modules and buildings

## Contents

- [Available modules](#available-modules)
- [Available buildings](#available-buildings)
- [Restrictions and verification](#restrictions-and-verification)
- [Sources](#sources)

[Four-installation overview](README_EN.md) · [Русский](WAYSTATION_CATALOG_RU.md)

Vanilla Stellaris **v4.6.1 (25d2)**. Vanilla slot pairs are given as modules / buildings. Tiers I–III provide 2/0, 4/0 and 6/0.

Each row is one ID when its owner, DLC, technology and location requirements are met. The maximum counts copies of that ID. A dash means no construction-script conflict with another object was identified. Conflicts through a required shipyard or opposing owner checks are labeled separately.

## Available modules

| No. | Module ID | English / Russian name | Maximum / scope | Main effects | Mutual exclusions |
| --- | --- | --- | --- | --- | --- |
| 1 | `vivarium_tank` | Vivarium Tank / Резервуар для вивария | Up to available slots | +50 vivarium capacity, +10% growth for fauna in orbit | — |
| 2 | `waystation_energy_module` | Solar Array / Комплекс солнечных батарей | 1 / installation | Collects system energy deposits and adds 500 local energy storage | — |
| 3 | `waystation_mining_module` | Mining Array / Добывающий комплекс | 1 / installation | Collects minerals, food, consumer goods and alloys. Adds 500 storage for each of the first two and 250 for each of the others | — |
| 4 | `waystation_hydroponics_module` | Hydroponics Bay / Гидропонный отсек | 1 / installation | +10 monthly food collection, +500 local food storage | — |
| 5 | `waystation_refinery_module` | Processing Bay / Отсек переработки | 1 / installation | Collects exotic gases, rare crystals and volatile motes, adds 125 local storage for each | — |
| 6 | `waystation_research_module` | Research Observatory / Исследовательская обсерватория | 1 / installation | Collects all three research types and unity, plus special resources from deposits when their requirements are met | — |
| 7 | `waystation_trade_module` | Trade Hub / Торговый узел | 1 / installation | Collects system trade and additional trade from colonies, adds 375 trade storage | — |
| 8 | `waystation_treasure_vault` | Tribute Vault / Хранилище дани | 1 / installation | Collects a share of subject colony production, initially 1%, and adds 500 station storage | — |
| 9 | `waystation_logistics_hub` | Logistics Hub / Логистический центр | 1 / station. Empire cap is 1 + 0.1 × starbase capacity | Enables collection from stockpiles throughout the connected wayline and adds 1 nomadic constructor capacity | — |
| 10 | `waystation_repair_bay` | Repair Bay / Ремонтный отсек | 1 / installation | Enables friendly ship repair and adds 5% shipyard build speed in the network | — |
| 11 | `waystation_resource_silo` | Resource Silos / Бункеры для ресурсов | Disputed¹ | +5,000 local storage, rising to +10,000 with Construction Templates. Also increases national reserves | — |
| 12 | `waystation_nebula_refinery` | Nebula Refinery / Фабрика переработки облаков туманности | 1 / installation | Collects 10 monthly minerals in a nebula and adds exotic gas with the appropriate technology | — |
| 13 | `waystation_observatory` | Stellar Observatory / Космическая обсерватория | 1 / installation | Collects research or special resources depending on star class and technology | — |
| 14 | `waystation_dimensional_shrine` | Dimensional Shrine / Межпространственное святилище | 1 / installation | Collects unity in a system with an eligible dimensional feature | — |
| 15 | `waystation_recruitment_office` | Interstellar Recruitment Office / Межзвёздный пункт вербовки | 1 / empire | +1 external leader candidate and +10% leader experience gain, with −5% leader cost in the network | — |
| 16 | `waystation_aura_emitter` | Psionic Projector / Псионический излучатель | 1 / installation | Creates a system psionic aura and provides a network bonus to envoy attunement | — |
| 17 | `waystation_art_college` | Art College / Колледж искусств | 1 / installation | Collects 10 monthly unity under an Artisan agreement and grants a network tradition-cost discount | — |
| 18 | `waystation_curator_think_tank` | Curator Think Tank / Мозговой центр Кураторов | 1 / installation | Collects 5 monthly research in each of the three fields under a Curator agreement. Network grants +5% to rare technology draw chance and research speed | — |
| 19 | `waystation_trader_proxy_office` | Trader Proxy Office / Офис торговых посредников | 1 / installation | +5 monthly trade collection, −5 percentage points to the market fee | — |
| 20 | `waystation_salvager_workshop` | Salvage Works / Мастерские утилизаторов | 1 / installation | Collects 5 monthly alloys and improves hull repair, armor repair and shipyard build speed in the network | — |
| 21 | `waystation_cybrex_mining_hub` | Cybrex Mining Hub / Добывающий центр Сайбрекса | 1 / installation | +100% system resource collection by the waystation. Archaeo-Engineers adds +25% mining station output in the network | — |
| 22 | `waystation_yuht_detection_array` | Yuht Astronomical Interferometer / Астрономический интерферометр юутов | 1 / installation | +7 sensor range and +14 hyperlane detection range, rising to +10 and +20 with Archaeo-Engineers | — |
| 23 | `waystation_hyperlane_detailer` | Hyperlane Detailer / Проектировщик гиперкоридоров | 1 / installation | +10% ship speed in the system, rising to +15% with Archaeo-Engineers | — |
| 24 | `waystation_pirate_hideout` | Pirate Hideout / Логово пиратов | 1 / installation | Steals 1.5% of colony production, doubled if the owner has a Reaver Stronghold. Adds 1,000 station storage | owner eligibility — `waystation_cloaking` (Генератор маскировочного поля) |
| 25 | `waystation_concealment_field` | Concealment Field / Камуфляжное поле | 1 / installation | Cloaks a pirate station, increases hull by 20% and adds conditional cloaking strength | owner eligibility — `waystation_cloaking` (Генератор маскировочного поля) |
| 26 | `waystation_reaver_stronghold` | Reaver Stronghold / Разбойничья цитадель | 1 / empire | Boosts hull and fire rate, reduces incoming damage, adds a hangar and increases loot from Pirate Hideouts | owner eligibility — `waystation_cloaking` (Генератор маскировочного поля) |
| 27 | `waystation_cloaking` | Cloaking Field Generator / Генератор маскировочного поля | 1 / installation | Equips the waystation with a cloaking generator | owner eligibility — `waystation_pirate_hideout` (Логово пиратов), `waystation_concealment_field` (Камуфляжное поле), `waystation_reaver_stronghold` (Разбойничья цитадель), `waystation_laser_battery` (Лазерная батарея), `waystation_archaeo_laser_battery` (Батарея древних обрушителей), `waystation_mass_driver_battery` (Батарея ускорителей масс), `waystation_archaeo_mass_driver_battery` (Древние макробатареи), `waystation_swarmer_missile_battery` (Ракетный рой), `waystation_particle_launcher` (Батарея лучевых излучателей), `waystation_psionic_torpedo` (Батарея пусковых установок на зро), `waystation_scourge_missile_battery` (Ракета напасти), `waystation_archaeo_hangar_bay` (Ангары древних дронов-бурильщиков), `waystation_psionic_hangar_bay` (Ангары псионических бомбардировщиков), `waystation_amoeba_hangar_bay` (Ангары жгутиков амёбы), `waystation_swarm_hangar_bay` (Ангары штурмовиков роя) |
| 28 | `waystation_nanotech_module` | Nanite Hub / Нанитовый узел | 1 / installation | Creates and grows nanite deposits, collects nanites and adds 500 nanite storage | — |
| 29 | `waystation_pyroclastic_resonator` | Pyroclastic Resonator / Пирокластический резонатор | Up to available slots | Collects 10 monthly energy plus 5 per molten world in the system | — |
| 30 | `waystation_zroni_storm_caster` | Zroni Storm Caster / Создатель бурь зрони | Up to available slots | Creates a persistent Zroni storm in the system | — |
| 31 | `waystation_cordyceptic_reanimation_facility` | Cordyceptic Reanimation Facility / Центр кордицептовой реанимации | 1 / installation | Produces a reanimated fauna fleet every 5 years in eligible fauna systems | — |
| 32 | `waystation_growth_chamber` | Growth Chamber / Камера роста | 1 / installation | Docked bioships gain +2 growth progress at +100% orbit upkeep | — |
| 33 | `waystation_aetherophasic_anchor` | Aetherophasic Anchor / Эфирофазный якорь | 1 / empire | Designates the system as the construction site for the nomads’ Aetherophasic Engine | — |
| 34 | `waystation_gravitational_centrifuge` | Gravitational Centrifuge / Гравитационная центрифуга | Up to available slots | Counts toward the crisis objective for owning Gravitational Centrifuges | — |
| 35 | `waystation_voidlure_tiyanki` | Voidlure (Tiyanki) / Пустотная приманка для тиянки | Up to available slots | Lures the named fauna species for periodic capture in an eligible system, +25 vivarium capacity | — |
| 36 | `waystation_voidlure_space_amoeba` | Voidlure (Space Amoeba) / Пустотная приманка для космических амёб | Up to available slots | Lures the named fauna species for periodic capture in an eligible system, +25 vivarium capacity | — |
| 37 | `waystation_voidlure_crystalline_entity` | Voidlure (Crystalline Entity) / Пустотная приманка для кристаллических организмов | Up to available slots | Lures the named fauna species for periodic capture in an eligible system, +25 vivarium capacity | — |
| 38 | `waystation_voidlure_voidworm` | Voidlure (Voidworm) / Пустотная приманка для пустотных червей | Up to available slots | Lures the named fauna species for periodic capture in an eligible system, +25 vivarium capacity | — |
| 39 | `waystation_voidlure_cutholoid` | Voidlure (Cutholoid) / Пустотная приманка для кутхолоидов | Up to available slots | Lures the named fauna species for periodic capture in an eligible system, +25 vivarium capacity | — |
| 40 | `waystation_ideology_array` | Ideological Array / Идеологическая матрица | 1 / wayline network, including queued modules | Projects a share of the arkships’ combined ideological reach, increasing with the number of waystations in the wayline | — |
| 41 | `waystation_laser_battery` | Laser Battery / Лазерная батарея | Up to available slots | 2 × M (lasers), +10% hull and armor | owner eligibility — `waystation_cloaking` (Генератор маскировочного поля) |
| 42 | `waystation_archaeo_laser_battery` | Ancient Cavitation Battery / Батарея древних обрушителей | Up to available slots | 2 × M (ancient cavitation weapons), +10% hull and armor | owner eligibility — `waystation_cloaking` (Генератор маскировочного поля) |
| 43 | `waystation_mass_driver_battery` | Mass Driver Battery / Батарея ускорителей масс | Up to available slots | 2 × M (mass drivers), +10% hull and armor | owner eligibility — `waystation_cloaking` (Генератор маскировочного поля) |
| 44 | `waystation_archaeo_mass_driver_battery` | Ancient Macro Batteries / Древние макробатареи | Up to available slots | 2 × M (ancient macro batteries), +10% hull and armor | owner eligibility — `waystation_cloaking` (Генератор маскировочного поля) |
| 45 | `waystation_swarmer_missile_battery` | Swarmer Missiles / Ракетный рой | Up to available slots | 2 × M (swarmer missiles), +10% hull and armor | owner eligibility — `waystation_cloaking` (Генератор маскировочного поля) |
| 46 | `waystation_particle_launcher` | Particle Launcher Battery / Батарея лучевых излучателей | Up to available slots | 2 × G (particle launchers), +10% hull and armor | owner eligibility — `waystation_cloaking` (Генератор маскировочного поля) |
| 47 | `waystation_psionic_torpedo` | Zro Launcher Battery / Батарея пусковых установок на зро | Up to available slots | 2 × G (zro launchers), +10% hull and armor | owner eligibility — `waystation_cloaking` (Генератор маскировочного поля) |
| 48 | `waystation_scourge_missile_battery` | Scourge Missile / Ракета напасти | Up to available slots | 2 × G (Scourge missiles), +10% hull and armor | owner eligibility — `waystation_cloaking` (Генератор маскировочного поля) |
| 49 | `waystation_hangar_bay` | Hangar Bays / Ангарные отсеки | Up to available slots | 1 × H (strike craft), +10% hull and armor | — |
| 50 | `waystation_archaeo_hangar_bay` | Ancient Driller Drones Hangars / Ангары древних дронов-бурильщиков | Up to available slots | 1 × H (ancient driller drones), +10% hull and armor | owner eligibility — `waystation_cloaking` (Генератор маскировочного поля) |
| 51 | `waystation_psionic_hangar_bay` | Psionic Bomber Hangars / Ангары псионических бомбардировщиков | Up to available slots | 1 × H (psionic bombers), +10% hull and armor | owner eligibility — `waystation_cloaking` (Генератор маскировочного поля) |
| 52 | `waystation_amoeba_hangar_bay` | Amoeba Flagella Hangars / Ангары жгутиков амёбы | Up to available slots | 1 × H (amoeba flagella), +10% hull and armor | owner eligibility — `waystation_cloaking` (Генератор маскировочного поля) |
| 53 | `waystation_swarm_hangar_bay` | Swarm Strikers Hangars / Ангары штурмовиков роя | Up to available slots | 1 × H (swarm strikers), +10% hull and armor | owner eligibility — `waystation_cloaking` (Генератор маскировочного поля) |

## Available buildings

All three tiers have zero building slots. The silo, repair bay and similar installations are listed above as modules.

| No. | Building ID | English / Russian name | Maximum / scope | Main effects | Mutual exclusions |
| --- | --- | --- | --- | --- | --- |

## Restrictions and verification

- ¹ `waystation_resource_silo` declares two consecutive `starbase_limit` blocks with `base = 1` and `base = -1`. The vanilla format documentation says a negative base is ignored. Test by ordering a second copy with one silo installed and a free slot.
- The Logistics Hub formula uses the owner’s starbase capacity and is shown before engine rounding. The Ideological Array checks the whole wayline, including the queues of its other stations.
- The defensive-module gate accepts owners with `civic_void_reavers` or `sacred_path_embrace_chaos`. The standard cloaking generator requires the reverse condition. Standard Hangar Bays also admit Flight Schools and can therefore coexist with the generator. With the embrace-chaos flag, weapons sections gain another +10% hull and armor and +5% damage and fire rate for their weapon class.
- Collection feeds the waystation’s local stockpile. Network bonuses, technologies and the chosen nomad path can change the final output.

## Sources

Paths relative to the game installation.

- `common/inline_scripts/grand_archive/waystation_voidlure.txt`
- `common/scripted_triggers/00_scripted_triggers.txt`
- `common/scripted_triggers/09_scripted_triggers_nomads.txt`
- `common/starbase_levels/05_waystation_levels.txt`
- `common/starbase_modules/00_example.txt`
- `common/starbase_modules/00_starbase_modules.txt`
- `common/starbase_modules/00_waystation_modules.txt`
- `common/starbase_modules/01_waystation_weapon_modules.txt`

Names use English `sm_<id>` keys matched to Russian strings in project priority order. Names refer to the construction list. A lure before species contact and a completed Ideological Beacon can display different names.
