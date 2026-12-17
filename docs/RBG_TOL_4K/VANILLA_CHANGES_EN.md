# Compact Outliner 4K — affected vanilla files and functions

## Contents

- [Templates](#templates)
- [Scope](#scope)

## Templates

Version 0.0.4 for Stellaris `v4.6.*`. The [mod layout](../../RBG_TOL_4K/mod/interface/zz_rbg_tol_4k_outliner.gui) overrides individual templates by name. The package omits the full vanilla files.

The installed game has 43 templates in `interface/outliner.gui`. Of the 37 overrides, 36 match vanilla names. UIOD and Proper 4K UI supply a separate `outliner_member_waystation_entry_window`.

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

## Scope

The [GFX definitions](../../RBG_TOL_4K/mod/interface/rbg_tol_4k_outliner.gfx) add two backgrounds, two progress bars and four icon sprites. Backgrounds and progress bars use the game’s `gfx/FX/buttonstate_onlydisable.shader` and `gfx/FX/progress.shader`. Existing GFX and queue limits remain unchanged.

The new sprites read Proper 4K UI textures through the game’s paths. Local shaders use the game’s `gfx/FX/constants.fxh`, `gfx/FX/buttonstate.fxh` and `gfx/FX/utils.fxh`. The adjustments apply only to the listed Outliner elements.

| Element and local shader | Sprite | Source texture |
|---|---|---|
| [Stations, shipyards and the station icon for megastructures](../../RBG_TOL_4K/mod/gfx/FX/rbg_tol_4k_station.shader) | `GFX_rbg_tol_4k_station` | `gfx/interface/icons/starbase_outliner.dds` |
| [Army types](../../RBG_TOL_4K/mod/gfx/FX/rbg_tol_4k_army.shader) | `GFX_rbg_tol_4k_army` | `gfx/interface/planetview/army_icon.dds` |
| [Sector management](../../RBG_TOL_4K/mod/gfx/FX/rbg_tol_4k_manage_sector.shader) | `GFX_rbg_tol_4k_manage_sector` | `gfx/interface/buttons/outliner_manage_sectors.dds` |
| [Sector settings](../../RBG_TOL_4K/mod/gfx/FX/rbg_tol_4k_settings.shader) | `GFX_rbg_tol_4k_settings` | `gfx/interface/buttons/outliner_sector_settings.dds` |

The GUI adjusts the display of `GFX_sector_cap_icon`, `GFX_colonies` and `GFX_waystation_network_outliner`. The construction queues and station counter keep their existing sprites.

Proper 4K UI supplies these 7 templates.

- Sizing and margins — `outliner_window_margin`, `outliner_tooltip_offset`, `outliner_min_size`.
- Tab and controls — `tabs_gridbox_entry`, `outliner_controller_window`.
- Settings and sorting rows — `outliner_options_entry_window`, `outliner_rearrange_entry_window`.

[Guide](README_EN.md) · [Русский](VANILLA_CHANGES_RU.md)
