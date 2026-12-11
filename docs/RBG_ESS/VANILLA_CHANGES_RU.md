# Expanded Starbase Slots — затронутые ванильные файлы и функции

## Оглавление

- [Версия 0.0.13](#версия-0013)
- [Версия 0.0.12](#версия-0012)
- [Версия 0.0.11](#версия-0011)
- [Версия 0.0.10](#версия-0010)
- [Версия 0.0.9](#версия-009)
- [Версия 0.0.8](#версия-008)
- [Версия 0.0.7](#версия-007)
- [Версия 0.0.6](#версия-006)
- [Версия 0.0.5](#версия-005)
- [Версия 0.0.4](#версия-004)
- [Версия 0.0.3](#версия-003)
- [Версия 0.0.2](#версия-002)
- [Версия 0.0.1](#версия-001)

## Версия 0.0.13

В `interface/starbase_view.gui` расширены панели модулей, сооружений и проекта цитадели в дальнем космосе. Боковая панель строительства начинается на отметке 993, остальные вкладки звёздной базы центрированы. В `interface/waystation_view.gui` расширены панели запасов и модулей маршрутной станции. В обоих окнах модификаторы и очередь строительства привязаны к правому краю.

## Версия 0.0.12

Кнопки Бюро в `interface/starbase_view.gui` и `interface/waystation_view.gui` используют спрайт автосцепки. Он использует штатный шейдер `buttonstate_onlydisable.shader`, маску `button_automation_small_mask.dds` и текстуру анимации `close_texture.dds`. Три спрайта событий используют штатную маску `gfx/interface/situation_log/event_mask.dds`. [Определения спрайтов](../../RBG_ESS/mod/interface/rbg_ess_bureau.gfx)

## Версия 0.0.11

Кнопка Бюро в `interface/starbase_view.gui` и `interface/waystation_view.gui` получила подсказку `rbg_ess_button_tooltip`. В расчётах обоих видов мест используются корпуса из тех же четырёх ванильных файлов, параметры вместимости владельца и триггеры `count_starbase_modules` и `count_starbase_buildings` с учётом заказов. Терминальный предел четырёх цепочек и технические корпуса ESS ссылаются на общую константу. [Расчёт вместимости](../../RBG_ESS/mod/common/script_values/rbg_ess_capacity.txt)

## Версия 0.0.10

В [окне звёздной базы](../../RBG_ESS/mod/interface/starbase_view.gui) и [окне маршрутной станции](../../RBG_ESS/mod/interface/waystation_view.gui) заменён фон контейнера `class_info`. Для фона и накладки используется ванильный шейдер `gfx/FX/buttonstate_onlyanim.shader`. Накладке назначены `no_clicksound` и ванильный `no_sound` при наведении.

## Версия 0.0.9

В [starbase_view.gui](../../RBG_ESS/mod/interface/starbase_view.gui) область перекрывает `next_class_name` и `upgrade` в контейнере `upgrade_info`. В [waystation_view.gui](../../RBG_ESS/mod/interface/waystation_view.gui) она перекрывает `upgrade` в `class_info`. Для проверки корпуса используется игровой триггер `is_ship_size`. [Условие показа](../../RBG_ESS/mod/common/button_effects/rbg_ess_station.txt)

## Версия 0.0.8

Мод подменяет перечисленные ниже файлы `common/starbase_levels` по их ванильным путям. По сравнению с версией 0.0.7 в каждом изменена одна запись: у конечного игрового уровня добавлен `next_level`. В `00_starbase_levels.txt` у цитадели сохранены ключи 5 и 6 из предыдущего опыта.

| Ванильный файл | Уровень с новой ссылкой |
| --- | --- |
| [00_starbase_levels.txt](../../RBG_ESS/mod/common/starbase_levels/00_starbase_levels.txt) | `starbase_level_citadel` |
| [02_orbital_ring_levels.txt](../../RBG_ESS/mod/common/starbase_levels/02_orbital_ring_levels.txt) | `starbase_level_orbital_ring_tier_3` |
| [04_space_citadel_levels.txt](../../RBG_ESS/mod/common/starbase_levels/04_space_citadel_levels.txt) | `starbase_level_deep_space_citadel_3` |
| [05_waystation_levels.txt](../../RBG_ESS/mod/common/starbase_levels/05_waystation_levels.txt) | `starbase_level_waystation_3` |

Все четыре технических уровня и корпуса определены под новыми идентификаторами мода. Игровые корпуса загружаются из Stellaris. [Технические уровни](../../RBG_ESS/mod/common/starbase_levels/rbg_ess_technical_levels.txt) · [Технические корпуса](../../RBG_ESS/mod/common/ship_sizes/rbg_ess_technical_hulls.txt)

## Версия 0.0.7

В файле уровней из Stellaris 4.6.1 у обычной цитадели (`starbase_level_citadel`) в конец `building_slots` добавлены ключи 5 и 6. Список теперь содержит шесть позиций. Базовую вместимость 4 задаёт ванильный корпус `starbase_citadel`. [Файл уровней в моде](../../RBG_ESS/mod/common/starbase_levels/00_starbase_levels.txt)

## Версия 0.0.6

Для расчёта свободных ячеек используются размеры корпусов из `common/ship_sizes/00_starbases.txt`, `00_orbital_rings.txt`, `00_space_citadel.txt` и `00_waystations.txt` версии 4.6.1. Маршрутные станции используют игровые константы `@waystation_modules_2`, `@waystation_modules_4` и `@waystation_modules_6`. Расчёт учитывает параметр вместимости владельца. Игровые триггеры `count_starbase_modules` и `count_starbase_buildings` запрашиваются через `complex_trigger_modifier` с `include_being_constructed = yes` на выбранной станции. [Расчёт вместимости и занятых ячеек](../../RBG_ESS/mod/common/script_values/rbg_ess_capacity.txt)

## Версия 0.0.5

Меню переходит от станции к её кораблю через `starbase.ship`. На корабле выполняются операции с переменными и `export_modifier_to_variable`. Станция использует `add_modifier`, `remove_modifier` и `has_modifier` для локального модификатора. Так же ванильное событие в `events/origin_events_grand_archive.txt` назначает базе `hide_presence_starbase_modifier`. Игровые триггеры подсчёта построенных и заказанных объектов выполняются на станции, числовой параметр вместимости читается с её корабля.

## Версия 0.0.4

Меню применяет к выбранной станции `starbase_building_capacity_add` для сооружений или `starbase_module_capacity_add` для модулей маршрутной станции. При снятии используется `count_starbase_buildings` или `count_starbase_modules` с `include_being_constructed = yes`. Игра загружает определения корпусов и списки ячеек уровней из ванильных файлов. Окна интерфейса перечислены в [записи 0.0.3](#версия-003).

## Версия 0.0.3

Разметка двух окон взята из UI Overhaul Dynamic (Workshop `1623423360`). В каждом окне в контейнер `class_info` вкладки `starbase_tab` добавлена кнопка `rbg_ess_station_menu` рядом с `details`.

| Путь игры | Окно |
| --- | --- |
| [interface/starbase_view.gui](../../RBG_ESS/mod/interface/starbase_view.gui) | Звёздная база, орбитальное кольцо и цитадель в дальнем космосе |
| [interface/waystation_view.gui](../../RBG_ESS/mod/interface/waystation_view.gui) | Маршрутная станция |

Обработчик кнопки и событие принадлежат моду. Кнопка использует игровой спрайт `GFX_button_automation_small`. Определения корпусов и уровней из версии 0.0.2 удалены, теперь вместимость задаёт игра.

## Версия 0.0.2

Основа — Stellaris v4.6.1 (25d2). В блоках `modifier` корпусов изменены `starbase_module_capacity_add` и/или `starbase_building_capacity_add`. В определениях тех же уровней обновлены `module_slots` и/или `building_slots`. У цитаделей в дальнем космосе затронуты только ячейки строений, у маршрутных станций — только общие ячейки модулей.

| Объект | Корпуса в `common/ship_sizes` | Уровни в `common/starbase_levels` |
| --- | --- | --- |
| Звёздная база | `00_starbases.txt` | `00_starbase_levels.txt` |
| Орбитальное кольцо | `00_orbital_rings.txt` | `02_orbital_ring_levels.txt` |
| Цитадель в дальнем космосе | `00_space_citadel.txt` | `04_space_citadel_levels.txt` |
| Маршрутная станция | `00_waystations.txt` | `05_waystation_levels.txt` |

## Версия 0.0.1

Список пуст. В состав шаблона входит только дескриптор мода.
