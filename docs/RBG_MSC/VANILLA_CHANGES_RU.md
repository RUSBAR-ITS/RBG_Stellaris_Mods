# RBG_MSC — затронутые ванильные файлы и функции

## Оглавление

- [Переопределение](#переопределение)
- [Вызовы триггера](#вызовы-триггера)
- [Отдельные условия и последствия](#отдельные-условия-и-последствия)

## Переопределение

Версия 0.0.1 · Stellaris 4.6.2 (9281) · [English](VANILLA_CHANGES_EN.md) · [ТЗ](TZ_RU.md) · [Журнал изменений](CHANGELOG_RU.md)

[Файл мода](../../RBG_MSC/mod/common/scripted_triggers/rbg_msc_megastructure_triggers.txt) переопределяет только `has_no_non_gate_megastructure` из `common/scripted_triggers/00_scripted_triggers.txt` (строка 2230). Остальные определения из оригинального файла загружает игра.

| Строки оригинала | Проверки `is_megastructure_type`, исключённые из списка |
|---|---|
| 2321–2323 | `dyson_swarm_1`, `dyson_swarm_2`, `dyson_swarm_3` |
| 2325–2328 | `orbital_arc_furnace_1`, `orbital_arc_furnace_2`, `orbital_arc_furnace_3`, `orbital_arc_furnace_4` |

Сохранены 85 из 92 прямых проверок типа, условия `has_any_megastructure` и `ring_world_built`, а также вызов `is_quantum_catapult_megastructure`. При обновлении игры следует сверить весь триггер с новой версией оригинала.

## Вызовы триггера

Игра использует общую проверку в 14 определениях мегасооружений и в модуле «Эфирофазный якорь». Все эти файлы остаются ванильными.

| Файл относительно `common/` | Строка | Объект |
|---|---:|---|
| `megastructures/00_ring_world.txt` | 83 | `ring_world_1` |
| `megastructures/01_dyson_sphere.txt` | 149 | `dyson_sphere_0` |
| `megastructures/02_spy_orb.txt` | 58 | `spy_orb_0` |
| `megastructures/03_think_tank.txt` | 61 | `think_tank_0` |
| `megastructures/06_matter_decompressor.txt` | 97 | `matter_decompressor_0` |
| `megastructures/07_strategic_coordination_center.txt` | 55 | `strategic_coordination_center_0` |
| `megastructures/08_mega_art_installation.txt` | 54 | `mega_art_installation_0` |
| `megastructures/09_interstellar_assembly.txt` | 54 | `interstellar_assembly_0` |
| `megastructures/11_mega_shipyard.txt` | 90 | `mega_shipyard_0` |
| `megastructures/13_quantum_catapult.txt` | 49 | `quantum_catapult_0` |
| `megastructures/16_cosmogenesis_world.txt` | 63 | `cosmogenesis_world_0` |
| `megastructures/21_behemoth_egg.txt` | 41 | `behemoth_egg` |
| `megastructures/22_galactic_crucible.txt` | 53 | `galactic_crucible_0` |
| `megastructures/31_dyson_gun.txt` | 61 | `dyson_gun_0` |
| `starbase_modules/00_waystation_modules.txt` | 4116 | `waystation_aetherophasic_anchor` |

## Отдельные условия и последствия

- **Мир-кольцо.** В `00_ring_world.txt` при завершении `ring_world_2_intermediate` эффект `remove_planet` удаляет все небесные тела, кроме звёзд, включая планету с печью (строки 193–198). Мод не переносит печь и не защищает планету. Проверяйте этот сценарий на копии сохранения.
- **Сфера Дайсона и галактическое горнило.** В `01_dyson_sphere.txt` и `22_galactic_crucible.txt` действуют отдельные проверки `system_has_arc_furnace` и `arc_furnace_construction`. Они сохраняют запрет при наличии или строительстве печи, в том числе для перехода `dyson_swarm_3` → `dyson_sphere_2`.
- **Печь и рой.** Правила их собственного строительства в `17_orbital_arc_furnace.txt` и `18_dyson_swarm.txt` не меняются. Для нового сооружения по-прежнему нужно подходящее небесное тело и соблюдение остальных условий строительства.
