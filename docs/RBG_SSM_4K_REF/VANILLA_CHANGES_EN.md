# RBG_SSM_4K_REF — vanilla files and functions

## Contents

- [References in 0.0.43](#references-in-0043)
- [References in 0.0.42](#references-in-0042)
- [References in 0.0.41](#references-in-0041)
- [References in 0.0.40](#references-in-0040)
- [References in 0.0.39](#references-in-0039)
- [References in 0.0.38](#references-in-0038)
- [References in 0.0.37](#references-in-0037)
- [References in 0.0.36](#references-in-0036)
- [References in 0.0.35](#references-in-0035)
- [Scope](#scope)
- [References in 0.0.34](#references-in-0034)
- [References in 0.0.33](#references-in-0033)
- [References in 0.0.31](#references-in-0031)
- [References in 0.0.30](#references-in-0030)
- [References in 0.0.29](#references-in-0029)
- [References in 0.0.28](#references-in-0028)
- [References in 0.0.27](#references-in-0027)
- [References in 0.0.26](#references-in-0026)
- [References in 0.0.25](#references-in-0025)
- [References in 0.0.24](#references-in-0024)
- [References in 0.0.23](#references-in-0023)
- [References in 0.0.22](#references-in-0022)
- [References in 0.0.20](#references-in-0020)
- [References in 0.0.18](#references-in-0018)
- [References in 0.0.16](#references-in-0016)
- [References in 0.0.15](#references-in-0015)
- [References in 0.0.14](#references-in-0014)
- [References in 0.0.13](#references-in-0013)
- [References in 0.0.11](#references-in-0011)
- [References in 0.0.10](#references-in-0010)
- [References in 0.0.8](#references-in-008)
- [References in 0.0.7](#references-in-007)
- [References in 0.0.6](#references-in-006)
- [References in 0.0.5](#references-in-005)
- [References in 0.0.3](#references-in-003)
- [References in 0.0.2](#references-in-002)
- [References in 0.0.1](#references-in-001)

[Русский](VANILLA_CHANGES_RU.md)

## References in 0.0.43

- The [hook](../../RBG_SSM_4K_REF/mod/common/on_actions/rbg_ssm_4k_ref_orders.txt) subscribes to `on_ship_built` from `common/on_actions/00_on_actions.txt`. The [ship event](../../RBG_SSM_4K_REF/mod/events/rbg_ssm_4k_ref_order_bindings.txt) selects only the 30 service hulls. No game file is replaced.
- The [purchase gate](../../RBG_SSM_4K_REF/mod/common/scripted_triggers/rbg_ssm_4k_ref_orders.txt) uses `resource_stockpile_compare` and the occupied defense fraction. The native queue handles payment and cancellation.
- [Delivery](../../RBG_SSM_4K_REF/mod/common/scripted_effects/rbg_ssm_4k_ref_orders.txt) uses `fleet.starbase`, `set_starbase_module`, `set_starbase_building`, `create_ship`, `add_resource`, `delete_ship` and `create_message`. The new [message type](../../RBG_SSM_4K_REF/mod/common/message_types/rbg_ssm_4k_ref_orders.txt) uses `GFX_message_other_construction_spaceport`. Rejections and skips use `FLEET_BUILD_ORDER_CANCELED_MESSAGE_TYPE` from `common/message_types/00_message_types.txt`.

## References in 0.0.42

The [REF bindings](../../RBG_SSM_4K_REF/mod/interface/zz_rbg_ssm_4k_ref_ship_classes.gfx) override the shared `GFX_ship_class_medium` and `GFX_ship_class_small` sprites from `interface/icons.gfx`. In `interface/starbase_view.gui`, the `ship_type` field of `starbase_view_buildable_ship_list_entry` uses the medium size. The hull selects the frame through `ship_class_icon_frame`. The two SSM 4K sheets contain the original 70 Proper 4K UI frames and the additional frame 71. Window layouts and vanilla files remain unchanged.

## References in 0.0.41

[Registration](../../RBG_SSM_4K_REF/mod/common/scripted_effects/rbg_ssm_4k_ref_menu.txt) passes the complete name to `add_global_ship_design` and `create_ship_design`. Duration calculations use `divide` and `multiply` in `check_variable_arithmetic`. See `events/origin_events_5.txt` line 138 and `events/astral_planes_events.txt` line 823 for examples. The [defense check](../../RBG_SSM_4K_REF/mod/common/scripted_triggers/rbg_ssm_4k_ref_saved_defense.txt) uses `has_technology` in `owner` scope. No vanilla files were changed.

## References in 0.0.40

The [menu hulls](../../RBG_SSM_4K_REF/mod/common/ship_sizes/rbg_ssm_4k_ref_orders.txt) use the class, construction method, model references and component sets of `ion_cannon` in `common/ship_sizes/00_starbases.txt` starting at line 1041. See `events/anomaly_events_2.txt` line 643 for a `create_ship_design` example. Registration and visibility use `add_global_ship_design`, `last_created_design`, `add_ship_design`, `any_owned_design` and `count_owned_design`. Station checks use `is_scope_valid`. The game loads new definitions with the REF prefix. No vanilla files are replaced.

## References in 0.0.39

The [registry check](../../RBG_SSM_4K_REF/mod/common/scripted_triggers/rbg_ssm_4k_ref_saved_defense.txt) uses `any_owned_design` with `is_ship_size`, as in `events/machine_age_events.txt` at lines 347 and 369. The owner type uses `has_ship_owner_type` from `common/scripted_triggers/10_scripted_triggers_forceofwill.txt` at line 1432. The exact revision uses `is_same_value`. In the fleet count, `@prev.owner` addresses the tested ship's owner from its design scope. No game file is replaced.

## References in 0.0.38

The [occupied slot count](../../RBG_SSM_4K_REF/mod/common/script_values/rbg_ssm_4k_ref_defense.txt) uses `count_owned_ship` and `is_ship_size` in the station fleet. In Stellaris 4.6.2 the `size_multiplier` for `military_station_small` is 1 in `common/ship_sizes/00_ship_sizes.txt` at line 1553 and for `ion_cannon` it is 8 in `common/ship_sizes/00_starbases.txt` at line 1052. The starbase reads `used_defense_platform_capacity_percent`, also used in `common/scripted_actions/04_dyson_gun.txt`. The [tolerance](../../Instruments/RBG_SSM/defense.py#L295) follows SSM 4K 0.4.0.

Tooltips reference `DEFENSE`, `QUEUE`, `USED` and `DASH` from `localisation/english/main_1_l_english.yml`, `localisation/english/main_2_l_english.yml` and the corresponding Russian files. No game files are replaced.

## References in 0.0.37

In Stellaris 4.6.2 all 27 resources in `common/strategic_resources/00_strategic_resources.txt` have file pairs in `gfx/interface/icons/resources/`, for example `energy.dds` and `energy_grey.dds`. Resource definitions contain no icon paths. Sprite names were checked against `interface/resources.gfx`. [REF reserves](TZ_EDITOR_ICONS_EN.md#eight-reserve-textures) follow the same naming convention with their own keys and artwork. Game files are unchanged.

## References in 0.0.36

The [defense icons](../../RBG_SSM_4K_REF/mod/interface/rbg_ssm_4k_ref_icons.gfx) use the same `gfx/interface/icons/ship_classes_medium.dds` and `noOfFrames = 70` as `GFX_ship_class_medium` in `interface/icons.gfx`. The inline frame convention follows `GFX_text_fleet_status` in `interface/texticons.gfx` and `£fleet_status|2£` in `FLEET_MANAGER_SHIP_DESIGN_UPGRADABLE_COUNT` from `localisation/english/apocalypse_l_english.yml` and `localisation/russian/apocalypse_l_russian.yml`. No game files are replaced.

## References in 0.0.35

In `interface/starbase_view.gui`, the `starbase_view_buildable_ship_list_entry` uses `GFX_ship_class_medium`. The [REF icons](../../RBG_SSM_4K_REF/mod/interface/rbg_ssm_4k_ref_icons.gfx) reference frames 27 and 26 of this sprite from `interface/icons.gfx` through `sprite_sheet_sprite_type` and `default_frame`. The original sheet `gfx/interface/icons/ship_classes_medium.dds` stays in the game. Design types were checked against `common/ship_sizes/00_ship_sizes.txt` and `common/ship_sizes/00_starbases.txt`.

The [reserve bindings](../../RBG_SSM_4K_REF/mod/interface/rbg_ssm_4k_ref_reserve.gfx) follow naming examples in `interface/resources.gfx`, `interface/texticons.gfx` and `interface/modifiers.gfx`. The eight names map to six designs following the energy credit icons in `gfx/interface/icons/modifiers/`. The package uses original reserve art. No new game file overrides.

## Scope

The [REF editor](README_EN.md) uses the ESS 4K station window. Other listed vanilla definitions supply data and interface conventions. Earlier entries describe archived builds. Release 0.4.0 has a [separate SSM 4K list](../RBG_SSM_4K/VANILLA_CHANGES_EN.md).

## References in 0.0.34

The [price tooltip](../../RBG_SSM_4K_REF/mod/localisation/english/rbg_ssm_4k_ref_editor_l_english.yml) uses `BASE` from `localisation/english/main_1_l_english.yml` and `ship_components`, `ship_sections` from `localisation/english/megacorp_l_english.yml`. Design categories are defined in `common/economic_categories/00_common_categories.txt`. The checks use the game's `if`, `limit`, `else_if` and `else` branches. No new vanilla overrides.

## References in 0.0.33

- The [price window](../../RBG_SSM_4K_REF/mod/interface/rbg_ssm_4k_ref_manual_price.gui) uses `interface/diplomacy_event_view.gui` and ten game textures from `gfx/interface/icons/resources/`. Textures are read from the game.
- The [calculation](../../RBG_SSM_4K_REF/mod/common/script_values/rbg_ssm_4k_ref_manual_price.txt) reads owner and station ship class cost and speed modifiers, size speed and the `starbase_defenses_build` and `ship_military_station_small` categories from `common/economic_categories/00_common_categories.txt`. Durations of 60 and 480 days come from `common/scripted_variables/03_scripted_variables_ships.txt` for `common/ship_sizes/00_ship_sizes.txt` and `common/ship_sizes/00_starbases.txt`. Vanilla files are unchanged.

## References in 0.0.31

The [cap calculation](../../RBG_SSM_4K_REF/mod/common/script_values/rbg_ssm_4k_ref_defense.txt) uses the level from `has_starbase_size`, dictionary entries for stations from `common/ship_sizes/{00_starbases,00_orbital_rings,00_space_citadel}.txt` and the owner modifiers `starbase_defense_platform_capacity_add` and `starbase_defense_platform_capacity_mult`. The label uses `MOD_STARBASE_DEFENSE_PLATFORM_CAPACITY_ADD` from `localisation/english/modifiers_1_l_english.yml`. Context checks use `exists`, `is_scope_type` and `is_variable_set`. No additional vanilla files are overridden.

## References in 0.0.30

[Station counts](../../RBG_SSM_4K_REF/mod/common/script_values/rbg_ssm_4k_ref_defense.txt) use `fleet`, `count_owned_ship`, `design` and `is_same_value`. The [conditions](../../RBG_SSM_4K_REF/mod/common/scripted_triggers/rbg_ssm_4k_ref_defense.txt) include `has_starbase_size` and a `has_technology` check for `tech_titans`. Design names use `create_fleet`, `set_name`, `save_global_event_target_as`, `GetName` and `delete_fleet`. Image references in `gfx/interface/icons/technologies/` point to `tech_space_defense_station_1.dds` and `tech_perdition_beam.dds`. No additional vanilla files are overridden.

## References in 0.0.29

The [registry](../../RBG_SSM_4K_REF/mod/common/scripted_effects/rbg_ssm_4k_ref_registry.txt) checks type with `is_ship_size` and template reserves with `resource_stockpile_compare`. Revision references use `save_global_event_target_as` from design scope with a country binding and `clear_global_event_target` in country scope. [Matching](../../RBG_SSM_4K_REF/mod/common/scripted_effects/rbg_ssm_4k_ref_designs.txt) uses `every_owned_design` and `is_same_value`. No additional vanilla files are overridden.

## References in 0.0.28

The editor uses `GFX_tiles_frame_button` from `interface/planet_view.gfx`. Checkboxes and removal use `TRIGGER_PASS` and `TRIGGER_FAIL` with icons from `interface/texticons.gfx`. The warning color `§U` comes from `interface/fonts.gfx`. Headers use `TARGET` and `BUILD`. Reasons reference game localization for equipment, objects and requirements. Storm conflicts follow both branches of `system_has_storm_attraction_tech` and `system_has_storm_repelling_tech` in `common/scripted_triggers/00_scripted_triggers.txt`. The check uses `any_starbase_in_system` to distinguish equipment installed or queued on a station from a planetary center. REF supplies the warning icon. No game files are replaced.

## References in 0.0.27

The [status line](../../RBG_SSM_4K_REF/mod/interface/rbg_ssm_4k_ref_editor.gui) uses `effectButtonType` and `potential` for station checks following `interface/fleet_view.gui` and `common/button_effects/behemoth_effects.txt`. The outpost variant uses `has_starbase_size = starbase_outpost`. No vanilla files were replaced.

## References in 0.0.26

The REF window uses `containerWindowType` with `clipping = no` for labels and `alwaysTransparent = yes` for the dynamic heading. Standard and grayscale icons follow [SSM 4K](../../Instruments/RBG_SSM/reserve.py) conventions for paths in `gfx/interface/icons/resources/` and the names `GFX_resource_`, `GFX_text_resource_`, `GFX_text_`. This iteration adds or replaces no vanilla files.

## References in 0.0.25

The [editor](README_EN.md) uses `save_global_event_target_as`, `is_owned_by` and `effectButtonType` with dynamic `buttonText`. The nested `inline_script` parameter follows `common/inline_scripts/trait/icon.txt`. Resource icon names were checked against `interface/resources.gfx` and modifier paths against the Stellaris 4.6.2 log. All new definitions belong to REF. The set of overridden vanilla files is unchanged.

## References in 0.0.24

The `optimize_memory` directive documented in the installed game's `common/scripted_effects/99_advanced_documentation.txt` applies to REF definitions in `common/scripted_effects/` and `common/scripted_triggers/`. Repeated calls can share a template. Error logs may identify the call site less precisely. The set of vanilla files overridden stays unchanged.

## References in 0.0.23

- The [REF station window](../../RBG_SSM_4K_REF/mod/interface/zz_rbg_ssm_4k_ref_starbase_view.gui) overrides the view from `interface/starbase_view.gui`. It starts from the [ESS 4K window](../../RBG_ESS_4K/mod/interface/zz_rbg_ess_4k_starbase_view.gui) and adds four `effectButtonType` controls in the headers.
- The editor uses `country_event`, `custom_gui`, `custom_gui_option` and the conventions of `interface/diplomacy_event_view.gui`. New hidden resources under `common/strategic_resources/` use `set_resource` and `resource_stockpile_compare`. Vanilla events and resources remain unchanged.

## References in 0.0.22

- The [4.6.2 catalog](CATALOG_462_EN.md) and [profile](../../Instruments/RBG_SSM/ref_ui/editor_rules.json) cover `common/starbase_modules/`, `common/starbase_buildings/`, `common/inline_scripts/`, `common/scripted_variables/`, `common/economic_categories/`, `common/technology/`, `common/scripted_triggers/`, `common/starbase_levels/` and `common/ship_sizes/`. Each run records input paths and hashes in `inputs/sources.json`. Icon and name checks use `interface/icons.gfx`, textures and `localisation/{english,russian}/`.
- Station checks read `has_technology`, `count_starbase_modules`, `count_starbase_buildings`, equipment presence and type, local conditions, owner modifiers and ring conditions. Expanded Starbase Slots 4K supplies `rbg_ess_capacity` and `rbg_ess_count_committed`.
- Defense uses `every_owned_design`, `has_ship_owner_type`, `is_ship_size`, `is_same_value`, `save_global_event_target_as`, `exists` and `clear_global_event_target`. This build excludes test events and interface overrides.

## References in 0.0.20

- For `.105` the reference controls are `defenses_tab`, `open_defense_designs` and `starbase_view_panel_buildables_entry` in `interface/starbase_view.gui`. The purchase view is used for manual comparison. The `every_owned_design` entry in `script_documentation/effects.log` specifies no order.
- Column headings reference `military_station_small_plural` and `ion_cannon_plural` from `localisation/english/main_1_l_english.yml`. Traversal, revision matching and name retrieval reuse the functions [listed for 0.0.18](#references-in-0018). No vanilla definitions change.

## References in 0.0.18

- Design types `military_station_small` and `ion_cannon` come from `common/ship_sizes/00_ship_sizes.txt` and `common/ship_sizes/00_starbases.txt`. Selection uses `every_owned_design`, `has_ship_owner_type` and `is_ship_size`. The reference is checked with `any_owned_design` and `is_same_value`.
- Name display uses `create_fleet`, `num_ships`, `owner`, `leader`, `set_fleet_flag`, `has_fleet_flag`, `save_event_target_as`, `set_name`, `GetName` and `delete_fleet`. Global design references use `save_global_event_target_as` and `clear_global_event_target` scoped to the country.
- Native `custom_gui` and `custom_gui_option` bindings were checked against `interface/diplomacy_caravaneer_event_view.gui` and `events/caravaneer_events.txt`. Type keys, `BACK`, `CLOSE` and `COST` come from `localisation/english/main_1_l_english.yml`. No overrides.

## References in 0.0.16

Icon fields use `font_text_16`. The size check reads the headers of 91 textures under `gfx/interface/icons/modules/` in the game and overrides at the same paths in Proper 4K UI. Sprite references are unchanged. Game and dependency files remain untouched.

## References in 0.0.15

Checked `x`, `y` coordinate order against `interface/starbase_view.gui`. Escaping for `log` lookups follows `print_scope_effect` in `common/scripted_effects/00_scripted_effects.txt`. No vanilla files or functions are overridden. Catalog sources are unchanged.

## References in 0.0.14

- The [profile](../../Instruments/RBG_SSM/ref_ui/profile.json) reads base and ring files under `common/starbase_modules/` and `common/starbase_buildings/`, including weapons and dependencies under `common/inline_scripts/`. Station families use `is_normal_starbase`, `is_orbital_ring` and `is_space_citadel`. These inputs supply fixture data only.
- `interface/icons.gfx` supplies paths to 91 textures for 118 variants. Display uses `GFX_text_`, `defined_text`, `buttonText` and `custom_tooltip`. Component and category names, including `sm_ideology_beacon_built` and `sm_voidlure`, are checked under `localisation/english/` and `localisation/russian/`.
- Four containers use `right_vertical_slider_thick`, `autohide_scrollbars` and `smooth_scrolling`. Country layout uses `while`, `change_variable`, `multiply_variable`, `set_country_flag`, `has_country_flag` and `remove_country_flag`. No system or star references and no vanilla overrides.

## References in 0.0.13

- The two cards were checked against `shipyard` in `common/starbase_modules/00_starbase_modules.txt` and `fleet_academy` in `common/starbase_buildings/00_starbase_buildings.txt` for Stellaris 4.6.2. Station conditions are fixed for the test. Actual modules and buildings remain unchanged.
- Readers use `inline_script`, an effect and trigger parameter, `is_variable_set`, `check_variable` and `check_variable_arithmetic`. The window uses `custom_gui`, `custom_gui_option`, `effectButtonType`, `save_global_event_target_as` and `clear_global_event_target`. Calls to `clear_variables` target only this test's variable namespaces.
- Windows use native diplomatic event elements, `GFX_evt_space_station`, the `alloys` and `resource_time` icons, and `sm_shipyard`, `sm_fleet_academy`, `DAYS`, `SAVE`, `CLOSE` and `BLANK_STRING`. The station window, playsets and game files are unchanged.

## References in 0.0.11

[Event .30](archive/0.0.11/mod/events/rbg_ssm_4k_ref_stale.txt) no longer uses `last_created_design`. Selection for B uses `every_owned_design`, `any_owned_ship`, `design` and `is_same_value` with `prevprevprev` pointing back to the candidate as in `.20`. The [flag probe](archive/0.0.11/mod/events/rbg_ssm_4k_ref_probe.txt) still uses `last_created_design`. Window `.35` uses vanilla `GFX_evt_space_station` and `CLOSE`.

## References in 0.0.10

- [Events .30–.34](archive/0.0.11/mod/events/rbg_ssm_4k_ref_stale.txt) use `last_created_design` for the control revision and `save_global_event_target_as` and `clear_global_event_target` for the separate unbuilt sample. Checked against `logs/script_documentation/scopes.log` (198) and `effects.log` (745–751).
- The [triggers](archive/0.0.11/mod/common/scripted_triggers/rbg_ssm_4k_ref_stale.txt) and [effects](archive/0.0.11/mod/common/scripted_effects/rbg_ssm_4k_ref_stale.txt) check `exists`, `any_owned_design`, `any_owned_ship` and `is_same_value` separately. Display reuses `set_name`, `delete_fleet`, `GetName`, `GFX_evt_space_station`, `military_station_small` and `CLOSE`. No new event hooks were added.

## References in 0.0.8

[Event .20](archive/0.0.11/mod/events/rbg_ssm_4k_ref_name.txt) now calls `log` with a literal fleet target in `[event_target:...GetName]`, following the substitution example in `events/astral_planes_events.txt` (207). The set of vanilla functions is unchanged.

## References in 0.0.7

- [Windows .21 and .22](archive/0.0.11/mod/events/rbg_ssm_4k_ref_name.txt) use `picture = GFX_evt_space_station` following `events/country_events_1.txt` (3163). The sprite in `interface/eventpictures.gfx` (832) references `gfx/event_pictures/space_station.dds`.
- The [name check](archive/0.0.11/mod/common/scripted_effects/rbg_ssm_4k_ref_name.txt) uses an event-local country reference via `save_event_target_as`. If the fleet reference still resolves after the guarded `delete_fleet` request, the log reads `GetName` through `event_target`. See `events/astral_planes_events.txt` (207) for a similar substitution in `log`.

## References in 0.0.6

- [Events .20–.22](archive/0.0.11/mod/events/rbg_ssm_4k_ref_name.txt) use `country_event`, `every_owned_design`, `any_owned_ship`, `design` and `is_same_value`. The ordinal counter uses `set_variable`, `change_variable` and `clear_variable`. Conditional descriptions in standard event windows follow `events/anomaly_events_1.txt`, lines 287–299. No new `on_actions` hooks are used.
- [Copying and deletion](archive/0.0.11/mod/common/scripted_effects/rbg_ssm_4k_ref_name.txt) use `create_fleet`, `save_event_target_as`, `set_fleet_flag`, `set_name`, `log` and `delete_fleet`. In `common/scripted_effects/nomads_effects.txt` (5271, 5290), the source is a fleet. The probe passes a country and then a design. See `common/scripted_effects/psionic_auras_scripted_effects.txt` (777) for parameterized deletion.
- [Conditions](archive/0.0.11/mod/common/scripted_triggers/rbg_ssm_4k_ref_name.txt) check the type, `num_ships`, `owner`, `leader`, `has_fleet_flag`, reference availability and player identity. See `effects.log`, `triggers.log` and `scopes.log` in `logs/script_documentation`.
- In `localizations.log`, `Fleet` lists `GetName` and `GetNamePersistent`. `Dead Fleet` lists `GetName`. The [English text](archive/0.0.11/mod/localisation/english/rbg_ssm_4k_ref_l_english.yml) uses `military_station_small` and `CLOSE` from `main_1_l_english.yml` and references to the captured samples. Name access after fleet deletion awaits in-game verification.

## References in 0.0.5

- [Event registration](archive/0.0.11/mod/common/on_actions/rbg_ssm_4k_ref_probe.txt) extends `on_ship_designed` and `on_single_player_save_game_load` from `common/on_actions/00_on_actions.txt`. The design event runs in country scope. The load event starts without a scope and selects the player via `every_country`.
- [Events](archive/0.0.11/mod/events/rbg_ssm_4k_ref_probe.txt) use `every_owned_ship`, `design`, `any_owned_design`, `save_event_target_as` and the built platform's `GetDesignName`. The only `set_design_flag` call occurs at startup. Cleanup calls `remove_design_flag` on flagged designs belonging to the owner. See `common/specialist_subject_perks/00_specialist_subject_perks.txt` for a vanilla design flag example.
- [Triggers](archive/0.0.11/mod/common/scripted_triggers/rbg_ssm_4k_ref_probe.txt) verify player, owner and design type via `is_ai`, `is_multiplayer`, `is_same_value`, `has_ship_owner_type` and `is_ship_size = military_station_small`.
- [Observation](archive/0.0.11/mod/common/scripted_effects/rbg_ssm_4k_ref_probe.txt) uses `every_owned_design`, `has_design_flag`, `exists` and `is_same_value`. Temporary counters are removed with `clear_variables`. The probe checks `FROM` and `last_created_design` before the main scan. Scope and function references come from `scopes.log`, `triggers.log`, `effects.log` and `localizations.log` in `logs/script_documentation`.

## References in 0.0.3

- The [catalog](archive/0.0.11/mod/common/scripted_effects/rbg_ssm_4k_ref.txt) uses `potential` conditions from `common/starbase_modules/00_starbase_modules.txt` for `shipyard`, `astromining_bay`, `anchorage` and `solar_panel_network`. The `is_normal_starbase` check comes from `common/scripted_triggers/00_scripted_triggers.txt`.
- `capital_scope.solar_system.starbase` and `is_owned_by` check the base. `count_starbase_modules` counts built and queued `beastport` modules in the system. `has_civic` and `has_technology` check the owner's `civic_machine_astromining_drones` and `tech_solar_panel_network`.
- Iteration uses `while`, `set_variable`, `change_variable`, `check_variable` and `clear_variable`. The [toggle](archive/0.0.11/mod/common/button_effects/rbg_ssm_4k_ref.txt) uses `has_country_flag`, `set_country_flag` and `remove_country_flag`. Four existing systems provide distinct module identities.
- Added keys `sm_astromining_bay` and `sm_solar_panel_network` from `main_2_l_english.yml` and `main_2_l_russian.yml`. [Icons](archive/0.0.11/mod/interface/rbg_ssm_4k_ref.gfx) reference `gfx/interface/icons/modules/sb_mining_terminal.dds` and `gfx/interface/icons/modules/spaceport_module_solar_panels.dds` as defined in `interface/icons.gfx`.

## References in 0.0.2

In addition to the references below, `star` selects the system's primary star and `solar_system` returns to its system. The `is_scope_type = planet` test checks the expected scope type. All systems and stars remain unchanged.

## References in 0.0.1

- The [event](archive/0.0.11/mod/events/rbg_ssm_4k_ref.txt) uses `country_event`, `custom_gui` and `custom_gui_option`. The [window](archive/0.0.11/mod/interface/rbg_ssm_4k_ref.gui) uses native controls from `interface/diplomacy_event_view.gui` and `effectButtonType`.
- The [scripts](archive/0.0.11/mod/common/scripted_effects/rbg_ssm_4k_ref.txt) use `every_system`, `save_global_event_target_as`, `exists`, `is_same_value`, `clear_global_event_target` and `log`. Two existing systems provide distinct references. Their properties stay unchanged.
- [Localization](archive/0.0.11/mod/common/scripted_loc/rbg_ssm_4k_ref.txt) uses `defined_text` and native keys `sm_shipyard`, `sm_anchorage`, `STARBASE_MODULES`, `BLANK_STRING` and `CLOSE`.
- The [icons](archive/0.0.11/mod/interface/rbg_ssm_4k_ref.gfx) reference `gfx/interface/icons/modules/sb_shipyard.dds` and `gfx/interface/icons/modules/sb_anchorage.dds`. The textures stay in the game directory.
