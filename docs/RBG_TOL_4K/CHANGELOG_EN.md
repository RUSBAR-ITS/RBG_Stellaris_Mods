# Compact Outliner 4K changelog

## Contents

- [0.0.4](#004)
- [Proposed panel expansion](#proposed-panel-expansion)
- [0.0.3](#003)
- [0.0.2](#002)
- [Proposed GUI fix](#proposed-gui-fix)
- [0.0.1](#001)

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
