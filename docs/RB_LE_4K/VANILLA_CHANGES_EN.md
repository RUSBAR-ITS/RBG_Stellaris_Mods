# Leader Editor 4K vanilla files and functions

## Contents

- [Interface](#interface)
- [Gameplay functions](#gameplay-functions)

## Interface

Version 1.1.1 for Stellaris `v4.6.*` uses windows supplied by its dependencies. The package overrides no vanilla GUI, font or shared texture files. [Descriptor](../../RB_LE_4K/mod/descriptor.mod)

The [decision](../../RB_LE_4K/mod/common/decisions/rb_le_personnel.txt) appears in `interface/planet_view.gui`. The [event pictures](../../RB_LE_4K/mod/interface/rb_le_artwork.gfx) in `interface/eventwindow.gui` use the standard `gfx/interface/situation_log/event_mask.dds` mask. Through `picture_event_data.room`, events 29 and 60 use the interview room, 50 the operating room, and 25 and 26 the salon. Leader selection and live preview are unchanged.

In `interface/diplomacy_event_view.gui`, Proper 4K UI scales `GFX_portrait_gamesetup_mask` by 1.8. The 952 × 340 [room backgrounds](TZ_PORTRAIT_ROOMS_EN.md) match the standard `gfx/interface/diplomacy/diplomacy_portrait_mask.dds` mask.

## Gameplay functions

As of 1.1.1 the effects and triggers shared with the regular edition use `optimize_memory` from `common/scripted_effects/99_advanced_documentation.txt`. The [specification](../RB_LE/TZ_MEMORY_EN.md) describes the selection of repeated definitions. Vanilla files and interface dependencies remain unchanged.

The `event_window_option_entry` rows use [text sprites](../../RB_LE_4K/mod/interface/rb_le_trait_texticons.gfx). The compositor uses game layers, frames and tints. Icon selection conditions, trait grants and removals, ranks, occupations and portrait settings remain unchanged. Vanilla trait icons are untouched.

Gameplay scope matches the [regular edition inventory](../RB_LE/VANILLA_CHANGES_EN.md). The [specification](TZ_EN.md) lists the artwork sources and dimensions for this edition.
