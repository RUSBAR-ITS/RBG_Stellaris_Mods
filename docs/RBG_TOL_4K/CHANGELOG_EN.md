# Compact Outliner 4K changelog

## Contents

- [0.0.7](#007)
- [0.0.6](#006)
- [0.0.5](#005)
- [Proposed numeric field, queue and icon changes](#proposed-numeric-field-queue-and-icon-changes)
- [0.0.4](#004)
- [Proposed panel expansion](#proposed-panel-expansion)
- [0.0.3](#003)
- [0.0.2](#002)
- [Proposed GUI fix](#proposed-gui-fix)
- [0.0.1](#001)

## 0.0.7

20 December 2026

- Fixed clipping of planet class and megastructure icons in the Outliner. Ordinary and arkship colonies now account for 68 × 68 frames in Proper 4K UI. Megastructures use 59 × 67 frames. Both fit inside 40 × 40 while retaining their proportions and runtime selection.
- Changed three GUI bindings. Row heights, badges, local textures and queues remain unchanged. Updated both descriptors, the guide, the binding list and the Workshop description.

## 0.0.6

20 December 2026

- Updated the [icon artwork](artwork/icons.py) and rebuilt 57 DDS strips containing 311 frames. Ships and stations use shaded fills and bright edges. Status icons have shadows and highlights. Revised planets, designations, construction, armies, badges and buttons.
- Kept frame dimensions and order, queue layout and runtime sprite selection. The GUI and GFX files are identical to version 0.0.5.
- Updated the version in both descriptors, the guide and the Steam description.

## 0.0.5

20 December 2026

- Widened the right panel and its observer counterpart to 895 units, or 994 at a scaled width of 6192 and above, following the [approved specification](TZ_POWER_QUEUES_EN.md). Lists span 870 and 969 units. Retained row heights and fonts.
- Increased power fields to 132 and fleet size and limit fields to 170. Separated names, secondary labels, statuses, army counters and observer statistics.
- Moved construction icons to the left of progress bars. Allocated 239 units on planets and 235 on starbases. Added seven local bar variants and kept the groups of 6, 20 and 14 indicators.
- Added 57 original DDS strips containing 311 frames. Main icons measure 40 × 40, corner badges 28 × 28 and levels 1–50 use 28 × 22 frames with 16-pixel digits. Removed four fitting shaders. The game selects dynamic graphics and inline symbols.
- Retained 37 original templates and provided local versions of four control templates. Updated both descriptors, guide, [binding inventory](VANILLA_CHANGES_EN.md) and Steam description. Added the [builder](../../Instruments/RBG_TOL_4K/README_EN.md).
- Checked syntax, calculated geometry, text samples, DDS headers and frame boundaries. Rendering, engine substitutions, queues, hover and click behaviour need in-game testing.

## Proposed numeric field, queue and icon changes

20 December 2026

Drafted the [0.0.5 specification](TZ_POWER_QUEUES_EN.md) for a 15% wider panel, power and fleet size fields and icons before construction progress bars. Compared frame and visible artwork dimensions in Stellaris and Proper 4K UI.

After inspecting the yellow house in the planet row, extended the draft to cover textures for all Outliner icons. It includes object and frame switching checks for dynamic icons.

The draft now specifies 40 × 40 for all standalone row icons. Proposed 28 × 28 for corner badges and 28 × 22 for leader levels with digits 16 high. Recalculated queue and field dimensions and added a check for simultaneous badges. Build 0.0.4 is unchanged.

## 0.0.4

18 December 2026

- Following the [specification](TZ_WIDTH_SHIPYARD_EN.md), widened the player and observer outliners from 648 to 778, and from 720 to 864 at screen widths of 6192 and above. Kept the right edge fixed. Widened name and ship type fields, nested lists, backgrounds and progress bars. Adjusted tabs, collapsing, settings and sorting. Row height remains 44 and status icons remain 35 × 35.
- The calculated visible starport artwork grew from 27 × 14 to 36 × 19. Accounted for the margins of each of the 16 frames shared by shipyards, starbases, arkships, waystations and megastructures using the same texture. Enlarged network, sector and colony icons. Both sector buttons retain 36 × 36 click areas with a gap of 8. Kept space for counters alongside all 17 army types.
- Added 4 local sprites and 4 shaders to fit artwork without sampling adjacent frames. They use the original textures from the dependencies. Updated both descriptors, the guide, the list of vanilla interface changes and the Steam descriptions.
- Verified layout, bindings, labels and bounds for all 42 frames. Compiled the HLSL code with the Windows system compiler. Shader loading, rendering and button actions still require in-game verification.

## Proposed panel expansion

18 December 2026

The [draft specification for 0.0.4](TZ_WIDTH_SHIPYARD_EN.md) now covers station and network icons, sectors, colonies, sector management and settings buttons, and army types. Calculated visible artwork sizes and outline bounds for 42 frames. Verification was limited to calculations. The 0.0.3 build remains unchanged.

17 December 2026

Measured the transparent margins around the starport icon and civilian ship label widths. Prepared the [draft specification for panel width and the shipyard icon](TZ_WIDTH_SHIPYARD_EN.md). The installed 0.0.3 build remains unchanged.

## 0.0.3

17 December 2026

- Under the [sizing addendum](TZ_OUTLINER_SIZE_EN.md), the 4K player and observer panels now span 648 units, up from 540. Lists widened from 515 to 623. Adjusted tabs, panel hiding, settings and sorting windows. At widths of 6192 and above the panel remains 720 units wide.
- Increased ordinary rows and sector headers to 44 units and group and arkship headers to 55. Widened name and civilian ship type fields. Main icons fit within 40 × 40. Status icons and seven grids use 35 × 35 slots.
- Adjusted backgrounds, selection overlays, progress bars and the arkship queue. Kept all four DDS textures. Updated both descriptors, the guide, the template list and the Steam description.
- Checked 37 template bindings, calculated dimensions at both target resolutions and across the 6191 → 6192 threshold, three background frames, 0%, 50% and 100% progress, label widths and queues of 6, 20 and 14 items. Rendering, mouse interactions and the error log still require in-game verification.

## 0.0.2

17 December 2026

- Removed 10 `alwaysTransparent` properties from containers and 6 `alpha` properties from icons in three headers under the [shared specification](../RBG_TO_4K/TZ_COMPACT_GUI_ERRORS_EN.md).
- Line and GUI tree comparisons confirmed that all other fields were preserved. GFX and DDS checksums match version 0.0.1.
- Updated the descriptors, guide, affected template inventory and Steam description. A fresh game log and mouse interaction checks are pending user testing.

## Proposed GUI fix

17 December 2026

Matched 16 engine messages to 10 containers and 6 icons. Prepared a [shared fix specification](../RBG_TO_4K/TZ_COMPACT_GUI_ERRORS_EN.md) for both Compact mods. Build `0.0.1` is unchanged.

## 0.0.1

17 December 2026

- Adapted 30 Outliner templates and inherited 14 from Proper 4K UI. Supported both panel widths and observer mode.
- Added custom three-frame backgrounds and translucent progress bars. Preserved queue indicators for starbases, shipyards and arkships.
- Prepared descriptors, a guide, an interface change inventory and a [Steam description](WORKSHOP_DESCRIPTION_EN.txt).

[Русский](CHANGELOG_RU.md)
