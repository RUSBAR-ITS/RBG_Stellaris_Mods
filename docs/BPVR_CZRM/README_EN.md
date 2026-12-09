# BPV Reborn — Configure Zone Rows Mode 2.0.0

## Contents

- [Choosing a profile](#choosing-a-profile)
- [Window settings](#window-settings)
- [In-game checks](#in-game-checks)

## Choosing a profile

For PIF_MZBS 2.0.1 and Stellaris v4.6.1, load CZRM after UI Overhaul Dynamic. CZRM reserves space in the interface. The game and MZBS settings determine how many zones and slots are available.

| GUI profile | Specialization slots | City zone building slots | Building slots per specialization | Lower district building slots |
|---|---:|---:|---:|---:|
| Original CZRM 1.1.1 profile before preset selection | 2 | 48 | 48 | 48 |
| Default MZBS, `S05_G024_MS012_R020_default` | 5 | 24 | 12 | 20 |

To activate another profile, find the combination that matches your MZBS settings in the index. Copy its `interface` directory to the mod root, replace the GUI file and restart Stellaris. [Index of 500 presets](../../BPVR_CZRM/PIF_PRESET_INDEX_EN.md) · [Default MZBS preset GUI](../../BPVR_CZRM/_presets/PIF_More_Secondary_Zones_and_Building_Slots/S05_G024_MS012_R020_default/interface/zz_bpv_planet_view.gui)

## Window settings

Specializations stack vertically. Each row holds six slots in the city zone, six in a specialization and four in a lower district. Card height and scroll extent depend on the number of rows in the profile. The upper and lower district areas scroll independently. [Settings and formulas](../../BPVR_CZRM/README_EN.md#manual-calculation-guide)

| Setting | Value | Purpose |
|---|---:|---|
| `@BPV_SUMMARY_GAP_X` | 5 | Left and right margins of the summary column. |
| `@BPV_SUMMARY_GAP_Y` | 10 | Top and bottom margins and gaps between blocks. |
| `@BPV_DISTRICTS_HEADER_EXTRA_HEIGHT` | 22 | Extra height for the districts header and window, and the downward offset for both district areas. |
| `@BPV_VIEW_WIDTH` | 1220 | Base content width used to size the right panels. |
| `@BPV_VIEW_EXTRA_WIDTH` | 180 | Added to the window width, districts header, both district areas and the right column position. |
| `@BPV_DISTRICT_MARKER_COLUMNS` | 5 | Markers per row inside each district card. |
| `@BPV_DISTRICT_MARKER_STEP_X`, `@BPV_LOWER_DISTRICT_MARKER_STEP_X`, `@BPV_DISTRICT_MARKER_STEP_Y` | 24, 22, 10 | City and lower horizontal marker pitches and shared vertical pitch. |
| `@BPV_MAIN_DISTRICT_MARKER_ROWS`, `@BPV_LOWER_DISTRICT_MARKER_ROWS` | 44, 13 | Full marker rows in the city and lower cards for the active preset. |
| `@BPV_LOWER_DISTRICT_CARDS_PER_ROW` | 3 | Lower district cards per row. |
| `@BPV_LOWER_DISTRICT_SCROLL_ROWS` | 3 | Lower card rows reserved in the scroll area. |
| `@BPV_LOWER_GRID_INSET`, `@BPV_LOWER_GRID_RIGHT_INSET`, `@BPV_LOWER_CARD_GAP` | 5, 14, 3 | Lower grid top/left inset, right inset and horizontal card gap. |
| `@BPV_CITY_ZONE_X`, `@BPV_SECONDARY_ZONES_LIST_X` | 143, 468 | Left offsets for the city building zone and specialization list inside the city card. |
| `@planet_portrait_window_width` | 890 | Width of the panorama and statistics bar. |
| `@BPV_TAB_CONTENT_EXTRA_WIDTH` | 10 | Extra width of the left tab containers beyond the portrait. |
| `@BPV_MODIFIERS_RIGHT_INSET` | 12 | Distance from the right edge of the portrait to the modifier icons. |

The window is 1400 GUI units wide. The strip from X = 890 to X = 1070 is free beside the panorama and statistics. Below it, the header and both district areas span X = 10 to 1070. Each of the four panels spans X = 1075 to 1395, a width of `1220 − 890 − 2 × 5 = 320`. The queue fills the remaining height. The list has a 4-unit inset above and below within the area under its header.

The 60-unit Districts and Buildings header fits 250 markers in 50 columns of five. Columns fill from the right. The title and counter are vertically centered. The gap between the header and the first district area is 10 units.

The base window is 962 units tall. At a scaled screen height of 1200 it grows to 1022. At a scaled width of at least 2560 and height of at least 1440 it grows to 1062. If the screen reaches 1440 in height at a narrower width, the portrait grows and the window stays 1022 units tall. In that case the lower district viewport shrinks from 284 to 244. [Window layout](../../BPVR_CZRM/interface/zz_bpv_planet_view.gui)

Each card fits five district markers per row. Their horizontal pitch is 24 in the city card and 22 in a lower card. Three 345-unit lower cards fit per row at a pitch of 348. The default MZBS preset reserves 44 marker rows in the city card and 13 in a lower card. The 20 lower building slots occupy five rows. Each lower card is 325 units tall with a row pitch of 335 and a scroll grid height of 1005. The lower scroll extent is the row pitch multiplied by `@BPV_LOWER_DISTRICT_SCROLL_ROWS`. The default reserves three rows for nine district types. Fewer types may leave empty space below the last card. For more than nine, raise the reserve to `ceil(type count / 3)`. Set marker rows to `floor((card height − marker grid Y) / 10)` for a custom preset. [Dimensions and settings](TZ_MZBS_2_0_PRESETS_EN.md)

## In-game checks

Select slot 20 in a lower card with R020. With the matching MZBS and R060 presets, scroll to slot 60 and select it. The R060 grid has fifteen rows in an 845-unit card at a pitch of 855.

With the default MZBS profile, open a city district, scroll to the fifth specialization slot and open the specialization picker. Check that a building in the last row can be selected and the lower districts scroll independently. On an arkship, open its tab and construction queue. On a regular colony, check resource tooltips, decision progress and the current and wanted factions in population details.

On the Infrastructure tab, check the four panel edges, production and deficit tooltips, the designation button and the last entry in a long construction queue.

On a colony with many districts, check the last marker columns and the counter. Scroll both district areas and check that the bottom tabs remain accessible.

With four or seven lower district types, scroll to the last card and select its last building. With nine marker rows, check marker 41. Hover over a locked specialization with a long requirement.
