# Compact Outliner 4K — затронутые ванильные файлы и функции

## Оглавление

- [Шаблоны](#шаблоны)
- [Границы изменений](#границы-изменений)

## Шаблоны

Версия 0.0.2 для Stellaris `v4.6.*`. [Разметка мода](../../RBG_TOL_4K/mod/interface/zz_rbg_tol_4k_outliner.gui) заменяет отдельные шаблоны по именам. Полные ванильные файлы в поставку не входят.

В `interface/outliner.gui` установленной игры найдено 43 шаблона. Из 30 переопределений мода 29 соответствуют ванильным именам. Отдельный `outliner_member_waystation_entry_window` присутствует в UIOD и Proper 4K UI.

- Заголовки — `outliner_title_entry_window`, `outliner_sector_title_entry_window`, `outliner_arkship_title_entry_window`.
- Планеты и секторы — `outliner_member_planet_entry_window`, `outliner_member_sector_entry_window`, `outliner_member_observation_post_entry_window`, `outliner_member_terraforming_entry_window`.
- Армии и флотилии — `outliner_member_army_entry_window`, `outliner_army_type_entry_window`, `outliner_member_fleet_entry_window`, `outliner_member_fleet_civilian_entry_window`.
- Станции и мегасооружения — `outliner_member_starbase_entry_window`, `outliner_member_shipyard_entry_window`, `outliner_member_waystation_network_entry_window`, `outliner_member_waystation_entry_window`, `outliner_member_megastructure_entry_window`.
- Ковчеги — `outliner_member_arkship_colony_entry_window`, `outliner_member_arkship_fleet_entry_window`, `outliner_member_arkship_starbase_entry_window`.
- Государство — `outliner_member_pop_faction_entry_window`, `outliner_member_integration_entry_window`, `outliner_member_situations_entry_window`, `outliner_member_ideology_entry_window`.
- Строительство и статусы — `outliner_member_planet_construction_entry_window`, `outliner_member_starbase_construction_entry_window`, `planet_or_starbase_status_entry`.
- Индикаторы очередей — `outliner_member_starbase_construction_entry_progress_bar_window`, `outliner_member_shipyard_construction_entry_progress_bar_window`, `outliner_member_arkship_construction_entry_progress_bar_window`.
- Наблюдатель — `observer_outliner_country_window`.

## Границы изменений

[Определения GFX](../../RBG_TOL_4K/mod/interface/rbg_tol_4k_outliner.gfx) добавляют два фона и две полосы прогресса. Используются штатные шейдеры `gfx/FX/buttonstate_onlydisable.shader` и `gfx/FX/progress.shader`. Существующие GFX и определения лимитов очередей не заменяются.

Из Proper 4K UI загружаются следующие 14 шаблонов.

- Размеры и отступы — `outliner_window_margin`, `outliner_tooltip_offset`, `outliner_min_size`.
- Окно и вкладки — `tabs_outliner_window`, `tabs_gridbox_entry`, `outliner_controller_window`, `outliner_tab_window`, `observer_window_outliner`.
- Значки флотилии — `fleet_status_entry`, `ai_fleet_status_entry`.
- Настройки и порядок — `outliner_options_window`, `outliner_options_entry_window`, `outliner_rearrange_window`, `outliner_rearrange_entry_window`.

[Руководство](README_RU.md) · [English](VANILLA_CHANGES_EN.md)
