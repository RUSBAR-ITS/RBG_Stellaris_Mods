# Compact Outliner 4K specification

## Contents

- [Purpose and dependencies](#purpose-and-dependencies)
- [Package contents](#package-contents)
- [Template coverage](#template-coverage)
- [Dimensions and behaviour](#dimensions-and-behaviour)
- [Artwork](#artwork)
- [Verification and acceptance](#verification-and-acceptance)

## Purpose and dependencies

Approved on 17 December 2026. [Русский](TZ_RU.md)

Original specification for 0.0.1. [Dimensions and template coverage in 0.0.3](TZ_OUTLINER_SIZE_EN.md) · [Panel width and icons in 0.0.4](TZ_WIDTH_SHIPYARD_EN.md)

Show more objects in the Outliner while keeping names, status icons and progress indicators legible. Reduce the ordinary row height from 76 to 40 UI units.

Release **Compact Outliner 4K** as an independent mod for Stellaris `v4.6.*`. Base the layout on the installed Proper 4K UI 0.1. Use [UI Overhaul Dynamic - Tiny Outliner](https://steamcommunity.com/sharedfiles/filedetails/?id=1628912584) as a reference for density and visible fields. Exclude the original Tiny files and artwork from the package.

Use the following load order at **100% (1.0)** in-game UI scale on 3840 × 2160 and 3840 × 2400. Declare only the first three dependencies in this order in both descriptors.

1. [UI Overhaul Dynamic](https://steamcommunity.com/sharedfiles/filedetails/?id=1623423360)
2. [UI Overhaul Dynamic - Improved Text](https://steamcommunity.com/sharedfiles/filedetails/?id=2830996776)
3. [Proper 4K UI (x1.8) for UIOD](https://steamcommunity.com/sharedfiles/filedetails/?id=3846408463)
4. **Compact Outliner 4K**

Disable Tiny Outliner and other Outliner replacements, including Tiny Outliner v2 in the test playset. [Compact Options 4K](../RBG_TO_4K/TZ_EN.md) is optional and independent. Implementation follows the Compact Options 4K checks.

## Package contents

- Package the mod under `RBG_TOL_4K/mod/`. Put `descriptor.mod` at its root with the name **Compact Outliner 4K**, version `0.0.1`, tag `Graphics` and `supported_version="v4.6.*"`. Omit `remote_file_id` from the first local build.
- Put the layout in `interface/zz_rbg_tol_4k_outliner.gui`. Add only the custom sprites listed below and the textures they require. Prefix new identifiers with `rbg_tol_4k_`, after `GFX_` for sprites. Preserve the original template names and engine bindings.
- For local testing, register `RBG_TOL_4K.mod` in the user’s Stellaris mod directory with a path to `RBG_TOL_4K/mod/`. Leave the game and Workshop files unchanged. The user manages the playset and publication.
- Under `docs/RBG_TOL_4K/`, prepare a guide, changelog, list of affected vanilla files and functions, and Steam description in Russian and English. Credit Orrie and vexo in the description. Keep working materials outside the release folder. Leave gameplay, localisation and other mods unchanged.

## Template coverage

The comparison covers `interface/outliner.gui` in the game, UIOD and Proper 4K UI 0.1, plus `interface/tiny_outliner.gui` from Workshop item `1628912584`. UIOD and Proper 4K UI each have 44 top-level definitions. Ten of the 40 Tiny Outliner definitions match UIOD. Tiny leaves four more settings and rearrangement templates untouched.

**Override exactly 30 templates** in a separate GUI file. Base each one on the corresponding Proper 4K UI bindings. Keep separate entries for a waystation network and an individual waystation.

| Group | Template names |
|---|---|
| Headers | `outliner_title_entry_window`, `outliner_sector_title_entry_window`, `outliner_arkship_title_entry_window` |
| Planets and sectors | `outliner_member_planet_entry_window`, `outliner_member_sector_entry_window`, `outliner_member_observation_post_entry_window`, `outliner_member_terraforming_entry_window` |
| Armies and fleets | `outliner_member_army_entry_window`, `outliner_army_type_entry_window`, `outliner_member_fleet_entry_window`, `outliner_member_fleet_civilian_entry_window` |
| Stations and megastructures | `outliner_member_starbase_entry_window`, `outliner_member_shipyard_entry_window`, `outliner_member_waystation_network_entry_window`, `outliner_member_waystation_entry_window`, `outliner_member_megastructure_entry_window` |
| Arkships | `outliner_member_arkship_colony_entry_window`, `outliner_member_arkship_fleet_entry_window`, `outliner_member_arkship_starbase_entry_window` |
| Empire | `outliner_member_pop_faction_entry_window`, `outliner_member_integration_entry_window`, `outliner_member_situations_entry_window`, `outliner_member_ideology_entry_window` |
| Construction and status | `outliner_member_planet_construction_entry_window`, `outliner_member_starbase_construction_entry_window`, `planet_or_starbase_status_entry` |
| Queue progress bars | `outliner_member_starbase_construction_entry_progress_bar_window`, `outliner_member_shipyard_construction_entry_progress_bar_window`, `outliner_member_arkship_construction_entry_progress_bar_window` |
| Observer | `observer_outliner_country_window` |

**Inherit 14 templates from Proper 4K UI.** These include the outer window, controls, tabs, settings and two 27 × 27 fleet status cells. Retain their bindings and scrolling.

| Group | Template names |
|---|---|
| Sizing and margins | `outliner_window_margin`, `outliner_tooltip_offset`, `outliner_min_size` |
| Panel and tabs | `tabs_outliner_window`, `tabs_gridbox_entry`, `outliner_controller_window`, `outliner_tab_window`, `observer_window_outliner` |
| Fleet icons | `fleet_status_entry`, `ai_fleet_status_entry` |
| Settings and order | `outliner_options_window`, `outliner_options_entry_window`, `outliner_rearrange_window`, `outliner_rearrange_entry_window` |

## Dimensions and behaviour

Tiny Outliner switches to its wide layout at 3440 and uses an ordinary row height of 22. This produces a 400-unit panel at a width of 3840. Proper 4K UI uses a regular 540-unit panel with enlarged fonts on the same screen. Use the Proper 4K UI `if_scaled_resolution` width threshold throughout the affected elements. Both target resolutions use the first size column.

| Element in GUI units | Below 6192 | At or above 6192 |
|---|---|---|
| Panel width and top offset of `outliner_tab_window` | 540 and 189 | 720 and 189 |
| Width of `list` in the player and observer panels | 515 | 695 |
| Standard entry width from Proper 4K UI | 531 | 711 |
| Ordinary entry and sector header height | 40 | 40 |
| Regular group and arkship headers | 522 × 50 | 702 × 50 |
| Situation row height | 47 | 47 |
| Country row in observer mode | 531 × 74 | 711 × 74 |

- Use Proper 4K UI widths. Scaling the Tiny heights of 22, 28, 26 and 41 by 1.8 and rounding gives 40, 50, 47 and 74. These values describe element heights. Account for each list's `spacing` when calculating row pitch, including −2 on the outer list. Align each nested list with the bottom of its header. Remove the old offset of 65 when reducing header height.
- Keep text, icons and actions within the visible list width. Account for the scrollbar, alignment, highlights and negative spacing. Backgrounds must not intercept clicks on neighbouring rows. Resize children along with the parent. Preserve the names and types of engine fields. Declare local constants in the same GUI file.
- Use a single line for ordinary rows. Retain the name, key figures, status and progress appropriate to each object. Preserve tooltips, selection, navigation, and group expansion and collapse. Truncate long names to the available width and keep numeric values clear. Keep two lines of country information in observer mode.
- Allow for the existing 27 × 27 status cells. Check selection and `selected_overlay` on the arkship header and entries and on the waystation network. Retain the nested queue templates with indicators `progress_bar_1` … `progress_bar_N`. Use N = 6 for starbases, 20 for shipyards and 14 for arkships. Preserve the game's queue limits and update mechanism.

## Artwork

Proper 4K UI supplies 101 of the 105 distinct sprite and font references used by Tiny Outliner. Define four custom replacements in `interface/rbg_tol_4k_outliner.gfx` to match the UIOD style. Store original textures in `gfx/rbg_tol_4k/`. Avoid scaling existing Proper 4K UI assets a second time.

| New identifier | Purpose |
|---|---|
| `GFX_rbg_tol_4k_row_bg` | Ordinary row background for the 540-unit panel |
| `GFX_rbg_tol_4k_row_bg_wide` | Ordinary row background for the 720-unit panel |
| `GFX_rbg_tol_4k_progress` | 515 × 31 progress bar |
| `GFX_rbg_tol_4k_progress_wide` | 695 × 31 progress bar |

Create three button frames for each background. Align hover and pressed highlights with the row's active area. Preserve selection highlighting. Provide empty and filled states for progress bars. The target sizes derive from Tiny's 286 × 17 and 386 × 17 bars. Check the bars for observation posts, planets, civilian fleets, integration, terraforming, arkship colonies, megastructures and ideologies. Inherit specialized queue indicators from Proper 4K UI.

## Verification and acceptance

**Before launching the game**

1. Check both descriptors and package contents. Parse GUI and GFX with the repository parser. Compare the 30 overrides and 14 inherited names with the 44 actual templates. Check child names, duplicates and any overlap with Compact Options 4K.
2. Resolve constants, fonts, sprites, shaders and texture paths with Tiny absent. Check the dimensions and three frames of each background, both progress bars and continuous indicator numbering from 1 to 6, 1 to 20 and 1 to 14.
3. Calculate both target layouts and the 6191 → 6192 width transition. Check first and last entries, adjacent rows, collapsed and expanded group bounds, click areas, indicators and scrollbar clearance. Check bar fills at 0%, 50% and 100%. Identify states that depend on the engine separately.

**In-game checks by the player**

1. At 3840 × 2400 and, where possible, 3840 × 2160 at 100% scale, compare the same long list in Proper 4K UI with and without Compact Outliner 4K. More objects should fit. Check tabs, settings, sorting, collapsing, scrolling to the end, selection and navigation.
2. Check planets, sectors, fleets, armies, stations and available special categories in the table. Test English and Russian names, large numbers, statuses and simultaneous orders. Where possible, test observer mode, arkships and waystations. Record unavailable scenarios as untested.
3. Test the mod alone and with Compact Options 4K. Compare `logs/error.log` with a baseline run. Acceptance requires legible text and icons, actions on the intended row, updating progress indicators, an unobstructed scrollbar and no new errors from this mod.
