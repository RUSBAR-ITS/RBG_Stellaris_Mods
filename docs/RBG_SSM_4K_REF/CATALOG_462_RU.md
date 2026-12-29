# REF — контрольный каталог Stellaris 4.6.2

## Оглавление

- [Границы снимка](#границы-снимка)
- [Категории оснащения](#категории-оснащения)
- [Оснащение](#оснащение)
- [Технологии](#технологии)

[English](CATALOG_462_EN.md) · **Утверждено 29.12.2026 в составе [сводного ТЗ](TZ_EDITOR_LAYOUT_RU.md)** · Stellaris `v4.6.*`

## Границы снимка

Срез `Corona Borealis v4.6.2 (9281)` для проверки [правил генерации](TZ_GENERATION_RU.md). Источники — установленные ванильные файлы, разобранные общим парсером через [equipment.py](../../Instruments/RBG_SSM/equipment.py) и [defense.py](../../Instruments/RBG_SSM/defense.py). Таблица фиксирует контрольный результат. Генератор читает игровые источники заново, без чтения Markdown. Проекты игрока и их цены появляются только в партии.

Из 251 определения получены 113 кодов. `S` — база (22 модуля и 55 сооружений), `R` — кольцо (18 и 45), `D` — дальняя цитадель (0 и 18). Это кандидаты до проверки видимости. Общий код входит в несколько столбцов отбора. В колонке «Вид/цена» слева тип ячейки, справа категория стоимости после разрешения родителя. `M` — модуль, `B` — сооружение. См. код 97.

- Цена и срок относятся к единице. † У кода 64 кристаллы нужны при наличии владельца без `origin_storm_chasers`. ‡ Для тринадцати модулей кольца добавка действует при наличии на планете `holding_orbital_assembly_complex` сюзерена владельца. Учитывать установленное количество.
- «До» — первые аргументы ванильного `starbase_buildable_is_in_queue_before` в `possible`, приведённые к кодам. Для 28 дополнительно допускается 13 выше по правилам SSM. Для 40 учитывать доступный типу станции вариант. `F` отмечает наличие `on_finished`. Код 45 имеет `empire_limit = 1`. Коды 70–74 имеют по два варианта имени и значка.
- `T` — номера из обратного указателя ниже. Прочерк означает отсутствие прямой ссылки в перечисленных ниже блоках. Прочие условия остаются в силе.

## Категории оснащения

Верхнеуровневая `category` после раскрытия `inline_script` даёт одну группу для каждого из 113 ключей. У всех семи групп есть подпись на обоих языках. Источник ключей — `localisation/english/nomads_1_l_english.yml`, строки 2127–2140. Русские подписи сверены по `Localisation_Base/1-Prio_Russian_Localization_Fix_RE/russian/nomads_1_l_russian.yml`. В интерфейсе использовать ссылки на эти ключи. В обеих языковых версиях таблицы разделов и коды внутри ячеек следуют [заданному в каталоге порядку](TZ_EDITOR_LAYOUT_RU.md#порядок-списков). Для каждой колонки читать коды слева направо и сверху вниз. При отборе для конкретного типа станции пропустить неподходящие коды.

| Категория | Подпись | Коды модулей | Коды сооружений | Всего |
|---|---|---|---|---:|
| `sm_enclave_cat` | Анклавы | — | 38, 9, 48, 49, 19, 67 | 6 |
| `sm_aura_cat` | Излучатели ауры | — | 27, 17, 42, 16, 75 | 5 |
| `sm_defense_cat` | Оборона | 55, 52, 80, 51, 78, 85, 59, 89, 62, 93, 53, 81, 58, 88, 60, 90, 57, 87, 54, 82, 8, 61, 91, 56, 86, 63, 94 | 7, 66, 109, 77, 46, 24 | 33 |
| `sm_colony_cat` | Поддержка колонии | 84 | 108, 35, 34, 104, 99, 106, 98, 100, 110, 111, 96, 23, 112, 103, 113, 68, 107, 101 | 19 |
| `sm_utility_cat` | Системы | 25 | 76, 65, 30, 29, 45, 102, 32, 12, 97, 72, 70, 71, 74, 73, 21, 64, 37, 22 | 19 |
| `sm_naval_support_cat` | Флотская поддержка | 1, 13, 92, 79, 83, 95, 69, 2 | 4, 40, 28, 5, 36, 31, 105, 15, 18 | 17 |
| `sm_economy_cat` | Экономическая поддержка | 10, 50, 3 | 47, 6, 20, 14, 43, 26, 44, 39, 33, 41, 11 | 14 |

Пять ключей встречаются у обоих видов оснащения. У `sm_aura_cat` и `sm_enclave_cat` есть только сооружения. Единственный модуль `sm_colony_cat` — `orbital_ring_habitation` (C=84), поэтому раздела «Поддержка колонии» у модулей обычной базы нет. У `sm_naval_support_cat` на базе есть и модули (например, `shipyard`), и сооружения (`fleet_academy`). У каждой колонки свой заголовок раздела.

Число кандидатов до проверки `potential` для конкретной станции. В каждой паре слева модули, справа сооружения. Один код может подходить нескольким типам станций.

| Раздел | База | Кольцо | Дальняя цитадель |
|---|---:|---:|---:|
| Анклавы | 0 / 6 | 0 / 1 | 0 / 1 |
| Излучатели ауры | 0 / 5 | 0 / 4 | 0 / 0 |
| Оборона | 14 / 5 | 13 / 4 | 0 / 4 |
| Поддержка колонии | 0 / 4 | 1 / 16 | 0 / 3 |
| Системы | 1 / 16 | 0 / 9 | 0 / 7 |
| Флотская поддержка | 4 / 8 | 4 / 5 | 0 / 1 |
| Экономическая поддержка | 3 / 11 | 0 / 6 | 0 / 2 |
| **Всего компонентов** | **22 / 55** | **18 / 45** | **0 / 18** |
| **Непустых разделов** | **4 / 7** | **3 / 7** | **0 / 6** |

У 113 компонентов 118 вариантов подписи. Коды 70…74 упорядочены по полным русским названиям. Общая краткая подпись не меняет последовательность [72, 70, 71, 74, 73]. Для C=34 (`sm_ideology_beacon_built`) позицию внутри группы однозначно задаёт начало имени «Маяк». В игре сохранить подстановку идеологии. Для C=34 и C=35 (`sm_immigration_bureau`) в проверенном срезе `Localisation_Base` нет ключей названия. Для контрольного расчёта использованы одноимённые ключи русской локализации установленной игры.

У C=61 и C=91 вложенная ссылка ведёт к `$SCOURGE_MISSILE_1$`. В ванильной игре это «Карающая ракета», в базе исправлений — «Ракета напасти». В каталоге для ванильной игры C=61 предшествует C=56, а C=91 предшествует C=86. Обе пары находятся в группе `sm_defense_cat`. При смене языка или подмене перевода в игре записанный порядок остаётся прежним.

## Оснащение

| Код | Ключ | Типы | Вид/цена | База за единицу | Дни | T | До | Места обороны | Эффект |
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

## Технологии

Прямые проверки `has_technology` в раскрытых блоках `potential`, `possible`, `abort_construction_trigger`, `abort_trigger` и `destroy_trigger` дают 60 ключей и 81 уникальную пару «код, ключ» для 77 компонентов. Номер T задан сортировкой ключей в этом срезе. Для 15 пять технологий соединены через `OR`. У 4 и 40 одна технология, предшественники разные. Указатель не раскрывает произвольные вызовы именованных триггеров и не заменяет дерево условий. `show_in_tech` не задаёт допуск.

| T | Ключ | Коды оснащения |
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
