# Советские технологии — затронутые файлы игры

## Оглавление

- [Секции кораблей и станций](#секции-кораблей-и-станций)
- [Указ, технология и локализация](#указ-технология-и-локализация)
- [Штатные корпуса и компоненты](#штатные-корпуса-и-компоненты)
- [Конструктор и загрузка](#конструктор-и-загрузка)
- [Общие настройки](#общие-настройки)
- [История версий до 2.0.0](#история-версий-до-200)
  - [Вместимость вивария](#вместимость-вивария)
  - [Военные цели приоритетов](#военные-цели-приоритетов)
  - [Пределы флота](#пределы-флота)
  - [Переоснащение кораблей](#переоснащение-кораблей)
  - [Советские корпуса и оснащение](#советские-корпуса-и-оснащение)
  - [Цитадели в дальнем космосе](#цитадели-в-дальнем-космосе)
  - [Интерфейс конструктора](#интерфейс-конструктора)
    - [Размеры и порядок заполнения](#размеры-и-порядок-заполнения)
    - [Граничные случаи и проверка](#граничные-случаи-и-проверка)

## Секции кораблей и станций

Версия 2.0.3 для Stellaris 4.6.2 (`v4.6.*`). [English version](VANILLA_CHANGES_EN.md)

Мод добавляет 43 секции с префиксом `RB_ST_` к 13 штатным типам. Ванильные секции остаются доступны. Позиции сверены с файлами `00_ship_sizes.txt`, `00_starbases.txt`, `01_colossi.txt`, `18_juggernauts.txt` и `00_space_citadel.txt` в `common/ship_sizes/`.

| Тип и файл мода | Файл в `common/section_templates/` | Секций | Позиции и нижние ячейки каждой секции |
|---|---|---:|---|
| [`corvette`](../../RB_ST/mod/common/section_templates/rb_st_corvette.txt) | `corvette.txt` | 2 | `mid` — 10 S + 80 A |
| [`frigate`](../../RB_ST/mod/common/section_templates/rb_st_frigate.txt) | `corvette.txt` | 1 | `mid` — 10 S + 80 A |
| [`destroyer`](../../RB_ST/mod/common/section_templates/rb_st_destroyer.txt) | `destroyer.txt` | 6 | `bow` — 15 S<br>`stern` — 80 A |
| [`cruiser`](../../RB_ST/mod/common/section_templates/rb_st_cruiser.txt) | `cruiser.txt` | 9 | `bow` — 10 M<br>`mid` — 10 M<br>`stern` — 80 A |
| [`battleship`](../../RB_ST/mod/common/section_templates/rb_st_battleship.txt) | `battleship.txt` | 10 | `bow` — 10 L<br>`mid` — 10 L<br>`stern` — 80 A |
| [`titan`](../../RB_ST/mod/common/section_templates/rb_st_titan.txt) | `titan.txt` | 3 | `bow` — 15 L<br>`mid` — 15 L<br>`stern` — 80 A |
| [`juggernaut`](../../RB_ST/mod/common/section_templates/rb_st_juggernaut.txt) | `juggernaut.txt` | 1 | `core` — 35 L + 80 A |
| [`military_station_small`](../../RB_ST/mod/common/section_templates/rb_st_military_station_small.txt) | `other.txt` | 6 | `west`, `east` — 10 M + 80 A |
| [`ion_cannon`](../../RB_ST/mod/common/section_templates/rb_st_ion_cannon.txt) | `starbase.txt` | 1 | `ship` — 15 L + 80 A |
| [`colossus`](../../RB_ST/mod/common/section_templates/rb_st_colossus.txt) | `colossus.txt` | 1 | `ship` — 15 L |
| [`starbase_deep_space_citadel_1`](../../RB_ST/mod/common/section_templates/rb_st_starbase_deep_space_citadel_1.txt) | `space_citadel.txt` | 1 | `core` — 15 L + 80 A |
| [`starbase_deep_space_citadel_2`](../../RB_ST/mod/common/section_templates/rb_st_starbase_deep_space_citadel_2.txt) | `space_citadel.txt` | 1 | `core` — 20 L + 80 A |
| [`starbase_deep_space_citadel_3`](../../RB_ST/mod/common/section_templates/rb_st_starbase_deep_space_citadel_3.txt) | `space_citadel.txt` | 1 | `core` — 30 L + 80 A |

Исходный ключ `CORVETTE_MID_M1S1` относится к фрегату. У платформы каждый вариант подходит для обеих сторон. Две советские секции дают в сумме 160 A. У цитаделей добавлены секции для трёх штатных уровней. Строительство, события, корпуса и реакторы остаются штатными.

Сохранены модели, значки, теги, 170 верхних ячеек с креплениями и условия расчёта стоимости. У платформы используются `@defense_platform_section_cost` и `@halved_alloy_to_food_cost_ratio` из `common/scripted_variables/03_scripted_variables_ships.txt` и `common/scripted_variables/08_scripted_variables_biogenesis.txt`. Вес выбора ИИ равен нулю. В 22 секциях с 60 A в версии 1.0.4 доступно по 80 A. У остальных 21 секции ячеек A нет.

## Указ, технология и локализация

[Указ](../../RB_ST/mod/common/edicts/rb_st_edicts.txt) `rb_st_soviet_sections` доступен игроку без технологии `rb_st_soviet_technology`. При принятии `give_technology` выдаёт её государству. Все 43 секции требуют эту технологию в `prerequisites`. Доступ сохраняется после истечения однодневного указа.

У четырёх вариантов `AND` объединяет технологию указа со штатным условием. Для `CRUISER_BOW_M1S2` и `CRUISER_MID_M2S2` нужна `tech_torpedoes_1`. У `BATTLESHIP_BOW_M2S4` сохранён выбор из семи технологий через `OR`. У `MISSILE_MILITARY_STATION_SECTION` сохранено исходное дерево `OR` и `AND`. Доступ к самим корпусам определяется игрой.

[Технология](../../RB_ST/mod/common/technology/rb_st_technology.txt) использует `@tier1cost1` из `common/scripted_variables/00_scripted_variables.txt` и `gfx/interface/icons/technologies/tech_corvettes.dds`. Стартовой выдачи нет, вес исследования равен нулю, обратная разработка отключена. Значок указа `GFX_edict_type_policy` определён в `interface/main.gfx`.

Описания [на русском](../../RB_ST/mod/localisation/russian/rb_st_l_russian.yml) и [английском](../../RB_ST/mod/localisation/english/rb_st_l_english.yml) ссылаются на `SHIP_DESIGNER` из `main_1_l_*.yml`. Красные [русские](../../RB_ST/mod/localisation/russian/rb_st_sections_l_russian.yml) и [английские](../../RB_ST/mod/localisation/english/rb_st_sections_l_english.yml) названия содержат ссылки на ключи из `ship_sections_l_*.yml`, `apocalypse_l_*.yml` и `biogenesis_l_*.yml`. Форма слова «Советский» согласована с исходным названием.

## Штатные корпуса и компоненты

В 2.0.3 мод использует штатные размеры из `common/ship_sizes/00_ship_sizes.txt` и `common/scripted_variables/03_scripted_variables_ships.txt`. Значения `size_multiplier` для корвета, фрегата и эсминца равны 5, 8 и 10. Боевые компьютеры и маскировка используют `common/component_templates/00_utilities_roles.txt` и `common/component_templates/00_utilities_aux_first_contact.txt`. Собственных копий оснащения, реакторов или цепочек улучшения цитаделей в поставке нет. Строительство и военные цели обрабатывает игра.

## Конструктор и загрузка

[Конструктор](../../RB_ST/mod/interface/ship_designer.gui) заменяет `interface/ship_designer.gui`. Основа — Proper 4K UI 0.1. При ширине 3840 значение `section_entries_per_row` равно 4. Счётчики при ширине строки 1944, 2610 и 3249 равны 3, 4 и 5. Обязательные компоненты и основной 3D-вид сохраняют разметку зависимости.

В нижней ленте при ширине интерфейса от 3456 пикселей размер `ship_design_entry` составляет 360 × 200 пикселей. Ширина поля названия — 297 пикселей, миниатюры — 356, рамки — 378, области нажатия — 364. Размеры самой ленты и её прокрутка сохранены. [Размеры карточки](TZ_DESIGN_CARDS_RU.md#размеры-карточки)

[Настройка ширины имени](../../RB_ST/mod/unchecked_defines/rb_st_ship_name_width.txt) переопределяет `NInterface.SHIP_NAME_CAP_LENGTH` из `unchecked_defines/00_interface.txt`. Игра и Proper 4K UI задают 175, RB_ST задаёт 297. Значение действует на всех разрешениях. RB_ST сохраняет `SHIP_NAME_SIZE_MAX` без изменений. Влияние на ввод имени проекта и переименование флота требует [проверки в игре](TZ_DESIGN_NAME_INPUT_RU.md#проверка).

В `sections` блок смещён вправо на 120 пикселей. Ширина `section_instance_entry` равна 530. Сетки `weapon_slots` и `utility_slots` используют `min_component_slots` 11 × 11, шаг 44 и обходятся без прокрутки. Скрыты две декоративные подложки на пять столбцов. Общий `component_slot` имеет размер 42 × 42 и масштаб слоёв 0,40. Это затрагивает штатные секции и фауну. Шаг отдельных сеток фауны сохранён.

У обоих слоёв `grabbed_icon` масштаб 0,5 и смещение (−29, −29). Размеры спрайтов задаются в `interface/ship_designer.gfx` и текстурах Proper 4K UI. Мод не заменяет эти файлы. [Размеры и привязки](TZ_PROPER_4K_UI_RU.md#сетки-и-указатель)

Порядок загрузки — UI Overhaul Dynamic → UI Overhaul Dynamic - Improved Text → Proper 4K UI (x1.8) for UIOD → Soviet Technologies. Масштаб интерфейса 100%. Отключить RB_ST_EXP. [Проверки в игре](TZ_PROPER_4K_UI_RU.md#приёмка-в-игре).

## Общие настройки

[Файлы в common/defines](../../RB_ST/mod/common/defines/) меняют четыре значения из `common/defines/00_defines.txt`. [Отдельная переменная](../../RB_ST/mod/common/scripted_variables/000_rb_st_vivarium.txt) задаёт второй предел вивария до загрузки `common/scripted_variables/07_scripted_variables_grand_archive.txt`.

| Параметр | Stellaris | RB_ST |
|---|---:|---:|
| `NGameplay.COMMAND_LIMIT_MAX` | 1 000 | 8 000 |
| `NGameplay.NAVAL_CAPACITY_MAX` | 9 999 | 80 000 |
| `NEconomy.FLEET_UPGRADE_TIME_COST_MULT` | 0.50 | 0.01 |
| `NGameplay.MAX_VIVARIUM_CAPACITY` | 1 000 | 100 000 |
| `@max_vivarium_capacity` | 1 000 | 100 000 |

Настройки действуют для всех государств независимо от указа. Повышение пределов само по себе не добавляет вместимость. Великий архив по-прежнему даёт 250 единиц (`@grand_archive_vivarium_capacity`). В `common/script_values/05_script_values_grand_archive.txt` функция `get_vivarium_capacity` округляет значение вниз и применяет предел. Функция `get_vivarium_slots_left` использует результат для расчёта свободных мест. Обе функции сохранены без изменений.

## История версий до 2.0.0

Ниже описана прежняя реализация. Пути к её файлам относятся к соответствующим выпускам.

### Вместимость вивария

В RB_ST 1.0.4 предел в движке и в скриптах повышен с 1 000 до 100 000. [ТЗ и проверки](TZ_VIVARIUM_RU.md)

| Файл Stellaris 4.6.2 | Использование |
|---|---|
| `common/defines/00_defines.txt` | Переопределение RB_ST (`common/defines/rb_st_vivarium.txt`) задаёт `NGameplay.MAX_VIVARIUM_CAPACITY = 100000`. |
| `common/scripted_variables/07_scripted_variables_grand_archive.txt` | Файл переменной RB_ST (`common/scripted_variables/000_rb_st_vivarium.txt`) идёт перед ванильным по имени и задаёт только `@max_vivarium_capacity = 100000`. Значение `@grand_archive_vivarium_capacity` остаётся равным 250. |
| `common/script_values/05_script_values_grand_archive.txt` | Штатный расчёт `get_vivarium_capacity` применяет новый предел после учёта бонусов и округления вниз. `get_vivarium_slots_left` использует результат для расчёта свободных мест. Обе функции остаются без изменений. |

### Военные цели приоритетов

В RB_ST 1.0.3 обработчик мода (`common/on_actions/rb_st_focus.txt`) добавляет событие `rb_st_focus.1` (`events/rb_st_focus_events.txt`) к `on_ship_built` из `common/on_actions/00_on_actions.txt`. Событие обрабатывает только [шесть советских корпусов](TZ_FOCUS_COUNTERS_RU.md#счётчики). Все файлы игры сохраняются без переопределений для этих целей.

| Файл Stellaris 4.6.2 | Использование |
|---|---|
| `events/focus_events_1.txt` | Штатная инициализация счётчиков в `focus.5` и условия событий `focus.15`, `focus.605`, `focus.625`, `focus.705`, `focus.710`, `focus.715`. Обычные корпуса учитывают штатные события. |
| `common/country_focus/focus_cards/00_conquest_focus_cards.txt` | Мод проверяет и увеличивает переменные, которые читают карточки 110, 115, 210, 525, 530 и 535. Для титанов и джаггернаутов используются имена из карточек, поскольку в проверках событий `focus.710` и `focus.715` имена отличаются. |
| `common/scripted_variables/09_scripted_variables_focus.txt` | Пороги `@focus_goal_built_*` ограничивают начисление прогресса при завершении строительства. |

### Пределы флота

RB_ST переопределяет два параметра блока `NGameplay` из игрового `common/defines/00_defines.txt`. Параметр `COMMAND_LIMIT_MAX` повышен с 1 000 до 5 000, а `NAVAL_CAPACITY_MAX` — с 9 999 до 40 000. Определение мода (`common/defines/rb_st_fleet_limits.txt`)

### Переоснащение кораблей

В `common/defines/00_defines.txt` игры для `NEconomy.FLEET_UPGRADE_TIME_COST_MULT` задано `0.50`. RB_ST задаёт `0.01` для всех государств. Определение мода (`common/defines/rb_st_fleet_upgrade_time.txt`)

### Советские корпуса и оснащение

Начиная с 0.0.7 указ `rb_st_planned_economy` использует штатные обработчики `effect` и `on_disabled` по образцу `auto_hunker_down` из `common/edicts/00_edicts.txt`. Флаг `rb_st_soviet_tech` входит в условие `potential_country` всех десяти новых корпусов. Определение указа (`common/edicts/rb_st_edicts.txt`) · Корпуса (`common/ship_sizes/rb_st_hulls.txt`)

| Исходные данные в `common/` | Как их использует RB_ST |
|---|---|
| `ship_sizes/{00_ship_sizes,00_starbases,01_colossi,18_juggernauts}.txt` | Требования технологий, модели, оборудование, строительство и исходные условия доступа. |
| `section_templates/{corvette,destroyer,cruiser,battleship,titan,juggernaut,other,starbase,colossus}.txt` | Сорок секций. Сохранены подходящие позиции корпуса, крепления оружия, модели и собственные технологии секций. Числа нижних слотов заданы в ТЗ. |
| `component_templates/00_{biogenesis_utilities,biogenesis_weapons,utilities_auras,utilities_aux_first_contact,utilities_reactors,utilities_roles,utilities_thrusters,weapons_archaeotechnology,weapons_extra_large,weapons_planet_killer}.txt`, `component_templates/weapon_components.csv` | Совместимость компонентов с советскими корпусами, цепочки улучшений и характеристики спецоружия. |
| `scripted_variables/02_scripted_variables_component_cost.txt` | Каждый советский реактор умножает соответствующую ванильную константу мощности на два. |
| `scripted_triggers/07_scripted_triggers_ships.txt` | Исходные группы корпусов для реакторов, двигателей, компьютеров и другого оборудования. Ограничения строительства используются по исходным именам. |
| `scripted_triggers/01_scripted_triggers_planet_killers.txt`, `on_actions/01_planet_destruction.txt` | Для восьми новых ключей оружия колосса зарегистрированы проверки цели и обработчики приказа. |
| `starbase_levels/01_juggernauts.txt` | Скопирован уровень мобильной базы с привязкой к советскому джаггернауту. |

Исходные определения кораблей, секций, компонентов и лимитов читаются из установленной игры. Собственные объекты поставляются отдельными файлами мода. [Правила генерации](../../Instruments/RB_ST_Hulls/README_RU.md) · [Таблица секций](TZ_SOVIET_HULLS_RU.md#корпуса-и-секции)

Начиная с 0.0.8 локализация использует реестр `shipsize_*` из игрового `logs/script_documentation/modifiers.log` и пять форм ключей из `setup.log`. Исходные названия характеристик берутся из локализации установленной игры, в том числе из `localisation/english/modifiers_1_l_english.yml` и его русского аналога. [Перечень суффиксов и правила согласования](../../Instruments/RB_ST_Hulls/localization_rules.json)

В 0.0.9 файл `common/ship_sizes/rb_st_vanilla_hulls.txt` переопределяет десять исходных ключей из четырёх перечисленных файлов `ship_sizes`. В каждом определении к `potential_country` добавлено условие отсутствия флага `rb_st_soviet_tech`. Имя файла идёт после исходных имён в порядке загрузки. При диагностике сообщения о повторном ключе следует сверять с путём реально выбранного определения. Переопределения RB_ST (`common/ship_sizes/rb_st_vanilla_hulls.txt`)

### Цитадели в дальнем космосе

| Исходные файлы в `common/` | Что использует или переопределяет RB_ST 0.0.13 |
|---|---|
| `ship_sizes/00_space_citadel.txt`, `section_templates/space_citadel.txt` | Три пары корпусов и три советские секции. Флаг указа выбирает доступный корпус каждого уровня в `potential_country`. Условия переоснащения ссылаются на корпус своего уровня и ветки. |
| `megastructures/19_deep_space_citadel.txt`, `starbase_levels/04_space_citadel_levels.txt` | Два варианта закладки и две последовательности улучшения. Лимит учитывает готовые базы и стройплощадки обеих веток. Для меню строительства используется штатная текстура из `interface/megastructure_selection.gfx`. |
| `component_templates/00_{biogenesis_utilities,utilities_reactors,utilities_roles,dsc_auras,utilities_auras,weapons_extra_large,weapons_archaeotechnology,biogenesis_weapons,weapons_projectile}.txt` | Реакторы, компьютеры, ауры и штатное вооружение. Восьми вариантам больших автопушек добавлена проверка, распространяющая запрет установки на базах на новые корпуса. |
| `scripted_triggers/05_scripted_triggers_biogenesis.txt`, `scripted_triggers/09_scripted_triggers_nomads.txt`, `game_rules/00_rules.txt` | Распознавание станции и корпуса цитадели, ограничения кочевников и ремонт кораблей. Условия строительства платформ и ионных пушек в двух исходных файлах корпусов также учитывают советскую ветку. |
| `buildings/22_biogenesis_buildings.txt`, `script_values/06_script_values_biogenesis.txt` | RB_ST берёт «Станцию связи с цитаделью» из PIF и расширяет две проверки уровня III в подсказках. Файлы механик и настройки здания предоставляет PIF. Множитель должностей учитывает высшую ступень любой ветки в системе. [Исходное здание PIF](../../PIF/common/buildings/pif_22_biogenesis_buildings_building_citadel_uplink.txt) |
| `static_modifiers/23_static_modifiers_biogenesis.txt`, `governments/councilors/05_biogenesis_councilors.txt` | Пять модификаторов оборонительных станций и бонус прочности от советника распространяются на соответствующие советские корпуса. |

[Условия приёмки](TZ_DEEP_SPACE_CITADELS_RU.md#приёмка)

### Интерфейс конструктора

В версиях 0.0.3 и 0.0.4 файл `interface/ship_designer.gui` загружался из UI Overhaul Dynamic (Workshop ID `1623423360`). В шаблоне `section_instance_entry` игра запрашивает непосредственно дочернюю сетку `gridBoxType` с именем `utility_slots`. Фон с контурами пустых ячеек рисуется отдельным элементом `ship_designer_black_fade_lower`.

В 0.0.5 RB_ST поставляет копию этого файла из UI Overhaul Dynamic. В шаблон обычной секции `section_instance_entry` добавлены горизонтальная полоса `right_horizontal_slider_thick`, плавная прокрутка, отсечение по границам окна и прозрачный фон `GFX_invisible`. Полосу определяет зависимость в `interface/ui_overhaul_qhd-gfx/ui_overhaul_qhd_scrollbar.gui`. Обе сетки остались непосредственными дочерними элементами секции. Разметка RB_ST (`interface/ship_designer.gui`) · [ТЗ опыта](TZ_SECTION_NAVIGATION_RU.md)

В ванильной разметке у нижней сетки заданы `max_slots_horizontal = 3` и `max_slots_vertical = 5`. Исходная разметка UI Overhaul Dynamic задаёт только `max_slots_horizontal = 5`, а у отдельного параметра `min_component_slots` обе координаты равны 5.

В 0.0.6 изменены расстояние между элементами списка `sections` и геометрия шаблона `section_instance_entry`. Начальное значение `max_slots_horizontal` нижней сетки равно 10. При выборе секции игра заменяет его расчётным значением. При шаге 49 объявленная граница X равна −123. С боковым отступом 12 расчётный первый столбец лежит на 12 единиц правее этой границы для 50 слотов и на 37 для 45. Для компактной секции он начинается в X = 12 относительно исходной позиции окна. Малый исходный прямоугольник сетки позволяет проверить, как окно измеряет заполненные ячейки. Фактические пределы ползунка проверяются в игре. [Доработка диапазона и отступов](TZ_SECTION_NAVIGATION_RU.md#доработка-диапазона-и-отступов)

В версиях 0.0.1 и 0.0.2 RB_ST переопределял этот файл для эксперимента с прокруткой. В версии 0.0.2 фон прокручиваемой области ссылался на `GFX_invisible` из `interface/main.gfx`. [История изменений](CHANGELOG_RU.md)

В 0.0.7 для 95 слотов джаггернаута расчётный диапазон нижней сетки расширен до 19 столбцов. При шаге 44, 49 и 56 начальная граница равна −308, −343 и −392 соответственно. Доступ к обоим крайним столбцам проверяется в игре.

#### Размеры и порядок заполнения

При выборе секции движок обрабатывает две группы. Верхняя сетка получает вооружение, нижняя — защиту и вспомогательные системы вместе. Для каждой группы конструктор сначала считает подходящие слоты `N`, включая свободные, затем ещё раз обходит слоты секции с тем же фильтром и создаёт ячейки. Установленный компонент нужен на этапе заполнения ячейки. В опыте 0.0.3 нижняя сетка советского перехватчика получала 45 позиций даже в пустом проекте, а три орудийных крепления учитываются отдельно.

Игра читает обе координаты позиции `min_component_slots`. После ограничения снизу `x = max(1, x)` и `y = max(1, y)` она записывает в рабочую сетку ширину `W = max(x, ceil(N / x))` и вместимость по вертикали `H = y`. Ширина остаётся равной `x` до `N = x²` включительно. При большем числе слотов она растёт. Для 45 слотов наименьшая расчётная ширина при подборе `x` равна семи.

Рабочие ячейки добавляются в порядке слотов секции. В штатной нижней сетке индекс `i` отсчитывается от нуля слева направо и снизу вверх. Столбец равен `i % W`, ряд — `floor(i / W)`. Верхняя сетка начинается слева вверху. После расчёта ширины конструктор центрирует сетку секции по горизонтали. При шаге 49 единиц интерфейса расширение с пяти до девяти столбцов сдвигает левый край на 98 единиц влево. Масштаб интерфейса влияет на шаг и экранные размеры ячейки.

При `add_horizontal = no` сетка сначала заполняет столбец. Столбец равен `floor(i / H)`, ряд — `i % H`. При обоих направлениях вставка за пределами `W × H` возвращает отказ. Например, при `N = 45, x = 5, y = 3` рассчитаны девять столбцов на три ряда, и размещаются только 27 кнопок. Эта проверка вместимости сама по себе не включает прокрутку.

В сборке 4.6.2 (9281) разбор `gridBoxType` (RVA `0x1E23300`) передаёт поля `verticalScrollbar` и `horizontalScrollbar` общему обработчику (RVA `0x1DC9840`). Ни он, ни дополнительный игровой обработчик не привязывают полосу к сетке. В разметке UI Overhaul Dynamic рабочий пример вертикальной прокрутки списка классов кораблей задаёт полосу у контейнера `ship_grid_window`, внутри которого находится сетка `ship_sizes_grid`. Для сетки оснащения аналогичная вложенность в прототипе 0.0.2 нарушила привязку слотов.

#### Граничные случаи и проверка

Для установленного UI Overhaul Dynamic (`x = y = 5`, заполнение по строкам) получаются следующие размеры. Последний столбец таблицы перечисляет рабочие ячейки по рядам от нижнего края.

| Слотов в нижней сетке | Расчётная ширина | Ячеек в каждом занятом ряду |
|---|---:|---|
| 4, обычный перехватчик | 5 | 4 |
| 21 | 5 | 5, 5, 5, 5, 1 |
| 25, джаггернаут | 5 | 5, 5, 5, 5, 5 |
| 26 | 6 | 6, 6, 6, 6, 2 |
| 31 | 7 | 7, 7, 7, 7, 3 |
| 41 | 9 | 9, 9, 9, 9, 5 |
| 45, советский перехватчик | 9 | 9, 9, 9, 9, 9 |
| 46 | 10 | 10, 10, 10, 10, 6 |

Вариант `x = 5, y = 9, add_horizontal = no` располагает 45 ячеек в пяти столбцах по девять. Тот же режим располагает четыре ячейки обычного корвета в одном столбце, а 25 ячеек джаггернаута — в трёх столбцах по 9, 9 и 7. При сохранении штатного заполнения по строкам одно увеличение `y` до 9 оставляет советскому перехватчику пять занятых рядов по девять.

Для Stellaris 4.6.2 (9281) проверены отбор и добавление слотов секции (RVA `0x11F09F0`), расчёт размеров и центрирование (`0x11EFA40`), выбор координат и проверка вместимости (`0x3C8D60`). Расчётная модель проверена для 0–250 слотов, шести пар параметров и обоих направлений заполнения. Игровые снимки подтверждают штатные раскладки для 4, 25 и 45 нижних слотов. Остальные значения и режим заполнения по столбцам проверены расчётом.
