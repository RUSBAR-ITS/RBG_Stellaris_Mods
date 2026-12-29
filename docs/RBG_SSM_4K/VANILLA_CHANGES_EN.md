# RBG_SSM_4K 0.5.0 — affected vanilla objects

## Contents

- [Redesign 0.5.0](#redesign-050)
- [History through 0.4.0](#history-through-040)
- [Stations 0.4.0](#stations-040)
- [Stations 0.3.6](#stations-036)
- [Station test 0.3.2](#station-test-032)
- [Version 0.3.0](#version-030)
- [Trial 0.2.5](#trial-025)
- [Trial 0.2.4](#trial-024)
- [Trial 0.2.3](#trial-023)
- [Trial 0.2.2](#trial-022)
- [Trial 0.2.1](#trial-021)
- [Starbase window](#starbase-window)
- [Game data and functions](#game-data-and-functions)
- [Designs and orders](#designs-and-orders)
- [Localization](#localization)
- [Diagnostic copies 0.1.6 and 0.1.7](#diagnostic-copies-016-and-017)

[Русский](VANILLA_CHANGES_RU.md) · [Instructions](README_EN.md) · Stellaris 4.6.2 (9281), `v4.6.*`

## Redesign 0.5.0

- The [station window](../../RBG_SSM_4K/mod/interface/zz_rbg_ssm_4k_starbase_view.gui) defines `starbase_view`. Buttons open the [editor](../../RBG_SSM_4K/mod/interface/rbg_ssm_4k_editor.gui) and [price window](../../RBG_SSM_4K/mod/interface/rbg_ssm_4k_manual_price.gui) through `custom_gui` and events `rbg_ssm_4k.1` and `rbg_ssm_4k.2`.
- [Class sheets](../../RBG_SSM_4K/mod/interface/zz_rbg_ssm_4k_ship_classes.gfx) define `GFX_ship_class_medium` and `GFX_ship_class_small`. Frame 71 identifies a template design. [Icons](../../RBG_SSM_4K/mod/interface/rbg_ssm_4k_icons.gfx) and [reservation resources](../../RBG_SSM_4K/mod/interface/rbg_ssm_4k_reserve.gfx) reference game and mod textures.
- [Service hulls](../../RBG_SSM_4K/mod/common/ship_sizes/rbg_ssm_4k_orders.txt) use `starbase_defenses`. Visibility and purchases use `potential_construction` and `possible_construction`. The native queue charges the cost and the reservation and handles cancellation. Separate categories, modifiers and resources serve all 30 slots.
- The [hook](../../RBG_SSM_4K/mod/common/on_actions/rbg_ssm_4k_orders.txt) registers [event](../../RBG_SSM_4K/mod/events/rbg_ssm_4k_order_bindings.txt) `rbg_ssm_4k.3` with `on_ship_built`. [Completion](../../RBG_SSM_4K/mod/common/scripted_effects/rbg_ssm_4k_orders.txt) uses `fleet.starbase`, `set_starbase_module`, `set_starbase_building`, `create_ship`, `add_resource`, `delete_ship` and `create_message`.
- [Notifications](../../RBG_SSM_4K/mod/common/message_types/rbg_ssm_4k_orders.txt) use `GFX_message_other_construction_spaceport`. Rejections and skips use `FLEET_BUILD_ORDER_CANCELED_MESSAGE_TYPE`. The [source redesign impact list](../RBG_SSM_4K_REF/VANILLA_CHANGES_EN.md) records the original bindings before the prefix change.

## History through 0.4.0

The following material describes previous releases. Build, activation and test instructions apply only to the versions indicated.

## Stations 0.4.0

SSM uses the existing game hooks. In the main release the 30 resources `rbg_ssm_4k_reserve_1` … `rbg_ssm_4k_reserve_30` in `common/strategic_resources` form part of the native costs of the 30 order designs. The native queue debits one unit on purchase and refunds it on cancellation. On completion SSM returns one unit to the payer. The mod supplies the icons and labels. Ordinary platforms and ion cannons, vanilla files and both builds without reserves receive none of these resources. Shared effects, purchase checks and localization change only SSM definitions.

## Stations 0.3.6

SSM evaluates the `planet` and `planet?` conditions from six buildings’ `potential` blocks when calculating work on a ring. It checks `transit_hub`, `communications_jammer`, `disruption_field` and `command_center` separately with system-scoped `count_starbase_buildings` and `include_being_constructed = yes`. The Command Center requires `orbital_ring_tier_3` and the Transit Hub requires an owned colony in the system. These [rules](TZ_RING_CONFLICTS_EN.md) run in SSM scripts. Game files remain unchanged.

The editor uses `modules_info_header` and `buildings_info_header` in the ESS 4K `starbase_view`. Ring and deep space citadel selection checks `starbase`, `ship`, `fleet`, `owner` and level. The editor binds the planet name through `starbase.planet` and clears it on close only if the target exists. Both types exclude the system to primary starbase route.

- Sources under `common/` include `starbase_levels/02_orbital_ring_levels.txt`, `starbase_levels/04_space_citadel_levels.txt`, `ship_sizes/00_orbital_rings.txt`, `ship_sizes/00_space_citadel.txt`, `ship_sizes/00_starbases.txt`, `scripted_triggers/00_scripted_triggers.txt` and `scripted_triggers/05_scripted_triggers_biogenesis.txt`. Conditions and costs come from `starbase_modules/` and `starbase_buildings/`. The [catalogue](CATALOG_RING_CITADEL_EN.md) lists the definitions.
- The editor uses `has_building`, `has_building_construction`, `has_holding`, `owner.overlord`, `holding_orbital_assembly_complex`, `tech_titans` and `influence`. ESS provides row capacity and queue data. Planetary exclusions apply to the planet hosting the ring.
- The shared `on_ship_built` handler checks 30 SSM service hulls. Delivery uses `fleet.starbase`. It calls `set_starbase_module`, `set_starbase_building`, `create_ship`, `create_message` and `delete_ship`. No separate `on_finished` replay is performed. Slots 01 and 02 have their own reserves per type. The 0.3.2 probe hulls are excluded.

Stellaris, ESS and RB_ST files stay intact.

## Station test 0.3.2

The trial adds buttons to `modules_info_header` and `buildings_info_header` in `starbase_view`. A separate listener for `on_ship_built` from `common/on_actions/00_on_actions.txt` handles only three service hulls. A fourth hull tests `fleet.create_ship` and stays hidden from construction. The test uses `starbase_defenses`, `starbases`, `fleet.starbase`, global targets, `create_ship` and `delete_ship`. The handler leaves player platforms, regular designs, modules and buildings intact.

The trial passes literal design names to `add_global_ship_design` and `create_ship_design`. Button `allow` conditions use `custom_tooltip` and `fail_text` to report status. The set of affected vanilla files is unchanged in 0.3.2.

Names and tooltips use `orbital_ring`, `STARBASE_DEFENSES_TAB` and `STARBASE_DEFENSES`. The [specification](TZ_RING_CITADEL_EN.md#implementation-sequence) lists generator inputs for levels, capacity, requirements and resources. Extended quotes remain outside the playable trial.

## Version 0.3.0

The affected files and functions match [0.2.5](#trial-025). The release updates the version number. The ring and deep space citadel levels, hulls and equipment reviewed for the [next stage](TZ_RING_CITADEL_EN.md) remain untouched.

## Trial 0.2.5

- The [SSM notification](TZ_025_EN.md) has its own `common/message_types/rbg_ssm_4k_orders.txt`. The icon `GFX_message_other_construction_spaceport`, sound `advisor_notification_construction_complete` and map ping `ping_notification_green` come from `STARBASE_CONSTRUCTION_MESSAGE_TYPE` in `common/message_types/00_message_types.txt`. The new `rbg_ssm_4k_completed_setting` belongs to `economy`.
- The `on_ship_built` handler calls `create_message` on the owner. It uses `prev` for the installing starbase name and `root.solar_system` for the map target. The separate `rbg_ssm_4k_completed` type preserves native construction settings. No vanilla files are overridden.

## Trial 0.2.4

- The [equipment rules](TZ_EQUIPMENT_RULES_EN.md) use `common/starbase_modules/00_starbase_modules.txt`, `01_starbase_weapon_modules.txt` and `common/starbase_buildings/00_starbase_buildings.txt`. The editor counts completed modules only. Within a single SSM order, group positions stand in for `starbase_buildable_is_in_queue_before`. An earlier Beastport qualifies for the Dragon Hatchery only within SSM.
- System conflicts use `count_starbase_modules` including construction and vanilla `system_has_storm_repelling_tech` and `system_has_storm_attraction_tech` from `common/scripted_triggers/00_scripted_triggers.txt`. Local conflicts use `has_starbase_module` and `has_starbase_building`. Tooltips reference `sm_*` and `system_has_storm_*_tech_tt`. No new vanilla overrides.

## Trial 0.2.3

- In `common/scripted_loc/rbg_ssm_editor.txt`, the `value` field of `defined_text` reads `value:rbg_ssm_4k_missing`. The vanilla example `GetMinerVar1` appears in `common/scripted_loc/00_scripted_loc.txt` and `localisation/english/infernals_l_english.yml`. The order tooltip uses `This` for the selected starbase.
- Repeated button conditions now live in `common/scripted_triggers/rbg_ssm_4k_buttons.txt`. These triggers and shared price effects use `optimize_memory`. Draft validation uses `is_variable_set` and delivery logging reads owner variables. Vanilla files and the set of overrides are unchanged.

## Trial 0.2.2

- Added `interface/rbg_ssm_4k_reserve.gfx` following `interface/resources.gfx` and `interface/texticons.gfx`. Color and grayscale sizes are 34 × 34, large 58 × 58. Only SSM files for the two reserves and their 16 modifiers are added under `gfx/interface/icons/resources/` and `gfx/interface/icons/modifiers/`. Modifier icons are 45 × 45.
- Resource names reference the template keys. Descriptions use the `_desc` suffix following `minor_artifacts_desc`. Substitutions in `log` use the escaping in `common/scripted_effects/00_scripted_effects.txt`. No new vanilla overrides.

## Trial 0.2.1

- The required `heading` remains in `interface/rbg_ssm_4k_editor.gui`. Visible `rbg_ssm_4k_editor_title` uses `rbg_ssm_heading`. Native event windows are unchanged.
- The purchase condition uses `resource_stockpile_compare` and `complex_trigger_modifier` as in `common/script_values/07_script_values_shroud.txt`. Shortage text uses `check_variable_arithmetic`. Reused the `DESIGN_IS_BUILDING` key.
- Added two definitions in `common/strategic_resources` following `00_strategic_resources.txt`. Service hulls 01 and 02 each cost one corresponding unit. The trial uses `set_resource`, `add_resource`, `save_global_event_target_as` indexed by base, `on_ship_built` and `used_defense_platform_capacity_percent`. Manual cancellation refunds remain native.
- Rates use the existing `on_tech_increased` and `on_single_player_save_game_load` handlers. The RB_ST build also checks `rb_st_soviet_technology`. No additional vanilla overrides. The game still executes `on_finished`.

## Starbase window

The four editor lists use `autohide_scrollbars`. The accord windows in `interface/galaxy_view.gui` provide the example for `scroll_wheel_factor`. That file remains unchanged. The nested `rbg_ssm_group_labels` area moves with the composition without a separate scrollbar. Both ESS grids are preserved. SSM 4K sets `scroll_wheel_factor` to 16.

The [separate window](../../RBG_SSM_4K/mod/interface/rbg_ssm_4k_editor.gui) uses `moveable = yes`. Each list has a `background` using `GFX_invisible`. The `right_vertical_slider_thick` track sits inside the list. Shared scrollbar and event window definitions are unchanged.

In [0.0.23](TZ_WRAP_EN.md), names in `effectButtonType` use `multiline = yes` and `vertical_alignment = center`. The vanilla `interface/anomaly_view.gui` shows an example of button text wrapping. The game handles these properties through `buttonType`. Layout changes are confined to the mod’s `interface/rbg_ssm_4k_editor.gui`.

In [0.0.22](TZ_ICONS_EN.md) the editor uses `orientation = center` and `origo = center` as in `DiplomaticEventWindow` in `interface/diplomacy_event_view.gui`. Initial placement is independent of `starbase_side_view`. SSM resizes and repositions its own window elements, including `EVENT_DIPLO`. The starbase launch button, game textures and event bindings are unchanged.

The [interface file](../../RBG_SSM_4K/mod/interface/zz_rbg_ssm_4k_starbase_view.gui) overrides only the `starbase_view` object from vanilla `interface/starbase_view.gui`. Its source is the [ESS 4K window](../../RBG_ESS_4K/mod/interface/zz_rbg_ess_4k_starbase_view.gui). The `modules_info_header` contains the new `rbg_ssm_launch` button. Dependencies supply `starbase_side_view`, individual slot definitions and Bureau handlers.

The [editor event](../../RBG_SSM_4K/mod/events/rbg_ssm_4k_editor.txt) `rbg_ssm_4k.2` uses `country_event`, `diplomatic`, `custom_gui`, `custom_gui_option`, `force_open` and `auto_opens`. References include vanilla `events/biogenesis_crisis_events.txt` and `interface/diplomacy_curator_event_view.gui`. The game binds `heading`, `close`, `EVENT_DIPLO`, `option_list`, `option_button` and auxiliary diplomacy widgets by name. `CANCEL` is the `default_hide_option`. `SAVE` checks eligibility. The `after` block clears the session.

In 0.0.19 hidden controls follow `DiplomaticEventWindow` in `interface/diplomacy_event_view.gui`. The `portrait/portrait` and `portrait_background/portrait` widgets use `GFX_portrait_gamesetup_mask` and `GFX_portrait_character`, both declared as `portraitType` in `interface/core.gfx`. The `empire_flag` control uses `GFX_empire_flag_128`, a `flagSpriteType` in `interface/game_setup/customization.gfx`. Other hidden widgets reference native sprites from `interface/core.gfx`, `planet_view.gfx`, `fleet_view.gfx`, `galaxy_view.gfx` and `diplomacy_view.gfx`. Vanilla assets remain unchanged.

In 0.0.20 `alien_message` has `maxHeight` and `scrollbartype = "standardtext_slider"` as in `interface/diplomacy_event_view.gui`. The native scrollbar from `interface/core.gui` stays outside the visible editor. Checked the message background, decorations, `empire_ethics_icons`, `leader_traits_box`, `leader_traits_label` and opinion background. The native diplomacy window and scrollbar definitions remain unchanged.

## Game data and functions

- 0.1.8 recalculation (`events/rbg_ssm_4k_platform.txt`) subscribes to `on_single_player_save_game_load` and `on_tech_increased` in a separate file. It uses `every_country`, `is_ai`, `is_multiplayer`, `last_increased_tech` and `has_technology` and stores results in country variables. New text uses `TECH_BASE_COST` and existing defense type keys.
- The [platform model](../../Instruments/RBG_SSM/platform_parts.py) reads `ship_sizes`, `section_templates`, `component_slot_templates`, `component_templates` including `weapon_components.csv`, `inline_scripts`, `technology` and `scripted_variables` under `common/`. It uses the owner's `starbase_defenses_build` and `ship_military_station_small` categories from `common/economic_categories/00_common_categories.txt`, including resource adjustments. The class modifier `shipclass_military_station_build_cost_mult` is read from the owner and the station ship. Vanilla files remain unchanged.
- The [0.1.9 calculation](TZ_PLATFORM_ORDER_EN.md) uses the standard `ion_cannon` and `ION_CANNON_CORE`, a mandatory T weapon, `tech_titans` and component unlocks including `tech_archaeo_titan_beam`. Cannons exclude `ship_military_station_small_cost_mult`. Both rates refresh on the same game events.

- Repeated effect and trigger calls use `optimize_memory` as described in `common/scripted_effects/99_advanced_documentation.txt`. A `modifier` inside `script_values` supports a single operation. Quantity and time calculations use separate operations following `common/script_values/00_script_values.txt`.
- The generator reads `common/starbase_modules/`, `common/starbase_buildings/`, `common/inline_scripts/`, `common/scripted_variables/`, `common/economic_categories/`, `interface/icons.gfx` and English and Russian localization. It selects 77 regular base designs from 251 definitions. [Text icons](../../RBG_SSM_4K/mod/interface/rbg_ssm_4k_icons.gfx) reference game textures. Original designs remain intact.
- Native controls come from `interface/core.gui`, `core.gfx`, `main.gfx`, `planet_view.gfx`, `fleet_view.gfx`, `keyicons.gfx` and `texticons.gfx`. Dependencies supply 4K styling and fonts.
- The `effectButtonType` controls use `common/button_effects`. Entry checks ownership, single-player mode and five regular sizes from `common/starbase_levels/00_starbase_levels.txt`. Ship, fleet and system selections resolve through `starbase`, and `from` identifies the player. Editor effects check `rbg_ssm_4k_session` again before acting and use the optional scope `event_target:rbg_ssm_4k_focus?` for the base. In 0.0.20 preview and quote conditions use local `exists = prev` and `exists = owner` guards with the optional `prev?` and `owner?` scope switches.
- Scripted effects use country flags and variables prefixed with `rbg_ssm_`. Three navigation handlers set `rbg_ssm_pending` directly. Draft and saved data are separate. Visibility stays in the draft until saved. Selection uses a `switch` on `is_scope_type`. On launch `save_global_event_target_as` binds the base. The session checks `exists` and `is_owned_by = prev`. On exit `clear_global_event_target` releases the reference. Four containers use `verticalScrollbar`, `right_vertical_slider_thick`, `smooth_scrolling` and `clipping`.

## Designs and orders

The [Defenses tab](TZ_DEFENSE_LAYOUT_EN.md) uses `every_owned_design`, `count_owned_design`, `has_ship_owner_type`, `is_ship_size`, `save_global_event_target_as` and `clear_global_event_target`. Clearing a reference requires `exists`. In owner scope, `random_owned_ship` finds a unit for `GetDesignName`, checking `design` via `is_same_value`. Separately, `count_owned_ship` in the station's `fleet` counts local units. Native `military_station_small`, `ion_cannon`, `GFX_text_ship_size_military_station` and `GFX_text_ship_stats_damage` definitions stay intact.

As of [0.1.4](TZ_DEFENSE_LAYOUT_EN.md#corrections-in-014), `NAND` detects a missing or mismatched sample and an unavailable design in their respective checks. Both the estimate and the comparison start with numeric `base = 0` and read dynamic values via `add`. The set of overridden vanilla files is unchanged.

[0.1.5](TZ_DEFENSE_QUOTE_EN.md) reads capacity from the `modifier` of five base hulls, `station_modifier` and `triggered_station_modifier` entries for `defense_grid`, `reloading_bay` and `archaeo_rampart`. Installed items use `include_being_constructed = no`. The `owner` supplies `starbase_defense_platform_capacity_add` and `starbase_defense_platform_capacity_mult`. The `ship` readings appear separately. This uses `ceiling`, `trigger:used_defense_platform_capacity_percent` and `MOD_STARBASE_DEFENSE_PLATFORM_CAPACITY_ADD`. Duration reads `base_buildtime` from both hull files, `common/scripted_variables/03_scripted_variables_ships.txt`, `shipclass_military_station_build_speed_mult`, `shipsize_military_station_small_build_speed_mult` and `shipsize_ion_cannon_build_speed_mult`. For templates with defenses, `possible_construction` still denies purchase with a tooltip. No new game files are overridden.

- The [ten hulls](../../RBG_SSM_4K/mod/common/ship_sizes/rbg_ssm_4k_orders.txt), [sections](../../RBG_SSM_4K/mod/common/section_templates/rbg_ssm_4k_orders.txt) and [designs](../../RBG_SSM_4K/mod/common/global_ship_designs/rbg_ssm_4k_orders.txt) are separate additions. References include `common/ship_sizes/00_starbases.txt`, `common/section_templates/starbase.txt`, `common/global_ship_designs/000_documentation.txt` and native ion cannon models. The sections carry no weapons. Required sets and components follow `starfire_cannon` in `common/ship_sizes/28_infernals_ships.txt` and `NAME_Starfire_Cannon` in `common/global_ship_designs/global_ship_designs.txt`. All designs use `ION_CANNON_ZERO_POINT_REACTOR`, `SENSOR_1` and `COMBAT_COMPUTER_PLATFORM_ADVANCED` with `components_add_to_cost = no`.
- `every_owned_design`, `any_owned_design`, `count_owned_design` and `is_ship_size` check hull links. Since 0.0.24, `rbg_ssm_start` checks all ten slots on open and for each missing design calls `add_global_ship_design` as in `common/fallen_empires/00_fallen_empire.txt`. It then uses `create_ship_design`, `set_auto_upgrade_components` and `add_ship_design`. Regular designs and the ship designer are unchanged.
- In the [local 0.0.24 build](TZ_AUTO_DESIGNS_EN.md), `interface/zz_rbg_ssm_4k_ship_classes.gfx` overrides `GFX_ship_class_medium` and `GFX_ship_class_small` from `interface/icons.gfx`. The two Proper 4K UI sheets gain frame 71 for `rbg_ssm_template_01`…`10`. Frames 1–70, including `ion_cannon` at 26, are unchanged. Both sprites also appear outside Defenses.
- For each slot from 01 to 10, `success_text` and `fail_text` in `possible_construction` provide the [summary](TZ_AUTO_DESIGNS_EN.md#order-tooltip). The `ship?` scope receives a copy of the numerical quote for `This`. Quantities come from `This.Owner` and local conditions use `starbase`. `BUILDABLE_SHIP_NAME`, the native hull description and shared localization keys remain unchanged.
- All designs omit `is_special_buildable = yes`. In `common/country_types/00_country_types.txt` the regular `default` empire has `uses_special_buildables` disabled by default. SSM leaves country types and game rules unchanged.
- All designs follow the usual rules for selecting a culture. None specifies `graphical_culture`.
- All hulls use `potential_construction` to check the base, the owner’s saved checkbox and exactly one matching design. The `possible_construction` block checks loadout, missing quantities, row availability and `used_defense_platform_capacity_percent` through the [order conditions](../../RBG_SSM_4K/mod/common/scripted_triggers/rbg_ssm_4k_orders.txt). In 0.1.1 each slot checks its own quote for the selected base and the available resources. For defenses, `log` records the expected and actual counts for each ordered design.
- Completion retains checks for `is_scope_type`, `has_starbase_size`, the ESS value `rbg_ess_capacity`, `count_starbase_modules` and `count_starbase_buildings`. Station selection follows `military_station_small` in `common/ship_sizes/00_ship_sizes.txt` and `ion_cannon` in `common/ship_sizes/00_starbases.txt`.
- Calculations (`common/script_values/rbg_ssm_4k_plan.txt`) use `complex_trigger_modifier`, `check_variable_arithmetic` and `rbg_ess_count_committed` to compare counts with and without queued construction. Conditions (`common/scripted_triggers/rbg_ssm_4k_plan.txt`) check `has_technology`, `tech_hydroponics`, `tech_interstellar_fleet_traditions`, `has_starbase_module` and the regular `beastport` in `solar_system`. The check excludes `orbital_ring_beastport`. Regular bases use `potential`, `possible`, `empire_limit` and `abort_construction_trigger`. References to `starbase_buildable_is_in_queue_before` account for group order. Purchases requiring an unverified `on_finished` are disabled.
- For `empire_limit = 1` from `common/starbase_buildings/00_starbase_buildings.txt`, the [skip rule](TZ_EMPIRE_LIMIT_EN.md) uses `count_starbase_buildings` in `owner` scope with `type` and `include_being_constructed = yes`. This replaces the `any_system_within_border` loop. The installed count still uses `starbase` scope and excludes queued buildings.
- An [additional handler](../../RBG_SSM_4K/mod/common/on_actions/rbg_ssm_4k_orders.txt) extends `on_ship_built` from `common/on_actions/00_on_actions.txt`. The event (`events/rbg_ssm_4k_orders.txt`) flags the processed ship, checks `fleet.starbase` and ownership, calls `set_starbase_module` or `set_starbase_building` with literal `slot` indices from 1 to 300 and removes only the service instance via `delete_ship`. Native handlers remain in place.
- On `on_ship_built` the combined order checks outstanding quantities and capacity. In the starbase `fleet` scope, `create_ship` receives `design` through a saved `event_target` and `graphical_culture = owner`. `count_owned_ship` checks each design after delivery. The new defenses stay in the starbase fleet.
- Installation (`common/scripted_effects/rbg_ssm_4k_plan.txt`) uses starbase variables and `while`. For each group with a positive shortfall, `count` reads the starbase variable. See `events/assimilation_events.txt` for an example of a variable count. On rejection or a shortfall, `create_message` notifies the owner via `FLEET_BUILD_ORDER_CANCELED_MESSAGE_TYPE` from `common/message_types/00_message_types.txt` targeting `root.solar_system`.

- [Order categories](../../RBG_SSM_4K/mod/common/economic_categories/rbg_ssm_4k_orders.txt) are independent of vanilla categories. All ten designs use `generate_add_modifiers = { cost }` and [local modifiers](../../RBG_SSM_4K/mod/common/static_modifiers/rbg_ssm_4k_orders.txt) for ten resources and individual speed modifiers from `shipsize_rbg_ssm_template_01_build_speed_mult` through `shipsize_rbg_ssm_template_10_build_speed_mult`. Inputs are `resources.cost`, `resources.category`, `construction_days` and [component modifiers](../RBG_SSM/TZ_CATALOG_EN.md#selected-starbase-modifiers).
- Station pricing (`common/scripted_effects/rbg_ssm_4k_economy.txt`) and order validation (`common/scripted_triggers/rbg_ssm_4k_economy.txt`) use `owner.modifier:`, `ship.modifier:` for comparison, `shipclass_military_station_build_speed_mult`, `hide_presence_starbase_modifier`, `add_modifier`, `has_modifier`, `remove_modifier` and `clear_on_owner_change`. Before purchase, `resource_stockpile_compare` checks each required resource and `CANNOT_AFFORD` is shown with its name. The native queue handles payment.

## Localization

The editor uses `defined_text`, `event_target:rbg_ssm_4k_focus.GetName` and `event_target:rbg_ssm_4k_focus.Owner`. The record number comes from `[event_target:rbg_ssm_4k_focus.Owner.rbg_ssm_number]`. Design and section names reference their hull's localization. The game keys `SHIP_DESIGN` and `STARBASE_DEFENSES_TAB` remain in use. No vanilla strings are overridden. Purchase restrictions use `custom_tooltip` with `fail_text` and the keys `sm_shipyard`, `sm_beastport`, `military_station_small`. The warning and test price use `custom_tooltip_success`. Shortage numbers use `defined_text` in starbase scope. Additional keys include `sm_fleet_academy`, `sm_crew_quarters`, `sm_hydroponics_bay`, `sm_trading_hub`, `sm_anchorage` and `DAYS`. The totals tooltip compares modifiers using `OWNER`, `COST` and `rbg_ssm_d_read_*` variables.

## Diagnostic copies 0.1.6 and 0.1.7

Only the [manual save test](RESEARCH_MANUAL_DESIGN_EN.md) adds handlers for `on_single_player_save_game_load` and `on_ship_designed` to the lists in `common/on_actions/00_on_actions.txt`. Events `rbg_ssm_4k_md.1`–`rbg_ssm_4k_md.4` use `every_country`, `country_event`, `from`, `last_created_design`, `is_scope_type` and `log`. Inventory and comparison use `every_owned_design`, `any_owned_design`, `count_owned_design`, `has_ship_owner_type`, `is_ship_size` and `is_same_value`.

Reference handling uses `save_event_target_as`, `save_global_event_target_as` and `clear_global_event_target`. The owner stores numeric variables and the sample uses `set_design_flag` and `has_design_flag`. Logging probes `GetDate`, `GetName`, `GetNamePersistent`, `GetDesignName` and `GetDesignNamePersistent`. Vanilla files and Proper 4K UI's `interface/ship_designer.gui` remain untouched.
