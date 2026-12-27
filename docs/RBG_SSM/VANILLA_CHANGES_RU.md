# RBG_SSM 0.0.2 — затронутые ванильные объекты

## Оглавление

- [Файлы и интерфейс](#файлы-и-интерфейс)
- [Игровые функции](#игровые-функции)
- [Локализация](#локализация)

[English](VANILLA_CHANGES_EN.md) · [Инструкция](README_RU.md) · Stellaris 4.6.2 (9281), `v4.6.*`

## Файлы и интерфейс

Единственное переопределение — [interface/starbase_view.gui](../../RBG_SSM/mod/interface/starbase_view.gui). В окне базы и на вкладке `starbase_tab` отключено обрезание дочерних элементов. Уменьшена ширина `modules_label` под кнопку «Шаблоны». Справа добавлена панель 660 × 602 для двух штатных вариантов высоты. Другой мод с тем же файлом может заменить окно целиком.

| Источник для чтения | Использование |
|---|---|
| `common/starbase_modules/00_starbase_modules.txt`, `common/starbase_buildings/00_starbase_buildings.txt`, `interface/icons.gfx` | [Шесть штатных значков](TZ_EDITOR_RU.md#значки-и-изображения-объектов) в каталогах и строках. Текстуры в поставку не входят. |
| `interface/core.gui`, `core.gfx`, `main.gfx`, `planet_view.gfx`, `fleet_view.gfx` | Прокрутка каталогов, фон, рамки, кнопки и стрелки. |
| `interface/keyicons.gfx`, `interface/texticons.gfx` | Значки направления прокрутки и отметки. |
| `common/starbase_levels/00_starbase_levels.txt` | Пять обычных размеров от форпоста до цитадели для фильтра входа. |

## Игровые функции

- `effectButtonType` вызывает определения из `common/button_effects`. Условия проверяют тип выделенного объекта, принадлежность базы игроку, одиночный режим и состояние редактора. Для корабля, флота или системы используется переход `starbase`, для игрока — `from`.
- Эффекты и триггеры используют флаги империи, `set_variable`, `change_variable`, `subtract_variable`, `check_variable`, `is_variable_set`, `clear_variable` и `clear_variables`. При перезаписи очищается только префикс выбранной записи. Черновик имеет отдельный префикс.
- `defined_text`, `This.GetName` и `This.Owner` предназначены для вывода имени, обозначения ячеек и чисел. Их работу на выбранной базе необходимо подтвердить в игре.
- Указ и события теста 0.0.1 удалены из сборки. Операций с лидерами, оснащением, строительством и ресурсами нет.

## Локализация

Ванильные строки не переопределяются. Используются `STARBASE_MODULES`, `STARBASE_BUILDINGS`, `sm_shipyard`, `sm_anchorage`, `sm_trading_hub`, `sm_fleet_academy`, `sm_crew_quarters`, `sm_hydroponics_bay`, `concept_component`, `BUILDING`, `MEGASTRUCTURE_MODULE_DEFAULT`, `BLANK_STRING`, `PLUS`, `DASH`, `TRIGGER_PASS`, `PREV`, `NEXT`, `RENAME`, `DONE`, `SAVE`, `CANCEL`, `SETTINGS_DISCARD`, `REMOVE` и `CLOSE`. Для единственного числа «Модуль» ключ проверен в установленной игре, поскольку его нет в локальной базе русских переводов.
