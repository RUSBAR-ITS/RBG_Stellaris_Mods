# Compact Outliner 4K

## Contents

- [Setup](#setup)
- [Usage](#usage)
- [In-game checks](#in-game-checks)
- [Resources](#resources)

## Setup

Version 0.0.7 for Stellaris `v4.6.*`. Set the in-game UI scale to **100% (1.0)**. Target resolutions are 3840 × 2160 and 3840 × 2400. Use this launcher order.

1. [UI Overhaul Dynamic](https://steamcommunity.com/sharedfiles/filedetails/?id=1870423360)
2. [UI Overhaul Dynamic - Improved Text](https://steamcommunity.com/sharedfiles/filedetails/?id=2830996776)
3. [Proper 4K UI (x1.8) for UIOD](https://steamcommunity.com/sharedfiles/filedetails/?id=3846408463)
4. **Compact Outliner 4K**

Disable UI Overhaul Dynamic - Tiny Outliner, Tiny Outliner v2 and other Outliner replacements. [Compact Options 4K](../RBG_TO_4K/README_EN.md) is optional and independent.

`RBG_TOL_4K.mod` → `RBG_TOL_4K/mod/`.

## Usage

At both target resolutions, the Outliner is 895 UI units wide and its list is 870 units wide. The panel stays anchored to the right. Ordinary rows and sector headers are 44 units high, group headers 55. Status slots measure 40 × 40. Fonts are unchanged.

In version 0.0.6, ships and stations have coloured fills and bright edges. The [icon artwork](artwork/icons.py) lives outside the mod package.

Power fields span 132 units and fleet size and limit fields span 170. Construction icons appear to the left of their progress bars. One operation can display several bars. The game determines the number of concurrent jobs. Corner badges measure 28 × 28 and level digits are 16 pixels tall.

The Outliner fits runtime planet class and megastructure icons inside 40 × 40. The game can substitute flags, faction symbols, situation artwork and small planet overlays. Their actual size depends on the supplied sprite. Inline icons appear with their numeric value.

Open the Outliner and expand a group. Rows show names, key figures and status icons. Secondary labels such as a system name may be hidden. Use tooltips and navigate to the object for details. At a scaled UI width of 6192 or more, the wide panel is 994 units across.

## In-game checks

Check that the entire globe is visible for Vanguard. In the Structures tab, compare the Grand Archive and ruined megastructures. Look for a gap between icons in adjacent rows. Repeat for an arkship colony if available.

Compare Vanguard, Deneb Station and fleets with version 0.0.6. Check the house, 160.3K power, parenthesised count, three parallel jobs and one finishing. Switch designation and planet display mode. Compare levels 1, 9, 10 and the highest available one with and without a federation emblem. Check row navigation and dynamic icon changes.

After a full game restart, compare the shipyard icon before and after upgrading the base. Check an orbital ring, a citadel, a waystation, a network and a megastructure when available. Check that army type icons leave counters visible. Hover over the two sector buttons and click each along its inner edge. Verify that the tooltip and action match the selected button.

Check planet, fleet and shipyard names and civilian ship types. Both Russian labels “Научный корабль” and “Строительный корабль” should fit in full. Check tooltips on the first and last icons with all five planet slots, three fleet slots and two starbase slots filled.

Check tabs, group settings and order, collapsing, scrolling to the last entry, highlighting, navigation and construction queues. Also check stockpiles, situations, arkships and observer mode when available. Compare `logs/error.log` with a run on 0.0.6.

Report issues with a screenshot, resolution, language, scale and load order.

## Resources

[Fields, queues and icons in 0.0.5](TZ_POWER_QUEUES_EN.md) · [Building artwork](../../Instruments/RBG_TOL_4K/README_EN.md)

[Panel width and icons in 0.0.4](TZ_WIDTH_SHIPYARD_EN.md) · [Outliner dimensions in version 0.0.3](TZ_OUTLINER_SIZE_EN.md)

[Descriptor](../../RBG_TOL_4K/mod/descriptor.mod) · [GUI](../../RBG_TOL_4K/mod/interface/zz_rbg_tol_4k_outliner.gui) · [GFX](../../RBG_TOL_4K/mod/interface/rbg_tol_4k_outliner.gfx) · [Specification](TZ_EN.md) · [Vanilla files and functions](VANILLA_CHANGES_EN.md) · [Changelog](CHANGELOG_EN.md) · [Steam Workshop](WORKSHOP_DESCRIPTION_EN.txt) · [Русский](README_RU.md)
