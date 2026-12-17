# RB_ST_EXP — Affected Stellaris objects

## Contents

- [Ship and station sections](#ship-and-station-sections)
- [Edict, technology and localisation](#edict-technology-and-localisation)
- [Ship designer](#ship-designer)
  - [Icon under the cursor](#icon-under-the-cursor)
  - [Grid without scrolling](#grid-without-scrolling)
  - [Centering and scrolling](#centering-and-scrolling)
  - [How dragging works](#how-dragging-works)
  - [Can a list host the section](#can-a-list-host-the-section)
  - [Standalone slider and section offset](#standalone-slider-and-section-offset)
  - [Scroll position retention](#scroll-position-retention)
- [Global settings](#global-settings)

## Ship and station sections

Version 0.0.11 for Stellaris 4.6.2 (`v4.6.*`). [Русская версия](VANILLA_CHANGES_RU.md)

The [generator](../../Instruments/RB_ST_EXP_Sections/README_EN.md) adds 43 sections prefixed with `RB_ST_EXP_` to 13 standard ship sizes. Vanilla sections remain available. Slot positions were checked against `00_ship_sizes.txt`, `00_starbases.txt`, `01_colossi.txt`, `18_juggernauts.txt` and `00_space_citadel.txt` in `common/ship_sizes/`.

| Type and mod file | File in `common/section_templates/` | Sections | Positions and lower slots per section |
|---|---|---:|---|
| [`corvette`](../../RB_ST_EXP/mod/common/section_templates/rb_st_exp_corvette.txt) | `corvette.txt` | 2 | `mid` — 10 S + 80 A |
| [`frigate`](../../RB_ST_EXP/mod/common/section_templates/rb_st_exp_frigate.txt) | `corvette.txt` | 1 | `mid` — 10 S + 80 A |
| [`destroyer`](../../RB_ST_EXP/mod/common/section_templates/rb_st_exp_destroyer.txt) | `destroyer.txt` | 6 | `bow` — 15 S<br>`stern` — 80 A |
| [`cruiser`](../../RB_ST_EXP/mod/common/section_templates/rb_st_exp_cruiser.txt) | `cruiser.txt` | 9 | `bow` — 10 M<br>`mid` — 10 M<br>`stern` — 80 A |
| [`battleship`](../../RB_ST_EXP/mod/common/section_templates/rb_st_exp_battleship.txt) | `battleship.txt` | 10 | `bow` — 10 L<br>`mid` — 10 L<br>`stern` — 80 A |
| [`titan`](../../RB_ST_EXP/mod/common/section_templates/rb_st_exp_titan.txt) | `titan.txt` | 3 | `bow` — 15 L<br>`mid` — 15 L<br>`stern` — 80 A |
| [`juggernaut`](../../RB_ST_EXP/mod/common/section_templates/rb_st_exp_juggernaut.txt) | `juggernaut.txt` | 1 | `core` — 35 L + 80 A |
| [`military_station_small`](../../RB_ST_EXP/mod/common/section_templates/rb_st_exp_military_station_small.txt) | `other.txt` | 6 | `west`, `east` — 10 M + 80 A |
| [`ion_cannon`](../../RB_ST_EXP/mod/common/section_templates/rb_st_exp_ion_cannon.txt) | `starbase.txt` | 1 | `ship` — 15 L + 80 A |
| [`colossus`](../../RB_ST_EXP/mod/common/section_templates/rb_st_exp_colossus.txt) | `colossus.txt` | 1 | `ship` — 15 L |
| [`starbase_deep_space_citadel_1`](../../RB_ST_EXP/mod/common/section_templates/rb_st_exp_starbase_deep_space_citadel_1.txt) | `space_citadel.txt` | 1 | `core` — 15 L + 80 A |
| [`starbase_deep_space_citadel_2`](../../RB_ST_EXP/mod/common/section_templates/rb_st_exp_starbase_deep_space_citadel_2.txt) | `space_citadel.txt` | 1 | `core` — 20 L + 80 A |
| [`starbase_deep_space_citadel_3`](../../RB_ST_EXP/mod/common/section_templates/rb_st_exp_starbase_deep_space_citadel_3.txt) | `space_citadel.txt` | 1 | `core` — 30 L + 80 A |

The original key `CORVETTE_MID_M1S1` belongs to the frigate. Each platform variant fits either side. Two Soviet sections provide a total of 160 A. Citadels gain a section at each of the three standard stages. Construction, events, ship sizes and reactors retain their original definitions.

The sections retain their models, icons, tags, 170 upper slots and mounts, and conditional costs. Platforms use `@defense_platform_section_cost` and `@halved_alloy_to_food_cost_ratio` from `common/scripted_variables/03_scripted_variables_ships.txt` and `common/scripted_variables/08_scripted_variables_biogenesis.txt`. AI selection weight is zero. The 22 sections with 60 A in RB_ST have 80 A each. The other 21 sections have no A slots.

## Edict, technology and localisation

The [edict](../../RB_ST_EXP/mod/common/edicts/rb_st_exp_edicts.txt) `rb_st_exp_test_sections` is available to a human player without `rb_st_exp_soviet_technology`. Enacting it grants that technology to the empire through `give_technology`. All 43 sections require it in `prerequisites`. Access continues after the one-day edict expires.

Four variants use `AND` to combine the edict technology with the original condition. `CRUISER_BOW_M1S2` and `CRUISER_MID_M2S2` require `tech_torpedoes_1`. `BATTLESHIP_BOW_M2S4` retains the choice of seven technologies through `OR`. `MISSILE_MILITARY_STATION_SECTION` retains the original `OR` and `AND` tree. The game controls access to the hulls themselves.

The [technology](../../RB_ST_EXP/mod/common/technology/rb_st_exp_technology.txt) uses `@tier1cost1` from `common/scripted_variables/00_scripted_variables.txt` and `gfx/interface/icons/technologies/tech_corvettes.dds`. It has no starting grant, zero research weight and reverse engineering disabled. The edict uses `GFX_edict_type_policy` from `interface/main.gfx`.

The [Russian](../../RB_ST_EXP/mod/localisation/russian/rb_st_exp_l_russian.yml) and [English](../../RB_ST_EXP/mod/localisation/english/rb_st_exp_l_english.yml) descriptions reference `SHIP_DESIGNER` from `main_1_l_*.yml`. Red [Russian](../../RB_ST_EXP/mod/localisation/russian/rb_st_exp_sections_l_russian.yml) and [English](../../RB_ST_EXP/mod/localisation/english/rb_st_exp_sections_l_english.yml) names reference keys from `ship_sections_l_*.yml`, `apocalypse_l_*.yml` and `biogenesis_l_*.yml`. The Russian adjective agrees with each original name.

## Ship designer

[interface/ship_designer.gui](../../RB_ST_EXP/mod/interface/ship_designer.gui) overrides the file at the same path on load. For testing, load UI Overhaul Dynamic (Workshop `1623423360`) followed by RB_ST_EXP. Disable the main RB_ST mod. RB_ST_EXP has no PIF dependency.

### Icon under the cursor

In 0.0.11 the `icon_bg` and `icon` layers of `grabbed_icon` use `position = { x = -16 y = -16 }`. Their common centre in the 48 × 48 window moved from (24, 24) to (8, 8). Both layers retain `scale = 0.5`, `orientation = center`, `centerPosition = yes` and `alwaysTransparent = yes` from 0.0.10.

The `GFX_ship_part_background` layer from `interface/ship_designer.gfx` and the sample `GFX_ship_part_computer_default` icon from `interface/icons.gfx` both use 58 × 58 textures. At half scale each layer occupies 29 × 29 interface units. Its calculated bottom right corner lies 1.5 units to the left and 1.5 units above the previous centre. Graphics files, cursor, highlighting and selection handling remain unchanged. [In game](TZ_GRABBED_ICON_OFFSET_EN.md#checks), check the gap at the pointer tip and look for clipping, especially at the first slot in the top row.

### Grid without scrolling

In 0.0.8, `min_component_slots` specifies 11 × 11 for each of the two regular section grids. The `section_instance_entry` template retains the [RB_ST dimensions](../../RB_ST/mod/interface/ship_designer.gui), clipping, spacing of 16 and the section selector. Both `weapon_slots` and `utility_slots` remain direct children with an initial `max_slots_horizontal = 11`. The upper grid centers each row. The lower grid is centered as a whole, with the four vanilla corvette slots occupying the first four positions on the left.

The five elements of the shared `component_slot` template use half their previous scale. The `fixed_components_slots` and `mutation_slots` fauna grids also have smaller icons and buttons while retaining their original pitch. The graphics in `interface/ship_designer.gfx` load unchanged. The release removes the `rb_st_exp_section_scrollbar` binding and definition, `drag_scroll` and the `rb_st_exp_section_scroll_background` background. The design and component lists retain their own scrolling.

| Section width | Pitch | Initial lower X | Width of 11 columns | Width of 12 columns |
|---:|---:|---:|---:|---:|
| 266 | 22 | 12 | 242 | 264 |
| 294 | 24 | 15 | 264 | 288 |
| 332 | 27 | 18 | 297 | 324 |

The model gives 9 occupied rows for 90 positions and 11 for 115 and 121. Starting at 122 positions the designer expands to 12 columns. Checks covered capacity, bounds and grid alignment within 0.5 UI units for 1–125 positions at eight resolutions. Syntax and bindings passed. Highlight and click alignment, legibility and grid stability when replacing components require an [in-game check](TZ_SECTION_GRID_11_EN.md#in-game-check).

### Centering and scrolling

**Experiments in 0.0.5–0.0.7.** The following subsections up to Global settings describe previous scrolling layouts. Those versions used a dedicated `rb_st_exp_section_scrollbar` of type `extendedScrollbarType` with one `horizontalScrollbar` binding. Other windows retained access to the shared UI Overhaul Dynamic style `right_horizontal_slider_thick`. The section used `smooth_scrolling = no` to test direct mouse response.

| Source | Use |
|---|---|
| `interface/core.gui` | The `bottom_horizontal_slider` definition provides a reference for separate background, track and thumb elements. |
| `interface/main.gfx` | `GFX_invisible` hides the decorative 5 × 2 grids in `ship_designer_black_fade_upper` and `ship_designer_black_fade_lower`. Both bindings remain intact. |
| `interface/galaxy_view.gfx` | The `GFX_tiled_window_transparent` scrollbar background. |
| UI Overhaul Dynamic, `interface/ui_overhaul_qhd-gfx/ui_overhaul_qhd_scrollbar.gfx` | The `GFX_ui_horizontal_scroll_bg` track and the 86 × 16 `GFX_ui_horizontal_scroll_slider` thumb. The dependency supplies both textures. |
| `interface/ship_designer.gui` | The upper grid uses `CENTERED_UP_BY_LINE` as in `fixed_components_slots`. Its width is 100% and X is zero. |

The estimated thumb travel equals the window width minus the 86-unit thumb width. The table assumes a full-width track without arrows and uses UI units. The center of `change_section` matches the window center at opening.

| Window width | Button width | Button X | Center | Estimated thumb travel |
|---:|---:|---:|---:|---:|
| 266 | 204 | 31 | 133 | 180 |
| 294 | 224 | 35 | 147 | 208 |
| 332 | 224 | 54 | 166 | 246 |

The scrollbar sets `drag = yes`. The background and track use `alwaysTransparent = yes`, and the thumb uses `alwaysTransparent = no`. This tests whether the decorative elements intercepted presses. The mod has no separate double-click handler.

The designer [calculates the width and left edge](../RB_ST/VANILLA_CHANGES_EN.md#dimensions-and-fill-order). Given a window width `B` and pitch `P`, the lower grid starts at `floor(B / 2) − floor(25 × P / 2)`. At runtime the designer replaces 25 with `W = max(5, ceil(N / 5))`. Removed the 12 units of padding on each side. Y stays at −21.

The calculation for `CENTERED_DOWN` exposed a second offset. With a declared rectangle width of 1, a pitch of 49 and 18 columns, centering inside the grid would move the row another 441 units left. The lower grid therefore keeps `LOWER_LEFT`. The entire lower grid is centered. On a standard corvette, four slots occupy the first four positions out of five.

The table shows calculated scroll limits relative to the window center. For 4 and 25 positions, all five columns fit at each pitch.

| Pitch | Window width | Initial X | 90 positions | 115 positions | 125 positions |
|---:|---:|---:|---:|---:|---:|
| 44 | 266 | −417 | −263…263 | −373…373 | −417…417 |
| 49 | 294 | −465 | −294…294 | −416…417 | −465…466 |
| 56 | 332 | −534 | −338…338 | −478…478 | −534…534 |

`startValue = 0` sets the initial offset. When the container is created, the engine sets zero and calculates its limits from the content. Zero corresponds to the midpoint when the bounds are symmetric. No percentage is specified. Odd widths can leave one extra unit of travel on one side.

Checks for 0.0.6 covered layout, sprite references, texture dimensions and geometry for 1–125 positions in eight resolution cases. Both live grids and the rest of the designer outside the section match 0.0.5.

Installing a component reset the scrollbar in the [0.0.5 test](TZ_SECTION_SCROLL_FIX_EN.md#results-for-005). In 0.0.6 a rebuilt section still does not receive the previous offset. The player reported a different thumb shape with unchanged behavior in 0.0.6. The session's `error.log` contains no scrollbar loading errors. Passing mouse input through the background and track did not resolve the issue. Actual bounds and responses to individual actions have yet to be measured.

### How dragging works

This comparison covers 0.0.6, the files in the active playset and a static analysis of Stellaris 4.6.2. Line numbers refer to the versions inspected. The planet and starbase windows serve as references and are outside the RB_ST_EXP package.

| Control | Scrollbar owner | Scrollbar type and name |
|---|---|---|
| [Planet queue](../../BPVR_CZRM/interface/zz_bpv_planet_view.gui), lines 2141–2155, `build_queue` | `smoothListBoxType` | `scrollbarType` → `standardlistbox_slider_thick` |
| [Starbase queue](../../RBG_ESS/mod/interface/starbase_view.gui), lines 533–539, `build_queue_list` | `smoothListBoxType` | `scrollbarType` → `standardlistbox_slider_thick` |
| [Designs at the bottom of the designer](../../RB_ST_EXP/mod/interface/ship_designer.gui), lines 462–518, `designs_list` | `smoothListBoxType` | `scrollbarType` → `standardlistbox_slider_horizontal_thick` |
| Hull list, lines 919–931, `ship_grid_window` | `containerWindowType` | `extendedScrollbarType` → `right_vertical_slider_thick` |
| Section, lines 1703–1706, `section_instance_entry` | `containerWindowType` | `extendedScrollbarType` → `rb_st_exp_section_scrollbar` |

In UI Overhaul Dynamic's `interface/ui_overhaul_qhd-gfx/ui_overhaul_qhd_scrollbar.gui`, lists bind the thumb and track to buttons by name. The section scrollbar defines them in nested blocks. The section and the design list share the same horizontal sprites. The section and component pickers use the same scrollbar type as both queues.

In Stellaris 4.6.2 the container's `horizontalScrollbar` field requires an `extendedScrollbarType`. The type check at creation rejects a regular `scrollbarType`. Substituting the design list scrollbar name in that field fails this check. The section already sets `drag = yes`.

| Stage | Findings from the game code, addresses relative to the image base |
|---|---|
| Container scrollbar creation | `0x1DE0C55` → `0x1DCF0C0` checks the type before creation. |
| Mouse movement | `0x1E18528` → `0x1E1867B` converts cursor coordinates to UI units and passes them to the handler. |
| List | `0x1E1C2E0` uses the current coordinate relative to the track and accounts for half the thumb size. |
| Container | `0x1E27000` saves the press coordinate without that conversion. `0x1E27060` adds the difference between current and saved coordinates to the initial thumb position. `0x1E26C30` clamps travel before mapping it to the scroll range. |

**Worked example.** At 3840 × 2400 with `gui_scale=2.000000` and `gui_safe_ratio=1.000000`, a window 294 units wide gives 208 units of travel. Assume the thumb center moves from screen X = 1630 to 1650. In UI units this is a move from 815 to 825. On an equivalent track starting at 668 the list gives 825 − 668 − 43 = 114. The container gives 104 + 825 − 1630 = −701, which clamps to the left edge. This calculation uses illustrative coordinates. No in-game input events were recorded.

For each integer position from 0 to 208, the model tested center grabs moving ±10 UI units within the track. At 100% both formulas agreed in all 398 cases. At 200% the container formula yielded the left edge in all 398 cases. The results were identical for ranges −294…294 and 0…588. Both windows in the [deferred draft](TZ_SCROLL_RANGE_EN.md) use the same handler and cannot rule out scaling.

For the same section at 1920 × 1200 and 100%, the coordinate discrepancy should disappear. This prediction still needs in-game verification. The calculation covers movement with the button held. It neither explains two clicks with a perfectly stationary mouse nor restores the offset when fitting a component rebuilds the section.

### Can a list host the section

In Stellaris 4.6.2 (9281) the investigation found no way to route the live section into a `smoothListBoxType` through `.gui` alone while preserving both grid bindings. A list scrolls entries supplied by game code. Declaring a list does not route a neighboring window's contents into it.

The base game, UI Overhaul Dynamic and [RB_ST_EXP](../../RB_ST_EXP/mod/interface/ship_designer.gui) share three bindings. Addresses are relative to the game image base.

| Object | How the designer uses it |
|---|---|
| `sections` | The lookup at `0x11CF676` requires the name and the `overlappingElementsBoxType` type. Both populated and empty sections go into this object at `0x11EED0F` and `0x11EED86`. |
| `section_instance_entry` | The designer creates a window for each section from the `containerWindowType` template at `0x11F1200`. Inside it, `0x11EFC80` looks up `change_section` and two `gridBoxType` controls named `weapon_slots` and `utility_slots`. Both groups of slots are populated by `0x11F09F0`. |
| `designs_list` | At `0x11D64C0` the designer separately looks up a `smoothListBoxType` and adds design entries, including `new_ship_design_entry`. This list has its own data source. |

**Replacing the outer control.** The lookup at `0x1DE3170` checks names in a table specific to each type. Sections, lists and grids use separate tables. Replacing the type of `sections` breaks the binding even if the name stays the same. Changing the type of `section_instance_entry` does not make the window creation routine at `0x1DF7580` insert it into a list.

**A list inside the section.** The `smoothListBoxType` handler at `0x1E20030` passes `gridBoxType`, `containerWindowType` and `listBoxItemType` blocks to the common handler at `0x1DC9840`. This path does not create list entries from those blocks. Moving the grids deeper also breaks [direct slot lookup](../RB_ST/VANILLA_CHANGES_EN.md#dimensions-and-fill-order). Leaving them in place puts them outside the neighboring list's scrollable content. The fields `parent` and `membername` provide no such link.

The [interface reference](https://stellaris.fandom.com/wiki/Interface_modding) describes a list as accepting attributes only. The cross-check covered 612 declarations in local `interface/**/*.gui` files, including 252 in the base game, 320 in installed Workshop mods and 40 in enabled local mods. The counts include overridden files. No list contained a grid or section window. The analysis was static. No in-game prototype was created.

### Standalone slider and section offset

In Stellaris 4.6.2 (9281), a section window can contain a standalone `scrollbarType`. The investigation found no way in `.gui` markup to route its value to the window's horizontal scrolling. The [interface reference](https://stellaris.fandom.com/wiki/Interface_modding) distinguishes settings sliders from container scrollbars. Both paths were checked in the installed game.

| Control | Code that reads its value |
|---|---|
| Volume in `interface/settings_view.gui` | The base game defines `mastervolume_slider` at line 235 and UI Overhaul Dynamic at line 766. The settings code looks it up at `0x1234D52` and writes its value to the volume setting at `0x12357DE` and `0x1239FCA`. |
| Standalone `scrollbarType` inside a window | The container creates a child control at `0x1DE64C0` and stores it in the regular slider table. The section has no handler that reads its value and moves the grids. |
| Section `horizontalScrollbar` | At `0x1DE0C55` the game requests a separate scrollbar by name. The check at `0x1DCF0E2` requires an `extendedScrollbarType`. At `0x1DE1048` the game connects handler `0x1DE1C30` to that scrollbar. It reads the value and passes the offset to `0x1DDF8D0`. |

Matching names do not link these objects. The `parent` field participates in template inheritance. The slider and container handlers provide no value-to-offset binding through `scrollbargroupType` or `radioScrollbar`. The survey covered 351 interface files from the base game, installed Workshop mods and enabled local mods, including overridden files. It found 46 regular slider declarations. All 6 horizontal and 202 vertical container scrollbar references pointed to extended scrollbars.

**Background dragging in 0.0.7.** The [designer](../../RB_ST_EXP/mod/interface/ship_designer.gui) now sets `drag_scroll = yes` on the `containerWindowType` named `section_instance_entry`. This is the only GUI change from 0.0.6. Window movement is disabled. The press handler `0x1DE1CD0` and movement handler `0x1DE20A0` both account for UI scale. The model predicts that content follows the mouse while the thumb moves in the opposite direction. The thumb's own drag handler stays unchanged.

In a model with bounds −294…294, dragging right by 10 UI units from the center produced an offset of −10 at both 100% and 200%. When returning from offset 10 to exactly 0 with a zero vertical offset, the check at `0x1DE2240` skips the update. Moving directly to −1 succeeds. The player confirmed that dragging the `GFX_invisible` background works in 0.0.7. No separate results were reported for [reaching the outer slots and stopping at the center](TZ_SECTION_DRAG_SCROLL_EN.md#in-game-check).

### Scroll position retention

The review found no setting in Stellaris 4.6.2 that transfers an offset between window instances. It covered 351 `.gui` files and the parsers for containers, grids, lists, section groups and scrollbars. At `0x1DDF8D0`, `smooth_scrolling` controls interpolation toward the target offset. The `startValue` field specifies an initial value.

| Scrollbar location | How the game updates content |
|---|---|
| [Planet](../../BPVR_CZRM/interface/zz_bpv_planet_view.gui), lines 1689–1752 and 5652–5686 | The district windows and `zone` contain `main_districts_grid_box`, `districts_grid_box` and `buildings_box`. At `0x1324120` and `0x16B1B50` the game updates cells in existing grids. |
| [Starbase](../../RBG_ESS/mod/interface/starbase_view.gui), lines 265–285 and 368–388 | The scrollbars belong to `modules_info` and `buildings_info`. At `0x16B5F10` and `0x16B6230` the game repopulates `modules_grid` and `buildings_grid` when the slot count changes. |
| [Design list](../../RB_ST_EXP/mod/interface/ship_designer.gui), lines 462–518 | The designer reads the position of `designs_list` at `0x11D6583` before clearing the list and restores it at `0x11D6BD3` via `0x1E03FF0` if the scrollbar was available. |

**When installing a component**, handler `0x11D4750` sets the rebuild flag `0x04` at `0x11D4977`. At `0x11EEBC0` the designer checks the flag, clears the contents of `sections` via `0x1E37800` and creates new `section_instance_entry` windows via `0x11F1200`. The new horizontal scrollbar receives zero at `0x1DE1087`. In this layout zero is the center. The review found no transfer of the previous offset to the new window along this path.

During planet and starbase grid updates the scrollbar owner can stay in place. In the designer the `sections` group survives, but its `overlappingElementsBoxType` parser at `0x1E4DFB0` accepts neither `horizontalScrollbar` nor `drag_scroll`. A wrapper inside a section would be recreated along with it. The player observed position retention after reopening windows. Static analysis covers content updates and does not establish whether closing these windows destroys them.

## Global settings

[Files in common/defines](../../RB_ST_EXP/mod/common/defines/) override four settings from `common/defines/00_defines.txt`. A [separate variable](../../RB_ST_EXP/mod/common/scripted_variables/000_rb_st_exp_vivarium.txt) sets the second vivarium cap before `common/scripted_variables/07_scripted_variables_grand_archive.txt` loads.

| Setting | Stellaris | RB_ST_EXP |
|---|---:|---:|
| `NGameplay.COMMAND_LIMIT_MAX` | 1,000 | 8,000 |
| `NGameplay.NAVAL_CAPACITY_MAX` | 9,999 | 80,000 |
| `NEconomy.FLEET_UPGRADE_TIME_COST_MULT` | 0.50 | 0.01 |
| `NGameplay.MAX_VIVARIUM_CAPACITY` | 1,000 | 100,000 |
| `@max_vivarium_capacity` | 1,000 | 100,000 |

The settings apply to all empires regardless of the edict. Higher caps alone grant no extra capacity. The Grand Archive still contributes 250 slots (`@grand_archive_vivarium_capacity`). In `common/script_values/05_script_values_grand_archive.txt`, `get_vivarium_capacity` rounds down and applies the cap. The `get_vivarium_slots_left` function uses that result to calculate available slots. Both functions remain unchanged.
