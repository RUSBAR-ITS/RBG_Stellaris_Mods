# RBG_SSM_4K 0.5.0 — затронутые ванильные объекты

## Оглавление

- [Редизайн 0.5.0](#редизайн-050)
- [История до 0.4.0 включительно](#история-до-040-включительно)
- [Станции 0.4.0](#станции-040)
- [Станции 0.3.6](#станции-036)
- [Проверка станции 0.3.2](#проверка-станции-032)
- [Версия 0.3.0](#версия-030)
- [Проба 0.2.5](#проба-025)
- [Проба 0.2.4](#проба-024)
- [Проба 0.2.3](#проба-023)
- [Проба 0.2.2](#проба-022)
- [Проба 0.2.1](#проба-021)
- [Окно базы](#окно-базы)
- [Игровые данные и функции](#игровые-данные-и-функции)
- [Проекты и заказ](#проекты-и-заказ)
- [Локализация](#локализация)
- [Диагностические копии 0.1.6 и 0.1.7](#диагностические-копии-016-и-017)

[English](VANILLA_CHANGES_EN.md) · [Инструкция](README_RU.md) · Stellaris 4.6.2 (9281), `v4.6.*`

## Редизайн 0.5.0

- [Окно станции](../../RBG_SSM_4K/mod/interface/zz_rbg_ssm_4k_starbase_view.gui) определяет `starbase_view`. Кнопки открывают [редактор](../../RBG_SSM_4K/mod/interface/rbg_ssm_4k_editor.gui) и [окно цены](../../RBG_SSM_4K/mod/interface/rbg_ssm_4k_manual_price.gui) через `custom_gui` и события `rbg_ssm_4k.1` и `rbg_ssm_4k.2`.
- [Таблицы классов](../../RBG_SSM_4K/mod/interface/zz_rbg_ssm_4k_ship_classes.gfx) задают `GFX_ship_class_medium` и `GFX_ship_class_small`. Кадр 71 обозначает проект шаблона. [Значки](../../RBG_SSM_4K/mod/interface/rbg_ssm_4k_icons.gfx) и [ресурсы резерва](../../RBG_SSM_4K/mod/interface/rbg_ssm_4k_reserve.gfx) используют ссылки на текстуры игры и мода.
- [Служебные корпуса](../../RBG_SSM_4K/mod/common/ship_sizes/rbg_ssm_4k_orders.txt) участвуют в `starbase_defenses`. Показ и покупка используют `potential_construction` и `possible_construction`. Штатная очередь списывает стоимость и резерв, обрабатывает отмену. Отдельные категории, модификаторы и ресурсы обслуживают 30 номеров.
- [Обработчик](../../RBG_SSM_4K/mod/common/on_actions/rbg_ssm_4k_orders.txt) подключает [событие](../../RBG_SSM_4K/mod/events/rbg_ssm_4k_order_bindings.txt) `rbg_ssm_4k.3` к `on_ship_built`. [Завершение](../../RBG_SSM_4K/mod/common/scripted_effects/rbg_ssm_4k_orders.txt) работает с `fleet.starbase`, вызывает `set_starbase_module`, `set_starbase_building`, `create_ship`, `add_resource`, `delete_ship` и `create_message`.
- [Уведомления](../../RBG_SSM_4K/mod/common/message_types/rbg_ssm_4k_orders.txt) используют `GFX_message_other_construction_spaceport`. При отказе или пропуске используется `FLEET_BUILD_ORDER_CANCELED_MESSAGE_TYPE`. [Перечень исходных игровых объектов редизайна](../RBG_SSM_4K_REF/VANILLA_CHANGES_RU.md) описывает привязки до смены префикса.

## История до 0.4.0 включительно

Далее приведены сведения о прежних выпусках. Инструкции по их сборке, включению и проверке относятся только к указанным версиям.

## Станции 0.4.0

SSM использует прежние точки подключения игры. В основной поставке 30 ресурсов `rbg_ssm_4k_reserve_1` … `rbg_ssm_4k_reserve_30` из `common/strategic_resources` участвуют в штатной цене 30 служебных проектов. Штатная очередь списывает единицу при заказе и возвращает её при отмене. При завершении SSM возвращает единицу плательщику. Значки и подписи принадлежат моду. Обычные платформы и пушки, ванильные файлы и обе сборки без резерва этих ресурсов не получают. Общие эффекты, проверки покупки и локализация меняют только определения SSM.

## Станции 0.3.6

На кольце SSM проверяет условия `planet` и `planet?` из `potential` шести сооружений при расчёте достройки. Для `transit_hub`, `communications_jammer`, `disruption_field` и `command_center` используется системная проверка `count_starbase_buildings` с `include_being_constructed = yes` по собственному типу. У командного центра нужен уровень `orbital_ring_tier_3`, у транзитного узла — своя колония в системе. [Правила](TZ_RING_CONFLICTS_RU.md) действуют в скриптах SSM. Файлы игры не меняются.

Редактор использует заголовки `modules_info_header` и `buildings_info_header` в представлении `starbase_view` ESS 4K. Для кольца и дальней цитадели проверяются `starbase`, `ship`, `fleet`, `owner` и уровень объекта. Для заголовка кольца редактор сохраняет ссылку на `starbase.planet`. При закрытии он удаляет ссылку, только если она существует. Переход от системы к главной базе для этих двух типов исключён.

- Под `common/` используются `starbase_levels/02_orbital_ring_levels.txt`, `starbase_levels/04_space_citadel_levels.txt`, `ship_sizes/00_orbital_rings.txt`, `ship_sizes/00_space_citadel.txt`, `ship_sizes/00_starbases.txt`, `scripted_triggers/00_scripted_triggers.txt` и `scripted_triggers/05_scripted_triggers_biogenesis.txt`. Условия и цены берутся из `starbase_modules/` и `starbase_buildings/`. [Каталог](CATALOG_RING_CITADEL_RU.md) перечисляет затронутые определения.
- Используются `has_building`, `has_building_construction`, `has_holding`, `owner.overlord`, `holding_orbital_assembly_complex`, `tech_titans` и `influence`. Вместимость рядов и очередь читает ESS. Ограничения планеты проверяются на планете кольца.
- Общий обработчик `on_ship_built` проверяет 30 служебных корпусов SSM. Цель выдачи определяется через `fleet.starbase`. Применяются `set_starbase_module`, `set_starbase_building`, `create_ship`, `create_message` и `delete_ship`. Эффекты `on_finished` отдельно не вызываются. У 01 и 02 каждого типа собственный резерв. Пробные корпуса 0.3.2 исключены.

Файлы Stellaris, ESS и RB_ST не меняются.

## Проверка станции 0.3.2

В пробной сборке в окне `starbase_view` добавлены кнопки в `modules_info_header` и `buildings_info_header`. По отдельному обработчику `on_ship_built` из `common/on_actions/00_on_actions.txt` проверять только три служебных корпуса. Четвёртый служит для проверки `fleet.create_ship` и скрыт из строительства. Используются `starbase_defenses`, `starbases`, `fleet.starbase`, глобальные цели, `create_ship` и `delete_ship`. Платформы игрока, штатные проекты, модули и сооружения обработчик не меняет.

Для выдачи пробных проектов используются `add_global_ship_design` и `create_ship_design` с готовыми именами. Условия `allow` кнопок выводят статус через `custom_tooltip` и `fail_text`. Состав ванильных файлов в 0.3.2 не менялся.

Для имён и подсказок используются `orbital_ring`, `STARBASE_DEFENSES_TAB` и `STARBASE_DEFENSES`. Входы генератора по уровням, вместимости, условиям и ресурсам перечислены в [ТЗ](TZ_RING_CITADEL_RU.md#порядок-реализации). Расширенные расчёты в игровой пробе не включены.

## Версия 0.3.0

Состав затронутых файлов и функций совпадает с [0.2.5](#проба-025). В основной поставке изменён номер версии. Изученные для [следующего этапа](TZ_RING_CITADEL_RU.md) уровни, корпуса и оборудование колец и дальних цитаделей не изменены.

## Проба 0.2.5

- [Уведомление SSM](TZ_025_RU.md) добавлено в отдельном `common/message_types/rbg_ssm_4k_orders.txt`. Источник значка `GFX_message_other_construction_spaceport`, звука `advisor_notification_construction_complete` и метки `ping_notification_green` — `STARBASE_CONSTRUCTION_MESSAGE_TYPE` в `common/message_types/00_message_types.txt`. Настройка `rbg_ssm_4k_completed_setting` относится к категории `economy`.
- В обработчике `on_ship_built` эффект `create_message` выполняется у владельца. Имя берётся из области базы `prev`, цель перехода — `root.solar_system`. Отдельный тип `rbg_ssm_4k_completed` сохраняет штатные настройки строительства. Ванильные файлы не переопределяются.

## Проба 0.2.4

- [Правила оснащения](TZ_EQUIPMENT_RULES_RU.md) опираются на `common/starbase_modules/00_starbase_modules.txt`, `01_starbase_weapon_modules.txt` и `common/starbase_buildings/00_starbase_buildings.txt`. В редакторе проверяется количество готовых модулей без строящихся, а порядок групп заменяет проверку `starbase_buildable_is_in_queue_before` внутри одного заказа SSM. Зверопорт выше драконьего инкубатора учитывается только внутри SSM.
- Для системных конфликтов использованы `count_starbase_modules` с учётом очереди и ванильные `system_has_storm_repelling_tech` и `system_has_storm_attraction_tech` из `common/scripted_triggers/00_scripted_triggers.txt`. Для локальных конфликтов используются `has_starbase_module` и `has_starbase_building`. Подсказки ссылаются на `sm_*` и `system_has_storm_*_tech_tt`. Новых замен ванильных файлов нет.

## Проба 0.2.3

- В `common/scripted_loc/rbg_ssm_editor.txt` число из `value:rbg_ssm_4k_missing` передаётся через поле `value` блока `defined_text`. Ванильный пример `GetMinerVar1` находится в `common/scripted_loc/00_scripted_loc.txt` и `localisation/english/infernals_l_english.yml`. В подсказке заказа используется область `This` выбранной базы.
- В `common/scripted_triggers/rbg_ssm_4k_buttons.txt` вынесены повторяющиеся условия кнопок. Они и общие эффекты расчёта цен используют `optimize_memory`. Проверка черновика использует `is_variable_set`, журнал выдачи читает переменные владельца. Ванильные файлы и набор замен не изменены.

## Проба 0.2.2

- Добавлен `interface/rbg_ssm_4k_reserve.gfx` по образцу `interface/resources.gfx` и `interface/texticons.gfx`. Цветной и серый варианты 34 × 34, крупный 58 × 58. В `gfx/interface/icons/resources/` и `gfx/interface/icons/modifiers/` лежат только собственные файлы для двух резервов и их 16 модификаторов. Значки модификаторов имеют размер 45 × 45.
- Названия ресурсов ссылаются на ключи шаблонов. Описания используют суффикс `_desc` по аналогии с `minor_artifacts_desc`. Подстановки в `log` экранированы по образцу `common/scripted_effects/00_scripted_effects.txt`. Новых замен ванильных файлов нет.

## Проба 0.2.1

- В `interface/rbg_ssm_4k_editor.gui` сохранён служебный `heading`. Видимый `rbg_ssm_4k_editor_title` использует `rbg_ssm_heading`. Окна ванильных событий не изменены.
- Условие покупки использует `resource_stockpile_compare` и `complex_trigger_modifier` по образцу `common/script_values/07_script_values_shroud.txt`. Дефицит в локализации вычисляется через `check_variable_arithmetic`. Использован ключ `DESIGN_IS_BUILDING`.
- Добавлены два собственных определения в `common/strategic_resources` по схеме `00_strategic_resources.txt`. Служебные корпуса 01 и 02 включают по одной единице. Используются `set_resource`, `add_resource`, `save_global_event_target_as` с индексом базы, `on_ship_built`, `used_defense_platform_capacity_percent`. Возврат при отмене остаётся у движка.
- Ставки используют существующие обработчики `on_tech_increased` и `on_single_player_save_game_load`. Вариант с RB_ST дополнительно проверяет `rb_st_soviet_technology`. Новых ванильных замен нет. Эффекты `on_finished` по-прежнему выполняет игра.

## Окно базы

В четырёх списках редактора используется автоскрытие через `autohide_scrollbars`. Образец настройки `scroll_wheel_factor` взят из окон соглашений в `interface/galaxy_view.gui`. Этот файл остаётся без изменений. Вложенная область `rbg_ssm_group_labels` движется вместе с составом и не задаёт отдельную полосу. Обе сетки ESS сохранены. В SSM 4K значение `scroll_wheel_factor` равно 16.

[Отдельное окно](../../RBG_SSM_4K/mod/interface/rbg_ssm_4k_editor.gui) использует `moveable = yes`. У каждого списка есть `background` со спрайтом `GFX_invisible`. Полоса `right_vertical_slider_thick` находится в пределах списка. Общие определения полос и окон событий не изменены.

В [0.0.23](TZ_WRAP_RU.md) названия в `effectButtonType` используют `multiline = yes` и `vertical_alignment = center`. Ванильный пример переноса текста кнопки есть в `interface/anomaly_view.gui`. Игра обрабатывает эти свойства через `buttonType`. Разметка изменена только в `interface/rbg_ssm_4k_editor.gui` мода.

В [0.0.22](TZ_ICONS_RU.md) редактор использует `orientation = center` и `origo = center` по образцу `DiplomaticEventWindow` из `interface/diplomacy_event_view.gui`. Начальные координаты больше не зависят от `starbase_side_view`. Изменены размеры и положение элементов собственного окна SSM, включая `EVENT_DIPLO`. Кнопка вызова на станции, ванильные текстуры и привязки события сохранены.

[Файл интерфейса](../../RBG_SSM_4K/mod/interface/zz_rbg_ssm_4k_starbase_view.gui) переопределяет только объект `starbase_view` из ванильного `interface/starbase_view.gui`. За основу взято [окно ESS 4K](../../RBG_ESS_4K/mod/interface/zz_rbg_ess_4k_starbase_view.gui). В `modules_info_header` добавлена кнопка `rbg_ssm_launch`. Определения `starbase_side_view`, отдельных ячеек и обработчики Бюро остаются у зависимостей.

[Событие редактора](../../RBG_SSM_4K/mod/events/rbg_ssm_4k_editor.txt) `rbg_ssm_4k.2` использует `country_event`, `diplomatic`, `custom_gui`, `custom_gui_option`, `force_open` и `auto_opens`. Сверены ванильные `events/biogenesis_crisis_events.txt` и `interface/diplomacy_curator_event_view.gui`. Названия `heading`, `close`, `EVENT_DIPLO`, `option_list`, `option_button` и служебных элементов дипломатии нужны для привязок игры. Штатное действие `CANCEL` назначено через `default_hide_option`, `SAVE` проверяет доступность записи. В `after` очищается сеанс.

В 0.0.19 скрытые элементы согласованы с `DiplomaticEventWindow` из `interface/diplomacy_event_view.gui`. Элементы `portrait/portrait` и `portrait_background/portrait` используют `GFX_portrait_gamesetup_mask` и `GFX_portrait_character` типа `portraitType` из `interface/core.gfx`. Для `empire_flag` используется `GFX_empire_flag_128` типа `flagSpriteType` из `interface/game_setup/customization.gfx`. Остальные скрытые элементы ссылаются на штатные спрайты из `interface/core.gfx`, `planet_view.gfx`, `fleet_view.gfx`, `galaxy_view.gfx` и `diplomacy_view.gfx`. Ванильные ресурсы остаются без изменений.

В 0.0.20 у `alien_message` заданы `maxHeight` и `scrollbartype = "standardtext_slider"` по образцу `interface/diplomacy_event_view.gui`. Штатная полоса из `interface/core.gui` остаётся за видимой областью редактора. Сверены фон сообщения, декоративные элементы, `empire_ethics_icons`, `leader_traits_box`, `leader_traits_label` и фон мнения. Окно дипломатии и определения полос в игре не переопределяются.

## Игровые данные и функции

- Пересчёт 0.1.8 (`events/rbg_ssm_4k_platform.txt`) подписан на `on_single_player_save_game_load` и `on_tech_increased` отдельным файлом. Используются `every_country`, `is_ai`, `is_multiplayer`, `last_increased_tech` и `has_technology`. Результат хранится в переменных страны. Новые строки используют `TECH_BASE_COST` и существующие ключи типов обороны.
- [Модель платформы](../../Instruments/RBG_SSM/platform_parts.py) читает в `common/` каталоги `ship_sizes`, `section_templates`, `component_slot_templates`, `component_templates` с `weapon_components.csv`, `inline_scripts`, `technology` и `scripted_variables`. Для поправок из `common/economic_categories/00_common_categories.txt` используются `starbase_defenses_build` и `ship_military_station_small` у владельца, включая поправки отдельных ресурсов. Для класса читается `shipclass_military_station_build_cost_mult` у владельца и корабля станции. Ванильные файлы не изменяются.
- [Расчёт 0.1.9](TZ_PLATFORM_ORDER_RU.md) использует обычные `ion_cannon` и `ION_CANNON_CORE`, обязательное орудие T, `tech_titans` и условия открытия деталей, включая `tech_archaeo_titan_beam`. Для пушек исключён `ship_military_station_small_cost_mult`. Обе ставки обновляются по тем же игровым событиям.

- Для повторных вызовов эффектов и условий используется `optimize_memory` по `common/scripted_effects/99_advanced_documentation.txt`. Внутри `modifier` у `script_values` действует ограничение в одну операцию. Расчёт количества и времени использует отдельные операции согласно `common/script_values/00_script_values.txt`.
- Генератор читает `common/starbase_modules/`, `common/starbase_buildings/`, `common/inline_scripts/`, `common/scripted_variables/`, `common/economic_categories/`, `interface/icons.gfx` и английскую и русскую локализацию. Из 251 определения выбраны 77 проектов обычных баз. [Текстовые значки](../../RBG_SSM_4K/mod/interface/rbg_ssm_4k_icons.gfx) ссылаются на игровые текстуры. Элементы не заменяют исходные проекты.
- Используются штатные элементы из `interface/core.gui`, `core.gfx`, `main.gfx`, `planet_view.gfx`, `fleet_view.gfx`, `keyicons.gfx` и `texticons.gfx`. Оформление 4K и шрифты предоставляют зависимости.
- Кнопки `effectButtonType` используют `common/button_effects`. Вход проверяет владельца, одиночный режим и пять размеров обычных баз из `common/starbase_levels/00_starbase_levels.txt`. Выбор корабля, флота или системы обрабатывается через `starbase`, игрок доступен через `from`. Обработчики редактора повторно проверяют `rbg_ssm_4k_session` перед действием и обращаются к базе через `event_target:rbg_ssm_4k_focus?`. При подготовке данных и расчёте заказа в 0.0.20 используются локальные проверки `exists = prev` и `exists = owner` с переходами `prev?` и `owner?`.
- Скриптовые эффекты работают с флагами и переменными империи под префиксом `rbg_ssm_`. Три обработчика перехода устанавливают `rbg_ssm_pending` напрямую. Запись и черновик разделены. Видимость выбранного номера хранится в черновике до сохранения. Область выбора проверяется через `switch` по `is_scope_type`. При открытии `save_global_event_target_as` запоминает базу. Сеанс проверяет `exists` и `is_owned_by = prev`. При закрытии `clear_global_event_target` удаляет ссылку. У четырёх контейнеров заданы `verticalScrollbar`, `right_vertical_slider_thick`, `smooth_scrolling` и `clipping`.

## Проекты и заказ

[Вкладка обороны](TZ_DEFENSE_LAYOUT_RU.md) использует `every_owned_design`, `count_owned_design`, `has_ship_owner_type`, `is_ship_size`, `save_global_event_target_as` и `clear_global_event_target`. Перед очисткой ссылки проверяется `exists`. В области владельца `random_owned_ship` находит экземпляр для `GetDesignName` с проверкой `design` через `is_same_value`. Наличие отдельно считает `count_owned_ship` во флоте базы через `fleet`. Определения `military_station_small`, `ion_cannon` и штатные значки `GFX_text_ship_size_military_station` и `GFX_text_ship_stats_damage` используются без замены.

С [0.1.4](TZ_DEFENSE_LAYOUT_RU.md#исправления-014) `NAND` проверяет, отсутствует ли подходящий экземпляр или недоступен ли проект. Для вычисления предела и выполнения сверки обе формулы задают числовое `base = 0` и читают переменные значения через `add`. Состав заменяемых ванильных файлов не изменился.

В [0.1.5](TZ_DEFENSE_QUOTE_RU.md) для вместимости используются `modifier` пяти корпусов баз, `station_modifier` и `triggered_station_modifier` в определениях `defense_grid`, `reloading_bay` и `archaeo_rampart`. Установленные объекты считаются с `include_being_constructed = no`. Поправки `starbase_defense_platform_capacity_add` и `starbase_defense_platform_capacity_mult` берутся у `owner`. Показания `ship` выводятся отдельно. Использованы `ceiling`, `trigger:used_defense_platform_capacity_percent` и `MOD_STARBASE_DEFENSE_PLATFORM_CAPACITY_ADD`. Для длительности читаются `base_buildtime` из обоих файлов корпусов, `common/scripted_variables/03_scripted_variables_ships.txt`, `shipclass_military_station_build_speed_mult`, `shipsize_military_station_small_build_speed_mult` и `shipsize_ion_cannon_build_speed_mult`. Для шаблона с обороной `possible_construction` сохраняет отказ с подсказкой. Новых замен игровых файлов нет.

- [Десять корпусов](../../RBG_SSM_4K/mod/common/ship_sizes/rbg_ssm_4k_orders.txt), [секции](../../RBG_SSM_4K/mod/common/section_templates/rbg_ssm_4k_orders.txt) и [проекты](../../RBG_SSM_4K/mod/common/global_ship_designs/rbg_ssm_4k_orders.txt) добавлены отдельно. В качестве основы использованы `common/ship_sizes/00_starbases.txt`, `common/section_templates/starbase.txt`, `common/global_ship_designs/000_documentation.txt` и штатные модели ионной пушки. Секции не вооружены. Обязательные группы и компоненты сверены с `starfire_cannon` из `common/ship_sizes/28_infernals_ships.txt` и `NAME_Starfire_Cannon` из `common/global_ship_designs/global_ship_designs.txt`. Все проекты используют `ION_CANNON_ZERO_POINT_REACTOR`, `SENSOR_1` и `COMBAT_COMPUTER_PLATFORM_ADVANCED` при `components_add_to_cost = no`.
- `every_owned_design`, `any_owned_design`, `count_owned_design` и `is_ship_size` проверяют связь с корпусом. С 0.0.24 при открытии окна `rbg_ssm_start` проверяет все десять номеров и для каждого недостающего проекта вызывает `add_global_ship_design` по примеру `common/fallen_empires/00_fallen_empire.txt`. Затем выполняются `create_ship_design`, `set_auto_upgrade_components` и `add_ship_design`. Штатные проекты и конструктор не изменяются.
- В [локальной сборке 0.0.24](TZ_AUTO_DESIGNS_RU.md) файл `interface/zz_rbg_ssm_4k_ship_classes.gfx` переопределяет `GFX_ship_class_medium` и `GFX_ship_class_small` из `interface/icons.gfx`. Две таблицы Proper 4K UI расширены кадром 71 для `rbg_ssm_template_01`…`10`. Кадры 1–70, в том числе 26 у `ion_cannon`, сохранены. Общие спрайты используются и вне обороны.
- Для каждого номера 01–10 ключи `success_text` и `fail_text` в `possible_construction` выводят [сводку](TZ_AUTO_DESIGNS_RU.md#подсказка-заказа). `ship?` получает копию чисел расчёта базы для `This`. Через `This.Owner` доступны цели, через `starbase` проверяются местные условия. Сохранены `BUILDABLE_SHIP_NAME` и штатное описание корпуса. Общие ключи локализации не менялись.
- У всех проектов убран `is_special_buildable = yes`. В `common/country_types/00_country_types.txt` у обычной империи `default` параметр `uses_special_buildables` по умолчанию выключен. SSM не меняет типы империй и правила игры.
- Все проекты используют обычные правила выбора стиля. Поле `graphical_culture` не задано.
- Все корпуса используют `potential_construction` для проверки базы, сохранённого флажка владельца и наличия ровно одного проекта соответствующего типа. `possible_construction` проверяет состав, недостающие количества, доступность рядов и `used_defense_platform_capacity_percent` по [условиям заказа](../../RBG_SSM_4K/mod/common/scripted_triggers/rbg_ssm_4k_orders.txt). С 0.1.1 каждый номер проверяет собственный расчёт на выбранной базе и доступность ресурсов. Для обороны `log` записывает ожидаемое и фактическое число экземпляров каждого заказанного проекта.
- При завершении сохраняются проверки `is_scope_type`, `has_starbase_size`, значения ESS `rbg_ess_capacity`, `count_starbase_modules` и `count_starbase_buildings`. В основе выбора базы лежат `military_station_small` из `common/ship_sizes/00_ship_sizes.txt` и `ion_cannon` из `common/ship_sizes/00_starbases.txt`.
- Расчёт (`common/script_values/rbg_ssm_4k_plan.txt`) использует `complex_trigger_modifier`, `check_variable_arithmetic` и `rbg_ess_count_committed` для сравнения количества с очередью и без неё. Условия (`common/scripted_triggers/rbg_ssm_4k_plan.txt`) проверяют `has_technology`, `tech_hydroponics`, `tech_interstellar_fleet_traditions`, `has_starbase_module` и обычный `beastport` в `solar_system`. Орбитальный `orbital_ring_beastport` не учитывается. Для обычных баз используются `potential`, `possible`, `empire_limit` и `abort_construction_trigger`. Ссылки `starbase_buildable_is_in_queue_before` учитывают порядок групп. При необходимости установить проект с непроверенным `on_finished` покупка закрыта.
- Для `empire_limit = 1` из `common/starbase_buildings/00_starbase_buildings.txt` проверка `count_starbase_buildings` выполняется в области `owner` с `type` и `include_being_constructed = yes`. В [правиле пропуска](TZ_EMPIRE_LIMIT_RU.md) этот подсчёт заменяет обход `any_system_within_border`. Подсчёт уже установленного на выбранной базе остаётся в области `starbase` без очереди.
- [Дополнительный обработчик](../../RBG_SSM_4K/mod/common/on_actions/rbg_ssm_4k_orders.txt) расширяет `on_ship_built` из `common/on_actions/00_on_actions.txt`. Событие (`events/rbg_ssm_4k_orders.txt`) отмечает обработанный корабль флагом, проверяет `fleet.starbase` и владельца, вызывает `set_starbase_module` или `set_starbase_building` с явными номерами `slot` от 1 до 300 и удаляет только служебный экземпляр через `delete_ship`. Штатные обработчики остаются в игре.
- При `on_ship_built` единый заказ сверяет недостачу и вместимость. `create_ship` в области `fleet` базы получает `design` через сохранённый `event_target` и `graphical_culture = owner`. `count_owned_ship` сверяет результат по проектам. Выданные экземпляры остаются во флоте базы.
- Установка (`common/scripted_effects/rbg_ssm_4k_plan.txt`) использует переменные базы и `while`. Для каждой группы с положительной недостачей `count` получает значение переменной базы. Пример передачи переменной есть в `events/assimilation_events.txt`. При отказе или недостаче `create_message` адресует владельцу уведомление типа `FLEET_BUILD_ORDER_CANCELED_MESSAGE_TYPE` из `common/message_types/00_message_types.txt` с привязкой к `root.solar_system`.

- [Категории заказов](../../RBG_SSM_4K/mod/common/economic_categories/rbg_ssm_4k_orders.txt) независимы от ванильных категорий. Все десять проектов используют `generate_add_modifiers = { cost }` и [местные модификаторы](../../RBG_SSM_4K/mod/common/static_modifiers/rbg_ssm_4k_orders.txt) для десяти ресурсов и отдельные поправки скорости от `shipsize_rbg_ssm_template_01_build_speed_mult` до `shipsize_rbg_ssm_template_10_build_speed_mult`. Исходные цены и сроки определяют `resources.cost`, `resources.category`, `construction_days` и [модификаторы компонентов](../RBG_SSM/TZ_CATALOG_RU.md#модификаторы-выбранной-базы).
- Расчёт на базе (`common/scripted_effects/rbg_ssm_4k_economy.txt`) и проверка заказа (`common/scripted_triggers/rbg_ssm_4k_economy.txt`) используют `owner.modifier:`, `ship.modifier:` для сопоставления, `shipclass_military_station_build_speed_mult`, `hide_presence_starbase_modifier`, `add_modifier`, `has_modifier`, `remove_modifier` и `clear_on_owner_change`. Перед покупкой `resource_stockpile_compare` проверяет запас каждого требуемого ресурса, а `CANNOT_AFFORD` выводится вместе с его названием. Расход выполняет штатная очередь.

## Локализация

Редактор использует `defined_text`, `event_target:rbg_ssm_4k_focus.GetName` и `event_target:rbg_ssm_4k_focus.Owner`. Номер берётся из `[event_target:rbg_ssm_4k_focus.Owner.rbg_ssm_number]`. Названия проектов и секций ссылаются на локализацию соответствующего корпуса. В игре используются `SHIP_DESIGN` и `STARBASE_DEFENSES_TAB`. Ванильные строки не переопределены. Подсказки запрета покупки используют `custom_tooltip` с `fail_text` и строки `sm_shipyard`, `sm_beastport`, `military_station_small`. Для предупреждения и тестовой цены используется `custom_tooltip_success`. Числа нехватки выводятся через `defined_text` на базе. Используются также `sm_fleet_academy`, `sm_crew_quarters`, `sm_hydroponics_bay`, `sm_trading_hub`, `sm_anchorage` и `DAYS`. Для сопоставления поправок служат `OWNER`, `COST` и переменные `rbg_ssm_d_read_*` в подсказке итогов.

## Диагностические копии 0.1.6 и 0.1.7

Только [опыт ручного сохранения](RESEARCH_MANUAL_DESIGN_RU.md) добавляет обработчики `on_single_player_save_game_load` и `on_ship_designed` к спискам из `common/on_actions/00_on_actions.txt`. События `rbg_ssm_4k_md.1`–`rbg_ssm_4k_md.4` используют `every_country`, `country_event`, `from`, `last_created_design`, `is_scope_type` и `log`. Обход и сравнение используют `every_owned_design`, `any_owned_design`, `count_owned_design`, `has_ship_owner_type`, `is_ship_size` и `is_same_value`.

Ссылки хранятся через `save_event_target_as`, `save_global_event_target_as` и `clear_global_event_target`. У владельца используются числовые переменные, у образца — `set_design_flag` и `has_design_flag`. Журнал проверяет `GetDate`, `GetName`, `GetNamePersistent`, `GetDesignName` и `GetDesignNamePersistent`. Ванильные файлы и `interface/ship_designer.gui` из Proper 4K UI остаются без изменений.
