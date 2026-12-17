# UIOD - Traditions & Ascension Slots 4K

## Contents

- [Setup](#setup)
- [Traditions window](#traditions-window)
- [In-game checks](#in-game-checks)
- [Resources](#resources)

## Setup

Version **0.0.1** for Stellaris `v4.6.*`. Use **100% (1.0)** in-game UI scale at 3840 × 2160 or 3840 × 2400.

Keep both original add-ons enabled. Select the 80-category edition. Place the patch below all five dependencies in the playset.

1. [UI Overhaul Dynamic](https://steamcommunity.com/sharedfiles/filedetails/?id=1623423360)
2. [UI Overhaul Dynamic - Ascension Slots](https://steamcommunity.com/sharedfiles/filedetails/?id=1890399946)
3. [UI Overhaul Dynamic - More Tradition Categories (80)](https://steamcommunity.com/sharedfiles/filedetails/?id=2956750503)
4. [UI Overhaul Dynamic - Improved Text](https://steamcommunity.com/sharedfiles/filedetails/?id=2830996776)
5. [Proper 4K UI (x1.8) for UIOD](https://steamcommunity.com/sharedfiles/filedetails/?id=3846408463)
6. **UIOD - Traditions & Ascension Slots 4K**

[UIOD_FIXES](../UIOD_FIXES/README_EN.md) and [UIOD_RUS](../../UIOD_RUS/Docs/README_EN.md) can stay after their dependencies. Both Compact mods are optional.

## Traditions window

Scroll with the mouse wheel or drag the thumb on the right. The left grid holds 80 categories in 20 rows. The right column holds 100 ascension perk slots in 25 rows. Both columns scroll together. Expect empty space below the last perk while more category rows remain on the left.

Your traditions, research and Ascension Slots settings determine the available choices. The patch changes only the interface and the repeatable technology icon. Use Z and C to switch between available tabs and Esc to close the window.

## In-game checks

1. Compare the same save with and without the patch. Check labels, cost, time, the first and last category positions (1 and 80) and perk slots (1 and 100). Check hover and selection near the scrollbar.
2. Open category selection and choose an available perk. Scroll back, close the window and reopen it. Check crisis objectives and effects when available.
3. In a new game with 80 categories, check the Ascension Slots setup dialog. The highest option should show 20 additional slots. When the repeatable technology appears, check the icon inside the research frame.
4. Compare fresh `logs/error.log` files with and without the patch. The baseline log already reported a duplicate `max_tradition_trees` declaration. If slot availability or dialog choices change, share a screenshot, the load order and the log.

## Resources

[Descriptor](../../RBG_TAS_4K/mod/descriptor.mod) · [GUI](../../RBG_TAS_4K/mod/interface/Ω_uiod_topbar_traditions_view.gui) · [Specification](TZ_EN.md) · [Vanilla files and functions](VANILLA_CHANGES_EN.md) · [Changelog](CHANGELOG_EN.md) · [Steam Workshop](WORKSHOP_DESCRIPTION_EN.txt) · [Русский](README_RU.md)

Thanks to Orrie for UI Overhaul Dynamic, Ascension Slots and More Tradition Categories (80), and to vexo for Proper 4K UI.
