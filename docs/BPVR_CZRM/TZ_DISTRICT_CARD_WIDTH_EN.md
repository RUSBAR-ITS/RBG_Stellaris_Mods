# CZRM — five district markers per row and district card widths

## Contents

- [Bounds](#bounds)
- [City district](#city-district)
- [Lower districts](#lower-districts)
- [Space beside the panorama](#space-beside-the-panorama)
- [Checks](#checks)

## Bounds

Approved specification for CZRM 1.1.5, based on version 1.1.4. All dimensions are GUI units before scaling. Widen the three elements marked in red — the Districts and Buildings header, city district card and lower scroll area. They will run from X = 10 to X = 1070, increasing in width from 880 to 1060. The right panels start at X = 1075, leaving a gap of 5. The panorama and statistics bar span X = 0 to 890. Preserve their positions and internal layouts, window height and bottom tabs. Keep the header grid of 50 columns of five indicators and retain the counter's right anchor. [Current GUI](../../BPVR_CZRM/interface/zz_bpv_planet_view.gui)

## City district

Both card templates use `district_box_grid` for the small markers representing built and available districts. The UI Overhaul Dynamic rectangle measures 20 × 8, and CZRM uses a pitch of 24 × 10. Five columns require a grid width of 120. The visible rectangles span 116, with gaps of 4. There are currently three markers per row. The two extra columns require 48 more units.

Allocate 48 of the extra 180 units to the icon, counter and markers. Move the city building grid and its frame together by 48. Allocate the remaining 132 to specialization names to give long names more room. Keep the 52-unit building pitch and six buildings per row in both city grids. For the default preset, this places the city zone frame at X = 143 and the specialization list at X = 468 relative to the card.

## Lower districts

Place three cards per row from left to right. The fourth starts the second row and the seventh starts the third. With a viewport width of 1060, a left inset of 5, two gaps of 3 and a right allowance of 14 for the edge and scrollbar, each card is `(1060 − 5 − 2 × 3 − 14) / 3 = 345` units wide. The horizontal pitch is 348.

Place the icon, counter and grid of built and available district markers on the left, with five markers per row. Keep the three-column building grid on the right. Move the building zone from X = 110 to X = 158 and keep its top at Y = 55. At X = 20 the marker grid occupies 120 units. The 164-unit building frame ends at X = 322. Each grid has its own column down the remaining height of the card.

Version 1.1.4 sets `max_slots_vertical = 8` on the lower `district_box_grid`. During implementation, size the marker grid to support the rows allocated to it. Calculate card height from the lower edge of the taller grid, including its top offset and the card's bottom margin. Additional marker rows must preserve the starting position of the buildings.

Use the existing vertical scrollbar for the entire lower area. N displayed district types require `ceil(N / 3)` card rows. The scroll extent must reach the bottom edge of the last card. In the current default preset, `@BPV_LOWER_DISTRICTS_SCROLL_CONTENT_HEIGHT` covers one row pitch. During implementation, verify how the engine measures wrapped rows in this grid.

Use `@BPV_VIEW_EXTRA_WIDTH` for the growing areas. Reuse `@BPV_LOWER_DISTRICT_CARDS_PER_ROW`, `@BPV_LOWER_DISTRICT_ZONE_X` and `@BPV_BUILDING_SLOT_SIZE`. Use shared parameters for the marker column count, grid pitches and margins.

## Space beside the panorama

The 180-unit strip above the header could show planetary features. The Management tab already has counts of blockers and rare deposits in `deposits_summary_window`. Before including them in the implementation, verify that the game updates these values on Infrastructure when switching planets. Another option is progress on an active process such as a planetary decision. The contents of this area are a separate design choice.

## Checks

During implementation, check the root GUI and all 500 presets. Verify that the sixth marker wraps and the 41st marker is accessible in the ninth row. Use planets with 3, 4, 6 and 7 lower district types to check full rows, wrapping of the fourth and seventh cards and scrolling to the last card and its last building. Repeat at viewport heights of 244 and 284. In game, check locked specializations with long requirements, tooltips and button interaction.
