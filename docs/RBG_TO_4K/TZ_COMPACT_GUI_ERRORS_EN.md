# GUI error fix specification for Compact Options 4K and Compact Outliner 4K

## Contents

- [Goal and baseline log](#goal-and-baseline-log)
- [Compact Options 4K](#compact-options-4k)
- [Compact Outliner 4K](#compact-outliner-4k)
- [Scope and versions](#scope-and-versions)
- [Checks before launch](#checks-before-launch)
- [In-game acceptance](#in-game-acceptance)

## Goal and baseline log

Approved on 17 December 2026. [Русский](TZ_COMPACT_GUI_ERRORS_RU.md)

Resolve 34 `Unexpected token` messages from version `0.0.1` of the two independent mods for Stellaris `v4.6.*`. Preserve the appearance and controls the user tested in the game. This shared specification supplements the original requirements for [Compact Options 4K](TZ_EN.md) and [Compact Outliner 4K](../RBG_TOL_4K/TZ_EN.md). Each mod receives its own fix.

In the user's `logs/error.log`, the engine rejected 28 instances of `alwaysTransparent = yes` directly on `containerWindowType` and 6 instances of `alpha` directly on `iconType`. The tables reference version `0.0.1`. Confirm the element path, type and value before editing. All line numbers refer to the original files before any deletions.

## Compact Options 4K

In [zz_rbg_to_4k_options.gui](../../RBG_TO_4K/mod/interface/zz_rbg_to_4k_options.gui), remove only the 18 instances of `alwaysTransparent = yes` on the listed containers.

| Template | Child containers in order | Lines |
|---|---|---|
| `planet_deposit_entry` | `deposit_name` | 39 |
| `planet_construction_entry` | `building_icon`, `building_name` | 117, 146 |
| `planet_designation_entry` | `entry_bg_gradient`, `designation_icon_bg_container`, `designation_name`, `designation_effects` | 208, 220, 239, 259 |
| `planet_district_construction_entry` | `entry_bg_gradient`, `district_name`, `district_icon` | 295, 307, 331 |
| `planet_zone_construction_entry` | `entry_bg_gradient`, `zone_icon`, `zone_name` | 394, 407, 427 |
| `starbase_view_buildable_component_list_entry` | `fake_background` | 489 |
| `megastructure_selection_window_entry` | `entry_bg_gradient`, `selected`, `icon_frame_box`, `name` | 546, 557, 574, 595 |

Keep six rows at height 61 and the megastructure row at height 68. Preserve prices, tooltips, selection states and distinct hit areas for selecting a feature and clearing a blocker.

## Compact Outliner 4K

In [zz_rbg_tol_4k_outliner.gui](../../RBG_TOL_4K/mod/interface/zz_rbg_tol_4k_outliner.gui), remove 10 instances of `alwaysTransparent = yes` on the containers in the first table and 6 instances of `alpha` on the icons in the second.

| Template | Child containers in order | Lines |
|---|---|---|
| `outliner_arkship_title_entry_window` | `selected_overlay` | 196 |
| `outliner_member_situations_entry_window` | `situations_progress_subview` | 646 |
| `outliner_member_planet_entry_window` | `colonize` | 770 |
| `outliner_member_arkship_colony_entry_window` | `colonize`, `selected_overlay` | 1574, 1604 |
| `outliner_member_arkship_fleet_entry_window` | `selected_overlay` | 1807 |
| `outliner_member_arkship_starbase_entry_window` | `constructions_ships`, `selected_overlay` | 1936, 1953 |
| `observer_outliner_country_window` | `selected_overlay` | 2267 |
| `outliner_member_waystation_network_entry_window` | `selected_overlay` | 2513 |

| Header template | `hex_bg` with `alpha = 0.45` | `header_line` with `alpha = 0.36` |
|---|---|---|
| `outliner_title_entry_window` | 30 | 38 |
| `outliner_sector_title_entry_window` | 111 | 119 |
| `outliner_arkship_title_entry_window` | 214 | 222 |

Keep the icons, their scale, position and `alwaysTransparent` properties. Preserve both panel widths of 540 and 720, regular entry height of 40, selection, expansion and hover states, queues, indicators and scrolling.

## Scope and versions

- Remove only the listed properties from their direct owners. Preserve identically named properties on other elements, including nested icons and backgrounds. Do not move properties to other elements or introduce substitutes for opacity settings the engine already rejects.
- Preserve element order and types, coordinates, fonts, GFX, DDS, localization and gameplay. Visual refinements and messages from other files are outside scope. Record any additional issue separately.
- Upon implementation, raise each mod to `0.0.2` in its internal and user descriptors. Preserve `supported_version="v4.6.*"`, registration paths, names and dependencies. Update both language editions of the guides, changelogs, version references in vanilla change inventories and Steam descriptions. The affected vanilla templates stay the same.
- The mods work independently or together. The traditions patch is optional. Playsets, publication, installed game files and Workshop files are outside scope.

## Checks before launch

1. Before editing, match the two container tables and the icon table to the source GUI files. Confirm 18 + 10 + 6 unique lines. Retain the baseline in memory or the corresponding project's `TMP/` directory for comparison.
2. Parse both revisions with the repository parser. Compare the results with the original trees after excluding only the listed fields. Check property validity separately by direct owner type. Successful parsing of the file structure alone cannot establish engine support for a property.
3. Compare the GUI files line by line. Allow exactly 18 and 16 deleted lines respectively. Preserve 7 and 30 top-level templates, all other properties and the 4 GFX definitions and original textures. Check descriptor and documentation versions, package contents and absence of new dependencies.

## In-game acceptance

The user tests with UI Overhaul Dynamic, Improved Text and Proper 4K UI (x1.8) for UIOD at **100%** scale on 3840 × 2400 and, if available, 3840 × 2160. Disable the original Tiny Options and Tiny Outliner.

1. Compare a fresh `logs/error.log` against the `0.0.1` baseline. Expect Compact Options 4K errors to drop from 18 to 0 and Compact Outliner 4K errors from 16 to 0. Match both paths by file name because line numbers change after deletion. The two mods must introduce no new errors. Track unrelated messages separately.
2. In all seven lists check icon and label hover, selection of the intended row, tooltips, costs and scrolling to the end. Check the clear blocker button, designation and zone selection, starbase orders and megastructure highlighting.
3. In the Outliner check headers, collapsing groups, selecting adjacent entries and navigating to objects. Check situation progress, colonization, arkship queues, waystation networks and observer mode when available.
4. Compare the same windows on the same save before and after the fix. Acceptance requires all 34 messages to disappear while preserving layout and mouse behaviour. Record untested scenarios in the report.
