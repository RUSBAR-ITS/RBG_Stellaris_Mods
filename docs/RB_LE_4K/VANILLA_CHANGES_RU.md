# Leader Editor 4K — ванильные файлы и функции

## Оглавление

- [Интерфейс](#интерфейс)
- [Игровые функции](#игровые-функции)

## Интерфейс

Версия 1.1.1 для Stellaris `v4.6.*` использует окна зависимостей. В поставке нет переопределений ванильных GUI, шрифтов или общих текстур. [Дескриптор](../../RB_LE_4K/mod/descriptor.mod)

В `interface/planet_view.gui` выводится [решение](../../RB_LE_4K/mod/common/decisions/rb_le_personnel.txt). В `interface/eventwindow.gui` используются [заставки](../../RB_LE_4K/mod/interface/rb_le_artwork.gfx) со штатной маской `gfx/interface/situation_log/event_mask.dds`. Через `picture_event_data.room` события 29 и 60 получают кабинет, 50 — операционную, 25 и 26 — салон. Выбор лидера и живой предпросмотр сохранены.

В `interface/diplomacy_event_view.gui` мод Proper 4K UI увеличивает `GFX_portrait_gamesetup_mask` в 1,8 раза. [Фоны комнат](TZ_PORTRAIT_ROOMS_RU.md) 952 × 340 соответствуют штатной маске `gfx/interface/diplomacy/diplomacy_portrait_mask.dds`.

## Игровые функции

С версии 1.1.1 общие с обычной сборкой эффекты и условия используют `optimize_memory` из `common/scripted_effects/99_advanced_documentation.txt`. [ТЗ](../RB_LE/TZ_MEMORY_RU.md) описывает правила выбора повторяемых определений. Ванильные файлы и зависимости интерфейса остаются без изменений.

В строках `event_window_option_entry` используются [текстовые спрайты](../../RB_LE_4K/mod/interface/rb_le_trait_texticons.gfx). Компоновщик использует игровые слои, кадры и оттенки. Сохранены условия выбора значков, выдачи и снятия черт, ранги, профессии и настройки портретов. Ванильные значки черт остаются без изменений.

Состав игровых функций совпадает с [перечнем исходного мода](../RB_LE/VANILLA_CHANGES_RU.md). Размеры графики и исходники для этой версии приведены в [ТЗ](TZ_RU.md).
