# UIOD - Traditions & Ascension Slots 4K affected files and functions

## Contents

- [Game window](#game-window)
- [Add-on files](#add-on-files)
- [Patch boundaries](#patch-boundaries)

## Game window

Version 0.0.1 for Stellaris `v4.6.*`. The vanilla `traditions_view` window is defined in `interface/topbar_traditions_view.gui`. The patch changes its dimensions and layout by overriding that name in the add-on file. The game and its dependencies continue to provide the vanilla file path.

| Element | Change |
|---|---|
| `traditions_view` | Size 2808 × 1836. The title, close button and tabs stay outside the scrolling area |
| `traditions_window` | One vertical scrollbar for both columns. The tradition progress bar is centred over the left column |
| `tradition_category_container`, `tradition_category_gridbox` | Background and grid for 4 × 20 positions at a pitch of 562 × 479 |
| `ascension_perks_fake_background`, `ascension_perks`, nested `tradition_box` | A 4 × 25 perk area with a height of 2250. Uses positions `ap_0` … `ap_99` from Proper 4K UI |

## Add-on files

- The [patch layout](../../RBG_TAS_4K/mod/interface/Ω_uiod_topbar_traditions_view.gui) replaces `interface/Ω_uiod_topbar_traditions_view.gui` from More Tradition Categories (80). The patch file defines one window. Proper 4K UI supplies the tree and slot templates, coordinates and category selection dialog.
- The [technology icon](../../RBG_TAS_4K/mod/gfx/interface/icons/technologies/ui_tech_ascension_theory_repeatable.dds) overrides the matching Ascension Slots asset. The 52 × 52 source texture was resampled to 94 × 94, preserving the BGRA8 format and fully opaque alpha channel.

## Patch boundaries

The nested `crisis_window` keeps its Proper 4K UI layout. The separate `interface/ascension_perks_view.gui` selection window remains unchanged. The patch includes no `common/`, `events/` or `localisation/` files. The original mods and game manage limits, research, auras, text and AI rules.

[Guide](README_EN.md) · [Русский](VANILLA_CHANGES_RU.md)
