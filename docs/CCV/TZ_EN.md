# Customizable Colony View specification

## Contents

- [Vertical specialization list and window height](#vertical-specialization-list-and-window-height)
- [Widening the colony window by 150 px](#widening-the-colony-window-by-150-px)
- [Matching MZBS presets](#matching-mzbs-presets)
- [Specialization autosizing trial](#specialization-autosizing-trial)
- [Zone frame height](#zone-frame-height)
- [Building columns in the main district](#building-columns-in-the-main-district)
- [District card spacing](#district-card-spacing)
- [Two district areas](#two-district-areas)
- [Return to UI Overhaul Dynamic](#return-to-ui-overhaul-dynamic)
- [Purpose and scope of this stage](#purpose-and-scope-of-this-stage)
- [First release settings](#first-release-settings)
- [Parent window and previous BPV layout](#parent-window-and-previous-bpv-layout)
- [Colony overview layout](#colony-overview-layout)
- [CCV tab controls and colony data](#ccv-tab-controls-and-colony-data)
- [Selected district strip design](#selected-district-strip-design)
- [District cards and buildings](#district-cards-and-buildings)
- [Scrolling and UI scale](#scrolling-and-ui-scale)
- [Window states](#window-states)
- [Layout acceptance](#layout-acceptance)
- [Deferred decisions](#deferred-decisions)

## Vertical specialization list and window height

**Approved for 0.0.23.** All specialization slots in the right half of a wide district card form one vertical column in game order, including assigned, empty and locked slots. Both wide cards directly own the native `zones_grid_box`. Set the row width to the available specialization space and fill left to right with one slot per row, as in the main card of BPV Reborn Double Row. The main district content, background, highlight and district button fit within the district workspace. The construction queue receives its own clicks.

The fourth MZBS setting selects the number of secondary zones (3, 5, 10, 20 or 30). Building grids use six cells per row, a two-unit gap between building rows and a three-unit gap between specializations. For N zones of frame height H, the list height is `N × H + (N − 1) × 3`. In the default 5 / 24 / 12 / 24 preset the five 102-unit frames start at Y = 35, 140, 245, 350 and 455 relative to the district content. The list is 522 units tall and ends at Y = 557. Scrolling down reaches the final frame, its selection button and its last building row. The content height also accommodates the visible government zone and the controls at the bottom of the card.

Increase the entire window height by 40 logical GUI pixels while keeping its top edge fixed. The three window sizes become 1370 × 980, 1370 × 1040 and 1370 × 1080. Compensate the position in the bottom-anchored layout. The bottom tabs move down 40 units. The two district viewports each gain 20 units under the existing 50/50 split. Retain the width and horizontal margins from 0.0.22.

Static checks cover the top and bottom edges at each resolution branch, card width, single-column placement, frame bounds and reachability of the last slot for every MZBS preset. On Unity, scroll from Archives to the fifth slot, open the picker for each of the three empty slots and click the sixth building cell in a row. The construction queue remains visible and clickable. The full hit areas of the bottom tabs remain accessible.

## Widening the colony window by 150 px

**Approved for 0.0.22.** The red arrow in the screenshot spans the colony window up to its right edge. The blue arrow spans the left workspace up to the colony information column. Both widths increase by the same 150 logical GUI pixels, measured from the existing left edge.

| Element | 0.0.21 | 0.0.22 |
|---|---:|---:|
| Colony window `planet_view` | 1220 | 1370 |
| Left workspace `summary_window` | 900 | 1050 |
| District area background | 880 | 1030 |
| Visible card area between two 5-unit margins | 870 | 1020 |
| Standard card in a lower row of three | 287 | 337 |
| Colony panorama window | 890 | 1040 |

Define the increase once in the CCV settings. Align the panorama and frame, stats strip, district header, both district areas and the bottom tab strip with the wider workspace. Move the 310-unit colony information, output and queue panels and the separate 450-unit District Details panel 150 units to the right with their anchors.

The split gives 75 units to each half of the main card. The specialization boundary moves from 424 to 499, allowing longer titles to use part of the new space. Each of the three standard cards in the lower row gains 50 units. Frames and hit areas follow the card bounds. This change uses the current heights and MZBS row settings. Building cells are 50 units wide with six per row. Built district markers measure 20 × 8 on a 24 × 10 pitch.

Verify the width increase in every resolution branch, both edges of the information column and the alignment of the three lower cards. In game, check a planet and an ark, switch tabs, open District Details, inspect long labels and click the sixth building cell.

## Matching MZBS presets

**Approved for 0.0.20.** One CCV layout file should cover all 500 MZBS combinations. The player selects four numeric values at the top of the GUI using the tables below. They control geometry. The game supplies the available zones and buildings. The release guide should include these tables with the defaults highlighted. [MZBS preset groups](../../PIF_MZBS/README_PRESETS_EN.md) Starting in 0.0.23 the fourth setting specifies the number of secondary zones. [Dimensions and anchors](TZ_EN.md#vertical-specialization-list-and-window-height)

The three building capacity groups determine the number of six-building rows. Read the two right-hand columns of each row in the same order.

| MZBS group | CCV variable | MZBS capacity | Variable value in rows |
|---|---|---|---|
| Government zone | `@CCV_GOVERNMENT_BUILDING_ROWS` | 12, **24**, 48, 96, 120 | 2, **4**, 8, 16, 20 |
| Main district specialization | `@CCV_SPECIALIZATION_ROWS` | 6, **12**, 18, 24 | 1, **2**, 3, 4 |
| Resource or specialized zone | `@CCV_RESOURCE_BUILDING_ROWS` | 6, 12, 18, **24**, 48 | 1, 2, 3, **4**, 8 |

For government and resource zones, the row count sets the full height of the building grid content. The visible building viewports have their own heights and vertical scrolling. A 120-slot government zone needs 20 content rows, for example, with four initially visible. For a specialization, the row count also selects one of the existing frame heights of 50, 102, 154 or 206. Empty and assigned specializations occupy the same frame. The gap between building rows is 2.

The fourth variable, `@CCV_SPECIALIZATION_COLUMNS`, sets the full list width in columns. Find the row for one specialization's building capacity and the column for the MZBS secondary zone count. The government zone is counted separately.

| Buildings per specialization | Frame height | Zones per column | 3 zones | 5 zones | 10 zones | 20 zones | 30 zones |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 6 | 50 | 3 | 1 | 2 | 4 | 7 | 10 |
| **12** | **102** | **2** | 2 | **3** | 5 | 10 | 15 |
| 18 | 154 | 1 | 3 | 5 | 10 | 20 | 30 |
| 24 | 206 | 1 | 3 | 5 | 10 | 20 | 30 |

This table assumes a 288-unit card with 207 units between the grid origin and the counter and a 3-unit gap between neighboring zone frames. Four 50-unit frames with three gaps need 209 units, so the first frame height fits three zones per column. If the geometry changes, zones per column is the floor of `(available height + gap) / (frame height + gap)`. Divide the secondary zone count by zones per column and round up to obtain the column count.

For the default **5 / 24 / 12 / 24** preset, use 4 government rows, 2 specialization rows, 4 resource rows and 3 specialization columns. The visible specialization area is 446 units wide and the full grid width is 1338. Each column keeps a 446-unit pitch regardless of the count. Horizontal scrolling must reach the last column on both wide card templates. The upper and lower district viewports retain their 50/50 split.

During implementation, declare integer literals at the top of the GUI and calculate element sizes in widget properties. Check all 500 combinations against the MZBS preset directories, the last frame position, counter bounds and reachability of the last cell in each grid. In game, open the specialization picker for the empty fifth slot with the default preset. With the maximum preset, check slot 30, government building cell 120 and resource building cell 48 when available.

## Specialization autosizing trial

In 0.0.17, test whether a native six-column building grid can resize its immediate parent `zone_entry` using `resizeparent` on a city specialization. Set the gap between building rows to two units. The selection frame and info button should follow the zone height. Let the wide cards measure `zones_grid_box` entries, place two specializations per column and check the position of the second one. Allow 207 units between the grid origin and the counter so two 12-slot zones are observable.

Compare a specialization with up to six displayed slots to one with seven or more. The expected heights are 50 for 1–6 slots and 102 for 7–12. Check an empty specialization, the highlight and click on slot seven, next-entry overlap and horizontal access to the third specialization. Static checks cover declared geometry. Parent resizing, runtime placement and clicks require an in-game check with PIF MZBS.

**0.0.17 playtest on Unity with PIF MZBS.** Buildings wrapped onto a second row. In the right column, icons, labels and the available-specialization control from multiple zones occupied the same position. Both outer `zones_grid_box` grids in this build omit `slotSize`. With that declaration, the game failed to space the `zone_entry` elements apart. The screenshot does not establish the height of an individual gold frame or which zone receives a click on slot seven.

## Zone frame height

**Approved for 0.0.18.** Add four named zone frame heights. A native building button occupies 50 × 50 GUI units. The vertical gap between adjacent building rows is controlled by `@CCV_BUILDING_ROW_GAP` and defaults to 2. For N rows, the frame height is `N × 50 + (N − 1) × gap`.

**Correction for 0.0.19.** Declare 50, 102, 154 and 206 as integer literals at the top of the file. When changing the row gap, recalculate the values with the formula above. Limit the correction to the height declarations.

| Variable | Visible rows | Height with a gap of 2 |
|---|---:|---:|
| `@CCV_ZONE_HEIGHT_1_ROW` | 1 | 50 |
| `@CCV_ZONE_HEIGHT_2_ROWS` | 2 | 102 |
| `@CCV_ZONE_HEIGHT_3_ROWS` | 3 | 154 |
| `@CCV_ZONE_HEIGHT_4_ROWS` | 4 | 206 |

The default CCV layout accommodates the standard PIF MZBS preset. It shows four visible rows on the left (24 primary zone buildings) and two in each specialization on the right (12 buildings). CCV selects these heights in its layout. The game supplies the building slots and their contents. An available specialization occupies the same space in the grid as an assigned one. The background, gold selection frame, info button and building viewport share the selected height. Excess rows are accessible by scrolling inside the viewport. All district building grids fit six slots horizontally with a gap of two between rows.

Set both dimensions of `zones_grid_box.slotSize` in both wide cards. The horizontal pitch equals the specialization entry width (446 at current settings). The vertical pitch equals the frame height plus three, giving 105 for a 102-unit frame. There are 207 units above the counter. Two frames and one gap fit exactly within `102 + 3 + 102 = 207`. When calculating the number of zones per column, count only gaps between entries. With five specializations, the first two start at Y=35 and Y=140 relative to the card. The third starts the next column and the fifth starts another. Horizontal scrolling must reach the last column.

With four rows selected, the wide card must fit 206 units between the top of the zone and the footer. With the current offsets of 35 and 46 the minimum card height is 287. The two district viewports retain their 50/50 split and allow a taller card to scroll within its own viewport.

Check all four sizes, agreement between the frame heights and the configured gap, disjoint frame bounds and placement of an available fifth specialization. In the game, open slots 7 and 12 in each of two neighboring specializations, slot 24 on the left and the available specialization in the last column. Check the frame of a partially filled zone on a standard colony.

## Building columns in the main district

**Approved for 0.0.15.** In the 870-unit main card, place the district portrait and primary zone buildings on the left and the specializations with their own buildings on the right. Move the start of the right column from 268 to 424 units from the left frame edge. Use the 5-unit `@CCV_DISTRICT_CARD_GAP` between the columns. Keep the native district and zone data.

The native `planet_building_entry/open_building_button` is 50 × 50. Both building grids use a horizontal pitch of 52. Six complete buttons require 310 units and seven require 362. A split at 435 with the existing offsets to the first buttons fits six on the left and five on the right with the scrollbars accounted for.

| Coordinates within the frame | Primary zone | One specialization |
|---|---:|---:|
| First button X | 92 | 544 |
| Right edge available to buttons, excluding the scrollbar | 403 | 854 |
| Usable width | 311 | 310 |
| Capacity per row | 6 | 6 |

The portrait ends at 87. Reserve 16 units after the left grid for the native scrollbar and 5 more before the right column. Within a specialization row, the icon and title take the first 120 units, down from 136. With the text starting at 34 and a 2-unit gap before the buttons, the title width becomes 84, down from 100. Reserve the final 16 units of the card for the area scrollbar. Each grid displays the buildings supplied by the game for its own zone.

All building grids in wide and compact district cards use six slots per row. The seventh slot starts the next row of its own zone. On compact cards, horizontal scrolling gives access to the rightmost slots. Long specialization titles truncate within the label area.

The `zone_entry` row template is shared with other cards. Check full and partial rows, opening the sixth building on each side, long Russian titles, visible scrollbars and access to subsequent buildings when a zone has more slots. Verify dimensions and hit areas on standard lower cards and narrow variants. [Current layout](../../CCV/interface/planet_view.gui)

## District card spacing

**Approved for 0.0.14.** Introduce `@CCV_DISTRICT_CARD_GAP = 5` in GUI units. In both areas this setting controls the left, right, top and bottom insets between the area background and the card frames. It also controls the gap between adjacent frames in a row and between rows. Count each gap between neighbours once. The outer gaps use `@CCV_DISTRICT_GAP = 10`. The two viewports divide the height equally.

The main card spans the inner width of its area. On an 880-unit background, its frame starts at 5 and ends at 875. The card background, highlight and hit area stretch together. In a full lower row, three standard cards share the inner width after subtracting two gaps. A partial row starts on the left using the same column pitch. Wide additional districts occupy the adjacent slots assigned by the game.

In a 263-unit viewport, one standard row measures 253 units between its frame edges after the two 5-unit insets. Taller cards and further rows scroll within their half. The top and bottom insets stay visible as the contents scroll.

Acceptance checks cover the frame coordinates on a standard colony, the gap before a fourth card on the next row, alignment of the stretched frame with its highlight and hit area, and access to actions while the scrollbar is visible. On a different colony type, check wide additional districts and the native panels that can appear beside the main district.

## Two district areas

**Approved for 0.0.13.** On the Infrastructure tab, the two district viewports each take half the space between the Districts and Buildings header and the top edge of the bottom tabs after subtracting three gaps. Each background spans the width of the header. The `@CCV_DISTRICT_GAP = 10` setting controls the gap below the header, the gap between viewports and the gap above the tabs. At a scaled resolution of 1920 × 1200, each viewport is (556 − 3 × 10) / 2 = 263 units high.

The native `main_districts_grid_box` places the main districts in the upper area. The lower `districts_grid_box` places additional districts from left to right, three standard cards per row. The fourth starts the second row and the seventh starts the third. The game supplies the districts and the slots occupied by wider cards.

Each viewport scrolls vertically on overflow. The independent `@CCV_DISTRICT_CARD_HEIGHT` setting defaults to 263. Taller cards and further rows extend downward. Scrolling one viewport preserves the other viewport’s position and both viewport boundaries. Each card’s counter and markers follow its bottom edge.

In game, verify all three gaps, the foot of a tall card, the fourth card wrapping and independent scrolling. Check details, specializations and construction from both areas.

## Return to UI Overhaul Dynamic

**Approved for 0.0.12.** This build uses the installed UI Overhaul Dynamic `interface/planet_view.gui` (Workshop `1623423360`) as its baseline. The scope of this iteration follows. Subsequent sections describe the previous prototype.

1. Keep the CCV Districts and Buildings header at 60 units high. Center the title and counter vertically. On the right, the native grid fits 50 columns of 5 markers, up to 250 in total. Fill each column from top to bottom, starting on the right. Place the parent mod’s district layout directly below, allowing room for the taller header.
2. Arrange the right column from top to bottom as colony information, automatic designation, the combined production and deficit panel, then the construction queue. Align the left and right edges of all four panels to the parent colony information panel, which is 310 units wide. Preserve live resource values and access to the queue.
3. Use the UI Overhaul Dynamic layout throughout the rest of the window, including district cards, specializations, buildings, scrolling and the separate district details window. Remove the prototype’s CCV district prompt and experimental tabs.

**Verification.** Compare the resulting GUI with the installed parent file. Check the 50 × 5 grid geometry, clearance above the native cards and right column alignment at the supported window heights. In game, open a district and its specializations, inspect resource values and check the construction queue with an order in it.

## Purpose and scope of this stage

**Approved specification for an ordinary colony.** On the Infrastructure tab, selecting a district type displays its entire panel. The first redesign stage covers a colony with the four ordinary district types. Colony production and deficit appear in the construction queue column. Layout settings are configured before launching the game.

Customizable Colony View for UI Overhaul Dynamic (`CCV`) is a standalone add-on for UI Overhaul Dynamic targeting Stellaris `v4.6.1` (25d2). The player should be able to see which specializations and buildings belong to a district and reach the parent window's actions even on a colony with many zones. The mod folder and the prefix for its own identifiers are both `CCV`. CCV controls presentation. The game and gameplay mods determine which districts, specializations and buildings are available. PIF and MZBS `2.0.0` provide an expanded-colony test case. An ordinary colony requires only CCV and UI Overhaul Dynamic. [CCV descriptor](../../CCV/descriptor.mod)

## First release settings

Ship one colony overview layout. Place a labelled block of `@CCV_…` GUI variables at the top of its file in `CCV/interface/`. The user edits the settings in one place and restarts the game. The Colony overview layout section specifies the district tabs and their behaviour.

The settings cover building columns, cell size and spacing, space for secondary zones, and grid capacities for government, urban specializations and specialized districts. Derive the grid dimensions, row pitch, scrollable extent and click areas from the same inputs. The first release defaults to 6 columns and the MZBS 5/24/12/24 profile. The game and installed gameplay mods determine how many zones and buildings are actually available.

Test the same colony with 6 and then 8 columns. Twelve slots should occupy rows of 6+6 and 8+4 respectively. The last slot must remain reachable and open the same building in both cases. Also test the 30/120/24/48 profile and an ordinary colony without MZBS.

## Parent window and previous BPV layout

The reference is the installed **UI Overhaul Dynamic**, Workshop item `1623423360`, with descriptor compatibility `v4.6.*`. The inspected `interface/planet_view.gui` has SHA-256 `b6021ad1b61a0b8b5f160b6a68edb1bbb3ba62b3358cf2f11c7a04523cafc9e1`. Its `planet_view` contains the header, tab contents and sidebar. The overview is `summary_window` and the sidebar is `side_bar_window`. The parent defines separate planet and arkship portraits, and separate colony and ship queues. [Parent mod](https://steamcommunity.com/sharedfiles/filedetails/?id=1623423360)

| Observation | Implication for CCV |
|---|---|
| The previous BPV window lacks 70 distinct element names from the current `planet_view`, including arkship, decision, faction and ideology controls. | Build the new layout on the parent window. Preserve the name, type, context, action and tooltip of stock controls. Change their positions and sizes where the agreed layout requires it. |
| BPV and the parent use the same sets of element names in three card or entry types — `planet_district_entry_width_1`, `planet_district_entry_width_2` and `zone_entry`. Their geometry differs. | Check the shared zone entry wherever a card uses it. In particular, the parent `planet_district_entry_width_3` allocates 295 units of width per zone entry. BPV's `zone_entry` occupies 450. |
| The parent allows scroll content for 12 lower district rows at 182 units per row. BPV allocates one lower card row. | Calculate the scrollable extent separately from the height visible on screen. |

The previous BPV layout provides reference dimensions and behavior. The figures above describe the inspected files. [BPV layout](../../BPVR_CZRM/interface/zz_bpv_planet_view.gui)

## Colony overview layout

The Districts and Buildings header contains the title, district markers and the numeric counter. The grid to the right of the title holds up to 250 markers in 50 columns and 5 rows. Each column fills from top to bottom, starting on the right.

A prompt sits directly below Districts and Buildings (`districts_header_bg`), followed by the district tabs. An ordinary colony has four main tabs.

| Left to right | Tab | Label key | Panel contents |
|---|---|---|---|
| 1 | City Districts | `district_city_plural` | The complete city district, including district controls, the government zone, all secondary zones and their buildings |
| 2 | Generator Districts | `district_generator_plural` | The generator district, its controls, specializations and buildings |
| 3 | Mining Districts | `district_mining_plural` | The mining district, its controls, specializations and buildings |
| 4 | Agriculture Districts | `district_farming_plural` | The agriculture district, its controls, specializations and buildings |

A single click on a label selects and highlights that tab. The selected district panel fills the district area across its width and from the district tab row down to the stock tabs at the bottom of the window. Exactly one panel is visible at a time. For example, switching from City Districts to Mining Districts replaces the entire panel with mining district information, zones and buildings. Selection is direct, without horizontal scrolling or intermediate positions.

**District tab labels.** A district tab keeps its base district label when the specialization changes, including when a zone sets `swap_type`. The tab contents show the specialization name and its buildings.

In build 0.0.9 the native cards in `main_districts_grid_box` and `districts_grid_box` serve as the tab row. The next implementation requires four independent CCV controls.

On a colony with additional district types, up to four extra tabs follow the four base positions. A tab appears if the colony has at least one district of that type or the game allows construction of the first one. Visible tabs are contiguous. If the selected additional type disappears, the main district tab opens.

The design notes record the habitat and arkship district mappings and the earlier tab order. Their window layouts are considered separately after the ordinary colony test. [Special colonies](DESIGN_NOTES_EN.md#habitat-and-arkship-in-the-earlier-layout)

**Construction queue column.** The inhabited colony overview shows colony information followed by colony designation (including automatic designation), colony production and deficit, and the construction queue. In the parent layout the anchors are `designation_button_container` and `summary_build_queue_window`. Move the inhabited colony’s `planetary_resources` block between them. When the district tab changes, the summary and queue still refer to the whole colony. The construction selection sidebar `side_bar_window` and the arkship ship queue retain their parent functions.

## CCV tab controls and colony data

**Proposed specification change.** Each of the four CCV buttons maps to a district type from the table above. Clicking a button selects that type for the open colony. The native card supplies the reference for validation. Resizing a card, placing a button over a card or scraping its displayed text does not implement independent selection.

**Reading the built count.** The game provides `effectButtonType`. When a planet is selected, its button effect receives the planet as `This` and the player country as `From`. In the vanilla file `common/scripted_effects/federations_event_effects.txt`, `shattered_ring_world_conversion_effect` reads the built count through `export_trigger_value_to_variable` with `trigger = num_districts` and `parameters = { type = $DISTRICT$ }`. CCV needs only the count query. The selected button supplies the type. When a specialization specifies a `swap_type`, verify which key the game counts for the selected tab.

**Maximum.** In `common/colony_types/00_colony_types.txt` the game queries `num_districts` and `num_free_districts` separately for `district_generator`. The second query returns free slots. The source for the denominator on the native card is still open. Validate it against the card on the same save for a city district and a deposit-limited district, with capacity occupied by other district types, queued construction and a blocker. Until the source is established, diagnostics label the built and free counts separately. The gameplay limit and the display limit of 250 markers are independent.

**One strip.** CCV owns the selection. The strip shows counts for the open colony and the selected type's `GFX_district_*_big` sprite. It is hidden before selection. Opening a different colony must not show the previous colony's counts. Check selection while paused, direct tab switching and the displayed count after construction finishes. Acceptance also requires District Details to match the selected tab and Esc to retain its current behavior. The 4.6.1 effect documentation lists no command to open native District Details for a given type. Verify that behavior independently when implementing the new controls.

## Selected district strip design

**Four-card stacking playtest.** On an ordinary colony one row of native buttons selects City, Generator, Mining and Agriculture districts. The native counters and marker grids share a single area with the same left edge below the row. Check whether clicking brings both the corresponding card and its parent grid to the front, including the return trip between City and Agriculture. All four labels must stay visible and clickable. Details and specializations must follow selection. Record strip visibility before selection and after the first Esc separately.

**Stacking test result.** In the 0.0.10 screenshot City is selected. Its name and specializations are visible below four side-by-side district backgrounds. The selected district counter and markers are absent. The Stellaris 4.6.1 error log for this run has no entries for the planet window, district button or marker grid. The layout check’s `100%%` calculation did not predict the rendered result.

**Agreed layout.** A narrow strip between the main header and the district tabs displays only “Select a district”, centered. It stays visible after selection. One full-width strip appears below the tabs when the player selects a district. Switching tabs updates its district, counter and markers together. Before selection the player sees the prompt and tabs. The contents of District Details are scheduled for a separate iteration.

**Counter and grid.** The left side shows the number built and the maximum for the selected district type on this colony, for example `3/20`. Rectangles for that type appear to the right. The proposed grid holds up to 25 positions per row and up to 10 rows. Each UI Dynamic rectangle measures 20 × 8 UI units on a 24 × 10 pitch. The 250 positions require 600 × 100 within the 880-unit panel. Rows fill from left to right, with position 26 starting the second row. The 250 limit applies to visible positions.

**Data sources.** The game populates `planet_district_cap_container/num_districts_text` and `district_box/district_box_grid` on the native `planet_district_entry_width_*` card. The separate `district_details_window` lacks these elements. The native `DISTRICTS_OUT_OF_MAX` tooltip receives `$NUM$`, `$MAX$` and `$TYPE$`. Colony scripts support `num_districts` and `num_free_districts` with a `type` parameter. Free slots, queued construction and blocked slots represent distinct states. Using built plus free as the maximum would require validation against the game's maximum. Binding an arbitrary CCV widget directly to the selected type and its maximum remains unverified.

**Graphics.** City, Generator, Mining and Agriculture districts each have a `GFX_district_*_box_icon_rectangle` sprite in `interface/planet_view.gfx`. Each corresponding DDS contains three frames showing strong fill, faint fill with an outline, and red diagonal hatching. The `Disable` effect in `gfx/FX/buttonstate_onlydisable.shader` renders grey. Compare the native card when changing the queue and clearing a blocker to establish which states use which frames and how the game orders them.

**First prototype.** Check the prompt and the counter in the custom CCV strip. Switch City → Generator → City and compare both parts of each count against the native card on the same save. Esc should close the strip with the details. The initial `-` distinguishes an unpopulated field from a genuine zero.

**Result in 0.0.9.** The copy of `planet_district_cap_container` inside `district_details_window` kept its initial dash and blue background for all four district types. Clicking the tabs updated the district details. The strip still needs a source for the instance's count and color and a way to show them for the active tab. [Playtest result](CHANGELOG_EN.md#version-009)

**Marker test after the counter.** Compare counts and markers against UI Dynamic on the same save before and after queueing, cancelling, completing construction and clearing a blocker. Vanilla and UI Dynamic set the interface threshold `NInterface.NUM_DISTRICT_BOXES_TO_SHOW = 30` for native display. Test 30 and 31 positions, then 250 and overflow. The effect of this global setting on the proposed strip requires separate confirmation.

## District cards and buildings

- **City Districts.** One panel contains the city district name, icon, level, progress and construction action, followed by the government zone and all secondary zones. Each zone shows its specialization and buildings together.
- **Building grid within a secondary zone.** Each zone must be tall enough for all its building rows. For example, 12 slots in 6 columns occupy 2 rows within one zone. The next zone starts below the final row of the preceding zone.
- **Empty and locked zones.** An available empty slot shows the stock selection action. A locked slot shows the parent's state and tooltip. Changing state preserves the association with that slot and district.
- **Other districts.** The card identifies which district owns the zone and buildings. Clicking a building must invoke that building's action. The name, progress, selection and tooltips remain usable through the final row.
- **Different capacities.** The zone definition sets building capacity. For example, the resource slot `slot_minerals_urban` accepts the `urban` set, which includes `zone_urban`. A zone in a resource district can therefore have the urban specialization limit. When this exceeds the resource limit, the player must be able to reach the last available building slot. Confirm the card used in this case in game. [Allowed zone sets](../../PIF/common/inline_scripts/pif/zone_slots/slot_minerals_urban/zs_config.txt) · [Urban zone sets](../../PIF/common/inline_scripts/pif/zones/zone_urban/zone_config.txt)

## Scrolling and UI scale

The district tab row stays accessible while the player scrolls the selected district vertically. The city panel allows the player to reach the last zone and the last row of buildings in each specialization. The construction queue scrolls within its own column.

Click targets must coincide with the visible buildings. Test normal and increased UI scale at 1920×1080 and 2560×1440. The parent has scaled-resolution branches, including heights of 1200 and 1440 and widths of 1920 and 2560. Record the actual resolution and scale used for each check.

## Window states

| State | Expected behavior |
|---|---|
| Ordinary colony | The overview opens and district and zone selection work. Resources are visible. Management, population, decisions and applicable tabs remain accessible. Decision progress, factions and ideologies are available under the same conditions as in the parent. |
| Arkship | The overview provides access to arkship districts and zones. The arkship header, focus-on-fleet action and controls tab are available. The tab provides modules, upgrades and the ship queue under the parent's rules. Returning to the overview restores access to the districts. |
| Before colonization | Description, resources and available actions follow the object's state in the parent. Also test an uninhabitable object that shows a description in place of the inhabited colony interface. |
| Construction | Exercise empty and long queues, opening the build list, adding and canceling an order. The district, its tooltip and the active sidebar must be accessible in their respective modes. |

## Layout acceptance

Acceptance of the first stage starts with an ordinary colony with four district types. Expanded profiles and special colonies are checked separately.

1. **Ordinary colony.** On Infrastructure, compare the names and order of the four tabs with the table. Open City Districts, then click Mining Districts once. The entire area down to the stock tabs should show the mining district and its tab should be highlighted. Open Agriculture Districts, Generator Districts and City Districts again. After each switch, check that only the selected panel is visible and its district, zones and buildings match the same colony in UI Overhaul Dynamic. Verify access to the government zone and a secondary zone in the city panel. Repeat a switch after scrolling a long panel vertically.
2. **Static comparison.** Compare the affected branches of `planet_view`, `planet_district_entry_width_1`, `planet_district_entry_width_2` and `zone_entry` against UI Overhaul Dynamic. Check widget names, types, nesting, buttons, tooltips, grids and resolution branches. Check the shared zone entry separately in `planet_district_entry_width_3`. Record geometry changes and the reason for moving each stock element.
3. **In-game comparison.** The user opens the same colony and arkship with the parent UI and then with CCV enabled alongside it. For each tested state, record whether the actions and last row are accessible, together with the layout, resolution, UI scale and relevant `error.log` entries.
4. **MZBS reference cases.** With PIF → MZBS and UI Overhaul Dynamic → CCV, test the standard 5/24/12/24 and extreme 30/120/24/48 cases. The numbers give secondary zones, government buildings, buildings per urban specialization and buildings per specialized zone. Select the fifth specialization on an arkship. In the extreme case reach the 30th zone and the last available building slot of each type. The test colony must meet the game's zone and building prerequisites.
5. **Edge cases.** On a colony with an additional district available at `0/3`, open its tab and queue the first district. For a district type already at capacity (for example, `3/3`), verify that its tab still opens. If the colony has none of that type and cannot build the first one, its tab is hidden. Check that the visible tabs have no gaps. Check the shared entry in a wide card if encountered, and exercise an urban specialization in a resource district when the urban limit exceeds the resource limit (for example, 24 against 6). Mark any scenario unavailable in the save as unverified. [MZBS requirements](../PIF_MZBS/TZ_EN.md)
6. **Tabs and resources.** With the appropriate MZBS profile, reach the fifth secondary zone inside City Districts. Select another district, check the order of designation → production and deficit → queue, then open the construction list, add an order and verify it in the queue.
7. **Habitat, subsequent stage.** On a habitat with all three specialized districts, compare them with the local equivalents. The research district appears once in the tab strip and opens its own specializations and buildings.
8. **Arkship, subsequent stage.** On Arkship Decks, select Ark Hydroponics (`zone_ark_food`). Verify the tab label, Hydroponics Bays (`district_ark_hydroponics_name`) and its buildings. Use saves from before and after Forever Cruise ends to verify that Ordnance Engineering replaces Service Districts in the same position.
9. **Selected tab disappears.** Open an additional district tab and demolish the last district of that type on a colony where it can no longer be built. Verify that the tab disappears, the main district tab is selected, and the central area shows the main district and its government zone. Repeat with a district that can be rebuilt. In that case, the tab should stay selected and allow the player to queue the first district again.

## Deferred decisions

The district mapping for the remaining special colonies still needs discussion. In-game settings and their implementation are deferred to a later stage. The previous BPV presets remain available for comparison. [Design notes](DESIGN_NOTES_EN.md) · [BPV preset index](../../BPVR_CZRM/PIF_PRESET_INDEX.md)

The guide describes the first build's settings and playtest status. A separate register lists the source file from UI Overhaul Dynamic and the modified templates. [Guide](README_EN.md) · [Affected files and functions](AFFECTED_VANILLA_FILES_EN.md) · [Changelog](CHANGELOG_EN.md)
