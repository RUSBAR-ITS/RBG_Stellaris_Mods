# UIOD - Traditions & Ascension Slots 4K — затронутые файлы и функции

## Оглавление

- [Окно игры](#окно-игры)
- [Файлы дополнений](#файлы-дополнений)
- [Границы патча](#границы-патча)

## Окно игры

Версия 0.0.1 для Stellaris `v4.6.*`. Ванильное окно `traditions_view` определено в `interface/topbar_traditions_view.gui`. Патч меняет его размеры и компоновку через переопределение того же имени в файле дополнения. Сам ванильный файл остаётся у игры и зависимостей.

| Элемент | Изменение |
|---|---|
| `traditions_view` | Размер 2808 × 1836. Заголовок, закрытие и вкладки остаются вне прокрутки |
| `traditions_window` | Общая вертикальная прокрутка двух колонок. Индикатор принятия традиции расположен по центру левой колонки |
| `tradition_category_container`, `tradition_category_gridbox` | Фон и сетка на 4 × 20 мест с шагом 562 × 479 |
| `ascension_perks_fake_background`, `ascension_perks`, вложенный `tradition_box` | Область 4 × 25 бонусов высотой 2250. Используются позиции `ap_0` … `ap_99` из Proper 4K UI |

## Файлы дополнений

- [Разметка патча](../../RBG_TAS_4K/mod/interface/Ω_uiod_topbar_traditions_view.gui) замещает `interface/Ω_uiod_topbar_traditions_view.gui` из More Tradition Categories (80). Файл патча содержит одно окно. Шаблоны деревьев и ячеек, координаты и диалог выбора категории загружаются из Proper 4K UI.
- [Значок технологии](../../RBG_TAS_4K/mod/gfx/interface/icons/technologies/ui_tech_ascension_theory_repeatable.dds) замещает одноимённый ресурс Ascension Slots. Исходная текстура 52 × 52 пересчитана до 94 × 94. Формат BGRA8 и непрозрачность всех пикселей сохранены.

## Границы патча

Вложенная вкладка `crisis_window` сохраняет компоновку Proper 4K UI. Отдельное окно `interface/ascension_perks_view.gui` выбора бонуса не переопределяется. Патч не содержит `common/`, `events/` и `localisation/`. Лимиты, исследования, ауры, тексты и правила для ИИ остаются у исходных модов и игры.

[Руководство](README_RU.md) · [English](VANILLA_CHANGES_EN.md)
