# RBG_SSM — a defense platform design as an order

## Contents

- [Findings](#findings)
- [Hull and design delivery](#hull-and-design-delivery)
- [Link to the template](#link-to-the-template)
- [Name before construction](#name-before-construction)
  - [Design renaming in the engine](#design-renaming-in-the-engine)
  - [Input in the SSM editor](#input-in-the-ssm-editor)
  - [Name in the list and queue](#name-in-the-list-and-queue)
  - [How to test dynamic localization](#how-to-test-dynamic-localization)
- [Order completion](#order-completion)
  - [Completion notification](#completion-notification)
  - [Slot addressing](#slot-addressing)
  - [Finding the first free slot](#finding-the-first-free-slot)
- [Cost and duration](#cost-and-duration)
  - [Calculating additions from the save](#calculating-additions-from-the-save)
  - [Passing the calculation to the queue](#passing-the-calculation-to-the-queue)
  - [Two orders in version 0.0.12](#two-orders-in-version-0012)
- [Testing the hypotheses in game](#testing-the-hypotheses-in-game)

[Русский](RESEARCH_PLATFORM_DESIGN_RU.md) · [Object comparison](RESEARCH_TEMPLATE_OBJECT_EN.md#comparing-queue-objects)

Stellaris 4.6.2 (9281) research for the [4K 0.0.2 specification](TZ_PLATFORM_DESIGN_EN.md). The review covered game files, script documentation, installed mods and saves. The player tested both service design grants in 4K 0.0.3. In 0.0.8 and 0.0.9 the player confirmed both designs appeared in the defense menu.

## Findings

At Deneb in 4K 0.0.9, the purchase list shows “Шаблон 01” and “Шаблон 02”. The SSM record holds the loadout. The owner and hull type link the design to the record. [Analysis of renaming](#design-renaming-in-the-engine) showed that the standard button and design grant handlers cannot transfer a custom name from the editor to the design. The queue label and order completion still need an in-game test.

The proposed first test uses two hull types, one per number. The player pays for a single order. On completion the effect delivers the saved loadout directly to the selected base. Queue entry and cancellation handlers, the visibility checkbox and capacity do not determine the choice of object. Delivery of actual platforms can be tested separately from the first module and building check.

## Hull and design delivery

A useful reference for the temporary hull is the ion cannon with one section. Both the cannon and the standard platform have `is_designable = yes`, `takes_name_from_ship_design = yes`, `class = shipclass_military_station` and `construction_type = starbase_defenses`. Compare `common/ship_sizes/00_starbases.txt:1041–1097` and `common/ship_sizes/00_ship_sizes.txt:1539–1594`. In `common/section_templates/starbase.txt:495–517`, the ion cannon section is tied to a specific hull and has a price of its own. For SSM, test a single dedicated valid section using game graphics without extra costs or combat gear.

| Stage | Evidence | Check |
|---|---|---|
| Define a starting design | `common/global_ship_designs/000_documentation.txt:5–39` and `crisis_ship_designs.txt:326` in the same directory | Match the section and required components to the hull. The fields `custom_design` and `auto_gen_design` are documented as internal. |
| Grant a design | `common/crisis_levels/00_crisis_levels.txt:936–940` uses `create_ship_design` and `add_ship_design = last_created_design` | Does the player receive exactly one fixed design accessible through Defenses? |
| Mark the design | `common/specialist_subject_perks/00_specialist_subject_perks.txt:218–233` uses `set_design_flag` before granting it | The example uses the `constructor` hull with `is_designable = no`. Linking the template to the hull can be tested without the flag. |

Test initial auto-generation and explicit scripted delivery separately. Enabling both could give the player an extra design. A single hull type permits multiple designs, so the hull number alone cannot ensure uniqueness.

**Limits of vanilla examples.** In `common/ship_sizes/28_infernals_ships.txt:283–314`, `starfire_cannon` combines `is_designable = no` and `construction_type = starbase_defenses`. However, a planetary decision in `common/decisions/14_infernal_decisions.txt:172–218` spawns an instance via `create_ship`. The name `NAME_Starfire_Cannon` in `infernals_l_english.yml:111–113` references a constant key. This route does not verify a design purchase on the Defenses tab.

A closer grant example is the non-editable `gravity_snare` from `common/ship_sizes/26_grand_archive.txt`. Event `grand_archive.105` calls `create_auto_updated_design_from_global_design` in `common/scripted_effects/grand_archive_effects.txt:9–17`. It grants a preset with automatic upgrades to the empire. SSM requires fixed equipment with automatic upgrades disabled.

## Link to the template

**Defense list filter in Stellaris 4.6.2, 2026-12-26.** In the new `TEST.sav` after the 0.0.7 test, the player controls country 0 of type `default`. Its collection contains 81 designs. Design 16784163 (01) has `graphical_culture="humanoid_01"`, while 16784165 (02) has no culture. Both carry `is_special_buildable=yes`.

Static analysis of `stellaris.exe` (SHA-256 `051E30FD356609CE7AB3C9EC51D0A6A3227B46613C8E1664C0DBC4AD170F598A`) traced the branch for owned designs. These RVAs refer to this build.

| RVA | Check |
|---|---|
| `0x16BFF20` → `0x16C12C0` | Iterate through the collection and check the hull's `is_listed` flag, enabled by default |
| `0xF3C220` → `0xF3BB20` → `0xF3BAA0` | With `uses_special_buildables` disabled, a special design is excluded. A regular design passes this check even with `is_designable = no` |
| `0xE4AB50` | For regular designs, country checks precede `construction_type` and `potential_construction`. The Defenses tab uses `starbase_defenses` |

In `common/country_types/00_country_types.txt`, `default` inherits the disabled value of `uses_special_buildables`. No override of this country type was found among the 25 enabled mods. Both 0.0.7 designs therefore fail before the construction location check. With `available_to_everyone = yes`, the regular design branch skips the graphical culture check. The [0.0.8 test](TZ_PLATFORM_DESIGN_EN.md#designs-for-a-regular-empire-008) removes only the special design flag.

**Confirmed at Deneb in 0.0.8.** At 03:18:02, `logs/game.log` recorded creation and linking of both designs. The player's screenshot dated 2210.04.07 shows H01 and H02 as group headers in Defense Designs, with the rows “Класс «D01»” and “Класс «D02 GetDate event_target:rb…»”. The game used the hull localization for each header and the design localization for each row. Preset 02 appeared without specifying a culture in the definition. The row shows literal `GetDate` instead of a date and the start of the `event_target` expression. This observation applies to the list. The queue is empty and the open tooltip belongs to the “Николай Басов” class. Purchase and completion remain untested.

**Deneb test with 0.0.6 on 2026-12-26.** At 02:48:22, `logs/game.log` confirmed both links. Design 01 used `01 control, no SSM construction checks`. At 02:48:24, 02 reported `visibility passed` at Deneb. The player reported that neither line appeared. Removing the two SSM conditions from 01 was insufficient. The editor button produced the 02 message when checking the selected base. It does not establish that the menu itself called the condition.

Two snapshots dated 2210.04.07 were compared. Counting IDs from `country.ship_design_collection.ship_design` excludes global presets. In `GAME.sav`, 141 collections contained 5,632 distinct designs. In `TEST.sav`, all retained their hull type and graphical culture. Only 16784163 and 16784165 were added. The `graphical_culture` field was absent only from these two SSM designs. All 79 other player designs used `humanoid_01`. This snapshot predates the 0.0.6 test.

The field is documented in `common/global_ship_designs/000_documentation.txt:17`, and the culture is defined in `common/graphical_culture/00_graphical_culture.txt:6`. In `logs/script_documentation/effects.log:1248–1250`, `set_graphical_culture` lacks the `design` scope. All four country-owned `NAME_GravitySnare` designs carry a culture despite its absence from the global preset. How and when the engine populates the field remains unknown. Its relevance to list visibility is a hypothesis.

**Confirmed in game on 2026-12-26.** In 0.0.3, the player saw the linked status after pressing Check designs. At 02:14:28, `logs/game.log` recorded creation, assignment to the owner and exactly one matching design per hull. The actual log labels are `1$ linked` and `2$ linked`. The earlier `create_ship_design` failure did not recur in `logs/error.log`. The game accepted both keys with the `rbg_ssm_4k_` prefix. A single run cannot isolate which change in this build was essential.

In `gamestate`, entries in `country[0].ship_design_collection.ship_design` were matched to `ship_design` records by ID. Hull type and literal design name were used to compare two snapshots. All 12 type and name pairs from the named defense designs on 2206.10.02 appear among the 13 designs on 2209.12.01. The internal ID differs in all 12 cases. The snapshots do not reveal why the IDs changed.

- Test owner and template number as the persistent link. Hull types `rbg_ssm_template_01` and `rbg_ssm_template_02` identify the number through `is_ship_size`. The link does not depend on the name.
- Before displaying a name or granting a design, find the owner's current designs of that type. See `logs/script_documentation/triggers.log:1143–1145, 4336–4344` for `is_ship_size` and `count_owned_design`. To retrieve the design, see `every_owned_design` at `effects.log:4941`.
- If the design is absent, test granting it. For two or more matches, record the count, prevent purchase and keep all designs intact.
- Real defense platforms have multiple designs per type. Selecting one precisely from the template contents will need a separate link. In `GAME.sav` the player has 12 designs for the same `military_station_small` hull.

## Name before construction

The intended name flow runs from the editor record to the displayed order. The `rename_box` field in `interface/ship_designer.gui` belongs to the designer. The player should have no reason to open the designer or change the service platform components.

In `effects.log:486–488`, `set_name` lacks the `design` scope. In `localizations.log:115–132`, `GetDesignName` and `GetDesignNamePersistent` belong to the ship. No native way to write arbitrary names to a granted design was found. Testing a dynamic display label requires no changes to the design itself.

### Design renaming in the engine

**Stellaris 4.6.2 (9281), 26 December 2026.** The handlers examined offer no way to pass a custom name from an SSM field to a design. This would require two operations. The button must receive the text and the script must write it to the design. Each operation has a separate limitation.

The static analysis covers [the same game build](#link-to-the-template). Addresses are RVAs. We compared game layouts, registered handlers, script documentation and player screenshots.

| Path | Engine behavior |
|---|---|
| Ship designer | The `rename_box` field is in `interface/ship_designer.gui:371–374`. Handler `0x11DA670` reads its text and calls `0x11D9510`. The write to the working design's name at offset `+0x38` is visible at `0x11D9681`. The same field corresponds to the `name` key when reading a design at `0xF38D15`. |
| Saving a design | Function `0x11DA8E0` calls `0x1ECF0A0`. The `create_or_update_ship_design` command receives a complete copy of the design. This is an internal designer command. No equivalent script effect was found. |
| The `rename_autogen` window | Another input field appears in `interface/ship_designer.gui:1675–1746`. When the window opens, `0x15B8AF0` stores a reference to the designer. On `save_and_close`, handlers `0x15B9740` and `0x15B9550` return the text to the designer and invoke its save operation. Reusing just the layout in SSM cannot establish this connection. |
| SSM button | At `0x102AFD0`, an `effectButtonType` button creates an `execute_button_effect` command. It passes the scopes and a reference to the effect. At `0xB968F0` the effect runs with that context. This path does not read text from an adjacent `editBoxType`. |
| Granting a design | The [grant script](../../RBG_SSM_4K/mod/common/scripted_effects/rbg_ssm_4k_orders.txt) calls `create_ship_design`. The reader at `0x18ABBF0` has specific branches for `design` and `random_existing_design`. There is no `name` parameter here. For the specified preset, handler `0x18ABD20` calls `0xF39DD0`, which copies the name field at offset `+0x38`. |
| Updating an existing design | The `set_name` mask at `0x1887FE0` is `0x1000091C3CF`. For `set_design_flag` and `set_auto_upgrade_components`, function `0x1872B40` returns `0x2000` for `design`. The masks have no bits in common. In the handler itself at `0x18866D0`, the branch at `0x18872C8` exits without writing a name for this value. |

Even a predefined string cannot be assigned to a design through `last_created_design` or `every_owned_design` using `set_name`. The `set_ship_design` effect changes the design used by a ship or fleet (`effects.log:2656`).

**Purchase row.** Function `0x174D300` creates a defense order object with method table `0x2599030`. At `0x174AC10` the row calls method `0xC18540` for the label. It reads the design name at offset `+0x38` and passes it as `TYPE` to `BUILDABLE_SHIP_NAME`. The result goes into the `type` text field (`interface/starbase_view.gui:1358`, Proper 4K at `3846408463/interface/starbase_view.gui:1403`). The `ship_type` field holds the icon.

In the [0.0.9 localization](../../RBG_SSM_4K/mod/localisation/russian/rbg_ssm_l_russian.yml), the key `rbg_ssm_4k_design_01` references `$rbg_ssm_template_01$`. Slot 02 follows the same pattern. This explains the matching group header and class name. They can use different fixed labels. Changing the file affects all campaigns using that localization. In the 0.0.8 screenshot, `[GetDate]` in the design name did not evaluate. These screenshots provide no evidence about how the queue displays an SSM order.

### Input in the SSM editor

**Input is unavailable in 4K 0.0.9.** The `rbg_ssm_4k_identity` label in the [editor window](../../RBG_SSM_4K/mod/interface/zz_rbg_ssm_4k_starbase_view.gui) displays text. Its effect in the [button handlers](../../RBG_SSM_4K/mod/common/button_effects/rbg_ssm_editor.txt) is empty. The link status reports the design count. The native `starbase_rename_button` renames the starbase itself. The player confirmed that the editor offers no rename action. Granting a design and testing its name in the construction menu are separate steps.

The 4K 0.0.1 screenshot shows the word “тест”. The `rbg_ssm_name` button displays `rbg_ssm_name_value`, which [localization](../../RBG_SSM_4K/mod/localisation/russian/rbg_ssm_values_l_russian.yml) assembles through `This.Owner` substitutions. This confirms display of country data in the SSM panel. That build handles input through custom buttons.

The file `interface/rename_dialog.gui:43–86` contains an `editBoxType` and the native `AgreeButton`. The field declares no parameter to send the entered string to a script. The shared parser checked 88 game fields and 174 fields across installed mods (66 in UI Overhaul Dynamic, 90 in Proper 4K, 18 in Russian Localization Fix RE). In two `customize_species_editors.gui` files the fields were parsed separately due to a parsing error elsewhere in the window. None of the 262 definitions exposed a handler to pass the value. In `effects.log:546–549`, `set_variable` has a numeric interface. A supported path from the field text to a saved SSM record remains unidentified.

[Dynamic Mod Menu](https://steamcommunity.com/sharedfiles/filedetails/?id=2458024521) and [Crazy Renamer](https://steamcommunity.com/sharedfiles/filedetails/?id=2519537561) use a custom keyboard. [Two previously studied renaming mods](TZ_EN.md#naming-and-renaming) read an existing name from another object. Both approaches are excluded from this test. Testing arbitrary input requires a string invented by the player after launch, reopening the editor, reloading the save and matching the text exactly.

### Name in the list and queue

The scan covered 436 names across 39 vanilla files in `common/global_ship_designs/`. English strings were found for 429 names. Of these, 64 contain `$KEY$` references. After resolving the references, none of the 429 strings contained bracket substitutions. Another 6 designs across two installed mods yielded no such example. At Deneb in 0.0.8, the class label did not evaluate the substitutions.

In `GAME.sav` on 2210.04.07, all 521 `buildable_defense_platform` orders refer to 13 player designs through `ship_design_implementation.design`. All 13 names have `literal=yes`, and the orders have no separate name field. The player's collection also contains a preset with the `NAME_GravitySnare` key. Among 6,750 design records throughout the save, 881 names include a `variables` block. All 881 use `SUFFIX_NAME_FORMAT` with existing name parts. This block alone does not establish access to country variables at render time.

Proper 4K uses different widgets. In `3846408463/interface/starbase_view.gui:1381–1456` the purchase entry has `type` and `auto_gen`, while the queue entry on lines 1533–1630 has `title` and `name`. The layout does not declare which fields receive the design name. Compare each field and tooltip separately. The `owner` transition from `design` is absent in `scopes.log:86–88`. The expression from the SSM panel needs independent verification in a design name.

### How to test dynamic localization

1. Give hulls distinct markers H01 and H02 and design name keys D01 and D02. Compare SSM and Defenses before purchase. After purchase also compare both lines in the queue and the tooltip. Record the hull as the source wherever only its marker appears.
2. Keep 01 unchanged as a control. In a separate trial append `[GetDate]` to D02 following `infernals_crisis_l_english.yml:430`. Check after a day passes and after reopening. This distinguishes a raw key, a one-time substitution and recalculation on display.
3. Test access to player data independently. In a single-player save copy, store the player empire as a temporary global target `rbg_ssm_4k_player`. Check `[event_target:rbg_ssm_4k_player.rbg_ssm_s2_r1]` in SSM first, then in the name of 02. Similar number syntax appears in `infernals_crisis_l_english.yml:279`. The value comes from the [first saved entry of 02](../../RBG_SSM_4K/mod/common/scripted_effects/rbg_ssm_records.txt). Only when an entry exists, compare 1 for a shipyard and 5 for crew quarters. Change loadouts between orders without recreating the design. Clear only the temporary target created for this test afterward.
4. If the number changes, test two different localized strings through `defined_text` under the same condition. This tests text updates driven by template data. Arbitrary name input still requires a separate editor test. The markers, date and number are for diagnostics only.

## Order completion

In `common/on_actions/00_on_actions.txt:2639–2644`, `on_ship_built` receives a ship. The vanilla event `defense_platform_policy.1` checks its fleet. In `common/scripted_triggers/07_scripted_triggers_ships.txt:1238–1251`, `is_defense_platform_ship` lists only `military_station_small` and `ion_cannon`. It excludes the temporary hull. Check the SSM types directly.

1. Determine the number from the constructed ship. Check ownership and access to the base via `fleet.starbase`. In the [inspected save](RESEARCH_TEMPLATE_OBJECT_EN.md#a-named-design), all 2,897 standard platforms and cannons belong to starbase fleets. Verify the link at event time.
2. Call one shared effect at the matching base. Use `set_starbase_module` and `set_starbase_building` in saved order without a level change or another purchase.
3. For platform delivery pass the exact design to `create_ship`. The vanilla effect at `common/scripted_effects/00_scripted_effects.txt:9069–9100` selects a model at random. Exclude order designs from the output.
4. After delivery, remove only the constructed temporary platform via `delete_ship`. Keep its design for repeat purchases. Verify one execution, the ordering of other events and absence of impact on regular platforms.

Before using this in a live campaign, decide which revision to deliver if the template changes during construction. In the first test keep contents fixed during fulfillment.

### Completion notification

In 0.0.11 the player reported no queue completion notification after building a template. The [SSM handler](../../RBG_SSM_4K/mod/common/scripted_effects/rbg_ssm_4k_orders.txt) uses `create_message` only for rejection and shortfall reports. Successful [installation](../../RBG_SSM_4K/mod/common/scripted_effects/rbg_ssm_4k_plan.txt) ends with variable cleanup. The inspected logs showed no SSM errors.

In the same build of `stellaris.exe`, the function at RVA `0x9D8D50` selects `STARBASE_CONSTRUCTION_MESSAGE_TYPE` and `MESSAGE_CONSTRUCTION_FINISH_STARBASE` for regular starbases. Four direct calls originate from the handlers for `buildable_starbase_building`, `buildable_starbase_module`, `buildable_starbase_upgrade` and `buildable_starbase_upgrade_design`. The type methods are at table offset `0x80` and completion handlers at offset `0x20`.

The `buildable_defense_platform` table at `0x2599030` points to the handler at `0xC18AF0`, which fires `on_ship_built` without calling that notification function. The argument validation at `0x1BF9A00` limits `starbase_buildable_is_in_queue_before` to modules and buildings. No script test for an empty defense queue was found. A final loadout check can confirm application of a single template. Other orders may remain queued.

### Slot addressing

**Dismantling via the interface.** Static analysis of the same Stellaris 4.6.2 (9281) build. Addresses are relative to the image base. The `STARBASE_DISMANTLE_COMPONENT_DIALOG_DESC` dialog handlers prepare a command at `0x1748B70`. The command at `0x1ED3F60` carries the starbase ID, component kind and index. It passes the empty value and the original index to `0x8B78B0` for modules or `0x8B98F0` for buildings. The `remove_starbase_module` and `remove_starbase_building` effects follow the same paths via `0x18F1E4B` and `0x18F26BB`.

**Write operation.** Existing indices skip array growth. When an `on_destroyed` effect exists, the game temporarily clears the slot while running it. The shared routine at `0x8C9D40` calculates the address from the index and writes the new value there at `0x8C9F76`. No shift of adjacent entries was found during dismantling. A separate routine at `0x8C2F30` reconstructs modules from design sections depending on hull type. With `is_designable = no`, the branch at `0x8C1C20` selects `0x8C1CB0`, which reads modules to assemble the design. Regular starbases in `common/ship_sizes/00_starbases.txt` use `is_designable = no`.

**Persistence.** The writer at `0x8B16B0` skips empty entries and advances the original index on every iteration (`0x8B19B5` and `0x8B1F4F`). The reader at `0x8B27D0` extends the row with empty entries and writes at the saved index (`0x8B2DAB` and `0x8B2B7B`). The format can preserve keys 0 and 2 with key 1 missing. These correspond to script slots 1 and 3.

**Implications for SSM.** In `logs/script_documentation/effects.log:1929–1944` the `set_starbase_module` and `set_starbase_building` effects take a numeric slot. The module reader at `0x18F10D0` subtracts one from the script index. Execution at `0x18F1330` skips a negative result. Setting `slot = 0` does not search for a vacancy. The `count_starbase_modules` counter at `0x1BFC000` counts valid entries. With slots 1 and 3 occupied it returns 2, and writing to slot 3 can replace equipment. No documented trigger was found to inspect an arbitrary slot index.

**Before the controlled dismantling test.** The 26 files in the current profile and its backup included 2,423 nonempty module rows and 2,520 building rows, including repeated snapshots of the same stations. No internal gaps appeared in the saved indices. In `GAME.sav` dated 2210.04.07, the player owns 34 upgraded regular starbases. Acrux A (16777327) occupies slots 1–150 and 1–17, including 10 Shipyards and all three buildings in the editor. Its queue is empty and no regular Beastport is present. In 0.0.10 the empty-row check and the single-component limit explain the rejection. In Deneb, 10 regular Shipyards coexist with 10 orbital Beastports on the Avangard ring. The check in `common/starbase_modules/00_starbase_modules.txt` targets `beastport`. The ring uses a distinct `orbital_ring_beastport` in `common/starbase_modules/00_orbital_ring_modules.txt`.

### Finding the first free slot

**Player evidence.** After dismantling components the player wrote a fresh `TEST.sav`. Comparing it with `GAME.sav` on 2210.04.07 covered 311 station records. Only the two rows at Deneb (ID 0) changed. Starbase queue 2 contains no orders. The table uses one-based script indices.

**Use in early versions.** The [0.0.11 build](TZ_PLATFORM_DESIGN_EN.md#slot-selection) uses a simplified calculation with a replacement warning. The last column below gives the first index used by this rule. Gap detection and testing protection of occupied slots are deferred.

| Row | Before → after | Empty slots and their former contents | First write under the 0.0.11 rule |
|---|---|---|---|
| Modules | 150 → 147 | 2 — `shipyard`, 16 — `anchorage`, 34 — `trading_hub` | 148 — `starbase_archaeo_hangar_bay` |
| Buildings | 20 → 18 | 3 — `resource_silo`, 15 — `warp_fluctuator` | 19 — `command_center` |

**Comparison on the save data.** The other 165 components at Deneb retained their indices. Filling gaps with one missing module of each type in the order shown would restore slots 2, 16 and 34. The chosen count-based method leaves those slots vacant. For targets of 10/10/10 the model wrote to slots 148–150 and replaced three hangars. A target of 13 Shipyards with 9 installed requires four slots. The order is rejected at capacity 150 and uses slots 148–151 at capacity 151. The comparison used in-memory copies of the data. The saves were unchanged.

**Engine behavior.** In `0xCDD7C0`, after checking overall capacity, the loop at `0xCDD820–0xCDD84A` walks the module array from the beginning. The first invalid entry supplies the index. When all entries are valid it uses the length of the array as the index. Buildings have a matching loop at `0xCDD260–0xCDD28C`. This is candidate selection in one internal design selection path. When placing a regular order the game separately compares indices against queued construction at `0x9E07C8` and `0x9DF128`. Scripted installation bypasses this search.

**Script access.** In `logs/script_documentation/triggers.log:2016–2036` and `2629–2636`, equipment checks have no `slot` parameter. The routines at `0x1BFC000` and `0x1BFCA40` count valid entries, and `include_being_constructed` adds the number of queued orders. The check at `0x1B81080` tests for the presence of a module type in a row. No script call was found to obtain the first free index or read an individual slot. Two rows with identical equipment and different gaps yield the same counts. Indices from a save file can be used to check the results. SSM cannot read the file during gameplay.

**Hypothesis for a separate test.** In `common/starbase_modules/00_example.txt:74–77`, `replaceable` defines a removal condition. The parser for key `0x32A4` at `0x9C6FAC` associates it with a starbase-scope condition. Before replacement the routines at `0x8C7E60` and `0x8C81A0` read the **installed** component by index and check its condition via `0x9C4E80` when providing a failure reason. Temporarily blocking replacement on this starbase during the SSM effect could allow a traversal from the beginning of each row, holding the current template position until installation succeeds. After a successful step both the overall and the type-specific counts must increase by one. Checking counts after a write alone cannot protect existing equipment.

- On a separate copy of the new `TEST.sav`, protect the Shipyard and compare attempts to install an Anchorage in slots 1 and 2. Expect the Shipyard to remain in 1 and the Anchorage to occupy 2. Compare saves, normal dismantling after clearing protection and `error.log`. Test buildings separately. This test has not been implemented.
- A general solution would require protected definitions for every component that might be present. The files `00_starbase_modules.txt`, `01_starbase_weapon_modules.txt` and `00_starbase_buildings.txt` contain 9, 13 and 55 definitions respectively. They cover all types installed at the player’s upgraded regular starbases in the original save. Unknown types must be protected from replacement. Any overrides require separate agreement.
- Failed `set_starbase_module` and `set_starbase_building` calls report errors at `0x18F13F0` and `0x18F1770`. A traversal through slot 34 at Deneb would encounter 31 occupied slots. A failed attempt can have other causes besides occupancy. The protection and handling of failures need testing before this could ship.

## Cost and duration

**Price.** A required component priced from owner variables is worth testing. In `common/component_templates/00_utilities_aux_grand_archive.txt:12–23`, `GRAVITY_SNARE_STANDARD` has an additional cost using `mult = value:num_gravity_snare_upgrade_unlocked`. In `common/script_values/05_script_values_grand_archive.txt:28–46`, the calculation uses `from` to check technologies. This is an example of calculated cost. Check access to SSM variables in this context and refresh after a loadout change.

Compute each resource separately. Check inherent hull, section and required component costs. In `common/economic_categories/00_common_categories.txt:180–235, 499–510`, the `starbase_defenses_build` modifier checks station class, while `ship_military_station_small` checks a specific type. A separate SSM hull will fail the second check. Avoid applying an automatic discount again by hand. For the 13 designs across 521 orders at six bases in `GAME.sav`, there were 13 distinct sets of paid resources, one per design. This observation is specific to this snapshot.

**Duration.** The values in `common/scripted_variables/03_scripted_variables_ships.txt:63, 130` are 60 and 480 days. The inspected snapshot has the [TCTE policy option](../../TCTE/common/policies/tass_cheat_policy_02_06_military_construction.txt) at lines 152–160 with `shipclass_military_station_build_speed_mult = 3200`. The calculation was compared against `progress_needed` for every player defense order on 2210.04.07.

| Type | Orders | Base days / (1 + bonus) | Snapshot value |
|---|---:|---:|---:|
| `military_station_small` | 481 | 60 / 3201 ≈ 0.018744 | 0.01874 |
| `ion_cannon` | 40 | 480 / 3201 ≈ 0.149953 | 0.14995 |

The difference is below 0.00001. The comparison covers required progress. Elapsed game days were not measured. TCTE provides an observed example and is not required by SSM.

No direct use of a variable duration in `base_buildtime` was found in the inspected hulls. Adding time via `build_time` is described in `common/component_templates/000_documentation.txt:83`. No active vanilla component example was found. Test a fixed increment first, then a calculated one. The file `modifiers.log` lists hull-specific speed modifiers, including `shipsize_rbg_ess_hull_citadel_build_speed_mult`.

**Why the order of calculation matters.** If two speed bonuses add, simulating a base of 180 days by accelerating a 360-day hull by 100% gives the wrong result with another 100% bonus. The calculation yields 360 / 3 = 120 days instead of 180 / 2 = 90. This is a test case for modifier interactions. Additive behavior on SSM hulls is untested in game.

### Calculating additions from the save

Base values for [blocks 5 and 6](TZ_EN.md#5-base-cost-and-construction-time) were checked against `common/starbase_modules/00_starbase_modules.txt` and `common/starbase_buildings/00_starbase_buildings.txt`. All 72 orders for these six types were selected from queues at the player's 34 regular upgraded bases in `GAME.sav` dated 2210.04.07. Amounts come from `resources.alloys`. The field `progress_needed` records required progress. Elapsed days require a separate observation.

| Component | Orders | Base alloys per item | Saved alloys per item | Base days | Required progress |
|---|---:|---:|---:|---:|---:|
| Shipyard | 20 | 50 | 27.5 | 180 | 180 |
| Anchorage | 20 | 50 | 27.5 | 180 | 180 |
| Trade Hub | 20 | 50 | 27.5 | 180 | 180 |
| Fleet Academy | 4 | 100 | 75 | 360 | 360 |
| Crew Quarters | 4 | 50 | 37.5 | 180 | 180 |
| Hydroponics Bay | 4 | 50 | 37.5 | 180 | 180 |

Modular Engineering (`tech_modular_engineering`, −25% for both categories) and councilor Kirill Barkalov’s Home in the Sky (`trait_ruler_home_in_the_sky`, another −20% for modules) are active. Sources are `common/technology/00_eng_tech.txt` and `common/traits/00_scientist_traits.txt`. Adding the discounts reproduces all 72 prices for a total of 2,250 alloys against a base of 3,800. The Trade Hub category `sm_trading_hubs` inherits from `starbase_modules`.

For each component use `max(target - installed, 0)` from the [starbase calculation](../../RBG_SSM_4K/mod/common/script_values/rbg_ssm_4k_plan.txt). M is the number of missing modules. B counts missing buildings with double weight for the Academy only in cost and duration calculations. The Academy still uses one building slot and one template position.

- Base alloy cost equals `50 × M + 50 × B`. In this snapshot it becomes 27.5 × M + 37.5 × B after discounts. Preserve fractional amounts for each term.
- Sequential base duration equals `180 × M + 180 × B`. For positive rates before game rounding use `180 × M × (1 + Tm) / (1 + Sm) + 180 × B × (1 + Tb) / (1 + Sb)`. T changes duration and S changes speed. The pairs are `starbase_module_build_time_mult` and `starbase_module_build_speed_mult`, `starbase_building_build_time_mult` and `starbase_building_build_speed_mult`. Minimum duration and fractional days need in-game testing.
- At Acrux A, a target of 13 Shipyards and Crew Quarters with ten yards and the building already installed gives M = 3 and B = 0. That costs 150 base alloys, 82.5 in this snapshot and takes 540 base days. At an empty Eriga, two Shipyards, one Anchorage, Fleet Academy and Crew Quarters give M = 3 and B = 3. That costs 300 base alloys, 195 after discounts and takes 1,080 base days.

### Passing the calculation to the queue

In the inspected build, hull readers for `base_buildtime` and `build_time` at RVAs `0xE47237` and `0xE477BF` call the integer reader `0x1D75990`. This provides no basis for injecting a station variable into either field at purchase. The platform cost handler `0xC195B0` passes owner, design and starbase modifiers. Access to starbase variables from the design price is unconfirmed.

For modules, methods `0x9DC360` and `0x9DC540` separately retrieve speed and work required. Building counterparts are `0x9DA920` and `0x9DAB00`. For platforms, `0xC19710` adds class and hull contributions, while `0xC198D0` calls `0xDF4590`, where class speed affects required progress. Pre-applying every speed bonus to the base duration risks double counting. In the snapshot, `tcte_policy_military_construction_regular_10` gives +3,200 speed to modules, buildings and military stations. The result 540 / 3,201 ≈ 0.169 is a continuous estimate before game ticks. Elapsed time requires a calendar check.

**Proposed test.** Open a single saved template targeting 13 Shipyards at two bases with ten and twelve yards. Compare target, menu price, actual charge, progress and completion date. Without bonuses expect 150 and 50 alloys, 540 and 180 days. Test a separate SSM economic category for price and `shipsize_rbg_ssm_template_01_build_speed_mult` for duration with starbase-local modifiers following the [ESS example](../../RBG_ESS_4K/mod/common/scripted_effects/rbg_ess_capacity.txt). Start with TCTE acceleration disabled in a control game. Restore bonuses and confirm that regular platforms remain unchanged. Passing cost and duration to the queue is still a hypothesis.

**Additional test on a copy of `TEST.sav`.** Deneb already has 13 Shipyards and Acrux A has 10. Saved template 01 targets 13 Shipyards, a Fleet Academy, Crew Quarters and a Hydroponics Bay. Both stations already have all three buildings. Raise the target to 14 Shipyards and save once. The test needs one free module slot at Deneb and four at Acrux A (with 150 occupied, use ESS to reach at least 154). Without bonuses expect 50 alloys and 180 days at Deneb versus 200 alloys and 720 days at Acrux A. TCTE acceleration is active in this save. Compare durations after disabling it in the control game.

### Two orders in version 0.0.12

In the updated `TEST.sav` dated 2210.04.10 both bases ordered design `16784163` (`rbg_ssm_4k_design_01`). The target is 14 Shipyards. All three buildings are already installed. The active policy is `tass_policy_cheat_military_construction_0`. The player reported different prices and durations in the interface. Durations in the table are calculated estimates.

| Base | Missing Shipyards | Cost factor | Speed factor | Alloys in order | Expected duration |
|---|---:|---:|---:|---:|---:|
| Deneb | 1 | ×1 | ×120 | 50 | 180 days |
| Acrux A | 4 | ×4 | ×30 | 200 | 720 days |

Deneb has no cost surcharge and Acrux A stores a surcharge of 3. Speed modifier values are 119 and 29. Different amounts in `resources.alloys` confirm local pricing for one design at two bases. The active discounts from `tech_modular_engineering` and `trait_ruler_home_in_the_sky` apply to `starbase_modules`. The separate category `rbg_ssm_4k_order_01` has no parent. Manually ordering the missing Shipyards with these discounts would cost 27.5 and 110 alloys.

Both entries contain `progress_needed = 21600` and `progress = 0`. To test speed, save after one full working day in both queues with unchanged bonuses. Expected daily increments are 120 and 30 at a ratio of 4 to 1. Compare actual completion dates as well. Applying component discounts and speed bonuses remains a separate step.

The `error.log` file reports missing translations for two automatically requested keys, `mod_rbg_ssm_4k_order_01_cost_mult` and `mod_shipsize_rbg_ssm_template_01_build_speed_mult`. The engine requires the `mod_` prefix for these keys. Another 125 entries concern the slot shortage tooltip. In `common/scripted_loc/rbg_ssm_editor.txt`, calls to `rbg_ssm_4k_short_module` through `This` received a `ship` scope. Module counts and size checks require a `starbase` scope. The tooltip may display an incorrect slot shortage.

## Testing the hypotheses in game

After approval of a separate test, use a campaign copy, two bases and two numbers. Give them different names and loadouts. Leave the player's combat designs unchanged.

1. Request the grant twice and count designs per type. Check that editing is unavailable, purchase is possible and each checkbox works independently.
2. Run the [display tests](#how-to-test-dynamic-localization). Assess name input in SSM separately. Repeat at a different base and after reloading.
3. First verify the base and number in the completion event. Then deliver different loadouts for the two numbers at an empty base. Buy the first design again. Compare base level, slots, charge and number of temporary platforms. A regular defense design serves as a control and must not trigger delivery.
4. During the later economy stage, change only the first template's loadout. Before payment, verify recalculated cost and duration with the same name. Compare two known durations without acceleration and with one external speed bonus. Likewise check a discount and absence of double payment. Compare the queue with the save.
