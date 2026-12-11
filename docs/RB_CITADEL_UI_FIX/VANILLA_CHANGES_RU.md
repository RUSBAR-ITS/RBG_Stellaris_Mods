# RB Citadel UI Fix — затронутые ванильные файлы

## Оглавление

- [Окно выбора проекта](#окно-выбора-проекта)

## Окно выбора проекта

Версия 0.0.1 для Stellaris 4.6.2 переопределяет `interface/megastructure_selection.gui`. За основу взят одноимённый файл UI Overhaul Dynamic (Workshop ID `1623423360`). У корневого контейнера `design_selection_window` восстановлены ванильные поля `orientation = center` и `origo = center`. Окно использует ключ заголовка `MEGASTRUCTURE_SELECTION_PICK_DESIGN`. [Файл мода](../../RB_CITADEL_UI_FIX/interface/megastructure_selection.gui)

Версия 0.0.2 добавляет в тот же контейнер условие `if_scaled_resolution` для эффективного разрешения 1920×1200. При выполнении условия позиция задана как `x = 0 y = -900`.
