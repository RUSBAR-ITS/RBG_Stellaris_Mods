# UIOD_FIXES — затронутые ванильные файлы и функции

## Оглавление

- [Версия 0.0.1](#версия-001)

## Версия 0.0.1

Переопределяется `desire_aura_max_intensity_effect` из ванильного `common/scripted_effects/psionic_auras_scripted_effects.txt` через одноимённый файл Ascension Slots `common/scripted_effects/uiod_psionic_auras_scripted_effects.txt`. Для планет и кораблей-колоний эффект читает `event_target:global_event_country.uiod_ascension_limit` из событий Ascension Slots. Уровень текущего объекта рассчитывает `uiod_fixes_next_ascension_tier` в `common/script_values/uiod_fixes_ascension_values.txt`. Ванильное значение `add_planet_ascension_tier` из `common/script_values/01_script_values_paragon.txt` продолжает обслуживать остальные вызовы.
