# CZRM — widening the planet window by 180 px

## Table of contents

- [Dimensions](#dimensions)
- [Position of the extra space](#position-of-the-extra-space)
- [Anchors and verification](#anchors-and-verification)

## Dimensions

Approved for version 1.1.4. Move the right edge of the main planet window 180 Stellaris GUI units to the right. Measure from the left edge of the window before applying UI scaling.

| Element | Current | Proposed |
| --- | ---: | ---: |
| Main window | 1220 | 1400 |
| Planet panorama and statistics bar | 890 | 890 |
| Work area for city districts and the lower district row | 880 | 880 |
| Colony summary column including side margins | 330 | 330 |
| Each of the four panels in the column | 320 | 320 |

Preserve the position and width of all six areas marked in yellow in the screenshot. These are the panorama, statistics bar, header, city districts, lower district row and bottom tabs. Both district areas start at X = 10 and end at X = 890. Preserve the card, grid and scroll area dimensions of each preset. The three existing window heights are 962, 1022 and 1062. [Current layout](../../BPVR_CZRM/interface/zz_bpv_planet_view.gui)

## Position of the extra space

Leave a 180-unit strip free between the right edge of the district work area (X = 890) and the left edge of the colony summary column (X = 1070). The right edge of the column coincides with the window edge at X = 1400.

Move all four panels 180 units to the right together: colony details, automatic designation, production and deficit, and the construction queue. Their shared left and right edges move from X = 895 and 1215 to X = 1075 and 1395. Use side margins of 5 and top, bottom and inter-panel spacing of 10.

## Anchors and verification

Use one parameter for both the extra outer width and the column offset. Apply the offset to both containers that position the right panels, `summary_side_window` and `colonized_planet_window/planetary_resources`. Base existing panel widths on the original content area. The statistics bar currently uses its parent width minus 330, and the right panel widths depend on the total window width. Also check relative widths on the other tabs and in the arkship view. Extend the window background to the new right edge. Preserve the existing outer-edge anchors and resolution-specific offsets for the top window controls and the district details drawer.

During implementation, check the root GUI and all 500 presets. Compare the window width and the bounds of the six marked areas and four right panels before and after the change. Check every resolution branch, including tall, narrow windows, and compare the active GUI with the selected preset. In game, open the district details drawer, switch tabs and check access to the outermost slots and scrollbars.
