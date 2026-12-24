# Compact Outliner 4K — affected vanilla files and functions

## Contents

- [Templates](#templates)
- [Scope](#scope)
- [Icon bindings](#icon-bindings)

## Templates

Version 0.0.7 for Stellaris `v4.6.*`. The [mod layout](../../RBG_TOL_4K/mod/interface/zz_rbg_tol_4k_outliner.gui) overrides individual templates by name. The package omits the full vanilla files.

The installed game has 43 templates in `interface/outliner.gui`. Of the 41 overrides, 40 match vanilla names. UIOD and Proper 4K UI supply a separate `outliner_member_waystation_entry_window`.

- Panel and tabs — `tabs_outliner_window`, `outliner_tab_window`, `observer_window_outliner`.
- Settings and order — `outliner_options_window`, `outliner_rearrange_window`.
- Fleet icons — `fleet_status_entry`, `ai_fleet_status_entry`.

- Headers — `outliner_title_entry_window`, `outliner_sector_title_entry_window`, `outliner_arkship_title_entry_window`.
- Planets and sectors — `outliner_member_planet_entry_window`, `outliner_member_sector_entry_window`, `outliner_member_observation_post_entry_window`, `outliner_member_terraforming_entry_window`.
- Armies and fleets — `outliner_member_army_entry_window`, `outliner_army_type_entry_window`, `outliner_member_fleet_entry_window`, `outliner_member_fleet_civilian_entry_window`.
- Stations and megastructures — `outliner_member_starbase_entry_window`, `outliner_member_shipyard_entry_window`, `outliner_member_waystation_network_entry_window`, `outliner_member_waystation_entry_window`, `outliner_member_megastructure_entry_window`.
- Arkships — `outliner_member_arkship_colony_entry_window`, `outliner_member_arkship_fleet_entry_window`, `outliner_member_arkship_starbase_entry_window`.
- Empire — `outliner_member_pop_faction_entry_window`, `outliner_member_integration_entry_window`, `outliner_member_situations_entry_window`, `outliner_member_ideology_entry_window`.
- Construction and status — `outliner_member_planet_construction_entry_window`, `outliner_member_starbase_construction_entry_window`, `planet_or_starbase_status_entry`.
- Queue progress bars — `outliner_member_starbase_construction_entry_progress_bar_window`, `outliner_member_shipyard_construction_entry_progress_bar_window`, `outliner_member_arkship_construction_entry_progress_bar_window`.
- Observer — `observer_outliner_country_window`.
- Tabs and controls — `tabs_gridbox_entry`, `outliner_controller_window`, `outliner_options_entry_window`, `outliner_rearrange_entry_window`.

## Scope

The layout keeps the previous 37 templates and defines four more for local button, tab and notification art. Proper 4K UI still supplies window sizes and offsets through outliner_window_margin, outliner_tooltip_offset and outliner_min_size. Queue limits and game rules are unchanged.

[Sprite definitions](../../RBG_TOL_4K/mod/interface/rbg_tol_4k_outliner.gfx) include two backgrounds and nine bars, including the planet bar and six starbase bar variants. Standard buttonstate_onlydisable and progress shaders, animation masks and dependency bar textures are referenced by path. Removed local fitting shaders. Retained shipyard variants 1–20 and arkship variants 1–14.

A local 50-level strip replaces a reference shared by the 10-frame Proper 4K UI and 50-frame UIOD sets. The megastructure upgrade uses fleet status frame two. Fixed ship classes, invasion indicator and platform use dedicated artwork for the source index.

In colony rows, `GFX_planet_type` uses 68 × 68 frames from `interface/planet.gfx` in Proper 4K UI. For megastructures, the initial `GFX_starbase_outliner` from `interface/icons.gfx` and 44 replacement textures from `interface/outliner.gfx` use 59 × 67 frames. Scaling applies only to three Outliner fields. The centre stays at Y = 21.

## Icon bindings

The table lists the GUI template and field, original sprite in 0.0.4 or the inherited template, frame size, frame count and rendering method. The last column omits the GFX_rbg_tol_4k_ prefix. Each local sprite references a matching DDS under gfx/rbg_tol_4k/ without GFX_ at scale 1. Brackets show an index explicitly set in the layout. A dash means runtime selection. Text rows give the width of the field. Conditional icons can be absent for a particular object.

| Template | Field | Source | Size | Frames | Rendering |
|---|---|---|---|---|---|
| `outliner_tab_window` | `options` | `GFX_outliner_options_button` | 40 × 40 | 1 | `options` |
| `outliner_tab_window` | `rearrange` | `GFX_button_sort_reorder_planets` | 40 × 40 | 3 | `reorder` |
| `observer_window_outliner` | `unobserve` | `GFX_outliner_unobserve_button` | 108 × 72 | 1 | `unobserve` |
| `outliner_options_window` | `close` | `GFX_close` | 68 × 68 | 3 | `close` |
| `outliner_options_window` | `notification_toggle_container.notification_checkbox` | `GFX_radio_button` | 58 × 58 | 4 | `radio` |
| `outliner_options_window` | `custom_tab_toggle_container.custom_tab_checkbox` | `GFX_radio_button` | 58 × 58 | 4 | `radio` |
| `outliner_options_window` | `planet_mode_container.planet_display_mode_spinner.spinner_upButton` | `scrollbar_leftbutton` | 39 × 39 | 1 | `previous` |
| `outliner_options_window` | `planet_mode_container.planet_display_mode_spinner.spinner_downButton` | `scrollbar_rightbutton` | 39 × 39 | 1 | `next` |
| `outliner_rearrange_window` | `close` | `GFX_close` | 68 × 68 | 3 | `close` |
| `fleet_status_entry` | `status` | `GFX_outliner_fleet_status` | 40 × 40 | 2 | `fleet_status` |
| `ai_fleet_status_entry` | `status` | `GFX_debug_ai_strategy` | 40 × 40 | 4 | `debug` |
| `outliner_sector_title_entry_window` | `sectors` | `GFX_sector_cap_icon` | 40 × 40 | 1 | `sector` |
| `outliner_member_observation_post_entry_window` | `observation_post_icon` | `GFX_ship_class_medium [13]` | 40 × 40 | 1 | `observation` [1] |
| `outliner_member_observation_post_entry_window` | `preftl_flag` | `GFX_empire_flag_32` | 40 × 40 | — | Game, scale 0.6897 |
| `outliner_member_observation_post_entry_window` | `mission_icon` | `GFX_observation_mission_small` | 40 × 40 | 5 | `mission` |
| `outliner_member_observation_post_entry_window` | `gain_cost` | Game text | Field 156 | — | Inline icon if supplied |
| `outliner_member_army_entry_window` | `planet_type` | `GFX_planet_type [1]` | 40 × 40 | 46 | `planet` [1] |
| `outliner_member_army_entry_window` | `fleet_status` | `GFX_fleet_status_icon` | 40 × 40 | 31 | `fleet` |
| `outliner_member_army_entry_window` | `invasion` | `GFX_alliance_vote_status [3]` | 40 × 40 | 1 | `invasion_check` [1] |
| `outliner_member_army_entry_window` | `army_power` | Game text | Field 132 | — | Inline icon if supplied |
| `outliner_army_type_entry_window` | `icon` | `GFX_rbg_tol_4k_army` | 40 × 40 | 17 | `army` |
| `outliner_member_fleet_entry_window` | `fleet_status` | `GFX_fleet_status_icon` | 40 × 40 | 31 | `fleet` |
| `outliner_member_fleet_entry_window` | `alliance_icon` | `GFX_ship_class_small [16]` | 28 × 28 | 1 | `federation` [1] |
| `outliner_member_fleet_entry_window` | `leader_level` | `GFX_outliner_leader_level` | 28 × 22 | 50 | `level` |
| `outliner_member_fleet_entry_window` | `offensive_power` | Game text | Field 132 | — | Inline icon if supplied |
| `outliner_member_fleet_entry_window` | `size_limit` | Game text | Field 170 | — | Inline icon if supplied |
| `outliner_member_situations_entry_window` | `situations_progress_subview.middle_indicator` | `GFX_situation_middle_indicator` | 1 × 15 | 1 | `middle` |
| `outliner_member_situations_entry_window` | `situations_progress_subview.start_indicator` | `GFX_situation_start_indicator` | 10 × 15 | 1 | `start` |
| `outliner_member_situations_entry_window` | `situations_progress_subview.pin_icon` | `GFX_situation_progress_directions` | 40 × 40 | 4 | `direction` |
| `outliner_member_situations_entry_window` | `situation_icon_background` | `GFX_invisible` | 40 × 40 | — | Game, scale 0.5556 |
| `outliner_member_situations_entry_window` | `situation_icon` | `GFX_invisible` | 40 × 40 | — | Game, scale 0.5556 |
| `outliner_member_situations_entry_window` | `monthly_change` | Game text | Field 116 | — | Inline icon if supplied |
| `outliner_member_planet_entry_window` | `colonize.icon` | `GFX_ship_class_small [14]` | 40 × 40 | 1 | `colony` [1] |
| `outliner_member_planet_entry_window` | `planet_type_icon` | `GFX_planet_type` | 40 × 40 | 46 | Game, scale 0.5882353 |
| `outliner_member_planet_entry_window` | `designation_icon` | `GFX_colony_type` | 40 × 40 | 50 | `designation` |
| `outliner_member_planet_entry_window` | `leader_level` | `GFX_outliner_leader_level` | 28 × 22 | 50 | `level` |
| `outliner_member_planet_entry_window` | `planet_type_overlay_icon_bg` | `GFX_planet_icon_bg` | 28 × 28 | 1 | `backplate` |
| `outliner_member_planet_entry_window` | `designation_overlay_icon_bg` | `GFX_planet_icon_bg` | 28 × 28 | 1 | `backplate` |
| `outliner_member_planet_entry_window` | `planet_type_icon_overlay` | `GFX_invisible` | 28 × 28 | — | Game, scale 0.411765 |
| `outliner_member_planet_entry_window` | `designation_icon_overlay` | `GFX_invisible` | 28 × 28 | — | Game, scale 0.518519 |
| `outliner_member_planet_entry_window` | `occupied` | `GFX_occupation_flag_big` | 40 × 40 | 1 | `occupied` |
| `outliner_member_planet_entry_window` | `blockaded` | `GFX_planet_blockade` | 40 × 40 | 1 | `blockade` |
| `outliner_member_planet_entry_window` | `invasion` | `GFX_planet_invasion` | 40 × 40 | 1 | `invasion` |
| `outliner_member_planet_entry_window` | `revolting` | `GFX_planet_revolting` | 40 × 40 | 1 | `revolt` |
| `outliner_member_planet_entry_window` | `holding_flag` | `GFX_empire_flag_32` | 40 × 40 | — | Game, scale 0.6897 |
| `outliner_member_planet_construction_entry_window` | `building` | `GFX_building_icon` | 40 × 40 | 1 | `building` |
| `outliner_member_planet_construction_entry_window` | `army` | `GFX_army_icons [1]` | 40 × 40 | 17 | `army` [1] |
| `outliner_member_fleet_civilian_entry_window` | `fleet_status` | `GFX_fleet_status_icon` | 40 × 40 | 31 | `fleet` |
| `outliner_member_fleet_civilian_entry_window` | `leader_level` | `GFX_outliner_leader_level` | 28 × 22 | 50 | `level` |
| `outliner_member_fleet_civilian_entry_window` | `stockpile_status` | Game text | Field 111 | — | Inline icon if supplied |
| `outliner_member_pop_faction_entry_window` | `faction_icon` | `GFX_faction_icon_imperialist` | 40 × 40 | — | Game, scale 0.3478 |
| `outliner_member_pop_faction_entry_window` | `pops_icon` | `GFX_faction_support_icon` | 40 × 40 | 1 | `support` |
| `outliner_member_pop_faction_entry_window` | `influence_label` | Game text | Field 84 | — | Inline icon if supplied |
| `outliner_member_pop_faction_entry_window` | `approval_label` | Game text | Field 80 | — | Inline icon if supplied |
| `outliner_member_sector_entry_window` | `cycle_colonies` | `GFX_colonies` | 40 × 40 | 1 | `colonies` |
| `outliner_member_sector_entry_window` | `disconnected_icon` | `GFX_sector_disconnect_icon` | 40 × 40 | 1 | `disconnect` |
| `outliner_member_sector_entry_window` | `missing_resource_icon` | `GFX_missing_resources_icon` | 40 × 40 | 1 | `shortage` |
| `outliner_member_sector_entry_window` | `manage_sector` | `GFX_rbg_tol_4k_manage_sector` | 40 × 40 | 3 | `manage_sector` |
| `outliner_member_sector_entry_window` | `settings` | `GFX_rbg_tol_4k_settings` | 40 × 40 | 3 | `settings` |
| `outliner_member_integration_entry_window` | `flag` | `GFX_empire_flag_32` | 40 × 40 | — | Game, scale 0.6897 |
| `outliner_member_terraforming_entry_window` | `type_start` | `GFX_planet_type [1]` | 40 × 40 | 46 | `planet` [1] |
| `outliner_member_terraforming_entry_window` | `type_target` | `GFX_planet_type [1]` | 40 × 40 | 46 | `planet` [1] |
| `outliner_member_starbase_entry_window` | `type` | `GFX_rbg_tol_4k_station` | 40 × 40 | 16 | `station` |
| `outliner_member_starbase_entry_window` | `military_power` | Game text | Field 132 | — | Inline icon if supplied |
| `outliner_member_arkship_colony_entry_window` | `colonize.icon` | `GFX_ship_class_small [14]` | 40 × 40 | 1 | `colony` [1] |
| `outliner_member_arkship_colony_entry_window` | `planet_type_icon` | `GFX_planet_type` | 40 × 40 | 46 | Game, scale 0.5882353 |
| `outliner_member_arkship_colony_entry_window` | `designation_icon` | `GFX_colony_type` | 40 × 40 | 50 | `designation` |
| `outliner_member_arkship_colony_entry_window` | `leader_level` | `GFX_outliner_leader_level` | 28 × 22 | 50 | `level` |
| `outliner_member_arkship_colony_entry_window` | `planet_type_overlay_icon_bg` | `GFX_planet_icon_bg` | 28 × 28 | 1 | `backplate` |
| `outliner_member_arkship_colony_entry_window` | `designation_overlay_icon_bg` | `GFX_planet_icon_bg` | 28 × 28 | 1 | `backplate` |
| `outliner_member_arkship_colony_entry_window` | `planet_type_icon_overlay` | `GFX_invisible [1]` | 28 × 28 | — | Game, scale 0.411765 |
| `outliner_member_arkship_colony_entry_window` | `designation_icon_overlay` | `GFX_invisible` | 28 × 28 | — | Game, scale 0.518519 |
| `outliner_member_arkship_colony_entry_window` | `occupied` | `GFX_occupation_flag_big` | 40 × 40 | 1 | `occupied` |
| `outliner_member_arkship_colony_entry_window` | `blockaded` | `GFX_planet_blockade` | 40 × 40 | 1 | `blockade` |
| `outliner_member_arkship_colony_entry_window` | `invasion` | `GFX_planet_invasion` | 40 × 40 | 1 | `invasion` |
| `outliner_member_arkship_colony_entry_window` | `revolting` | `GFX_planet_revolting` | 40 × 40 | 1 | `revolt` |
| `outliner_member_arkship_colony_entry_window` | `holding_flag` | `GFX_empire_flag_32` | 40 × 40 | — | Game, scale 0.6897 |
| `outliner_member_arkship_fleet_entry_window` | `fleet_status` | `GFX_fleet_status_icon` | 40 × 40 | 31 | `fleet` |
| `outliner_member_arkship_fleet_entry_window` | `alliance_icon` | `GFX_ship_class_small [16]` | 28 × 28 | 1 | `federation` [1] |
| `outliner_member_arkship_fleet_entry_window` | `leader_level` | `GFX_outliner_leader_level` | 28 × 22 | 50 | `level` |
| `outliner_member_arkship_fleet_entry_window` | `offensive_power` | Game text | Field 132 | — | Inline icon if supplied |
| `outliner_member_arkship_fleet_entry_window` | `size_limit` | Game text | Field 170 | — | Inline icon if supplied |
| `outliner_member_arkship_starbase_entry_window` | `type` | `GFX_rbg_tol_4k_station` | 40 × 40 | 16 | `station` |
| `outliner_member_arkship_starbase_entry_window` | `military_power` | Game text | Field 132 | — | Inline icon if supplied |
| `outliner_member_starbase_construction_entry_window` | `shipyard` | `GFX_ship_class_small [3]` | 40 × 40 | 1 | `yard` [1] |
| `outliner_member_starbase_construction_entry_window` | `hatchery` | `GFX_ship_class_small [19]` | 40 × 40 | 1 | `hatchery` [1] |
| `outliner_member_starbase_construction_entry_window` | `module` | `GFX_building_icon` | 40 × 40 | 1 | `module` |
| `outliner_member_starbase_construction_entry_window` | `building` | `GFX_building_icon` | 40 × 40 | 1 | `building` |
| `outliner_member_starbase_construction_entry_window` | `defense` | `GFX_army_icons [1]` | 40 × 40 | 1 | `defense` [1] |
| `outliner_member_starbase_construction_entry_window` | `upgrade` | `GFX_spaceport_upgrade` | 40 × 40 | 1 | `upgrade` |
| `outliner_member_megastructure_entry_window` | `icon` | `GFX_rbg_tol_4k_station [0]` | ≈ 35 × 40 | — | `GFX_starbase_outliner` [0] and game substitution, scale 0.597015 |
| `outliner_member_megastructure_entry_window` | `upgrade_icon` | `GFX_outliner_upgrade_icon` | 40 × 40 | 2 | `fleet_status` [2] |
| `observer_outliner_country_window` | `country` | `GFX_empire_flag_32` | 40 × 40 | — | Game, scale 0.6897 |
| `observer_outliner_country_window` | `fighting` | `GFX_outliner_war_vs` | 40 × 40 | 2 | `war` |
| `observer_outliner_country_window` | `war_status_icon` | `GFX_diplomacy_status_war` | 40 × 40 | 2 | `war_state` |
| `observer_outliner_country_window` | `fleet_power` | Game text | Field 132 | — | Inline icon if supplied |
| `observer_outliner_country_window` | `might` | Game text | Field 132 | — | Inline icon if supplied |
| `observer_outliner_country_window` | `pops` | Game text | Field 132 | — | Inline icon if supplied |
| `planet_or_starbase_status_entry` | `status` | `GFX_outliner_status` | 40 × 40 | 11 | `status` |
| `outliner_member_shipyard_entry_window` | `type` | `GFX_rbg_tol_4k_station` | 40 × 40 | 16 | `station` |
| `outliner_member_shipyard_entry_window` | `constructions.shipyard` | `GFX_ship_class_small [3]` | 40 × 40 | 1 | `yard` [1] |
| `outliner_member_waystation_network_entry_window` | `type` | `GFX_waystation_network_outliner` | 40 × 40 | 1 | `network` |
| `outliner_member_waystation_network_entry_window` | `stockpile_collection_icon` | `GFX_waystation_stockpile_local_collection` | 28 × 28 | 1 | `local` |
| `outliner_member_waystation_network_entry_window` | `waystation_count_icon` | `GFX_starbase_outliner [13]` | 40 × 40 | 16 | `station` [13] |
| `outliner_member_waystation_network_entry_window` | `stockpile_status` | Game text | Field 111 | — | Inline icon if supplied |
| `outliner_member_waystation_entry_window` | `type` | `GFX_rbg_tol_4k_station` | 40 × 40 | 16 | `station` |
| `outliner_member_waystation_entry_window` | `stockpile_local_collection_icon` | `GFX_waystation_stockpile_local_collection` | 28 × 28 | 1 | `local` |
| `outliner_member_waystation_entry_window` | `stockpile_remote_collection_icon` | `GFX_waystation_stockpile_remote_collection` | 28 × 28 | 1 | `remote` |
| `outliner_member_waystation_entry_window` | `stockpile_status` | Game text | Field 111 | — | Inline icon if supplied |
| `outliner_member_ideology_entry_window` | `ideology_flag_window` | `ideology_flag_window` | 40 × 40 | — | Flag container |
| `outliner_member_ideology_entry_window` | `strength_change_icon` | `GFX_situation_progress_directions` | 40 × 40 | 4 | `direction` |
| `outliner_member_ideology_entry_window` | `strength_monthly_change` | Game text | Field 94 | — | Inline icon if supplied |
| `tabs_gridbox_entry` | `tab_button_background_icon` | `GFX_button_pdx` | 135 × 52 | 2 | Game selects tab |
| `tabs_gridbox_entry` | `button_overlay` | `GFX_outliner_tab_button_overlay` | 135 × 52 | 3 | `tab` |
| `tabs_gridbox_entry` | `notification_container.notification_background_regular` | `GFX_outliner_notification_background_normal` | 43 × 43 | 1 | `regular` |
| `tabs_gridbox_entry` | `notification_container.notification_background_critical` | `GFX_outliner_notification_background_critical` | 43 × 43 | 1 | `critical` |
| `outliner_controller_window` | `outliner_toggle_window.tabbed_outliner_toggle` | `outliner_button` | 103 × 67 | 3 | `tabbed` |
| `outliner_controller_window` | `outliner_toggle_window.observer_outliner_toggle` | `observer_outliner_button` | 103 × 67 | 3 | `observer` |
| `outliner_options_entry_window` | `disable` | `GFX_radio_button` | 58 × 58 | 4 | `radio` |
| `outliner_options_entry_window` | `up` | `GFX_button_up` | 50 × 50 | 3 | `up` |
| `outliner_options_entry_window` | `down` | `GFX_button_down` | 50 × 50 | 3 | `down` |
| `outliner_rearrange_entry_window` | `bottom` | `GFX_ui_button_bottom` | 50 × 50 | 3 | `bottom` |
| `outliner_rearrange_entry_window` | `top` | `GFX_ui_button_top` | 50 × 50 | 3 | `top` |
| `outliner_rearrange_entry_window` | `down` | `GFX_button_down` | 50 × 50 | 3 | `down` |
| `outliner_rearrange_entry_window` | `up` | `GFX_button_up` | 50 × 50 | 3 | `up` |
| `outliner_rearrange_entry_window` | `below_last_moved` | `GFX_button_sort_follow_list` | 50 × 50 | 3 | `below_last_moved` |
| `tabs_gridbox_entry` | `tab_button_background_icon` | `GFX_outliner_government_tab_button` | 135 × 52 | 2 | Tab substitution |
| `tabs_gridbox_entry` | `tab_button_background_icon` | `GFX_outliner_politics_tab_button` | 135 × 52 | 2 | Tab substitution |
| `tabs_gridbox_entry` | `tab_button_background_icon` | `GFX_outliner_ships_tab_button` | 135 × 52 | 2 | Tab substitution |
| `tabs_gridbox_entry` | `tab_button_background_icon` | `GFX_outliner_structures_tab_button` | 135 × 52 | 2 | Tab substitution |

[Guide](README_EN.md) · [Русский](VANILLA_CHANGES_RU.md)
