# UIOD - Traditions & Ascension Slots 4K specification

## Contents

- [Purpose and load order](#purpose-and-load-order)
- [Patch scope](#patch-scope)
- [Window and scrolling](#window-and-scrolling)
- [Perk slots and technology](#perk-slots-and-technology)
- [Package contents](#package-contents)
- [Checks before launch](#checks-before-launch)
- [In-game acceptance](#in-game-acceptance)

## Purpose and load order

Approved on 17 December 2026. [Русский](TZ_RU.md)

Release one compatibility patch, **UIOD - Traditions & Ascension Slots 4K**, for Stellaris `v4.6.*`. Players should be able to reach all 80 tradition category slots and 100 ascension perk slots at **100% (1.0)** in-game UI scale on 3840 × 2160 and 3840 × 2400 displays. The game and the original mods determine which choices are available.

Use the following load order for testing. List the first five dependencies by their exact names in both patch descriptors.

1. [UI Overhaul Dynamic](https://steamcommunity.com/sharedfiles/filedetails/?id=1623423360)
2. [UI Overhaul Dynamic - Ascension Slots](https://steamcommunity.com/sharedfiles/filedetails/?id=1890399946)
3. [UI Overhaul Dynamic - More Tradition Categories (80)](https://steamcommunity.com/sharedfiles/filedetails/?id=2956750503)
4. [UI Overhaul Dynamic - Improved Text](https://steamcommunity.com/sharedfiles/filedetails/?id=2830996776)
5. [Proper 4K UI (x1.8) for UIOD](https://steamcommunity.com/sharedfiles/filedetails/?id=3846408463)
6. **UIOD - Traditions & Ascension Slots 4K**

Keep both original add-ons enabled. Other category counts are outside the scope of this build. [UIOD_FIXES](../UIOD_FIXES/README_EN.md) and [UIOD_RUS](../../UIOD_RUS/Docs/README_EN.md) may remain in the playset after their dependencies. Both are optional.

## Patch scope

The installed Ascension Slots package has no GUI files. More Tradition Categories (80) defines the `traditions_view` window and positions `ap_0` … `ap_199` at the original UIOD scale. Proper 4K UI 0.1 defines the same names at larger dimensions in `interface/topbar_traditions_view.gui`. Its main pane lacks shared scrolling for 20 rows of categories.

- Override the 80-category add-on's exact path `interface/Ω_uiod_topbar_traditions_view.gui` in the game's virtual file system. Preserve the uppercase Greek Ω (U+03A9). This keeps the original add-on's coordinates from loading alongside the patch layout.
- Define one top-level window, `traditions_view`, based on the Proper 4K UI layout. Inherit the `ap_*` positions, slot and tree templates and category selection dialog from Proper 4K UI. Preserve engine bindings, element types and nesting. Define local constants in the same file.
- Leave `TRADITION_CATEGORIES_MAX = 80`, `NUM_TRADITIONS_FOR_EDICTS = 560`, `@max_tradition_trees = 80`, `ASCENSION_PERKS_SLOTS = 100` and `PLANET_ASCENSION_HARD_CAP = 100` in the original mods. Keep perk grants, repeatable technology logic, events, flags, aura effects, AI, localization and saves unchanged. Do not add tradition trees.

## Window and scrolling

Use one vertical `right_vertical_slider_thick` scrollbar with smooth scrolling in `traditions_window`, following the 80-category add-on. Both columns scroll together. Disable the inner scrollbar in `ascension_perks`. Keep the window heading, close button and bottom tabs fixed outside the scrolling area.

| Element | Proposed dimensions in GUI units |
|---|---|
| `traditions_view` | Width 2808, initial height 1836 at both target screen heights. Opening position (81, 90) |
| `tradition_category_gridbox` | 4 columns × 20 rows, pitch 562 × 479, width 2250, height 9580 |
| `tradition_category_container` | Background covering all 20 rows, allowing for the grid offset |
| Right column | Background width 504, perk area width 495, separate heading space |
| Scrollbar | Reserve 29 units of width. Keep the outermost buttons and slots clear of the bar |

Dimensions follow the installed Proper 4K UI assets. The proposed height of 1836 comes from 1020 × 1.8. Fit padding and viewport height to the frame, top bar and tabs. Preserve the title, cost, progress towards the next tradition and time remaining. Account for the actual bottom of the final row and bottom padding. Scrolling ends after the last category. The area below the final perk on the right may be empty.

Preserve `crisis_window` and both pairs of tab buttons from Proper 4K UI. Scrolling traditions must leave crisis content in place. Retain mouse controls, Z, C and Esc shortcuts, category selection and the standard `ascension_perks_view` perk selection window.

## Perk slots and technology

- Use the first 100 Proper 4K UI positions, `ap_0` through `ap_99`. Arrange 25 staggered rows of 4 slots. The X coordinates of consecutive rows alternate between 0, 104, 209, 313 and 52, 157, 261, 365. The Y pitch is 88.
- Proper 4K UI uses `@ap_amount = 180` to size the inner container. Calculate its height for 100 positions in the patch. Allowing 2 extra units per row gives 25 × (88 + 2) = 2250. Check outer icons and buttons, including their offsets, transparency mask and 126 × 126 frame. The UI has capacity for 100 slots. The game determines how many slots are unlocked.
- Prepare a 94 × 94 DDS with an alpha channel for `ui_tech_ascension_theory_repeatable` following the 4K technology icons. Preserve the distinctive artwork, proportions and transparency of the original 52 × 52 icon. Override only its resource path. Proper 4K UI already supplies the `GFX_evt_announcement` event picture at 810 × 270.

## Package contents

Include only the following files in the first local build under `RBG_TAS_4K/mod/`.

- `descriptor.mod` with version `0.0.1`, tag `Graphics`, `supported_version="v4.6.*"` and the dependencies in the first section. Omit `remote_file_id` before publication.
- `interface/Ω_uiod_topbar_traditions_view.gui`.
- `gfx/interface/icons/technologies/ui_tech_ascension_theory_repeatable.dds`.

Use the `rbg_tas_4k_` prefix for new names. Preserve required paths and identifiers of overridden objects. Register the build through the user's `RBG_TAS_4K.mod` pointing to the package directory. Leave the game and Workshop directories unchanged. The user manages the playset and publication.

Maintain a guide, changelog, affected vanilla files and functions inventory and Steam description in Russian and English under `docs/RBG_TAS_4K/`. Include both original add-ons, the load order, scale and credits to Orrie and vexo. Keep working files outside the package.

## Checks before launch

1. Verify the descriptors, package inventory, case and code point of Ω in the file name, DDS dimensions and transparency. Check that the patch contains no gameplay scripts or localization.
2. Parse the GUI with the repository parser. Model load order including same-path replacement. Verify the single window override, child paths and types against Proper 4K UI, fonts, sprites, scrollbar and all 100 positions used. Check local constant values and ensure that scaled resources remain at their intended size.
3. Calculate the viewport and content bounds for both resolutions. Check 80 slots, transitions 4 → 5 and 76 → 77, all 25 perk rows, bottom edges of the last buttons, scrollbar, tabs and close button access. Report layout calculations separately from engine tests.

## In-game acceptance

The user compares a control run with the five dependencies against a run with the patch at the same scale. Test 3840 × 2400 first and 3840 × 2160 when available. Record unavailable scenarios separately.

1. In a new game, check the Ascension Slots setup dialog with 80 categories. The highest option should be 20 extra slots from technology. Compare available options with the control run. Check the research icon when the technology appears.
2. Scroll from the first to the last row and back using the wheel and thumb. Check hover states, selection of an available category, locked slot tooltips and selection of an available perk. Inspect category positions 1 and 80 and perk positions 1 and 100, including after reopening. The test does not require 80 different tradition trees.
3. Check Russian and English labels, progress, cost, tabs and closing. When the crisis is available, check levels, objectives and effects. Repeat with UIOD_FIXES and UIOD_RUS in the user's setup.
4. Compare fresh `logs/error.log` files from both runs. The patch must introduce no errors. The baseline log already reports a duplicate `max_tradition_trees` declaration in `common/scripted_variables/07_scripted_variables_machine_age.txt`. Track it separately. If a different limit actually applies in the game, inspect load order and report the outcome to the user before changing any game rules.
