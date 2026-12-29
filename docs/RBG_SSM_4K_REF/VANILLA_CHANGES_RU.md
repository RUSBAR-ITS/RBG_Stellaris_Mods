# RBG_SSM_4K_REF — ванильные файлы и функции

## Оглавление

- [Ссылки 0.0.43](#ссылки-0043)
- [Ссылки 0.0.42](#ссылки-0042)
- [Ссылки 0.0.41](#ссылки-0041)
- [Ссылки 0.0.40](#ссылки-0040)
- [Ссылки 0.0.39](#ссылки-0039)
- [Ссылки 0.0.38](#ссылки-0038)
- [Ссылки 0.0.37](#ссылки-0037)
- [Ссылки 0.0.36](#ссылки-0036)
- [Ссылки 0.0.35](#ссылки-0035)
- [Область изменений](#область-изменений)
- [Ссылки 0.0.34](#ссылки-0034)
- [Ссылки 0.0.33](#ссылки-0033)
- [Ссылки 0.0.31](#ссылки-0031)
- [Ссылки 0.0.30](#ссылки-0030)
- [Ссылки 0.0.29](#ссылки-0029)
- [Ссылки 0.0.28](#ссылки-0028)
- [Ссылки 0.0.27](#ссылки-0027)
- [Ссылки 0.0.26](#ссылки-0026)
- [Ссылки 0.0.25](#ссылки-0025)
- [Ссылки 0.0.24](#ссылки-0024)
- [Ссылки 0.0.23](#ссылки-0023)
- [Ссылки 0.0.22](#ссылки-0022)
- [Ссылки 0.0.20](#ссылки-0020)
- [Ссылки 0.0.18](#ссылки-0018)
- [Ссылки 0.0.16](#ссылки-0016)
- [Ссылки 0.0.15](#ссылки-0015)
- [Ссылки 0.0.14](#ссылки-0014)
- [Ссылки 0.0.13](#ссылки-0013)
- [Ссылки 0.0.11](#ссылки-0011)
- [Ссылки 0.0.10](#ссылки-0010)
- [Ссылки 0.0.8](#ссылки-008)
- [Ссылки 0.0.7](#ссылки-007)
- [Ссылки 0.0.6](#ссылки-006)
- [Ссылки 0.0.5](#ссылки-005)
- [Ссылки 0.0.3](#ссылки-003)
- [Ссылки 0.0.2](#ссылки-002)
- [Ссылки 0.0.1](#ссылки-001)

[English](VANILLA_CHANGES_EN.md)

## Ссылки 0.0.43

- [Обработчик](../../RBG_SSM_4K_REF/mod/common/on_actions/rbg_ssm_4k_ref_orders.txt) подключён к событию `on_ship_built` из `common/on_actions/00_on_actions.txt`. [Событие корабля](../../RBG_SSM_4K_REF/mod/events/rbg_ssm_4k_ref_order_bindings.txt) отбирает только 30 служебных корпусов. Файлы игры не заменяются.
- [Проверка покупки](../../RBG_SSM_4K_REF/mod/common/scripted_triggers/rbg_ssm_4k_ref_orders.txt) использует `resource_stockpile_compare` и долю занятой обороны. Списание и отмена остаются у штатной очереди.
- [Выдача](../../RBG_SSM_4K_REF/mod/common/scripted_effects/rbg_ssm_4k_ref_orders.txt) обращается к `fleet.starbase`, использует `set_starbase_module`, `set_starbase_building`, `create_ship`, `add_resource`, `delete_ship` и `create_message`. Добавлен [тип уведомления](../../RBG_SSM_4K_REF/mod/common/message_types/rbg_ssm_4k_ref_orders.txt) с `GFX_message_other_construction_spaceport`. Для отказов и пропусков используется `FLEET_BUILD_ORDER_CANCELED_MESSAGE_TYPE` из `common/message_types/00_message_types.txt`.

## Ссылки 0.0.42

[Привязки REF](../../RBG_SSM_4K_REF/mod/interface/zz_rbg_ssm_4k_ref_ship_classes.gfx) переопределяют общие спрайты `GFX_ship_class_medium` и `GFX_ship_class_small` из `interface/icons.gfx`. В `interface/starbase_view.gui` поле `ship_type` строки `starbase_view_buildable_ship_list_entry` использует средний размер. Номер кадра задаётся в `ship_class_icon_frame`. Две таблицы из SSM 4K содержат первые 70 кадров Proper 4K UI и дополнительный кадр 71. Разметка окон и ванильные файлы не изменены.

## Ссылки 0.0.41

[Регистрация](../../RBG_SSM_4K_REF/mod/common/scripted_effects/rbg_ssm_4k_ref_menu.txt) передаёт полное имя в `add_global_ship_design` и `create_ship_design`. Расчёт использует `divide` и `multiply` внутри `check_variable_arithmetic`. Примеры операций есть в `events/origin_events_5.txt` на строке 138 и `events/astral_planes_events.txt` на строке 823. [Проверка обороны](../../RBG_SSM_4K_REF/mod/common/scripted_triggers/rbg_ssm_4k_ref_saved_defense.txt) применяет `has_technology` в области `owner`. Ванильные файлы не менялись.

## Ссылки 0.0.40

Для служебных корпусов [меню](../../RBG_SSM_4K_REF/mod/common/ship_sizes/rbg_ssm_4k_ref_orders.txt) использованы класс, способ строительства, ссылки на модели и наборы компонентов `ion_cannon` из `common/ship_sizes/00_starbases.txt` начиная со строки 1041. Пример `create_ship_design` есть в `events/anomaly_events_2.txt` на строке 643. Применяются `add_global_ship_design`, `last_created_design`, `add_ship_design`, `any_owned_design` и `count_owned_design`. Для проверки станции используется `is_scope_valid`. Игра получает новые определения с префиксом REF. Ванильные файлы не заменяются.

## Ссылки 0.0.39

В [сверке реестра](../../RBG_SSM_4K_REF/mod/common/scripted_triggers/rbg_ssm_4k_ref_saved_defense.txt) используется `any_owned_design` с проверкой `is_ship_size`, как в `events/machine_age_events.txt` на строках 347 и 369. Тип владельца проверяется через `has_ship_owner_type` из `common/scripted_triggers/10_scripted_triggers_forceofwill.txt` на строке 1432. Точная редакция определяется через `is_same_value`. В счётчике флота `@prev.owner` указывает на владельца проверяемого корабля из области его проекта. Игровые файлы не заменяются.

## Ссылки 0.0.38

[Подсчёт занятых ячеек](../../RBG_SSM_4K_REF/mod/common/script_values/rbg_ssm_4k_ref_defense.txt) использует `count_owned_ship` и `is_ship_size` во флоте станции. В Stellaris 4.6.2 значение `size_multiplier` для `military_station_small` равно 1 в `common/ship_sizes/00_ship_sizes.txt` на строке 1553, для `ion_cannon` равно 8 в `common/ship_sizes/00_starbases.txt` на строке 1052. В области станции читается `used_defense_platform_capacity_percent`, как в `common/scripted_actions/04_dyson_gun.txt`. [Допуск](../../Instruments/RBG_SSM/defense.py#L295) взят из SSM 4K 0.4.0.

Подсказки ссылаются на `DEFENSE`, `QUEUE`, `USED` и `DASH` из `localisation/english/main_1_l_english.yml`, `localisation/english/main_2_l_english.yml` и соответствующих русских файлов. Игровые файлы не заменяются.

## Ссылки 0.0.37

В Stellaris 4.6.2 у всех 27 ресурсов из `common/strategic_resources/00_strategic_resources.txt` есть пары файлов в `gfx/interface/icons/resources/`, например `energy.dds` и `energy_grey.dds`. В определениях ресурсов пути к значкам отсутствуют. Имена спрайтов сверены с `interface/resources.gfx`. [Резервы REF](TZ_EDITOR_ICONS_RU.md#восемь-текстур-резервов) используют ту же схему имён с собственными ключами и рисунками. Файлы игры не изменены.

## Ссылки 0.0.36

[Пиктограммы обороны](../../RBG_SSM_4K_REF/mod/interface/rbg_ssm_4k_ref_icons.gfx) используют тот же `gfx/interface/icons/ship_classes_medium.dds` и `noOfFrames = 70`, что у `GFX_ship_class_medium` в `interface/icons.gfx`. Образец явного выбора кадра в тексте — `GFX_text_fleet_status` в `interface/texticons.gfx` и `£fleet_status|2£` в ключе `FLEET_MANAGER_SHIP_DESIGN_UPGRADABLE_COUNT` из `localisation/english/apocalypse_l_english.yml` и `localisation/russian/apocalypse_l_russian.yml`. Файлы игры не заменяются.

## Ссылки 0.0.35

Окно `interface/starbase_view.gui` использует `GFX_ship_class_medium` в `starbase_view_buildable_ship_list_entry`. [Пиктограммы REF](../../RBG_SSM_4K_REF/mod/interface/rbg_ssm_4k_ref_icons.gfx) ссылаются через `sprite_sheet_sprite_type` и `default_frame` на кадры 27 и 26 этого спрайта из `interface/icons.gfx`. Исходный лист `gfx/interface/icons/ship_classes_medium.dds` остаётся в игре. Виды проектов сверены по `common/ship_sizes/00_ship_sizes.txt` и `common/ship_sizes/00_starbases.txt`.

[Привязки резервов](../../RBG_SSM_4K_REF/mod/interface/rbg_ssm_4k_ref_reserve.gfx) используют образцы имён из `interface/resources.gfx`, `interface/texticons.gfx` и `interface/modifiers.gfx`. Соответствие восьми имён шести рисункам выбрано по значкам энергокредитов в `gfx/interface/icons/modifiers/`. В поставке только свои рисунки резервов. Новых замен файлов игры нет.

## Область изменений

[Редактор REF](README_RU.md) использует окно станции ESS 4K. Остальные перечисленные ванильные определения служат источниками данных и интерфейсов. Ссылки прошлых версий относятся к архивам. Для версии 0.4.0 действует [отдельный перечень SSM 4K](../RBG_SSM_4K/VANILLA_CHANGES_RU.md).

## Ссылки 0.0.34

[Подсказка цены](../../RBG_SSM_4K_REF/mod/localisation/russian/rbg_ssm_4k_ref_editor_l_russian.yml) использует `BASE` из `localisation/english/main_1_l_english.yml` и `ship_components`, `ship_sections` из `localisation/english/megacorp_l_english.yml`. Категории проекта определены в `common/economic_categories/00_common_categories.txt`. Условные ветви опираются на `if`, `limit`, `else_if` и `else` из игровых проверок. Новых замен ванильных файлов нет.

## Ссылки 0.0.33

- [Окно цены](../../RBG_SSM_4K_REF/mod/interface/rbg_ssm_4k_ref_manual_price.gui) использует `interface/diplomacy_event_view.gui` и десять ванильных текстур из `gfx/interface/icons/resources/`. Текстуры читаются из игры.
- В [расчёте](../../RBG_SSM_4K_REF/mod/common/script_values/rbg_ssm_4k_ref_manual_price.txt) используются поправки владельца и корабля станции на стоимость и скорость класса, скорость размера и категории `starbase_defenses_build`, `ship_military_station_small` из `common/economic_categories/00_common_categories.txt`. Сроки 60 и 480 дней заданы в `common/scripted_variables/03_scripted_variables_ships.txt` для `common/ship_sizes/00_ship_sizes.txt` и `common/ship_sizes/00_starbases.txt`. Ванильные файлы не менялись.

## Ссылки 0.0.31

[Расчёт предела](../../RBG_SSM_4K_REF/mod/common/script_values/rbg_ssm_4k_ref_defense.txt) использует уровень по `has_starbase_size`, данные станций из `common/ship_sizes/{00_starbases,00_orbital_rings,00_space_citadel}.txt` через словарь и модификаторы владельца `starbase_defense_platform_capacity_add` и `starbase_defense_platform_capacity_mult`. Для подписи используется `MOD_STARBASE_DEFENSE_PLATFORM_CAPACITY_ADD` из `localisation/english/modifiers_1_l_english.yml`. Проверки контекста используют `exists`, `is_scope_type` и `is_variable_set`. Новых замен ванильных файлов нет.

## Ссылки 0.0.30

[Подсчёт на станции](../../RBG_SSM_4K_REF/mod/common/script_values/rbg_ssm_4k_ref_defense.txt) использует `fleet`, `count_owned_ship`, `design` и `is_same_value`. [Условия](../../RBG_SSM_4K_REF/mod/common/scripted_triggers/rbg_ssm_4k_ref_defense.txt) учитывают `has_starbase_size` и проверку `has_technology` для `tech_titans`. Для имени проекта используются `create_fleet`, `set_name`, `save_global_event_target_as`, `GetName` и `delete_fleet`. Ссылки на изображения в `gfx/interface/icons/technologies/` ведут к `tech_space_defense_station_1.dds` и `tech_perdition_beam.dds`. Новых замен ванильных файлов нет.

## Ссылки 0.0.29

[Реестр](../../RBG_SSM_4K_REF/mod/common/scripted_effects/rbg_ssm_4k_ref_registry.txt) проверяет вид через `is_ship_size` и резерв шаблона через `resource_stockpile_compare`. Для ссылки на редакцию используются `save_global_event_target_as` из области проекта с привязкой к стране и `clear_global_event_target` в стране. [Сверка](../../RBG_SSM_4K_REF/mod/common/scripted_effects/rbg_ssm_4k_ref_designs.txt) использует `every_owned_design` и `is_same_value`. Новых замен ванильных файлов нет.

## Ссылки 0.0.28

Из `interface/planet_view.gfx` используется `GFX_tiles_frame_button`. Флажки и удаление ссылаются на `TRIGGER_PASS` и `TRIGGER_FAIL` со значками `interface/texticons.gfx`. Цвет предупреждения `§U` взят из `interface/fonts.gfx`. Заголовки используют `TARGET` и `BUILD`. Для причин используются названия оборудования, объектов и условий из локализации игры. Для конфликтов управления бурями учитываются обе ветви условий `system_has_storm_attraction_tech` и `system_has_storm_repelling_tech` из `common/scripted_triggers/00_scripted_triggers.txt`. Установка или стройка на станции проверяется через `any_starbase_in_system`, чтобы отличать её от центра на планете. Значок предупреждения принадлежит REF. Файлы игры не заменяются.

## Ссылки 0.0.27

В [строке состояния](../../RBG_SSM_4K_REF/mod/interface/rbg_ssm_4k_ref_editor.gui) выбор по станции использует `effectButtonType` и `potential` по образцу `interface/fleet_view.gui` и `common/button_effects/behemoth_effects.txt`. Вариант для форпоста использует `has_starbase_size = starbase_outpost`. Ванильные файлы не заменялись.

## Ссылки 0.0.26

В окне REF использованы `containerWindowType` с `clipping = no` для подписей и `alwaysTransparent = yes` для динамического заголовка. Регистрация обычных и серых значков повторяет соглашения [SSM 4K](../../Instruments/RBG_SSM/reserve.py) о путях в `gfx/interface/icons/resources/` и именах `GFX_resource_`, `GFX_text_resource_`, `GFX_text_`. Ванильные файлы не добавлялись и не заменялись в этой итерации.

## Ссылки 0.0.25

В [редакторе](README_RU.md) используются `save_global_event_target_as`, `is_owned_by` и `effectButtonType` с динамическим `buttonText`. Выбор вложенного `inline_script` по параметру сверялся с `common/inline_scripts/trait/icon.txt`, имена значков ресурсов — с `interface/resources.gfx`, пути модификаторов — с журналом Stellaris 4.6.2. Добавлены только собственные определения REF. Состав заменяемых ванильных файлов не изменился.

## Ссылки 0.0.24

Применена директива `optimize_memory` из `common/scripted_effects/99_advanced_documentation.txt` установленной игры. Она действует на определения REF в `common/scripted_effects/` и `common/scripted_triggers/`. Повторные вызовы могут использовать общий шаблон. В журнале ошибок место вызова может указываться менее точно. Состав переопределяемых ванильных файлов не изменился.

## Ссылки 0.0.23

- [Окно станции REF](../../RBG_SSM_4K_REF/mod/interface/zz_rbg_ssm_4k_ref_starbase_view.gui) переопределяет представление из `interface/starbase_view.gui`. За основу взято [окно ESS 4K](../../RBG_ESS_4K/mod/interface/zz_rbg_ess_4k_starbase_view.gui). В заголовки добавлены четыре `effectButtonType`.
- Для редактора используются `country_event`, `custom_gui`, `custom_gui_option` и соглашения `interface/diplomacy_event_view.gui`. Новые скрытые ресурсы из `common/strategic_resources/` используют `set_resource` и `resource_stockpile_compare`. Ванильные события и ресурсы остаются без изменений.

## Ссылки 0.0.22

- [Словарь 4.6.2](CATALOG_462_RU.md) и [профиль](../../Instruments/RBG_SSM/ref_ui/editor_rules.json) охватывают `common/starbase_modules/`, `common/starbase_buildings/`, `common/inline_scripts/`, `common/scripted_variables/`, `common/economic_categories/`, `common/technology/`, `common/scripted_triggers/`, `common/starbase_levels/` и `common/ship_sizes/`. Пути и контрольные суммы входов сохраняются в `inputs/sources.json`. Ссылки на значки и имена сверяются по `interface/icons.gfx`, текстурам и `localisation/{english,russian}/`.
- Проверки станции читают `has_technology`, `count_starbase_modules`, `count_starbase_buildings`, наличие и тип оснащения, местные условия, эффекты владельца и условия колец. Вызовы `rbg_ess_capacity` и `rbg_ess_count_committed` принадлежат зависимости Expanded Starbase Slots 4K.
- Оборона использует `every_owned_design`, `has_ship_owner_type`, `is_ship_size`, `is_same_value`, `save_global_event_target_as`, `exists` и `clear_global_event_target`. В этой версии отсутствуют игровые события стенда и переопределения интерфейса.

## Ссылки 0.0.20

- Для `.105` просмотрены `defenses_tab`, `open_defense_designs` и `starbase_view_panel_buildables_entry` в `interface/starbase_view.gui`. Окно покупки служит для ручной сверки. В `script_documentation/effects.log` для `every_owned_design` порядок не задан.
- Заголовки колонок ссылаются на `military_station_small_plural` и `ion_cannon_plural` из `localisation/english/main_1_l_english.yml`. Обход, сравнение редакций и получение имени используют функции из [перечня 0.0.18](#ссылки-0018). Ванильные определения не меняются.

## Ссылки 0.0.18

- Типы проектов `military_station_small` и `ion_cannon` взяты из `common/ship_sizes/00_ship_sizes.txt` и `common/ship_sizes/00_starbases.txt`. Отбор использует `every_owned_design`, `has_ship_owner_type` и `is_ship_size`. Контрольная ссылка сверяется через `any_owned_design` и `is_same_value`.
- Отображение имени использует `create_fleet`, `num_ships`, `owner`, `leader`, `set_fleet_flag`, `has_fleet_flag`, `save_event_target_as`, `set_name`, `GetName` и `delete_fleet`. Глобальные ссылки на проекты используют `save_global_event_target_as` и `clear_global_event_target` с областью страны.
- Штатные поля `custom_gui` и `custom_gui_option` сверены с `interface/diplomacy_caravaneer_event_view.gui` и `events/caravaneer_events.txt`. Ключи типов, `BACK`, `CLOSE` и `COST` взяты из `localisation/english/main_1_l_english.yml`. Переопределений нет.

## Ссылки 0.0.16

В полях значков используется `font_text_16`. Проверка размеров читает заголовки 91 текстуры из `gfx/interface/icons/modules/` игры и замены по тем же путям в Proper 4K UI. Состав ссылок на спрайты прежний. Файлы игры и зависимостей не меняются.

## Ссылки 0.0.15

Порядок координат `x`, `y` сверен с `interface/starbase_view.gui`. Экранирование подстановок в `log` соответствует `print_scope_effect` из `common/scripted_effects/00_scripted_effects.txt`. Ванильные файлы и функции не переопределяются. Состав источников каталога сохранён.

## Ссылки 0.0.14

- [Профиль](../../Instruments/RBG_SSM/ref_ui/profile.json) читает файлы баз и колец в `common/starbase_modules/` и `common/starbase_buildings/`, включая оружие, и их зависимости в `common/inline_scripts/`. Типы определяются по `is_normal_starbase`, `is_orbital_ring` и `is_space_citadel`. Данные используются только для контрольных наборов.
- Из `interface/icons.gfx` берутся пути к 91 текстуре для 118 вариантов. Вывод использует `GFX_text_`, `defined_text`, `buttonText` и `custom_tooltip`. В `localisation/english/` и `localisation/russian/` сверяются названия компонентов и категорий, в том числе `sm_ideology_beacon_built` и `sm_voidlure`.
- Четыре контейнера используют `right_vertical_slider_thick`, `autohide_scrollbars` и `smooth_scrolling`. Раскладка в стране использует `while`, `change_variable`, `multiply_variable`, `set_country_flag`, `has_country_flag` и `remove_country_flag`. Системы и звёзды не участвуют. Ванильных переопределений нет.

## Ссылки 0.0.13

- Две карточки сверены с `shipyard` в `common/starbase_modules/00_starbase_modules.txt` и `fleet_academy` в `common/starbase_buildings/00_starbase_buildings.txt` Stellaris 4.6.2. Условия базы фиксированы для пробы. Реальные модули и сооружения не меняются.
- Чтение использует `inline_script`, параметр эффекта и условия, `is_variable_set`, `check_variable` и `check_variable_arithmetic`. Для окна используются `custom_gui`, `custom_gui_option`, `effectButtonType`, `save_global_event_target_as` и `clear_global_event_target`. Очистка `clear_variables` ограничена пространствами переменных этой пробы.
- Окна используют штатные элементы дипломатического события, `GFX_evt_space_station`, значки `alloys` и `resource_time`, ключи `sm_shipyard`, `sm_fleet_academy`, `DAYS`, `SAVE`, `CLOSE` и `BLANK_STRING`. Окно станции, плейсеты и игровые файлы не изменены.

## Ссылки 0.0.11

[Событие .30](archive/0.0.11/mod/events/rbg_ssm_4k_ref_stale.txt) больше не использует `last_created_design`. Для строки B применяются `every_owned_design`, `any_owned_ship`, `design` и `is_same_value` с переходом `prevprevprev` к кандидату, как в `.20`. [Проверка метки](archive/0.0.11/mod/events/rbg_ssm_4k_ref_probe.txt) сохраняет свой переход `last_created_design`. Окно `.35` использует штатные `GFX_evt_space_station` и `CLOSE`.

## Ссылки 0.0.10

- [События .30–.34](archive/0.0.11/mod/events/rbg_ssm_4k_ref_stale.txt) используют переход `last_created_design` для контрольной редакции, `save_global_event_target_as` и `clear_global_event_target` для отдельной пробы без экземпляров. Проверено по `logs/script_documentation/scopes.log` (198) и `effects.log` (745–751).
- [Условия](archive/0.0.11/mod/common/scripted_triggers/rbg_ssm_4k_ref_stale.txt) и [обработчики](archive/0.0.11/mod/common/scripted_effects/rbg_ssm_4k_ref_stale.txt) отдельно проверяют `exists`, `any_owned_design`, `any_owned_ship` и `is_same_value`. Для вывода используются уже проверенные `set_name`, `delete_fleet`, `GetName`, `GFX_evt_space_station`, `military_station_small` и `CLOSE`. Новых подписок на игровые события нет.

## Ссылки 0.0.8

[Событие .20](archive/0.0.11/mod/events/rbg_ssm_4k_ref_name.txt) теперь вызывает `log` с прямой ссылкой на флотилию в `[event_target:...GetName]`, по примеру подстановки в `events/astral_planes_events.txt` (207). Набор ванильных функций не изменился.

## Ссылки 0.0.7

- [Окна .21 и .22](archive/0.0.11/mod/events/rbg_ssm_4k_ref_name.txt) используют `picture = GFX_evt_space_station` по примеру `events/country_events_1.txt` (3163). Спрайт определён в `interface/eventpictures.gfx` (832) и ссылается на `gfx/event_pictures/space_station.dds`.
- [Проверка имени](archive/0.0.11/mod/common/scripted_effects/rbg_ssm_4k_ref_name.txt) использует локальную ссылку на государство через `save_event_target_as`. После проверенного запроса `delete_fleet` при доступной ссылке на флотилию журнал читает `GetName` через `event_target`. Пример такой подстановки в `log` есть в `events/astral_planes_events.txt` (207).

## Ссылки 0.0.6

- [События .20–.22](archive/0.0.11/mod/events/rbg_ssm_4k_ref_name.txt) используют `country_event`, `every_owned_design`, `any_owned_ship`, `design` и `is_same_value`. Счётчик позиций использует `set_variable`, `change_variable` и `clear_variable`. Условные описания в штатных окнах следуют примеру `events/anomaly_events_1.txt`, строки 287–299. Автоматических вызовов через `on_actions` нет.
- [Копирование и удаление](archive/0.0.11/mod/common/scripted_effects/rbg_ssm_4k_ref_name.txt) используют `create_fleet`, `save_event_target_as`, `set_fleet_flag`, `set_name`, `log` и `delete_fleet`. В `common/scripted_effects/nomads_effects.txt` (5271, 5290) имя копируется из флотилии. Опыт передаёт сначала государство, затем проект. Вариант удаления с параметрами есть в `common/scripted_effects/psionic_auras_scripted_effects.txt` (777).
- [Условия](archive/0.0.11/mod/common/scripted_triggers/rbg_ssm_4k_ref_name.txt) проверяют тип, `num_ships`, `owner`, `leader`, `has_fleet_flag`, доступность ссылок и совпадение игрока. Справка — `effects.log`, `triggers.log`, `scopes.log` в `logs/script_documentation`.
- В `localizations.log` у `Fleet` доступны `GetName` и `GetNamePersistent`, у `Dead Fleet` указан `GetName`. [Русский текст](archive/0.0.11/mod/localisation/russian/rbg_ssm_4k_ref_l_russian.yml) использует ключи `military_station_small` и `CLOSE` из `main_1_l_russian.yml` и ссылки на полученные образцы. Доступ к имени удалённой флотилии требует проверки в игре.

## Ссылки 0.0.5

- [Регистрация событий](archive/0.0.11/mod/common/on_actions/rbg_ssm_4k_ref_probe.txt) дополняет `on_ship_designed` и `on_single_player_save_game_load` из `common/on_actions/00_on_actions.txt`. При сохранении проекта областью служит государство. При загрузке обработчик без начальной области выбирает игрока через `every_country`.
- [События](archive/0.0.11/mod/events/rbg_ssm_4k_ref_probe.txt) используют `every_owned_ship`, `design`, `any_owned_design`, `save_event_target_as` и `GetDesignName` построенной платформы. Единственная установка `set_design_flag` выполняется при старте. Завершение вызывает `remove_design_flag` на отмеченных проектах владельца. Ванильный пример работы с метками расположен в `common/specialist_subject_perks/00_specialist_subject_perks.txt`.
- [Условия](archive/0.0.11/mod/common/scripted_triggers/rbg_ssm_4k_ref_probe.txt) проверяют игрока, владельца и тип проекта через `is_ai`, `is_multiplayer`, `is_same_value`, `has_ship_owner_type` и `is_ship_size = military_station_small`.
- [Сверка](archive/0.0.11/mod/common/scripted_effects/rbg_ssm_4k_ref_probe.txt) использует `every_owned_design`, `has_design_flag`, `exists` и `is_same_value`. Временные счётчики удаляются через `clear_variables`. Области `FROM` и `last_created_design` проверяются до основной сверки. Источники по областям и функциям — `scopes.log`, `triggers.log`, `effects.log` и `localizations.log` из `logs/script_documentation`.

## Ссылки 0.0.3

- [Каталог](archive/0.0.11/mod/common/scripted_effects/rbg_ssm_4k_ref.txt) использует условия `potential` из `common/starbase_modules/00_starbase_modules.txt` для `shipyard`, `astromining_bay`, `anchorage` и `solar_panel_network`. Источник `is_normal_starbase` — `common/scripted_triggers/00_scripted_triggers.txt`.
- `capital_scope.solar_system.starbase` и `is_owned_by` проверяют базу. `count_starbase_modules` учитывает готовые и строящиеся `beastport` в системе. `has_civic` и `has_technology` проверяют `civic_machine_astromining_drones` и `tech_solar_panel_network` у владельца.
- Для прохода используются `while`, `set_variable`, `change_variable`, `check_variable` и `clear_variable`. [Переключатель](archive/0.0.11/mod/common/button_effects/rbg_ssm_4k_ref.txt) использует `has_country_flag`, `set_country_flag` и `remove_country_flag`. Для идентификации модулей используются четыре существующие системы.
- Добавлены ключи `sm_astromining_bay` и `sm_solar_panel_network` из `main_2_l_english.yml` и `main_2_l_russian.yml`. [Значки](archive/0.0.11/mod/interface/rbg_ssm_4k_ref.gfx) ссылаются на `gfx/interface/icons/modules/sb_mining_terminal.dds` и `gfx/interface/icons/modules/spaceport_module_solar_panels.dds` по определениям `interface/icons.gfx`.

## Ссылки 0.0.2

К списку ниже добавлены переходы `star` от системы к главной звезде и `solar_system` обратно. Проверка `is_scope_type = planet` отличает главную звезду от объекта другого типа. Системы и звёзды остаются без изменений.

## Ссылки 0.0.1

- [Событие](archive/0.0.11/mod/events/rbg_ssm_4k_ref.txt) использует `country_event`, `custom_gui` и `custom_gui_option`. [Окно](archive/0.0.11/mod/interface/rbg_ssm_4k_ref.gui) использует штатные элементы `interface/diplomacy_event_view.gui` и `effectButtonType`.
- [Скрипты](archive/0.0.11/mod/common/scripted_effects/rbg_ssm_4k_ref.txt) используют `every_system`, `save_global_event_target_as`, `exists`, `is_same_value`, `clear_global_event_target` и `log`. Две существующие системы служат для сравнения ссылок. Скрипты не меняют их свойства.
- [Локализация](archive/0.0.11/mod/common/scripted_loc/rbg_ssm_4k_ref.txt) использует `defined_text` и штатные ключи `sm_shipyard`, `sm_anchorage`, `STARBASE_MODULES`, `BLANK_STRING`, `CLOSE`.
- [Значки](archive/0.0.11/mod/interface/rbg_ssm_4k_ref.gfx) ссылаются на `gfx/interface/icons/modules/sb_shipyard.dds` и `gfx/interface/icons/modules/sb_anchorage.dds`. Текстуры остаются в каталоге игры.
