# Soviet Technologies — affected game files

## Contents

- [Soviet hulls and equipment](#soviet-hulls-and-equipment)
- [Deep Space Citadels](#deep-space-citadels)
- [Ship designer interface](#ship-designer-interface)
  - [Dimensions and fill order](#dimensions-and-fill-order)
  - [Boundary cases and verification](#boundary-cases-and-verification)

## Soviet hulls and equipment

Since 0.0.7, `rb_st_planned_economy` uses the standard `effect` and `on_disabled` handlers, following `auto_hunker_down` in `common/edicts/00_edicts.txt`. All ten new hulls check `rb_st_soviet_tech` in `potential_country`. [Edict](../../RB_ST/mod/common/edicts/rb_st_edicts.txt) · [Ship sizes](../../RB_ST/mod/common/ship_sizes/rb_st_hulls.txt)

| Source data under `common/` | Use in RB_ST |
|---|---|
| `ship_sizes/{00_ship_sizes,00_starbases,01_colossi,18_juggernauts}.txt` | Technology, models, required equipment, construction and stock availability. |
| `section_templates/{corvette,destroyer,cruiser,battleship,titan,juggernaut,other,starbase,colossus}.txt` | Forty sections retain the matching hull positions, weapons, models and technology requirements. The specification defines the lower slot counts. |
| `component_templates/00_{biogenesis_utilities,biogenesis_weapons,utilities_auras,utilities_aux_first_contact,utilities_reactors,utilities_roles,utilities_thrusters,weapons_archaeotechnology,weapons_extra_large,weapons_planet_killer}.txt`, `component_templates/weapon_components.csv` | Compatible hulls, component upgrade paths and special weapon stats. |
| `scripted_variables/02_scripted_variables_component_cost.txt` | Each Soviet reactor multiplies its corresponding stock power constant by two. |
| `scripted_triggers/07_scripted_triggers_ships.txt` | Stock hull groups for reactors, thrusters, computers and other equipment. Hull construction rules retain their stock references. |
| `scripted_triggers/01_scripted_triggers_planet_killers.txt`, `on_actions/01_planet_destruction.txt` | Target checks and order handlers for eight new Colossus weapon keys. |
| `starbase_levels/01_juggernauts.txt` | The cloned mobile starbase level references the Soviet Juggernaut. |

The generator reads vanilla ships, sections and equipment from the installed game. The mod ships its own definitions and uses stock ship limit rules. [Generation rules](../../Instruments/RB_ST_Hulls/README_EN.md) · [Section table](TZ_SOVIET_HULLS_EN.md#hulls-and-sections)

Since 0.0.8 the localization covers the `shipsize_*` registry in the game's `logs/script_documentation/modifiers.log` and five startup lookup keys per hull from `setup.log`. Stat names reference the game localization, including `localisation/english/modifiers_1_l_english.yml` and its Russian counterpart. [Modifier suffixes and agreement rules](../../Instruments/RB_ST_Hulls/localization_rules.json)

In 0.0.9, `common/ship_sizes/rb_st_vanilla_hulls.txt` overrides ten original IDs from the four `ship_sizes` files listed above. Each definition adds the absence of `rb_st_soviet_tech` to `potential_country`. The override filename sorts after the source filenames. When reviewing duplicate-key messages, check the file selected for the definition. [RB_ST overrides](../../RB_ST/mod/common/ship_sizes/rb_st_vanilla_hulls.txt)

## Deep Space Citadels

| Source files under `common/` | Use or override in RB_ST 0.0.13 |
|---|---|
| `ship_sizes/00_space_citadel.txt`, `section_templates/space_citadel.txt` | Three hull pairs and three Soviet sections. The edict flag selects each stage’s available hull in `potential_country`. Refit conditions refer to the hull of the same stage and family. |
| `megastructures/19_deep_space_citadel.txt`, `starbase_levels/04_space_citadel_levels.txt` | Two construction sites and two upgrade paths. Both families of completed stations and construction sites count toward the system limit. The build menu uses the stock texture from `interface/megastructure_selection.gfx`. |
| `component_templates/00_{biogenesis_utilities,utilities_reactors,utilities_roles,dsc_auras,utilities_auras,weapons_extra_large,weapons_archaeotechnology,biogenesis_weapons,weapons_projectile}.txt` | Reactors, computers, auras and stock weapons. Eight large autocannon variants extend the stock starbase exclusion to the new hulls. |
| `scripted_triggers/05_scripted_triggers_biogenesis.txt`, `scripted_triggers/09_scripted_triggers_nomads.txt`, `game_rules/00_rules.txt` | Citadel station and hull recognition, nomad restrictions and ship repairs. Platform and Ion Cannon construction checks in the two stock hull files also recognize the Soviet family. |
| `buildings/22_biogenesis_buildings.txt`, `script_values/06_script_values_biogenesis.txt` | RB_ST reads the Citadel Uplink from PIF and extends its two stage III tooltip checks. PIF supplies the building's settings and inline scripts. The job multiplier uses the highest stage of either family in the system. [PIF building definition](../../PIF/common/buildings/pif_22_biogenesis_buildings_building_citadel_uplink.txt) |
| `static_modifiers/23_static_modifiers_biogenesis.txt`, `governments/councilors/05_biogenesis_councilors.txt` | Five defensive station modifiers and the councilor’s hull bonus apply to the corresponding Soviet hulls. |

[Acceptance checks](TZ_DEEP_SPACE_CITADELS_EN.md#acceptance-checks)

## Ship designer interface

In versions 0.0.3 and 0.0.4, UI Overhaul Dynamic (Workshop ID `1623423360`) supplied `interface/ship_designer.gui`. The game requests a direct `gridBoxType` child named `utility_slots` from `section_instance_entry`. A separate element, `ship_designer_black_fade_lower`, draws the empty slot outlines.

In 0.0.5 RB_ST ships a copy of this UI Overhaul Dynamic file. The regular section template `section_instance_entry` adds the `right_horizontal_slider_thick` horizontal scrollbar, smooth scrolling, clipping to the window bounds and a transparent `GFX_invisible` background. The dependency defines the scrollbar in `interface/ui_overhaul_qhd-gfx/ui_overhaul_qhd_scrollbar.gui`. Both grids remain direct children of the section. [RB_ST layout](../../RB_ST/mod/interface/ship_designer.gui) · [Experiment specification](TZ_SECTION_NAVIGATION_EN.md)

The vanilla lower grid specifies `max_slots_horizontal = 3` and `max_slots_vertical = 5`. The original UI Overhaul Dynamic grid specifies only `max_slots_horizontal = 5`. A separate setting, `min_component_slots`, has both coordinates set to 5.

Version 0.0.6 changes the spacing of the `sections` list and the geometry of `section_instance_entry`. The lower grid starts with `max_slots_horizontal` set to 10. The game overwrites it with the calculated column count on section selection. At a pitch of 49, the declared left bound is −123. Including 12 units of left padding, the calculated first column starts 12 units inside that bound for 50 slots and 37 units inside for 45. A compact section starts at X = 12 relative to the original window position. A small initial grid rectangle allows testing how the window measures its occupied cells. The actual scrollbar limits require in-game verification. [Scroll range and spacing adjustments](TZ_SECTION_NAVIGATION_EN.md#scroll-range-and-spacing-adjustments)

Versions 0.0.1 and 0.0.2 overrode this file to test scrolling. The scrolling area in version 0.0.2 used `GFX_invisible` from `interface/main.gfx` as its background. [Changelog](CHANGELOG_EN.md)

In 0.0.7 the lower grid reserves a 19-column horizontal range for the Juggernaut's 95 slots. The initial left bounds are −308, −343 and −392 at pitches of 44, 49 and 56 respectively. Access to the first and last columns requires in-game verification.

### Dimensions and fill order

On section selection, the designer processes two groups. Weapons go to the upper grid. Defenses and auxiliaries share the lower grid. For each group it first counts the matching slots `N`, including unequipped slots, then walks the section's slots again with the same filter to create the cells. The installed component is looked up when populating the cell. In the 0.0.3 test an empty Soviet Interceptor design had 45 lower slots, with its three weapon mounts counted separately.

The game reads both coordinates of `min_component_slots`. It clamps them to `x = max(1, x)` and `y = max(1, y)`, then writes the width `W = max(x, ceil(N / x))` and the row capacity `H = y` into the live grid. Width stays at `x` up to and including `N = x²`, then grows. For 45 slots, the smallest calculated width obtainable by varying `x` is seven.

The designer inserts cells in section slot order. The default lower grid starts with index `i = 0` at the bottom left, moving right, then up. The column is `i % W` and the row is `floor(i / W)`. The upper grid starts at the top left. The designer centers each grid horizontally after calculating its width. At a pitch of 49 UI units, growing from five to nine columns moves the left edge 98 units to the left. UI scaling affects the pitch and the on-screen cell size.

With `add_horizontal = no`, insertion fills one column at a time. The column is `floor(i / H)` and the row is `i % H`. In either mode, insertion outside `W × H` returns failure. For example, `N = 45, x = 5, y = 3` yields nine columns and three rows, with room for only 27 buttons. The capacity check itself does not activate scrolling.

In build 4.6.2 (9281), the `gridBoxType` parser (RVA `0x1E23300`) passes `verticalScrollbar` and `horizontalScrollbar` to the common handler (RVA `0x1DC9840`). Neither the common handler nor the game-specific extension binds a scrollbar to the grid. UI Overhaul Dynamic's scrolling ship class list puts the scrollbar on the `ship_grid_window` container around `ship_sizes_grid`. Applying the same nesting to the equipment grid in prototype 0.0.2 broke the slot binding.

### Boundary cases and verification

The following sizes apply to the installed UI Overhaul Dynamic layout (`x = y = 5`, row-first). The last column lists interactive cells per row, starting at the bottom.

| Lower slots | Calculated width | Cells per occupied row |
|---|---:|---|
| 4, stock Interceptor | 5 | 4 |
| 21 | 5 | 5, 5, 5, 5, 1 |
| 25, Juggernaut | 5 | 5, 5, 5, 5, 5 |
| 26 | 6 | 6, 6, 6, 6, 2 |
| 31 | 7 | 7, 7, 7, 7, 3 |
| 41 | 9 | 9, 9, 9, 9, 5 |
| 45, Soviet Interceptor | 9 | 9, 9, 9, 9, 9 |
| 46 | 10 | 10, 10, 10, 10, 6 |

With `x = 5, y = 9, add_horizontal = no`, 45 cells occupy five columns of nine. The same settings put the stock corvette's four cells in one column and the Juggernaut's 25 cells in three columns of 9, 9 and 7. With the default row-first order, raising only `y` to 9 leaves the Soviet Interceptor with five occupied rows of nine.

The analysis covered section slot filtering and insertion (RVA `0x11F09F0`), sizing and centering (`0x11EFA40`), and coordinate selection and capacity checks (`0x3C8D60`) in Stellaris 4.6.2 (9281). The model was checked for 0–250 slots, six parameter pairs, and both fill directions. In-game screenshots confirm the default layouts for 4, 25, and 45 lower slots. The other counts and the column-first configuration were checked by calculation.
