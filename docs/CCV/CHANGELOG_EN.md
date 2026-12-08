# Customizable Colony View changelog

## Contents

- [Version 0.0.23](#version-0023)
- [Vertical specialization list proposal](#vertical-specialization-list-proposal)
- [Version 0.0.22](#version-0022)
- [Colony window width proposal](#colony-window-width-proposal)
- [Version 0.0.21](#version-0021)
- [Version 0.0.20](#version-0020)
- [MZBS settings proposal](#mzbs-settings-proposal)
- [Version 0.0.19](#version-0019)
- [Version 0.0.18](#version-0018)
- [Version 0.0.17](#version-0017)
- [Zone frame height proposal](#zone-frame-height-proposal)
- [Version 0.0.16](#version-0016)
- [Version 0.0.15](#version-0015)
- [Version 0.0.14](#version-0014)
- [Version 0.0.13](#version-0013)
- [Version 0.0.12](#version-0012)
- [District tab redesign](#district-tab-redesign)
- [Version 0.0.11](#version-0011)
- [Version 0.0.10](#version-0010)
- [Version 0.0.9](#version-009)
- [Version 0.0.8](#version-008)
- [Version 0.0.7](#version-007)
- [Version 0.0.6](#version-006)
- [Version 0.0.5](#version-005)
- [Version 0.0.4](#version-004)
- [Version 0.0.3](#version-003)
- [Version 0.0.2](#version-002)
- [Version 0.0.1](#version-001)
- [Project setup](#project-setup)

## Version 0.0.23

Wide districts display their specializations in one vertical column. The fourth preset variable, `@CCV_SPECIALIZATION_COUNT`, sets the number of secondary zones. The upper viewport scrolls down to the last slot. Wide cards in the lower grid scroll within their row.

The window and its tabs extend 40 logical pixels farther down. Each district viewport gains 20 pixels. The preset guide and geometry check now cover this arrangement across 20 resolutions and 500 MZBS combinations. [Dimensions and anchors](TZ_EN.md#vertical-specialization-list-and-window-height)

## Vertical specialization list proposal

The specification describes a single column for all specializations, vertical scrolling to the final slot and a 40-unit downward extension of the window. [Geometry and playtest](TZ_EN.md#vertical-specialization-list-and-window-height)

## Version 0.0.22

Widened the colony window from 1220 to 1370 units and allocated the same 150 units to the district workspace. The panorama, stats strip, tabs, card backgrounds and hit areas follow the new width. Both sides of the main card gained 75 units, increasing the specialization title width from 84 to 159. Each of the three lower cards gained 50 units. The shared setting is `@CCV_WINDOW_EXTRA_WIDTH`.

## Colony window width proposal

Added a proposal to widen the colony window and district workspace by 150 logical pixels. The specification lists the dimensions, distribution of space between cards and verification steps. [Proposed layout](TZ_EN.md#widening-the-colony-window-by-150-px)

## Version 0.0.21

The main district viewport owns a horizontal scrollbar. Its content, district grid slot and hit area span all configured specialization columns. Both wide cards explicitly set the column limit from `@CCV_SPECIALIZATION_COLUMNS`. Removed the invalid `alwaysTransparent` property reported by the game for three building extent containers. The layout check now verifies that each specialization selection button fits in the scrolled viewport.

## Version 0.0.20

Four settings at the top of the GUI control MZBS preset geometry. The specialization row count sets the frame, button and building viewport height. The column count sets the full grid width on wide cards. Government and resource grids reserve the scroll height of their selected presets. The guide includes lookup tables, and the layout check covers 500 combinations. [Configuration guide](README_EN.md#matching-mzbs-presets)

## MZBS settings proposal

The specification now includes lookup tables for four CCV settings covering the MZBS presets and an example for the default 5 / 24 / 12 / 24 combination. [Proposed settings](TZ_EN.md#matching-mzbs-presets)

## Version 0.0.19

In 0.0.18 the Stellaris log reported parse errors in the frame height declarations, followed by errors in the grid dimensions. The layout now declares 102, 154 and 206 as integer literals. The layout check rejects expressions in height declarations and verifies each preset against the button height and row gap. [Zone frame height](TZ_EN.md#zone-frame-height)

## Version 0.0.18

Wide cards reserve four six-building rows for the primary zone and two for each specialization. The frame heights for one through four rows are 50, 102, 154 and 206. Building rows have a two-unit gap.

The outer specialization grid now explicitly advances 446 units horizontally and 105 vertically. Assigned and available specializations each have a 102-unit frame and their own hit area. The third and fifth entries start new columns. Extra buildings scroll within their fixed frame. [Geometry and playtest](TZ_EN.md#zone-frame-height)

## Version 0.0.17

In this test build the native building grid uses `resizeparent` on its immediate parent `zone_entry`. Six buildings fit per row with a vertical pitch of 52 and a gap of two. The info button and gold selection frame request the full parent height. The specialization grid omits the fixed 53-unit pitch and allows two zones per column. The shared district card height increases from 253 to 288 for this trial. [Specification](TZ_EN.md#specialization-autosizing-trial)

The user confirmed in game with PIF MZBS that buildings wrap onto a second row and neighboring specializations overlap in the right column. The draft specification now gives explicit outer grid pitches and zone heights for the next trial. [Fixed-height proposal](TZ_EN.md#zone-frame-height)

## Zone frame height proposal

The specification calculates frame heights for one, two, three and four building rows with a shared two-unit gap. [Calculation and checks](TZ_EN.md#zone-frame-height)

## Version 0.0.16

In 0.0.15, District Details showed Archives and Mixed Industry while both rows were missing from the city district card. The width-2 and width-3 cards once again own `zones_grid_box` directly. The grid starts at X=424 from the left edge with a positive initial height.

At the default card height, three specializations stack vertically. The next group sits to their right, with horizontal scrolling on the card. The wide-card counter and markers sit 11 units higher to clear the scrollbar. The district and building scroll windows now have the transparent backgrounds required by the engine.

## Version 0.0.15

The upper card divides into columns at 424 of 870 units. The primary zone and each specialization fit six native 50 × 50 building buttons per row. Specialization titles have 84 units of text space. Overflowing building and specialization rows can scroll, and narrow cards support horizontal scrolling. [Column geometry](TZ_EN.md#building-columns-in-the-main-district)

## Version 0.0.14

- Added `@CCV_DISTRICT_CARD_GAP = 5` for the four inner margins and the gaps between cards and rows. Scrolling is confined to the inset viewport.
- In the standard layout the main card measures 870 × 253. The three lower cards use a pitch of 292. The viewport clips one unit at the right edge of the third card to account for rounding. The last row ends at the lower inset at full scroll.
- Moved the planet and pre-FTL descriptions below the build button on the expanded main card. [Specification](TZ_EN.md#district-card-spacing)

## Version 0.0.13

- Divided the space between the Districts and Buildings header and the bottom tabs into two equal viewports with backgrounds spanning the header width. The three vertical gaps share `@CCV_DISTRICT_GAP`.
- Main and additional districts scroll independently. The lower grid fits three standard cards per row, and its content height follows the populated native grid.
- All three district templates, their highlights and their hit areas share a card height setting. Counters and slot markers follow the card’s bottom edge. [Specification](TZ_EN.md#two-district-areas)

## Version 0.0.12

- Restored the UI Overhaul Dynamic district cards, specializations, buildings, scrolling and details window. Removed the CCV tabs, district selection prompt and its localization.
- Kept the 60-unit header and 50 × 5 marker grid. The taller header takes 22 additional units and leaves a 10-unit gap above the main card.
- Moved production and deficit below automatic designation and above the construction queue. All four right column panels are 310 units wide. The order list height accounts for the queue position and window size.
- Static checks compared all 63 GUI definitions with the parent and verified grid capacity and geometry at nine window sizes. In-game rendering and queue interaction await a playtest. [Playtest](README_EN.md#colony-playtest)

## District tab redesign

- Drafted the return to UI Overhaul Dynamic district cards with the CCV Districts and Buildings header and aligned right column. [Draft specification](TZ_EN.md#return-to-ui-overhaul-dynamic)
- Specified independent CCV buttons. The proposed revision identifies the vanilla query for the number built by district type and defines checks for the maximum. [Controls and data](TZ_EN.md#ccv-tab-controls-and-colony-data)
- Agreed on a separate “Select a district” prompt and one strip below the tabs for the active district. The draft specifies the data sources, artwork and tests for the 25 × 10 grid. [Strip design](TZ_EN.md#selected-district-strip-design)
- Approved the four-tab specification for ordinary colonies. Restored the window definition from the installed UI Overhaul Dynamic (Workshop `1623423360`) as the starting point for the redesign.
- Drafted the ordinary colony redesign. Each of its four district types has a tab that opens the whole district panel. Added a direct-selection playtest and moved the former special colony layout into the design notes. [Specification](TZ_EN.md)

## Version 0.0.11

- Restored four 200 × 30 tab faces with a gap of 6. Both grid containers clip to the tab height. District Details starts five units below the tabs. Removed the unsuccessful shared-strip experiment.
- The layout check now verifies the declared GUI dimensions and clearance above District Details at nine window sizes.

## Version 0.0.10

- In the 0.0.10 screenshot City is selected. Its name and specializations are visible below four side-by-side district backgrounds. The selected district counter and markers are absent. The Stellaris 4.6.1 error log for this run has no entries for the planet window, district button or marker grid. The layout check’s `100%%` calculation did not predict the rendered result.

- Kept all four native ordinary-colony buttons in one row. Each card's own counter, 25 × 10 grid and district overlay icon share the strip below the tabs. Each card supplies an opaque backdrop. The cards and both grid containers request click-to-front.
- Removed the duplicate dash counter from District Details and moved its contents below the strip. Checked geometry at nine window sizes. The in-game test covers draw order, hit targets and strip visibility when closing details. [Playtest](README_EN.md#colony-playtest)

## Version 0.0.9

- Added a centered “Select a district” prompt between the header and tabs. Selecting a district opens a counter strip at the top of its details panel.
- The strip uses the native card counter's widget type and name. Its initial value is `-`. Switch between districts with different counts in game to verify that the field receives live values. [Colony playtest](README_EN.md#colony-playtest)
- On 8 December 2026 the player tested all four tabs on Unity. The district name and icon in the details panel followed selection. The strip kept its initial `DASH` and blue `GFX_district_any_big` on every tab. The session's `error.log` contained no entry for the planet window or its counter. The original card counters lie outside the visible tab bounds in the CCV layout.

## Version 0.0.8

- On Unity in 0.0.7, the numeric counter appeared and the district markers disappeared. The session log contained no entries for the planet window layout or the district grid.
- Restored UI Overhaul Dynamic's 20-unit right inset for the 50 × 5 grid and removed clipping on its container. The layout check now includes the native marker offset and bounds at all 250 positions. The player confirmed in-game that the markers are visible again.

## Version 0.0.7

- Removed “Select a district” and its localization entries from the Districts and Buildings header. Increased the header height from 38 to 60 UI units. The grid on the right holds 50 columns of 5 markers, for a total of 250.
- Moved the tabs, the upper edge of the district panel and the planet descriptions below the header down by 22 units. Checked the grid, tabs and panel geometry at nine scaled window sizes. [Colony playtest](README_EN.md#colony-playtest)

## Version 0.0.6

- Added four district tabs below Districts and Buildings for an ordinary colony. Each label shares the native district instance's click target. The game's district details panel supplies the selected district and its specializations in the center. Building slots are deferred until selection is tested.
- Positioned colony production and deficit between designation and the construction queue. The other sidebar modes use the parent window's backdrop and controls.
- Checked the bindings of all 63 UI Overhaul Dynamic definitions, tab hit areas and geometry at nine combinations of scaled window dimensions. [Playtest](README_EN.md#colony-playtest)
- On 8 December 2026 the player confirmed district switching and Esc on the colony Unity. For all four tabs, screenshots show the selection highlight matching the district name and icon in the central panel. The city panel shows the archives and mixed industry specializations. The inspected `error.log` contained no entries naming the window file, CCV controls or the district widgets checked. Building slot interaction remains a separate test.

## Version 0.0.5

- Moved the city page selector to the upper panel. A row below the Districts and Buildings heading holds City Center and City Zones on the left. The panel controls horizontal page selection, and each city card scrolls its buildings and zones vertically.
- The static check evaluated button placement at 18 panel sizes. In the playtest both labels sat above a working horizontal track. Clicking either label did not select its page.

## Version 0.0.4

- In the 0.0.3 playtest, clicking the track reached City Zones and its Archives. The left button was clipped and the right button extended past the edge of the card.
- Gave each button a 150 × 24 hit area and its own offset. The offsets place both buttons on one row near the bottom of the card when applied to the origins measured in the screenshot. Added a check for those bounds in both city templates. Clicking each label to change pages still needs an in-game test. [Playtest procedure](README_EN.md#colony-playtest)

## Version 0.0.3

- Split the native city district card into a City Center page and a City Zones page. The experimental selector uses a horizontal scrollbar and two labelled buttons. `@CCV_SELECTOR_HEIGHT` sets aside space for it.
- Checked page geometry, scrollbar clearance and native widget ownership. Single-click navigation, building selection and Esc in this build still need an in-game test. [Playtest procedure](README_EN.md#colony-playtest)

## Version 0.0.2

- Temporarily restored native district cards to investigate planet clicks and Esc. Removed the CCV dropdown windows. The upper and lower areas scroll independently, with the resource panel above the construction queue.
- Restored the original ownership of district names, icons, buttons, zones and buildings in all three card templates. The ownership check reproduces the 0.0.1 failure and passes for 0.0.2. [Run the layout check](../../Instruments/CCV/README_EN.md) · [In-game retest](README_EN.md#colony-playtest)

- The playtest confirmed that planet clicks and Esc work again. All 24 previous colony view messages were absent from the new log. The screenshots show large gaps between zones and partly clipped headings when scrolled. [Playtest result](README_EN.md#colony-playtest)

## Version 0.0.1

- Built the first in-game CCV layout from the UI Overhaul Dynamic colony view. Added the district strip, separate City Center and City Zones pages, and English and Russian captions. Moved production and deficit between the designation and the colony queue.
- Added settings at the top of the GUI file for building cells and click areas, column count, zone capacities, tab strip geometry and the resource panel. Defaults are six columns and the MZBS 5/24/12/24 profile. [Guide](README_EN.md)
- Compared 63 parent definitions and checked the geometry of 500 MZBS combinations at both 6 and 8 columns, plus four resolution branches. In-game verification of tab selection and construction is pending. [Affected files and functions](AFFECTED_VANILLA_FILES_EN.md)

## Project setup

- Added the CCV descriptor for Stellaris `v4.6.1` with UI Overhaul Dynamic as its dependency.
- Moved the colony view, preset and verification requirements into the CCV project. [Draft requirements](TZ_EN.md)
- Expanded the draft layout with the main district, secondary zones, sidebar and arkship states. Added two scrolling options and layout acceptance criteria. Selection of the customization method is deferred to the next stage.
- Agreed on independent scrolling for the main district and the lower grid. Added an acceptance check that each area keeps its position while the other scrolls.
- Agreed on the main district layout. The government zone and its buildings sit on the left. Secondary zones are stacked vertically on the right, each with its own grid of one or more rows of building slots.
- Agreed on a district tab strip below Districts and Buildings. The active tab uses the whole central area. The layout now places production and deficit below the colony designation and above the construction queue. Updated the acceptance checks.
- Documented how a special colony uses its own district in the corresponding tab. Added the habitat tab order and an acceptance check for Research in the fifth position.
- Specified the five arkship tabs and the stable district label when a specialization changes. Added acceptance checks for hydroponics and the change to the fourth tab when Forever Cruise ends.
- Specified when an additional district tab is visible. Acceptance checks now cover queuing the first district from its tab, opening the tab at full capacity and hiding it when the colony has none of that type and cannot build one.
- Specified the return to City Center when the selected additional district tab disappears. Added an acceptance check for demolishing the last district, covering both cases depending on whether it can be rebuilt.
- Added [design notes on special colonies and policies](DESIGN_NOTES_EN.md) and prepared an interactive colony view sketch with two building grid widths for discussion.
- Specified pre-launch layout configuration through GUI variables for the first release. Added reference profiles and a check for changing the number of columns.
