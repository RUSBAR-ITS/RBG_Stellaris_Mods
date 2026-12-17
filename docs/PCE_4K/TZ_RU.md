# ТЗ на Planetary Capacity Extender 4K

## Оглавление

- [Состав версии](#состав-версии)
- [Центр планирования](#центр-планирования)
- [Иконки особенностей](#иконки-особенностей)
- [Обложка и документация](#обложка-и-документация)
- [Проверки до запуска](#проверки-до-запуска)
- [Приёмка в игре](#приёмка-в-игре)

## Состав версии

Утверждено 17 декабря 2026 года. [English](TZ_EN.md)

Подготовить отдельную 4K-версию [`PCE 2.0.1`](../../PCE/descriptor.mod) для Stellaris `v4.6.*` при масштабе интерфейса **100% (1.0)**. Пользователь выбирает в плейсете одну из двух версий. Сохранить обычную версию и её подключение без изменений.

Порядок загрузки

[UI Overhaul Dynamic](https://steamcommunity.com/sharedfiles/filedetails/?id=1623423360) → [UI Overhaul Dynamic - Improved Text](https://steamcommunity.com/sharedfiles/filedetails/?id=2830996776) → [Proper 4K UI (x1.8) for UIOD](https://steamcommunity.com/sharedfiles/filedetails/?id=3846408463) → **Planetary Capacity Extender 4K**

| Параметр | Значение |
|---|---|
| Название в лаунчере и Steam | `Planetary Capacity Extender 4K` |
| Каталог поставки | `PCE_4K/` |
| Локальное подключение | `PCE_4K.mod` → `PCE_4K/` |
| Первая сборка | `version="0.0.1"`, `supported_version="v4.6.*"`, `Utilities` |

В `descriptor.mod` и внешний файл `.mod` включить первые три зависимости в указанном порядке и `picture="thumbnail.png"`. Исключить `remote_file_id` исходного мода (`3736987219`). Только во внешнем файле указать `path` к каталогу поставки. Не менять плейсет и не публиковать мод.

Сохранить побайтно `common/`, `events/`, `localisation/` и `interface/` из `PCE/`. Сохранить все игровые идентификаторы и пути текстур. Для новых собственных идентификаторов зарезервировать префикс `pce_4k_`. Общие окна и шрифты оставить зависимостям. Исправление нижнего отступа описания остаётся [отдельной задачей UI-4K-001](../../TO_DO_RU.md#ui-4k-001--нижний-отступ-в-окнах-событий).

## Центр планирования

Взять [исходную графику PCE](../PCE/REQUIREMENTS_RU.md). Размеры сверены с установленным Proper 4K UI 0.1. Для всех 50 текстур сохранить несжатый 32-битный DDS с альфа-каналом и исходные имена файлов.

| Элемент | Исходник | Целевой файл и размер |
|---|---|---|
| Заставка | [Центр планирования](../PCE/artwork/interface/pce_menu_planning_center.png) 2172 × 724 | `gfx/event_pictures/pce_capacity_extension.dds` 810 × 270 |
| [Планетарное решение](../../PCE/common/decisions/pce_decisions.txt) | [Новый ярус](../PCE/artwork/interface/pce_decision_new_tier.png) 1254 × 1254 | `gfx/interface/icons/decisions/pce_extend_planetary_capacity.dds` 81 × 81 |

[События](../../PCE/events/pce_events.txt) `pce.1` (меню), `pce.2` (добавление) и `pce.3` (снятие) используют один [спрайт](../../PCE/interface/pce_event_pictures.gfx) `GFX_evt_pce_capacity_extension`. Сохранить его без дополнительной маски. При `scale = 1.5` в окне Proper 4K UI расчётный размер заставки — 1215 × 405. [События обновления](../../PCE/events/pce_refresh_events.txt) `pce.10`–`pce.13` остаются скрытыми.

Размер значка решения соответствует `decisions/default.dds` в Proper 4K UI. Сохранить `GFX_decision_pce_extend_planetary_capacity` и проверить в игре, что значок занимает прежнюю ячейку.

## Иконки особенностей

Список файлов задаёт [pce_icons.gfx](../../PCE/interface/pce_icons.gfx). [49 определений](../../PCE/common/deposits/pce_deposits.txt) используют 48 уникальных иконок в `gfx/interface/icons/deposits/`. Для `pce_habitat_galleries_of_the_order` и `pce_arkship_galleries_of_the_order` оставить общую `pce_habitat_galleries_of_the_order`.

В [каталоге оригиналов](../PCE/artwork/deposits/) 57 рисунков 1448 × 1086. Для 42 текстур взять одноимённый PNG. Для шести выбрать версии из таблицы. Варианты установлены по точному совпадению пикселей всех 48 DDS версии 2.0.1 с миниатюрами `*_98x75.png`.

| Имя DDS без расширения | Утверждённый PNG |
|---|---|
| `pce_multilayered_cities` | [pce_multilayered_cities_v2.png](../PCE/artwork/deposits/pce_multilayered_cities_v2.png) |
| `pce_biosphere_layers` | [pce_biosphere_layers_v2.png](../PCE/artwork/deposits/pce_biosphere_layers_v2.png) |
| `pce_modular_quarters` | [pce_modular_quarters_v2.png](../PCE/artwork/deposits/pce_modular_quarters_v2.png) |
| `pce_habitat_airlock_workshops` | [pce_habitat_airlock_workshops_v3.png](../PCE/artwork/deposits/pce_habitat_airlock_workshops_v3.png) |
| `pce_habitat_brood_compartments` | [pce_habitat_brood_compartments_v3.png](../PCE/artwork/deposits/pce_habitat_brood_compartments_v3.png) |
| `pce_habitat_galleries_of_the_order` | [pce_habitat_galleries_of_the_order_v3.png](../PCE/artwork/deposits/pce_habitat_galleries_of_the_order_v3.png) |

Подготовить DDS **176 × 135** прямо из выбранных оригиналов по размеру `deposits/default.dds` в Proper 4K UI. Сохранить пропорции и центр композиции, сверить края с принятой миниатюрой. В `planet_deposit_entry` уже задано `scale = 0.69`, что даёт примерно 121 × 93 на экране. Масштаб применяет интерфейс.

## Обложка и документация

На [обложке «Город над городом»](../PCE/artwork/interface/pce_workshop_city_above_the_city.png) добавить `4K` сразу после названия. Сохранить размер `thumbnail.png` 1254 × 1254 и читаемость надписи в миниатюре.

В `docs/PCE_4K/` подготовить руководство, журнал изменений, перечень затронутых ванильных файлов и функций и [описание Steam](../PCE/WORKSHOP_DESCRIPTION_RU.txt) на русском и английском. В описании указать зависимость от Proper 4K UI, порядок загрузки, масштаб 100% и выбор одной версии. Сохранить благодарности исходного мода и поблагодарить vexo по [образцу ESS 4K](../RBG_ESS_4K/WORKSHOP_DESCRIPTION_RU.txt). Материалы проверки хранить в `TMP/PCE_4K/` вне поставки.

## Проверки до запуска

1. Сверить оба дескриптора, обложку и неизменяемые каталоги с PCE 2.0.1. Исключить рабочие PNG, ранние эскизы и файлы общих окон.
2. Декодировать 50 DDS и проверить размеры, альфа-канал и выбор исходника. Разрешить ссылки от трёх экранов, решения и каждого из 49 типов через два файла GFX до соответствующей текстуры. Проверить отсутствие дублей и единственную общую иконку «Галерей ордена».

## Приёмка в игре

Пользователь проверяет при 100% на 3840 × 2400 и по возможности 3840 × 2160 с русским и английским текстом.

1. Открыть решение на своей планете и ковчеге. Сравнить значок с соседними решениями. На трёх экранах заставка должна заполнять рамку как в штатном событии. Проверить края, возврат и закрытие.
2. Добавить 1 и 10 ячеек, снять часть, затем выбрать «Снять всё». Проверить подсказки, индекс выбранной колонии, появление одной карточки и её исчезновение при нуле. Учесть задержку обновления лимита на несколько игровых дней.
3. Сравнить карточку с соседними особенностями. Значок не перекрывает текст, сохраняет пропорции и остаётся в рамке. По возможности проверить [выбор рисунка](../../PCE/common/scripted_effects/pce_select_feature.txt) для особой колонии, орбитального поселения и ковчега. Сравнить `error.log` с контрольным запуском обычного PCE на том же наборе модов. Новых ошибок по событиям, особенностям и графике быть не должно.
