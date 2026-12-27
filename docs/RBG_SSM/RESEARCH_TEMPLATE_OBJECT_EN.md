# RBG_SSM — the template as a buildable object

## Contents

- [Conclusion](#conclusion)
- [What the game saves](#what-the-game-saves)
- [Comparing queue objects](#comparing-queue-objects)
- [A building in the starbase menu](#a-building-in-the-starbase-menu)
- [A named design](#a-named-design)
- [Other ways to store names](#other-ways-to-store-names)
- [Orders after purchase](#orders-after-purchase)
- [First test](#first-test)

[Русский](RESEARCH_TEMPLATE_OBJECT_RU.md) · [Purchase menu](TZ_EN.md#3-creating-an-order-and-listing-the-template-in-the-purchase-menu) · [Template storage](TZ_EN.md#7-template-storage-and-management)

Research for Stellaris 4.6.2 (9281) and RBG_SSM 0.0.2. All proposals below are open for discussion. Code and specifications are unchanged. The game was not run.

## Conclusion

Under the revised criteria the [defense platform design](#a-named-design) is the lead candidate. The priorities are a design name, one paid order in the native queue and a completion effect that delivers the loadout at the correct base. Scripts will handle visibility separately. Queue entry and cancellation hooks and independence from capacity are outside the selection criteria. The buildings menu alternative is retained below.

For purchases in the buildings menu, I suggest linking each of the ten editor slots to a predefined building type. For example, saving “Northern Frontier” as 01 gives the owner access to the order `rbg_ssm_template_01`. Another empire can have a completely different template under the same number. The owner and number identify the contents and name. Renaming preserves this link.

For **native name entry**, a defense platform design looks more promising. It has a name of its own and the queue references it. This route involves the ship designer, the defenses menu and a potential dependency on platform capacity. Combining native renaming with a listing in the buildings menu remains unproven.

## What the game saves

Read `gamestate` in `GAME.sav` dated 2210.04.07. For each entry, its `queue` matched the referenced base's `build_queue` in `starbase_mgr.starbases`. All 1,067 entries of the three types matched. This is a snapshot of one campaign, including other empires' orders.

| Queued object | Count | Fields inside the object |
|---|---:|---|
| `buildable_starbase_module` | 472 | Only `starbase_module`, `slot`, `starbase` in every case |
| `buildable_starbase_building` | 74 | Only `starbase_building`, `slot`, `starbase` in every case |
| `buildable_defense_platform` | 521 | `starbase` and `ship_design_implementation` containing `design`, `upgrade`, `growth_stage` |

Across 546 module and building orders at 10 bases, the outer entry records payer, progress, required progress and resources. There is no individual name or copy of a loadout in the order. Installed components are stored as slot index → type pairs in `modules` and `buildings`. The save includes index 0. Game scripts at `events/astral_planes_events.txt:2716–2736` use positions 1 and 2. Verify the mapping in the UI.

All 521 defense orders at 6 bases reference 13 distinct `ship_design` entries with their own names in `name.key` and `literal=yes`. These include 12 designs of type `military_station_small` and one `ion_cannon`. Four bases have both equipment and defense orders in the same queue. Different selection menus can feed the same queue.

## Comparing queue objects

The additional check covered 13 saves from one 4.6.2 campaign between 2200.01.01 and 2210.04.07. In each snapshot, the `queue` field of each entry in `construction.item_mgr` identified its queue type in `construction.queue_mgr.queues`. For type `starbase`, the base's `build_queue` and station identifier were also checked against the queue and its location. Counts represent appearances across snapshots. One unfinished order may appear in several snapshots.

| Order type in the `starbase` queue | Appearances | Visibility and result | Implication for SSM |
|---|---:|---|---|
| `buildable_starbase_building` | 326 | `potential`, `possible`, `on_finished` | First candidate. There is an example of name substitution. Requires a building slot. |
| `buildable_starbase_module` | 1,536 | The same three blocks | Source example of delivering a set of components. Requires a module slot. Changing the section may rebuild the station design. |
| `buildable_defense_platform` | 2,020 | `potential_construction`, `possible_construction` on the hull type, `on_ship_built` on the completed ship | Individual design name. Independent visibility of ten designs sharing a hull type needs proof. |
| `buildable_starbase_upgrade` | 33 | `next_level` determines the next tier | Changes the base level, which SSM excludes. |
| `buildable_defense_platform_upgrade` | 868 | The order identifies `ship`, `ship_design` and `starbase` | Requires an existing platform and changes its design. |

In these snapshots normal shipyard orders use the `ships` queue. Arkships also have a separate `combined` queue. No armies or planetary orders were found in the `starbase` queue. Types in `common/starbase_types` describe station specializations. The sample contains no independent order to change specialization.

**Show checkbox.** Store the setting separately for each number on the owner. For a building or module, check the saved record and its checkbox in `potential`. Check applicability in `possible`, including both rows of slots. Clearing the checkbox should hide the entry for new purchases and leave paid orders in the queue. Test clearing it for an active and a waiting order, advance a game day, then save and reload. The impact of any engine recheck of `potential` is unknown.

**Game references.** The `storm_attraction_computer` definition in `common/starbase_buildings/00_starbase_buildings.txt:2685–2747` has visibility, purchase and surcharge conditions and calls an effect on completion. The `shipyard` definition in `common/starbase_modules/00_starbase_modules.txt:10–66` has a separate `abort_construction_trigger`. For `ion_cannon` in `common/ship_sizes/00_starbases.txt:1041–1092`, separate visibility and construction conditions apply to the entire hull type. All six vanilla definitions with `construction_type = starbase_defenses` use `takes_name_from_ship_design = yes`, but only `military_station_small` and `ion_cannon` explicitly allow editing in the designer.

**Slot and economy.** The file `common/starbase_modules/00_arkship_spinal_modules.txt` demonstrates `fits_on_slots`. Allowing a module in a named slot does not by itself prevent other modules from using it. The [ESS slot list](../../RBG_ESS/mod/common/inline_scripts/rbg_ess/rbg_ess_slot_keys.txt) uses numeric keys. Reserving a dedicated slot would require testing all supported levels. The vanilla building surcharge demonstrates conditional pricing. Arbitrary costs and durations for an order containing 100 entries remain unproven. In `common/starbase_modules/00_example.txt:207–212`, duration is an integer with separate module and building modifiers.

## A building in the starbase menu

The 4.6.2 script documentation lists no independent starbase module or building scope for `set_name` or `set_variable`. The effects `set_starbase_module`, `set_starbase_building` and their `remove_*` counterparts operate on the starbase using type identifiers. No way to register a new type during a campaign was found. See `logs/script_documentation/effects.log:486–488, 546–549, 1929–1943` and `scopes.log` in the Stellaris profile.

- **Availability.** Proposed `potential` conditions include a normal player-owned starbase and a saved record for this number. Use `possible` to check prerequisites and capacity in both rows before payment. Hide unused editor slots. Saving remains independent of capacity.
- **Name.** In `common/starbase_buildings/00_starbase_buildings.txt:3084–3088`, `ideology_beacon` explicitly sets `name = "sm_ideology_beacon_built"`. In `localisation/english/forceofwill_l_english.yml:4078–4079` the default key is constant and the second contains `[owner.Ideology.GetName]`. This demonstrates substitution in a name. Which key and scope are available before purchase and in the queue remains to be tested.
- **Tooltip.** The same building file uses `custom_tooltip_with_modifiers` for `immigration_bureau` at line 3060. In `common/scripted_loc/16_scripted_loc_forceofwill.txt:574–592` the calculation uses `root` for the owner and `from.solar_system` for the base's system. [Developer diary 441](https://store.steampowered.com/news/app/281990/view/687522870377578810) describes passing the base as `from` for tooltips. Showing a name only in a tooltip would fall short of the purchase row requirement.
- **Contents.** [Editor records](../../RBG_SSM/mod/common/scripted_effects/rbg_ssm_records.txt) already use separate numbers `s1`…`s10`. The [current character display](../../RBG_SSM/mod/common/scripted_loc/rbg_ssm_editor.txt) reads the `rbg_ssm_d_*` draft. Each purchase row must read its own saved record even if the editor is displaying another number.
- **Completion.** See `on_finished` in the building file at line 1189 and in `common/starbase_modules/00_starbase_modules.txt:56`. Test when the temporary building appears and whether it can be removed selectively to free the slot for the result. The base keeps its level. Each component type fills its own row in template order.

[Starbase Templates](https://steamcommunity.com/sharedfiles/filedetails/?id=3659270298) 0.1 for v4.3.0 uses a module. The first variant in `3659270298/common/starbase_modules/starbase_templates_shipyard.txt:2–53` specifies 2,050 alloys and 3,660 days. Completion upgrades the base and fills its slots. SSM can investigate single-order delivery. Pricing and timing based on the player's loadout and modifiers remain open. [Auto Construction Collection](https://steamcommunity.com/sharedfiles/filedetails/?id=3827225380) 3.4.7 demonstrates flag-based selection and direct installation in `common/scripted_loc/ac_panel_scripted_loc.txt` and `common/inline_scripts/zds_parts/module_apply.txt`. This example does not test a paid order with a custom name.

**Limitation.** Ordering via a building needs an accessible slot in that row even for a modules-only template. A module shifts the issue to the other row. On a full base, verify when the existing component disappears and what cancellation restores before considering replacement safe.

## A named design

The [platform design review](RESEARCH_PLATFORM_DESIGN_EN.md) covers granting a design, changing IDs across saves, reading names before construction and calculating required progress. Two hulls are proposed for the next test. The building test below remains an alternative.

**SSM proposal.** Separate the order design from its delivered equipment. On completion, filter `on_ship_built` to SSM order platforms only. Resolve the record by owner and number, locate the base, invoke the shared effect once, then remove only the temporary instance. The effect directly installs modules and buildings and creates the platforms specified in the template. There is no second queue or additional payment. Exclude order designs from template contents to prevent recursion.

**Link to the base.** In `GAME.sav` dated 2210.04.07, the `fleet` field of all 2,669 ships of type `military_station_small` and 228 of type `ion_cannon` matched the fleet of a station at one of 31 bases. The links to the fleet, design and base are documented in `scopes.log:58–64, 266–268`. Verify that this link is accessible at the instant of completion. In `common/scripted_effects/00_scripted_effects.txt:9069–9100`, `spawn_free_defense_platform` creates a ship using `fleet` and `create_ship`. It picks a model at random. SSM needs to pass the precise template design to `create_ship`.

**Number and name.** In addition to the design flag discussed below, consider testing a distinct hull type for each number. Then `is_ship_size` identifies the number independently of the text of the name. Two numbers suffice for the initial test. Check whether each design can be renamed without creating a duplicate, how renaming affects a queued order and whether the editor can access the name before construction. Ten hull types could clutter the designer list. The choice is still open.

**Price and duration.** The proposal is to sum vanilla resource costs and days with agreed adjustments for campaign rules. Then apply the selected modifiers once to the whole order. In `common/component_templates/00_utilities_aux_grand_archive.txt:12–23`, the price of the `GRAVITY_SNARE_STANDARD` component includes the multiplier `value:num_gravity_snare_upgrade_unlocked`. The calculation in `common/script_values/05_script_values_grand_archive.txt:28` checks technologies through `from`. Test whether a required SSM design component can read owner variables and whether its price updates when the template changes.

The file `modifiers.log` lists `shipsize_military_station_small_build_speed_mult` and `shipsize_rbg_ess_hull_citadel_build_speed_mult`. This supports testing separate build speeds per hull type. Build speed differs from base duration. Passing an arbitrary number of days to `base_buildtime` remains unproven. Check the impact of `shipclass_military_station_build_speed_mult` and the `starbase_defenses_build_cost_mult` cost modifier from the `ships` category at `common/economic_categories/00_common_categories.txt:223–235`. Compare two orders of different durations before and after one known discount and one speed bonus. The player's regular platforms should keep their own parameters.

In `common/ship_sizes/00_ship_sizes.txt:1539–1594`, `military_station_small` has `is_designable = yes`, `takes_name_from_ship_design = yes` and `construction_type = starbase_defenses`. The `rename_box` field is at `interface/ship_designer.gui:374`. A dedicated SSM platform type could be tested without touching the player's actual defense designs.

1. Mark the design with the template number. The vanilla example at `common/specialist_subject_perks/00_specialist_subject_perks.txt:218–233` creates a design from a predefined entry, assigns a flag via `set_design_flag`, adds it to its owner and later locates it by flag. Name-based matching breaks on rename.
2. Test whether the player can rename the added design in the designer and whether saving, copying and automatic upgrades preserve the flag. In `common/on_actions/00_on_actions.txt:2680–2687` the documented scope of `on_ship_designed` is the owner. There is no documented direct reference there to the just-edited design. In `effects.log`, `design` is absent from the scopes of `set_name` and `set_variable`. Displaying the name in the SSM editor before construction requires separate proof. In `localizations.log:115–132`, `GetDesignName` is documented for a ship.
3. On completion, test the links from the built platform to the design and the base. Vanilla `on_ship_built` invokes `defense_platform_policy.1` in `events/defense_platform_policy_events.txt`. In `scopes.log:62–64, 266–268` a ship can access `design` and `starbase`. Verify that only an SSM order matches, the owner retains the ordered list of up to 100 entries and no extra platform remains after processing.
4. Separately test availability at full defense capacity, impact on price and time, cancellation and repeat purchases. Even if successful, selection would be on the defenses tab. Whether this fits the starbase workflow needs a separate decision.

## Other ways to store names

- Ships and fleets support `set_name` and variables. [War Titles](https://steamcommunity.com/sharedfiles/filedetails/?id=3826704254) takes a name from a dedicated fleet with a corvette. [Subject Rename](https://steamcommunity.com/sharedfiles/filedetails/?id=3826250136) reads the name of an empire or planet. See [source locations](TZ_EN.md#naming-and-renaming). Losing a dedicated ship or fleet could lose the name. The construction test needs neither object.
- The `starbase_rename_button` in `interface/starbase_view.gui:143` belongs to the selected base. The fleet manager has a `rename_button` in `interface/fleet_manager_view.gui:157` and the save contains `fleet_template` entries. No separate script-accessible `fleet_template` scope was found in the reference. These buttons do not establish that the rename window can be opened for an arbitrary SSM template.

## Orders after purchase

**Queue handling update.** The file `common/starbase_modules/00_example.txt:315–339` documents effects on the module itself in starbase scope. These are separate from colony events. The inspected vanilla and installed mod definitions for starbase modules and buildings include actual examples of `on_finished`. For `on_queued`, `on_unqueued` and `on_aborted` the reference provides documentation without examples on a base. The file's first line extends only some parameters to buildings. Test each type separately.

First log the invocation order on purchase, manual cancellation, automatic abort and completion. If `on_queued` fires when an item joins the tail of the queue, the base could save a copy of the loadout by template number. During the test exclude a second order of that number at the same base to avoid overwriting the first copy. Two bases should process the same number independently. Avoid clearing data on every queue removal until the order of `on_unqueued` and `on_finished` is known. If the copy survives saving and reloading reliably, reconsider the need for an empire-wide editing lock.

Overwriting record 01 after payment could produce a different loadout if `on_finished` simply reads 01. For the first test, I suggest blocking overwrites, deletion and reuse of the number while any base of the owner has such an order. Other numbers remain available. This is a test proposal. Release behavior is undecided.

In `triggers.log:2016–2036`, `count_starbase_buildings` and `count_starbase_modules` support country and starbase scopes, a type filter and `include_being_constructed = yes`. They also include installed objects. Compare the results with `is_starbase_building_building` and `is_starbase_building_module` on the base. Test the active order and a waiting one. The hooks `on_building_queued` and `on_building_unqueued` in `common/on_actions/00_on_actions.txt:3071–3083` are documented for a colony. A reliable point for taking a copy of a starbase order remains unknown.

After transfer of ownership, the order must never use the new empire's record with the same number. The existence of `paying_country` in the save does not establish script access to the payer. Test occupation, ownership transfer and cancellation with refunds before release.

## First test

Proposed for a copy of a campaign after approval. Use two building types and two records with different names. Keep the base level, actual defense designs and input method unchanged.

1. Save 01 “Северный рубеж 7” and 02 “Deneb 02”. Leave a third name in the draft. Verify that another base lists only the two saved records.
2. Mark the ordinary key and the key from `name` with different prefixes. For each entry compare its name in the list, tooltip, queue and finished slot. In `interface/starbase_view.gui:1275, 1486` the list and queue have distinct elements. A number alone or the draft name fails the purchase row test.
3. Rename 01 before purchase, close the window, save and reload. Verify the new name of 01 and unchanged 02. Then order 01 at two bases with one instance waiting behind another order. Check that the number stays locked after one cancellation and unlocks after the second order finishes.
4. To test the result, remove only the temporary building and verify the sequence “shipyard → anchorage → shipyard” and the separate building slot. Verify no double charge or level change. Repeat with the last free slot, a full row and a reload during construction.

A successful first test would establish that the saved name can be displayed and the number linked to the order. Native free-text input and calculation of the actual price and duration require separate tests.
