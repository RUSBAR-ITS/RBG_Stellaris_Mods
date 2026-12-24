# DPM_EXP 0.0.2 — затронутые ванильные объекты

## Оглавление

- [Окно базы](#окно-базы)
- [Локализация](#локализация)
- [Игровые функции](#игровые-функции)

## Окно базы

Stellaris 4.6.2 (`v4.6.*`) · [English version](VANILLA_CHANGES_EN.md)

В [файле мода](../../DPM_EXP/mod/interface/zzz_dpm_exp_starbase_view.gui) переопределён только шаблон `starbase_view` из `interface/starbase_view.gui`. Сохранена [версия ESS 4K](../../RBG_ESS_4K/mod/interface/zz_rbg_ess_4k_starbase_view.gui) с Бюро. В `defenses_tab` после `starbase_tab_header` размещена кнопка `dpm_exp_labels` размером 120 × 50 с фоном `GFX_tiling_button_standard` и шрифтом `font_text_14`. Разметка с версии 0.0.1 не менялась.

Зависимости предоставляют `starbase_side_view`, список `starbase_view_buildable_ship_list_entry` и строку очереди `starbase_view_build_queue_list_entry`. В очереди проверяются оба поля `title` и `name` без изменения их разметки.

## Локализация

В [русской](../../DPM_EXP/mod/localisation/replace/dpm_exp_build_l_russian.yml) и [английской](../../DPM_EXP/mod/localisation/replace/dpm_exp_build_l_english.yml) версиях переопределены шесть глобальных ключей. Префикс и `[This.dpm_exp_label].[Root.dpm_exp_label].[From.dpm_exp_label]` добавлены перед исходным содержимым.

| Файл без языкового суффикса | Ключ | Префикс | Подстановки |
|---|---|---|---|
| `main_2` | `BUILDABLE_SHIP_NAME` | `A/` | `$TYPE$` |
| `biogenesis_bioships` | `buildable_ship_full` | `B/` | `$TITLE$\n§t$NAME$§!` |
| `main_2` | `BUILD_SHIP` | `N/` | `$NAME$` |
| `main_1` | `UPGRADING_BUILD_OBJECT` | `U/` | `$OBJECT\|Y$` |
| `main_2` | `BUILD_UPGRADE_FLEET` | `F/` | `$FLEET\|H$` |
| `megacorp` | `UPGRADES_TO` | `T/` | Нет |

Без замены используются `CLOSE`, `military_station_small_plural` и `STARBASE_OPEN_DEFENSE_DESIGNS`. Префиксы могут появиться и в других окнах. В 0.0.1 подтверждён только `A/` в списке проектов. Использование ключей в каждом поле требует проверки в игре.

## Игровые функции

- [Кнопка](../../DPM_EXP/mod/common/button_effects/dpm_exp_labels.txt) открывает [событие](../../DPM_EXP/mod/events/dpm_exp_labels.txt) `dpm_exp.1` для игрока через `from`. Используется штатная иллюстрация `GFX_evt_space_station`.
- [Эффекты](../../DPM_EXP/mod/common/scripted_effects/dpm_exp_labels.txt) используют `every_owned_design` и `random_owned_design` с фильтром `is_ship_size = military_station_small` из `common/ship_sizes/00_ship_sizes.txt`. Временные цели `dpm_exp_next_12` и `dpm_exp_next_8` хранятся через `save_event_target_as` в цепочке меню. Счётчики и код результата очищаются при выходе.
- `save_global_event_target_as` и `clear_global_event_target` меняют только `dpm_exp_design_12` и `dpm_exp_design_8`. Для одиночного опыта эти ссылки общие на всю партию. Операции с флагами версии 0.0.1 исключены.
- [Условия](../../DPM_EXP/mod/common/scripted_triggers/dpm_exp_labels.txt) проверяют `exists`, `is_scope_type` и `is_same_value`. [Динамический текст](../../DPM_EXP/mod/common/scripted_loc/dpm_exp_labels.txt) различает прямой проект `design` и проект корабля через `ship → design`. Эти проверки не изменяют проекты и заказы.
