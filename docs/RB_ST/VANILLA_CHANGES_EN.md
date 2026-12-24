# Soviet Technologies — affected game files

## Contents

- [Ship and station sections](#ship-and-station-sections)
- [Edict, technology and localisation](#edict-technology-and-localisation)
- [Standard hulls and components](#standard-hulls-and-components)
- [Designer and load order](#designer-and-load-order)
- [Global settings](#global-settings)
- [History before 2.0.0](#history-before-200)
  - [Vivarium capacity](#vivarium-capacity)
  - [Conquest focus tasks](#conquest-focus-tasks)
  - [Fleet limits](#fleet-limits)
  - [Ship upgrade time](#ship-upgrade-time)
  - [Soviet hulls and equipment](#soviet-hulls-and-equipment)
  - [Deep Space Citadels](#deep-space-citadels)
  - [Ship designer interface](#ship-designer-interface)
    - [Dimensions and fill order](#dimensions-and-fill-order)
    - [Boundary cases and verification](#boundary-cases-and-verification)

## Ship and station sections

Version 2.0.3 for Stellaris 4.6.2 (`v4.6.*`). [Русская версия](VANILLA_CHANGES_RU.md)

The mod adds 43 sections prefixed with `RB_ST_` to 13 standard ship sizes. Vanilla sections remain available. Slot positions were checked against `00_ship_sizes.txt`, `00_starbases.txt`, `01_colossi.txt`, `18_juggernauts.txt` and `00_space_citadel.txt` in `common/ship_sizes/`.

| Type and mod file | File in `common/section_templates/` | Sections | Positions and lower slots per section |
|---|---|---:|---|
| [`corvette`](../../RB_ST/mod/common/section_templates/rb_st_corvette.txt) | `corvette.txt` | 2 | `mid` — 10 S + 80 A |
| [`frigate`](../../RB_ST/mod/common/section_templates/rb_st_frigate.txt) | `corvette.txt` | 1 | `mid` — 10 S + 80 A |
| [`destroyer`](../../RB_ST/mod/common/section_templates/rb_st_destroyer.txt) | `destroyer.txt` | 6 | `bow` — 15 S<br>`stern` — 80 A |
| [`cruiser`](../../RB_ST/mod/common/section_templates/rb_st_cruiser.txt) | `cruiser.txt` | 9 | `bow` — 10 M<br>`mid` — 10 M<br>`stern` — 80 A |
| [`battleship`](../../RB_ST/mod/common/section_templates/rb_st_battleship.txt) | `battleship.txt` | 10 | `bow` — 10 L<br>`mid` — 10 L<br>`stern` — 80 A |
| [`titan`](../../RB_ST/mod/common/section_templates/rb_st_titan.txt) | `titan.txt` | 3 | `bow` — 15 L<br>`mid` — 15 L<br>`stern` — 80 A |
| [`juggernaut`](../../RB_ST/mod/common/section_templates/rb_st_juggernaut.txt) | `juggernaut.txt` | 1 | `core` — 35 L + 80 A |
| [`military_station_small`](../../RB_ST/mod/common/section_templates/rb_st_military_station_small.txt) | `other.txt` | 6 | `west`, `east` — 10 M + 80 A |
| [`ion_cannon`](../../RB_ST/mod/common/section_templates/rb_st_ion_cannon.txt) | `starbase.txt` | 1 | `ship` — 15 L + 80 A |
| [`colossus`](../../RB_ST/mod/common/section_templates/rb_st_colossus.txt) | `colossus.txt` | 1 | `ship` — 15 L |
| [`starbase_deep_space_citadel_1`](../../RB_ST/mod/common/section_templates/rb_st_starbase_deep_space_citadel_1.txt) | `space_citadel.txt` | 1 | `core` — 15 L + 80 A |
| [`starbase_deep_space_citadel_2`](../../RB_ST/mod/common/section_templates/rb_st_starbase_deep_space_citadel_2.txt) | `space_citadel.txt` | 1 | `core` — 20 L + 80 A |
| [`starbase_deep_space_citadel_3`](../../RB_ST/mod/common/section_templates/rb_st_starbase_deep_space_citadel_3.txt) | `space_citadel.txt` | 1 | `core` — 30 L + 80 A |

The original key `CORVETTE_MID_M1S1` belongs to the frigate. Each platform variant fits either side. Two Soviet sections provide a total of 160 A. Citadels gain a section at each of the three standard stages. Construction, events, ship sizes and reactors retain their original definitions.

The sections retain their models, icons, tags, 170 upper slots and mounts, and conditional costs. Platforms use `@defense_platform_section_cost` and `@halved_alloy_to_food_cost_ratio` from `common/scripted_variables/03_scripted_variables_ships.txt` and `common/scripted_variables/08_scripted_variables_biogenesis.txt`. AI selection weight is zero. The 22 sections with 60 A in 1.0.4 have 80 A each. The other 21 sections have no A slots.

## Edict, technology and localisation

The [edict](../../RB_ST/mod/common/edicts/rb_st_edicts.txt) `rb_st_soviet_sections` is available to a human player without `rb_st_soviet_technology`. Enacting it grants that technology to the empire through `give_technology`. All 43 sections require it in `prerequisites`. Access continues after the one-day edict expires.

Four variants use `AND` to combine the edict technology with the original condition. `CRUISER_BOW_M1S2` and `CRUISER_MID_M2S2` require `tech_torpedoes_1`. `BATTLESHIP_BOW_M2S4` retains the choice of seven technologies through `OR`. `MISSILE_MILITARY_STATION_SECTION` retains the original `OR` and `AND` tree. The game controls access to the hulls themselves.

The [technology](../../RB_ST/mod/common/technology/rb_st_technology.txt) uses `@tier1cost1` from `common/scripted_variables/00_scripted_variables.txt` and `gfx/interface/icons/technologies/tech_corvettes.dds`. It has no starting grant, zero research weight and reverse engineering disabled. The edict uses `GFX_edict_type_policy` from `interface/main.gfx`.

The [Russian](../../RB_ST/mod/localisation/russian/rb_st_l_russian.yml) and [English](../../RB_ST/mod/localisation/english/rb_st_l_english.yml) descriptions reference `SHIP_DESIGNER` from `main_1_l_*.yml`. Red [Russian](../../RB_ST/mod/localisation/russian/rb_st_sections_l_russian.yml) and [English](../../RB_ST/mod/localisation/english/rb_st_sections_l_english.yml) names reference keys from `ship_sections_l_*.yml`, `apocalypse_l_*.yml` and `biogenesis_l_*.yml`. The Russian adjective agrees with each original name.

## Standard hulls and components

Version 2.0.3 uses standard hull sizes from `common/ship_sizes/00_ship_sizes.txt` and `common/scripted_variables/03_scripted_variables_ships.txt`. The `size_multiplier` values for corvettes, frigates and destroyers are 5, 8 and 10. Combat computers and cloaking use `common/component_templates/00_utilities_roles.txt` and `common/component_templates/00_utilities_aux_first_contact.txt`. The package contains no separate equipment, reactors or citadel upgrade chains. The game handles construction and conquest focus tasks.

## Designer and load order

The [designer](../../RB_ST/mod/interface/ship_designer.gui) overrides `interface/ship_designer.gui` using Proper 4K UI 0.1 as its baseline. At screen width 3840, `section_entries_per_row` is 4. Counts for row widths 1944, 2610 and 3249 are 3, 4 and 5. Required components and the main 3D view retain the dependency’s layout.

At UI widths of 3456 pixels and above, `ship_design_entry` in the bottom strip measures 360 × 200 pixels. The name field is 297 pixels wide, the preview 356, the selection frame 378 and the click area 364. The strip retains its dimensions and scrolling behaviour. [Card dimensions](TZ_DESIGN_CARDS_EN.md#card-dimensions)

The [name width setting](../../RB_ST/mod/unchecked_defines/rb_st_ship_name_width.txt) overrides `NInterface.SHIP_NAME_CAP_LENGTH` from `unchecked_defines/00_interface.txt`. Stellaris and Proper 4K UI set it to 175. RB_ST sets it to 297 at all resolutions and leaves `SHIP_NAME_SIZE_MAX` unchanged. The effects on design name entry and fleet renaming need [in-game verification](TZ_DESIGN_NAME_INPUT_EN.md#verification).

The `sections` area is centered 120 pixels to the right of the viewport center. Each `section_instance_entry` is 530 pixels wide. The `weapon_slots` and `utility_slots` grids use `min_component_slots` of 11 × 11 with a pitch of 44 and no scrolling. Both decorative five-column overlays are hidden. The shared `component_slot` is 42 × 42 with a layer scale of 0.40. This affects standard sections and fauna. The separate fauna grids retain their pitch.

Both `grabbed_icon` layers use scale 0.5 and offset (−29, −29). The sprites use dimensions supplied by `interface/ship_designer.gfx` and the Proper 4K UI textures. The mod does not override these files. [Dimensions and bindings](TZ_PROPER_4K_UI_EN.md#grids-and-pointer)

Load order — UI Overhaul Dynamic → UI Overhaul Dynamic - Improved Text → Proper 4K UI (x1.8) for UIOD → Soviet Technologies. Set UI scale to 100%. Disable RB_ST_EXP. [In-game checks](TZ_PROPER_4K_UI_EN.md#in-game-acceptance).

## Global settings

[Files in common/defines](../../RB_ST/mod/common/defines/) override four settings from `common/defines/00_defines.txt`. A [separate variable](../../RB_ST/mod/common/scripted_variables/000_rb_st_vivarium.txt) sets the second vivarium cap before `common/scripted_variables/07_scripted_variables_grand_archive.txt` loads.

| Setting | Stellaris | RB_ST |
|---|---:|---:|
| `NGameplay.COMMAND_LIMIT_MAX` | 1,000 | 8,000 |
| `NGameplay.NAVAL_CAPACITY_MAX` | 9,999 | 80,000 |
| `NEconomy.FLEET_UPGRADE_TIME_COST_MULT` | 0.50 | 0.01 |
| `NGameplay.MAX_VIVARIUM_CAPACITY` | 1,000 | 100,000 |
| `@max_vivarium_capacity` | 1,000 | 100,000 |

The settings apply to all empires regardless of the edict. Higher caps alone grant no extra capacity. The Grand Archive still contributes 250 slots (`@grand_archive_vivarium_capacity`). In `common/script_values/05_script_values_grand_archive.txt`, `get_vivarium_capacity` rounds down and applies the cap. The `get_vivarium_slots_left` function uses that result to calculate available slots. Both functions remain unchanged.

## History before 2.0.0

The following sections describe the earlier implementation. File paths refer to the corresponding releases.

### Vivarium capacity

RB_ST 1.0.4 raises the limit from 1,000 to 100,000 in both the engine and the game scripts. [Specification and checks](TZ_VIVARIUM_EN.md)

| Stellaris 4.6.2 file | Use |
|---|---|
| `common/defines/00_defines.txt` | The RB_ST override (`common/defines/rb_st_vivarium.txt`) sets `NGameplay.MAX_VIVARIUM_CAPACITY = 100000`. |
| `common/scripted_variables/07_scripted_variables_grand_archive.txt` | The RB_ST variable file (`common/scripted_variables/000_rb_st_vivarium.txt`) sorts before the vanilla file and sets only `@max_vivarium_capacity = 100000`. The value of `@grand_archive_vivarium_capacity` remains 250. |
| `common/script_values/05_script_values_grand_archive.txt` | The standard `get_vivarium_capacity` calculation applies the new limit after bonuses and rounding down. `get_vivarium_slots_left` uses that result to calculate free capacity. Both functions remain unchanged. |

### Conquest focus tasks

In RB_ST 1.0.3 the mod's on-action file (`common/on_actions/rb_st_focus.txt`) adds event `rb_st_focus.1` (`events/rb_st_focus_events.txt`) to `on_ship_built` from `common/on_actions/00_on_actions.txt`. It handles only the [six Soviet hulls](TZ_FOCUS_COUNTERS_EN.md#counters). This feature leaves all vanilla files intact.

| Stellaris 4.6.2 file | Use |
|---|---|
| `events/focus_events_1.txt` | Vanilla counter initialization in `focus.5` and eligibility conditions from `focus.15`, `focus.605`, `focus.625`, `focus.705`, `focus.710`, `focus.715`. Vanilla events handle ordinary hulls. |
| `common/country_focus/focus_cards/00_conquest_focus_cards.txt` | The mod checks and increments the variables read by cards 110, 115, 210, 525, 530 and 535. For titans and juggernauts it uses the card variable names because the checks in events `focus.710` and `focus.715` use different names. |
| `common/scripted_variables/09_scripted_variables_focus.txt` | The `@focus_goal_built_*` thresholds cap progress when construction finishes. |

### Fleet limits

RB_ST overrides two entries in the `NGameplay` block of the game's `common/defines/00_defines.txt`. It raises `COMMAND_LIMIT_MAX` from 1,000 to 5,000 and `NAVAL_CAPACITY_MAX` from 9,999 to 40,000. Mod definition (`common/defines/rb_st_fleet_limits.txt`)

### Ship upgrade time

The game sets `NEconomy.FLEET_UPGRADE_TIME_COST_MULT` to `0.50` in `common/defines/00_defines.txt`. RB_ST sets it to `0.01` for all empires. Mod definition (`common/defines/rb_st_fleet_upgrade_time.txt`)

### Soviet hulls and equipment

Since 0.0.7, `rb_st_planned_economy` uses the standard `effect` and `on_disabled` handlers, following `auto_hunker_down` in `common/edicts/00_edicts.txt`. All ten new hulls check `rb_st_soviet_tech` in `potential_country`. Edict (`common/edicts/rb_st_edicts.txt`) · Ship sizes (`common/ship_sizes/rb_st_hulls.txt`)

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

In 0.0.9, `common/ship_sizes/rb_st_vanilla_hulls.txt` overrides ten original IDs from the four `ship_sizes` files listed above. Each definition adds the absence of `rb_st_soviet_tech` to `potential_country`. The override filename sorts after the source filenames. When reviewing duplicate-key messages, check the file selected for the definition. RB_ST overrides (`common/ship_sizes/rb_st_vanilla_hulls.txt`)

### Deep Space Citadels

| Source files under `common/` | Use or override in RB_ST 0.0.13 |
|---|---|
| `ship_sizes/00_space_citadel.txt`, `section_templates/space_citadel.txt` | Three hull pairs and three Soviet sections. The edict flag selects each stage’s available hull in `potential_country`. Refit conditions refer to the hull of the same stage and family. |
| `megastructures/19_deep_space_citadel.txt`, `starbase_levels/04_space_citadel_levels.txt` | Two construction sites and two upgrade paths. Both families of completed stations and construction sites count toward the system limit. The build menu uses the stock texture from `interface/megastructure_selection.gfx`. |
| `component_templates/00_{biogenesis_utilities,utilities_reactors,utilities_roles,dsc_auras,utilities_auras,weapons_extra_large,weapons_archaeotechnology,biogenesis_weapons,weapons_projectile}.txt` | Reactors, computers, auras and stock weapons. Eight large autocannon variants extend the stock starbase exclusion to the new hulls. |
| `scripted_triggers/05_scripted_triggers_biogenesis.txt`, `scripted_triggers/09_scripted_triggers_nomads.txt`, `game_rules/00_rules.txt` | Citadel station and hull recognition, nomad restrictions and ship repairs. Platform and Ion Cannon construction checks in the two stock hull files also recognize the Soviet family. |
| `buildings/22_biogenesis_buildings.txt`, `script_values/06_script_values_biogenesis.txt` | RB_ST reads the Citadel Uplink from PIF and extends its two stage III tooltip checks. PIF supplies the building's settings and inline scripts. The job multiplier uses the highest stage of either family in the system. [PIF building definition](../../PIF/common/buildings/pif_22_biogenesis_buildings_building_citadel_uplink.txt) |
| `static_modifiers/23_static_modifiers_biogenesis.txt`, `governments/councilors/05_biogenesis_councilors.txt` | Five defensive station modifiers and the councilor’s hull bonus apply to the corresponding Soviet hulls. |

[Acceptance checks](TZ_DEEP_SPACE_CITADELS_EN.md#acceptance-checks)

### Ship designer interface

In versions 0.0.3 and 0.0.4, UI Overhaul Dynamic (Workshop ID `1623423360`) supplied `interface/ship_designer.gui`. The game requests a direct `gridBoxType` child named `utility_slots` from `section_instance_entry`. A separate element, `ship_designer_black_fade_lower`, draws the empty slot outlines.

In 0.0.5 RB_ST ships a copy of this UI Overhaul Dynamic file. The regular section template `section_instance_entry` adds the `right_horizontal_slider_thick` horizontal scrollbar, smooth scrolling, clipping to the window bounds and a transparent `GFX_invisible` background. The dependency defines the scrollbar in `interface/ui_overhaul_qhd-gfx/ui_overhaul_qhd_scrollbar.gui`. Both grids remain direct children of the section. RB_ST layout (`interface/ship_designer.gui`) · [Experiment specification](TZ_SECTION_NAVIGATION_EN.md)

The vanilla lower grid specifies `max_slots_horizontal = 3` and `max_slots_vertical = 5`. The original UI Overhaul Dynamic grid specifies only `max_slots_horizontal = 5`. A separate setting, `min_component_slots`, has both coordinates set to 5.

Version 0.0.6 changes the spacing of the `sections` list and the geometry of `section_instance_entry`. The lower grid starts with `max_slots_horizontal` set to 10. The game overwrites it with the calculated column count on section selection. At a pitch of 49, the declared left bound is −123. Including 12 units of left padding, the calculated first column starts 12 units inside that bound for 50 slots and 37 units inside for 45. A compact section starts at X = 12 relative to the original window position. A small initial grid rectangle allows testing how the window measures its occupied cells. The actual scrollbar limits require in-game verification. [Scroll range and spacing adjustments](TZ_SECTION_NAVIGATION_EN.md#scroll-range-and-spacing-adjustments)

Versions 0.0.1 and 0.0.2 overrode this file to test scrolling. The scrolling area in version 0.0.2 used `GFX_invisible` from `interface/main.gfx` as its background. [Changelog](CHANGELOG_EN.md)

In 0.0.7 the lower grid reserves a 19-column horizontal range for the Juggernaut's 95 slots. The initial left bounds are −308, −343 and −392 at pitches of 44, 49 and 56 respectively. Access to the first and last columns requires in-game verification.

#### Dimensions and fill order

On section selection, the designer processes two groups. Weapons go to the upper grid. Defenses and auxiliaries share the lower grid. For each group it first counts the matching slots `N`, including unequipped slots, then walks the section's slots again with the same filter to create the cells. The installed component is looked up when populating the cell. In the 0.0.3 test an empty Soviet Interceptor design had 45 lower slots, with its three weapon mounts counted separately.

The game reads both coordinates of `min_component_slots`. It clamps them to `x = max(1, x)` and `y = max(1, y)`, then writes the width `W = max(x, ceil(N / x))` and the row capacity `H = y` into the live grid. Width stays at `x` up to and including `N = x²`, then grows. For 45 slots, the smallest calculated width obtainable by varying `x` is seven.

The designer inserts cells in section slot order. The default lower grid starts with index `i = 0` at the bottom left, moving right, then up. The column is `i % W` and the row is `floor(i / W)`. The upper grid starts at the top left. The designer centers each grid horizontally after calculating its width. At a pitch of 49 UI units, growing from five to nine columns moves the left edge 98 units to the left. UI scaling affects the pitch and the on-screen cell size.

With `add_horizontal = no`, insertion fills one column at a time. The column is `floor(i / H)` and the row is `i % H`. In either mode, insertion outside `W × H` returns failure. For example, `N = 45, x = 5, y = 3` yields nine columns and three rows, with room for only 27 buttons. The capacity check itself does not activate scrolling.

In build 4.6.2 (9281), the `gridBoxType` parser (RVA `0x1E23300`) passes `verticalScrollbar` and `horizontalScrollbar` to the common handler (RVA `0x1DC9840`). Neither the common handler nor the game-specific extension binds a scrollbar to the grid. UI Overhaul Dynamic's scrolling ship class list puts the scrollbar on the `ship_grid_window` container around `ship_sizes_grid`. Applying the same nesting to the equipment grid in prototype 0.0.2 broke the slot binding.

#### Boundary cases and verification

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
