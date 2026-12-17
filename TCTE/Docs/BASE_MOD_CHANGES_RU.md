# TCTE — переопределения Tass Cheat Tool

## Оглавление

- [Объём версии 0.0.17](#объём-версии-0017)
- [Файлы и политики](#файлы-и-политики)
- [Меню ресурсов](#меню-ресурсов)
- [Модификация видов](#модификация-видов)
- [Дополнительные послы](#дополнительные-послы)
- [Сохранённое поведение и проверка](#сохранённое-поведение-и-проверка)

## Объём версии 0.0.17

В 0.0.17 [меню лидеров](TZ_LEADER_BONUSES_RU.md) добавляет одно переопределение Tass. В [событии](../events/tass_cheat_events_2_leader.txt) `tass_cheat.2` вместо разовой команды `tass_cheat.2.leader_cap` открываются [два подменю](../events/tcte_leader_bonus_events.txt), `tcte_leader_bonuses.1` и `tcte_leader_bonuses.2`. Сохранены 12 остальных команд. Проверка `has_modifier` управляет только отдельной строкой описания. Определение `modifier_tass_leader_cap` и уже выданный бонус остаются прежними.
В 0.0.16 новые [пункты 07 и 08](TZ_OBSERVATION_EVENTS_RU.md) используют категорию Tass `tass_cheat_technique`. Новых переопределений Tass нет. Политика 06 сохраняет прежнюю связь с указом. Обработка ожидающего озарения работает независимо от указа.

В 0.0.15 [«07. Мегасооружение»](TZ_MEGASTRUCTURE_LIMITS_RU.md) получило две прибавки к лимитам в существующем [файле политики](../common/policies/tass_cheat_policy_02_07_mega_construction.txt). Изменены пять активных вариантов Tass и пять вариантов TCTE. Сохранены все 11 идентификаторов, доступность и оба прежних эффекта строительства.

Русские описания политики и уровней 1–5 обновлены в `tcte_tass_policy_l_russian.yml`. Английские описания тех же шести ключей заполняются в `localisation/replace/tcte_megastructure_limits_l_english.yml`. Подсказки уровней 6–10 обновлены в обеих локализациях `tcte_policy_levels`.

В 0.0.14 добавлена [политика «06. Озарение от наблюдения»](TZ_OBSERVATION_INSIGHT_RU.md) в категории `tass_cheat_technique`. Указ `tass_edict_cheat_situation_observation_insight` из `common/edicts/000_tass_edicts.txt` сохраняет условия включения. Событие `tass_cheat_hide.3` из `events/tass_cheat_events_hide.txt` по-прежнему даёт +5 через `common/on_actions/tass_on_actions.txt`. Отдельное событие TCTE дополняет эту сумму на уровнях II–V.

Описание `edict_tass_edict_cheat_situation_observation_insight_desc` в `localisation/replace/` обновлено в `tcte_tass_l_russian.yml` и добавлено в `tcte_observation_insight_l_english.yml`. Скрипты указов и событий Tass для озарения сохранены без переопределений.

В 0.0.13 исправлены подписи «Скорости строителей». Новых переопределений Tass нет. Пять ключей с окончанием `_name` используют существующие названия уровней TCTE.

В 0.0.12 из конца файла политики уклонения удалена одна лишняя скобка, унаследованная от Tass 20261124. Состав переопределений и все игровые значения сохранены. [Проверка 0.0.12](../../TMP/TCTE/evasion_validation_0.0.12.json)

В 0.0.11 [«Скорость строителей»](TZ_CONSTRUCTOR_SPEED_RU.md) добавлена отдельным файлом в существующую категорию `tass_cheat_construction`. Используются подписи `tass_no_buff` и `tass_enhance`. Состав переопределений Tass не изменился.

TCTE переопределяет 99 файлов Tass, включая 94 файла политик, четыре файла событий и один файл статических модификаторов. Переопределение одного ванильного триггера в отдельном файле учтено отдельно в [VANILLA_CHANGES_RU.md](VANILLA_CHANGES_RU.md).

В 0.0.10 добавлен `events/tass_cheat_events_6_ascension.txt`. Из опции «Сила воли» события `tass_cheat.6` удалена проверка авторитарной идеологии вместе с устаревшим `fail_text`. [ТЗ](TZ_FORCE_OF_WILL_RU.md)

По утверждённому [ТЗ](TZ_LEVELS_RU.md) TCTE переопределяет 94 файла политик Tass Cheat Tool версии `20261124`. Оригиналы в Workshop не изменены. Каждый файл находится в TCTE по тому же относительному пути `common/policies/<имя файла>`; ID исходных политик сохранены. Новые варианты используют `tcte_policy_<имя>_<regular|monthly>_<уровень>`.

Во всех 94 политиках есть 10 обычных уровней; у 18 ресурсных политик дополнительно 10 ежемесячных. Вариант «Без изменений» сохранён отдельно. Сводка: 112 шкал, 1214 вариантов, из них 629 новых. Все новые уровни удваивают числовые модификаторы предыдущего уровня своей шкалы. Все десять уровней «Амбиций» включают производство силы воли и допускают бонус `ap_force_of_will`.

## Файлы и политики

Пути таблицы относительны `common/policies/` как в Tass, так и в TCTE. Число вариантов включает «Без изменений».

| Файл | ID политики | Вариантов |
| --- | --- | ---: |
| `tass_cheat_policy_01_01_all_resources.txt` | `tass_policy_cheat_all_production` | 11 |
| `tass_cheat_policy_01_02_energy.txt` | `tass_policy_cheat_energy` | 21 |
| `tass_cheat_policy_01_03_minerals.txt` | `tass_policy_cheat_minerals` | 21 |
| `tass_cheat_policy_01_04_food.txt` | `tass_policy_cheat_food` | 21 |
| `tass_cheat_policy_01_05_research_resources.txt` | `tass_policy_cheat_research_resources` | 21 |
| `tass_cheat_policy_01_06_alloys.txt` | `tass_policy_cheat_alloys` | 21 |
| `tass_cheat_policy_01_07_consumer_goods.txt` | `tass_policy_cheat_consumer_goods` | 21 |
| `tass_cheat_policy_01_08_trade.txt` | `tass_policy_cheat_trade` | 21 |
| `tass_cheat_policy_01_09_unity.txt` | `tass_policy_cheat_unity` | 21 |
| `tass_cheat_policy_01_10_influence.txt` | `tass_policy_cheat_influence` | 21 |
| `tass_cheat_policy_01_11_volatile_motes.txt` | `tass_policy_cheat_volatile_motes` | 21 |
| `tass_cheat_policy_01_12_exotic_gases.txt` | `tass_policy_cheat_exotic_gases` | 21 |
| `tass_cheat_policy_01_13_rare_crystals.txt` | `tass_policy_cheat_rare_crystals` | 21 |
| `tass_cheat_policy_01_14_living_metal.txt` | `tass_policy_cheat_sr_living_metal` | 21 |
| `tass_cheat_policy_01_15_dark_matter.txt` | `tass_policy_cheat_sr_dark_matter` | 21 |
| `tass_cheat_policy_01_16_zro.txt` | `tass_policy_cheat_sr_zro` | 21 |
| `tass_cheat_policy_01_17_nanites.txt` | `tass_policy_cheat_nanites` | 21 |
| `tass_cheat_policy_01_18_minor_artifacts.txt` | `tass_policy_cheat_minor_artifacts` | 21 |
| `tass_cheat_policy_01_19_astral_thread.txt` | `tass_policy_cheat_astral_threads` | 21 |
| `tass_cheat_policy_01_20_crisis.txt` | `tass_policy_cheat_crisis` | 11 |
| `tass_cheat_policy_01_21_cost.txt` | `tass_policy_cheat_all_cost` | 11 |
| `tass_cheat_policy_01_22_upkeep.txt` | `tass_policy_cheat_all_upkeep` | 11 |
| `tass_cheat_policy_01_23_storage.txt` | `tass_policy_cheat_storage` | 11 |
| `tass_cheat_policy_02_01_research_speed.txt` | `tass_policy_cheat_research_speed` | 11 |
| `tass_cheat_policy_02_02_research_options.txt` | `tass_policy_cheat_research_options` | 11 |
| `tass_cheat_policy_02_03_workforce.txt` | `tass_policy_cheat_workforce` | 11 |
| `tass_cheat_policy_02_04_auto_workforce.txt` | `tass_policy_cheat_auto_workforce` | 11 |
| `tass_cheat_policy_02_05_civil_construction.txt` | `tass_policy_cheat_civil_construction` | 11 |
| `tass_cheat_policy_02_06_military_construction.txt` | `tass_policy_cheat_military_construction` | 11 |
| `tass_cheat_policy_02_07_mega_construction.txt` | `tass_policy_cheat_mega_construction` | 11 |
| `tass_cheat_policy_02_08_colony_development.txt` | `tass_policy_cheat_colony_development` | 11 |
| `tass_cheat_policy_02_09_terraforming_speed.txt` | `tass_policy_cheat_terraforming_speed` | 11 |
| `tass_cheat_policy_03_01_founder_species_growth.txt` | `tass_policy_cheat_founder_species_growth` | 11 |
| `tass_cheat_policy_03_02_pop_growth.txt` | `tass_policy_cheat_pop_growth` | 11 |
| `tass_cheat_policy_03_03_pop_bonus.txt` | `tass_policy_cheat_pop_bonus` | 11 |
| `tass_cheat_policy_03_04_pop_assemble.txt` | `tass_policy_cheat_pop_assemble` | 11 |
| `tass_cheat_policy_03_05_modify_species.txt` | `tass_policy_cheat_modify_species` | 11 |
| `tass_cheat_policy_04_01_housing.txt` | `tass_policy_cheat_planet_housing` | 11 |
| `tass_cheat_policy_04_02_amenities.txt` | `tass_policy_cheat_planet_amenities` | 11 |
| `tass_cheat_policy_04_03_crime.txt` | `tass_policy_cheat_planet_crime` | 11 |
| `tass_cheat_policy_04_04_planet_stability.txt` | `tass_policy_cheat_planet_stability` | 11 |
| `tass_cheat_policy_04_05_decision_enact.txt` | `tass_policy_cheat_decision_enact` | 11 |
| `tass_cheat_policy_04_06_planetary_ascension.txt` | `tass_policy_cheat_planetary_ascension` | 11 |
| `tass_cheat_policy_05_01_army_damage.txt` | `tass_policy_cheat_army_damage` | 11 |
| `tass_cheat_policy_05_02_army_defense.txt` | `tass_policy_cheat_army_defense` | 11 |
| `tass_cheat_policy_05_03_army_disengage.txt` | `tass_policy_cheat_army_disengage` | 11 |
| `tass_cheat_policy_05_04_army_exp.txt` | `tass_policy_cheat_army_exp` | 11 |
| `tass_cheat_policy_06_01_fleet_damage.txt` | `tass_policy_cheat_fleet_damage` | 11 |
| `tass_cheat_policy_06_02_fleet_accuracy.txt` | `tass_policy_cheat_fleet_accuracy` | 11 |
| `tass_cheat_policy_06_03_fleet_fire_rate.txt` | `tass_policy_cheat_fleet_fire_rate` | 11 |
| `tass_cheat_policy_06_04_fleet_range.txt` | `tass_policy_cheat_fleet_range` | 11 |
| `tass_cheat_policy_06_05_fleet_damage_reduction.txt` | `tass_policy_cheat_fleet_damage_reduction` | 11 |
| `tass_cheat_policy_06_06_fleet_defense.txt` | `tass_policy_cheat_fleet_defense` | 11 |
| `tass_cheat_policy_06_07_fleet_hardening.txt` | `tass_policy_cheat_fleet_hardening` | 11 |
| `tass_cheat_policy_06_08_fleet_evasion.txt` | `tass_policy_cheat_fleet_evasion` | 11 |
| `tass_cheat_policy_06_09_fleet_disengage.txt` | `tass_policy_cheat_fleet_disengage` | 11 |
| `tass_cheat_policy_06_10_fleet_regeneration.txt` | `tass_policy_cheat_fleet_regeneration` | 11 |
| `tass_cheat_policy_06_11_fleet_sensor.txt` | `tass_policy_cheat_fleet_sensor` | 11 |
| `tass_cheat_policy_06_12_fleet_speed.txt` | `tass_policy_cheat_fleet_speed` | 11 |
| `tass_cheat_policy_06_13_fleet_travel.txt` | `tass_policy_cheat_fleet_travel` | 11 |
| `tass_cheat_policy_06_14_fleet_exp.txt` | `tass_policy_cheat_fleet_exp` | 11 |
| `tass_cheat_policy_06_15_bioship.txt` | `tass_policy_cheat_bioship_growth` | 11 |
| `tass_cheat_policy_06_16_navy_size.txt` | `tass_policy_cheat_navy_size` | 11 |
| `tass_cheat_policy_06_17_station_cap.txt` | `tass_policy_cheat_station_cap` | 11 |
| `tass_cheat_policy_06_18_defense_cap.txt` | `tass_policy_cheat_defense_cap` | 11 |
| `tass_cheat_policy_07_01_leader_skill.txt` | `tass_policy_cheat_leader_skill` | 11 |
| `tass_cheat_policy_07_02_leader_option.txt` | `tass_policy_cheat_leader_option` | 11 |
| `tass_cheat_policy_07_03_leader_exp.txt` | `tass_policy_cheat_leader_exp` | 11 |
| `tass_cheat_policy_08_01_size_penalty.txt` | `tass_policy_cheat_size_penalty` | 11 |
| `tass_cheat_policy_08_02_war_exhaustion.txt` | `tass_policy_cheat_war_exhaustion` | 11 |
| `tass_cheat_policy_08_03_governing_ethic.txt` | `tass_policy_cheat_governing_ethic` | 11 |
| `tass_cheat_policy_08_04_council_agenda.txt` | `tass_policy_cheat_council_agenda` | 11 |
| `tass_cheat_policy_08_05_edict_efficiency.txt` | `tass_policy_cheat_edict_efficiency` | 11 |
| `tass_cheat_policy_09_01_exploration.txt` | `tass_policy_cheat_exploration` | 11 |
| `tass_cheat_policy_09_02_first_contact.txt` | `tass_policy_cheat_first_contact` | 11 |
| `tass_cheat_policy_09_03_encryption.txt` | `tass_policy_cheat_encryption` | 11 |
| `tass_cheat_policy_09_04_cloaking.txt` | `tass_policy_cheat_cloaking` | 11 |
| `tass_cheat_policy_09_05_domestication.txt` | `tass_policy_cheat_domestication` | 11 |
| `tass_cheat_policy_10_01_intel.txt` | `tass_policy_cheat_intel` | 11 |
| `tass_cheat_policy_10_02_spy_network.txt` | `tass_policy_cheat_spy_network` | 11 |
| `tass_cheat_policy_10_03_operation.txt` | `tass_policy_cheat_operation` | 11 |
| `tass_cheat_policy_11_01_communication.txt` | `tass_policy_cheat_communication` | 11 |
| `tass_cheat_policy_11_02_relation.txt` | `tass_policy_cheat_relation` | 11 |
| `tass_cheat_policy_11_03_acceptance.txt` | `tass_policy_cheat_acceptance` | 11 |
| `tass_cheat_policy_11_04_diplo_weight.txt` | `tass_policy_cheat_diplo_weight` | 11 |
| `tass_cheat_policy_11_05_federation.txt` | `tass_policy_cheat_federation` | 11 |
| `tass_cheat_policy_11_06_galactic_community.txt` | `tass_policy_cheat_galactic_community` | 11 |
| `tass_cheat_policy_12_01_shroud.txt` | `tass_policy_cheat_shroud` | 11 |
| `tass_cheat_policy_12_02_patron.txt` | `tass_policy_cheat_patron` | 11 |
| `tass_cheat_policy_12_03_psionic_aura.txt` | `tass_policy_cheat_psionic_aura` | 11 |
| `tass_cheat_policy_12_04_psionic_resistance.txt` | `tass_policy_cheat_psionic_resistance` | 11 |
| `tass_cheat_policy_13_01_nomads_arkship.txt` | `tass_policy_cheat_nomads_arkship` | 11 |
| `tass_cheat_policy_13_02_nomads_economy.txt` | `tass_policy_cheat_nomad_economy` | 11 |
| `tass_cheat_policy_13_03_nomad_reserve.txt` | `tass_policy_cheat_nomad_reserve` | 11 |

## Меню ресурсов

По [ТЗ меню ресурсов](TZ_RESOURCES_RU.md) переопределён `events/tass_cheat_events_4_resources.txt`, содержащий единственное событие `tass_cheat.4`. Оно открывает шесть категорий вместо плоского списка выдач. Исходный вызов из `tass_cheat.1` сохранён, включая версию 0.0.6 с переключением модификации видов.

Новый файл `events/tcte_resource_menu_events.txt` добавляет категории `tcte_resources.1`–`.6` и меню сумм `tcte_resources.101`–`.127`. Для каждого из 27 ресурсов предусмотрено 6 сумм; выдача возвращает в то же меню. Сохраняются исходные ограничения, контекст государства, оформление и флаг главного меню. Собственные RU/EN строки добавлены в `tcte_resource_menu_l_russian.yml` и `tcte_resource_menu_l_english.yml`.

В версии 0.0.9 проверены 162 выдачи и условия для десяти ресурсов. «Сила воли» завершает список ресурсов особых путей. [Проверка 0.0.9](../../TMP/TCTE/compatibility_0.0.9.json).

## Модификация видов

По [ТЗ](TZ_SPECIES_RU.md) в 0.0.6 добавлены два переопределения по исходным относительным путям:

- `common/static_modifiers/tass_cheat_static_modifiers.txt`: у `modifier_tass_extra_species_modding` шесть бонусов изменены с +50/+5 на +100/+30 для `BIOLOGICAL`, `ROBOT`, `MACHINE`. Остальные пять модификаторов сохранены.
- `events/tass_cheat_events_1_country.txt`: в `tass_cheat.1` прежний пункт расширенной модификации заменён взаимоисключающими включением и удалением, оба возвращают в то же меню. В рамках 0.0.6 остальные пункты, их порядок, оформление, флаг меню и действия сохранены, включая послов и вход в меню ресурсов. Последующее изменение послов в 0.0.8 описано ниже.

Сохранён ID модификатора; уже активный чит определяется через `has_modifier`. Включение бессрочно, удаление снимает только этот модификатор. Новые подпись и подсказки имеют по три ключа RU/EN с префиксом `tcte_`. Дополнительное разрешение на удаление признаков реализовано в ванильном триггере и описано в отдельном списке. [Проверка](../../TMP/TCTE/species_modding_validation.json).

## Дополнительные послы

По [отдельному ТЗ](TZ_ENVOYS_RU.md) в 0.0.8 изменён только пункт `tass_cheat.1.extra_envoy` в уже переопределённом `events/tass_cheat_events_1_country.txt`. Он открывает `tcte_envoys.1` с новой подсказкой; прежние добавление +20 и блокировка по модификатору удалены из этого пути. Само определение старого модификатора и его действие в сохранениях сохранены. Остальные блоки главного меню не изменены.

Собственные файлы TCTE: `events/tcte_envoy_menu_events.txt`, `common/technology/tcte_envoy_technologies.txt`, `localisation/replace/tcte_envoy_menu_l_russian.yml` и `localisation/english/tcte_envoy_menu_l_english.yml`. Одно событие содержит шесть накопительных выдач и возврат. Одна повторяемая технология даёт +5 к лимиту за уровень; для +5/+10/+25/+50/+100/+500 выдаются 1/2/5/10/20/100 уровней. Новых переопределений файлов Tass или ванили нет.

Проверены переходы, суммы, 176 модельных сценариев, источники и локализация. [Отчёт](../../TMP/TCTE/envoy_menu_validation.json); поведение уровней и послов в движке проверяет пользователь.

## Сохранённое поведение и проверка

Сохранены 585 исходных вариантов, категории, условия политик и вариантов, веса ИИ и нулевые варианты. Обычные и ежемесячные варианты остаются взаимоисключающими в рамках одной политики. Различающиеся ограничения двух шкал сохранены, в том числе для товаров массового спроса и малых артефактов. В 0.0.6 все 94 файла политик совпадают побайтово с 0.0.4, ресурсное меню — с 0.0.5. В той версии изменения событий Tass касались только главного и ресурсного меню. Указы, решения и GUI сохранены.

При первоначальном расширении политик до десяти уровней структурная проверка и сравнение исходных блоков подтвердили неизменность прежних вариантов. Проверены 1200 числовых компонентов новых вариантов и локализация. Фактическую загрузку переопределений после Tass и применение модификаторов проверяет пользователь в игре. Отчёт: [проверка уровней](../../TMP/TCTE/level_validation_report.json).

Русские переопределения исходных строк Tass перечислены в [README](README_RU.md). Список общих ванильных ключей ведётся отдельно в [VANILLA_CHANGES_RU.md](VANILLA_CHANGES_RU.md). [English](BASE_MOD_CHANGES_EN.md).
