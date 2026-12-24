# Сборка графики для Proper 4K UI

## Оглавление

- [Источники](#источники)
- [Запуск](#запуск)
- [Контроль результата](#контроль-результата)

## Источники

[build.py](build.py) готовит отдельные сборки [PDE 2.2.1](../../docs/PDE_4K/TZ_RU.md), [PCE 2.0.2](../../docs/PCE/TZ_CONSTRUCTION_TEAMS_RU.md) и [RB_LE 1.1.0](../../docs/RB_LE_4K/TZ_RU.md). Список файлов берётся из поставки обычного мода. Оригиналы PNG находятся в `docs/<проект>/artwork/`, обложка с надписью 4K — в `docs/<проект>_4K/artwork/workshop_cover.png`. При смене версии сверяйте решения в ТЗ с таблицей `ORIGINALS` и обновляйте перечень исходников.

Для PCE 2.0.2 используйте оригиналы [«Сбор стройотрядов»](../../docs/PCE/artwork/interface/pce_team_assembly.png) и [«Стройотряды»](../../docs/PCE/artwork/deposits/pce_construction_teams.png). Сборщик читает панораму по записи `pce_team_assembly` в `ORIGINALS`, а иконку — по имени DDS в каталоге `deposits/`. Остальные варианты перечислены в [исходном ТЗ на PCE 4K](../../docs/PCE_4K/TZ_RU.md).

Используйте Python 3.12+ и Pillow с поддержкой DDS. Проверено на Python 3.13.18 и Pillow 13.0.0. Для генерации значков RB_LE требуется [окружение сборщика Leader Editor](../RB_LE_Build_Support/README_RU.md#значки-черт-для-4k).

## Запуск

Из корня репозитория выполните нужные команды. Для каждого прогона укажите новый каталог. Первая команда нужна только для RB_LE. Дождитесь статуса `verified candidate` и передайте его подкаталог `candidate` в `--traits`.

```powershell
python -B Instruments/RB_LE_Build_Support/build.py --trait-icon-size 43 --work TMP/RB_LE_4K/traits
python -B Instruments/Proper_4K_Artwork/build.py PDE --work TMP/PDE_4K/candidate
python -B Instruments/Proper_4K_Artwork/build.py PCE --work TMP/PCE_4K/candidate
python -B Instruments/Proper_4K_Artwork/build.py RB_LE --traits TMP/RB_LE_4K/traits/candidate --work TMP/RB_LE_4K/candidate
```

Сборщик берёт от кандидата RB_LE только значки 43 × 43. В Leader Editor 4K 1.1.0 [три фона портретов](../../docs/RB_LE_4K/TZ_PORTRAIT_ROOMS_RU.md) копируются из `RB_LE/mod/gfx/portraits/city_sets/` побайтно. Proper 4K UI масштабирует комнату вместе с лидером. Игровые определения, локализация и привязки спрайтов копируются из обычной версии.

## Контроль результата

Для RB_LE сравните фоны с обычной версией по SHA-256 и проверьте у каждого DDS размер 952 × 340 и десять уровней BC3 до 1 × 1.

Сверьте состав и содержимое с проверками соответствующего ТЗ. В PDE ожидается 28 DDS, в PCE — 52, в RB_LE — 1638. Для проверки повторяемости сравните относительные пути и SHA-256 всех файлов двух независимых запусков.

Готовая папка имеет структуру поставки `PDE_4K/`, `PCE_4K/` или `RB_LE_4K/mod/`. Скрипт создаёт только пробную сборку в `TMP/`. Перенос в поставку и подключение выполняются отдельно.
