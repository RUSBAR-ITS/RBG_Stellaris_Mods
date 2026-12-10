# BPV Reborn - Configure Zone Rows Mode 2.0.1

Planet View layout for Stellaris `v4.6.*` and **UI Overhaul Dynamic**. The active profile matches the PIF_MZBS 2.1.0 defaults: 5 secondary zones, 24 government buildings, 12 buildings per main secondary zone and 20 per resource or specialized zone. [Preset index](PIF_PRESET_INDEX_EN.md) · [Русское руководство](README_RU.md)

This mod changes the **interface layout only**. It gives Planet View enough UI space to display larger BPV-style zone and building-slot layouts, but it does not add districts, zones, buildings, or building slots by itself. Game data and other mods still decide what actually exists.

## Table of contents

- [Requirements and load order](#requirements-and-load-order)
- [Files](#files)
- [Variable reference and default values](#variable-reference-and-default-values)
  - [UOD / Planet View base values](#uod--planet-view-base-values)
  - [Building slot and grid values](#building-slot-and-grid-values)
  - [District area geometry](#district-area-geometry)
  - [Main city zone and secondary zone geometry](#main-city-zone-and-secondary-zone-geometry)
  - [Lower district card geometry](#lower-district-card-geometry)
  - [Colony summary column](#colony-summary-column)
  - [Default value map](#default-value-map)
- [48-slot reference profile](#48-slot-reference-profile)
- [Layout safety rule: scale only vertically](#layout-safety-rule-scale-only-vertically)
- [Configuration presets](#configuration-presets)
  - [Vanilla preset](#vanilla-preset)
  - [Expanded preset](#expanded-preset)
  - [Huge preset](#huge-preset)
- [Configuration workflow](#configuration-workflow)
- [Active user-tuned grid values](#active-user-tuned-grid-values)
- [Manual calculation guide](#manual-calculation-guide)
  - [Building grid width](#building-grid-width)
  - [Building grid height](#building-grid-height)
  - [How to calculate row count from slot count](#how-to-calculate-row-count-from-slot-count)
  - [Secondary zone entry height](#secondary-zone-entry-height)
  - [Secondary zones list height inside the main district card](#secondary-zones-list-height-inside-the-main-district-card)
  - [City zone required height](#city-zone-required-height)
  - [Main district card height](#main-district-card-height)
  - [Main districts scroll-content height](#main-districts-scroll-content-height)
  - [Main districts viewport and gap](#main-districts-viewport-and-gap)
  - [Lower district card height](#lower-district-card-height)
  - [Lower district grid row height](#lower-district-grid-row-height)
  - [Lower districts scroll-content height](#lower-districts-scroll-content-height)
  - [Lower districts viewport height](#lower-districts-viewport-height)
  - [Current visual spacing values](#current-visual-spacing-values)
  - [Construction queue height](#construction-queue-height)
- [What to recalculate when changing common values](#what-to-recalculate-when-changing-common-values)
  - [If you change slot size](#if-you-change-slot-size)
  - [If you change city zone rows](#if-you-change-city-zone-rows)
  - [If you change secondary zone rows](#if-you-change-secondary-zone-rows)
  - [If you change secondary zone entry count](#if-you-change-secondary-zone-entry-count)
  - [If you change lower district rows](#if-you-change-lower-district-rows)
  - [If you change any column count](#if-you-change-any-column-count)
  - [If you change lower district cards per row](#if-you-change-lower-district-cards-per-row)
  - [If you change visual padding or viewport spacing](#if-you-change-visual-padding-or-viewport-spacing)
- [Testing checklist](#testing-checklist)
  - [Resolutions and UI scale](#resolutions-and-ui-scale)
  - [Planet and colony types](#planet-and-colony-types)
  - [UI states](#ui-states)
  - [Regression checks after UOD updates](#regression-checks-after-uod-updates)
- [PIF gameplay preset compatibility](#pif-gameplay-preset-compatibility)
- [Credits](#credits)

## Requirements and load order

Required:

1. Stellaris `v4.6.*`
2. UI Overhaul Dynamic for Stellaris 4.6
3. This mod loaded after UI Overhaul Dynamic

Recommended load order:

```text
UI Overhaul Dynamic
BPV Reborn - Configure Zone Rows Mode
```

This mod overrides part of `planet_view.gui`, so other UI mods that also override Planet View may need a compatibility patch.

## Files

```text
descriptor.mod
interface/zz_bpv_planet_view.gui
_presets/PIF_More_Secondary_Zones_and_Building_Slots/
README_EN.md / README_RU.md
PIF_PRESET_INDEX_EN.md / PIF_PRESET_INDEX_RU.md
CHANGELOG_EN.md / CHANGELOG_RU.md
```

The main layout file is:

```text
interface/zz_bpv_planet_view.gui
```

It intentionally overrides only the GUI types required by the current BPV layout path:

```text
planet_view
planet_district_entry_width_1
planet_district_entry_width_2
zone_entry
```

`planet_district_entry_width_3` is intentionally not overridden because the current BPV layout path does not use it.


## Variable reference and default values

The tables give the values in the shipped `S05_G024_MS012_R020_default` GUI. Its lower district card has four building columns and five rows.

There are two kinds of values here:

```text
Active GUI value       = assigned in zz_bpv_planet_view.gui and used by the UI layout.
Calculation helper     = used only by this guide when recalculating active values by hand.
```

### UOD / Planet View base values

| Variable | Default | Kind | Meaning |
|---|---:|---|---|
| `@planet_pop_category_width` | `1177` | Active GUI value | Width of a population category entry in the population tab. |
| `@planet_sidebar_width` | `450` | Active GUI value | Width of right-side Planet View panels and sidebar windows. |
| `@planet_sidebar_list_height` | `870` | Active GUI value | Base height of scroll lists inside Planet View sidebars. |
| `@planet_portrait_window_width` | `890` | Active GUI value | Width of the planet portrait window. |
| `@planet_portrait_window_height_900` | `276` | Active GUI value | Planet portrait window height for the base Planet View layout. |
| `@planet_portrait_window_height_1200` | `336` | Active GUI value | Planet portrait window height for scaled layouts with `min_height = 1200`. |
| `@planet_portrait_window_height_1440` | `376` | Active GUI value | Planet portrait window height for scaled layouts with `min_height = 1440`. |

### Building slot and grid values

| Variable | Default | Kind | Meaning |
|---|---:|---|---|
| `@BPV_BUILDING_SLOT_SIZE` | `52` | Active GUI value | Width and height of one building slot cell. |
| `@BPV_CITY_ZONE_BUILDING_SLOT_COLUMNS` | `6` | Active GUI value | Number of building slot columns shown in the main city zone grid. Treat as a layout-safe constant for normal presets. |
| `@BPV_CITY_ZONE_BUILDING_SLOT_ROWS` | `4` | Active GUI value | Number of building slot rows shown in the main city zone grid. |
| `@BPV_SECONDARY_ZONE_ENTRY_COUNT` | `5` | Active GUI value | Number of secondary zone entries reserved inside the main district card. |
| `@BPV_SECONDARY_ZONE_BUILDING_SLOT_COLUMNS` | `6` | Active GUI value | Number of building slot columns shown in each secondary zone entry. Treat as a layout-safe constant for normal presets. |
| `@BPV_SECONDARY_ZONE_BUILDING_SLOT_ROWS` | `2` | Active GUI value | Number of building slot rows shown in each secondary zone entry. |
| `@BPV_LOWER_DISTRICT_BUILDING_SLOT_COLUMNS` | `4` | Active GUI value | Number of building slot columns shown inside each lower district card. Treat as a layout-safe constant for normal presets. |
| `@BPV_LOWER_DISTRICT_BUILDING_SLOT_ROWS` | `5` | Active GUI value | Number of building slot rows shown inside each lower district card. |
| `@BPV_CITY_ZONE_BUILDING_SLOT_TARGET_COUNT` | `24` | Calculation helper | Target number of city zone building slots. Use it only to calculate city zone rows manually. |
| `@BPV_SECONDARY_ZONE_BUILDING_SLOT_TARGET_COUNT` | `12` | Calculation helper | Target number of secondary zone building slots. Use it only to calculate secondary zone rows manually. |
| `@BPV_LOWER_DISTRICT_BUILDING_SLOT_TARGET_COUNT` | `20` | Calculation helper | Target number of lower district building slots. Use it only to calculate lower district rows manually. |

### District area geometry

| Variable | Default | Kind | Meaning |
|---|---:|---|---|
| `@BPV_DISTRICTS_AREA_BASE_WIDTH` | `570` | Active GUI value | Base UIOD districts area width before BPV extra width is added. |
| `@BPV_DISTRICTS_AREA_EXTRA_WIDTH` | `310` | Active GUI value | Extra width added to the BPV districts area and main district cards over the base width. |
| `@BPV_DISTRICTS_LEFT_INSET` | `10` | Active GUI value | Left edge of the districts header and both district areas. |
| `@BPV_DISTRICT_MARKER_COLUMNS` | `5` | Active GUI value | Built and available district markers per row in either card. |
| `@BPV_DISTRICT_MARKER_STEP_X` | `24` | Active GUI value | Horizontal distance between city card marker origins. |
| `@BPV_DISTRICT_MARKER_STEP_Y` | `10` | Active GUI value | Vertical distance between marker origins. |
| `@BPV_DISTRICT_SYMBOL_OFFSET_X` | `24` | Active GUI value | Moves the city district icon, overlays and count to the center of its marker lane. |
| `@BPV_MAIN_DISTRICT_MARKERS_X` | `12` | Active GUI value | Left inset of the city marker grid. |
| `@BPV_MAIN_DISTRICT_MARKERS_Y` | `170` | Active GUI value | Top of the city marker grid. |
| `@BPV_LOWER_DISTRICT_MARKER_STEP_X` | `22` | Active GUI value | Horizontal pitch of the five markers in a lower card. |
| `@BPV_DISTRICT_MARKER_WIDTH` | `20` | Active GUI value | Width of the visible UIOD district marker. |
| `@BPV_LOWER_BUILDING_BUTTON_WIDTH` | `50` | Active GUI value | Width of the clickable UIOD building button. |
| `@BPV_LOWER_DISTRICT_ICON_WIDTH` | `79` | Active GUI value | Width of the lower district icon frame. |
| `@BPV_LOWER_DISTRICT_COUNTER_WIDTH` | `46` | Active GUI value | Width of the lower district counter. |
| `@BPV_LOWER_ZONE_STATUS_X` | `32` | Active GUI value | Left edge of the available specialization label within the lower building frame. |
| `@BPV_LOWER_DISTRICT_MARKERS_OFFSET_Y` | `135` | Active GUI value | Vertical distance from the lower building zone origin to the marker grid. |
| `@BPV_DISTRICTS_HEADER_EXTRA_HEIGHT` | `22` | Active GUI value | Adds to the original 38-unit header height and window height and moves the district viewports down by the same amount. |
| `@BPV_MAIN_DISTRICT_ZONES_TOP_Y` | `35` | Active GUI value | Y-position where city and secondary zone blocks start inside the main district card. |
| `@BPV_MAIN_DISTRICTS_VIEWPORT_HEIGHT` | `264` | Active GUI value | Visible height of the main districts scroll viewport. |
| `@BPV_MAIN_DISTRICT_CARD_HEIGHT` | `615` | Active GUI value | Actual height of one main district card. Recalculate when city or secondary zone height changes. |
| `@BPV_MAIN_DISTRICT_MARKER_ROWS` | `44` | Active GUI value | Full marker rows below Y = 170. |
| `@BPV_MAIN_DISTRICTS_SCROLL_CONTENT_HEIGHT` | `615` | Active GUI value | Full scroll-content height for the main districts scroll area. |
| `@BPV_MAIN_TO_LOWER_DISTRICTS_GAP` | `10` | Active GUI value | Vertical gap between the main districts viewport and the lower districts viewport. |
| `@BPV_MAIN_DISTRICT_CARD_REQUIRED_BOTTOM_PADDING` | `10` | Calculation helper | Bottom padding used when manually calculating required main district card height. |
| `@BPV_MAIN_DISTRICTS_SCROLL_TRAILING_PADDING` | `0` | Calculation helper | Extra scroll-content height after the main district card. |
| `@BPV_MAIN_DISTRICT_CARD_MIN_HEIGHT` | `264` | Calculation helper | Minimum allowed main district card height used when manually choosing the final card height. |

### Main city zone and secondary zone geometry

| Variable | Default | Kind | Meaning |
|---|---:|---|---|
| `@BPV_BUILDING_GRID_FRAME_EXTRA_WIDTH` | `8` | Active GUI value | Extra width added to the city building grid frame. |
| `@BPV_CITY_ZONE_X` | `143` | Active GUI value | X-position of the primary city zone frame inside the main district card. |
| `@BPV_CITY_ZONE_BUILDING_GRID_X` | `5` | Active GUI value | X-offset where the building slot grid starts inside the primary city zone frame. |
| `@BPV_SECONDARY_ZONES_LIST_X` | `468` | Active GUI value | X-position of the secondary zones list inside the main district card. |
| `@BPV_SECONDARY_ZONE_ENTRY_BASE_WIDTH` | `402` | Active GUI value | Specialization entry width before adding the extra window width. |
| `@BPV_SECONDARY_ZONE_BUILDINGS_RIGHT_INSET` | `2` | Active GUI value | Inset of the last building slot from the right edge. |
| `@BPV_SECONDARY_ZONE_TITLE_X` | `34` | Active GUI value | Left edge of the specialization title. |
| `@BPV_SECONDARY_ZONE_STATUS_X` | `50` | Active GUI value | Left edge of availability and requirement text. |
| `@BPV_SECONDARY_ZONE_TEXT_GAP` | `2` | Active GUI value | Gap between the text field and first building slot. |
| `@BPV_SECONDARY_ZONE_ENTRY_BOTTOM_PADDING` | `2` | Active GUI value | Bottom padding inside each secondary zone entry. |
| `@BPV_SECONDARY_ZONE_ENTRY_VERTICAL_GAP` | `10` | Active GUI value | Vertical gap between secondary zone entries. |

### Lower district card geometry

| Variable | Default | Kind | Meaning |
|---|---:|---|---|
| `@BPV_LOWER_DISTRICT_CARD_HEIGHT` | `325` | Active GUI value | Actual height of one lower district card. Recalculate when lower district slot rows change. |
| `@BPV_LOWER_DISTRICT_MARKER_ROWS` | `13` | Active GUI value | Full marker rows below Y = 190. |
| `@BPV_LOWER_DISTRICT_CARDS_PER_ROW` | `3` | Active GUI value | Number of lower district cards placed in one row of the lower districts grid. |
| `@BPV_LOWER_DISTRICT_SCROLL_ROWS` | `3` | Active GUI value | Number of lower card rows reserved for scrolling. |
| `@BPV_LOWER_GRID_INSET` | `5` | Active GUI value | Lower grid inset and shared horizontal padding for lower card contents. |
| `@BPV_LOWER_GRID_RIGHT_INSET` | `14` | Active GUI value | Right margin including clearance for the scrollbar. |
| `@BPV_LOWER_CARD_GAP` | `3` | Active GUI value | Horizontal gap between cards. |
| `@BPV_LOWER_DISTRICT_TOP_ROW_HEIGHT` | `35` | Active GUI value | Height of the top row area in a lower district card. |
| `@BPV_LOWER_DISTRICT_HEADER_EXTRA_Y` | `20` | Active GUI value | Additional vertical offset applied to lower district card contents below the top row. |
| `@BPV_LOWER_DISTRICTS_VIEWPORT_HEIGHT` | `284` | Active GUI value | Visible height of the lower districts scroll viewport. The tall layout below a scaled width of 2560 uses this value minus 40. |
| `@BPV_LOWER_DISTRICTS_GRID_ROW_HEIGHT` | `335` | Active GUI value | Height of one lower-district grid row: lower district card height plus row trailing padding. |
| `@BPV_LOWER_DISTRICT_CARD_MIN_HEIGHT` | `280` | Calculation helper | Minimum allowed lower district card height used when manually choosing the final card height. |
| `@BPV_LOWER_DISTRICT_CARD_INNER_BOTTOM_PADDING` | `10` | Calculation helper | Inner bottom padding used when manually calculating required lower district card height. |
| `@BPV_LOWER_DISTRICTS_ROW_TRAILING_PADDING` | `10` | Calculation helper | Padding after each lower district row, including the trailing padding after the last row. |

### Colony summary column

| Variable | Default | Meaning |
|---|---:|---|
| `@BPV_VIEW_WIDTH` | 1220 | Base content width used to size the summary panels. |
| `@BPV_VIEW_EXTRA_WIDTH` | 180 | Extra width shared by the window, district areas and specialization entries. Also shifts the summary column. |
| `@BPV_TAB_CONTENT_EXTRA_WIDTH` | 10 | Extra width of the left tab containers beyond the portrait. |
| `@BPV_MODIFIERS_RIGHT_INSET` | 12 | Distance from the right edge of the portrait to its modifier icons. |
| `@BPV_SUMMARY_GAP_X` | 5 | Margin on each side of the column. Panel width equals base content width minus portrait width and both margins. |
| `@BPV_SUMMARY_GAP_Y` | 10 | Gap between the four blocks and margin above the first and below the last block. |
| `@BPV_HEADER_ACTIONS_Y`, `@BPV_HEADER_ACTIONS_HEIGHT` | 4, 38 | Top and height of the window controls above the column. |
| `@BPV_COLONY_SUMMARY_HEIGHT`, `@BPV_COLONY_DETAILS_TEXT_WIDTH` | 177, 190 | Colony summary height and width of the four colony detail text fields. |
| `@BPV_DESIGNATION_HEIGHT` | 40 | Height of the designation row and its button. |
| `@BPV_PLANETARY_RESOURCES_HEIGHT` | 178 | Combined production and deficit panel height. |
| `@BPV_QUEUE_HEADER_HEIGHT`, `@BPV_QUEUE_LIST_PAD_Y` | 40, 4 | Queue header height and vertical inset at each end of its list. |
| `@BPV_SUMMARY_PARENT_Y_BASE`, `@BPV_SUMMARY_PARENT_Y_MEDIUM`, `@BPV_SUMMARY_PARENT_Y_TALL` | 265, 325, 365 | Summary origin for each portrait height. Both native parent containers use these offsets. |
| `@BPV_VIEW_HEIGHT_BASE`, `@BPV_VIEW_HEIGHT_MEDIUM`, `@BPV_VIEW_HEIGHT_TALL_WIDE` | 940, 1000, 1040 | Base heights before the districts header adjustment. Adding 22 gives 962, 1022 and 1062. The tallest window requires scaled width ≥ 2560 and height ≥ 1440. |

The 1400-unit window has a district area from X = 10 to 1070 and four 320-unit summary panels from X = 1075 to 1395. The panorama and statistics occupy the first 890 units.

### Default value map

The values below correspond to the active MZBS profile. Calculation helpers describe the operands used in this guide. Only the active settings are declared in the GUI.

```text
@planet_pop_category_width = 1177
@planet_sidebar_width = 450
@planet_sidebar_list_height = 870
@planet_portrait_window_width = 890
@planet_portrait_window_height_900 = 276
@planet_portrait_window_height_1200 = 336
@planet_portrait_window_height_1440 = 376

@BPV_CITY_ZONE_BUILDING_SLOT_TARGET_COUNT = 24            # calculation helper
@BPV_SECONDARY_ZONE_BUILDING_SLOT_TARGET_COUNT = 12       # calculation helper
@BPV_LOWER_DISTRICT_BUILDING_SLOT_TARGET_COUNT = 20       # calculation helper

@BPV_BUILDING_SLOT_SIZE = 52
@BPV_CITY_ZONE_BUILDING_SLOT_COLUMNS = 6
@BPV_CITY_ZONE_BUILDING_SLOT_ROWS = 4
@BPV_SECONDARY_ZONE_ENTRY_COUNT = 5
@BPV_SECONDARY_ZONE_BUILDING_SLOT_COLUMNS = 6
@BPV_SECONDARY_ZONE_BUILDING_SLOT_ROWS = 2
@BPV_LOWER_DISTRICT_BUILDING_SLOT_COLUMNS = 4
@BPV_LOWER_DISTRICT_BUILDING_SLOT_ROWS = 5
@BPV_LOWER_DISTRICT_CARDS_PER_ROW = 3
@BPV_LOWER_DISTRICT_SCROLL_ROWS = 3
@BPV_LOWER_GRID_INSET = 5
@BPV_LOWER_GRID_RIGHT_INSET = 14
@BPV_LOWER_CARD_GAP = 3

@BPV_BUILDING_GRID_FRAME_EXTRA_WIDTH = 8
@BPV_DISTRICTS_AREA_BASE_WIDTH = 570
@BPV_DISTRICTS_AREA_EXTRA_WIDTH = 310
@BPV_DISTRICTS_LEFT_INSET = 10
@BPV_DISTRICT_MARKER_COLUMNS = 5
@BPV_DISTRICT_MARKER_STEP_X = 24
@BPV_DISTRICT_MARKER_STEP_Y = 10
@BPV_DISTRICT_SYMBOL_OFFSET_X = 24
@BPV_MAIN_DISTRICT_MARKERS_X = 12
@BPV_MAIN_DISTRICT_MARKERS_Y = 170
@BPV_LOWER_DISTRICT_MARKER_STEP_X = 22
@BPV_DISTRICT_MARKER_WIDTH = 20
@BPV_LOWER_BUILDING_BUTTON_WIDTH = 50
@BPV_LOWER_DISTRICT_ICON_WIDTH = 79
@BPV_LOWER_DISTRICT_COUNTER_WIDTH = 46
@BPV_LOWER_ZONE_STATUS_X = 32
@BPV_LOWER_DISTRICT_MARKERS_OFFSET_Y = 135
@BPV_DISTRICTS_HEADER_EXTRA_HEIGHT = 22

@BPV_MAIN_DISTRICT_ZONES_TOP_Y = 35
@BPV_MAIN_DISTRICT_CARD_REQUIRED_BOTTOM_PADDING = 10      # calculation helper
@BPV_MAIN_DISTRICTS_SCROLL_TRAILING_PADDING = 0           # calculation helper
@BPV_MAIN_DISTRICT_CARD_MIN_HEIGHT = 264                  # calculation helper
@BPV_MAIN_TO_LOWER_DISTRICTS_GAP = 10
@BPV_MAIN_DISTRICTS_VIEWPORT_HEIGHT = 264
@BPV_MAIN_DISTRICT_CARD_HEIGHT = 615
@BPV_MAIN_DISTRICT_MARKER_ROWS = 44
@BPV_MAIN_DISTRICTS_SCROLL_CONTENT_HEIGHT = 615

@BPV_CITY_ZONE_X = 143
@BPV_CITY_ZONE_BUILDING_GRID_X = 5
@BPV_SECONDARY_ZONES_LIST_X = 468
@BPV_SECONDARY_ZONE_ENTRY_BASE_WIDTH = 402
@BPV_SECONDARY_ZONE_BUILDINGS_RIGHT_INSET = 2
@BPV_SECONDARY_ZONE_TITLE_X = 34
@BPV_SECONDARY_ZONE_STATUS_X = 50
@BPV_SECONDARY_ZONE_TEXT_GAP = 2
@BPV_SECONDARY_ZONE_ENTRY_BOTTOM_PADDING = 2
@BPV_SECONDARY_ZONE_ENTRY_VERTICAL_GAP = 10

@BPV_LOWER_DISTRICT_CARD_HEIGHT = 325
@BPV_LOWER_DISTRICT_MARKER_ROWS = 13
@BPV_LOWER_DISTRICT_TOP_ROW_HEIGHT = 35
@BPV_LOWER_DISTRICT_HEADER_EXTRA_Y = 20
@BPV_LOWER_DISTRICTS_VIEWPORT_HEIGHT = 284
@BPV_LOWER_DISTRICTS_ROW_TRAILING_PADDING = 10            # calculation helper
@BPV_LOWER_DISTRICTS_GRID_ROW_HEIGHT = 335

@BPV_VIEW_WIDTH = 1220
@BPV_VIEW_EXTRA_WIDTH = 180
@BPV_TAB_CONTENT_EXTRA_WIDTH = 10
@BPV_MODIFIERS_RIGHT_INSET = 12
@BPV_SUMMARY_GAP_X = 5
@BPV_SUMMARY_GAP_Y = 10
@BPV_HEADER_ACTIONS_Y = 4
@BPV_HEADER_ACTIONS_HEIGHT = 38
@BPV_COLONY_SUMMARY_HEIGHT = 177
@BPV_COLONY_DETAILS_TEXT_WIDTH = 190
@BPV_DESIGNATION_HEIGHT = 40
@BPV_PLANETARY_RESOURCES_HEIGHT = 178
@BPV_QUEUE_HEADER_HEIGHT = 40
@BPV_QUEUE_LIST_PAD_Y = 4
@BPV_SUMMARY_PARENT_Y_BASE = 265
@BPV_SUMMARY_PARENT_Y_MEDIUM = 325
@BPV_SUMMARY_PARENT_Y_TALL = 365
@BPV_VIEW_HEIGHT_BASE = 940
@BPV_VIEW_HEIGHT_MEDIUM = 1000
@BPV_VIEW_HEIGHT_TALL_WIDE = 1040
```

## 48-slot reference profile

The original CZRM reference configuration reserves 48 visible building slots per zone group:

```text
City zone:       6 columns x 8 rows  = 48 slots
Secondary zone:  6 columns x 8 rows  = 48 slots per secondary zone entry
Lower district:  4 columns x 12 rows = 48 slots per lower district card
```

Secondary zone entries in this custom reference profile:

```text
2 secondary zone entries
```

Lower district layout in this reference profile:

```text
3 lower district cards per row
3 reserved card rows in the scroll content (9 district types)
```

These values describe the 48-slot reference profile. When changing the slot counts, recalculate the dependent geometry below.

## Layout safety rule: scale only vertically

The Planet View layout is horizontally fitted around the current grid widths. Because of that, presets should scale by adding rows, not by adding columns.

Keep these column counts fixed unless you are intentionally redesigning the full horizontal layout:

```text
@BPV_CITY_ZONE_BUILDING_SLOT_COLUMNS = 6
@BPV_SECONDARY_ZONE_BUILDING_SLOT_COLUMNS = 6
@BPV_LOWER_DISTRICT_BUILDING_SLOT_COLUMNS = 4
```

To show more slots, increase the row values:

```text
@BPV_CITY_ZONE_BUILDING_SLOT_ROWS
@BPV_SECONDARY_ZONE_BUILDING_SLOT_ROWS
@BPV_LOWER_DISTRICT_BUILDING_SLOT_ROWS
```

Increasing columns expands grids sideways. That can push building slots outside their frames, overlap neighbouring UI blocks, or break the carefully fitted Planet View composition. Treat column changes as an advanced full-layout redesign, not as normal preset configuration.

If the target slot count does not fit exactly into the fixed column count, add another row for the remaining slots.

Examples:

```text
6 city slots with 6 fixed columns = 1 row
48 city slots with 6 fixed columns = 8 rows
120 city slots with 6 fixed columns = 20 rows

3 lower district slots with 4 fixed columns = 1 row
12 lower district slots with 4 fixed columns = 3 rows
48 lower district slots with 4 fixed columns = 12 rows
```

## Configuration presets

Vanilla, Expanded and Huge below are custom worked examples. The 500 selectable MZBS combinations are listed in the [2.0.1 preset index](PIF_PRESET_INDEX_EN.md). They keep the horizontal layout stable and change only the number of rows.

The `*_TARGET_COUNT` values are calculation helpers for this guide. The game UI uses the active row and column values in `zz_bpv_planet_view.gui`.

The copy blocks below include the row values and dependent heights for each preset. They repeat the fixed column values so the full grid shape is visible. The lower grid wraps every three cards. Its scrollable height follows the row reserve and the row height of the preset.

These presets use the current visual spacing values:

```text
@BPV_SECONDARY_ZONE_ENTRY_BOTTOM_PADDING = 2
@BPV_SECONDARY_ZONE_ENTRY_VERTICAL_GAP = 10
@BPV_MAIN_DISTRICTS_VIEWPORT_HEIGHT = 264
@BPV_MAIN_DISTRICTS_SCROLL_TRAILING_PADDING = 0
@BPV_MAIN_TO_LOWER_DISTRICTS_GAP = 10
@BPV_MAIN_DISTRICT_CARD_REQUIRED_BOTTOM_PADDING = 10
@BPV_LOWER_DISTRICT_CARD_INNER_BOTTOM_PADDING = 10
@BPV_LOWER_DISTRICTS_ROW_TRAILING_PADDING = 10
```

### Vanilla preset

Compact layout close to vanilla-scale slot counts.

Target values:

```text
@BPV_CITY_ZONE_BUILDING_SLOT_TARGET_COUNT = 6
@BPV_SECONDARY_ZONE_BUILDING_SLOT_TARGET_COUNT = 3
@BPV_LOWER_DISTRICT_BUILDING_SLOT_TARGET_COUNT = 3
@BPV_SECONDARY_ZONE_ENTRY_COUNT = 2
```

Calculated row values with fixed columns:

```text
City zone:       6 fixed columns, 6 target slots  = 1 row
Secondary zone:  6 fixed columns, 3 target slots  = 1 row with unused horizontal capacity
Lower district:  4 fixed columns, 3 target slots  = 1 row
```

Derived values:

```text
Secondary entry height:          1 * 52 + 2 = 54
Secondary zones required height: 35 + 10 + ((54 + 10) * 2) - 10 = 163
City zone required height:       35 + 10 + 1 * 52 = 97
Main district card height:       264
Main scroll-content height:      264 + 0 = 264

Lower card building requirement: 35 + 20 + 1 * 52 + 10 = 117
Lower district card height:      280
Lower grid row height:           280 + 10 = 290
Lower grid extent:               reserved card rows * 290
```

Values to copy into `zz_bpv_planet_view.gui`:

```text
@BPV_CITY_ZONE_BUILDING_SLOT_COLUMNS = 6
@BPV_CITY_ZONE_BUILDING_SLOT_ROWS = 1

@BPV_SECONDARY_ZONE_ENTRY_COUNT = 2
@BPV_SECONDARY_ZONE_BUILDING_SLOT_COLUMNS = 6
@BPV_SECONDARY_ZONE_BUILDING_SLOT_ROWS = 1

@BPV_LOWER_DISTRICT_BUILDING_SLOT_COLUMNS = 4
@BPV_LOWER_DISTRICT_BUILDING_SLOT_ROWS = 1
@BPV_LOWER_DISTRICT_CARDS_PER_ROW = 3
@BPV_LOWER_DISTRICT_SCROLL_ROWS = 3

@BPV_MAIN_DISTRICTS_VIEWPORT_HEIGHT = 264
@BPV_MAIN_DISTRICT_CARD_HEIGHT = 264
@BPV_MAIN_DISTRICT_MARKER_ROWS = 9
@BPV_MAIN_DISTRICTS_SCROLL_CONTENT_HEIGHT = 264

@BPV_LOWER_DISTRICT_CARD_HEIGHT = 280
@BPV_LOWER_DISTRICT_MARKER_ROWS = 9
@BPV_LOWER_DISTRICTS_GRID_ROW_HEIGHT = 290
```

### Expanded preset

Large but moderate configuration.

Target values:

```text
@BPV_CITY_ZONE_BUILDING_SLOT_TARGET_COUNT = 48
@BPV_SECONDARY_ZONE_BUILDING_SLOT_TARGET_COUNT = 12
@BPV_LOWER_DISTRICT_BUILDING_SLOT_TARGET_COUNT = 12
@BPV_SECONDARY_ZONE_ENTRY_COUNT = 10
```

Calculated row values with fixed columns:

```text
City zone:       6 fixed columns, 48 target slots = 8 rows
Secondary zone:  6 fixed columns, 12 target slots = 2 rows
Lower district:  4 fixed columns, 12 target slots = 3 rows
```

Derived values:

```text
Secondary entry height:          2 * 52 + 2 = 106
Secondary zones required height: 35 + 10 + ((106 + 10) * 10) - 10 = 1195
City zone required height:       35 + 10 + 8 * 52 = 461
Main district card height:       1195
Main scroll-content height:      1195 + 0 = 1195

Lower card building requirement: 35 + 20 + 3 * 52 + 10 = 221
Lower district card height:      280
Lower grid row height:           280 + 10 = 290
Lower grid extent:               reserved card rows * 290
```

Values to copy into `zz_bpv_planet_view.gui`:

```text
@BPV_CITY_ZONE_BUILDING_SLOT_COLUMNS = 6
@BPV_CITY_ZONE_BUILDING_SLOT_ROWS = 8

@BPV_SECONDARY_ZONE_ENTRY_COUNT = 10
@BPV_SECONDARY_ZONE_BUILDING_SLOT_COLUMNS = 6
@BPV_SECONDARY_ZONE_BUILDING_SLOT_ROWS = 2

@BPV_LOWER_DISTRICT_BUILDING_SLOT_COLUMNS = 4
@BPV_LOWER_DISTRICT_BUILDING_SLOT_ROWS = 3
@BPV_LOWER_DISTRICT_CARDS_PER_ROW = 3
@BPV_LOWER_DISTRICT_SCROLL_ROWS = 3

@BPV_MAIN_DISTRICTS_VIEWPORT_HEIGHT = 264
@BPV_MAIN_DISTRICT_CARD_HEIGHT = 1195
@BPV_MAIN_DISTRICT_MARKER_ROWS = 102
@BPV_MAIN_DISTRICTS_SCROLL_CONTENT_HEIGHT = 1195

@BPV_LOWER_DISTRICT_CARD_HEIGHT = 280
@BPV_LOWER_DISTRICT_MARKER_ROWS = 9
@BPV_LOWER_DISTRICTS_GRID_ROW_HEIGHT = 290
```

### Huge preset

Extreme configuration with many secondary zone entries. This preset is useful as a stress-test example and needs careful in-game scrolling checks.

Target values:

```text
@BPV_CITY_ZONE_BUILDING_SLOT_TARGET_COUNT = 120
@BPV_SECONDARY_ZONE_BUILDING_SLOT_TARGET_COUNT = 18
@BPV_LOWER_DISTRICT_BUILDING_SLOT_TARGET_COUNT = 48
@BPV_SECONDARY_ZONE_ENTRY_COUNT = 30
```

Calculated row values with fixed columns:

```text
City zone:       6 fixed columns, 120 target slots = 20 rows
Secondary zone:  6 fixed columns, 18 target slots  = 3 rows
Lower district:  4 fixed columns, 48 target slots  = 12 rows
```

Derived values:

```text
Secondary entry height:          3 * 52 + 2 = 158
Secondary zones required height: 35 + 10 + ((158 + 10) * 30) - 10 = 5075
City zone required height:       35 + 10 + 20 * 52 = 1085
Main district card height:       5075
Main scroll-content height:      5075 + 0 = 5075

Lower card building requirement: 35 + 20 + 12 * 52 + 10 = 689
Lower district card height:      689
Lower grid row height:           689 + 10 = 699
Lower grid extent:               reserved card rows * 699
```

Values to copy into `zz_bpv_planet_view.gui`:

```text
@BPV_CITY_ZONE_BUILDING_SLOT_COLUMNS = 6
@BPV_CITY_ZONE_BUILDING_SLOT_ROWS = 20

@BPV_SECONDARY_ZONE_ENTRY_COUNT = 30
@BPV_SECONDARY_ZONE_BUILDING_SLOT_COLUMNS = 6
@BPV_SECONDARY_ZONE_BUILDING_SLOT_ROWS = 3

@BPV_LOWER_DISTRICT_BUILDING_SLOT_COLUMNS = 4
@BPV_LOWER_DISTRICT_BUILDING_SLOT_ROWS = 12
@BPV_LOWER_DISTRICT_CARDS_PER_ROW = 3
@BPV_LOWER_DISTRICT_SCROLL_ROWS = 3

@BPV_MAIN_DISTRICTS_VIEWPORT_HEIGHT = 264
@BPV_MAIN_DISTRICT_CARD_HEIGHT = 5075
@BPV_MAIN_DISTRICT_MARKER_ROWS = 490
@BPV_MAIN_DISTRICTS_SCROLL_CONTENT_HEIGHT = 5075

@BPV_LOWER_DISTRICT_CARD_HEIGHT = 689
@BPV_LOWER_DISTRICT_MARKER_ROWS = 49
@BPV_LOWER_DISTRICTS_GRID_ROW_HEIGHT = 699
```

## Configuration workflow

When changing the layout, use this order:

1. Choose the slot size.
2. Choose how many building slots each zone should show.
3. Keep the safe column counts fixed unless you are redesigning the horizontal UI.
4. Calculate how many rows each zone needs.
5. Update the active row values and secondary zone entry count in `zz_bpv_planet_view.gui`.
6. Recalculate the card heights, marker row counts, main scroll-content height and lower row pitch.
7. Test the layout in game at the target resolutions and UI scales.

The `.gui` file supports simple arithmetic, but it does not provide a practical way to express every required layout decision. Values that depend on manual row counting, largest-required-height selection, or incomplete final rows must be recalculated by hand.

## Active user-tuned grid values

These are the first values to change for most slot-count presets:

```text
@BPV_BUILDING_SLOT_SIZE

@BPV_CITY_ZONE_BUILDING_SLOT_ROWS

@BPV_SECONDARY_ZONE_ENTRY_COUNT
@BPV_SECONDARY_ZONE_BUILDING_SLOT_ROWS

@BPV_LOWER_DISTRICT_BUILDING_SLOT_ROWS
@BPV_LOWER_DISTRICT_CARDS_PER_ROW
```

These are the first values to change for visual spacing presets:

```text
@BPV_SECONDARY_ZONE_ENTRY_BOTTOM_PADDING
@BPV_SECONDARY_ZONE_ENTRY_VERTICAL_GAP
@BPV_MAIN_DISTRICTS_VIEWPORT_HEIGHT
@BPV_MAIN_TO_LOWER_DISTRICTS_GAP
```

The remaining padding values are calculation helpers in this guide. If you change them, update the derived active heights in the `.gui` file.

These column values are active GUI values, but they are also layout-safe constants for this framework:

```text
@BPV_CITY_ZONE_BUILDING_SLOT_COLUMNS = 6
@BPV_SECONDARY_ZONE_BUILDING_SLOT_COLUMNS = 6
@BPV_LOWER_DISTRICT_BUILDING_SLOT_COLUMNS = 4
```

Do not increase them for normal configuration. Increase row values instead.

Do not change only the target slot count. The GUI uses columns and rows. If you want 48 slots in 6 fixed columns, write 8 rows. If you want 49 slots in 6 fixed columns, write 9 rows, because the incomplete final row still needs screen space.

## Manual calculation guide

The worked values in this section use `S05_G024_MS012_R020_default`. To calculate another profile, substitute its S, G, MS and R values.

### Building grid width

For every zone, grid width is:

```text
number of columns * slot size
```

Current examples:

```text
City zone grid width:       6 * 52 = 312
Secondary zone grid width:  6 * 52 = 312
Lower district grid width:  4 * 52 = 208
```

### Building grid height

For every zone, grid height is:

```text
number of rows * slot size
```

Current examples:

```text
City zone grid height:       4 * 52 = 208
Secondary zone grid height:  2 * 52 = 104
Lower district grid height:  5 * 52 = 260
```

### How to calculate row count from slot count

Divide the number of slots by the fixed number of columns for that zone.

If the result is exact, use that number of rows.

If there is anything left over, add one more row.

Examples:

```text
48 slots / 6 columns = 8 rows
49 slots / 6 columns = 8 full rows plus 1 remaining slot, so use 9 rows
50 slots / 6 columns = 8 full rows plus 2 remaining slots, so use 9 rows
20 slots / 4 columns = 5 rows
60 slots / 4 columns = 15 rows
```

### Secondary zone entry height

A secondary zone entry must be tall enough for its building grid plus bottom padding:

```text
secondary entry height = secondary zone rows * slot size + secondary entry bottom padding
```

Current value:

```text
2 * 52 + 2 = 106
```

This value is currently used directly in `zone_entry` as:

```text
size = { width = @[ BPV_SECONDARY_ZONE_ENTRY_BASE_WIDTH + BPV_VIEW_EXTRA_WIDTH ] height = @[ BPV_SECONDARY_ZONE_BUILDING_SLOT_ROWS * BPV_BUILDING_SLOT_SIZE + BPV_SECONDARY_ZONE_ENTRY_BOTTOM_PADDING ] }
```

### Secondary zones list height inside the main district card

For the list of secondary zone entries plus the trailing space after the last entry:

```text
secondary zones required height = top position + trailing space after the list + ((entry height + vertical gap) * number of entries) - final unused gap
```

The current layout uses the same value for the vertical gap between entries and the trailing space after the list.

Current value:

```text
35 + 10 + ((106 + 10) * 5) - 10 = 615
```

The final unused gap is subtracted because the last entry does not need a gap after it.

### City zone required height

The city zone area must be tall enough for its building grid:

```text
city required height = top position + bottom padding + city zone rows * slot size
```

Current value:

```text
35 + 10 + 4 * 52 = 253
```

### Main district card height

The main district card must be tall enough for all of these:

```text
minimum main card height
city zone required height
secondary zones list height
```

Use the largest of those values.

Current values:

```text
minimum main card height:        264
city zone required height:       253
secondary zones required height: 615

main district card height:       615
```

Then update:

```text
@BPV_MAIN_DISTRICT_CARD_HEIGHT
@BPV_MAIN_DISTRICT_MARKER_ROWS
```

### Main districts scroll-content height

The main districts scroll content must be at least the main district card height plus trailing scroll padding.

Current value:

```text
615 + 0 = 615
```

Then update:

```text
@BPV_MAIN_DISTRICTS_SCROLL_CONTENT_HEIGHT
```

### Main districts viewport and gap

Current visible height of the upper scroll viewport:

```text
@BPV_MAIN_DISTRICTS_VIEWPORT_HEIGHT = 264
```

Current gap between the upper and lower scroll windows:

```text
@BPV_MAIN_TO_LOWER_DISTRICTS_GAP = 10
```

The lower scroll window starts at:

```text
264 + 10 = 274
```

This matches the previous lower-window start position, so the larger upper viewport does not push the lower viewport down.

### Lower district card height

The lower district card must be tall enough for all of these:

```text
minimum lower card height
lower district top row + header offset + lower building grid height + inner bottom padding
```

Current values:

```text
minimum lower card height: 190 + 9 marker rows * 10 = 280
building grid requirement: 35 + 20 + 5 * 52 + 10 = 325

lower district card height: 325
full marker rows: floor((325 - 190) / 10) = 13
```

Then update:

```text
@BPV_LOWER_DISTRICT_CARD_HEIGHT
@BPV_LOWER_DISTRICT_MARKER_ROWS
```

The lower card has a 114-unit information column and a right-anchored 216-unit building frame. The shared 5-unit inset separates them and sets the edge margins. The four building buttons start at X = 129, 181, 233 and 285. Five markers at pitch 22 are centered with the icon and counter at X = 62. Each card uses five markers per row. Set `@BPV_LOWER_DISTRICT_MARKER_ROWS` to `floor((lower card height − 190) / 10)`. The same formula uses Y = 170 for `@BPV_MAIN_DISTRICT_MARKER_ROWS`. Card widths share the 1060-unit district area. After subtracting the 5-unit left inset, 14-unit right reserve and two 3-unit gaps, each lower card is 345 units wide.

### Lower district grid row height

One lower district grid row is the lower district card plus trailing row padding.

Current value:

```text
325 + 10 = 335
```

Then update:

```text
@BPV_LOWER_DISTRICTS_GRID_ROW_HEIGHT
```

### Lower districts scroll-content height

The native `districts_grid_window` owns the scrollbar and contains `districts_grid_box` directly. The grid starts 5 units below the viewport edge. All profiles reserve three rows for up to nine types. For a larger set, increase `@BPV_LOWER_DISTRICT_SCROLL_ROWS` to at least the number of rows required on the busiest planet. A smaller set can leave empty space below the last card.

```text
number of card rows = ceil(displayed district types / cards per row)
row pitch = lower district card height + trailing padding
grid content height = BPV_LOWER_DISTRICT_SCROLL_ROWS * row pitch
default grid content height = 3 * 335 = 1005
```

### Lower districts viewport height

Current value:

```text
@BPV_LOWER_DISTRICTS_VIEWPORT_HEIGHT = 284
```

The 284-unit setting comes from earlier in-game testing. The viewport uses 244 when scaled height is at least 1440 and scaled width is below 2560. With the 22-unit header increase, the window in this layout is 1022 units tall.

### Current visual spacing values

Current active visual spacing values:

```text
@BPV_SECONDARY_ZONE_ENTRY_BOTTOM_PADDING = 2
@BPV_SECONDARY_ZONE_ENTRY_VERTICAL_GAP = 10
@BPV_MAIN_DISTRICTS_VIEWPORT_HEIGHT = 264
@BPV_MAIN_TO_LOWER_DISTRICTS_GAP = 10
```

Current calculation-helper padding values:

```text
@BPV_MAIN_DISTRICT_CARD_REQUIRED_BOTTOM_PADDING = 10
@BPV_MAIN_DISTRICTS_SCROLL_TRAILING_PADDING = 0
@BPV_LOWER_DISTRICT_CARD_INNER_BOTTOM_PADDING = 10
@BPV_LOWER_DISTRICTS_ROW_TRAILING_PADDING = 10
```

### Construction queue height

The queue starts below the resource panel. With the default settings, the top edge is at 477 and the bottom edge is 10 units above the window bottom. The header uses 40 units and the list has a 4-unit inset at each end.

| Window height | Queue panel height | List height |
|---:|---:|---:|
| 962 | 475 | 427 |
| 1022 | 535 | 487 |
| 1062 | 575 | 527 |

## What to recalculate when changing common values

### If you change slot size

Recheck all grid widths, grid heights, card heights, and scroll-content heights.

### If you change city zone rows

Recheck:

```text
@BPV_MAIN_DISTRICT_CARD_HEIGHT
@BPV_MAIN_DISTRICT_MARKER_ROWS
@BPV_MAIN_DISTRICTS_SCROLL_CONTENT_HEIGHT
```

### If you change secondary zone rows

Recheck:

```text
@BPV_MAIN_DISTRICT_CARD_HEIGHT
@BPV_MAIN_DISTRICT_MARKER_ROWS
@BPV_MAIN_DISTRICTS_SCROLL_CONTENT_HEIGHT
```

### If you change secondary zone entry count

Recheck:

```text
@BPV_MAIN_DISTRICT_CARD_HEIGHT
@BPV_MAIN_DISTRICT_MARKER_ROWS
@BPV_MAIN_DISTRICTS_SCROLL_CONTENT_HEIGHT
```

### If you change lower district rows

Recheck:

```text
@BPV_LOWER_DISTRICT_CARD_HEIGHT
@BPV_LOWER_DISTRICT_MARKER_ROWS
@BPV_LOWER_DISTRICTS_GRID_ROW_HEIGHT
```

### If you change any column count

Do this only when intentionally redesigning the horizontal layout.

Column changes require checking frame widths, grid X offsets, secondary zone entry width, lower district card width, lower district grid box width, and possible overlap with neighbouring Planet View UI blocks.

Normal presets should not change column counts.

### If you change lower district cards per row

Card width and pitch follow the available width, the side insets and `@BPV_LOWER_CARD_GAP`. Check that the row still fits the marker lane and lower building grid in every card. The shipped profiles use three cards per row.

### If you change visual padding or viewport spacing

Recheck:

```text
@BPV_MAIN_DISTRICT_CARD_HEIGHT
@BPV_MAIN_DISTRICT_MARKER_ROWS
@BPV_MAIN_DISTRICTS_SCROLL_CONTENT_HEIGHT
@BPV_LOWER_DISTRICT_CARD_HEIGHT
@BPV_LOWER_DISTRICT_MARKER_ROWS
@BPV_LOWER_DISTRICTS_GRID_ROW_HEIGHT
```

If you change `@BPV_MAIN_DISTRICTS_VIEWPORT_HEIGHT` or `@BPV_MAIN_TO_LOWER_DISTRICTS_GAP`, also verify the lower scroll window start position:

```text
@BPV_MAIN_DISTRICTS_VIEWPORT_HEIGHT + @BPV_MAIN_TO_LOWER_DISTRICTS_GAP
```

## Testing checklist

Recommended minimum testing before publishing a preset:

### Resolutions and UI scale

```text
1920x1080, UI scale 1.0
2560x1440, UI scale 1.0
2560x1440, increased UI scale
3840x2160, high UI scale if available
```

### Planet and colony types

```text
normal colony
capital world
habitat
ring world
ecumenopolis
hive or machine world if relevant
modded planet type with many districts or zones
```

### UI states

```text
empty build queue
long build queue
locked slots
many visible slots
planetary resources visible
unemployment / job state visible
scrolling main district area
scrolling lower district area
```

### Regression checks after UOD updates

After UI Overhaul Dynamic updates, compare the new UOD `planet_view.gui` against this mod and check at least these GUI types:

```text
planet_view
planet_district_entry_width_1
planet_district_entry_width_2
zone_entry
```

Then repeat the testing checklist above.


## PIF gameplay preset compatibility

The 500 visual profiles match the four preset categories in PIF_MZBS 2.1.0. Choose your combination of secondary zone count (S), government capacity (G), main secondary capacity (MS) and resource capacity (R). Copy that profile's `interface` directory into the CZRM root, replace `zz_bpv_planet_view.gui` and restart Stellaris. Restoring the default uses the same steps with `S05_G024_MS012_R020_default`. [All 500 profiles and dimensions](PIF_PRESET_INDEX_EN.md)

| R | Building rows | Lower card height | Card pitch | Marker rows | Scroll grid height |
|---:|---:|---:|---:|---:|---:|
| 4 | 1 | 280 | 290 | 9 | 870 |
| 8 | 2 | 280 | 290 | 9 | 870 |
| 20 | 5 | 325 | 335 | 13 | 1005 |
| 40 | 10 | 585 | 595 | 39 | 1785 |
| 60 | 15 | 845 | 855 | 65 | 2565 |

For an in-game check, use matching MZBS and CZRM profiles. Select building slot 20 with R020 and slot 60 with R060, scroll to the last lower card on a colony with seven or more district types, and open the fifth specialization on the default profile.

## Credits

Built as a configurable submod for UI Overhaul Dynamic.

Derived from / inspired by BPV Reborn - Zone Double Row Mode, then reworked into a configurable zone rows framework.
