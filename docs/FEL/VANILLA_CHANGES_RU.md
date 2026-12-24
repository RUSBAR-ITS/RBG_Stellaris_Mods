# FEL — затрагиваемые ванильные определения

## Оглавление

- [Статус](#статус)
- [Переопределение](#переопределение)
- [Зависимости без изменений](#зависимости-без-изменений)

## Статус

FEL 0.0.2 для Stellaris 4.6.2, `supported_version="v4.6.*"`. Пути отсчитываются от каталога игры. Ванильные файлы на диске не изменяются. [Новое оформление](TZ_ARTWORK_RU.md) не затрагивает дополнительных ванильных определений. [English version](VANILLA_CHANGES_EN.md) · [ТЗ](TZ_RU.md)

## Переопределение

Мод замещает [один файл технологий](../../FEL/mod/common/technology/00_fallen_empire_tech.txt) по пути `common/technology/00_fallen_empire_tech.txt`. Добавлена константа `@fel_building_draw` для правил доступа в `weight_modifier` у [16 пар технологий](TZ_RU.md#перечень-технологий). Объекты `tech_dark_matter_deflector`, `tech_dark_matter_power_core` и `tech_dark_matter_propulsion` в этом же файле сохранены без изменений. При обновлении игры сверять файл целиком. Моды с таким же путём могут конфликтовать.

## Зависимости без изменений

| Файл | Что используется или проверяется |
|---|---|
| `common/ascension_perks/00_ascension_perks.txt` | Условия и ключи `ap_enigmatic_engineering` и `ap_cosmogenesis`. Новый бонус добавляется отдельным файлом. |
| `common/game_concepts/00_game_concepts.txt` | Ссылка на `concept_fallen_empires` в подсказках. |
| `interface/ascension_perks.gfx` | Схема имени спрайта и формат значка. Спрайт FEL зарегистрирован отдельно. |
| `common/buildings/13_fallen_empire_buildings.txt` | Штатные проверки строительства и улучшений. |
| `common/inline_scripts/technologies/rare_technologies_weight_modifiers.txt` | Существующие модификаторы редких исследований в тех определениях, которые их используют. |
| `common/scripted_triggers/02_scripted_triggers_machine_age.txt` | Проверка `just_researched_fe_tech` при завершении исследования. |
| `common/on_actions/00_on_actions.txt` и `events/machine_age_crisis_events.txt` | Вызовы и условия событий `crisis.7275` и `crisis.7280`. |
| `common/opinion_modifiers/00_opinion_modifiers.txt` | Штатные последствия `opinion_fallen_wannabe` и `opinion_fallen_wannabe_materialist`. |

При срабатывании `crisis.7275` за каждое такое исследование угасшие и пробудившиеся империи с типом личности `fallen_empire_materialist` получают штраф к отношению −20, остальные угасшие и пробудившиеся империи получают −10. Штрафы накапливаются. FEL сохраняет условия события и исключения оригинала.
