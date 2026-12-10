# Затронутые ванильные файлы и объекты PIF MZBS

## Оглавление

- [Число вторичных зон](#число-вторичных-зон)
- [Вместимость правительственной зоны](#вместимость-правительственной-зоны)
- [Вместимость вторичных зон основного района](#вместимость-вторичных-зон-основного-района)
- [Вместимость ресурсных и специализированных зон](#вместимость-ресурсных-и-специализированных-зон)

## Число вторичных зон

MZBS 2.1.0 для Stellaris `v4.6.2` задаёт последовательность слотов через файлы PIF `common/inline_scripts/pif/districts/<district>/zone_slots.txt`. Каждый пресет сохраняет исходные слоты района и добавляет копии его последнего вторичного слота. Ниже приведены пути к исходным определениям районов в ванили.

**`common/districts/00_special_districts.txt`** (1)

- `district_mindlink`

**`common/districts/00_urban_districts.txt`** (8)

- `district_battle_thrall`
- `district_city`
- `district_hive`
- `district_nexus`
- `district_prison`
- `district_prison_industrial`
- `district_resort`
- `district_slave`

**`common/districts/01_arcology_districts.txt`** (2)

- `district_arcology_housing`
- `district_arcology_leisure`

**`common/districts/03_habitat_districts.txt`** (1)

- `district_hab_housing`

**`common/districts/04_ringworld_districts.txt`** (3)

- `district_rw_city`
- `district_rw_hive`
- `district_rw_nexus`

**`common/districts/05_wilderness_districts.txt`** (1)

- `district_craglands`

**`common/districts/07_ark_districts.txt`** (1)

- `district_ark_city`

## Вместимость правительственной зоны

Пресеты меняют поле `max_buildings` перечисленных зон через переменные PIF 2.1.0. Значения активной конфигурации приведены в файле пресета. [Активный пресет](../../PIF_MZBS/common/scripted_variables/000_piz_01_government_zone_capacity_variables.txt)

**`common/zones/00_zones.txt`** (1)

- `zone_default`

## Вместимость вторичных зон основного района

Пресеты меняют поле `max_buildings` перечисленных зон через переменные PIF 2.1.0. Значения активной конфигурации приведены в файле пресета. [Активный пресет](../../PIF_MZBS/common/scripted_variables/000_piz_02_main_secondary_zone_capacity_variables.txt)

**`common/zones/00_zones.txt`** (16)

- `zone_factory`
- `zone_fortress`
- `zone_foundry`
- `zone_industrial`
- `zone_research`
- `zone_research_engineering`
- `zone_research_physics`
- `zone_research_society`
- `zone_research_unity`
- `zone_resort`
- `zone_resort_entertainment`
- `zone_trade`
- `zone_unity`
- `zone_unity_bio_trophy`
- `zone_unity_spiritualist`
- `zone_urban`

**`common/zones/01_habitat_zones.txt`** (2)

- `zone_habitat_knights`
- `zone_habitat_research_unity`

**`common/zones/02_special_zones.txt`** (1)

- `zone_central_spire`

**`common/zones/03_wilderness_zones.txt`** (7)

- `zone_fortress_wilderness`
- `zone_foundry_wilderness`
- `zone_research_unity_wilderness`
- `zone_research_wilderness`
- `zone_trade_wilderness`
- `zone_unity_wilderness`
- `zone_urban_wilderness`

**`common/zones/05_arkship_zones.txt`** (9)

- `zone_ark_forever_cruise_city_crew`
- `zone_ark_forever_cruise_city_mixed`
- `zone_ark_forever_cruise_city_passenger`
- `zone_ark_foundry`
- `zone_ark_industrial`
- `zone_ark_knights`
- `zone_ark_research_unity`
- `zone_ark_research_unity_gestalt`
- `zone_ark_sacred_path_pilgrims`

## Вместимость ресурсных и специализированных зон

Пресеты меняют поле `max_buildings` перечисленных зон через переменные PIF 2.1.0. Значения активной конфигурации приведены в файле пресета. [Активный пресет](../../PIF_MZBS/common/scripted_variables/000_piz_03_resource_zone_capacity_variables.txt)

**`common/zones/00_zones.txt`** (14)

- `zone_agrarian_anglers`
- `zone_agrarian_urban`
- `zone_anglers`
- `zone_betharian`
- `zone_energy`
- `zone_exotic_gases`
- `zone_exotic_gases_volcanic`
- `zone_food`
- `zone_minerals`
- `zone_minerals_physics`
- `zone_rare_crystals`
- `zone_rural_fortress`
- `zone_subterranean_urban`
- `zone_volatile_motes`

**`common/zones/01_habitat_zones.txt`** (5)

- `zone_habitat_exotic_gases`
- `zone_habitat_hydroponics`
- `zone_habitat_rare_crystals`
- `zone_habitat_research`
- `zone_habitat_volatile_motes`

**`common/zones/03_wilderness_zones.txt`** (4)

- `zone_energy_wilderness`
- `zone_food_wilderness`
- `zone_minerals_wilderness`
- `zone_rural_fortress_wilderness`

**`common/zones/04_secondary_zones.txt`** (61)

- `zone_betharian_hive`
- `zone_betharian_nexus`
- `zone_energy_hive`
- `zone_energy_nexus`
- `zone_energy_ring_world`
- `zone_exotic_gases_hive`
- `zone_exotic_gases_nexus`
- `zone_factory_arcology`
- `zone_factory_hive`
- `zone_factory_nexus`
- `zone_factory_ring_world`
- `zone_food_hive`
- `zone_food_ring_world`
- `zone_fortress_arcology`
- `zone_fortress_hive`
- `zone_fortress_nexus`
- `zone_fortress_ring_world`
- `zone_foundry_arcology`
- `zone_foundry_hive`
- `zone_foundry_nexus`
- `zone_foundry_ring_world`
- `zone_industrial_arcology`
- `zone_industrial_hive`
- `zone_industrial_nexus`
- `zone_industrial_ring_world`
- `zone_minerals_hive`
- `zone_minerals_nexus`
- `zone_rare_crystals_hive`
- `zone_rare_crystals_nexus`
- `zone_research_arcology`
- `zone_research_engineering_arcology`
- `zone_research_engineering_hive`
- `zone_research_engineering_nexus`
- `zone_research_engineering_ring_world`
- `zone_research_hive`
- `zone_research_nexus`
- `zone_research_physics_arcology`
- `zone_research_physics_hive`
- `zone_research_physics_nexus`
- `zone_research_physics_ring_world`
- `zone_research_ring_world`
- `zone_research_society_arcology`
- `zone_research_society_hive`
- `zone_research_society_nexus`
- `zone_research_society_ring_world`
- `zone_trade_arcology`
- `zone_trade_hive`
- `zone_trade_nexus`
- `zone_trade_ring_world`
- `zone_unity_arcology`
- `zone_unity_bio_trophy_arcology`
- `zone_unity_bio_trophy_nexus`
- `zone_unity_bio_trophy_ring_world`
- `zone_unity_hive`
- `zone_unity_nexus`
- `zone_unity_ring_world`
- `zone_unity_spiritualist_arcology`
- `zone_unity_spiritualist_nexus`
- `zone_unity_spiritualist_ring_world`
- `zone_volatile_motes_hive`
- `zone_volatile_motes_nexus`

**`common/zones/05_arkship_zones.txt`** (17)

- `zone_ark_ammunition_lines`
- `zone_ark_engine_bypass`
- `zone_ark_farm_society`
- `zone_ark_flight_decks`
- `zone_ark_food`
- `zone_ark_forever_cruise_crew`
- `zone_ark_forever_cruise_engineering`
- `zone_ark_forever_cruise_passenger`
- `zone_ark_harvest`
- `zone_ark_laser_capacitors`
- `zone_ark_military_eco`
- `zone_ark_military_engineering`
- `zone_ark_missile_silos`
- `zone_ark_reactor_physics`
- `zone_ark_shield_overloader`
- `zone_ark_shipwright`
- `zone_ark_waystation_trade`
