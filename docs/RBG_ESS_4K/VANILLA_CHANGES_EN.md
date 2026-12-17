# Expanded Starbase Slots 4K — affected vanilla files and functions

## Contents

- [Station tiers](#station-tiers)
- [Capacity](#capacity)
- [Windows and artwork](#windows-and-artwork)

## Station tiers

Version 1.0.0 for Stellaris `v4.6.*`. As in ESS 1.0.0, the mod replaces four files in `common/starbase_levels/`. The final playable tier in each chain points to a [technical tier](../../RBG_ESS_4K/mod/common/starbase_levels/rbg_ess_technical_levels.txt) through `next_level`. The Citadel retains slot keys 5 and 6 from ESS.

| File | Playable tier | Technical tier |
|---|---|---|
| [00_starbase_levels.txt](../../RBG_ESS_4K/mod/common/starbase_levels/00_starbase_levels.txt) | `starbase_level_citadel` | `rbg_ess_level_citadel` |
| [02_orbital_ring_levels.txt](../../RBG_ESS_4K/mod/common/starbase_levels/02_orbital_ring_levels.txt) | `starbase_level_orbital_ring_tier_3` | `rbg_ess_level_orbital_ring` |
| [04_space_citadel_levels.txt](../../RBG_ESS_4K/mod/common/starbase_levels/04_space_citadel_levels.txt) | `starbase_level_deep_space_citadel_3` | `rbg_ess_level_deep_space_citadel` |
| [05_waystation_levels.txt](../../RBG_ESS_4K/mod/common/starbase_levels/05_waystation_levels.txt) | `starbase_level_waystation_3` | `rbg_ess_level_waystation` |

## Capacity

[Technical hulls](../../RBG_ESS_4K/mod/common/ship_sizes/rbg_ess_technical_hulls.txt) set a limit of 300 slots per supported category. Upgrades to those hulls are disabled. The current hull determines base capacity. The [calculation](../../RBG_ESS_4K/mod/common/script_values/rbg_ess_capacity.txt) accounts for modifiers and uses `count_starbase_modules` and `count_starbase_buildings` to include queued orders. The [Bureau checks](../../RBG_ESS_4K/mod/common/scripted_triggers/rbg_ess_station.txt) restrict operations by station type and verify the owner and selected ship.

## Windows and artwork

- For `interface/starbase_view.gui`, the mod overrides [starbase_view and starbase_side_view](../../RBG_ESS_4K/mod/interface/zz_rbg_ess_4k_starbase_view.gui). For `interface/waystation_view.gui`, it overrides [waystation_view and waystation_stockpile_entry](../../RBG_ESS_4K/mod/interface/zz_rbg_ess_4k_waystation_view.gui). Dependencies supply the other 16 templates for these windows.
- [Bureau sprites](../../RBG_ESS_4K/mod/interface/rbg_ess_bureau.gfx) use the game's `buttonstate_onlydisable.shader`, `button_automation_small_mask.dds`, `close_texture.dds` and `event_mask.dds`. The [panels](../../RBG_ESS_4K/mod/interface/rbg_ess_command_panel.gfx) use `buttonstate_onlyanim.shader`. The game supplies these resources.
- Dependencies supply the shared `interface/eventwindow.gui`. The description's lower margin is tracked separately in [UI-4K-001](../../TO_DO_EN.md#ui-4k-001--bottom-padding-in-event-windows).

[Guide](README_EN.md) · [Русский](VANILLA_CHANGES_RU.md)
