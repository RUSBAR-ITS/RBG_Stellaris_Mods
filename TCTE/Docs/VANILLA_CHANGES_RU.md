# Tass Cheat Tool Extender — затронутые ванильные файлы и функции

## Оглавление

- [Текущее состояние](#текущее-состояние)
- [Пул и лимит лидеров](#пул-и-лимит-лидеров)
- [Лимиты роёв Дайсона и дуговых печей](#лимиты-роёв-дайсона-и-дуговых-печей)
- [Скорость строителей](#скорость-строителей)
- [Озарение от наблюдения](#озарение-от-наблюдения)
- [События наблюдения](#события-наблюдения)
- [Триггер модификации видов](#триггер-модификации-видов)
- [Влияние версии 0.0.1](#влияние-версии-001)
- [Список общих ключей](#список-общих-ключей)
- [Границы изменений](#границы-изменений)

## Текущее состояние

В версии 0.0.9 изменён один ванильный триггер — `can_remove_beneficial_genetic_traits`. Для 55 общих подписей модификаторов задана русская локализация. Новые варианты, события и ключи используют префикс `tcte_`; переопределения Tass Cheat Tool перечислены отдельно в [BASE_MOD_CHANGES_RU.md](BASE_MOD_CHANGES_RU.md). Меню ресурсов использует штатный `add_resource` и ссылки на существующие названия; ванильные определения ресурсов и их вместимость не изменяются.

Реализация 0.0.1 от 2026-11-14 по утверждённому [ТЗ](TZ_RU.md). В поставку включены все 54 общих ключа из таблицы. Изменяются русские подписи; игровые функции и эффекты не переопределяются. Физические файлы игры и Workshop не изменены.

В версии 0.0.2 состав общих ключей сохранён. Пять кнопок предтеч в локализации Tass теперь ссылаются на существующие `precursor.1.name`, `precursor.500.name`, `precursor.1000.name`, `precursor.1500.name` и `precursor.2000.name`. Эти ванильные ключи только используются, их определения не переопределяются.

Версия 0.0.8 не добавляет ванильных переопределений: меню послов использует собственную `tcte_tech_extra_envoys` и штатные `give_technology`, `while`, `envoys_add`. Ванильные технологии, класс посла и defines не меняются.

## Пул и лимит лидеров

В 0.0.17 [меню лидеров](TZ_LEADER_BONUSES_RU.md) использует [два модификатора государства](../common/static_modifiers/tcte_leader_bonuses.txt) с параметрами `country_leader_pool_size` и `country_leader_cap_add`. [Кнопки](../common/inline_scripts/tcte_leader_bonus_step.txt) меняют переменную через `change_variable` или `subtract_variable`. [События](../events/tcte_leader_bonus_events.txt) используют `is_variable_set`, `set_variable` и `check_variable` для начального значения, сброса и проверки шага.

[Эффекты](../common/scripted_effects/tcte_leader_bonuses.txt) применяют `remove_modifier` и `add_modifier` с `multiplier`. Только изменение пула вызывает `refresh_leader_pool`. Игра сохраняет управление наймом и штрафами. Файлы `common/leader_classes/00_base_classes.txt` и `common/defines/00_defines.txt` остаются исходными. Локализация использует `RECRUITABLE_LEADERS`, `LEADER_CAP`, `MOD_COUNTRY_LEADER_POOL_SIZE`, `MOD_COUNTRY_LEADER_CAP_ADD`, `SETTINGS_RESET` и `BACK` без переопределений.

## Лимиты роёв Дайсона и дуговых печей

В 0.0.15 [пункт 07](TZ_MEGASTRUCTURE_LIMITS_RU.md) использует два модификатора государства из `common/scripted_modifiers/00_scripted_modifiers.txt`. Значения из `common/script_values/04_script_values_machine_age.txt` учитывают их при проверке места строительства.

| Модификатор | Лимит | Файл в `common/megastructures/` |
| --- | --- | --- |
| `dyson_swarm_limit_add` | `dyson_swarm_limit` | `18_dyson_swarm.txt` |
| `arc_furnace_limit_add` | `arc_furnace_limit` | `17_orbital_arc_furnace.txt` |

Подсказки используют ключи `MOD_MEGASTRUCTURE_BUILD_SPEED_MULT`, `MOD_COUNTRY_MEGASTRUCTURE_BUILD_CAP_ADD`, `mod_dyson_swarm_limit_add` и `mod_arc_furnace_limit_add`. Формулы, названия и определения сооружений остаются ванильными.

## Скорость строителей

Для корабельного модификатора движок запрашивает `mod_relay_bypass_ship_windup_mult`. В файлах `overlord_mega_l_russian.yml` и `overlord_mega_l_english.yml` тот же модификатор подписан ключом `mod_relay_bypass_windup_ship_mult`. Начиная с 0.0.13 обе локализации TCTE связывают запрошенный ключ с этой строкой. Значение модификатора не меняется.

Версия 0.0.11 добавляет обработчики двух штатных действий из `common/on_actions/00_on_actions.txt` собственным файлом `common/on_actions/tcte_constructor_speed.txt`. При `on_policy_changed` проверяется `last_changed_policy` и перебираются принадлежащие игроку корабли через `every_owned_ship`. При `on_ship_built` проверяется только новый корабль. Обработчики игры сохранены.

Фильтр `is_ship_size` использует четыре типа из `common/ship_sizes/00_ship_sizes.txt`, `00_first_contact.txt` и `29_nomads_dlc_ships.txt`. По флагу политики владельца `remove_modifier` и `add_modifier` обновляют бонус корабля. В него входят `ship_speed_mult`, `ship_windup_mult` и `relay_bypass_ship_windup_mult`. Значения из `common/defines/00_defines.txt` и `common/bypass/00_bypasses.txt` используются только для расчётов. [ТЗ и проверка](TZ_CONSTRUCTOR_SPEED_RU.md)

Для подписей использованы ссылки на `constructor_plural`, `MOD_SHIP_SPEED_MULT`, `concept_hyperlane` и `hyper_relay`. Значок берётся из `gfx/interface/icons/modifiers/mod_ship_speed_mult.dds`. Новых переопределений ванильных файлов нет.

## Озарение от наблюдения

В 0.0.14 [политика озарения](TZ_OBSERVATION_INSIGHT_RU.md) использует `on_monthly_pulse_country`. Событие `tcte_observation_insight.1` отбирает активные `situation_observation_insight` через `every_situation` и применяет `add_situation_progress` по флагу политики владельца.

Определение в `common/situations/04_first_contact_dlc_situations.txt` сохраняет естественный прирост и порог 100. Событие `fircon.11` в `events/first_contact_dlc_events.txt` устанавливает `pending_insight_tech` и завершает ситуацию. Обе функции остаются ванильными. Название берётся по ключу `situation_observation_insight` из локализации First Contact.

## События наблюдения

В 0.0.16 [пункты 07 и 08](TZ_OBSERVATION_EVENTS_RU.md) используют `on_monthly_pulse_country` из `common/on_actions/00_on_actions.txt`. Собственное событие `tcte_observation_events.1` проверяет `pending_insight_tech` и владельца наблюдательного форпоста. Штатные ежемесячные проверки в `common/situations/03_AI_empire_situations.txt` сохраняются.

Пункт 07 проверяет `timed_flag_days_left` у `pre_ftl_tech_progress_situation` и заменяет только слишком длинный `had_recent_observation_event` через `remove_situation_flag` и `set_timed_situation_flag`. Пункт 08 выбирает одну доступную цивилизацию и может вызвать `preftl.50` из `events/first_contact_dlc_situation_events.txt`. Этот обработчик выбирает штатную цепочку и задаёт новую паузу. Выдача варианта исследования и снятие флага ожидания остаются в `add_observation_insight_effect` из `common/scripted_effects/first_contact_dlc_effects.txt`. Файлы игры и глобальные параметры не переопределяются.

## Триггер модификации видов

В TCTE 0.0.7 файл `common/scripted_triggers/tcte_species_traits_triggers.txt` содержит только `can_remove_beneficial_genetic_traits`. Источник — `common/scripted_triggers/05_scripted_triggers_traits.txt` установленной Stellaris `v4.5.*`. Полная копия этого файла удалена из TCTE; остальные 49 определений загружаются из ванили. Физический файл игры не изменён.

Переопределение выполняется по ID с сохранением существующих вызовов. Имя файла TCTE сортируется после исходного имени; `replace_path` не используется. Блок нашего триггера сохранён побайтово из 0.0.6. [Проверка отдельного переопределения](../../TMP/TCTE/trigger_override_validation.json); загрузку движком проверяет пользователь в игре.

Сохранена проверка наличия `from`, то есть модифицирующего государства. Внутри этой области действует **исходное разрешение по традициям ИЛИ (игрок И `tech_gene_expressions` И `modifier_tass_extra_species_modding`)**. Новая ветка не применяется к ИИ. Отключение чита закрывает только дополнительный путь; обычное право от традиций сохраняется.

`can_remove_vocational_genetic_traits`, определения технологий, традиций и отдельных признаков не меняются. Новое условие действует только там, где вызывается общий триггер; другие ограничения признака сохраняются. ID триггера оставлен ванильным для существующих вызовов. [ТЗ](TZ_SPECIES_RU.md), [256 проверенных сочетаний](../../TMP/TCTE/species_modding_truth_table.json), [отчёт](../../TMP/TCTE/species_modding_validation.json).

## Влияние версии 0.0.1

Русская локализация воспроизводит 54 общих ключа из `localisation/replace/tass_replace_l_english.yml` Tass Cheat Tool версии `20261012`. Целевой файл: `TCTE/localisation/replace/tcte_tass_replace_l_russian.yml`.

У 32 ключей найдены явные определения в английской локализации установленной игры и в подготовленной русской ванильной базе. Остальные 22 в просмотренных ванильных файлах явно не определены; это не означает, что их имена используются исключительно модом Tass.

Затрагиваются подписи модификаторов во всех местах интерфейса, использующих эти ключи. Числовые эффекты и игровые функции не изменяются. Файлы-источники 32 пересечений:

- `main_3_l_english.yml` / `main_3_l_russian.yml`;
- `megacorp_l_english.yml` / `megacorp_l_russian.yml`;
- `modifiers_1_l_english.yml` / `modifiers_1_l_russian.yml`;
- `infernals_crisis_l_english.yml` / `infernals_crisis_l_russian.yml`.

Английские файлы находятся в `E:/SteamLibrary/steamapps/common/Stellaris/localisation/english/`, русские источники таблицы — в `Localisation_Base/2-Prio_Vanilla/russian/`. При выборе терминов сохраняется приоритет Russian Localization Fix RE из ТЗ. Номера строк соответствуют исследованному снимку.

## Список общих ключей

| Общий ключ | Явный источник в русской ванильной базе |
| --- | --- |
| `mod_country_energy_produces_mult` | `megacorp_l_russian.yml:1969` |
| `mod_country_minerals_produces_mult` | `megacorp_l_russian.yml:1965` |
| `mod_country_food_produces_mult` | `megacorp_l_russian.yml:1961` |
| `mod_country_physics_research_produces_mult` | `megacorp_l_russian.yml:1975` |
| `mod_country_society_research_produces_mult` | `megacorp_l_russian.yml:1973` |
| `mod_country_engineering_research_produces_mult` | `megacorp_l_russian.yml:1971` |
| `mod_country_alloys_produces_mult` | `megacorp_l_russian.yml:1967` |
| `mod_country_consumer_goods_produces_mult` | `megacorp_l_russian.yml:1985` |
| `mod_country_trade_produces_mult` | `main_3_l_russian.yml:3832` |
| `mod_country_unity_produces_mult` | `megacorp_l_russian.yml:1963` |
| `mod_country_influence_produces_mult` | `megacorp_l_russian.yml:1983` |
| `mod_country_volatile_motes_produces_mult` | `megacorp_l_russian.yml:1979` |
| `mod_country_exotic_gases_produces_mult` | `megacorp_l_russian.yml:1981` |
| `mod_country_rare_crystals_produces_mult` | `megacorp_l_russian.yml:1977` |
| `mod_country_sr_living_metal_produces_mult` | Не найден |
| `mod_country_sr_dark_matter_produces_mult` | Не найден |
| `mod_country_sr_zro_produces_mult` | `modifiers_1_l_russian.yml:716` |
| `mod_country_nanites_produces_mult` | Не найден |
| `mod_country_minor_artifacts_produces_mult` | Не найден |
| `mod_country_astral_threads_produces_mult` | `megacorp_l_russian.yml:1987` |
| `mod_country_menace_produces_mult` | Не найден |
| `mod_country_advanced_logic_produces_mult` | Не найден |
| `mod_country_feral_insight_produces_mult` | Не найден |
| `mod_country_entropy_crystals_produces_mult` | Не найден |
| `mod_country_integrity_produces_mult` | Не найден |
| `mod_country_willpower_produces_mult` | Tass 20261124. Название ресурса — `$willpower$` в `forceofwill_l_russian.yml` игры 4.6. |
| `mod_country_base_energy_produces_add` | `modifiers_1_l_russian.yml:674` |
| `mod_country_base_minerals_produces_add` | `modifiers_1_l_russian.yml:675` |
| `mod_country_base_food_produces_add` | `modifiers_1_l_russian.yml:676` |
| `mod_country_base_physics_research_produces_add` | Не найден |
| `mod_country_base_society_research_produces_add` | Не найден |
| `mod_country_base_engineering_research_produces_add` | Не найден |
| `mod_country_base_alloys_produces_add` | `modifiers_1_l_russian.yml:70` |
| `mod_country_base_consumer_goods_produces_add` | `modifiers_1_l_russian.yml:69` |
| `mod_country_base_trade_produces_add` | Не найден |
| `mod_country_base_unity_produces_add` | `modifiers_1_l_russian.yml:680` |
| `mod_country_base_influence_produces_add` | `modifiers_1_l_russian.yml:693` |
| `mod_country_base_volatile_motes_produces_add` | `modifiers_1_l_russian.yml:711` |
| `mod_country_base_exotic_gases_produces_add` | `modifiers_1_l_russian.yml:712` |
| `mod_country_base_rare_crystals_produces_add` | `modifiers_1_l_russian.yml:710` |
| `mod_country_base_sr_living_metal_produces_add` | `modifiers_1_l_russian.yml:713` |
| `mod_country_base_sr_dark_matter_produces_add` | `modifiers_1_l_russian.yml:714` |
| `mod_country_base_sr_zro_produces_add` | `modifiers_1_l_russian.yml:715` |
| `mod_country_base_nanites_produces_add` | `modifiers_1_l_russian.yml:71` |
| `mod_country_base_minor_artifacts_produces_add` | Не найден |
| `mod_country_base_astral_threads_produces_add` | `megacorp_l_russian.yml:1988` |
| `mod_country_base_menace_produces_add` | Не найден |
| `mod_country_base_advanced_logic_produces_add` | Не найден |
| `mod_country_base_feral_insight_produces_add` | Не найден |
| `mod_country_base_entropy_crystals_produces_add` | `infernals_crisis_l_russian.yml:12` |
| `mod_country_base_integrity_produces_add` | Не найден |
| `mod_fleet_command_limit_add` | Не найден |
| `mod_shipclass_research_station_build_speed_mult` | Не найден |
| `mod_shipclass_observation_station_build_speed_mult` | Не найден |
| `mod_shipclass_starbase_build_speed_mult` | Не найден |
| `mod_relay_bypass_ship_windup_mult` | Ссылка на `mod_relay_bypass_windup_ship_mult` (`overlord_mega_l_russian.yml:138`) |

## Границы изменений

Все 56 ключей являются переопределениями или дополнениями локализации общих модификаторов, а не новыми функциями TCTE. Для `mod_fleet_command_limit_add` неверная ссылка заменена на `$MOD_COMMAND_LIMIT_ADD$`; сам ключ `MOD_COMMAND_LIMIT_ADD` не переопределяется.

Остальные 1 612 исходных ключей Tass не пересекаются с явно определёнными ключами просмотренной ванильной локализации. Дополнительный `TASS_CHEAT_WORMHOLE` обслуживает уже существующий тип обходного пути базового мода и ссылается на `$BYPASS_TASS_CHEAT_WORMHOLE$`.

Физические файлы установленной игры не изменены. В 0.0.7 поставляется только переопределение указанного триггера; остальные определения его исходного файла не копируются в TCTE. Состав общих строк соответствует исходной поставке 0.0.1 и сохранён в 0.0.8. Переопределения Tass учтены в отдельном списке базового мода.

[English version](VANILLA_CHANGES_EN.md) · [История изменений](CHANGELOG_RU.md).
