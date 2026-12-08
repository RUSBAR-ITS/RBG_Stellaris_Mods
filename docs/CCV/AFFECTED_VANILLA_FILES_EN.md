# CCV affected files and functions

## Contents

- [Source file](#source-file)
- [Modified templates](#modified-templates)
- [Localization and bindings](#localization-and-bindings)

## Source file

CCV 0.0.23 overrides `interface/planet_view.gui` for Stellaris `v4.6.1`. The source is the matching UI Overhaul Dynamic file, Workshop `1623423360`, SHA-256 `b6021ad1b61a0b8b5f160b6a68edb1bbb3ba62b3358cf2f11c7a04523cafc9e1`. [CCV layout](../../CCV/interface/planet_view.gui)

## Modified templates

The `planet_view` root window expands in every resolution branch, together with the planet and ark panorama, stats strip and both states of the bottom tabs. The jobs background follows the window width. The information column and district sidebar use their existing right-side anchors. All three height variants gain 40 units. The bottom-anchored variant also offsets its position to preserve its top edge.

In `planet_view`, CCV changes the header and markers in `summary_window`, the two district viewports, the position of the adjacent planet descriptions, the placement of colony production and deficit above construction, and the order list height. The native `main_districts_grid_box` and `districts_grid_box` resize their inner containers as rows fill. Each scroll viewport has four fixed insets.

The 1020-unit-wide `CCV_main_district_viewport` scrolls the district vertically. Its content, background, selection highlight and district button span the same width. The content height includes the header, the taller of the visible government zone and the specialization stack, and the footer. In the lower grid the three district templates occupy one, two or three slots in a 288-unit row. Wide lower cards scroll longer stacks within the card.

Both wide cards directly own the native `zones_grid_box`. The grid is one specialization wide (521). In the default preset five frames have a vertical pitch of 105 and occupy 522 units. The shared `zone_entry` sizes the hit area and building viewport for each frame. A frame of height 102 holds two building rows. The other 58 top-level definitions match UI Overhaul Dynamic. [Dimensions and anchors](TZ_EN.md#vertical-specialization-list-and-window-height)

## Localization and bindings

The header uses the game key `DISTRICTS_AND_BUILDINGS_TITLE`. The game fills the header markers and counter through `available_districts_grid_box` and `planet_districts_amount`. The `planetary_production_output_amount` and `planetary_consumption_output_amount` fields belong to the native colonized-planet resource container. UI Overhaul Dynamic templates supply district names, buttons and details.
