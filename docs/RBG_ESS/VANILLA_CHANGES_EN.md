# Expanded Starbase Slots — affected vanilla files and functions

## Contents

- [Version 0.0.13](#version-0013)
- [Version 0.0.12](#version-0012)
- [Version 0.0.11](#version-0011)
- [Version 0.0.10](#version-0010)
- [Version 0.0.9](#version-009)
- [Version 0.0.8](#version-008)
- [Version 0.0.7](#version-007)
- [Version 0.0.6](#version-006)
- [Version 0.0.5](#version-005)
- [Version 0.0.4](#version-004)
- [Version 0.0.3](#version-003)
- [Version 0.0.2](#version-002)
- [Version 0.0.1](#version-001)

## Version 0.0.13

In `interface/starbase_view.gui`, the module, building and deep space citadel design panels are wider. The construction side panel starts at x = 993, and the other starbase tabs are centered. In `interface/waystation_view.gui`, the waystation stockpile and module panels are wider. Both windows anchor modifiers and the build queue to the right edge.

## Version 0.0.12

The Bureau buttons in `interface/starbase_view.gui` and `interface/waystation_view.gui` use the coupler sprite. It uses the vanilla `buttonstate_onlydisable.shader`, `button_automation_small_mask.dds` mask and `close_texture.dds` animation texture. The three event sprites use the vanilla `gfx/interface/situation_log/event_mask.dds` mask. [Sprite definitions](../../RBG_ESS/mod/interface/rbg_ess_bureau.gfx)

## Version 0.0.11

The Bureau buttons in `interface/starbase_view.gui` and `interface/waystation_view.gui` now use the `rbg_ess_button_tooltip` tooltip. Both capacity calculations use hulls from the same four vanilla files, owner capacity modifiers and the `count_starbase_modules` and `count_starbase_buildings` triggers with queued items included. The four chains’ terminal ceiling and the ESS technical hulls share one constant. [Capacity calculations](../../RBG_ESS/mod/common/script_values/rbg_ess_capacity.txt)

## Version 0.0.10

The [starbase view](../../RBG_ESS/mod/interface/starbase_view.gui) and [waystation view](../../RBG_ESS/mod/interface/waystation_view.gui) now use a mod background for `class_info`. The background and cover use the vanilla `gfx/FX/buttonstate_onlyanim.shader`. The cover uses `no_clicksound` and the vanilla `no_sound` hover sound.

## Version 0.0.9

In [starbase_view.gui](../../RBG_ESS/mod/interface/starbase_view.gui) the cover spans `next_class_name` and `upgrade` inside `upgrade_info`. In [waystation_view.gui](../../RBG_ESS/mod/interface/waystation_view.gui) it covers `upgrade` inside `class_info`. The hull check uses the game trigger `is_ship_size`. [Visibility condition](../../RBG_ESS/mod/common/button_effects/rbg_ess_station.txt)

## Version 0.0.8

The mod supplies the files below at their vanilla `common/starbase_levels` paths. Relative to 0.0.7, each has one new field linking its final playable tier to a `next_level`. The regular Citadel retains the fifth and sixth keys from the earlier experiment in `00_starbase_levels.txt`.

| Vanilla file | Tier with the new link |
| --- | --- |
| [00_starbase_levels.txt](../../RBG_ESS/mod/common/starbase_levels/00_starbase_levels.txt) | `starbase_level_citadel` |
| [02_orbital_ring_levels.txt](../../RBG_ESS/mod/common/starbase_levels/02_orbital_ring_levels.txt) | `starbase_level_orbital_ring_tier_3` |
| [04_space_citadel_levels.txt](../../RBG_ESS/mod/common/starbase_levels/04_space_citadel_levels.txt) | `starbase_level_deep_space_citadel_3` |
| [05_waystation_levels.txt](../../RBG_ESS/mod/common/starbase_levels/05_waystation_levels.txt) | `starbase_level_waystation_3` |

All four technical tiers and hulls have new mod IDs. The playable hulls load from Stellaris. [Technical tiers](../../RBG_ESS/mod/common/starbase_levels/rbg_ess_technical_levels.txt) · [Technical hulls](../../RBG_ESS/mod/common/ship_sizes/rbg_ess_technical_hulls.txt)

## Version 0.0.7

The Stellaris 4.6.1 tier file appends keys 5 and 6 to `building_slots` for the regular Citadel (`starbase_level_citadel`). The list now has six positions. The vanilla `starbase_citadel` hull supplies a base capacity of 4. [Mod tier file](../../RBG_ESS/mod/common/starbase_levels/00_starbase_levels.txt)

## Version 0.0.6

The removal check uses hull sizes from `common/ship_sizes/00_starbases.txt`, `00_orbital_rings.txt`, `00_space_citadel.txt` and `00_waystations.txt` in game version 4.6.1. Waystations use the game constants `@waystation_modules_2`, `@waystation_modules_4` and `@waystation_modules_6`. The calculation includes the owner's capacity modifier. A `complex_trigger_modifier` reads `count_starbase_modules` or `count_starbase_buildings` with `include_being_constructed = yes` on the selected station. [Capacity and occupancy calculations](../../RBG_ESS/mod/common/script_values/rbg_ess_capacity.txt)

## Version 0.0.5

The menu resolves the station ship through `starbase.ship`. Variable operations and `export_modifier_to_variable` run on that ship. The starbase uses `add_modifier`, `remove_modifier` and `has_modifier` for its local modifier, following the vanilla use of `hide_presence_starbase_modifier` in `events/origin_events_grand_archive.txt`. The game counts installed and queued items on the starbase and reads the capacity stat from its ship.

## Version 0.0.4

The menu applies `starbase_building_capacity_add` to the selected station for buildings or `starbase_module_capacity_add` for waystation modules. Removal uses `count_starbase_buildings` or `count_starbase_modules` with `include_being_constructed = yes`. The game loads the vanilla hull definitions and tier slot lists. The [0.0.3 entry](#version-003) lists the two UI windows.

## Version 0.0.3

The two window layouts come from UI Overhaul Dynamic (Workshop `1623423360`). In both windows the `class_info` container on `starbase_tab` gains the `rbg_ess_station_menu` button beside `details`.

| Game path | Window |
| --- | --- |
| [interface/starbase_view.gui](../../RBG_ESS/mod/interface/starbase_view.gui) | Starbase, orbital ring and deep space citadel |
| [interface/waystation_view.gui](../../RBG_ESS/mod/interface/waystation_view.gui) | Waystation |

The mod supplies the button handler and event. The button uses the game's `GFX_button_automation_small` sprite. Removing the hull and tier definitions from 0.0.2 restores game-defined capacity.

## Version 0.0.2

Based on Stellaris v4.6.1 (25d2). The hull `modifier` blocks set `starbase_module_capacity_add`, `starbase_building_capacity_add`, or both. The corresponding tier definitions list the keys in `module_slots`, `building_slots`, or both. Deep space citadels use building slots only. Waystations use shared module slots only.

| Installation | Hulls in `common/ship_sizes` | Tiers in `common/starbase_levels` |
| --- | --- | --- |
| Starbase | `00_starbases.txt` | `00_starbase_levels.txt` |
| Orbital ring | `00_orbital_rings.txt` | `02_orbital_ring_levels.txt` |
| Deep space citadel | `00_space_citadel.txt` | `04_space_citadel_levels.txt` |
| Waystation | `00_waystations.txt` | `05_waystation_levels.txt` |

## Version 0.0.1

The list is empty. The template package contains only the mod descriptor.
