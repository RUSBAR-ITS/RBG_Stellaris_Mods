# BPV Reborn — Configure Zone Rows Mode 1.1.4

## Contents

- [Choosing a profile](#choosing-a-profile)
- [Window settings](#window-settings)
- [In-game checks](#in-game-checks)

## Choosing a profile

For Stellaris v4.6.1, load CZRM after UI Overhaul Dynamic. CZRM reserves space in the interface. The game and MZBS settings determine how many zones and slots are available.

| GUI profile | Specialization slots | City zone building slots | Building slots per specialization | Lower district building slots |
|---|---:|---:|---:|---:|
| Original CZRM 1.1.1 profile before preset selection | 2 | 48 | 48 | 48 |
| Default MZBS, `S05_G024_MS012_R024_default` | 5 | 24 | 12 | 24 |

To activate another profile, find the combination that matches your MZBS settings in the index. Copy its `interface` directory to the mod root, replace the GUI file and restart Stellaris. [Index of 500 presets](../../BPVR_CZRM/PIF_PRESET_INDEX.md) · [Default MZBS preset GUI](../../BPVR_CZRM/_presets/PIF_More_Secondary_Zones_and_Building_Slots/S05_G024_MS012_R024_default/interface/zz_bpv_planet_view.gui)

## Window settings

Specializations stack vertically. Each row holds six slots in the city zone, six in a specialization and three in a lower district. Card height and scroll extent depend on the number of rows in the profile. The upper and lower district areas scroll independently. [Settings and formulas](../../BPVR_CZRM/README.md#manual-calculation-guide)

| Setting | Value | Purpose |
|---|---:|---|
| `@BPV_SUMMARY_GAP_X` | 5 | Left and right margins of the summary column. |
| `@BPV_SUMMARY_GAP_Y` | 10 | Top and bottom margins and gaps between blocks. |
| `@BPV_DISTRICTS_HEADER_EXTRA_HEIGHT` | 22 | Extra height for the districts header and window, and the downward offset for both district areas. |
| `@BPV_VIEW_WIDTH` | 1220 | Base content width used to size the right panels. |
| `@BPV_VIEW_EXTRA_WIDTH` | 180 | Free space between the districts and the colony summary. Added to the window width and the column position. |
| `@planet_portrait_window_width` | 890 | Width of the panorama and statistics bar. |
| `@BPV_TAB_CONTENT_EXTRA_WIDTH` | 10 | Extra width of the left tab containers beyond the portrait. |
| `@BPV_MODIFIERS_RIGHT_INSET` | 12 | Distance from the right edge of the portrait to the modifier icons. |

The window is 1400 GUI units wide. The free strip extends from X = 890 to X = 1070. Each of the four panels spans X = 1075 to 1395, a width of `1220 − 890 − 2 × 5 = 320`. The queue fills the remaining height. The list has a 4-unit inset above and below within the area under its header.

The 60-unit Districts and Buildings header fits 250 markers in 50 columns of five. Columns fill from the right. The title and counter are vertically centered. The gap between the header and the first district area is 10 units.

The base window is 962 units tall. At a scaled screen height of 1200 it grows to 1022. At a scaled width of at least 2560 and height of at least 1440 it grows to 1062. If the screen reaches 1440 in height at a narrower width, the portrait grows and the window stays 1022 units tall. In that case the lower district viewport shrinks from 284 to 244. [Window layout](../../BPVR_CZRM/interface/zz_bpv_planet_view.gui)

## In-game checks

With the default MZBS profile, open a city district, scroll to the fifth specialization slot and open the specialization picker. Check that a building in the last row can be selected and the lower districts scroll independently. On an arkship, open its tab and construction queue. On a regular colony, check resource tooltips, decision progress and the current and wanted factions in population details.

On the Infrastructure tab, check the four panel edges, production and deficit tooltips, the designation button and the last entry in a long construction queue.

On a colony with many districts, check the last marker columns and the counter. Scroll both district areas and check that the bottom tabs remain accessible.
