# RBG_SSM_4K_REF — consolidated template editor specification

## Contents

- [Refactor scope](#refactor-scope)
- [Test bench results](#test-bench-results)
- [Mockups](#mockups)
- [Refreshing at the station](#refreshing-at-the-station)
- [Template selection](#template-selection)
- [Tabs and price window](#tabs-and-price-window)
- [Tab catalogs](#tab-catalogs)
- [List order](#list-order)
- [Template rows](#template-rows)
- [Preview](#preview)
- [Tab and order totals](#tab-and-order-totals)
- [Data storage](#data-storage)
- [Active orders](#active-orders)
- [Status bar](#status-bar)
- [Layout dimensions](#layout-dimensions)
- [Approved decisions](#approved-decisions)
- [Checks](#checks)

[Русский](TZ_EDITOR_LAYOUT_RU.md) · **Consolidated specification approved in full on 29 December 2026** · Stellaris `v4.6.*`

## Refactor scope

Implementation takes place in `RBG_SSM_4K_REF/`. The new build places its game files in `RBG_SSM_4K_REF/mod/` and uses the `rbg_ssm_4k_ref_` prefix for new objects. [SSM 4K 0.4.0](../../RBG_SSM_4K/mod/descriptor.mod) serves as the behavioral reference. The working release in `RBG_SSM_4K/` remains unchanged.

The [0.0.21 test bench](archive/0.0.21/README_EN.md) is archived. The [current stage](README_EN.md) uses a separate build in `RBG_SSM_4K_REF/mod/`. The individual experiments are complete. The bench and the [0.0.11 archive](archive/0.0.11/README_EN.md) document earlier observations. The editor must build independently. Exclude test events, handlers, interface, localization and test data from its package.

The editor serves three station types. Players select one of ten templates for their station type, edit both tabs in a shared draft and see the outstanding work, cost and time for the selected station.

The approved specification includes all sections listed below. Approval covers the interface, catalog rules, [editor data layout and procedures](#approved-decisions) and acceptance checks for the completed implementation.

| Section | Defines |
|---|---|
| [Variable dictionary](TZ_DATA_EN.md) | Scopes, indices, types, zeros, references, lifetimes, writes and cleanup |
| [Internal dictionaries and catalogs](TZ_GENERATION_EN.md) | Sources, data selection, transformations and generation scope |
| [REF tools](TZ_GENERATION_EN.md#ref-tools) | Shared directory for all additional generators and processors, their source and instructions |
| [Repetitive code](TZ_GENERATION_EN.md#repetitive-code) | When to add a dedicated generator, button binding example and checks |
| [4.6.2 reference catalog](CATALOG_462_EN.md) | All equipment codes, station types, costs, times and direct technology references |
| [Using data in the game](TZ_GENERATION_EN.md#runtime-use) | How mod procedures read records for display, calculation and installation |
| [Procedures and workflows](TZ_PROCESSES_EN.md) | Entry points, check order, state changes, refusals and test scenarios |
| [Manual prices](TZ_MANUAL_PRICE_EN.md) and [defense catalog](TZ_DEFENSE_CATALOG_EN.md) | Price entry, current revision selection, global rebinding and locks |

**Generation scope.** Only internal dictionaries and catalogs are generated from vanilla data. Write the interface by hand. Add dedicated generators as needed for code that repeats many times with different parameters. Shared mod procedures read the current data, validate player actions and handle calculations, persistence and orders.

The [storage and access study](RESEARCH_STORAGE_EN.md) explains the choice of equipment storage layout. Saved templates address position and quantity by component code. The draft addresses code and quantity by position. This allows order checks with the editor closed.

The editor and price windows use [separate files](TZ_MANUAL_PRICE_EN.md#window-files). Both tabs share the editor window.

**Agreed.** Retain the [Expanded Starbase Slots 4K](../../RBG_ESS_4K/mod/descriptor.mod) dependency, station window basis and [equipment capacity access](TZ_PROCESSES_EN.md#open-and-refresh) used by SSM 4K 0.4.0. Check ESS controls alongside both REF buttons.

The preview uses the draft. The construction menu uses saved data. Both calculations must agree for the same contents, prices and station conditions. The player's unit price before discounts supplies the base defense cost. This calculation excludes technology-based price estimates. The native queue continues to charge for the order. Redesigning payment or fulfillment and removing the previous 0.4.0 calculation code remain separate tasks.

## Test bench results

[Run results](archive/0.0.21/README_EN.md#results) refer to the [REF experiments](TZ_EDITOR_PROBE_EN.md) in Stellaris 4.6.2. The table separates in-game observations from model results and work that requires the editor.

| Experiment | Confirmed in game | Limits of the evidence |
|---|---|---|
| `.101` and `.102`, shared card | Two shipyards and an academy gave 200 alloys and 720 days. Invalid order blocked saving. After removing the academy, reading the record again gave 100 alloys and 360 days. Both academy fields were absent. | Two cards in one session. Coverage of all 113 codes, purchase validation and installation at the station require the editor. |
| `.103`, names | The test price views kept the name tied to the selected revision through A → B → A. | 111 and 222 were test values. Verify price entry, simultaneous names in all rows, obsolete revisions and lost references in the editor. |
| `.104`, equipment rows | Three fixtures covered icons, selection and row shifts after filtering. C=27 retained its binding when the start cell changed parity. | The model verified rejection of a missing half. The fixtures do not evaluate all conditions at a real station. |
| `.104`, sections and scrolling | Four areas scroll independently. Folding closes gaps between rows without selecting components again. | The container has a fixed height. A scrollbar and trailing space are acceptable even with sections collapsed. |
| `.105`, defense order | In 0.0.20 platforms appeared in reverse purchase order. In 0.0.21 the player confirmed a match after reversal with 12 platforms and one cannon. | The model covered multiple cannons and the 30-of-31 cutoff. The purchase window lists the two kinds separately. |

The [layout](#layout-dimensions) defines editor dimensions. Exclude auxiliary test windows, the six-row pages of `.105`, the K=31 inspection control and test switches from the editor.

## Mockups

| [Equipment](EDITOR_EQUIPMENT_EN.svg) | [Defense](EDITOR_DEFENSE_EN.svg) |
|---|---|
| ![Modules and buildings, normal status](EDITOR_EQUIPMENT_EN.svg) | ![Platforms and ion cannons, warning](EDITOR_DEFENSE_EN.svg) |

The header retains the editor title, station name and close button. The template selector and two tabs sit below it. Remove Recalculate from the editor and expand the tabs into the space it occupied. The bottom area contains the shared template checkbox, Cancel, Save and the status bar.

The approved layout covers the placement and dimensions of both tabs, four independent scrollbars, the bottom status bar and the location of Templates and Refresh on the station. Names, icons, quantities, costs and durations in the drawings are illustrative. The main equipment mockup defines the column bounds. A [separate mockup](EQUIPMENT_SECTIONS_EN.svg) in [List order](#list-order) shows the sections.

## Refreshing at the station

![Buttons in the station window](STATION_TEMPLATES_EN.svg)

Both buttons sit in the Modules header on starbases and orbital rings and in the Buildings header on deep space citadels. The mockup uses a header width of 1188. Button positions relative to the top left of the header are (774, 7) and (978, 7). Each button measures 192 × 54.

| Button | Action |
|---|---|
| Templates | Automatically refresh the calculations for the selected station when opening the editor. Show the preview for the selected slot. |
| Refresh | Run the same calculation for the construction menu without opening the editor, creating a draft or changing the selected slot. |

Check slots 01–10 for the selected station type once per click. For each saved template, determine what remains to be built, its cost and the time required under local conditions. The checkbox still controls menu visibility. An empty slot must leave no previous quote available for purchase. Other stations, paid orders, template contents and [manually entered base prices](TZ_MANUAL_PRICE_EN.md) remain unchanged.

The short Refresh label has the tooltip “Recalculate the cost and time to complete all saved templates for this station.” The player can order from the construction menu immediately after refreshing.

In 0.4.0, [opening the editor](../../RBG_SSM_4K/mod/common/button_effects/rbg_ssm_editor.txt#L1) already runs the [preview](../../RBG_SSM_4K/mod/common/scripted_effects/rbg_ssm_4k_plan.txt#L1825) with [per-slot calculations](../../RBG_SSM_4K/mod/common/scripted_effects/rbg_ssm_4k_economy.txt#L1620). The [old button](../../RBG_SSM_4K/mod/common/button_effects/rbg_ssm_editor.txt#L79) also recalculates defense unit prices from technologies. Manual prices eliminate this step. Edits inside the editor update the draft preview. Saving refreshes the station calculations from the committed data.

## Template selection

Starbases, orbital rings and deep space citadels each have ten independent slots. The current number always appears between the arrows, for example “Template 01 / 10”.

- The arrows cycle through all ten slots, including empty ones. Left from 01 goes to 10, and right from 10 goes to 01. Select an empty slot to start editing it. Remove the New button.
- Show in construction menu applies to the entire selected template. Once saved, the setting controls menu visibility. The player queues an order separately.

**Agreed in discussion.** With no edits, an arrow opens the adjacent slot immediately. For unsaved edits, keep the [three choices from 0.4.0](../../RBG_SSM_4K/mod/common/button_effects/rbg_ssm_editor.txt#L17360). One prompt covers both tabs, menu visibility, shared prices and global rebindings. Changing a single catalog price triggers the prompt even if the current template does not use that design.

| Choice | Result |
|---|---|
| Save | Run the same checks and commit the same changes as the main Save action. Only after success, load the adjacent slot with the updated prices and bindings. |
| Discard Changes | Discard the entire draft and open the adjacent slot. Keep the registry and saved templates unchanged. |
| Stay | Cancel the switch. Keep the current slot, tab and all draft edits on screen. |

If saving fails, keep the original slot and draft and explain why in the [status bar](#status-bar). For example, if a [blocking order](#active-orders) appears after a shared price edit, leave all changes uncommitted. A restriction that only prevents construction, such as a missing price, still allows saving and switching slots.

## Tabs and price window

Equipment and Defense switch within one window as in 0.4.0. Both tabs share the selected number and draft. Switching tabs skips the template change prompt.

The only transition between windows in this layout is from a defense design row via Edit Price to the [price window](TZ_MANUAL_PRICE_EN.md#window-files) and back. Returning preserves the station, template number, Defense tab and draft edits. The shared Save button commits the changes to the registry.

## Tab catalogs

**Equipment.** Populate two columns, modules and buildings, from one component catalog. Check interface capacity against candidate counts in the [station type catalogs](../../Instruments/RBG_SSM/equipment.py#L107). For reference, the [0.4.0 checks](../../Instruments/RBG_SSM/check_station_catalogs.py#L14) cover 113 distinct codes. Before filtering, starbases have 22 modules and 55 buildings, rings have 18 and 45, and deep space citadels have only 18 buildings. Derive these counts again when the game data changes.

For the selected station, traverse the catalog in each column’s display order and fill consecutive rows according to visibility conditions. Use the same component code for a row's icon, name, tooltip and action. Store the code when adding it to a template. Apply the [compatibility and prerequisite rules](../RBG_SSM_4K/TZ_EQUIPMENT_RULES_EN.md#editing) when editing the contents and before both save paths. Use a tooltip to explain why a visible item is unavailable.

**Agreed for both equipment columns.** [Country fields](RESEARCH_COUNTRY_LABELS_EN.md) locate headers and components. Both halves of a row hold the same positive C. A component action requires both halves to be present and equal. The name and icon read the shared odd cell. Display needs no system or star references.

**Defense.** Use the player's current revisions from the [defense catalog](TZ_DEFENSE_CATALOG_EN.md#catalog-and-registry). The two columns together list up to 30 designs. The empire registry separately holds up to 30 revisions, including obsolete revisions still in use and current revisions with only a price. Catalog overflow triggers a warning. Registry capacity prevents a save only when the final edits require more than 30 slots.

## List order

**Modules and buildings.** The catalog code fixes one sequence of objects per column. During catalog preparation, order sections by their Russian category names and components within each section by their Russian names. The game follows the same sequences in every interface language.

Vanilla `interface/starbase_view.gui` defines `starbase_view_buildable_list_sublist_header` for the header (line 1400) and `starbase_view_buildable_component_list_entry` for an item (1275). The REF header uses the category name key, for example `$sm_naval_support_cat$`. This section can contain Shipyard and Anchorage on the left and Fleet Academy and Crew Quarters on the right. The [reference table](CATALOG_462_EN.md#equipment-groups) lists the sections and code sequences for both columns.

![Sections in both equipment columns](EQUIPMENT_SECTIONS_EN.svg)

The [Russian mockup](EQUIPMENT_SECTIONS_RU.svg) uses the same objects in the same positions.

**Collapsing sections.** All nonempty sections start expanded when opening the editor. Clicking the header bar with the arrow toggles that section in that column only. A collapsed section retains its header. The illustration shows Colony Support, Utilities and Economic Support collapsed on the right. Economic Support is expanded on the left. Headers have no add button or checkbox. Section state survives tab and template switches until the editor closes.

Top-level `category` identifies the component group. In 4.6.2 seven groups cover [all 113 keys](CATALOG_462_EN.md#equipment-groups). `resources.category` participates in cost calculation. For example, `trading_hub` has group `sm_economy_cat` and economic category `sm_trading_hubs`.

| List | Ordering rule |
|---|---|
| Equipment and technology dictionaries | C and T are lookup codes. Changing display order leaves the codes and saved bindings intact. |
| Modules and buildings | Traverse the [fixed sequence](TZ_GENERATION_EN.md#catalog-generation-rules), skipping hidden components and those inapplicable to the station family. Fill P from 1 without gaps. Show one header per nonempty section. Visible rows blocked for addition keep their place. |
| Defense designs | [Select](TZ_DEFENSE_CATALOG_EN.md#catalog-and-registry) the first 30 matching revisions in `every_owned_design` order across both kinds. Display each column by descending original K. Use the same order for replacements of that kind. |
| Defense registry | R addresses a record. Releasing a slot leaves other addresses untouched. Reordering visible rows does not affect R. |
| Composition | Equipment uses one player-defined order across modules and buildings. Defense uses insertion order. Repeating increases quantity in place, removal closes the gap, rebinding retains the position. |
| Preview | Follow composition on the selected tab, including met, skipped and obsolete rows. Install equipment in composition order. |

Example for a standard starbase in 4.6.2. When all four `sm_naval_support_cat` modules are visible, the code sequence is [1, 13, 69, 2] in every language. Hiding 13 leaves [1, 69, 2]. The second button in the section now adds 69. If 13 is already in the composition, it retains its code and position there.

**Localization.** Each object retains its name and tooltip keys. The game resolves text in the interface language. The mod performs no language detection, string comparison or list switching.

Compare both localizations under identical conditions. Naval Support precedes Economic Support and Shipyard precedes Anchorage in both. The Shipyard button adds C=1 in either language.

In expanded sections check that each C passing the filter appears once, including variants of 70–74. Check row names, icons, tooltips and actions, and verify that each column retains collapse state by section key. Composition order, preview, prices and saved bindings remain unchanged.

## Template rows

**Agreed in discussion.** The drawing compares rows from both tabs. Only the active tab's contents appear in the editor. Row height stays at 96 with five rows visible.

![Sample equipment and defense rows](COMPOSITION_ROWS_EN.svg)

All rows share the number, icon, name and remove control. The quantity and the minus and plus buttons occupy the same positions on both tabs. The number is the desired total. Minus at one removes the row. The × button removes it at any quantity. Installed items remain on the station.

| Row | Template data | Actions |
|---|---|---|
| Module | Component code and quantity | Adding it again increases the target in place. The arrows move the entire group. |
| Building | Component code, one unit | The catalog checkbox reflects whether the row exists. Arrows change the order. Quantity controls are hidden. |
| Current defense design | Registry index and quantity | Picking the same revision again increases the target. Edit price opens the shared unit price before discounts. |
| Outdated design | Original index and quantity | Rebind occupies the arrow area. Minus and × remain available. Plus and Edit price stay disabled until a replacement is selected. |

Modules and buildings share one sequence, which matters for [dependencies](../RBG_SSM_4K/TZ_EQUIPMENT_RULES_EN.md). The [300-unit limit](../../RBG_SSM_4K/mod/common/scripted_triggers/rbg_ssm_editor.txt#L44) stays in effect. Defense stores up to [30 distinct designs](TZ_DEFENSE_CATALOG_EN.md#catalog-and-registry) in insertion order. Filtered catalog positions and names do not identify entries. Ordinary quantity changes and removals affect only the selected template. Locked templates remain viewable with editing disabled.

An outdated row shows the previous name when available, its status and the affected template count. If the name is lost, the type, status, quantity and template count remain visible. Rebind switches the matching catalog column to replacement selection. Choosing a design updates the draft binding without adding a unit. Back before selection restores normal catalog behavior and preserves other edits. The [approved global rebinding rules](TZ_DEFENSE_CATALOG_EN.md#global-rebinding) govern application.

## Preview

**Agreed in discussion.** Both tabs use one read-only table. Rows follow the order of the active tab's contents. The two examples show the same 1396 × 264 area in different states. Each shows four of six rows.

![Equipment and defense previews](PREVIEW_ROWS_EN.svg)

Target comes from the draft. Existing shows the actual count on the selected station, even above target. Defense counts match the exact design revision. To build shows the shortfall after local skips. Normally this is the target minus the existing count, with a minimum of zero. Switching tabs changes the data source. [Equipment](../../Instruments/RBG_SSM/panel.py#L185) and [defense](../../Instruments/RBG_SSM/defense.py#L514) already calculate their own figures. The table can read those results directly.

| Status | To build | Effect on the order |
|---|---|---|
| To be built | Shortfall | The row contributes to the calculation. |
| Already present | 0 | The target is met. The station keeps any surplus. |
| Skipped | 0 | A local condition excludes this row from cost and duration. The rest can be ordered if its requirements are met. |
| Requirement unmet | Shortfall shown in red | The whole order is blocked. The row explains why, for example “Trade Hub required”. |
| Rebinding required | Dash | The entire order is blocked until the outdated entry is replaced or removed. If the reference is lost, Existing also shows a dash. |

Hovering over a name shows it in full. Hovering over a status explains the reason and how to resolve it. Order-wide checks still apply. Design controls stay in the contents area.

## Tab and order totals

**Agreed in discussion.** Keep the [two rows of active tab totals](../RBG_SSM_4K/TZ_TAB_TOTALS_EN.md) showing base cost and duration followed by adjusted values. Hovering over either row shows the full draft summary for the selected station. The construction menu uses the saved template.

1. Keep the current module and building calculation. For defense, multiply each revision's outstanding quantity in the preview by its [manual unit price](TZ_MANUAL_PRICE_EN.md#draft-and-saving) for each resource.
2. Sum base costs separately for platforms and ion cannons. Apply the [factor for each type and resource](../../RBG_SSM_4K/mod/common/script_values/rbg_ssm_4k_defense.txt#L2) once per subtotal. Combine these results with equipment costs by resource. Preserve fractional amounts.
3. Defense duration depends on outstanding quantities by type. In 0.4.0 the [platform base time](../../RBG_SSM_4K/mod/common/script_values/rbg_ssm_4k_defense.txt#L475) is 60 days and the [cannon base time](../../RBG_SSM_4K/mod/common/script_values/rbg_ssm_4k_defense.txt#L491) is 480 days. Keep the speed modifiers. For [total duration](../../RBG_SSM_4K/mod/common/script_values/rbg_ssm_4k_defense.txt#L179), add the fractional tab durations and round up once.

Example for the [full mockups](#mockups). Illustrative unit prices in alloys and exotic gases before discounts are 2,324 and 15 for Admiral Ushakov, 1,656 and 5 for Marshal Kazakov, and 5,250 and 10 for Nikolay Basov. The outstanding quantities are three, two and two respectively. Equipment requires a Shipyard, a Hangar Bay and a Listening Post. This example uses a 10% discount on every cost and double build speed.

| Order section | Base alloys | Base gases | Alloys due | Gases due | Base / adjusted days |
|---|---:|---:|---:|---:|---:|
| Equipment | 270 | 0 | 243 | 0 | 720 / 360 |
| Defense | 20,784 | 75 | 18,705.6 | 67.5 | 1,260 / 630 |
| Entire order | 21,054 | 75 | 18,948.6 | 67.5 | 1,980 / 990 |

**Zero price.** Ten zeros before discounts mean “Price missing”. The player can save the template. When more units of this design are needed, show “Set price” in its row, mark the total as incomplete and block the order. Completed or skipped rows require no price. A discount may reduce a specified base price to zero.

## Data storage

Read the summary below together with the [variable dictionary](TZ_DATA_EN.md) and [save procedure](TZ_PROCESSES_EN.md#saving).

**Agreed in discussion.** Retain the [separate template sets by station type](../../RBG_SSM_4K/mod/common/scripted_effects/rbg_ssm_records.txt#L685) and use the [shared defense registry](TZ_DEFENSE_CATALOG_EN.md#catalog-and-registry).

| Location | Data |
|---|---|
| Empire, ten slots for each of the three station types | Menu visibility, template revision and ordered rows. Equipment stores a component code and quantity. Defense stores a registry index and quantity. |
| Empire, up to 30 shared registry entries | Type, reference to the design revision and its base price in ten resources. Each revision occupies one slot regardless of the number of template references, including zero. Name and catalog position are for display only. |
| Open editor | The selected template draft, price edits by design revision and pending replacements. Cancel discards these changes. |
| Selected station | A quote for each saved slot of its type, including the template revision, outstanding items, locally adjusted cost and duration. |

**Prices without template references.** On Save, write the nonzero price of a current revision directly to the shared registry even when no template uses it. Its usage count is then zero. Editing only that price leaves all template revisions unchanged. Cancel discards edits before writing to the registry.

When a template first adds the revision or selects it as a replacement, reuse its existing index and price. A current revision with a defined price keeps its slot after the last reference is removed. The registry stores each price once.

**Slot release rules.** On Save, evaluate the final contents of all templates together with pending price edits.

- Keep an entry as long as a template uses it, even if all ten amounts are zero or the design reference is lost. The player manually replaces or removes outdated rows.
- If no template uses the entry, free its slot when its price is cleared or the revision leaves the owner's collection. Check the [entire collection](TZ_DEFENSE_CATALOG_EN.md#catalog-and-registry), including designs beyond the 30 displayed catalog rows.

**Full registry.** When [rebinding](TZ_DEFENSE_CATALOG_EN.md#saving-and-cancelling), use the replacement's existing slot if available. Otherwise reuse the obsolete revision's slot and take the new revision's price from the draft or start at zero. The old price never carries over. If more than 30 slots are still needed after all replacements and releases, explain why in the status bar and keep the draft for correction. A failed save leaves all persisted data unchanged.

**Quote validity.** Once save checks pass, increment the revision once for each template affected by changes to its contents, order, quantity, shared price or binding. Update the revision even if the registry index stays the same. Refresh the selected station. Other stations use the [revision check](../../RBG_SSM_4K/mod/common/scripted_triggers/rbg_ssm_4k_defense.txt#L1258) alongside local conditions before a new purchase. A mismatch prompts the player to use Refresh or Templates. Saving requires no scan of the empire's stations. Paid orders retain their terms.

For example, entry 07 is used by starbase template 01 with a target of 20 and ring template 01 with a target of 12. Changing the price affects both revisions. Changing the starbase target from 20 to 18 affects only starbase template 01. Removing the starbase row leaves the price available to the ring.

## Active orders

**Main build 0.4.0.** Each combination of station type and template number has a [separate reserve](../../RBG_SSM_4K/mod/common/scripted_triggers/rbg_ssm_4k_reserve.txt#L2). The lock lasts until the final order for that combination is cancelled or completed. During [installation](../../RBG_SSM_4K/mod/common/scripted_effects/rbg_ssm_4k_plan.txt#L3348), the mod [checks the defense template revision](../../RBG_SSM_4K/mod/common/scripted_triggers/rbg_ssm_4k_defense.txt#L1258) against the station quote again. If the revision changed after payment, installation can fail with `stale_plan`.

**Agreed in discussion.** Apply the [global rebinding](TZ_DEFENSE_CATALOG_EN.md#global-rebinding) lock check to editing or clearing a shared price.

1. Keep the template locked while it has active orders. Allow viewing it and placing the same order at another eligible station.
2. If any template using a design revision is locked, show its price as read-only at every entry point. Explain the reason in the status bar. Check the whole template even when the station already has all units of this design. The revision number covers the entire template.
3. An unlocked template can still add or remove that design and change its quantity. The locked template keeps its price and bindings. Check other designs independently.
4. Repeat the check immediately before committing all edits, including saves from an older draft. If a new order blocks an edit, retain the draft and explain the reason. Leave all template contents, registry entries and revision numbers unchanged.

For example, starbase 01 and ring 01 use design 07. With only the ring on order, the starbase target can change from 20 to 18. The shared price of 07 stays locked until the final ring reserve unit returns, provided the starbase is also unlocked by then.

For Templates and Refresh, retain the [station quote protection](../../RBG_SSM_4K/mod/common/scripted_effects/rbg_ssm_4k_economy.txt#L1620). It uses the payer's reserve and an [indirect queue check](../../RBG_SSM_4K/mod/common/script_values/rbg_ssm_4k_reserve.txt#L2). That check cannot identify the exact order number at a station. Preserving the paid quote during a refresh still needs in-game verification.

## Status bar

Both tabs share one fixed area below the action buttons. Its message changes with the editor state. A warning leaves the other controls in place. Text and an icon convey the meaning, with color as a secondary cue.

The Defense mockup illustrates [catalog overflow](TZ_DEFENSE_CATALOG_EN.md). With 32 eligible designs, the player sees “The catalog shows 30 of 32 defense designs.” Both counts cover the two columns together.

**Agreed in discussion.** Show one message for the whole template. Consider both tabs and tell the player where to fix the issue. On hover, show the other active reasons and explanations. Keep the tooltips on individual rows and controls.

| Priority | What to show | Example |
|---|---|---|
| 1 | Restriction on the current action or a blocked save | “Read only. Construction is in progress for this template.” “Cannot save. The registry has no room for a new design.” |
| 2 | Reason the station cannot accept the order | “Cannot place order. Set the design price on the Defense tab.” |
| 3 | Warning that by itself allows saving and ordering | “This station will skip some equipment.” “The catalog shows 30 of 32 defense designs.” |
| 4 | Draft state or calculation result | “Unsaved changes.” “Empty template.” “No construction required.” “Template ready for construction.” |

Within a priority level, show the reason for the selected action first, then a general reason, then the first affected row in template order. Start with the active tab when considering rows. A lock on one price matters when viewing that price or attempting to save a change to it. Other actions in an unlocked template retain their own conditions.

As soon as an issue is resolved, show the next one. Do not cycle messages on a timer. Use the existing editor and preview check results. The status bar neither triggers a recalculation nor controls button availability. In the absence of restrictions or warnings, show unsaved changes first, then distinguish an empty template, no work remaining and readiness for construction.

## Layout dimensions

The mockups retain the [existing panel size](RESEARCH_EDITOR_EN.md). Coordinates start at the top left of the 1440 × 1944 window. All dimensions use interface units.

| Area | X | Y | Width | Height |
|---|---:|---:|---:|---:|
| Header including frame | 0 | 0 | 1440 | 68 |
| Template selector and tabs | 22 | 80 | 1396 | 64 |
| Modules or defense platforms | 22 | 160 | 688 | 508 |
| Buildings or ion cannons | 730 | 160 | 688 | 508 |
| Template contents | 22 | 684 | 1396 | 540 |
| Preview | 22 | 1240 | 1396 | 264 |
| Active tab totals | 22 | 1520 | 1396 | 188 |
| Checkbox and action buttons | 22 | 1724 | 1396 | 120 |
| Status bar | 22 | 1860 | 1396 | 60 |

Of the 508 units of equipment column height, 60 are for the column title and 448 for scrolling. The component row pitch is 112 and the section header pitch is 56. Up to four full rows fit within a long section. Two headers leave room for three items, four headers for two. Headers occupy screen space only. Component limits remain unchanged. Each defense column still fits four rows, composition five and preview four.

Each tab has four independently scrolling lists. Column, composition and preview titles stay fixed. Section headers scroll with their components. Each list has its own native vertical scrollbar to the right of the rows. The mockups show five of six composition rows and four of six preview rows. Occupied height in an equipment column equals 112 × displayed components + 56 × displayed section headers. This measures the content. Folding repositions rows inside a fixed-height container. A visible scrollbar and space after the final row are acceptable even if the content fits in the viewport. Hiding the bar and shortening the scroll range are outside acceptance criteria.

## Approved decisions

On 29 December 2026 the user approved the consolidated specification in full, including the following editor design decisions.

| Area | Decision |
|---|---|
| [Template data](TZ_DATA_EN.md#empire-and-templates) | In a saved template, use component code C to look up position and quantity. In the draft, use position I to look up code and quantity. Read the visibility flag directly without changing the template version when only that flag changes. |
| [Draft references](TZ_DATA_EN.md#session-and-catalogs) | Keep the original selection of designs for the lifetime of the draft. Use H=R for registry entries and H=30+K for new revisions. When a single new revision replaces several obsolete entries, use the lowest R among the slots freed by those entries. |
| [Dictionaries and procedures](TZ_GENERATION_EN.md#what-is-prepared-in-advance) | Use a single card for each C, read by both the editing effect and the purchase trigger. Use the specified [entry points](TZ_PROCESSES_EN.md#entry-points), temporary fields, cleanup and shared reason codes for the interface and log. |
| [Editor and price windows](TZ_PROCESSES_EN.md#editing-and-navigation) | Select alloys when opening the price window. The close button and Esc return to the draft from the price window and cancel the entire draft from the main window. |

[Test bench results](#test-bench-results) provide reference cases for development. Acceptance of the completed editor follows the [checks below](#checks).

## Checks

The following checks apply after implementing the editor. Use the [test bench results](#test-bench-results) as reference cases. In game, check how rows interact with the actual station, draft, saved template and order.

- Check the output path, REF prefix and absence of old experimental files. Verify that the build left the working SSM 4K release unchanged.
- Compare shared area positions and dimensions in both languages. Check label widths and links to the drawings.
- For all three station types, check equipment filtering, consecutive visible rows and matching icons, names and actions after scrolling. Check the first and last entries, the empty module column on a deep space citadel and restoring a saved row by code when switching stations.
- Verify pre-filter section counts against the [three-family table](CATALOG_462_EN.md#equipment-groups). Hide the first and last remaining items of a section. Test a section containing only a visible item blocked for addition. Collapse a section near the bottom. Check for consecutive visible rows, independent scrolling of the other column, correct actions after expansion and unchanged composition.
- Run an end-to-end check with the [cost example](#tab-and-order-totals). Compare the preview, both save paths, the menu after Refresh and one actual deduction. Check the base price after reloading. Repeat with an active order at another station and verify that its quote is preserved.
- After implementation, combine an invalid [equipment sequence](../RBG_SSM_4K/TZ_EQUIPMENT_RULES_EN.md#editing), a missing price for a required platform and catalog overflow. Check the tooltip for all reasons. Fix the sequence and verify that saving is available and both tabs warn that the order requires a price. Enter the price and check that the catalog warning remains. Also test a met target with no price and a single locked price in an unlocked template.
- After implementation, order the same template at two rings. Check that the shared price is locked in the catalog and in an unlocked starbase template, its local quantity is editable and another design is unaffected. Cancel one order, save and reload. Before the other order finishes, test both buttons at busy and idle stations. Verify the paid contents, cost, duration and delivery, then check that the lock clears. Repeat with completion and cancellation in reverse order.
- Edit a price in the draft and place an order for an affected template before saving. Check that Save rejects the entire change, retains the draft and succeeds after the lock clears.
- After implementation, price a design with no template references, save and reload. Add it to templates of two different station types, then remove each reference in turn. Check the index, price and absence of duplicates at every step. Expect usage counts of 0, 1, 2, 1, 0. Test cancellation, clearing prices with and without references, revision removal and retaining a current design beyond the first 30 catalog rows.
- Fill the registry with 29 entries used by templates and one price-only entry. Check that saving another price fails without freeing a slot. Test rebinding to the priced design and to a new revision priced in the same draft. Both replacements should fit in 30 slots.
- For a shared design, compare template revisions after a quantity change, price edit and replacement retaining the index. At a second station, check that the old quote cannot be purchased and that Refresh works without opening the editor. Verify the registry, quantities and paid order after reloading.
- Check the example totals and different discounts by type and resource. Compare grouped and per-row calculations. Test missing prices with zero and positive outstanding quantities, a full discount and rounding the combined duration. After implementation, compare the summary, queue and actual deduction in game.
- After implementation, check a target of 13 with 10, 13 and 15 present. Compare skipping a Nebula Refinery outside a nebula with blocking an Offworld Trading Company that lacks a Trade Hub. Check the dashes after losing a reference. Rebind the row and verify the new count and shortfall while keeping the target.
- After implementation, add three shipyards and an academy, reorder them and check minus at one and group removal. On the other tab, check quantities for same-name designs of different revisions, loss of a name, leaving replacement selection and quantity retention after rebinding. Switch tabs and verify that row controls act only on the visible row.
- For four, five and six rows, check that the last composition and preview rows are reachable on both tabs. Five full rows fit in the composition area and four in the preview. Reaching the fifth preview row and sixth composition row requires scrolling their respective lists. Other lists retain their positions.
- After implementation, compare Refresh and Templates on the same paused station under identical conditions. Check outstanding work, cost and duration for multiple slots including 10. Verify that an order can be placed after Refresh without opening the editor. Repeat on a starbase, ring and deep space citadel.
- Change the station loadout and refresh again. Check that the manual price, checkbox, last selected slot, paid order and quote on a second station in the same system are preserved.
- After implementation, cycle through all ten slots in both directions in game, including empty slots and the 01 ↔ 10 boundary. Verify that the three station types have independent slots and that the checkbox is saved for the selected number.
- With edits on both tabs, open a design price and return. Check draft retention and the shared Cancel action. Change only the price of a design without template references and press an arrow. Test all three choices when switching 10 → 01 and 01 → 10.
- Choose a global replacement affecting the adjacent slot. Compare its contents after saving and after discarding. Check that a new blocking order prevents the switch and that a missing price for outstanding units alone allows it.
- Compare the action buttons and status bar positions with 30 and 31 available designs. Check the normal state and the warning, including both counts.
