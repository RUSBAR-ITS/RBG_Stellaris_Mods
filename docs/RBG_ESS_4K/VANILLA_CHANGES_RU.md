# Expanded Starbase Slots 4K — затронутые ванильные файлы и функции

## Оглавление

- [Уровни станций](#уровни-станций)
- [Вместимость](#вместимость)
- [Окна и графика](#окна-и-графика)

## Уровни станций

Версия 1.0.0 для Stellaris `v4.6.*`. Как и ESS 1.0.0, мод заменяет четыре файла в `common/starbase_levels/`. На последнем игровом уровне каждой цепочки поле `next_level` указывает на [технический уровень](../../RBG_ESS_4K/mod/common/starbase_levels/rbg_ess_technical_levels.txt). У цитадели сохранены ключи мест 5 и 6 из ESS.

| Файл | Игровой уровень | Технический уровень |
|---|---|---|
| [00_starbase_levels.txt](../../RBG_ESS_4K/mod/common/starbase_levels/00_starbase_levels.txt) | `starbase_level_citadel` | `rbg_ess_level_citadel` |
| [02_orbital_ring_levels.txt](../../RBG_ESS_4K/mod/common/starbase_levels/02_orbital_ring_levels.txt) | `starbase_level_orbital_ring_tier_3` | `rbg_ess_level_orbital_ring` |
| [04_space_citadel_levels.txt](../../RBG_ESS_4K/mod/common/starbase_levels/04_space_citadel_levels.txt) | `starbase_level_deep_space_citadel_3` | `rbg_ess_level_deep_space_citadel` |
| [05_waystation_levels.txt](../../RBG_ESS_4K/mod/common/starbase_levels/05_waystation_levels.txt) | `starbase_level_waystation_3` | `rbg_ess_level_waystation` |

## Вместимость

[Технические корпуса](../../RBG_ESS_4K/mod/common/ship_sizes/rbg_ess_technical_hulls.txt) задают предел в 300 мест каждого поддерживаемого вида. Улучшение до них запрещено. Базовую вместимость определяет действующий корпус. [Расчёт](../../RBG_ESS_4K/mod/common/script_values/rbg_ess_capacity.txt) учитывает модификаторы и очередь через `count_starbase_modules` и `count_starbase_buildings`. [Проверки Бюро](../../RBG_ESS_4K/mod/common/scripted_triggers/rbg_ess_station.txt) ограничивают набор операций типом станции и проверяют владельца и выбранный корабль.

## Окна и графика

- Для `interface/starbase_view.gui` мод переопределяет [starbase_view и starbase_side_view](../../RBG_ESS_4K/mod/interface/zz_rbg_ess_4k_starbase_view.gui). Для `interface/waystation_view.gui` — [waystation_view и waystation_stockpile_entry](../../RBG_ESS_4K/mod/interface/zz_rbg_ess_4k_waystation_view.gui). Остальные 16 шаблонов этих окон загружаются из зависимостей.
- [Спрайты Бюро](../../RBG_ESS_4K/mod/interface/rbg_ess_bureau.gfx) используют штатные `buttonstate_onlydisable.shader`, `button_automation_small_mask.dds`, `close_texture.dds` и `event_mask.dds`. [Панели](../../RBG_ESS_4K/mod/interface/rbg_ess_command_panel.gfx) используют `buttonstate_onlyanim.shader`. Эти ресурсы остаются в игре.
- Общий `interface/eventwindow.gui` загружается из зависимостей. Нижний отступ описаний отслеживается отдельно в [UI-4K-001](../../TO_DO_RU.md#ui-4k-001--нижний-отступ-в-окнах-событий).

[Руководство](README_RU.md) · [English](VANILLA_CHANGES_EN.md)
