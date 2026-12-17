# Compact Options 4K specification

## Contents

- [Purpose and dependencies](#purpose-and-dependencies)
- [Package contents](#package-contents)
- [Seven row templates](#seven-row-templates)
- [List behaviour](#list-behaviour)
- [Verification and acceptance](#verification-and-acceptance)

## Purpose and dependencies

Approved on 17 December 2026. [Русский](TZ_RU.md)

Show more choices in the planet, station and megastructure lists. Each row should show the icon, name and cost where applicable.

Release **Compact Options 4K** as an independent mod for Stellaris `v4.6.*`. Base the layout on the installed Proper 4K UI 0.1. Use [UI Overhaul Dynamic - Tiny Options](https://steamcommunity.com/sharedfiles/filedetails/?id=3339549399) as a reference for density and visible fields. Exclude the original Tiny files and artwork from the package.

Use the following load order at **100% (1.0)** in-game UI scale on 3840 × 2160 and 3840 × 2400. Declare only the first three dependencies in this order in both descriptors.

1. [UI Overhaul Dynamic](https://steamcommunity.com/sharedfiles/filedetails/?id=1623423360)
2. [UI Overhaul Dynamic - Improved Text](https://steamcommunity.com/sharedfiles/filedetails/?id=2830996776)
3. [Proper 4K UI (x1.8) for UIOD](https://steamcommunity.com/sharedfiles/filedetails/?id=3846408463)
4. **Compact Options 4K**

Disable Tiny Options in the test playset. [Compact Outliner 4K](../RBG_TOL_4K/TZ_EN.md) is optional and independent. Implement and test Compact Options 4K on its own before proceeding to Compact Outliner 4K.

## Package contents

- Package the mod under `RBG_TO_4K/mod/`. Put `descriptor.mod` at its root with the name **Compact Options 4K**, version `0.0.1`, tag `Graphics` and `supported_version="v4.6.*"`. Omit `remote_file_id` from the first local build.
- Put the layout in `interface/zz_rbg_to_4k_options.gui`. Use the artwork and fonts supplied by the dependencies. The rows require no custom GFX or textures. Prefix new identifiers with `rbg_to_4k_`. Preserve the original template names and engine bindings.
- For local testing, register `RBG_TO_4K.mod` in the user’s Stellaris mod directory with a path to `RBG_TO_4K/mod/`. Leave the game and Workshop files unchanged. The user manages the playset and publication.
- Under `docs/RBG_TO_4K/`, prepare a guide, changelog, list of affected vanilla files and functions, and Steam description in Russian and English. Credit Orrie and vexo in the description. Keep working materials outside the release folder. Leave gameplay, localisation and other mods unchanged.

## Seven row templates

The Workshop item `3339549399` defines seven overrides in `interface/ui_overhaul_qhd_tiny_options.gui`. All 21 sprite and font references resolve in the installed Proper 4K UI. The first five rows originate in `interface/planet_view.gui`, the sixth in `interface/starbase_view.gui` and the seventh in `interface/megastructure_selection.gui`. Ship only these seven top-level definitions.

| Template | Proper 4K | Target | Preserve |
|---|---|---|---|
| `planet_deposit_entry` | 770 × 115 | 770 × 61 | Features, rare and blocker frames, clearing cost and button |
| `planet_construction_entry` | 774 × 122 | 774 × 61 | Building icon, name, cost and build action |
| `planet_designation_entry` | 774 × 142 | 774 × 61 | Planet designation and selection |
| `planet_district_construction_entry` | 774 × 230 | 774 × 61 | District, cost and construction |
| `planet_zone_construction_entry` | 774 × 180 | 774 × 61 | District specialization, cost and selection |
| `starbase_view_buildable_component_list_entry` | 774 × 90 | 774 × 61 | Station module or building, cost and order |
| `megastructure_selection_window_entry` | 1368 × 171 | 1368 × 68 | Megastructure, cost, selection and upgrade indicator |

Dimensions are in GUI units. Multiplying the Tiny row heights of 34 and 38 by 1.8 and rounding gives 61 and 68. Use the widths from Proper 4K UI. The planet sidebar allows 810 − 36 = 774 units. Keep the feature row at 770. Replace references to variables from other GUI files with values or local constants defined in the same file.

## List behaviour

- Place the icon on the left, followed by the name on the same line. Align the cost and available actions to the right. Give unused cost space to the name when no cost applies. Standard game truncation is acceptable for long names. Keep prices, resource icons and click targets distinct.
- Retain the names, types and nesting of elements populated by the engine. As in Tiny Options, hide multiline effects and `details` from the visible row while preserving bindings and standard tooltips. Separate feature selection from `clear_blocker_button`. Keep `selected`, `button` and `upgrade_icon` for megastructures.
- Position and scale icons using the dimensions of Proper 4K UI assets. The 1.8 factor applies to original Tiny dimensions. Avoid multiplying enlarged fonts, artwork and dimensionless `scale` values again. Decorative elements must pass clicks through.
- Preserve the parent window size, list spacing and native scrolling. District grids, ship selection, queues and events are out of scope. [BPVR_CZRM_4K](../BPVR_CZRM_4K/README_EN.md) and [RBG_ESS_4K](../RBG_ESS_4K/README_EN.md) change different templates. Test them together without adding them as dependencies.

## Verification and acceptance

**Before launching the game**

1. Check both descriptors and package contents. Parse the GUI with the repository parser, verify the exact set of seven unique template names and check required bindings against the installed Proper 4K UI files. Resolve constants, fonts and sprites with both Tiny mods absent.
2. Check the dimensions in the table and the bounds of names, costs, icons and buttons, accounting for anchoring and scaling. Confirm that adjacent rows cannot intercept each other's clicks. Check for overlapping overrides with the two 4K mods above and with Compact Outliner 4K once available.

**In-game checks by the player**

1. Open all seven lists at 3840 × 2400 and, where possible, 3840 × 2160 at 100% scale. Compare the same lists with Compact Options 4K disabled. Long lists must show more rows and still scroll to the final item.
2. Check English and Russian names, long text, multi-resource costs, tooltips and disabled actions. Select the first, adjacent and last rows after scrolling. Test blocker clearing, construction, designation changes and megastructure selection. Each action must affect the selected object.
3. Repeat the planet checks with BPVR_CZRM_4K and the station checks with RBG_ESS_4K. Compare `logs/error.log` with a baseline run. Acceptance requires all seven lists to work without overlaps, missing actions or new errors attributable to this mod.
