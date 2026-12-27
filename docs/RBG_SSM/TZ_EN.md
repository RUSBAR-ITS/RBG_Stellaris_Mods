# RBG_SSM — Space Station Manager

## Contents

1. [Template editor](#1-template-editor)
   - [Opening the editor and window layout](#opening-the-editor-and-window-layout)
   - [Player actions](#player-actions)
   - [In-game editor checks](#in-game-editor-checks)
2. [Finding available modules and buildings](#2-finding-available-modules-and-buildings)
3. [Creating an order and listing the template in the purchase menu](#3-creating-an-order-and-listing-the-template-in-the-purchase-menu)
4. [Outfitting the station when construction finishes](#4-outfitting-the-station-when-construction-finishes)
5. [Base cost and construction time](#5-base-cost-and-construction-time)
6. [Cost and construction time modifiers](#6-cost-and-construction-time-modifiers)
7. [Template storage and management](#7-template-storage-and-management)
   - [Naming and renaming](#naming-and-renaming)
   - [Storage in the campaign](#storage-in-the-campaign)
   - [Template operations](#template-operations)
   - [In-game storage checks](#in-game-storage-checks)
8. [Order tracking and fulfillment](#8-order-tracking-and-fulfillment)

**Draft specification · Under discussion · [Русский](TZ_RU.md)**

**The first test phase covers standard starbases only.** The player creates a template containing modules and buildings and places an order to outfit a selected starbase. All eight sections below apply to this phase. The reference version is Stellaris 4.6.2 (9281).

**After testing**, we will review how the approach could apply to orbital rings, deep space citadels, waystations and defense perimeters. The [DPM_EXP findings](../DPM_EXP/CHANGELOG_EN.md#version-002) and the [example of expanding from 80 to 90 platforms](../game_docs/FLEET_COMPOSITIONS_EN.md#90-platform-standard-with-proton-launchers) remain available for future discussions of perimeter defenses.

A **template** sets target quantities for the selected designs and the group order. An **order** contains only items missing at the selected starbase. A target of 13 Shipyards with 10 installed requires 3 more. A base with 13 Shipyards needs no additional Shipyards.

Agreed requirements include one row per design, manual group ordering, counters for repeatable items and up to 10 templates per empire. The standard edition keeps its 100-position limit. The 4K edition uses numbered names and [300 equipment positions](../RBG_SSM_4K/TZ_CAPACITY_EN.md). Version 0.1.0 has a tested purchase path for 01. The 4K edition supports [orders for all ten slots](../RBG_SSM_4K/TZ_ALL_SLOTS_EN.md) in 0.1.1. The next stage covers [defenses in those same templates](../RBG_SSM_4K/DEFENSE_ORDERS_EN.md).

**Agreed 4K defense interface.** Place the [Equipment and Defenses tabs](../RBG_SSM_4K/TZ_DEFENSE_EDITOR_EN.md#shared-template-editor) to the right of “+ New” with a shared draft and save action. As of 0.1.3, [two catalogs](../RBG_SSM_4K/TZ_DEFENSE_LAYOUT_EN.md) sit side by side. Platforms are on the left and ion cannons on the right. The template composition and local calculation follow below.

## 1. Template editor

**Agreed.** Templates exclude starbase level. During the first phase, players assemble templates manually. Copying equipment from an existing starbase into the editor is deferred.

- Selecting a new design appends one row. Repeated selections increment its counter in place. Each instance consumes one of the 100 positions. Reordering moves entire groups.
- The editor allows players to assemble and save templates that exceed the selected starbase's capacity without warnings. Capacity is checked only when [applying the template](#3-creating-an-order-and-listing-the-template-in-the-purchase-menu).

### Opening the editor and window layout

The player clicks Templates on the Command tab of an owned starbase. Closing the editor returns the player to the same starbase. The proposed button position at the right edge of the Modules heading needs an in-game check.

**Editor layout.** The two catalogs provide + buttons for repeatable designs and checkboxes for unique ones. Each group in the Template panel shows its row number, position or range, and a quantity counter for repeatable designs. Number modules and buildings separately. The 5 / 100 total counts each instance.

[Earlier layout](EDITOR_EN.svg) · [Editor specification 0.0.2](TZ_EDITOR_EN.md). These references show the layout before grouping.

**Game artwork.** All RBG_SSM windows use the game's own icons and images for modules, buildings and other game objects. Resolve the reference from each object's game definition. Show the same native artwork for the same object in the catalog, template rows and purchase menu. Do not draw substitutes or package texture copies with the mod. [Editor sprite references](TZ_EDITOR_EN.md#object-icons-and-images).

```text
┌─────────────────────────────────────────────────────────────────────────────┐
│ TEMPLATE EDITOR                                            Starbase · Deneb │
│ ‹ 01 / 10 ›   Template 01                                       [ + New ]   │
├──────────────────────────────────────┬──────────────────────────────────────┤
│ Modules                              │ Buildings                            │
│ Shipyard                         [+] │ [✓] Fleet Academy                    │
│ Anchorage                        [+] │ [✓] Crew Quarters                    │
│ Trade Hub                        [+] │ [ ] Hydroponics Bay                  │
├──────────────────────────────────────┴──────────────────────────────────────┤
│ TEMPLATE   5 / 100                                  Modules 3   Buildings 2 │
│ 1.  Shipyard                    Modules 1–2      [−] 2 [+]      [▲] [▼] [×] │
│ 2.  Fleet Academy               Building 1                      [▲] [▼] [×] │
│ 3.  Anchorage                   Module 3         [−] 1 [+]      [▲] [▼] [×] │
│ 4.  Crew Quarters               Building 2                      [▲] [▼] [×] │
├─────────────────────────────────────────────────────────────────────────────┤
│ Draft                                                  [ Save ]  [ Cancel ] │
└─────────────────────────────────────────────────────────────────────────────┘
```

Four rows represent five positions. On an empty base the Shipyards take slots 1 and 2, the Anchorage slot 3. The Fleet Academy and Crew Quarters take building slots 1 and 2. On a partially equipped base existing items count toward their targets regardless of slot number.

### Player actions

| Action | Result |
|---|---|
| Select a template with the arrows or click New | Open saved groups or an empty draft. |
| Click + in the catalog or template | Increase the target by one. On first selection append a row. |
| Click − in the template | Reduce the target by one. Remove the row at zero. |
| Check a unique component | Append it to the list. Clearing the checkbox removes the corresponding row. |
| Click ▲ or ▼ | Move the group one row and recalculate ranges. Stop at the list boundaries. |
| Click × | Remove the entire group from the draft and refresh counters and checkboxes. |
| Click Save | Store group order, quantities and visibility without checking capacity. Leave equipment, the queue and resources untouched. |
| Click Cancel | Discard unsaved edits and return to the starbase. |

At 100 / 100, disable additions, including unchecked design boxes. Removal, reordering and saving remain available. Freeing a position enables additions again.

### In-game editor checks

1. At a starbase with two module slots and one building slot, add the four groups totaling five positions shown above. Check that saving is allowed without capacity warnings.
2. Save and reopen. Check four rows and five positions. The Shipyard counter reads 2 and the Anchorage counter reads 1. The catalogs have no counters. Both buildings are checked. The queue and resources remain unchanged.
3. Reduce Shipyards to one and increase the count from the catalog. Check that the group stays in place. Delete the entire group and add a Shipyard again. Verify it appears at the end. Cancel the edits.
4. In the original template move the Anchorage above the Academy and Shipyard group. Check that it now occupies position 1 and the Shipyards occupy positions 2–3. Save and reopen.
5. Move the Shipyard group to the top. Verify positions 1–2 and the list boundaries. A single row has both arrows disabled.
6. Check independent scrolling in both catalogs and the Template panel, button access and the display of long names.
7. Test one row with a count of 100 and multiple groups totaling 100 positions. Free one position and add another item.

## 2. Finding available modules and buildings

**Technical scope.** Supply the editor with a catalog of starbase modules and buildings. For each item, determine whether the empire has unlocked it and which installation requirements apply. Slot counts at the selected starbase do not restrict the catalog or additions to the template.

**Catalog and application.** Filter designs by `potential`. Long module, building, composition and construction preview lists need independent scrollbars with draggable thumbs. Share the saved template across systems. If local conditions prevent construction of a Nebula Refinery, exclude it from construction, cost, duration and required slots at this base only. Display the reason for the skip.

[Design inventory and economic categories](RESEARCH_CATALOG_EN.md) · [4K catalog and checks specification](TZ_CATALOG_EN.md) · [Updates to saved templates](#7-template-storage-and-management)

**In-game check.** Compare the catalog with the starbase construction menu. With the Fleet Academy technology researched, check its availability at a starbase with a Shipyard, without one and with one in the queue.

## 3. Creating an order and listing the template in the purchase menu

**Agreed.** Applying a saved template first credits installed instances of each listed design. Compare missing quantities against free module and building slots separately. Reject the entire order before payment if either row lacks space. Leave the template and base intact.

**Purchase menu proposal.** Show required additions and any shortage for each slot type. Disable repeat purchases when no work remains. Sections 5 and 6 cover the final economy.

**4K approach.** A single design on the Defenses tab represents the entire order. The dedicated module approach from Starbase Templates remains an earlier hypothesis.

**Agreed 4K design checks.** When the editor opens, automatically grant missing service designs and verify their counts. Remove the Check designs button and green status. Warn only on errors. Retain recalculation on open and save. See the [approved 0.0.24 specification](../RBG_SSM_4K/TZ_AUTO_DESIGNS_EN.md). All ten templates will use [icon 02, Station](../RBG_SSM_4K/TZ_AUTO_DESIGNS_EN.md#template-icon). The [shared group was rejected](../RBG_SSM_4K/RESEARCH_GROUPING_EN.md#decision). Keep separate headers and the class label. For 01–10, the [order tooltip summary](../RBG_SSM_4K/TZ_AUTO_DESIGNS_EN.md#order-tooltip) goes below the native stats. Show cost, time to complete and composition with target and remaining quantities per group at the selected base.

Include the specific platform and ion cannon designs to be built at this base in the [defense order tooltip](../RBG_SSM_4K/TZ_DEFENSE_EDITOR_EN.md#order-tooltip). Show targets, remaining quantities and the change in capacity usage.

**Checking the name before purchase.** In `common/starbase_buildings/00_starbase_buildings.txt`, the `ideology_beacon` building specifies the key `sm_ideology_beacon_built`. In `localisation/english/forceofwill_l_english.yml`, this key references `[owner.Ideology.GetName]`, while the base key `sm_ideology_beacon` contains a fixed name. Test whether the purchase menu entry for the dedicated module can access the starbase owner. Displaying a name in the editor or on a completed building alone does not establish this.

**Open questions.** Where should the order appear when all slots are occupied? How should the system account for manual orders and repeat purchases of the same template?

**In-game check.** For the template from section 1, test insufficient module slots alone, insufficient building slots alone and shortages of both types. In each case, block application before charging the player. At a starbase with sufficient capacity, compare the order with the offer in the menu. [Section 8](#8-order-tracking-and-fulfillment) covers cancellation.

## 4. Outfitting the station when construction finishes

**Agreed for early versions.** Build missing instances by group in saved order. Record the initial occupied counts separately for modules and buildings. Start at each count plus one and advance by one for each instance in that row, including replacements. Preserve the base level and group order. Prevent duplicate charges and deliveries.

**Purchase warning.** When a row has gaps, [count-based placement](TZ_PLATFORM_DESIGN_EN.md#slot-selection) may replace components near the end of the row. Show the warning and affected slot numbers before payment. Saving remains unrestricted. If the base has no Shipyard and the Academy comes before the Shipyard group, explain the dependency before payment.

**Order check.** Apply the section 1 example at an empty base. Verify two consecutive Shipyards before the Anchorage and the order of buildings.

**Separate check for additions.** Use the [section 5 example](#5-base-cost-and-construction-time). The existing Shipyard occupies the first module slot. Verify the final equipment and confirm that any dedicated order module is gone.

| Equipment | Before | Add | After |
|---|---:|---:|---:|
| Shipyard | 1 | 3 | 4 |
| Fleet Academy | 0 | 1 | 1 |
| Crew Quarters | 0 | 1 | 1 |

## 5. Base cost and construction time

**Economics and calculations.** Combine missing modules and buildings into a single equipment order for the selected station. Credited and skipped instances consume no resources or time. For each group determine the quantity to build, conditional base unit cost per resource and base duration. Add durations sequentially within this template. The next 4K stage will include defense platforms and ion cannons by specific player design in the same template. Calculate the shortfall, cost and duration for each design separately from equipment. Access to design prices before payment needs verification.

**Calculation rule.** Include only missing instances. Starting with RBG_SSM_4K 0.0.11 a manual order blocks the template purchase if the same row needs new components. The [save analysis](RESEARCH_PLATFORM_DESIGN_EN.md#calculating-additions-from-the-save) provides reference values. The [test for design 01](TZ_PLATFORM_DESIGN_EN.md#cost-and-duration-test-0012) first covered passing the price and duration to the native queue. In 4K 0.1.1 each slot uses its own order category.

**Example calculation.** The station has one Shipyard, three free module slots and two free building slots. The template calls for four Shipyards, a Fleet Academy and Crew Quarters. The following values assume no modifiers and sequential construction in Stellaris 4.6.2.

| Task | Alloys | Days |
|---|---:|---:|
| Three additional Shipyards | 150 | 540 |
| Fleet Academy | 100 | 360 |
| Crew Quarters | 50 | 180 |
| **Total** | **300** | **1,080** |

Game sources include `common/starbase_modules/00_starbase_modules.txt` and `common/starbase_buildings/00_starbase_buildings.txt`.

## 6. Cost and construction time modifiers

**Group calculations.** Apply the general and resource-specific adjustments of each group’s economic category. Use duration and speed modifiers for the corresponding component type. Sum adjusted costs by resource and durations across groups. Pass the totals to one order with a dedicated SSM category. Prevent duplicate adjustments and keep defense platform bonuses from affecting equipment.

**4K tasks.** The [specification](TZ_CATALOG_EN.md#cost-and-duration) gives the formulas, six resources and queue transfer tests. Check that the calculation is current for the selected base before purchase. Verify rounding order, discount caps, minimum duration and changes to bonuses during construction. Rules for paid orders remain open in [section 8](#8-order-tracking-and-fulfillment).

**Checks.** First compare the unmodified calculation with section 5. Then test one discount and one speed bonus per category, followed by combinations. For example, a 50% discount on modules alone reduces the cost of the three Shipyards from 150 to 75 alloys. The entire order costs 225 alloys and takes 1,080 days. In game, compare the calculation with the menu price, the resources actually deducted and the elapsed construction time. [Additional examples](TZ_CATALOG_EN.md#reference-calculations) cover different discounts and speed bonuses in the same order and an extra Zro discount.

## 7. Template storage and management

**Agreed.** Each empire can save up to 10 starbase templates. The standard edition has 100 positions including repeats. In 4K, modules and buildings share 300 positions. Planned 4K defenses use a separate counter based on the selected starbase’s capacity. Platforms and cannons do not consume any of the 300 equipment positions. Check capacity only when applying it.

### Naming and renaming

**4K decision.** Custom renaming is closed. [Defense designs](TZ_PLATFORM_DESIGN_EN.md#name-in-the-ssm-editor) keep numbered names. Earlier input options below remain as research notes.

The editor and purchase menu show the same saved name. The mockup proposes displaying a number alongside it. Renaming preserves the template number, contents and row order. It requires no free template slot.

**Native renaming in Stellaris 4.6.2.** A click on a ship's name uses the `rename_button` control in `interface/ship_view.gui`. A leader card uses `rename_leader` in `interface/paragon_ui_types.gui`. The generic `rename_dialog` in `interface/rename_dialog.gui` contains an `editbox` field and confirm and cancel buttons. The ship designer has a separate `rename_box` field for design names in `interface/ship_designer.gui`.

The save stores the ship name and its design name separately. Comparing two saves of the same campaign showed that a leader retained the same identifier while the first and last name keys were replaced by typed text in `name.full_names.key` with `literal=yes`. Localization can display the object's name using `GetName`. When replacing a fleet, `common/scripted_effects/nomads_effects.txt` uses `set_name` to transfer the name from the old fleet to the new one.

**What remains to be tested.** The native rename buttons use `buttonType`. They specify no scripted effect that receives the text. The files `interface/fleet_view.gui` and `common/button_effects/behemoth_effects.txt` illustrate how `effectButtonType` invokes a script. The [GUI control reference](https://github.com/PegSkyWalf/Stellaris-Custom-GUI-Editor/blob/main/docs/user_guide_EN.md#buttontype) describes the distinction. The script documentation and vanilla `on_actions` revealed no way to open `rename_dialog` for an arbitrary template or obtain the string on confirmation. The `on_ship_designed` action concerns completion of a ship design.

**Editor test.** The [0.0.1 experiment](TZ_NAME_INPUT_EN.md) provided no binding from the text field to the script on confirmation. The [0.0.2 build](TZ_EDITOR_EN.md) tests input, cancellation and reopening on the template record. Its number, name and contents belong to the empire. The new test involves no leaders. Checking names in the purchase menu remains in section 3.

**Alternative for discussion.** The third-party mod [Dynamic Mod Menu for 3.10](https://steamcommunity.com/sharedfiles/filedetails/?id=2458024521) accepts characters via [buttons and keyboard shortcuts](https://github.com/calniotrey/dynamic-mod-menu/blob/dffe0c7609ff40edb69c7f149815772c88f58bd3/interface/dmm_keyboard.gui#L335). Its [rename event](https://github.com/calniotrey/dynamic-mod-menu/blob/dffe0c7609ff40edb69c7f149815772c88f58bd3/events/dmm_keyboard.txt#L79-L83) takes the name of a temporary leader and assigns it to the chosen object. Cyrillic support and the behavior of this approach in 4.6.2 still need verification.

The [0.0.2 build](README_EN.md) uses an on-screen keyboard with two alphabets and shortcuts. Country variables store the length and character codes. Display uses `defined_text` and `check_variable`. The experiment uses a 32-character limit, a numbered label for empty names and permits duplicates. Final rules depend on the in-game test.

**Examples for the next stage after [ESS integration](TZ_ESS_EN.md).** The first two entries were verified against local Workshop files. Crazy Renamer uses the author's description. These methods have not been tested in game.

| Mod | Text source | Destination |
|---|---|---|
| [Subject renaming](https://steamcommunity.com/sharedfiles/filedetails/?id=3826250136) 1.3.0, `v4.6.*` | The player renames their empire or planet through the native interface. Event `myr_rename.2` passes its name through `GetName` to `variable_string` in a `set_name` block. The player restores the source name manually. | The selected AI subject |
| [War Titles](https://steamcommunity.com/sharedfiles/filedetails/?id=3826704254) 1.2.0, `v4.2.*` | The mod creates a fleet with one corvette. It sets `qsf_wt_holder` on the fleet. Event `qsf_wt.10` takes the **fleet name** through `set_name = event_target:qsf_wt_holder`. | The war name. Behavior in 4.6.2 is unverified. |
| [Crazy Renamer](https://steamcommunity.com/sharedfiles/filedetails/?id=2519537561) | The Dynamic Mod Menu keyboard described above | A ruler or AI empire |
| [Gigastructural Engineering & More](https://github.com/Pouchkinn-s-Gigastructures/Gigastructures/blob/6341b76165b528c8714901b5d98f2ee7acbc3e7f/descriptor.mod) | The [EHOF interface](https://github.com/Pouchkinn-s-Gigastructures/Gigastructures/blob/6341b76165b528c8714901b5d98f2ee7acbc3e7f/interface/zzz_giga_gui_ehof_bottom.gui#L176-L184) includes the native system rename button. A separate [naming script](https://github.com/Pouchkinn-s-Gigastructures/Gigastructures/blob/6341b76165b528c8714901b5d98f2ee7acbc3e7f/common/scripted_effects/giga_scripted_effects.txt#L3603-L3629) reads the existing system name through `GetName`. | Star names and other system body names following predefined rules |

**Source locations.** In Workshop directory `281990/`, see `3826250136/events/zzz_subject_rename_events.txt` (lines 95–118), `3826704254/common/scripted_effects/qsf_scripted_effects.txt` (30–40) and `3826704254/events/qsf_war_title_events.txt` (114–138). Both forms of `set_name` appear in Stellaris 4.6.2 in `events/situation_events.txt` (5094–5097) and `common/scripted_effects/nomads_effects.txt` (5268–5272).

**Implications for SSM.** Both mods read a name already assigned to a game object. Neither calls `rename_dialog` for a custom record or reads text from an `editBoxType`. An [SSM record](../../RBG_SSM/mod/common/scripted_effects/rbg_ssm_records.txt) stores the length and numeric character codes in country variables. It is not an independent target for `set_name`. These examples do not establish direct string transfer to such a record. ESS integration preserves the current input mechanism.

### Storage in the campaign

**Proposal.** Store templates in the campaign save at empire scope. A template created at one starbase is available at every other starbase owned by the same empire. Losing the original starbase leaves the list intact. Cross-campaign transfer is outside the current proposal.

| Data | Storage rule |
|---|---|
| Template number | Stays with the template until deletion. Deleting another template leaves this number unchanged. |
| Name | The template number determines its name in 4K. |
| Contents | Store one entry per selected design, its target quantity and group order. |
| Position numbers | Derive ranges from group order and quantities separately for modules and buildings. |
| Starbase data | Level, capacity, installed equipment and queued orders belong to the selected starbase and stay outside the template. |
| Price and duration | Calculate these when preparing an order for the selected starbase with the applicable modifiers. |

**Technical hypothesis.** Use numeric country variables with the `rbg_ssm_` prefix. Store each group’s order, stable design code and target quantity. Catalog reordering and language changes leave the composition intact.

Stellaris 4.6.2 script documentation describes writing and checking numeric variables in `country` scope using `set_variable` and `check_variable`. Preserving the full sequence and clearing deleted entries still require in-game verification.

### Template operations

| Action | Proposed behavior |
|---|---|
| New | Open an empty draft and let the player enter a name. Assign a free number on the first save. |
| Rename | Edit the name in the selected template's draft. |
| Save | Store groups in their current order, their quantities and visibility. Clear deleted entries. Skip starbase capacity checks. |
| Duplicate template | Create an independent draft from a saved template. Assign the copy its own number on save. |
| Cancel | Discard changes to the name and contents. A new template or copy leaves the number available. |
| Delete | After confirmation, delete only the selected template and release its number. |

When no numbers are available, disable creation and duplication and explain why. Players can still edit and rename existing templates. [Section 8](#8-order-tracking-and-fulfillment) covers the impact of edits on paid orders.

### In-game storage checks

1. Save the [four groups from the layout](#opening-the-editor-and-window-layout). Reload the campaign and verify their order and a single row with two Shipyards at another base in the same empire.
2. When testing copying, move the Anchorage to the top of the copy and remove Crew Quarters. After saving and reloading, the original has four groups and five positions. The copy has three groups and four positions with Shipyards in positions 2–3.
**Historical custom naming scenarios.** Excluded from the 4K build.

3. Delete the original. Verify that the copy retains its number, name and contents. Reuse the released number and check that the previous name and rows do not reappear.
4. Fill all 10 slots, naming one template “Северный рубеж 7”. Check that creation and duplication are blocked without overwriting existing templates. Change its name and row order, click Cancel and verify the original data.
5. With all 10 slots occupied, rename “Северный рубеж 7” to “Deneb 02”. Save the template, save the game and reload it. At another starbase, check that the editor and purchase menu show the new name with no trailing characters from the old one. Verify the template number and row order. Confirm the other nine templates are unchanged.
6. Enter “Ёж A7”, delete the last character and type a different digit. Check case, spacing and layout switching. If keyboard shortcuts are used, verify that typing does not trigger map or starbase commands and that normal controls resume after closing the window.

## 8. Order tracking and fulfillment

**Technical scope.** Track each order from entry into the queue through completion or cancellation. For each outcome, define what happens to the order, the resources paid and the station's equipment. Prevent duplicate charges, refunds or deliveries for the same order after loading a save.

**Open questions.** Should the order lock in its contents and sequence at purchase? What happens during construction if the player edits or deletes a template, an enemy captures the starbase, or the starbase loses required module or building slots? When should an order continue, pause or be canceled? Who receives a refund and how much?

**In-game check.** Use separate copies of a save to test normal completion, manual cancellation and each of the changes listed above during construction. For each case, check the queue, starbase owner and level, resources spent and refunded, the contents and order of module and building slots. Repeat with a reload midway through construction.
