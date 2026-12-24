# Compact Outliner 4K — затронутые ванильные файлы и функции

## Оглавление

- [Шаблоны](#шаблоны)
- [Границы изменений](#границы-изменений)
- [Привязки значков](#привязки-значков)

## Шаблоны

Версия 0.0.7 для Stellaris `v4.6.*`. [Разметка мода](../../RBG_TOL_4K/mod/interface/zz_rbg_tol_4k_outliner.gui) заменяет отдельные шаблоны по именам. Полные ванильные файлы в поставку не входят.

В `interface/outliner.gui` установленной игры найдено 43 шаблона. Из 41 переопределения мода 40 соответствуют ванильным именам. Отдельный `outliner_member_waystation_entry_window` присутствует в UIOD и Proper 4K UI.

- Панель и вкладки — `tabs_outliner_window`, `outliner_tab_window`, `observer_window_outliner`.
- Настройки и порядок — `outliner_options_window`, `outliner_rearrange_window`.
- Значки флотилии — `fleet_status_entry`, `ai_fleet_status_entry`.

- Заголовки — `outliner_title_entry_window`, `outliner_sector_title_entry_window`, `outliner_arkship_title_entry_window`.
- Планеты и секторы — `outliner_member_planet_entry_window`, `outliner_member_sector_entry_window`, `outliner_member_observation_post_entry_window`, `outliner_member_terraforming_entry_window`.
- Армии и флотилии — `outliner_member_army_entry_window`, `outliner_army_type_entry_window`, `outliner_member_fleet_entry_window`, `outliner_member_fleet_civilian_entry_window`.
- Станции и мегасооружения — `outliner_member_starbase_entry_window`, `outliner_member_shipyard_entry_window`, `outliner_member_waystation_network_entry_window`, `outliner_member_waystation_entry_window`, `outliner_member_megastructure_entry_window`.
- Ковчеги — `outliner_member_arkship_colony_entry_window`, `outliner_member_arkship_fleet_entry_window`, `outliner_member_arkship_starbase_entry_window`.
- Государство — `outliner_member_pop_faction_entry_window`, `outliner_member_integration_entry_window`, `outliner_member_situations_entry_window`, `outliner_member_ideology_entry_window`.
- Строительство и статусы — `outliner_member_planet_construction_entry_window`, `outliner_member_starbase_construction_entry_window`, `planet_or_starbase_status_entry`.
- Индикаторы очередей — `outliner_member_starbase_construction_entry_progress_bar_window`, `outliner_member_shipyard_construction_entry_progress_bar_window`, `outliner_member_arkship_construction_entry_progress_bar_window`.
- Наблюдатель — `observer_outliner_country_window`.
- Вкладки и управление — `tabs_gridbox_entry`, `outliner_controller_window`, `outliner_options_entry_window`, `outliner_rearrange_entry_window`.

## Границы изменений

Разметка сохраняет 37 прежних шаблонов и задаёт ещё четыре для местной графики кнопок, вкладок и уведомлений. Из Proper 4K UI по-прежнему наследуются только размеры и отступы окна в шаблонах `outliner_window_margin`, `outliner_tooltip_offset`, `outliner_min_size`. Лимиты очередей и правила игры сохранены.

[Спрайты](../../RBG_TOL_4K/mod/interface/rbg_tol_4k_outliner.gfx) используют два фона и девять полос, включая полосу планеты и шесть вариантов полос базы. Штатные шейдеры buttonstate_onlydisable и progress, маски анимации и текстуры полос из зависимостей подключаются по пути. Локальные шейдеры подгонки удалены. Сохранены варианты полос верфи 1–20 и ковчега 1–14.

Для уровней заменена неоднозначная ссылка с 10 кадрами в Proper 4K UI и 50 в UIOD. Местный набор содержит 50 номеров. У мегасооружения улучшение берёт второй кадр статусов флота. У классов кораблей, вторжения и платформы фиксированный исходный номер заменён самостоятельным рисунком.

В строках колоний `GFX_planet_type` использует кадры 68 × 68 из `interface/planet.gfx` Proper 4K UI. Для мегасооружений исходный `GFX_starbase_outliner` из `interface/icons.gfx` и 44 подставляемые текстуры из `interface/outliner.gfx` имеют размер кадра 59 × 67. Масштаб применяется только в трёх полях «Обзора». Центр остаётся на Y = 21.

## Привязки значков

Указаны шаблон и поле GUI, исходный спрайт 0.0.4 или наследуемого шаблона, размер кадра, число кадров и результат. В последнем столбце приведена часть имени после префикса GFX_rbg_tol_4k_. Для неё используется одноимённая DDS в gfx/rbg_tol_4k/ без GFX_ при масштабе 1. В квадратных скобках указан номер, явно заданный разметкой. Прочерк означает выбор движка. Для текста указана ширина поля. Таблица охватывает и условные значки, которые могут отсутствовать у конкретного объекта.

| Шаблон | Поле | Источник | Размер | Кадры | Вывод |
|---|---|---|---|---|---|
| `outliner_tab_window` | `options` | `GFX_outliner_options_button` | 40 × 40 | 1 | `options` |
| `outliner_tab_window` | `rearrange` | `GFX_button_sort_reorder_planets` | 40 × 40 | 3 | `reorder` |
| `observer_window_outliner` | `unobserve` | `GFX_outliner_unobserve_button` | 108 × 72 | 1 | `unobserve` |
| `outliner_options_window` | `close` | `GFX_close` | 68 × 68 | 3 | `close` |
| `outliner_options_window` | `notification_toggle_container.notification_checkbox` | `GFX_radio_button` | 58 × 58 | 4 | `radio` |
| `outliner_options_window` | `custom_tab_toggle_container.custom_tab_checkbox` | `GFX_radio_button` | 58 × 58 | 4 | `radio` |
| `outliner_options_window` | `planet_mode_container.planet_display_mode_spinner.spinner_upButton` | `scrollbar_leftbutton` | 39 × 39 | 1 | `previous` |
| `outliner_options_window` | `planet_mode_container.planet_display_mode_spinner.spinner_downButton` | `scrollbar_rightbutton` | 39 × 39 | 1 | `next` |
| `outliner_rearrange_window` | `close` | `GFX_close` | 68 × 68 | 3 | `close` |
| `fleet_status_entry` | `status` | `GFX_outliner_fleet_status` | 40 × 40 | 2 | `fleet_status` |
| `ai_fleet_status_entry` | `status` | `GFX_debug_ai_strategy` | 40 × 40 | 4 | `debug` |
| `outliner_sector_title_entry_window` | `sectors` | `GFX_sector_cap_icon` | 40 × 40 | 1 | `sector` |
| `outliner_member_observation_post_entry_window` | `observation_post_icon` | `GFX_ship_class_medium [13]` | 40 × 40 | 1 | `observation` [1] |
| `outliner_member_observation_post_entry_window` | `preftl_flag` | `GFX_empire_flag_32` | 40 × 40 | — | Игра, масштаб 0.6897 |
| `outliner_member_observation_post_entry_window` | `mission_icon` | `GFX_observation_mission_small` | 40 × 40 | 5 | `mission` |
| `outliner_member_observation_post_entry_window` | `gain_cost` | Текст игры | Поле 156 | — | Встроенный значок, если передан |
| `outliner_member_army_entry_window` | `planet_type` | `GFX_planet_type [1]` | 40 × 40 | 46 | `planet` [1] |
| `outliner_member_army_entry_window` | `fleet_status` | `GFX_fleet_status_icon` | 40 × 40 | 31 | `fleet` |
| `outliner_member_army_entry_window` | `invasion` | `GFX_alliance_vote_status [3]` | 40 × 40 | 1 | `invasion_check` [1] |
| `outliner_member_army_entry_window` | `army_power` | Текст игры | Поле 132 | — | Встроенный значок, если передан |
| `outliner_army_type_entry_window` | `icon` | `GFX_rbg_tol_4k_army` | 40 × 40 | 17 | `army` |
| `outliner_member_fleet_entry_window` | `fleet_status` | `GFX_fleet_status_icon` | 40 × 40 | 31 | `fleet` |
| `outliner_member_fleet_entry_window` | `alliance_icon` | `GFX_ship_class_small [16]` | 28 × 28 | 1 | `federation` [1] |
| `outliner_member_fleet_entry_window` | `leader_level` | `GFX_outliner_leader_level` | 28 × 22 | 50 | `level` |
| `outliner_member_fleet_entry_window` | `offensive_power` | Текст игры | Поле 132 | — | Встроенный значок, если передан |
| `outliner_member_fleet_entry_window` | `size_limit` | Текст игры | Поле 170 | — | Встроенный значок, если передан |
| `outliner_member_situations_entry_window` | `situations_progress_subview.middle_indicator` | `GFX_situation_middle_indicator` | 1 × 15 | 1 | `middle` |
| `outliner_member_situations_entry_window` | `situations_progress_subview.start_indicator` | `GFX_situation_start_indicator` | 10 × 15 | 1 | `start` |
| `outliner_member_situations_entry_window` | `situations_progress_subview.pin_icon` | `GFX_situation_progress_directions` | 40 × 40 | 4 | `direction` |
| `outliner_member_situations_entry_window` | `situation_icon_background` | `GFX_invisible` | 40 × 40 | — | Игра, масштаб 0.5556 |
| `outliner_member_situations_entry_window` | `situation_icon` | `GFX_invisible` | 40 × 40 | — | Игра, масштаб 0.5556 |
| `outliner_member_situations_entry_window` | `monthly_change` | Текст игры | Поле 116 | — | Встроенный значок, если передан |
| `outliner_member_planet_entry_window` | `colonize.icon` | `GFX_ship_class_small [14]` | 40 × 40 | 1 | `colony` [1] |
| `outliner_member_planet_entry_window` | `planet_type_icon` | `GFX_planet_type` | 40 × 40 | 46 | Игра, масштаб 0.5882353 |
| `outliner_member_planet_entry_window` | `designation_icon` | `GFX_colony_type` | 40 × 40 | 50 | `designation` |
| `outliner_member_planet_entry_window` | `leader_level` | `GFX_outliner_leader_level` | 28 × 22 | 50 | `level` |
| `outliner_member_planet_entry_window` | `planet_type_overlay_icon_bg` | `GFX_planet_icon_bg` | 28 × 28 | 1 | `backplate` |
| `outliner_member_planet_entry_window` | `designation_overlay_icon_bg` | `GFX_planet_icon_bg` | 28 × 28 | 1 | `backplate` |
| `outliner_member_planet_entry_window` | `planet_type_icon_overlay` | `GFX_invisible` | 28 × 28 | — | Игра, масштаб 0.411765 |
| `outliner_member_planet_entry_window` | `designation_icon_overlay` | `GFX_invisible` | 28 × 28 | — | Игра, масштаб 0.518519 |
| `outliner_member_planet_entry_window` | `occupied` | `GFX_occupation_flag_big` | 40 × 40 | 1 | `occupied` |
| `outliner_member_planet_entry_window` | `blockaded` | `GFX_planet_blockade` | 40 × 40 | 1 | `blockade` |
| `outliner_member_planet_entry_window` | `invasion` | `GFX_planet_invasion` | 40 × 40 | 1 | `invasion` |
| `outliner_member_planet_entry_window` | `revolting` | `GFX_planet_revolting` | 40 × 40 | 1 | `revolt` |
| `outliner_member_planet_entry_window` | `holding_flag` | `GFX_empire_flag_32` | 40 × 40 | — | Игра, масштаб 0.6897 |
| `outliner_member_planet_construction_entry_window` | `building` | `GFX_building_icon` | 40 × 40 | 1 | `building` |
| `outliner_member_planet_construction_entry_window` | `army` | `GFX_army_icons [1]` | 40 × 40 | 17 | `army` [1] |
| `outliner_member_fleet_civilian_entry_window` | `fleet_status` | `GFX_fleet_status_icon` | 40 × 40 | 31 | `fleet` |
| `outliner_member_fleet_civilian_entry_window` | `leader_level` | `GFX_outliner_leader_level` | 28 × 22 | 50 | `level` |
| `outliner_member_fleet_civilian_entry_window` | `stockpile_status` | Текст игры | Поле 111 | — | Встроенный значок, если передан |
| `outliner_member_pop_faction_entry_window` | `faction_icon` | `GFX_faction_icon_imperialist` | 40 × 40 | — | Игра, масштаб 0.3478 |
| `outliner_member_pop_faction_entry_window` | `pops_icon` | `GFX_faction_support_icon` | 40 × 40 | 1 | `support` |
| `outliner_member_pop_faction_entry_window` | `influence_label` | Текст игры | Поле 84 | — | Встроенный значок, если передан |
| `outliner_member_pop_faction_entry_window` | `approval_label` | Текст игры | Поле 80 | — | Встроенный значок, если передан |
| `outliner_member_sector_entry_window` | `cycle_colonies` | `GFX_colonies` | 40 × 40 | 1 | `colonies` |
| `outliner_member_sector_entry_window` | `disconnected_icon` | `GFX_sector_disconnect_icon` | 40 × 40 | 1 | `disconnect` |
| `outliner_member_sector_entry_window` | `missing_resource_icon` | `GFX_missing_resources_icon` | 40 × 40 | 1 | `shortage` |
| `outliner_member_sector_entry_window` | `manage_sector` | `GFX_rbg_tol_4k_manage_sector` | 40 × 40 | 3 | `manage_sector` |
| `outliner_member_sector_entry_window` | `settings` | `GFX_rbg_tol_4k_settings` | 40 × 40 | 3 | `settings` |
| `outliner_member_integration_entry_window` | `flag` | `GFX_empire_flag_32` | 40 × 40 | — | Игра, масштаб 0.6897 |
| `outliner_member_terraforming_entry_window` | `type_start` | `GFX_planet_type [1]` | 40 × 40 | 46 | `planet` [1] |
| `outliner_member_terraforming_entry_window` | `type_target` | `GFX_planet_type [1]` | 40 × 40 | 46 | `planet` [1] |
| `outliner_member_starbase_entry_window` | `type` | `GFX_rbg_tol_4k_station` | 40 × 40 | 16 | `station` |
| `outliner_member_starbase_entry_window` | `military_power` | Текст игры | Поле 132 | — | Встроенный значок, если передан |
| `outliner_member_arkship_colony_entry_window` | `colonize.icon` | `GFX_ship_class_small [14]` | 40 × 40 | 1 | `colony` [1] |
| `outliner_member_arkship_colony_entry_window` | `planet_type_icon` | `GFX_planet_type` | 40 × 40 | 46 | Игра, масштаб 0.5882353 |
| `outliner_member_arkship_colony_entry_window` | `designation_icon` | `GFX_colony_type` | 40 × 40 | 50 | `designation` |
| `outliner_member_arkship_colony_entry_window` | `leader_level` | `GFX_outliner_leader_level` | 28 × 22 | 50 | `level` |
| `outliner_member_arkship_colony_entry_window` | `planet_type_overlay_icon_bg` | `GFX_planet_icon_bg` | 28 × 28 | 1 | `backplate` |
| `outliner_member_arkship_colony_entry_window` | `designation_overlay_icon_bg` | `GFX_planet_icon_bg` | 28 × 28 | 1 | `backplate` |
| `outliner_member_arkship_colony_entry_window` | `planet_type_icon_overlay` | `GFX_invisible [1]` | 28 × 28 | — | Игра, масштаб 0.411765 |
| `outliner_member_arkship_colony_entry_window` | `designation_icon_overlay` | `GFX_invisible` | 28 × 28 | — | Игра, масштаб 0.518519 |
| `outliner_member_arkship_colony_entry_window` | `occupied` | `GFX_occupation_flag_big` | 40 × 40 | 1 | `occupied` |
| `outliner_member_arkship_colony_entry_window` | `blockaded` | `GFX_planet_blockade` | 40 × 40 | 1 | `blockade` |
| `outliner_member_arkship_colony_entry_window` | `invasion` | `GFX_planet_invasion` | 40 × 40 | 1 | `invasion` |
| `outliner_member_arkship_colony_entry_window` | `revolting` | `GFX_planet_revolting` | 40 × 40 | 1 | `revolt` |
| `outliner_member_arkship_colony_entry_window` | `holding_flag` | `GFX_empire_flag_32` | 40 × 40 | — | Игра, масштаб 0.6897 |
| `outliner_member_arkship_fleet_entry_window` | `fleet_status` | `GFX_fleet_status_icon` | 40 × 40 | 31 | `fleet` |
| `outliner_member_arkship_fleet_entry_window` | `alliance_icon` | `GFX_ship_class_small [16]` | 28 × 28 | 1 | `federation` [1] |
| `outliner_member_arkship_fleet_entry_window` | `leader_level` | `GFX_outliner_leader_level` | 28 × 22 | 50 | `level` |
| `outliner_member_arkship_fleet_entry_window` | `offensive_power` | Текст игры | Поле 132 | — | Встроенный значок, если передан |
| `outliner_member_arkship_fleet_entry_window` | `size_limit` | Текст игры | Поле 170 | — | Встроенный значок, если передан |
| `outliner_member_arkship_starbase_entry_window` | `type` | `GFX_rbg_tol_4k_station` | 40 × 40 | 16 | `station` |
| `outliner_member_arkship_starbase_entry_window` | `military_power` | Текст игры | Поле 132 | — | Встроенный значок, если передан |
| `outliner_member_starbase_construction_entry_window` | `shipyard` | `GFX_ship_class_small [3]` | 40 × 40 | 1 | `yard` [1] |
| `outliner_member_starbase_construction_entry_window` | `hatchery` | `GFX_ship_class_small [19]` | 40 × 40 | 1 | `hatchery` [1] |
| `outliner_member_starbase_construction_entry_window` | `module` | `GFX_building_icon` | 40 × 40 | 1 | `module` |
| `outliner_member_starbase_construction_entry_window` | `building` | `GFX_building_icon` | 40 × 40 | 1 | `building` |
| `outliner_member_starbase_construction_entry_window` | `defense` | `GFX_army_icons [1]` | 40 × 40 | 1 | `defense` [1] |
| `outliner_member_starbase_construction_entry_window` | `upgrade` | `GFX_spaceport_upgrade` | 40 × 40 | 1 | `upgrade` |
| `outliner_member_megastructure_entry_window` | `icon` | `GFX_rbg_tol_4k_station [0]` | ≈ 35 × 40 | — | `GFX_starbase_outliner` [0] и подстановка игры, масштаб 0.597015 |
| `outliner_member_megastructure_entry_window` | `upgrade_icon` | `GFX_outliner_upgrade_icon` | 40 × 40 | 2 | `fleet_status` [2] |
| `observer_outliner_country_window` | `country` | `GFX_empire_flag_32` | 40 × 40 | — | Игра, масштаб 0.6897 |
| `observer_outliner_country_window` | `fighting` | `GFX_outliner_war_vs` | 40 × 40 | 2 | `war` |
| `observer_outliner_country_window` | `war_status_icon` | `GFX_diplomacy_status_war` | 40 × 40 | 2 | `war_state` |
| `observer_outliner_country_window` | `fleet_power` | Текст игры | Поле 132 | — | Встроенный значок, если передан |
| `observer_outliner_country_window` | `might` | Текст игры | Поле 132 | — | Встроенный значок, если передан |
| `observer_outliner_country_window` | `pops` | Текст игры | Поле 132 | — | Встроенный значок, если передан |
| `planet_or_starbase_status_entry` | `status` | `GFX_outliner_status` | 40 × 40 | 11 | `status` |
| `outliner_member_shipyard_entry_window` | `type` | `GFX_rbg_tol_4k_station` | 40 × 40 | 16 | `station` |
| `outliner_member_shipyard_entry_window` | `constructions.shipyard` | `GFX_ship_class_small [3]` | 40 × 40 | 1 | `yard` [1] |
| `outliner_member_waystation_network_entry_window` | `type` | `GFX_waystation_network_outliner` | 40 × 40 | 1 | `network` |
| `outliner_member_waystation_network_entry_window` | `stockpile_collection_icon` | `GFX_waystation_stockpile_local_collection` | 28 × 28 | 1 | `local` |
| `outliner_member_waystation_network_entry_window` | `waystation_count_icon` | `GFX_starbase_outliner [13]` | 40 × 40 | 16 | `station` [13] |
| `outliner_member_waystation_network_entry_window` | `stockpile_status` | Текст игры | Поле 111 | — | Встроенный значок, если передан |
| `outliner_member_waystation_entry_window` | `type` | `GFX_rbg_tol_4k_station` | 40 × 40 | 16 | `station` |
| `outliner_member_waystation_entry_window` | `stockpile_local_collection_icon` | `GFX_waystation_stockpile_local_collection` | 28 × 28 | 1 | `local` |
| `outliner_member_waystation_entry_window` | `stockpile_remote_collection_icon` | `GFX_waystation_stockpile_remote_collection` | 28 × 28 | 1 | `remote` |
| `outliner_member_waystation_entry_window` | `stockpile_status` | Текст игры | Поле 111 | — | Встроенный значок, если передан |
| `outliner_member_ideology_entry_window` | `ideology_flag_window` | `ideology_flag_window` | 40 × 40 | — | Контейнер флага |
| `outliner_member_ideology_entry_window` | `strength_change_icon` | `GFX_situation_progress_directions` | 40 × 40 | 4 | `direction` |
| `outliner_member_ideology_entry_window` | `strength_monthly_change` | Текст игры | Поле 94 | — | Встроенный значок, если передан |
| `tabs_gridbox_entry` | `tab_button_background_icon` | `GFX_button_pdx` | 135 × 52 | 2 | Игра выбирает вкладку |
| `tabs_gridbox_entry` | `button_overlay` | `GFX_outliner_tab_button_overlay` | 135 × 52 | 3 | `tab` |
| `tabs_gridbox_entry` | `notification_container.notification_background_regular` | `GFX_outliner_notification_background_normal` | 43 × 43 | 1 | `regular` |
| `tabs_gridbox_entry` | `notification_container.notification_background_critical` | `GFX_outliner_notification_background_critical` | 43 × 43 | 1 | `critical` |
| `outliner_controller_window` | `outliner_toggle_window.tabbed_outliner_toggle` | `outliner_button` | 103 × 67 | 3 | `tabbed` |
| `outliner_controller_window` | `outliner_toggle_window.observer_outliner_toggle` | `observer_outliner_button` | 103 × 67 | 3 | `observer` |
| `outliner_options_entry_window` | `disable` | `GFX_radio_button` | 58 × 58 | 4 | `radio` |
| `outliner_options_entry_window` | `up` | `GFX_button_up` | 50 × 50 | 3 | `up` |
| `outliner_options_entry_window` | `down` | `GFX_button_down` | 50 × 50 | 3 | `down` |
| `outliner_rearrange_entry_window` | `bottom` | `GFX_ui_button_bottom` | 50 × 50 | 3 | `bottom` |
| `outliner_rearrange_entry_window` | `top` | `GFX_ui_button_top` | 50 × 50 | 3 | `top` |
| `outliner_rearrange_entry_window` | `down` | `GFX_button_down` | 50 × 50 | 3 | `down` |
| `outliner_rearrange_entry_window` | `up` | `GFX_button_up` | 50 × 50 | 3 | `up` |
| `outliner_rearrange_entry_window` | `below_last_moved` | `GFX_button_sort_follow_list` | 50 × 50 | 3 | `below_last_moved` |
| `tabs_gridbox_entry` | `tab_button_background_icon` | `GFX_outliner_government_tab_button` | 135 × 52 | 2 | Подстановка вкладки |
| `tabs_gridbox_entry` | `tab_button_background_icon` | `GFX_outliner_politics_tab_button` | 135 × 52 | 2 | Подстановка вкладки |
| `tabs_gridbox_entry` | `tab_button_background_icon` | `GFX_outliner_ships_tab_button` | 135 × 52 | 2 | Подстановка вкладки |
| `tabs_gridbox_entry` | `tab_button_background_icon` | `GFX_outliner_structures_tab_button` | 135 × 52 | 2 | Подстановка вкладки |

[Руководство](README_RU.md) · [English](VANILLA_CHANGES_EN.md)
