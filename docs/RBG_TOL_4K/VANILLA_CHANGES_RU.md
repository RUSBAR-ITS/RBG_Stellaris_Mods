# Compact Outliner 4K — затронутые ванильные файлы и функции

## Оглавление

- [Шаблоны](#шаблоны)
- [Границы изменений](#границы-изменений)

## Шаблоны

Версия 0.0.4 для Stellaris `v4.6.*`. [Разметка мода](../../RBG_TOL_4K/mod/interface/zz_rbg_tol_4k_outliner.gui) заменяет отдельные шаблоны по именам. Полные ванильные файлы в поставку не входят.

В `interface/outliner.gui` установленной игры найдено 43 шаблона. Из 37 переопределений мода 36 соответствуют ванильным именам. Отдельный `outliner_member_waystation_entry_window` присутствует в UIOD и Proper 4K UI.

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

## Границы изменений

[Определения GFX](../../RBG_TOL_4K/mod/interface/rbg_tol_4k_outliner.gfx) добавляют два фона, две полосы прогресса и четыре спрайта значков. Фоны и полосы используют штатные шейдеры `gfx/FX/buttonstate_onlydisable.shader` и `gfx/FX/progress.shader`. Существующие GFX и определения лимитов очередей не заменяются.

Новые спрайты читают текстуры Proper 4K UI по игровым путям. Локальные шейдеры используют штатные `gfx/FX/constants.fxh`, `gfx/FX/buttonstate.fxh` и `gfx/FX/utils.fxh`. Подгонка рисунка действует только в перечисленных элементах «Обзора».

| Элемент и локальный шейдер | Спрайт | Исходная текстура |
|---|---|---|
| [Станции, верфи и значок станции у мегасооружений](../../RBG_TOL_4K/mod/gfx/FX/rbg_tol_4k_station.shader) | `GFX_rbg_tol_4k_station` | `gfx/interface/icons/starbase_outliner.dds` |
| [Типы армий](../../RBG_TOL_4K/mod/gfx/FX/rbg_tol_4k_army.shader) | `GFX_rbg_tol_4k_army` | `gfx/interface/planetview/army_icon.dds` |
| [Управление сектором](../../RBG_TOL_4K/mod/gfx/FX/rbg_tol_4k_manage_sector.shader) | `GFX_rbg_tol_4k_manage_sector` | `gfx/interface/buttons/outliner_manage_sectors.dds` |
| [Настройки сектора](../../RBG_TOL_4K/mod/gfx/FX/rbg_tol_4k_settings.shader) | `GFX_rbg_tol_4k_settings` | `gfx/interface/buttons/outliner_sector_settings.dds` |

У значков `GFX_sector_cap_icon`, `GFX_colonies` и `GFX_waystation_network_outliner` изменены параметры отображения в GUI. Значки очередей строительства и счётчика станций используют прежние спрайты.

Из Proper 4K UI загружаются следующие 7 шаблонов.

- Размеры и отступы — `outliner_window_margin`, `outliner_tooltip_offset`, `outliner_min_size`.
- Вкладка и управление — `tabs_gridbox_entry`, `outliner_controller_window`.
- Строки настроек и сортировки — `outliner_options_entry_window`, `outliner_rearrange_entry_window`.

[Руководство](README_RU.md) · [English](VANILLA_CHANGES_EN.md)
