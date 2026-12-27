# RBG_SSM · Экономика модулей и сооружений

## Оглавление

- [Результаты](#результаты)
- [Правила для редактора](#правила-для-редактора)
- [Источники и обозначения](#источники-и-обозначения)
- [Обычные базы](#обычные-базы)
- [Орбитальные кольца](#орбитальные-кольца)
- [Маршрутные станции](#маршрутные-станции)
- [Корабли-ковчеги](#корабли-ковчеги)

[English](RESEARCH_CATALOG_EN.md) · [ТЗ SSM](TZ_RU.md) · [Проверка цены и срока](RESEARCH_PLATFORM_DESIGN_RU.md#два-заказа-в-версии-0012)

## Результаты

В Stellaris 4.6.2 найдено **251 определение с семью экономическими категориями**. Тип ячейки определяет, куда устанавливать проект. Внешнее поле `category` группирует его в интерфейсе. Для расчёта стоимости нужен путь `resources.category`, в том числе у проектов с одинаковыми названиями.

| Экономическая категория | Модули | Сооружения | Всего | Родитель |
|---|---:|---:|---:|---|
| `starbase_modules` | 40 | 1 | 41 | `starbase_constructions` |
| `sm_trading_hubs` | 1 | 0 | 1 | `starbase_modules` |
| `starbase_buildings` | 3 | 71 | 74 | `starbase_constructions` |
| `sb_dimensional_shrines` | 0 | 1 | 1 | `starbase_buildings` |
| `starbase_waystations_modules` | 49 | 0 | 49 | `starbase_modules` |
| `starbase_arkship_upgrades` | 38 | 46 | 84 | `starbase_constructions` |
| `starbase_galactic_hall_modules` | 1 | 0 | 1 | `starbase_arkship_upgrades` |
| **Всего** | **132** | **119** | **251** | |

**Обычные базы.** У 21 модуля основная категория модулей, у 54 сооружений — основная категория сооружений. Торговый узел и Межпространственное святилище находятся в отдельных дочерних категориях. Они наследуют соответственно `starbase_modules_cost_mult` и `starbase_buildings_cost_mult`. Обе дочерние категории генерируют поправки к производству. Собственных общих множителей стоимости у них нет. В первом приближении для этих 77 проектов достаточно двух групп скидок, с раздельным учётом поправок по ресурсам и условиям.

**Другие станции.** Псионический излучатель кольца (`ring_aura_emitter`) занимает ячейку сооружения с ценой из категории модулей. Обратный случай — три модуля маршрутной станции `waystation_yuht_detection_array`, `waystation_pyroclastic_resonator`, `waystation_zroni_storm_caster`. На ковчеге Зверопорт относится к обычным модулям, Галактический зал имеет собственную дочернюю категорию. В `starbase_arkship_upgrades` есть дополнительная условная поправка `starbase_shipyard_build`.

**Цена и срок.** Из 77 проектов обычных баз лишь 12 стоят ровно 50 сплавов и строятся 180 дней без дополнительных ресурсов. Комплекс астродобычи стоит 25 сплавов за 180 дней, Лазерная батарея — 120 за те же 180 дней, Межзвёздный пункт вербовки — 50 за 720 дней. У 18 проектов в стоимости есть дополнительные ресурсы. Встречаются малые артефакты, зро, редкие кристаллы, тёмная материя и экзотические газы. Время 35 проектов составляет 180 дней, 38 — 360, четырёх — 720. Цена и срок требуют отдельных сумм.

Для каждой доступной позиции считать недостачу до цели. Суммировать цену по ресурсам с учётом категории и условий каждого проекта. Сроки модулей и сооружений считать раздельно по `construction_days` и соответствующим `starbase_module_build_time_mult`, `starbase_module_build_speed_mult`, `starbase_building_build_time_mult`, `starbase_building_build_speed_mult`. Локальный множитель заказа 01 в 0.0.12 проверен для сплавов. Передача других ресурсов и округление в очереди ещё требуют проверки.

## Правила для редактора

- У всех 251 проектов задан `potential`. Он управляет показом в каталоге в контексте выбранной базы. Тип станции, технологии, традиции, особенности империи и доступность DLC могут влиять на результат. Поле `starbase_type` само по себе не заменяет эту проверку. Все 174 проекта из специальных файлов явно требуют соответствующего типа станции. Часть определений обычных баз допускает другие типы.
- У трёх проектов из обычных файлов есть прямая проверка системы в `potential`. Верфь и Зверопорт исключают друг друга с учётом очереди. Офис торговых посредников требует присутствия в системе флота торгового анклава. При переходе на другую базу каталог может измениться у той же империи.
- У 91 проекта есть отдельный `possible`, включая 49 из обычных файлов. Фабрика переработки облаков туманности видна после изучения технологии, но вне туманности её нужно пропустить. Пропуск сохраняет цель, исключает цену, время и ячейку из текущего заказа. Проверять нужно фактическое условие. У `black_hole_observatory` наличие чёрной дыры не входит в проверку покупки.
- Проверять зависимости в порядке групп. Академии достаточно уже установленной верфи или доступной верфи раньше в шаблоне. Пропущенный проект зависимость не закрывает. Учитывать `empire_limit`, `starbase_limit`, очереди и конфликты. У Межзвёздного пункта вербовки лимит один на империю. Нехватка места для оставшихся компонентов блокирует весь заказ.
- У 14 проектов обычных баз есть `on_finished`, у семи — `abort_construction_trigger`. Для каждого нужно проверить, что выполнит прямая установка, и исключить пропуск или повтор побочного эффекта.
- В окне ESS 4K два контейнера для модулей и сооружений используют `verticalScrollbar = "right_vertical_slider_thick"` и `smooth_scrolling = yes`. Тот же вариант подходит для проверки прокрутки каждого длинного списка SSM. Скрытые строки должны освобождать место. Ползунок и колесо мыши проверяются в игре.

## Источники и обозначения

Проверены все 10 файлов `common/starbase_modules/` и четыре файла `common/starbase_buildings/`. В `00_example.txt` есть описание полей, игровых определений нет. В 33 ZIP-архивах каталога DLC дополнительных определений этих двух видов и экономических категорий не обнаружено. Данные раскрыты через [Stellaris Parser](../../Instruments/Stellaris_Parser/README_RU.md). Пять сооружений и пять модулей получены через `common/inline_scripts/grand_archive/voidlure.txt` и `common/inline_scripts/grand_archive/waystation_voidlure.txt`. Для них указана строка вызова.

Иерархия и наследование множителей проверены по `common/economic_categories/00_common_categories.txt`, `06_force_of_will_categories.txt` и `99_README_ECONOMIC_CATEGORIES.txt`, наличие модификаторов — по `logs/script_documentation/modifiers.log`. Базовые значения раскрыты по 57 переменным из `common/scripted_variables/`. Интерфейс сравнен с [ESS 4K](../../RBG_ESS_4K/mod/interface/zz_rbg_ess_4k_starbase_view.gui).

В таблицах даны имя по базовому ключу `sm_<id>`, идентификатор, строка в файле, экономическая категория, базовая цена одного экземпляра, дни и наличие явного `possible`. Условные названия в игре могут отличаться. Русские имена сверены по приоритетам `Localisation_Base`. Четыре отсутствующих ключа для Иммиграционного бюро, Идеологического маяка, Идеологической матрицы и Галактического зала сверены с установленным `forceofwill_l_russian.yml`. Столбец цены не включает содержание. Знак † отмечает 25 редких кристаллов за Систему притяжения бури, которые не взимаются с владельца с `origin_storm_chasers`.

## Обычные базы

**Модули · 9** — `common/starbase_modules/00_starbase_modules.txt`

| Название | ID | Строка | Категория | Цена | Дни | `possible` |
|---|---|---:|---|---|---:|---|
| Верфь | `shipyard` | 10 | `starbase_modules` | 50 `alloys` | 180 | да |
| Стояночное место | `anchorage` | 85 | `starbase_modules` | 50 `alloys` | 180 | — |
| Сеть солнечных панелей | `solar_panel_network` | 145 | `starbase_modules` | 50 `alloys` | 180 | да |
| Торговый узел | `trading_hub` | 214 | `sm_trading_hubs` | 50 `alloys` | 180 | — |
| Комплекс обнаружения | `detection_array` | 271 | `starbase_modules` | 100 `alloys` | 180 | да |
| Древний бастион | `archaeo_rampart` | 326 | `starbase_modules` | 50 `alloys` + 125 `minor_artifacts` | 180 | — |
| Комплекс астродобычи | `astromining_bay` | 390 | `starbase_modules` | 25 `alloys` | 180 | — |
| Зверопорт | `beastport` | 451 | `starbase_modules` | 50 `alloys` | 180 | да |
| Резервуар для вивария | `vivarium_tank` | 533 | `starbase_modules` | 50 `alloys` | 180 | — |

**Модули · 13** — `common/starbase_modules/01_starbase_weapon_modules.txt`

| Название | ID | Строка | Категория | Цена | Дни | `possible` |
|---|---|---:|---|---|---:|---|
| Лазерная батарея | `starbase_laser_battery` | 5 | `starbase_modules` | 120 `alloys` | 180 | — |
| Батарея древних обрушителей | `starbase_archaeo_laser_battery` | 78 | `starbase_modules` | 120 `alloys` + 45 `minor_artifacts` | 180 | — |
| Батарея лучевых излучателей | `starbase_particle_launcher` | 156 | `starbase_modules` | 120 `alloys` | 180 | — |
| Батарея пусковых установок на зро | `starbase_psionic_torpedo` | 229 | `starbase_modules` | 120 `alloys` + 100 `sr_zro` | 180 | — |
| Батарея ускорителей масс | `starbase_mass_driver_battery` | 304 | `starbase_modules` | 120 `alloys` | 180 | — |
| Древние макробатареи | `starbase_archaeo_mass_driver_battery` | 377 | `starbase_modules` | 120 `alloys` + 45 `minor_artifacts` | 180 | — |
| Ракетный рой | `starbase_swarmer_missile_battery` | 456 | `starbase_modules` | 120 `alloys` | 180 | — |
| Ракета напасти | `starbase_scourge_missile_battery` | 529 | `starbase_modules` | 120 `alloys` | 180 | — |
| Ангарные отсеки | `starbase_hangar_bay` | 575 | `starbase_modules` | 120 `alloys` | 180 | — |
| Ангары древних дронов-бурильщиков | `starbase_archaeo_hangar_bay` | 654 | `starbase_modules` | 120 `alloys` + 45 `minor_artifacts` | 180 | — |
| Ангары псионических бомбардировщиков | `starbase_psionic_hangar_bay` | 732 | `starbase_modules` | 120 `alloys` + 100 `sr_zro` | 180 | — |
| Ангары жгутиков амёбы | `starbase_amoeba_hangar_bay` | 806 | `starbase_modules` | 120 `alloys` | 180 | — |
| Ангары штурмовиков роя | `starbase_swarm_hangar_bay` | 851 | `starbase_modules` | 120 `alloys` | 180 | — |

**Сооружения · 55** — `common/starbase_buildings/00_starbase_buildings.txt`

| Название | ID | Строка | Категория | Цена | Дни | `possible` |
|---|---|---:|---|---|---:|---|
| Межзвёздный пункт вербовки | `recruitment_office` | 4 | `starbase_buildings` | 50 `alloys` | 720 | — |
| Жилой отсек | `crew_quarters` | 54 | `starbase_buildings` | 50 `alloys` | 180 | — |
| Гидропонный отсек | `hydroponics_bay` | 89 | `starbase_buildings` | 50 `alloys` | 180 | да |
| Бункеры для ресурсов | `resource_silo` | 137 | `starbase_buildings` | 50 `alloys` | 180 | — |
| Фабрика переработки облаков туманности | `nebula_refinery` | 181 | `starbase_buildings` | 100 `alloys` | 360 | да |
| Станция слежения | `listening_post` | 243 | `starbase_buildings` | 100 `alloys` | 360 | да |
| Космическая торговая компания | `offworld_trading_company` | 331 | `starbase_buildings` | 100 `alloys` | 360 | да |
| Академия космофлота | `fleet_academy` | 393 | `starbase_buildings` | 100 `alloys` | 360 | да |
| Бюро корабельной логистики | `naval_logistics_office` | 447 | `starbase_buildings` | 100 `alloys` | 360 | да |
| Сборочная верфь флагманских кораблей | `capital_yards` | 509 | `starbase_buildings` | 1250 `alloys` | 720 | да |
| Космическая обсерватория | `black_hole_observatory` | 590 | `starbase_buildings` | 100 `alloys` | 360 | да |
| Компьютер для связи с целью | `target_uplink_computer` | 661 | `starbase_buildings` | 100 `alloys` | 360 | да |
| Суперкомпьютер оборонной сети | `defense_grid` | 710 | `starbase_buildings` | 150 `alloys` | 360 | да |
| Секретный объект в дальнем космосе | `deep_space_black_site` | 762 | `starbase_buildings` | 100 `alloys` | 360 | да |
| Мозговой центр Кураторов | `curator_think_tank` | 832 | `starbase_buildings` | 100 `alloys` | 360 | да |
| Колледж искусств | `art_college` | 917 | `starbase_buildings` | 100 `alloys` | 360 | да |
| Мастерские утилизаторов | `salvager_workshop` | 998 | `starbase_buildings` | 100 `alloys` | 360 | да |
| Маяк Покрова | `shroud_beacon` | 1086 | `starbase_buildings` | 500 `alloys` + 25 `rare_crystals` | 720 | да |
| Добывающий центр Сайбрекса | `cybrex_mining_hub` | 1210 | `starbase_buildings` | 100 `alloys` + 50 `minor_artifacts` | 360 | — |
| Ирассианские верфи | `irassian_naval_yards` | 1263 | `starbase_buildings` | 100 `alloys` + 125 `minor_artifacts` | 360 | да |
| Астрономический интерферометр юутов | `yuht_detection_array` | 1334 | `starbase_buildings` | 100 `alloys` + 125 `minor_artifacts` | 360 | — |
| Создатель бурь зрони | `zroni_storm_caster` | 1391 | `starbase_buildings` | 100 `alloys` + 125 `minor_artifacts` + 100 `sr_zro` | 360 | — |
| Древний усилитель щита | `archaeo_overcharger` | 1445 | `starbase_buildings` | 100 `alloys` + 125 `minor_artifacts` | 360 | — |
| Звёздный сад | `feeder` | 1511 | `starbase_buildings` | 50 `alloys` | 180 | да |
| Центр астродобычи | `astromining_hub` | 1554 | `starbase_buildings` | 50 `alloys` | 360 | да |
| Сборщик нанитов | `nanite_harvester` | 1597 | `starbase_buildings` | 500 `alloys` | 360 | да |
| Глушитель связи | `communications_jammer` | 1662 | `starbase_buildings` | 50 `alloys` | 180 | да |
| Генератор дезинтеграционного поля | `disruption_field` | 1719 | `starbase_buildings` | 100 `alloys` | 180 | да |
| Регистратор гиперкоридоров | `warp_fluctuator` | 1776 | `starbase_buildings` | 100 `alloys` | 180 | да |
| Транзитный узел | `transit_hub` | 1837 | `starbase_buildings` | 100 `alloys` | 180 | да |
| Командный центр | `command_center` | 1926 | `starbase_buildings` | 250 `alloys` | 360 | да |
| Офис торговых посредников | `trader_proxy_office` | 1990 | `starbase_buildings` | 100 `alloys` | 360 | да |
| Драконий инкубатор | `dragon_hatchery` | 2071 | `starbase_buildings` | 750 `alloys` | 720 | да |
| Станция по добыче льда | `ice_mining_station` | 2130 | `starbase_buildings` | 100 `alloys` | 360 | да |
| Дозор отпрыска | `offspring_outlook` | 2195 | `starbase_buildings` | 150 `alloys` | 180 | да |
| Гарнизон наёмников | `mercenary_garrison` | 2235 | `starbase_buildings` | 100 `alloys` | 360 | да |
| Центр кордицептовой реанимации | `cordyceptic_reanimation_facility` | 2319 | `starbase_buildings` | 100 `alloys` | 180 | да |
| Резонатор на тёмной материи | `dark_matter_detector` | 2369 | `starbase_buildings` | 500 `alloys` + 25 `sr_dark_matter` | 360 | да |
| Станция слежения на тёмной материи | `dark_matter_listening_post` | 2438 | `starbase_buildings` | 500 `alloys` + 50 `sr_dark_matter` | 360 | да |
| Межпространственное святилище | `dimensional_shrine` | 2498 | `sb_dimensional_shrines` | 100 `alloys` | 360 | да |
| Станция перезарядки | `reloading_bay` | 2579 | `starbase_buildings` | 100 `alloys` | 360 | да |
| Камера роста | `growth_chamber` | 2623 | `starbase_buildings` | 100 `alloys` + 50 `exotic_gases` | 360 | да |
| Система притяжения бури | `storm_attraction_computer` | 2685 | `starbase_buildings` | 100 `alloys` + 25 `rare_crystals`† | 360 | да |
| Батарея отражения бурь | `storm_repelling_computer` | 2756 | `starbase_buildings` | 100 `alloys` + 25 `rare_crystals` | 360 | да |
| Проектировщик гиперкоридоров | `hyperlane_detailer` | 2815 | `starbase_buildings` | 150 `alloys` + 45 `minor_artifacts` | 180 | — |
| Пустотная приманка для тиянки | `voidlure_tiyanki` | 2855 | `starbase_buildings` | 100 `alloys` | 360 | да |
| Пустотная приманка для космических амёб | `voidlure_space_amoeba` | 2861 | `starbase_buildings` | 100 `alloys` | 360 | да |
| Пустотная приманка для кристаллических организмов | `voidlure_crystalline_entity` | 2867 | `starbase_buildings` | 100 `alloys` | 360 | да |
| Пустотная приманка для пустотных червей | `voidlure_voidworm` | 2873 | `starbase_buildings` | 100 `alloys` | 360 | да |
| Пустотная приманка для кутхолоидов | `voidlure_cutholoid` | 2879 | `starbase_buildings` | 100 `alloys` | 360 | да |
| Пирокластический резонатор | `pyroclastic_resonator` | 2885 | `starbase_buildings` | 100 `alloys` | 360 | — |
| Псионический излучатель | `aura_emitter` | 2928 | `starbase_buildings` | 500 `alloys` | 180 | — |
| Гравитационная центрифуга | `gravitational_centrifuge` | 2974 | `starbase_buildings` | 100 `alloys` | 360 | да |
| Иммиграционное бюро | `immigration_bureau` | 3032 | `starbase_buildings` | 50 `alloys` | 180 | да |
| Идеологический маяк | `ideology_beacon` | 3084 | `starbase_buildings` | 100 `alloys` | 360 | да |

## Орбитальные кольца

**Модули · 5** — `common/starbase_modules/00_orbital_ring_modules.txt`

| Название | ID | Строка | Категория | Цена | Дни | `possible` |
|---|---|---:|---|---|---:|---|
| Обитаемый модуль | `orbital_ring_habitation` | 4 | `starbase_modules` | 200 `alloys` + 25 `influence` | 360 | — |
| Орбитальная верфь | `orbital_ring_shipyard` | 72 | `starbase_modules` | 50 `alloys` | 180 | да |
| Орбитальное стояночное место | `orbital_ring_anchorage` | 157 | `starbase_modules` | 50 `alloys` | 180 | — |
| Орбитальный зверопорт | `orbital_ring_beastport` | 219 | `starbase_modules` | 50 `alloys` | 180 | да |
| Орбитальный резервуар для вивария | `orbital_ring_vivarium_tank` | 317 | `starbase_modules` | 50 `alloys` | 180 | — |

**Модули · 13** — `common/starbase_modules/01_orbital_ring_weapon_modules.txt`

| Название | ID | Строка | Категория | Цена | Дни | `possible` |
|---|---|---:|---|---|---:|---|
| Лазерная батарея | `orbital_ring_laser_battery` | 5 | `starbase_modules` | 120 `alloys` | 180 | — |
| Батарея древних обрушителей | `orbital_ring_archaeo_laser_battery` | 89 | `starbase_modules` | 120 `alloys` + 45 `minor_artifacts` | 180 | — |
| Батарея лучевых излучателей | `orbital_ring_particle_launcher` | 178 | `starbase_modules` | 120 `alloys` | 180 | — |
| Батарея пусковых установок на зро | `orbital_ring_psionic_torpedo` | 262 | `starbase_modules` | 120 `alloys` + 100 `sr_zro` | 180 | — |
| Батарея ускорителей масс | `orbital_ring_mass_driver_battery` | 348 | `starbase_modules` | 120 `alloys` | 180 | — |
| Древние макробатареи | `orbital_ring_archaeo_mass_driver_battery` | 432 | `starbase_modules` | 120 `alloys` + 45 `minor_artifacts` | 180 | — |
| Ракетный рой | `orbital_ring_swarmer_missile_battery` | 522 | `starbase_modules` | 120 `alloys` | 180 | — |
| Ракета напасти | `orbital_ring_scourge_missile_battery` | 606 | `starbase_modules` | 120 `alloys` | 180 | — |
| Ангары планетарной обороны | `orbital_ring_hangar_bay` | 663 | `starbase_modules` | 120 `alloys` | 180 | — |
| Ангары древних дронов-бурильщиков | `orbital_ring_archaeo_hangar_bay` | 747 | `starbase_modules` | 120 `alloys` + 45 `minor_artifacts` | 180 | — |
| Ангары псионических бомбардировщиков | `orbital_ring_psionic_hangar_bay` | 836 | `starbase_modules` | 120 `alloys` + 100 `sr_zro` | 180 | — |
| Ангары жгутиков амёбы | `orbital_ring_amoeba_hangar_bay` | 921 | `starbase_modules` | 120 `alloys` | 180 | — |
| Ангары штурмовиков роя | `orbital_ring_swarm_hangar_bay` | 977 | `starbase_modules` | 120 `alloys` | 180 | — |

**Сооружения · 18** — `common/starbase_buildings/00_orbital_ring_buildings.txt`

| Название | ID | Строка | Категория | Цена | Дни | `possible` |
|---|---|---:|---|---|---:|---|
| Фабрики переработки в нулевой гравитации | `ring_minerals_hub` | 4 | `starbase_buildings` | 100 `alloys` + 100 `volatile_motes` | 360 | — |
| Элементы ионизации стратосферы | `ring_energy_hub` | 47 | `starbase_buildings` | 100 `alloys` + 100 `exotic_gases` | 360 | — |
| Станции по оптимизации климата | `ring_food_hub` | 90 | `starbase_buildings` | 100 `alloys` + 100 `volatile_motes` | 360 | — |
| Торговый гигацентр | `ring_trade_hub` | 133 | `starbase_buildings` | 100 `alloys` + 100 `rare_crystals` | 360 | — |
| Орбитальный архив | `ring_bureaucracy_hub` | 181 | `starbase_buildings` | 200 `alloys` + 300 `rare_crystals` | 360 | — |
| Синаптические реле | `ring_synapse_hub` | 226 | `starbase_buildings` | 200 `alloys` + 300 `exotic_gases` | 360 | — |
| Орбитальное техобслуживание | `ring_maintenance_hub` | 272 | `starbase_buildings` | 200 `alloys` + 300 `exotic_gases` | 360 | — |
| Орбитальная логистическая система | `ring_consumer_goods_hub` | 316 | `starbase_buildings` | 200 `alloys` + 300 `rare_crystals` | 360 | — |
| Предприятия обработки сплавов | `ring_alloys_hub` | 372 | `starbase_buildings` | 200 `alloys` + 300 `volatile_motes` | 360 | — |
| Орбитальный Пси-корпус | `ring_psi_corps` | 425 | `starbase_buildings` | 200 `alloys` + 300 `rare_crystals` | 360 | да |
| Орбитальный генератор щита | `ring_orbital_shield_generator` | 539 | `starbase_buildings` | 200 `alloys` + 300 `rare_crystals` | 360 | да |
| Орбитальная биржа | `ring_galactic_stock_exchange` | 606 | `starbase_buildings` | 200 `alloys` + 300 `rare_crystals` | 360 | да |
| Орбитальный посольский комплекс | `ring_embassy_complex` | 702 | `starbase_buildings` | 200 `alloys` + 300 `rare_crystals` | 360 | да |
| Имения знати | `ring_noble_estates` | 809 | `starbase_buildings` | 200 `alloys` + 300 `exotic_gases` | 360 | да |
| Орбитальный центр подготовки рабов | `ring_slave_processing_facility` | 898 | `starbase_buildings` | 200 `alloys` + 300 `volatile_motes` | 360 | да |
| Орбитальный сад | `ring_feeder` | 999 | `starbase_buildings` | 50 `alloys` + 50 `volatile_motes` | 360 | — |
| Орбитальная камера роста | `ring_growth_chamber` | 1042 | `starbase_buildings` | 100 `alloys` + 50 `exotic_gases` | 360 | да |
| Псионический излучатель | `ring_aura_emitter` | 1107 | `starbase_modules` | 500 `alloys` | 180 | — |

## Маршрутные станции

**Модули · 39** — `common/starbase_modules/00_waystation_modules.txt`

| Название | ID | Строка | Категория | Цена | Дни | `possible` |
|---|---|---:|---|---|---:|---|
| Комплекс солнечных батарей | `waystation_energy_module` | 8 | `starbase_waystations_modules` | 100 `alloys` | 180 | да |
| Добывающий комплекс | `waystation_mining_module` | 120 | `starbase_waystations_modules` | 100 `alloys` | 180 | да |
| Гидропонный отсек | `waystation_hydroponics_module` | 281 | `starbase_waystations_modules` | 50 `alloys` | 180 | да |
| Отсек переработки | `waystation_refinery_module` | 371 | `starbase_waystations_modules` | 100 `alloys` | 180 | да |
| Исследовательская обсерватория | `waystation_research_module` | 650 | `starbase_waystations_modules` | 100 `alloys` | 180 | да |
| Торговый узел | `waystation_trade_module` | 1284 | `starbase_waystations_modules` | 100 `alloys` | 180 | да |
| Хранилище дани | `waystation_treasure_vault` | 1426 | `starbase_waystations_modules` | 150 `alloys` | 180 | да |
| Логистический центр | `waystation_logistics_hub` | 1674 | `starbase_waystations_modules` | 50 `alloys` | 180 | — |
| Ремонтный отсек | `waystation_repair_bay` | 1732 | `starbase_waystations_modules` | 50 `alloys` | 180 | — |
| Бункеры для ресурсов | `waystation_resource_silo` | 1777 | `starbase_waystations_modules` | 50 `alloys` | 180 | — |
| Фабрика переработки облаков туманности | `waystation_nebula_refinery` | 1868 | `starbase_waystations_modules` | 100 `alloys` | 180 | да |
| Космическая обсерватория | `waystation_observatory` | 1972 | `starbase_waystations_modules` | 100 `alloys` | 180 | — |
| Межпространственное святилище | `waystation_dimensional_shrine` | 2393 | `starbase_waystations_modules` | 100 `alloys` | 180 | да |
| Межзвёздный пункт вербовки | `waystation_recruitment_office` | 2508 | `starbase_waystations_modules` | 50 `alloys` | 180 | — |
| Псионический излучатель | `waystation_aura_emitter` | 2555 | `starbase_waystations_modules` | 500 `alloys` | 180 | — |
| Колледж искусств | `waystation_art_college` | 2627 | `starbase_waystations_modules` | 100 `alloys` | 180 | да |
| Мозговой центр Кураторов | `waystation_curator_think_tank` | 2747 | `starbase_waystations_modules` | 100 `alloys` | 180 | да |
| Офис торговых посредников | `waystation_trader_proxy_office` | 2878 | `starbase_waystations_modules` | 100 `alloys` | 180 | да |
| Мастерские утилизаторов | `waystation_salvager_workshop` | 3208 | `starbase_waystations_modules` | 100 `alloys` | 180 | да |
| Добывающий центр Сайбрекса | `waystation_cybrex_mining_hub` | 3334 | `starbase_waystations_modules` | 100 `alloys` + 50 `minor_artifacts` | 180 | — |
| Астрономический интерферометр юутов | `waystation_yuht_detection_array` | 3389 | `starbase_buildings` | 100 `alloys` + 125 `minor_artifacts` | 180 | — |
| Проектировщик гиперкоридоров | `waystation_hyperlane_detailer` | 3454 | `starbase_waystations_modules` | 150 `alloys` + 45 `minor_artifacts` | 180 | — |
| Логово пиратов | `waystation_pirate_hideout` | 3498 | `starbase_waystations_modules` | 150 `alloys` | 180 | да |
| Камуфляжное поле | `waystation_concealment_field` | 3591 | `starbase_waystations_modules` | 150 `alloys` | 180 | — |
| Разбойничья цитадель | `waystation_reaver_stronghold` | 3661 | `starbase_waystations_modules` | 1500 `alloys` | 180 | — |
| Генератор маскировочного поля | `waystation_cloaking` | 3732 | `starbase_waystations_modules` | 50 `alloys` | 180 | — |
| Нанитовый узел | `waystation_nanotech_module` | 3791 | `starbase_waystations_modules` | 500 `alloys` | 180 | — |
| Пирокластический резонатор | `waystation_pyroclastic_resonator` | 3869 | `starbase_buildings` | 100 `alloys` | 180 | — |
| Создатель бурь зрони | `waystation_zroni_storm_caster` | 3914 | `starbase_buildings` | 100 `alloys` + 125 `minor_artifacts` + 100 `sr_zro` | 180 | — |
| Центр кордицептовой реанимации | `waystation_cordyceptic_reanimation_facility` | 3979 | `starbase_waystations_modules` | 100 `alloys` | 180 | да |
| Камера роста | `waystation_growth_chamber` | 4034 | `starbase_waystations_modules` | 200 `food` + 50 `exotic_gases` | 180 | — |
| Эфирофазный якорь | `waystation_aetherophasic_anchor` | 4081 | `starbase_waystations_modules` | 100 `alloys` + 500 `sr_dark_matter` | 180 | да |
| Гравитационная центрифуга | `waystation_gravitational_centrifuge` | 4146 | `starbase_waystations_modules` | 100 `alloys` | 180 | да |
| Пустотная приманка для тиянки | `waystation_voidlure_tiyanki` | 4196 | `starbase_waystations_modules` | 100 `alloys` | 180 | да |
| Пустотная приманка для космических амёб | `waystation_voidlure_space_amoeba` | 4202 | `starbase_waystations_modules` | 100 `alloys` | 180 | да |
| Пустотная приманка для кристаллических организмов | `waystation_voidlure_crystalline_entity` | 4208 | `starbase_waystations_modules` | 100 `alloys` | 180 | да |
| Пустотная приманка для пустотных червей | `waystation_voidlure_voidworm` | 4214 | `starbase_waystations_modules` | 100 `alloys` | 180 | да |
| Пустотная приманка для кутхолоидов | `waystation_voidlure_cutholoid` | 4220 | `starbase_waystations_modules` | 100 `alloys` | 180 | да |
| Идеологическая матрица | `waystation_ideology_array` | 4226 | `starbase_waystations_modules` | 100 `alloys` | 180 | да |

**Модули · 13** — `common/starbase_modules/01_waystation_weapon_modules.txt`

| Название | ID | Строка | Категория | Цена | Дни | `possible` |
|---|---|---:|---|---|---:|---|
| Лазерная батарея | `waystation_laser_battery` | 4 | `starbase_waystations_modules` | 150 `alloys` | 180 | — |
| Батарея древних обрушителей | `waystation_archaeo_laser_battery` | 83 | `starbase_waystations_modules` | 150 `alloys` + 45 `minor_artifacts` | 180 | — |
| Батарея ускорителей масс | `waystation_mass_driver_battery` | 167 | `starbase_waystations_modules` | 150 `alloys` | 180 | — |
| Древние макробатареи | `waystation_archaeo_mass_driver_battery` | 246 | `starbase_waystations_modules` | 150 `alloys` + 45 `minor_artifacts` | 180 | — |
| Ракетный рой | `waystation_swarmer_missile_battery` | 330 | `starbase_waystations_modules` | 150 `alloys` | 180 | — |
| Батарея лучевых излучателей | `waystation_particle_launcher` | 409 | `starbase_waystations_modules` | 150 `alloys` | 180 | — |
| Батарея пусковых установок на зро | `waystation_psionic_torpedo` | 488 | `starbase_waystations_modules` | 150 `alloys` + 100 `sr_zro` | 180 | — |
| Ракета напасти | `waystation_scourge_missile_battery` | 568 | `starbase_waystations_modules` | 150 `alloys` | 180 | — |
| Ангарные отсеки | `waystation_hangar_bay` | 632 | `starbase_waystations_modules` | 150 `alloys` | 180 | — |
| Ангары древних дронов-бурильщиков | `waystation_archaeo_hangar_bay` | 722 | `starbase_waystations_modules` | 150 `alloys` + 45 `minor_artifacts` | 180 | — |
| Ангары псионических бомбардировщиков | `waystation_psionic_hangar_bay` | 806 | `starbase_waystations_modules` | 150 `alloys` + 100 `sr_zro` | 180 | — |
| Ангары жгутиков амёбы | `waystation_amoeba_hangar_bay` | 886 | `starbase_waystations_modules` | 150 `alloys` | 180 | — |
| Ангары штурмовиков роя | `waystation_swarm_hangar_bay` | 950 | `starbase_waystations_modules` | 150 `alloys` | 180 | — |

## Корабли-ковчеги

**Модули · 6** — `common/starbase_modules/00_arkship_spinal_modules.txt`

| Название | ID | Строка | Категория | Цена | Дни | `possible` |
|---|---|---:|---|---|---:|---|
| Установка «Опустошителя» | `arkship_spinal_devastator_mount` | 4 | `starbase_arkship_upgrades` | 5000 `alloys` + 500 `rare_crystals` + 500 `unity` | 1800 | — |
| Главная верфь | `arkship_capital_shipyard` | 45 | `starbase_arkship_upgrades` | 5000 `alloys` + 500 `volatile_motes` + 500 `unity` | 1800 | — |
| Планетарный репроцессор | `arkship_planetary_refinery` | 106 | `starbase_arkship_upgrades` | 5000 `alloys` + 500 `volatile_motes` + 500 `unity` | 1800 | — |
| Звёздный двигатель | `arkship_stellar_igniter` | 154 | `starbase_arkship_upgrades` | 5000 `alloys` + 500 `exotic_gases` + 500 `unity` | 1800 | — |
| Матрица подпространственной визуализации | `arkship_system_scanner` | 197 | `starbase_arkship_upgrades` | 5000 `alloys` + 500 `exotic_gases` + 500 `unity` | 1800 | — |
| Координатор прыжка исхода | `arkship_exodus_jump` | 256 | `starbase_arkship_upgrades` | 5000 `alloys` + 500 `rare_crystals` + 250 `influence` | 1800 | — |

**Модули · 9** — `common/starbase_modules/00_arkship_utility_modules.txt`

| Название | ID | Строка | Категория | Цена | Дни | `possible` |
|---|---|---:|---|---|---:|---|
| Инженерный отсек | `arkship_engineering_bay` | 4 | `starbase_arkship_upgrades` | 100 `alloys` | 180 | да |
| Зверопорт | `arkship_beastport` | 73 | `starbase_modules` | 100 `alloys` | 180 | да |
| Стыковочный отсек | `arkship_docking_bay` | 159 | `starbase_arkship_upgrades` | 50 `alloys` | 180 | — |
| Обитаемый модуль | `arkship_habitation_module` | 201 | `starbase_arkship_upgrades` | 200 `alloys` + 25 `influence` + 25 `exotic_gases` | 180 | — |
| Усовершенствованная матрица датчиков | `arkship_sensor_array` | 250 | `starbase_arkship_upgrades` | 100 `alloys` + 25 `rare_crystals` | 180 | — |
| Планетарная инженерная лаборатория | `arkship_mining_array` | 298 | `starbase_arkship_upgrades` | 100 `alloys` + 25 `volatile_motes` | 180 | — |
| Великий архив | `arkship_grand_archive` | 347 | `starbase_arkship_upgrades` | 500 `alloys` + 100 `volatile_motes` | 1800 | — |
| Комплекс пустотных приманок | `arkship_voidlure` | 427 | `starbase_arkship_upgrades` | 100 `alloys` | 180 | — |
| Галактический зал | `arkship_galactic_hall` | 481 | `starbase_galactic_hall_modules` | 100 `rare_crystals` + 1000 `alloys` + 2500 `unity` + 500 `influence` | 1800 | — |

**Модули · 25** — `common/starbase_modules/00_arkship_weapon_modules.txt`

| Название | ID | Строка | Категория | Цена | Дни | `possible` |
|---|---|---:|---|---|---:|---|
| Ангарные отсеки | `arkship_hangar_bay` | 4 | `starbase_arkship_upgrades` | 250 `alloys` + 45 `exotic_gases` | 180 | — |
| Ангары древних дронов-бурильщиков | `arkship_archaeo_hangar_bay` | 53 | `starbase_arkship_upgrades` | 250 `alloys` + 75 `minor_artifacts` | 180 | — |
| Ангары псионических бомбардировщиков | `arkship_psionic_hangar_bay` | 106 | `starbase_arkship_upgrades` | 550 `alloys` + 25 `sr_zro` | 180 | — |
| Ангары жгутиков амёбы | `arkship_amoeba_hangar_bay` | 155 | `starbase_arkship_upgrades` | 120 `alloys` | 180 | — |
| Ангары штурмовиков роя | `arkship_swarm_hangar_bay` | 203 | `starbase_arkship_upgrades` | 85 `alloys` + 45 `exotic_gases` | 180 | — |
| Лазерная батарея | `arkship_laser_battery` | 252 | `starbase_arkship_upgrades` | 100 `alloys` + 45 `rare_crystals` | 180 | — |
| Батарея древних обрушителей | `arkship_archaeo_laser_battery` | 301 | `starbase_arkship_upgrades` | 250 `alloys` + 75 `minor_artifacts` | 180 | — |
| Установка лучевого копья | `arkship_lance_battery` | 354 | `starbase_arkship_upgrades` | 300 `alloys` + 150 `rare_crystals` | 180 | — |
| Батарея лучевых излучателей | `arkship_particle_launcher` | 403 | `starbase_arkship_upgrades` | 500 `alloys` + 250 `exotic_gases` | 180 | — |
| Батарея пусковых установок на зро | `arkship_psionic_torpedo` | 452 | `starbase_arkship_upgrades` | 825 `alloys` + 250 `sr_zro` | 180 | — |
| Установка дуговых излучателей | `arkship_arc_emitter_battery` | 501 | `starbase_arkship_upgrades` | 300 `alloys` + 150 `rare_crystals` | 180 | — |
| Батарея псионических молний | `arkship_psionic_lightning_battery` | 550 | `starbase_arkship_upgrades` | 175 `alloys` + 25 `sr_zro` | 180 | — |
| Батарея ускорителей масс | `arkship_mass_driver_battery` | 599 | `starbase_arkship_upgrades` | 100 `alloys` + 45 `volatile_motes` | 180 | — |
| Древние макробатареи | `arkship_archaeo_mass_driver_battery` | 648 | `starbase_arkship_upgrades` | 250 `alloys` + 75 `minor_artifacts` | 180 | — |
| Кинетическая батарея | `arkship_kinetic_artillery_battery` | 701 | `starbase_arkship_upgrades` | 175 `alloys` + 150 `volatile_motes` | 180 | — |
| Пластичный ускоритель снарядов | `arkship_lm_accelerator` | 750 | `starbase_arkship_upgrades` | 500 `sr_living_metal` + 350 `volatile_motes` | 180 | — |
| Сверхмощные ускорители масс | `arkship_mass_accelerator` | 801 | `starbase_arkship_upgrades` | 300 `alloys` + 150 `volatile_motes` | 180 | — |
| Древняя сатураторная артиллерия | `arkship_archaeo_mass_accelerator` | 850 | `starbase_arkship_upgrades` | 825 `alloys` + 125 `minor_artifacts` | 180 | — |
| Ракетная батарея | `arkship_missile_battery` | 903 | `starbase_arkship_upgrades` | 65 `alloys` + 45 `volatile_motes` | 180 | — |
| Древняя система наноракетного огня | `arkship_archaeo_missile_battery` | 952 | `starbase_arkship_upgrades` | 250 `alloys` + 150 `minor_artifacts` | 180 | — |
| Ракетный рой | `arkship_swamer_missile_battery` | 1005 | `starbase_arkship_upgrades` | 120 `alloys` + 65 `volatile_motes` | 180 | — |
| Ракета напасти | `arkship_scourge_missile_battery` | 1054 | `starbase_arkship_upgrades` | 150 `alloys` + 45 `exotic_gases` | 180 | — |
| Зенитная батарея | `arkship_flak_battery` | 1103 | `starbase_arkship_upgrades` | 85 `alloys` | 180 | — |
| Батарея ПВО | `arkship_pd_battery` | 1141 | `starbase_arkship_upgrades` | 85 `alloys` | 180 | — |
| Древний оборонительный метатель сетей | `arkship_archaeo_pd_battery` | 1179 | `starbase_arkship_upgrades` | 100 `alloys` + 400 `minor_artifacts` | 180 | — |

**Сооружения · 26** — `common/starbase_buildings/00_arkship_colony_buildings.txt`

| Название | ID | Строка | Категория | Цена | Дни | `possible` |
|---|---|---:|---|---|---:|---|
| Сверхпроводящие каналы | `arkship_energy_hub` | 4 | `starbase_arkship_upgrades` | 100 `alloys` + 100 `exotic_gases` | 360 | — |
| Регулирование климатической оптимизации | `arkship_food_hub` | 48 | `starbase_arkship_upgrades` | 100 `alloys` + 100 `volatile_motes` | 360 | — |
| Внешние логистические системы | `arkship_trade_hub` | 92 | `starbase_arkship_upgrades` | 100 `alloys` + 100 `rare_crystals` | 360 | — |
| Центр административной координации | `arkship_bureaucracy_hub` | 140 | `starbase_arkship_upgrades` | 200 `alloys` + 300 `rare_crystals` | 360 | — |
| Синаптические реле | `arkship_synapse_hub` | 186 | `starbase_arkship_upgrades` | 200 `alloys` + 300 `exotic_gases` | 360 | — |
| Центр обслуживания | `arkship_maintenance_hub` | 234 | `starbase_arkship_upgrades` | 200 `alloys` + 300 `exotic_gases` | 360 | — |
| Промышленная сборка | `arkship_consumer_goods_hub` | 280 | `starbase_arkship_upgrades` | 200 `alloys` + 300 `rare_crystals` | 360 | — |
| Высокоэнергетические кузни | `arkship_alloys_hub` | 338 | `starbase_arkship_upgrades` | 200 `alloys` + 300 `volatile_motes` | 360 | — |
| Пси-корпус | `arkship_psi_corps` | 394 | `starbase_arkship_upgrades` | 200 `alloys` + 300 `rare_crystals` | 360 | да |
| Усилитель щитов | `arkship_shield_generator` | 496 | `starbase_arkship_upgrades` | 200 `alloys` + 300 `rare_crystals` | 360 | да |
| Биржа | `arkship_galactic_stock_exchange` | 550 | `starbase_arkship_upgrades` | 200 `alloys` + 300 `rare_crystals` | 360 | да |
| Посольский комплекс | `arkship_embassy_complex` | 639 | `starbase_arkship_upgrades` | 200 `alloys` + 300 `rare_crystals` | 360 | да |
| Имения знати | `arkship_noble_estates` | 741 | `starbase_arkship_upgrades` | 200 `alloys` + 300 `exotic_gases` | 360 | да |
| Центр подготовки рабов | `arkship_slave_processing_facility` | 830 | `starbase_arkship_upgrades` | 200 `alloys` + 300 `volatile_motes` | 360 | да |
| Бункеры для ресурсов | `arkship_resource_silo` | 921 | `starbase_arkship_upgrades` | 100 `alloys` | 180 | — |
| Станция слежения | `arkship_listening_post` | 967 | `starbase_arkship_upgrades` | 100 `alloys` | 180 | — |
| Академия космофлота | `arkship_fleet_academy` | 1043 | `starbase_arkship_upgrades` | 100 `alloys` | 360 | — |
| Секретный объект в дальнем космосе | `arkship_deep_space_black_site` | 1091 | `starbase_arkship_upgrades` | 100 `alloys` | 360 | — |
| Ирассианские верфи | `arkship_irassian_naval_yards` | 1139 | `starbase_arkship_upgrades` | 100 `alloys` + 125 `minor_artifacts` | 360 | — |
| Астрономический интерферометр юутов | `arkship_yuht_detection_array` | 1216 | `starbase_arkship_upgrades` | 100 `alloys` + 125 `minor_artifacts` | 360 | — |
| Древний усилитель щита | `arkship_archaeo_overcharger` | 1273 | `starbase_arkship_upgrades` | 100 `alloys` + 125 `minor_artifacts` | 360 | — |
| Регистратор гиперкоридоров | `arkship_warp_fluctuator` | 1335 | `starbase_arkship_upgrades` | 100 `alloys` | 360 | — |
| Комплекс обнаружения | `arkship_detection_array` | 1387 | `starbase_arkship_upgrades` | 100 `alloys` | 180 | — |
| Увеличенные культивационные палубы | `arkship_hydroponics_bay` | 1430 | `starbase_arkship_upgrades` | 100 `alloys` + 100 `exotic_gases` | 360 | — |
| Системы обработки добычи | `arkship_harvest_processing_arrays` | 1476 | `starbase_arkship_upgrades` | 100 `alloys` + 100 `volatile_motes` | 360 | — |
| Резонатор на тёмной материи | `arkship_dark_matter_detector` | 1521 | `starbase_arkship_upgrades` | 500 `alloys` + 25 `sr_dark_matter` | 360 | да |

**Сооружения · 20** — `common/starbase_buildings/00_arkship_component_buildings.txt`

| Название | ID | Строка | Категория | Цена | Дни | `possible` |
|---|---|---:|---|---|---:|---|
| Бронированная обшивка | `arkship_armor` | 4 | `starbase_arkship_upgrades` | 250 `alloys` | 180 | — |
| Регенерирующая броня | `arkship_lm_armor` | 49 | `starbase_arkship_upgrades` | 265 `sr_living_metal` | 180 | — |
| Древняя импульсная броня | `arkship_archaeo_armor` | 98 | `starbase_arkship_upgrades` | 340 `alloys` + 100 `minor_artifacts` | 180 | — |
| Массивы щитов | `arkship_shield` | 148 | `starbase_arkship_upgrades` | 65 `alloys` + 45 `exotic_gases` | 180 | — |
| Псионические щиты | `arkship_psi_shield` | 194 | `starbase_arkship_upgrades` | 150 `alloys` + 75 `sr_zro` | 180 | — |
| Древнее замедляющее поле | `arkship_archaeo_shield` | 240 | `starbase_arkship_upgrades` | 225 `alloys` + 100 `minor_artifacts` | 180 | — |
| Обшивка с внедрёнными кристаллами | `arkship_crystal_plating` | 290 | `starbase_arkship_upgrades` | 2.5 `rare_crystals` | 180 | — |
| Форсажные камеры | `arkship_afterburner` | 335 | `starbase_arkship_upgrades` | 10 `alloys` | 180 | — |
| Закалка брони | `arkship_armor_hardener` | 376 | `starbase_arkship_upgrades` | 20 `rare_crystals` | 180 | — |
| Усиление щитов | `arkship_shield_hardener` | 421 | `starbase_arkship_upgrades` | 20 `exotic_gases` | 180 | — |
| Камера роста | `arkship_growth_chamber` | 466 | `starbase_arkship_upgrades` | 250 `food` + 45 `exotic_gases` | 180 | — |
| Квантовый дестабилизатор | `arkship_quantum_destabilizer` | 505 | `starbase_arkship_upgrades` | 500 `alloys` | 180 | — |
| Подпространственная ловушка | `arkship_subspace_snare` | 543 | `starbase_arkship_upgrades` | 500 `alloys` | 180 | — |
| Демпфер щита | `arkship_shield_dampener` | 581 | `starbase_arkship_upgrades` | 500 `alloys` | 180 | — |
| Командование штурмовиками | `arkship_aura_strike_craft` | 619 | `starbase_arkship_upgrades` | 500 `alloys` | 180 | — |
| Подпространственный усилитель | `arkship_aura_hyperlane` | 657 | `starbase_arkship_upgrades` | 500 `alloys` | 180 | — |
| Радиоэлектронное подавление | `arkship_aura_pd_penetration` | 695 | `starbase_arkship_upgrades` | 500 `alloys` | 180 | — |
| Фабрика боеприпасов | `arkship_aura_bombardment` | 733 | `starbase_arkship_upgrades` | 500 `alloys` | 180 | — |
| Система захвата цели | `arkship_aura_range` | 771 | `starbase_arkship_upgrades` | 500 `alloys` | 180 | — |
| Дозор отпрыска | `arkship_offspring_outlook` | 809 | `starbase_arkship_upgrades` | 100 `alloys` + 45 `rare_crystals` | 180 | да |
