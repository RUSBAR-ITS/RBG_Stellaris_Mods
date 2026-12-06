# ТЗ Leader Editor — судьбоносные черты

## Оглавление

- [Объём и источники](#объём-и-источники)
- [Устройство меню](#устройство-меню)
- [Уровневые черты](#уровневые-черты)
- [Черты происхождений и гражданских моделей](#черты-происхождений-и-гражданских-моделей)
- [Событийные черты](#событийные-черты)
- [Черты уникальных лидеров](#черты-уникальных-лидеров)
- [Приёмочные проверки](#приёмочные-проверки)

## Объём и источники

**Реализовано в RB_LE 0.1.9. Предстоит проверка в игре.** Каталог выдачи охватывает все ванильные определения с `leader_trait_type = destiny` из Stellaris 4.6.1 (25d2). В этой выборке 85 ID и 84 семейства. Каждому ID назначается один раздел по способу получения. Класс, место службы и личный принцип определяют доступность внутри раздела.

| Раздел | ID | Семейств |
|---|---:|---:|
| Уровневые черты | 40 | 40 |
| Черты происхождений и гражданских моделей | 2 | 2 |
| Событийные черты | 4 | 4 |
| Черты уникальных лидеров | 39 | 38 |

Уровневую выдачу определяют игровые правила и определения черт. Для оставшихся 45 ID указана конкретная ванильная выдача через событие или скриптовый эффект. У 44 явно задано `randomized = no`. Исключение — II ранг черты Кронена: у него задано `replace_traits`, а поле `randomized` отсутствует. В меню оба ранга принадлежат одному персональному семейству. Порог 8-го уровня и обычный выбор из трёх вариантов относятся к естественному повышению. Редактор показывает все подходящие черты без порога уровня. Ограничения по содержимому DLC, технологии, традиции, типу державы и личному принципу сохраняются там, где этого требует путь выдачи. Прохождение сюжета и вероятность выпадения сами по себе кнопку не ограничивают. [Игровые правила](<E:/SteamLibrary/steamapps/common/Stellaris/common/game_rules/00_rules.txt:1703>) · [Определения игры](<E:/SteamLibrary/steamapps/common/Stellaris/common/defines/00_defines.txt:835>) · [Ванильный каталог черт](<E:/SteamLibrary/steamapps/common/Stellaris/common/traits>)

## Устройство меню

В «Личное дело → Черты → Добавить черты» после «Ветеранские черты» появляется «Судьбоносные черты». Порядок его четырёх подразделов соответствует таблице выше. Каждый открывает плоский список. Кнопка подраздела, его родителя и «Добавить черты» видна, пока ниже доступна хотя бы одна выдача для выбранного лидера. Получение ветеранского класса само по себе не открывает пустой раздел.

- Показывать до десяти доступных строк на страницу. При двух и более страницах выводить номер и кнопки «Следующая», «Предыдущая» с переходом по кругу. Ниже идут «Назад» и «Выход». При одной странице оставлять только последние две кнопки навигации.
- В строке выдачи показывать собранный значок и локализованное название предлагаемого ранга. У папок и навигации значков черт нет. В подсказке выводить название, описание и игровые эффекты этого ранга с условиями их действия. Например, у черты советника указывать эффект работы в совете. Для самой выдачи место в совете требуется только там, где оно идентифицирует получателя, как у гештальт-узла.
- При открытии и повторно перед выдачей проверять выбранного лидера, его принадлежность игроку, наличие ранга и прямых оппозитов и условия строки. После выбора обновлять текущую страницу, при необходимости последнюю оставшуюся страницу или ближайшее доступное родительское меню. Смена лидера требует построить список заново.
- Выдать выбранный ID стандартным эффектом черты. Не расходовать очередной штатный выбор при повышении уровня, не нанимать и не создавать персонажа, не исполнять сюжетную цепочку. Собственные эффекты получения черты обрабатываются игрой. Снятие по-прежнему работает через общий каталог по фактическому `has_trait`. [Навигация и снятие](DOSSIER_MENU_REQUIREMENTS_RU.md#снятие-черт)

## Уровневые черты

Общий фильтр этой ветки исключает владельца-гештальта и фракцию кризиса согласно `can_leader_get_destiny_trait`. Дальше проверяются класс и ветеранская специализация выбранного лидера. Galactic Paragons требуется для обычного пути всех строк, кроме указанного варианта `leader_trait_collective_wisdom`. В таблице «—» означает, что достаточно общих условий и указанной специализации. Первые 24 строки сгруппированы по назначению, последние 16 — черты с ванильным подзаголовком `paragon_councilor_trait`. При фильтрации сохранять относительный порядок строк.

| Черта | ID | Ветеранская специализация | Дополнительное условие или исключение |
|---|---|---|---|
| Мастер по оружию | `leader_trait_master_gunner` | Адмирал | — |
| Бдительный командор | `leader_trait_destiny_engineer` | Адмирал | — |
| Тактик-партизан | `leader_trait_guerilla_tactics` | Адмирал | — |
| Имперский щит | `leader_trait_survivalist` | Адмирал | `trait_is_nomad_check = no` |
| Крушитель крепостей | `leader_trait_fortress_cracker` | Генерал | — |
| Верховный воитель | `leader_trait_supreme_warrior` | Генерал | — |
| Аболиционист | `leader_trait_chainbreaker` | Генерал | Личный эгалитаризм |
| Составитель ксенокаталогов | `leader_trait_xeno_cataloger` | Исследователь | — |
| Исследователь фронтира | `leader_trait_frontier_adventurer` | Исследователь | Также Ancient Relics |
| Выразительный рассказчик | `leader_trait_midas_touch` | Учёный | — |
| Кропотливость | `leader_trait_collective_wisdom` | Учёный | Без Galactic Paragons подходит любой учёный, в том числе без специализации. |
| Планетарный аналитик | `leader_trait_surveyor` | Комиссар / Аналитик | — |
| Ксенопосредник | `leader_trait_mediator` | Комиссар / Промышленник / Аналитик | Личная ксенофилия |
| Проповедник Покрова | `leader_trait_shroud_preacher` | Комиссар / Промышленник / Аналитик | Псионическое ограничение¹. У владельца отсутствует `origin_mindwardens`, у лидера отсутствует `mindwarden_commander`. |
| Повелитель роботов | `leader_trait_robotist` | Комиссар / Промышленник / Аналитик | У владельца есть `tech_robotic_workers`, кибернетическое возвышение или `is_individual_machine = yes`. |
| Искатель истины | `leader_trait_truth_seeker` | Аналитик | Псионическое ограничение¹ |
| Верховный десятник | `leader_trait_taskmaster` | Комиссар | — |
| Безжалостный организатор | `leader_trait_arbiter` | Комиссар | — |
| Почётный воевода | `leader_trait_honored_warmaster` | Комиссар | Личная ксенофилия |
| Вербовщик учёных | `leader_trait_academia_recruiter` | Комиссар | Личный материализм |
| Урбанист | `leader_trait_urbanist` | Промышленник | — |
| Покровитель элит | `leader_trait_efficient` | Промышленник | — |
| Утопический идеалист | `leader_trait_utopian_idealist` | Промышленник | — |
| Побуждающий к действию | `leader_trait_galvanizer` | Промышленник | — |
| Проницательный наставник | `leader_trait_educator` | Стратег / Посол / Советник / Статистик | — |
| Опытный бюрократ | `leader_trait_master_bureaucrat` | Стратег / Посол / Советник / Статистик | — |
| Военный куратор | `leader_trait_military_overseer` | Стратег | — |
| Гениальный бронник | `leader_trait_armorer` | Стратег | — |
| Вершитель войн | `leader_trait_maven_of_war` | Стратег | — |
| Почётный интендант | `leader_trait_bellicose` | Стратег | — |
| Миротворец | `leader_trait_peacekeeper` | Стратег / Советник | — |
| Серый посредник | `leader_trait_spymaster` | Посол | — |
| Опытный дипломат | `leader_trait_master_diplomat` | Посол | Владелец удовлетворяет `is_homicidal = no`. Отсутствуют оба ранга `leader_trait_reclusive`. |
| Имперский герольд | `leader_trait_totalitarian` | Посол | Личный авторитаризм |
| Серый кардинал | `leader_trait_supreme_organizer` | Советник | `trait_is_wilderness_check = no` |
| Авторитет | `leader_trait_diplo_weight` | Делегат | — |
| Взаимная поддержка | `leader_trait_supporting_voter` | Делегат | — |
| Увлечённый просветитель | `leader_trait_knowledge_for_the_masses` | Статистик | — |
| Великий исследователь | `leader_trait_great_researcher` | Статистик | — |
| Блистательный судостроитель | `leader_trait_brilliant_shipwright` | Статистик | — |

¹ У «Проповедника Покрова» и «Искателя истины» отсекаются кибернетическое, генетическое и синтетическое возвышения, гражданская модель естественного замысла и индивидуальные машины. Псионический путь увеличивает шанс при обычном выборе. Для видимости достаточно пройти перечисленные ограничения. Личный принцип проверяется только там, где он прямо указан в таблице. У «Опытного дипломата» проверять оба прямых оппозита, `leader_trait_reclusive` и `leader_trait_reclusive_2`. Между самими 85 судьбоносными ID прямых оппозитов нет.

Контроль числа кандидатов по специализации при наличии DLC, до дополнительных фильтров конкретного персонажа и державы:

| Класс | Число строк по специализациям |
|---|---|
| Командир | Адмирал 4, Генерал 3, Комиссар 8, Стратег 7 |
| Чиновник | Делегат 2, Промышленник 7, Посол 5, Советник 4 |
| Учёный | Исследователь 2, Учёный 2, Аналитик 5, Статистик 5 |

## Черты происхождений и гражданских моделей

| Черта и ID | Условия выдачи в редакторе | Ванильный источник |
|---|---|---|
| Тактические алгоритмы · `leader_trait_tactical_algorithms` | Обычный командир машинного разума с гражданской моделью `civic_machine_tactical_algorithms`. Нужен The Machine Age. Исключить узлы. Повторный найм или нахождение в резерве не требуется. | [leader_events_2.txt:103](<E:/SteamLibrary/steamapps/common/Stellaris/events/leader_events_2.txt:103>), [leader_events_2.txt:531](<E:/SteamLibrary/steamapps/common/Stellaris/events/leader_events_2.txt:531>) |
| Сверххищник · `trait_ruler_apex_predator` | Действующий правитель диктаторской державы с `origin_evolutionary_predators`. Нужен BioGenesis. У державы мутационная форма власти (`is_mutation_authority`) либо принята завершающая традиция `tr_mutation_finish`. | [biogenesis_events.txt:3409](<E:/SteamLibrary/steamapps/common/Stellaris/events/biogenesis_events.txt:3409>), [biogenesis_origin_events.txt:1631](<E:/SteamLibrary/steamapps/common/Stellaris/events/biogenesis_origin_events.txt:1631>) |

У этой ветки нет общего запрета для гештальтов. Для черты «Сверххищник» не выставлять флаги побеждённых противников и не воспроизводить их награды.

## Событийные черты

Эти черты событие может дать действующему лидеру или узлу. Показывать строку, когда выполнены условия соответствующего получателя и доступно дополнение.

| Черта и ID | Получатель и дополнительные условия | Ванильная выдача |
|---|---|---|
| Чуждое сознание · `leader_trait_foreign_consciousness` | Учёный негештальтной державы. Нужны Astral Planes и `tech_rift_sphere`. Либо учёный проходит `has_psionic_leader_trait`, либо владелец проходит `is_egalitarian = no`. | [astral_rifts_2_events.txt:2098](<E:/SteamLibrary/steamapps/common/Stellaris/events/astral_rifts_2_events.txt:2098>), [astral_rifts_2_events.txt:2150](<E:/SteamLibrary/steamapps/common/Stellaris/events/astral_rifts_2_events.txt:2150>) |
| Учения пережившего коррозию · `leader_trait_admiral_warform_node` | Военный узел гештальта, командир на `councilor_gestalt_legion`. Нужен Distant Stars. Недоступно при `civic_fanatic_purifiers` или `civic_hive_devouring_swarm`. | [distant_stars_events_1.txt:5057](<E:/SteamLibrary/steamapps/common/Stellaris/events/distant_stars_events_1.txt:5057>), [distant_stars_events_1.txt:5095](<E:/SteamLibrary/steamapps/common/Stellaris/events/distant_stars_events_1.txt:5095>), [distant_stars_events_1.txt:5170](<E:/SteamLibrary/steamapps/common/Stellaris/events/distant_stars_events_1.txt:5170>) |
| Учения Смотрителя · `leader_trait_govenor_caretaker_node` | Узел роста гештальта, чиновник на `councilor_gestalt_growth`. Нужен Distant Stars. Те же два запрета по гражданским моделям. Исключить дикое сознание и державу, в которой ИИ запрещён (`ai_outlawed`). Написание `govenor` сохранено из игры. | [distant_stars_events_1.txt:9098](<E:/SteamLibrary/steamapps/common/Stellaris/events/distant_stars_events_1.txt:9098>) |
| Нечестивые учения · `leader_trait_unholy_node` | Военный узел гештальта, командир на `councilor_gestalt_legion`. Нужен The Machine Age. Недоступно при `civic_fanatic_purifiers` или `civic_hive_devouring_swarm`. | [machine_age_crisis_events.txt:14422](<E:/SteamLibrary/steamapps/common/Stellaris/events/machine_age_crisis_events.txt:14422>) |

Для черты «Чуждое сознание» не очищать другие черты, не устанавливать уровень 5 и не требовать экспедицию в разлом. Для узлов добавлять только узловой вариант. Индивидуальные персонажи с родственными чертами перечислены отдельно ниже.

## Черты уникальных лидеров

Название раздела обозначает ванильный источник черты. Из 39 ID **31 можно выдать обычному лидеру**, а **8 остаются персональными** (семь семейств). Все 39 входят в один плоский список с общими правилами фильтрации и навигации.

Для выдачи проверять принадлежность лидера игроку, дополнение и получателя из таблицы. Если указан только основной класс, подходит и лидер без ветеранской специализации. Если указана специализация, она обязательна. Вид, портрет, имя и происхождение исходного носителя не входят в общие условия. Назначение в совет, командование, губернаторство и условия на объекте указывать в подсказке рядом с соответствующим эффектом. Выдача сохраняет собственные эффекты черты. Редактор не создаёт родной ковчег, не присваивает сюжетные флаги и не заполняет счётчики персонажа или державы.

У восьми персональных ID проверять штатный флаг или цель события, указывающую на конкретный экземпляр лидера игрока. Для восстановления после снятия допустима отметка семейства с префиксом `rb_le_` на том же подтверждённом носителе. Наличие ID у неизвестного персонажа само по себе не подтверждает его личность. Если достоверного признака нет, скрывать строку. В последней колонке указаны ориентир для поиска исходного персонажа и место ванильной выдачи.

| Черта и ID | Кому можно выдать | Требуемое DLC | Условие действия или причина персонального ограничения | Исходный персонаж и выдача |
|---|---|---|---|---|
| Атурионская эффективность · `leader_trait_aturion_organizer` | Командир | Galactic Paragons | Из совета меняет штраф от размера державы, привлекательность принципов и счастье. | `renowned_xenophobe2` · [paragon_events_4.txt:702](<E:/SteamLibrary/steamapps/common/Stellaris/events/paragon_events_4.txt:702>) |
| Тзиннская десятина · `leader_trait_tzrynn_tithe` | Командир | Galactic Paragons | Действует на армию. При победе во вторжении возможна принудительная пересылка населения. | `renowned_militarist2` · [paragon_events_4.txt:516](<E:/SteamLibrary/steamapps/common/Stellaris/events/paragon_events_4.txt:516>) |
| Сердце ада · `leader_trait_admiral_hells_heart` | Только исходный персонаж (Командир) | Distant Stars | Сценарий гонки ковчегов узнаёт участника по черте. [nomads_effects.txt:2484](<E:/SteamLibrary/steamapps/common/Stellaris/common/scripted_effects/nomads_effects.txt:2484>) | `NAME_Reth_Unddol` · [distant_stars_events_1.txt:6833](<E:/SteamLibrary/steamapps/common/Stellaris/events/distant_stars_events_1.txt:6833>) |
| Переживший коррозию · `leader_trait_admiral_warform` | Только исходный персонаж (Командир) | Distant Stars | При потере лидера гештальт может лишиться учений своего военного узла. [distant_stars_events_1.txt:5257](<E:/SteamLibrary/steamapps/common/Stellaris/events/distant_stars_events_1.txt:5257>) | `NAME_S8751` · [distant_stars_events_1.txt:4701](<E:/SteamLibrary/steamapps/common/Stellaris/events/distant_stars_events_1.txt:4701>) |
| Смотритель · `leader_trait_govenor_caretaker` | Только исходный персонаж (Чиновник) | Distant Stars | При потере лидера гештальт может лишиться учений своего узла. [distant_stars_events_1.txt:5257](<E:/SteamLibrary/steamapps/common/Stellaris/events/distant_stars_events_1.txt:5257>) | `NAME_Caretaker` · [distant_stars_events_1.txt:8997](<E:/SteamLibrary/steamapps/common/Stellaris/events/distant_stars_events_1.txt:8997>) |
| Нечестивый · `leader_trait_unholy` | Командир | The Machine Age | Даёт бессмертие. В совете усиливает урон против сил Цетаны. | `NAME_Apostate` · [machine_age_crisis_events.txt:14304](<E:/SteamLibrary/steamapps/common/Stellaris/events/machine_age_crisis_events.txt:14304>) |
| Повелитель пространства · `leader_trait_spacebender` | Командир | Astral Planes | Даёт астральные нити и улучшает прыжки кораблей под командованием лидера. | `formless_leader` · [astral_planes_events.txt:2454](<E:/SteamLibrary/steamapps/common/Stellaris/events/astral_planes_events.txt:2454>) |
| Знания блоргов · `leader_trait_blorg_insight` | Чиновник | Astral Planes | Бессмертие и эффекты в совете. Владение чертой также влияет на дипломатическое мнение. [00_opinion_modifiers.txt:4976](<E:/SteamLibrary/steamapps/common/Stellaris/common/opinion_modifiers/00_opinion_modifiers.txt:4976>) | `NAME_Mercedes` · [astral_planes_events.txt:5356](<E:/SteamLibrary/steamapps/common/Stellaris/events/astral_planes_events.txt:5356>) |
| Королева пиратов · `leader_trait_pirate_queen` | Адмирал | Grand Archive | Во флоте повышает урон и позволяет захватывать побеждённые корабли. | `captain_ness_leader` · [grand_archive_effects.txt:2752](<E:/SteamLibrary/steamapps/common/Stellaris/common/scripted_effects/grand_archive_effects.txt:2752>) |
| Охотник за трофеями · `leader_trait_trophy_hunter` | Адмирал | Grand Archive | Бонусы флота к точности, слежению и урону по космической фауне. | `NAME_PrimalHunter` · [origin_events_grand_archive.txt:1004](<E:/SteamLibrary/steamapps/common/Stellaris/events/origin_events_grand_archive.txt:1004>) |
| Одарённый зверолов · `leader_trait_gifted_trapper` | Учёный-исследователь | Grand Archive | Даёт бонусы к захвату космической фауны и гравитационной ловушке. | `NAME_PrimalRancher` · [origin_events_grand_archive.txt:1137](<E:/SteamLibrary/steamapps/common/Stellaris/events/origin_events_grand_archive.txt:1137>) |
| Закалённый выживальщик · `leader_trait_hardened_survivalist` | Учёный | Shadows of the Shroud | Ускоряет обследование необитаемых тел и работу с аномалиями на них. | `survivalist_scru` · [extreme_frontiers_scripted_effects.txt:108](<E:/SteamLibrary/steamapps/common/Stellaris/common/scripted_effects/extreme_frontiers_scripted_effects.txt:108>) |
| Судебное подчинение · `leader_trait_judicial_subjugation` | Чиновник | Shadows of the Shroud | В управляемой колонии и секторе влияет на стабильность и преступность, у негештальта также на счастье. | `leader_sidni` · [extreme_frontiers_scripted_effects.txt:185](<E:/SteamLibrary/steamapps/common/Stellaris/common/scripted_effects/extreme_frontiers_scripted_effects.txt:185>) |
| Процедуры судебной ликвидации · `leader_trait_judicial_execution` | Командир | Shadows of the Shroud | Дополнительные ресурсы при геноциде зависят от типа чистки и назначения губернатором колонии или столицы сектора. [on_action_events_1.txt:4868](<E:/SteamLibrary/steamapps/common/Stellaris/events/on_action_events_1.txt:4868>) | `leader_sidni` · [extreme_frontiers_scripted_effects.txt:223](<E:/SteamLibrary/steamapps/common/Stellaris/common/scripted_effects/extreme_frontiers_scripted_effects.txt:223>) |
| Последователь колыбели · `leader_trait_disciple_of_the_cradle` | Чиновник | Shadows of the Shroud | Продлевает жизнь, даёт эффекты губернатора и советника. | `ganthuata` · [shroud_events.txt:18895](<E:/SteamLibrary/steamapps/common/Stellaris/events/shroud_events.txt:18895>) |
| Жнец крови · `leader_trait_disciple_of_the_eater` | Командир | Shadows of the Shroud | Усиливает флот и армию. Дополнительные награды зависят от боя. | `koborokra` · [shroud_events.txt:18989](<E:/SteamLibrary/steamapps/common/Stellaris/events/shroud_events.txt:18989>) |
| Алчное сердце · `leader_trait_disciple_of_the_instrument` | Чиновник | Shadows of the Shroud | Даёт производственные бонусы и открывает решение при подходящем губернаторе. [14_shroud_decisions.txt:150](<E:/SteamLibrary/steamapps/common/Stellaris/common/decisions/14_shroud_decisions.txt:150>) | `morr` · [shroud_events.txt:19081](<E:/SteamLibrary/steamapps/common/Stellaris/events/shroud_events.txt:19081>) |
| Страдания нитей · `leader_trait_disciple_of_the_composer` | Только исходный персонаж (Учёный) | Shadows of the Shroud | Рост населения у губернатора связан с личным счётчиком и диалогом Кронена. [shroud_events.txt:19732](<E:/SteamLibrary/steamapps/common/Stellaris/events/shroud_events.txt:19732>) | `kronen` · [shroud_events.txt:19169](<E:/SteamLibrary/steamapps/common/Stellaris/events/shroud_events.txt:19169>) |
| Страдания нитей II · `leader_trait_disciple_of_the_composer_2` | Только исходный персонаж (Учёный) | Shadows of the Shroud | Только повышение с I ранга на том же персонаже. | `kronen` · [shroud_events.txt:19351](<E:/SteamLibrary/steamapps/common/Stellaris/events/shroud_events.txt:19351>), [shroud_events.txt:19363](<E:/SteamLibrary/steamapps/common/Stellaris/events/shroud_events.txt:19363>) |
| Шёпоты Покрова · `leader_trait_disciple_of_the_whisperers` | Учёный | Shadows of the Shroud | В совете усиливает редкие исследования. Награда за исследование зависит от его типа. | `zulyn` · [shroud_events.txt:19418](<E:/SteamLibrary/steamapps/common/Stellaris/events/shroud_events.txt:19418>) |
| Апостол Конца · `leader_trait_disciple_of_the_end` | Только исходный персонаж (Командир) | Shadows of the Shroud | При отказе от договора с Концом Цикла игра перебирает носителей, создаёт враждебную копию и убивает исходного лидера. [shroud_events.txt:9022](<E:/SteamLibrary/steamapps/common/Stellaris/events/shroud_events.txt:9022>) · [shroud_events.txt:19909](<E:/SteamLibrary/steamapps/common/Stellaris/events/shroud_events.txt:19909>) | `ouwron` · [shroud_events.txt:19519](<E:/SteamLibrary/steamapps/common/Stellaris/events/shroud_events.txt:19519>) |
| Клятва выжившего · `leader_trait_nomadic_revenant` | Адмирал | Nomads | Бонус флота масштабируется со счётчиком клятвы державы. Без накопленной клятвы бонус может быть нулевым. Накопление связано с исходным персонажем. [nomads_events_1.txt:8316](<E:/SteamLibrary/steamapps/common/Stellaris/events/nomads_events_1.txt:8316>) | `nomadic_revenant` · [nomads_events_1.txt:8257](<E:/SteamLibrary/steamapps/common/Stellaris/events/nomads_events_1.txt:8257>) |
| Невесомое наставление · `leader_trait_nomadic_sage` | Промышленник | Nomads | Эффекты советника и освобождение от лимита лидеров. У самого ванильного наставника также допустима его штатная специализация «Советник». [nomads_events_1.txt:8462](<E:/SteamLibrary/steamapps/common/Stellaris/events/nomads_events_1.txt:8462>) | `nomadic_sage` · [nomads_events_1.txt:8482](<E:/SteamLibrary/steamapps/common/Stellaris/events/nomads_events_1.txt:8482>) |
| Жизнь в движении · `leader_trait_nomadic_naturalist` | Статистик | Nomads | Обследование и работа в совете применимы обычному лидеру. Глубокое сканирование требует персонального флага натуралиста. [03_arkships.txt:216](<E:/SteamLibrary/steamapps/common/Stellaris/common/scripted_actions/03_arkships.txt:216>) | `nomadic_naturalist` · [nomads_events_1.txt:8591](<E:/SteamLibrary/steamapps/common/Stellaris/events/nomads_events_1.txt:8591>) |
| Хранитель учения · `leader_trait_nomadic_caregiver` | Только исходный персонаж (Промышленник) | Nomads | Завершение контракта ищет любого носителя и может вызвать события исходного персонажа. [nomads_events_1.txt:11358](<E:/SteamLibrary/steamapps/common/Stellaris/events/nomads_events_1.txt:11358>) | `nomadic_caregiver` · [nomads_events_1.txt:8884](<E:/SteamLibrary/steamapps/common/Stellaris/events/nomads_events_1.txt:8884>) |
| Счастливый воин · `leader_trait_nomadic_champion` | Генерал | Nomads | Бонусы флоту и армии переносимы. Скрипт трофеев проверяет персональный флаг чемпиона. [nomads_events_1.txt:9236](<E:/SteamLibrary/steamapps/common/Stellaris/events/nomads_events_1.txt:9236>) | `nomadic_champion` · [nomads_events_1.txt:9135](<E:/SteamLibrary/steamapps/common/Stellaris/events/nomads_events_1.txt:9135>) |
| Потеря памяти · `leader_trait_amnesiac` | Делегат | Nomads | Для обычного делегата это черта без числового бонуса. Восстановление памяти относится к сюжету принцессы. [nomads_events_1.txt:9876](<E:/SteamLibrary/steamapps/common/Stellaris/events/nomads_events_1.txt:9876>) | `nomadic_princess` · [nomads_events_1.txt:9390](<E:/SteamLibrary/steamapps/common/Stellaris/events/nomads_events_1.txt:9390>) |
| Врождённая грация · `leader_trait_nomadic_princess_1` | Делегат | Nomads | В совете повышает привлекательность пацифизма и предел доверия. | `nomadic_princess` · [nomads_events_1.txt:9880](<E:/SteamLibrary/steamapps/common/Stellaris/events/nomads_events_1.txt:9880>) |
| Законная распорядительница · `leader_trait_nomadic_princess_2` | Делегат | Nomads | Производительность и скорость строительства повышаются только при управлении ковчегом с флагом `nomadic_princess_ship`. [18_nomads_leader_traits.txt:453](<E:/SteamLibrary/steamapps/common/Stellaris/common/traits/18_nomads_leader_traits.txt:453>) | `nomadic_princess` · [nomads_events_1.txt:9884](<E:/SteamLibrary/steamapps/common/Stellaris/events/nomads_events_1.txt:9884>) |
| Духовный дар · `leader_trait_spiritual_prodigy` | Чиновник | Willpower | Продлевает жизнь и даёт эффекты губернатора и советника. | `miracle_child` · [forceofwill_events.txt:1407](<E:/SteamLibrary/steamapps/common/Stellaris/events/forceofwill_events.txt:1407>) |
| Протокол похищения · `leader_trait_abduction_protocol` | Командир | Willpower | Эффекты флота при орбитальной бомбардировке, включая доступ к похищению населения. | `renowned_absolute_xenophobe` · [forceofwill_events.txt:11729](<E:/SteamLibrary/steamapps/common/Stellaris/events/forceofwill_events.txt:11729>) |
| Стремление к гармонии · `leader_trait_harmonist` | Чиновник | Willpower | Эффект губернатора зависит от числа дополнительных видов на планете или в секторе, максимум пять. | `renowned_absolute_xenophile` · [forceofwill_events.txt:11845](<E:/SteamLibrary/steamapps/common/Stellaris/events/forceofwill_events.txt:11845>) |
| Унитарное администрирование · `leader_trait_unitary_admin` | Чиновник | Willpower | Влияет на бюрократов и преступность на управляемой территории. | `renowned_absolute_authoritarian` · [forceofwill_events.txt:11929](<E:/SteamLibrary/steamapps/common/Stellaris/events/forceofwill_events.txt:11929>) |
| Харкалоидный орган · `leader_trait_harkaloid_organ` | Командир | Willpower | Даёт минимальную продолжительность жизни. Дополнительные годы накапливаются у самого носителя в бою. | `renowned_absolute_militarist` · [forceofwill_events.txt:11349](<E:/SteamLibrary/steamapps/common/Stellaris/events/forceofwill_events.txt:11349>) |
| Заступник граждан · `leader_trait_citizen_advocate` | Чиновник | Willpower | Усиливает идеологическое влияние управляемой планеты и сектора. | `renowned_absolute_egalitarian` · [forceofwill_events.txt:12014](<E:/SteamLibrary/steamapps/common/Stellaris/events/forceofwill_events.txt:12014>) |
| Последнее слово · `leader_trait_the_last_word` | Учёный | Willpower | Даёт исследования от материалистов и доступ к решению при назначении губернатором. | `renowned_absolute_materialist` · [forceofwill_events.txt:11644](<E:/SteamLibrary/steamapps/common/Stellaris/events/forceofwill_events.txt:11644>) |
| Безмятежный управитель · `leader_trait_tranquil_steward` | Чиновник | Willpower | Часть бонусов губернатора зависит от того, что держава находится в мире. | `renowned_absolute_pacifist` · [forceofwill_events.txt:11459](<E:/SteamLibrary/steamapps/common/Stellaris/events/forceofwill_events.txt:11459>) |
| Пробуждающий · `leader_trait_awakener` | Учёный | Willpower | Дополнительные должности зависят от навыка. При назначении губернатором доступно планетарное решение. | `renowned_absolute_spiritualist` · [forceofwill_events.txt:11559](<E:/SteamLibrary/steamapps/common/Stellaris/events/forceofwill_events.txt:11559>) |
| Великий хан · `leader_trait_great_khan` | Только исходный персонаж (Командир) | Apocalypse | Гонка ковчегов определяет Великого хана по ID черты. [nomads_effects.txt:2507](<E:/SteamLibrary/steamapps/common/Stellaris/common/scripted_effects/nomads_effects.txt:2507>) | `great_khan` · [marauder_events.txt:7330](<E:/SteamLibrary/steamapps/common/Stellaris/events/marauder_events.txt:7330>) |

- Кронен может повысить «Страдания нитей» с I до II. При повышении заменить I, а при наличии II скрывать I.
- Обе финальные черты принцессы имеют собственные кнопки и могут сосуществовать у любого делегата. Пока есть «Потеря памяти», скрывать обе. При наличии любой из двух скрывать «Потерю памяти».
- Для «Невесомого наставления» у обычного чиновника требуется специализация «Промышленник» из определения черты. Исключение для «Советника» требует подтверждения личности исходного наставника.

Для двух персональных черт — `leader_trait_admiral_hells_heart` и `leader_trait_govenor_caretaker` — ванильные события найма сохраняют только временную ссылку. Редактор скрывает их выдачу. Для `leader_trait_admiral_warform` используется сохранённая цель `warform_leader`, для остальных пяти персональных ID проверяются постоянные флаги Кронена, Оуврона, опекуна кочевников или Великого хана. Снятие по-прежнему доступно по факту наличия черты.

## Приёмочные проверки

В меню добавления и снятия «Харкалоидного органа» вычислять накопленные годы по ванильной формуле только при наличии у выбранного лидера счётчика `harkaloid_lifespan_bonus`. У лидера без счётчика показывать ванильное пояснение о накоплении дней, а у носителя со счётчиком также показывать фактическую прибавку в годах. В условных строках подсказки брать подготовленные значения у владельца текущего лидера через `This.Owner`. Бонус к идеологическому охвату колонии рассчитывать по текущим войнам владельца. Просмотр подсказки не создаёт счётчик у лидера.

**Синтетически при реализации**

1. Сравнить ID с ванильными определениями по типу. Ожидаются 40 + 2 + 4 + 39 без повторов и 84 семейства. Проверить все 12 счётчиков специализаций и порядок 16 советнических строк.
2. Для трёх веток добавления перебрать восемь сочетаний видимости, проверить пустую ветку и смену выбранного лидера. При 0, 1, 10 и 11 строках проверить границы страниц, переходы по кругу и возврат после выдачи последнего кандидата.
3. Проверить все 39 строк по таблице. Для 31 переносимой черты проверить обычного подходящего лидера и неподходящий класс или специализацию. Для восьми персональных ID проверить носителя и постороннего того же класса и вида. Отдельно отключить требуемое DLC. Сохранить проверки технологий, традиций, принципов, альтернатив «Сверххищника», варианта без Galactic Paragons и оппозитов дипломата в остальных ветках.
4. Проверить восстановление после снятия, оба ранга Кронена, три состояния делегата (амнезия, одна или обе финальные черты), оба класса Сидни и персональное исключение наставника. Сверить локализацию, значки и условия в подсказках.

**В игре после реализации**

Для «Харкалоидного органа» сравнить подсказку добавления у командира без счётчика и подсказку снятия у носителя с накопленными днями. Проверить идеологический охват в мирное время, при одной и двух войнах (0%, +50%, +100%), а также журнал на ошибки чтения переменной и подстановки текста.

Открыть обычного адмирала, учёного, советника и гештальт-узел. Сопоставить названия, ранги, эффекты и навигацию с карточкой лидера. Выдать строку, проверить карточку и обновление каталога. Повторить для персонального носителя и обычного лидера того же класса. Проверить сохранение, загрузку и журнал после полного перезапуска. Игровую проверку выполняет пользователь.

У обычного адмирала проверить «Охотника за трофеями». У делегата сравнить действие «Законной распорядительницы» на обычной колонии и на помеченном ковчеге. После выдачи проверить отсутствие новых сюжетных флагов и изменений счётчиков от самого редактора. У обычного командира с подходящим DLC убедиться, что «Апостол Конца» скрыт.
